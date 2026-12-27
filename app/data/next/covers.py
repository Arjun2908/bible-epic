"""Makes next/c (covers), next/p (portraits), ui.json, look.json, ribbon.webp from the full paintings in the releases. choose.json and faces.json hold what was chosen by eye; the rest is the first proposal in picks.json."""
import subprocess,json,os,io,sys,base64,colorsys,threading,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from rz import z
OUT='/tmp/wt/app/app/web/next/'; H='/home/claude/app/work/h/'; X=json.load(open('/home/claude/app/full4/index.json')); P=json.load(open('picks.json')); C=json.load(open('choose.json')); PF=json.load(open('faces.json')) if os.path.exists('faces.json') else {}
UN={u[0]:(i,u) for i,p in enumerate(X['parts']) for u in p['u'] if u[4]>=0}; order=[u for u in UN if os.path.exists(f'foc/{u}.json')]; foc={u:json.load(open(f'foc/{u}.json')) for u in order}; os.makedirs('src',exist_ok=True); os.makedirs(OUT+'c',exist_ok=True); os.makedirs(OUT+'p',exist_ok=True)
FILM={a[0]:(f['url'],a[1]) for f in json.load(open('/tmp/wt/app/app/web/films.json')) for a in f['units']}; MID={'s03e02b':.5}
Z={}; lock=threading.Lock(); D={}
def words(u):
    if u not in D: i,q=UN[u]; f=open(f'/home/claude/app/full4/p/{i}.webp','rb'); f.seek(q[5]); D[u]=json.loads(f.read(q[6]))
    return D[u]
def shot(u,k): S=[s for s in words(u)['shots'] if s[2]==k]; return max(S,key=lambda s:s[1]-s[0])
def art(u,k):
    f=f'src/{u}_{k}.jpg'
    if not os.path.exists(f):
        s=shot(u,k); e=json.load(open(f'/home/claude/bible-epic/episodes/{u}/episode.json')); q=[a for a in e['shots'] if a['t0']<=s[0]+.05][-1]; n=e['selects'].get(q['art'],1); small=Image.open(f'{H}{u}/{k}.webp').convert('RGB'); b=np.asarray(small.resize((64,36)),float).ravel(); im=None
        try:
            Q=z(u); N=sorted((a for a in Q.namelist() if a.startswith('stills/'+q['art']+'_t') or a.startswith('stills/'+q['art']+'.')),key=lambda a:not a.startswith(f"stills/{q['art']}_t{n}."))
            for a in N:
                c=Image.open(io.BytesIO(Q.read(a))).convert('RGB'); r=np.corrcoef(np.asarray(c.resize((64,36)),float).ravel(),b)[0,1]
                if r>.8: im=c; break
        except Exception as x: print('ERROR',u,k,x)
        if im is None:
            url,at=FILM[u]; subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{at+s[0]+min(.5,(s[1]-s[0])/3):.2f}','-i',url,'-frames:v','1','-q:v','2',f+'.f.jpg'],check=True); im=Image.open(f+'.f.jpg').convert('RGB'); r=np.corrcoef(np.asarray(im.resize((64,36)),float).ravel(),b)[0,1]; print('from the film',u,k,round(r,2),flush=True)
            if r<.6: im=small.resize((1920,1080),Image.LANCZOS)
        im.save(f,quality=92)
    return Image.open(f)
def cut(im,x,rat,w,h): cw=im.height*rat; c=min(max(x*im.width,cw/2),im.width-cw/2); return im.crop((int(c-cw/2),0,int(c+cw/2),im.height)).resize((w,h),Image.LANCZOS)
def dark(im): # the painting's own colour, as dark as a night room
    a=np.asarray(im.resize((40,80)),float)[44:].reshape(-1,3); m=a.mean(0); h,l,s=colorsys.rgb_to_hls(*(m/255)); s=min(.42,max(.16,s*.95)); r=colorsys.hls_to_rgb(h,.085,s); return [round(v*255) for v in r]
def unit(u):
    k=C.get(u,P['units'][u][0][1] if P['units'].get(u) else 0); s=shot(u,k); im=art(u,k); x=MID.get(u,foc[u][k][0]); c=cut(im,x,720/1560,640,1387); c.save(f'{OUT}c/{u}.webp',quality=52,method=6); return u,dict(k=k,x=x,t=round(s[0]+.25,2),e=round(s[1]-.1,2),c=dark(c))
def person(p):
    L=PF.get(str(p)) or (P['people'].get(str(p)) or [None])[0]
    if not L: return None
    u,k=(L[1],L[2]) if len(L)>2 else L; x=foc[u][k][4] or foc[u][k][0]; im=art(u,k); c=cut(im,x,720/1560,640,1387); c.save(f"{OUT}p/{X['people'][p]['id']}.webp",quality=52,method=6); return X['people'][p]['id'],dict(u=u,k=k,c=dark(c))
if __name__=='__main__':
    with ThreadPoolExecutor(5) as e: R=dict(e.map(unit,order)); Q=dict(q for q in e.map(person,range(len(X['people']))) if q)
    json.dump(dict(units=R,people=Q),open(OUT+'ui.json','w'),separators=(',',':'))
    json.dump({u:base64.b64encode(bytes(v for r in foc[u] for v in (round(r[0]*250),255 if r[1]<0 else round(r[1]*250)))).decode() for u in order},open(OUT+'look.json','w'),separators=(',',':'))
    s=Image.new('RGB',(37*60,((len(order)+36)//37)*136))
    for i,u in enumerate(order): c=Image.open(f'{OUT}c/{u}.webp').convert('RGB').crop((0,60,720,1120)); w=c.height*60//136; s.paste(c.crop((320-w//2,0,320+w//2,c.height)).resize((60,136),Image.LANCZOS),(i%37*60,i//37*136))
    s.save(OUT+'ribbon.webp',quality=62,method=6); print(len(R),len(Q))
