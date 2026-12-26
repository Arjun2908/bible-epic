"""Every painting at 640x360 from the original pictures on the GitHub releases. usage, in the work folder: hi.py [OUT QUALITY], as standard h 56. The edition for the web uses hq 45."""
import json,os,sys,pickle,struct,subprocess,time,cv2,numpy as np,zipfile
from concurrent.futures import ThreadPoolExecutor
import rz
cv2.setNumThreads(1)
R='/home/claude/bible-epic/'; TI=pickle.load(open('tiles.pkl','rb')); MZ=json.load(open('media.json'))
P=json.load(open(R+'compile/parts.json')); P=[p for p in P if p['cut']=='story']+[p for p in P if p['cut']!='story']
H,Q=(sys.argv[1],int(sys.argv[2])) if len(sys.argv)>2 else ('h',56)
Z={}
def names(u):
    if u not in MZ: return {}
    if u not in Z:
        z=rz.opn(u,'media.zip',MZ[u]); Z[u]={i.filename.split('/')[-1]:i for i in z.infolist()}
    return Z[u]
def signed(u): return subprocess.run(['curl','-s','-o','/dev/null','-w','%{redirect_url}',rz.B+f'{u}/media.zip'],capture_output=True,text=True).stdout
SG={}
def grab(u,i):
    for k in range(5):
        if u not in SG or time.time()-SG[u][1]>1500: SG[u]=(signed(u),time.time())
        a=i.header_offset; b=min(a+i.compress_size+400,MZ[u])-1
        r=subprocess.run(['curl','-s','--fail','-r',f'{a}-{b}',SG[u][0]],capture_output=True).stdout
        if len(r)>=b-a+1:
            n,x=struct.unpack('<HH',r[26:30]); s=30+n+x; d=r[s:s+i.compress_size]
            if i.compress_type==0: return d
            import zlib; return zlib.decompress(d,-15)
        SG.pop(u,None); time.sleep(1+k)
    raise IOError(u)
E={}
def ep(u):
    if u not in E: E[u]=json.load(open(R+f'episodes/{u}/episode.json'))
    return E[u]
def one(j):
    u,a,k=j; o=f'{H}/{u}/{k}.webp'
    if os.path.exists(o): return 0
    try:
        e=ep(u); s=next((x for x in e['stills'] if x['id']==a),None); d=None
        if s: su,fn=u,f"{a}_t{e['selects'].get(a,1)}.jpg"
        else:
            r=next((x for x in e.get('reuse',[]) if x['id']==a),{})
            if r.get('unit'): su,fn=r['unit'],f"{r['still']}_t{r.get('take') or 1}.jpg"
            elif r.get('file') and os.path.exists(R+r['file']): d=open(R+r['file'],'rb').read()
            else: return a+' none'
        if d is None:
            i=names(su).get(fn)
            import glob
            m=glob.glob(R+f'episodes/{su}/*/{a}_t*.jpg')+glob.glob(R+f'episodes/{su}/*/{a}.*g')
            if not i and m: d=open(sorted(m)[-1],'rb').read()
            elif not i: return f'{a} missing {su}/{fn}'
            else: d=grab(su,i)
        im=cv2.imdecode(np.frombuffer(d,np.uint8),cv2.IMREAD_REDUCED_COLOR_2); hh,W=im.shape[:2]
        if W<700: im=cv2.imdecode(np.frombuffer(d,np.uint8),cv2.IMREAD_COLOR); hh,W=im.shape[:2]
        h=round(W*9/16)
        if h<hh: im=im[(hh-h)//2:(hh-h)//2+h]
        elif h>hh: w=round(hh*16/9); im=im[:,(W-w)//2:(W-w)//2+w]
        im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA); cv2.imwrite(o+'.tmp.webp',im,[cv2.IMWRITE_WEBP_QUALITY,Q]); os.rename(o+'.tmp.webp',o); return 0
    except Exception as x: return f'{a} {x!r}'
t0=time.time(); n=0
with ThreadPoolExecutor(20) as ex:
    for p in P:
        for u in p['units']:
            os.makedirs(f'{H}/{u}',exist_ok=True); names(u); r=list(ex.map(one,[(u,a,k) for a,k in TI[u][1].items()])); n+=len(r); bad=[x for x in r if x]
            print(u,len(r),'bad',len(bad),bad[:3],n,round(time.time()-t0),flush=True); Z.clear() if len(Z)>40 else 0
