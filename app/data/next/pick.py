"""For every episode the painting that makes the best tall cover, for every person the best portrait. Writes picks.json: {units:{id:[k,...best 6]},people:{id:[[unit,k],...best 8]}}"""
import json,os,numpy as np
from PIL import Image
from multiprocessing import Pool
H='/home/claude/app/work/h/'; X=json.load(open('/home/claude/app/full4/index.json')); W=.262
UN={}; 
for i,p in enumerate(X['parts']):
    b=None
    for u in p['u']:
        if u[4]>=0: UN[u[0]]=(i,u)
def stat(u,k,x):
    im=Image.open(f'{H}{u}/{k}.webp').convert('RGB'); w=W*640; c=min(max(x*640,w/2),640-w/2); a=np.asarray(im.crop((int(c-w/2),0,int(c+w/2),225)),float); r,g,b=a[...,0],a[...,1],a[...,2]; rg,yb=r-g,.5*(r+g)-b; col=np.hypot(rg.std(),yb.std())+.3*np.hypot(rg.mean(),yb.mean()); L=a.mean(2); return col,L.std(),L.mean(),abs(np.diff(L,axis=1)).mean()
def one(u):
    f=json.load(open(f'foc/{u}.json')); i,q=UN[u]; b=open(f'/home/claude/app/full4/p/{i}.webp','rb').read()[q[5]:q[5]+q[6]]; d=json.loads(b); dur={}
    for a,z,k in d['shots']: dur[k]=max(dur.get(k,(0,0,0)),(z-a,a,z))
    out=[]
    for k,(x,x2,cov,fw,fx,fy,n) in enumerate(f):
        if k not in dur or dur[k][0]<2.6: continue
        col,sd,m,ed=stat(u,k,x); s=1.1*cov+col/70+sd/70+(ed/9)*.4-(abs(m-110)/110)**2*.7
        if fw>0: s+=.55*np.exp(-((fw-.1)/.07)**2)-(.7 if fy>.5 else 0)-(.5 if fw>.24 else 0)-(.3 if fy-fw*.9<0 else 0)
        s+=min(dur[k][0],6)/12
        if d['tiles'][k][1]>=1 and d['tiles'][k][1]==3: s-=.2
        out.append((round(float(s),3),k,dur[k]))
    out.sort(reverse=True); ppl=[]
    for k,(x,x2,cov,fw,fx,fy,n) in enumerate(f):
        P=d['tiles'][k][2] if len(d['tiles'][k])>2 else []
        if len(P)==1 and fw>.05 and n<=2 and k in dur:
            col,sd,m,ed=stat(u,k,fx); s=1.2*np.exp(-((fw-.13)/.06)**2)+cov*.6+col/90+sd/80+(ed/9)*.3-(abs(m-110)/110)**2*.6-(.6 if fy>.45 else 0)-(.6 if fy-fw*.95<-.02 else 0)-(.3 if n>1 else 0); ppl.append((P[0],round(float(s),3),u,k,dur[k]))
    return u,out[:6],ppl
if __name__=='__main__':
    us=[u for u in UN if os.path.exists(f'foc/{u}.json')]
    with Pool(2) as p: R=p.map(one,us,4)
    from collections import defaultdict
    P=defaultdict(list)
    for u,o,pp in R:
        for q in pp: P[q[0]].append(q[1:])
    json.dump(dict(units={u:o for u,o,_ in R},people={k:sorted(v,reverse=True)[:10] for k,v in P.items()}),open('picks.json','w')); print(len(R),{k:len(v) for k,v in P.items()})
