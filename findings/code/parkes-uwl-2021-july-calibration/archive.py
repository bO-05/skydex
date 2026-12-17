"""Optional reconstruction from CSIRO DAP AABBCRCI PSRFITS subintegrations."""
import numpy as np
def fold(x):
 # Average frequency channels by the median after normalization by each channel's switched amplitude.
 z=np.fft.rfft(x,axis=-1)
 gain=np.pi*abs(z[:2,:,1])/1024
 amp=abs(z[:,:,1])
 normalized=(x[:2]-x[:2].mean(2,keepdims=True))/np.maximum(gain[:,:,None],1e-14)
 trace=np.nanmedian(normalized.reshape(2,3,128,1024),axis=2)
 # Separate direct on-off estimate using broad plateaux centered from feed A in the same block.
 ph=np.angle(np.fft.rfft(trace[0],axis=-1)[:,1])
 mask=np.cos(np.arange(1024)*2*np.pi/1024+ph[:,None])
 on=(mask>.5);off=(mask<-.5)
 top=on/on.sum(1,keepdims=True);bot=off/off.sum(1,keepdims=True)
 diff=np.einsum('pbcn,bn->pbc',x.reshape(4,3,128,1024),top-bot).reshape(4,-1)
 return dict(trace=trace,z=z[:,:,[1,3,5]],diff=diff,noise=np.sqrt(np.mean(abs(z[:,:,350:500])**2,axis=-1)))
def coef(z):
 a,b,c,d=abs(z)
 return np.hypot(c,d)/np.maximum(np.sqrt(a*b),1.e-14)
import hashlib,io,json,warnings,urllib.request as url
from astropy.io import fits
def get(href,off,n):
 req=url.Request(href,headers={'Range':f'bytes={off}-{off+n-1}'})
 with url.urlopen(req,timeout=60) as r:
  if r.status!=206:raise ValueError('Exact byte ranges required')
  a=r.read(n+1)
  assert len(a)==n
  return a
def verify(meta):
 files={}
 for i,r in enumerate(meta):
  key=r['data_collection_id'];name=r['filename']
  if key not in files:
   lookup='https://data.csiro.au/dap/ws/v2/collections/'+key+'/files?folder=/raw&size=1000'
   with url.urlopen(url.Request(lookup,headers={'Accept':'application/json'}),timeout=45) as res:
    files[key]={f['filename'].split('/')[-1]:f for f in json.load(res)['file']}
  v=files[key][name];href=v['presignedLink']['href']
  hd=get(href,0,225000)
  with warnings.catch_warnings():
   warnings.simplefilter('ignore')
   s=fits.open(io.BytesIO(hd))['SUBINT']
  base=s.fileinfo()['datLoc'];at=base+int(r['row'])*s.header['NAXIS1'];N=s.header['NBIN']
  size=s.columns.dtype.fields['DATA'][1]
  prefix=get(href,at,size)
  parts=[get(href,at+size+(p*3328+512)*2*N,384*2*N) for p in range(4)]
  block=b''.join(parts)
  assert hashlib.sha256(hd[:base]+prefix+block).hexdigest()==r['sha256']
  def readcol(k):
   dt,pos=s.columns.dtype.fields[k][:2]
   return np.frombuffer(prefix,dt.base.newbyteorder('>'),int(np.prod(dt.shape)),pos).astype(float).reshape(4,-1)[:,512:896,None]
  data=np.frombuffer(block,'>i2').reshape(4,384,N)*readcol('DAT_SCL')+readcol('DAT_OFFS')
  if N==2048:data=data.reshape(4,384,1024,2).mean(-1)
  z=fold(data)
  def rates(x):
   return np.nanmedian(coef(x).reshape(3,128),axis=1)
  def ratio(a):return 2*a[1]/(a[0]+a[2])
  w=rates(z['z'][:,:,0])
  expected=[float(r[k]) for k in ('r4','r5','r6','contrast','onoff')]
  np.testing.assert_allclose([*w,ratio(w),ratio(rates(z['diff']))],expected,rtol=1e-6,atol=1e-9)
  print(name,r['tag'],'verified',flush=True)
