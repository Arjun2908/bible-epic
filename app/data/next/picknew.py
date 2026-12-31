import json,os,numpy as np
import pick
D=json.load(open('newdata.json')); PE=json.load(open('/tmp/wt/app/app/data/tables/people.json'))
from collections import defaultdict
import builtins
R=[];P=defaultdict(list)
def one(u):
    d=D[u]; f=json.load(open(f'foc/{u}.json')); dur={}
    for a,z,k in d['shots']: dur[k]=max(dur.get(k,(0,0,0)),(z-a,a,z))
    out=[];ppl=[]
    for k,(x,x2,cov,fw,fx,fy,n) in enumerate(f):
        if k not in dur or dur[k][0]<2.6: continue
        col,sd,m,ed=pick.stat(u,k,x); s=1.1*cov+col/70+sd/70+(ed/9)*.4-(abs(m-110)/110)**2*.7
        if fw>0: s+=.55*np.exp(-((fw-.1)/.07)**2)-(.7 if fy>.5 else 0)-(.5 if fw>.24 else 0)-(.3 if fy-fw*.9<0 else 0)
        s+=min(dur[k][0],6)/12; out.append((round(float(s),3),k,dur[k]))
        Q=d['tiles'][k][2]
        if len(Q)==1 and fw>.05 and n<=2:
            col,sd,m,ed=pick.stat(u,k,fx); ppl.append((PE[Q[0]]['id'],round(float(1.2*np.exp(-((fw-.13)/.06)**2)+cov*.6+col/90+sd/80+(ed/9)*.3-(abs(m-110)/110)**2*.6-(.6 if fy>.45 else 0)-(.6 if fy-fw*.95<-.02 else 0)-(.3 if n>1 else 0)),3),u,k))
    out.sort(reverse=True); return u,out[:8],ppl
if __name__=='__main__':
    from multiprocessing import Pool
    ch=json.load(open('choosenew.json')) if os.path.exists('choosenew.json') else {}; us=[u for u in D if os.path.exists(f'foc/{u}.json') and u not in ch]; print(set(D)-set(us))
    with Pool(2) as p: R=p.map(one,us)
    for u,o,pp in R:
        for q in pp: P[q[0]].append(q[1:])
    json.dump(dict(units={u:o for u,o,_ in R},people={k:sorted(v,reverse=True)[:12] for k,v in P.items()}),open('picksnew.json','w')); print({k:len(v) for k,v in P.items()})
    from PIL import Image,ImageDraw
    H=pick.H
    def cut(u,k,x):
        im=Image.open(f'{H}{u}/{k}.webp').convert('RGB'); w=im.height*720/1560; c=min(max(x*im.width,w/2),im.width-w/2); return im.crop((int(c-w/2),0,int(c+w/2),im.height)).resize((120,260))
    F={u:json.load(open(f'foc/{u}.json')) for u in us}
    rows=[(u,[(u,o[1],F[u][o[1]][0]) for o in os_]) for u,os_,_ in R]
    for i in range(0,len(rows),12):
        S=Image.new('RGB',(2*(8*122+10),6*280)); d=ImageDraw.Draw(S)
        for j,(n,l) in enumerate(rows[i:i+12]):
            X=j%2*(8*122+10); Y=j//2*280; d.text((X+2,Y+1),n,fill='white')
            for m,(u,k,x) in enumerate(l): S.paste(cut(u,k,x),(X+m*122,Y+14)); d.text((X+m*122+30,Y+1),str(k),fill='yellow')
        S.save(f'cov{i//12}.jpg',quality=88)
    pr=[(k,sorted(v,reverse=True)[:14]) for k,v in P.items() if k in('esther','mordecai','ezra','nehemiah')] or [('none',[])]
    S=Image.new('RGB',(14*122,280*len(pr))); d=ImageDraw.Draw(S)
    for j,(n,l) in enumerate(pr):
        d.text((2,j*280+1),n,fill='white')
        for m,(s,u,k) in enumerate(l): S.paste(cut(u,k,F[u][k][4] or F[u][k][0]),(m*122,j*280+14)); d.text((m*122+2,j*280+265),f'{u} {k}',fill='yellow')
    S.save('ppl.jpg',quality=88)
