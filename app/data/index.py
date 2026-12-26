import json,os,pickle,struct,io,sys,cv2,numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/app/work'); from bake import *
sys.path.insert(0,R+'pipeline'); os.chdir(R); import bsb; os.chdir(W)
beatat,first,parts,people,tags,words,secs=pickle.load(open('b2.pkl','rb'))
ONLY=99
LITE={int(x) for x in sys.argv[1].split(',')} if len(sys.argv)>1 else None; SRC=O
OUT='/home/claude/app/lite/' if LITE else O
b=io.BytesIO(); Image.new('RGB',(8,8),(40,52,44)).save(b,'WEBP',exif=b'Exif\0\0MM\0*\0\0\0\x08\0\0\0\0\0\0'); SEED=b.getvalue()
assert SEED[12:16]==b'VP8X'
class Pack:
    def __init__(s): s.b=bytearray(SEED); s.b+=b'PNTG\0\0\0\0'; s.h=len(s.b)
    def add(s,d): o=len(s.b); s.b+=d; return [o,len(d)]
    def save(s,f):
        if len(s.b)&1: s.b+=b'\0'
        s.b[s.h-4:s.h]=struct.pack('<I',len(s.b)-s.h); s.b[4:8]=struct.pack('<I',len(s.b)-8); open(f,'wb').write(s.b); return len(s.b)
