"""Pack everything the page needs into one folder of data files.
usage: index.py [--work DIR] [--repo DIR] [--out DIR] [parts, like 0,7,15]
Without parts: the full edition, all 222 episodes with voice and sharp paintings, under 1,000,000,000 bytes, in /home/claude/app/full.
With parts: the small edition, where only those parts have voice and sharp paintings.
Voice (voice.py) and paintings (hi.py) that are missing in the work folder are fetched and encoded first: about 3 GB and 32 GB of downloads, 45 minutes. Both go on where they stopped."""
import json,os,pickle,struct,io,sys,cv2,shutil,subprocess,argparse,numpy as np
from PIL import Image
AP=argparse.ArgumentParser(); AP.add_argument('parts',nargs='?'); AP.add_argument('--work',default='/home/claude/app/work'); AP.add_argument('--repo',default='/home/claude/bible-epic'); AP.add_argument('--out'); AP.add_argument('--files',default='/home/claude/app/lite',help='folder with faces.webp, find.json and the scene films s/'); AG=AP.parse_args()
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(AG.repo)+'/'; W=os.path.abspath(AG.work)+'/'; FL=os.path.abspath(AG.files)+'/'
sys.path.insert(0,R+'pipeline'); os.chdir(R); import bsb; os.chdir(W)
beatat,first,parts,people,tags,words,secs=pickle.load(open('b2.pkl','rb'))
LITE={int(x) for x in AG.parts.split(',')} if AG.parts else None
OUT=os.path.abspath(AG.out or ('/home/claude/app/lite2' if LITE else '/home/claude/app/full'))+'/'
LIMIT=256*2**20 if LITE else 1_000_000_000 # a claude.ai artifact, GitHub Pages
HQ='hq'; HQQ=45; BQ=40 if LITE else 45 # paintings and canvas blocks: webp quality
units=[(pi,u[0],u[3]) for pi,p in enumerate(parts) for u in p['units'] if u[4]>=0]; need=[u for pi,u,N in units if not LITE or pi in LITE]
if any(not os.path.exists(f'v/{u}.json') for u in need): subprocess.run([sys.executable,HERE+'/voice.py',W,R]+need,check=True)
if any(not os.path.exists(f'{HQ}/{u}/{k}.webp') for _,u,N in units for k in range(N) if u in need): subprocess.run([sys.executable,HERE+'/hi.py',HQ,str(HQQ)],check=True)
def recode(src,q,dst): # the same picture at another quality, kept in the work folder
    if not os.path.exists(dst): os.makedirs(os.path.dirname(dst),exist_ok=True); cv2.imwrite(dst+'.tmp.webp',cv2.imread(src),[cv2.IMWRITE_WEBP_QUALITY,q]); os.rename(dst+'.tmp.webp',dst)
    return open(dst,'rb').read()
for _,u,N in units: # a painting that is not in a release any more: from the copy in the work folder
    if u in need:
        for k in range(N): os.path.exists(f'{HQ}/{u}/{k}.webp') or recode(f'h/{u}/{k}.webp',HQQ,f'{HQ}/{u}/{k}.webp')
b=io.BytesIO(); Image.new('RGB',(8,8),(40,52,44)).save(b,'WEBP',exif=b'Exif\0\0MM\0*\0\0\0\x08\0\0\0\0\0\0'); SEED=b.getvalue()
assert SEED[12:16]==b'VP8X'
class Pack:
    def __init__(s): s.b=bytearray(SEED); s.b+=b'PNTG\0\0\0\0'; s.h=len(s.b); s.k={}
    def add(s,d): # the same bytes are stored once
        if d not in s.k: s.k[d]=[len(s.b),len(d)]; s.b+=d
        return list(s.k[d])
    def save(s,f):
        if len(s.b)&1: s.b+=b'\0'
        s.b[s.h-4:s.h]=struct.pack('<I',len(s.b)-s.h); s.b[4:8]=struct.pack('<I',len(s.b)-8); open(f,'wb').write(s.b)
