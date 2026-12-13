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
    def read(self,n=-1):
        if n is None or n<0: n=self.size-self.pos
        n=min(n,self.size-self.pos)
        if n<=0: return b''
        for att in range(6):
            try:
                r=self.s.get(self.url,headers={'Range':f'bytes={self.pos}-{self.pos+n-1}'},timeout=120); r.raise_for_status(); break
            except Exception:
                if att==5: raise
                time.sleep(2**att)
        d=r.content; self.pos+=len(d); return d
    def readinto(self,b):
        d=self.read(len(b)); b[:len(d)]=d; return len(d)
