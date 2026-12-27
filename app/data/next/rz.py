import io,zipfile,urllib.request,json,sys
class H(io.RawIOBase):
    def __init__(s,u):
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'Range':'bytes=0-0'})); s.u=r.geturl(); s.n=int(r.headers['Content-Range'].split('/')[1]); s.p=0
    def seekable(s): return True
    def readable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def readinto(s,b):
        if s.p>=s.n: return 0
        e=min(s.n,s.p+len(b))-1; d=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{e}'})).read(); b[:len(d)]=d; s.p+=len(d); return len(d)
def z(u): return zipfile.ZipFile(io.BufferedReader(H(f'https://github.com/Arjun2908/bible-epic/releases/download/{u}/media.zip'),1<<20))
