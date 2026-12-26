"""Read single files out of a zip on a GitHub release with range requests."""
import io,zipfile,subprocess,time
B='https://github.com/Arjun2908/bible-epic/releases/download/'
class RF(io.RawIOBase):
    def __init__(s,url,size): s.u=url;s.n=size;s.p=0;s.c={}
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def get(s,a,b):
        for k in range(5):
            r=subprocess.run(['curl','-sL','--fail','-r',f'{a}-{b}',s.u],capture_output=True)
            if r.returncode==0 and len(r.stdout)==b-a+1: return r.stdout
            time.sleep(1+k)
        raise IOError(r.returncode,r.stderr[-200:],len(r.stdout))
    def read(s,n=-1):
        if n<0 or s.p+n>s.n: n=s.n-s.p
        if n<=0: return b''
        BL=1<<18; out=b''; a=s.p; e=s.p+n
        if n>BL: d=s.get(a,e-1); s.p=e; return d
        for k in range(a//BL,(e-1)//BL+1):
            if k not in s.c: s.c[k]=s.get(k*BL,min((k+1)*BL,s.n)-1)
        d=b''.join(s.c[k] for k in range(a//BL,(e-1)//BL+1)); s.p=e; o=a-(a//BL)*BL; return d[o:o+n]
    def readinto(s,b): d=s.read(len(b)); b[:len(d)]=d; return len(d)
def opn(unit,name,size): return zipfile.ZipFile(RF(B+f'{unit}/{name}',size))