rd=lambda f:open(f,'rb').read()
assert OUT not in (FL,W,R)
for d in 'pmhas': shutil.rmtree(OUT+d,ignore_errors=True); os.makedirs(OUT+d)
MW=1680; mx=my=0; mic=np.zeros((1200,MW,3),np.uint8); PJ=[]; SCN=json.load(open('scn.json')); start=Pack(); ST={}; near=[]; FLY={0,1,2,3,4,5,9,10,11,12,20,21,22,25,26,27,31,32,33,34,38,39} # episodes that the opening flies past closely enough to need more than micro.webp
def also(name,at,d): ST[f'{name}:{at[0]}']=start.add(d) # what the opening needs, once more in one small file
for pi,p in enumerate(parts):
    D=json.load(open(f'old/d/{pi}.json')); di=0; pk,mk,hk,ak=Pack(),Pack(),Pack(),Pack(); us=[]; V=not LITE or pi in LITE
    for uid,title,ref,N,sec in p['units']:
        if sec<0: us.append([uid,title,ref,N,-1]+pk.add(rd(f'old/b/{uid}.json'))); continue
        d=D[di]; di+=1; s=cv2.imread(f'blk/{uid}.s.png')
        if mx+s.shape[1]>MW: mx=0; my+=50
        mic[my:my+50,mx:mx+s.shape[1]]=s; pos=[mx,my]; mx+=s.shape[1]; d['h']=[]; d['a']=[]
        if V:
            for k in range(N): d['h']+=hk.add(rd(f'{HQ}/{uid}/{k}.webp'))
            o=ak.add(rd(f'v/{uid}.bin'))[0]; d['a']=[[t,o+x,l,n,e] for t,x,l,n,e in json.load(open(f'v/{uid}.json'))]
        dj=json.dumps(d,ensure_ascii=False,separators=(',',':')).encode(); mid=rd(f'blk/{uid}.m.webp'); big=recode(f'blk/{uid}.f.webp',BQ,f'blk{BQ}/{uid}.webp'); q=[pk.add(dj),mk.add(mid),pk.add(big)]
        if not PJ and not us: also(f'p/{pi}.webp',q[0],dj); first=(f'p/{pi}.webp',q[2],big)
        if sum(len(x['u']) for x in PJ)+len(us) in FLY: near.append((f'm/{pi}.webp',q[1],mid))
        us.append([uid,title,ref,N,sec]+q[0]+q[1]+q[2]+pos)
    pk.save(OUT+f'p/{pi}.webp'); mk.save(OUT+f'm/{pi}.webp')
    if V: hk.save(OUT+f'h/{pi}.webp'); ak.save(OUT+f'a/{pi}.webp')
    PJ.append(dict(c=1 if p['cut']!='story' else 0,n=p['n'],t=p['title'],r=p['passage'],s=p['secs'],v=int(V),u=us)); print(pi,end=' ',flush=True)
g=cv2.cvtColor(mic[:my+50],cv2.COLOR_BGR2HSV).astype(np.float32); hu=g[...,0]; warm=((hu<34)|(hu>170)); g[...,1]=np.minimum(255,g[...,1]*np.where(warm,1.18,2.0)+3); v=g[...,2]/255; g[...,2]=255*np.clip(1.3*v+.01,0,1); mic[:my+50]=cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_HSV2BGR)
cv2.imwrite(OUT+'micro.webp',mic[:my+50],[cv2.IMWRITE_WEBP_QUALITY,74])
EC=[('Light','GEN',1,3,'s01e01a',5,'JHN',1,5,'s08e01a',5),('The tree of life','GEN',3,24,'s01e01c',74,'REV',22,2,'s10e01e',78),('The lamb','GEN',22,8,'s02e02d',18,'JHN',1,29,'s08e02a',61),('The ladder','GEN',28,12,'s02e03b',111,'JHN',1,51,'s08e02b',28),('Bread from heaven','EXO',16,4,'s03e02d',9,'JHN',6,33,'s08e04d',40),('Lifted up','NUM',21,9,'s03e05e',8,'JHN',3,14,'s08e02c',24),('The throne of David','2SA',7,12,'s05e03d',30,'LUK',1,32,'s08e01a',55),('The cry','PSA',22,1,'s05e05a',41,'MAT',27,46,'s08e07e',36),('Immanuel','ISA',7,14,'s06e03d',61,'MAT',1,23,'s08e01b',56),('Led to the slaughter','ISA',53,7,'s06e04b',46,'ACT',8,32,'s09e02a',38),('Bethlehem','MIC',5,2,'s06e03f',54,'MAT',2,6,'s08e01d',10)]
import re; BK={'GEN':'Genesis','EXO':'Exodus','NUM':'Numbers','2SA':'2 Samuel','PSA':'Psalm','ISA':'Isaiah','MIC':'Micah','MAT':'Matthew','LUK':'Luke','JHN':'John','ACT':'Acts','REV':'Revelation'}
G0={}; g=0
for p in parts:
    for u in p['units']: G0[u[0]]=g; g+=u[3]
ek=Pack(); ec=[]; os.chdir(R)
for t,*r in EC:
    row=[t]
    for bk,c,v,u,k in (r[:5],r[5:]): row.append([f'{BK[bk]} {c}:{v}',re.sub(r'\s+',' ',bsb.verses(bk,c,v,v)).strip(),G0[u]+k]+ek.add(open(W+f'ec/{u}-{k}.webp','rb').read()))
    ec.append(row)
os.chdir(W); ek.save(OUT+'echo.webp')
for f in ('faces.webp','find.json'): shutil.copy(FL+f,OUT+f)
for f in os.listdir(FL+'s'): shutil.copy(FL+'s/'+f,OUT+'s/'+f)
x=SCN[0]['arts']['5']; also('s/light.webp',x,rd(OUT+'s/light.webp')[x[0]:x[0]+x[1]]) # the first picture of all
for x in near[:1]+[first]+near[1:]: also(*x)
start.save(OUT+'start.webp')
json.dump(dict(parts=PJ,people=people,echoes=ec,scenes=SCN,tags=tags,words=words,secs=round(secs),m=1,start=ST),open(OUT+'index.json','w'),ensure_ascii=False,separators=(',',':'))
size={}
for r,_,fs in os.walk(OUT):
    for f in fs: k=os.path.relpath(r,OUT); size[k]=size.get(k,0)+os.path.getsize(os.path.join(r,f))
t=sum(size.values()); print('\nstart',os.path.getsize(OUT+'start.webp'),'index',os.path.getsize(OUT+'index.json'),'\n'+'\n'.join(f'{k:3}{v:14,}' for k,v in sorted(size.items())),f'\nall{t:14,}')
if t>=LIMIT: sys.exit(f'too big: the limit is {LIMIT:,}')
