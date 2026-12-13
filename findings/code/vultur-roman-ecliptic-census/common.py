import io, requests, time
class RangeReader(io.RawIOBase):
    def __init__(self,url):
        self.url=url; self.s=requests.Session(); self.pos=0
        r=self.s.head(url,timeout=30); self.size=int(r.headers['Content-Length'])
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self,off,whence=0):
        self.pos=off if whence==0 else self.pos+off if whence==1 else self.size+off; return self.pos
    def _chunk(self,start,n):
        for att in range(12):
            try:
                r=self.s.get(self.url,headers={'Range':f'bytes={start}-{start+n-1}'},timeout=60)
                r.raise_for_status()
                if len(r.content)!=n: raise IOError(f'short {len(r.content)} vs {n}')
                return r.content
            except Exception:
                if att==11: raise
                time.sleep(min(20,2**att))
    def read(self,n=-1):
        if n is None or n<0: n=self.size-self.pos
        n=min(n,self.size-self.pos)
        if n<=0: return b''
        parts=[]; done=0
        while done<n:
            m=min(262144,n-done)
            parts.append(self._chunk(self.pos+done,m)); done+=m
        d=b''.join(parts); self.pos+=len(d); return d
    def readinto(self,b):
        d=self.read(len(b)); b[:len(d)]=d; return len(d)
