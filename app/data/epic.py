"""What every step shares: where things are, the order of the parts, which paintings an episode has, reading releases, and the pack format.
EPIC: the repository, as standard the one this file is in. WORK: a folder for downloads and half-finished pieces; every step goes on where it stopped."""
import json,os,sys,struct,io,shutil,subprocess,tarfile,time,zipfile,zlib
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.environ.get('EPIC') or HERE+'/../..')+'/'; W=os.path.abspath(os.environ.get('WORK') or R+'out/app-work')+'/'
B='https://github.com/Arjun2908/bible-epic/releases/download/'
sys.path.insert(0,R+'pipeline')
def table(n): return json.load(open(f'{HERE}/tables/{n}.json',encoding='utf-8'))
def bible():
    """bsb/bsb.json from the copy of the Berean Standard Bible packed in the repository, so that the words can't change under us"""
    if os.path.exists(R+'bsb/bsb.json'): return
    if not os.path.isdir(R+'bsb/src1'):
        os.makedirs(R+'bsb/src1')
        with tarfile.open(R+'pipeline/bsb_source_48a9feb.tar.xz') as z: z.extractall(R+'bsb/src1',filter='data')
    subprocess.run([sys.executable,R+'pipeline/bsb.py','build'],check=True)
P=json.load(open(R+'compile/parts.json')); P=[p for p in P if p['cut']=='story']+[p for p in P if p['cut']!='story']
FREE={u for p in P if p['cut']!='story' and p['n']>11 for u in p['units']} # painted by the free painter: their pictures are on the branches paint/* and studio/out, not in a media.zip
E={}
def ep(u):
    if u not in E: E[u]=json.load(open(R+f'episodes/{u}/episode.json',encoding='utf-8'))
    return E[u]
def tiles(u):
    """{picture id: number}: the pictures of an episode in the order in which the film first shows them"""
    a=dict.fromkeys(x['art'] for x in ep(u)['shots'] if x['art']!='END'); return {x:k for k,x in enumerate(a)}
# ---------- single files out of a zip on a release, by byte range
def curl(*a): return subprocess.run(['curl','-s','--fail','--connect-timeout','20','--speed-limit','20000','--speed-time','20','--max-time','600',*a],capture_output=True)
class Remote(io.RawIOBase):
    def __init__(s,path): s.path=path; s.at=0; s.p=0; s.c={}; s.link(); s.n=int(curl('-r','0-0','-D','-','-o','/dev/null',s.u).stdout.decode().lower().split('content-range: bytes 0-0/')[1].split()[0])
    def link(s): # the signed address behind a release file lapses after a while
        for k in range(6):
            u=curl('-o','/dev/null','-w','%{redirect_url}',B+s.path).stdout.decode()
            if u: s.u=u; s.at=time.time(); return
            time.sleep(2+3*k)
        raise IOError('no such release file: '+s.path)
    def get(s,a,n):
        for k in range(6):
            if time.time()-s.at>1500: s.link()
            d=curl('-r',f'{a}-{a+n-1}',s.u).stdout
            if len(d)==n: return d
            time.sleep(1+2*k); s.link()
        raise IOError(f'{s.path} {a} {n}')
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def readinto(s,b):
        BL=1<<18; n=min(len(b),s.n-s.p); i=0
        while i<n: # only the table of contents is read this way
            k=(s.p+i)//BL
            if k not in s.c: s.c[k]=s.get(k*BL,min((k+1)*BL,s.n)-k*BL)
            o=s.p+i-k*BL; d=s.c[k][o:o+n-i]; b[i:i+len(d)]=d; i+=len(d)
        s.p+=n; return n
class Zip:
    def __init__(s,path): s.f=Remote(path); s.names={i.filename.split('/')[-1]:i for i in zipfile.ZipFile(s.f).infolist()}
    def read(s,name):
        i=s.names[name]; d=s.f.get(i.header_offset,min(i.compress_size+400,s.f.n-i.header_offset)); n,x=struct.unpack('<HH',d[26:30]); a=30+n+x; d=d[a:a+i.compress_size]
        if len(d)<i.compress_size: d=s.f.get(i.header_offset+a,i.compress_size)
        d=d if i.compress_type==0 else zlib.decompress(d,-15); assert zlib.crc32(d)==i.CRC,(s.f.path,name); return d
def freepics(u):
    """the pictures of such an episode, the newest of each, as pipeline/collect_paint.py gathers them. Returns their folder"""
    d=f'{R}out/{u}/stills/'
    if not os.path.exists(d+'.all'):
        g=W+'paint/'+u; r=subprocess.run([sys.executable,R+'pipeline/collect_paint.py',u,'https://github.com/Arjun2908/bible-epic'],env={**os.environ,'PAINT_GIT':g},capture_output=True,text=True); assert not r.returncode,(u,r.stderr[-600:]); shutil.rmtree(g,ignore_errors=True); open(d+'.all','w').close(); print(r.stdout.strip()[:120],flush=True)
    return d
Z={}
def media(path):
    if path not in Z:
        try: Z[path]=Zip(path)
        except IOError:
            if path.split('/')[0] not in ('bridge01','letters01','letters02'): raise # these three are made of pictures that lie in the repository or are borrowed
            Z[path]=None
    return Z[path]
def fetch(path,to):
    for k in range(6):
        if curl('-L','-o',to+'.part',B+path).returncode==0: os.rename(to+'.part',to); return
        time.sleep(2+3*k)
    raise IOError('could not download '+path)
# ---------- packs: valid WebP files with more data after the picture
from PIL import Image
b=io.BytesIO(); Image.new('RGB',(8,8),(40,52,44)).save(b,'WEBP',exif=b'Exif\0\0MM\0*\0\0\0\x08\0\0\0\0\0\0'); SEED=b.getvalue(); assert SEED[12:16]==b'VP8X'
class Pack:
    def __init__(s): s.b=bytearray(SEED); s.b+=b'PNTG\0\0\0\0'; s.h=len(s.b); s.k={}
    def add(s,d): # the same bytes are stored once
        if d not in s.k: s.k[d]=[len(s.b),len(d)]; s.b+=d
        return list(s.k[d])
    def save(s,f):
        if len(s.b)&1: s.b+=b'\0'
        s.b[s.h-4:s.h]=struct.pack('<I',len(s.b)-s.h); s.b[4:8]=struct.pack('<I',len(s.b)-8); open(f,'wb').write(s.b)
def rd(f):
    with open(f,'rb') as h: return h.read()
def dump(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