rq=lambda q:cv2.imencode('.webp',cv2.imread(q),[cv2.IMWRITE_WEBP_QUALITY,42])[1].tobytes()
for d in 'pha': os.makedirs(OUT+d,exist_ok=True)
MW=1680; mx=my=0; mic=np.zeros((1200,MW,3),np.uint8); PJ=[]; miss=[]; size=dict(p=0,h=0,a=0)
for pi,p in enumerate(parts):
    D=json.load(open(W+f'old/d/{pi}.json')); di=0; pk,hk,ak=Pack(),Pack(),Pack(); us=[]
    for uid,title,ref,N,sec in p['units']:
        if sec<0:
            us.append([uid,title,ref,N,-1]+pk.add(open(W+f'old/b/{uid}.json','rb').read())); continue
        d=D[di]; di+=1; f=f'blk/{uid}'; ok=os.path.exists(f+'.s.png')
        if not ok:
            miss.append(uid)
            if pi<ONLY: B,C=block(uid,N); open(f'/tmp/f.webp','wb').write(webp(B,60)); open('/tmp/m.webp','wb').write(webp(cv2.resize(B,(C*80,340),interpolation=cv2.INTER_AREA),58)); s=cv2.resize(B,(C*12,50),interpolation=cv2.INTER_AREA); ff,fm='/tmp/f.webp','/tmp/m.webp'
            else: ff=fm=None; at=cv2.imread(O+f't/{uid}.webp'); C=-(-N//10); s=cv2.resize(at,(C*12,50),interpolation=cv2.INTER_AREA)
        else: ff,fm,s=(f'blkl/{uid}.f.webp' if LITE else f+'.f.webp'),f+'.m.webp',cv2.imread(f+'.s.png')
        if mx+s.shape[1]>MW: mx=0; my+=50
        mic[my:my+50,mx:mx+s.shape[1]]=s; pos=[mx,my]; mx+=s.shape[1]
        if pi<ONLY:
            h=[]; V=not LITE or pi in LITE
            for k in range(N):
                q=f'h/{uid}/{k}.webp'; h+=hk.add(rq(q) if LITE else open(q,'rb').read()) if V and os.path.exists(q) else [0,0]
            d['h']=h
            if not V: d['a']=[]
            elif os.path.exists(f'a/{uid}.json'): o=ak.add(open(f'a/{uid}.bin','rb').read())[0]; d['a']=[[t,o+x,l] for t,x,l in json.load(open(f'a/{uid}.json'))]
            else: d['a']=[]; miss.append('voice '+uid)
        us.append([uid,title,ref,N,sec]+pk.add(json.dumps(d,ensure_ascii=False,separators=(',',':')).encode())+(pk.add(open(fm,'rb').read())+pk.add(open(ff,'rb').read()) if ff else [0]*4)+pos)
    size['p']+=pk.save(OUT+f'p/{pi}.webp')
    if not LITE or pi in LITE: size['h']+=hk.save(OUT+f'h/{pi}.webp'); size['a']+=ak.save(OUT+f'a/{pi}.webp')
    PJ.append(dict(c=1 if p['cut']!='story' else 0,n=p['n'],t=p['title'],r=p['passage'],s=p['secs'],v=int(not LITE or pi in LITE),u=us)); print(pi,end=' ',flush=True)
g=cv2.cvtColor(mic[:my+50],cv2.COLOR_BGR2HSV).astype(np.float32); hu=g[...,0]; warm=((hu<34)|(hu>170)); g[...,1]=np.minimum(255,g[...,1]*np.where(warm,1.18,2.0)+3); v=g[...,2]/255; g[...,2]=255*np.clip(1.3*v+.01,0,1); mic[:my+50]=cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_HSV2BGR)
cv2.imwrite(OUT+'micro.webp',mic[:my+50],[cv2.IMWRITE_WEBP_QUALITY,74])
EC=[('Light','GEN',1,3,'s01e01a',5,'JHN',1,5,'s08e01a',5),('The tree of life','GEN',3,24,'s01e01c',74,'REV',22,2,'s10e01e',78),('The lamb','GEN',22,8,'s02e02d',18,'JHN',1,29,'s08e02a',61),('The ladder','GEN',28,12,'s02e03b',111,'JHN',1,51,'s08e02b',28),('Bread from heaven','EXO',16,4,'s03e02d',9,'JHN',6,33,'s08e04d',40),('Lifted up','NUM',21,9,'s03e05e',8,'JHN',3,14,'s08e02c',24),('The throne of David','2SA',7,12,'s05e03d',30,'LUK',1,32,'s08e01a',55),('The cry','PSA',22,1,'s05e05a',41,'MAT',27,46,'s08e07e',36),('Immanuel','ISA',7,14,'s06e03d',61,'MAT',1,23,'s08e01b',56),('Led to the slaughter','ISA',53,7,'s06e04b',46,'ACT',8,32,'s09e02a',38),('Bethlehem','MIC',5,2,'s06e03f',54,'MAT',2,6,'s08e01d',10)]
import re; sys.path.insert(0,R+'pipeline'); BK={'GEN':'Genesis','EXO':'Exodus','NUM':'Numbers','2SA':'2 Samuel','PSA':'Psalm','ISA':'Isaiah','MIC':'Micah','MAT':'Matthew','LUK':'Luke','JHN':'John','ACT':'Acts','REV':'Revelation'}
start={}; g=0
for p in parts:
    for u in p['units']: start[u[0]]=g; g+=u[3]
ek=Pack(); ec=[]; os.chdir(R)
for t,*r in EC:
    row=[t]
    for bk,c,v,u,k in (r[:5],r[5:]): row.append([f'{BK[bk]} {c}:{v}',re.sub(r'\s+',' ',bsb.verses(bk,c,v,v)).strip(),start[u]+k]+ek.add(open(W+f'ec/{u}-{k}.webp','rb').read()))
    ec.append(row)
os.chdir(W); ek.save(OUT+'echo.webp')
SCN=json.load(open('scn.json')) if os.path.exists('scn.json') else []
json.dump(dict(parts=PJ,people=people,echoes=ec,scenes=SCN,tags=tags,words=words,secs=round(secs),only=ONLY),open(OUT+'index.json','w'),ensure_ascii=False,separators=(',',':'))
print('\nmicro',mic[:my+50].shape,os.path.getsize(OUT+'micro.webp'),'index',os.path.getsize(OUT+'index.json'),{k:round(v/1e6,1) for k,v in size.items()},'missing',len(miss),miss[:6])
