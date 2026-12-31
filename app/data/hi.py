"""Every painting at 640x360 from the original pictures on the GitHub releases: WORK/hq (webp quality 38, for the app) and WORK/h (56, the source of the canvas blocks)."""
import os,glob,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from epic import R,W,FREE,ep,tiles,media,freepics,rd
cv2.setNumThreads(1)
def original(u,a):
    """the bytes of picture `a` of episode `u`: its own, borrowed from another episode, or made in code and kept in the repository"""
    e=ep(u)
    if any(x['id']==a for x in e['stills']): su,fn=u,f"{a}_t{e['selects'].get(a,1)}.jpg"
    else:
        r=next(x for x in e['reuse'] if x['id']==a)
        if r.get('file'): return rd(R+r['file'])
        su,fn=r['unit'],f"{r['still']}_t{r.get('take') or 1}.jpg"
    if su in FREE: return rd(freepics(su)+fn)
    z=media(su+'/media.zip')
    if z and fn in z.names: return z.read(fn)
    m=sorted(glob.glob(R+f'episodes/{su}/*/{a}_t*.jpg')+glob.glob(R+f'episodes/{su}/*/{a}.*g')); assert m,f'{u} {a}: {su}/{fn} is nowhere'; return rd(m[-1])
def small(d):
    im=cv2.imdecode(np.frombuffer(d,np.uint8),cv2.IMREAD_REDUCED_COLOR_2); hh,w=im.shape[:2]
    if w<700: im=cv2.imdecode(np.frombuffer(d,np.uint8),cv2.IMREAD_COLOR); hh,w=im.shape[:2]
    h=round(w*9/16)
    if h<hh: im=im[(hh-h)//2:(hh-h)//2+h]
    elif h>hh: x=round(hh*16/9); im=im[:,(w-x)//2:(w-x)//2+x]
    return cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA)
def one(u,a,k):
    o=[(W+f'{d}/{u}/{k}.webp',q) for d,q in (('h',56),('hq',38))]
    if all(os.path.exists(f) for f,_ in o): return 0
    d=original(u,a); im=small(d)
    for f,q in o: cv2.imwrite(f+'.tmp.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q]); os.rename(f+'.tmp.webp',f)
    return len(d)
def paintings(units,threads=12):
    with ThreadPoolExecutor(threads) as ex:
        for u in units:
            for d in ('h','hq'): os.makedirs(W+f'{d}/{u}',exist_ok=True)
            t=tiles(u); lent={x['unit'] for x in ep(u).get('reuse',[]) if x['id'] in t and x.get('unit')}
            if any(not os.path.exists(W+f'{d}/{u}/{k}.webp') for d in ('h','hq') for k in t.values()): [freepics(x) if x in FREE else media(x+'/media.zip') for x in {u}|lent]
            n=sum(ex.map(lambda x:one(u,*x),t.items())); print(u,len(t),'paintings,',n>>20,'MB read',flush=True)
