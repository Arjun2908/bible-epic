import json,subprocess,os,cv2,numpy as np,sys
sys.argv=['x']; src=open('hi.py').read().split("t0=time.time(); n=0")[0]; exec(src)
E=dict(E); EP=[('s01e01a',5,'s08e01a',5),('s01e01c',74,'s10e01e',78),('s02e02d',18,'s08e02a',61),('s02e03b',111,'s08e02b',28),('s03e02d',9,'s08e04d',40),('s03e05e',8,'s08e02c',24),('s05e03d',30,'s08e01a',55),('s05e05a',41,'s08e07e',36),('s06e03d',61,'s08e01b',56),('s06e04b',46,'s09e02a',38),('s06e03f',54,'s08e01d',10)]
os.makedirs('ec',exist_ok=True)
for x in EP:
    for u,k in (x[:2],x[2:]):
        a=next(a for a,i in TI[u][1].items() if i==k); e=ep(u); s=next((y for y in e['stills'] if y['id']==a),None)
        if s: su,fn=u,f"{a}_t{e['selects'].get(a,1)}.jpg"
        else: r=next(y for y in e['reuse'] if y['id']==a); su,fn=r['unit'],f"{r['still']}_t{r.get('take') or 1}.jpg"
        im=cv2.imdecode(np.frombuffer(grab(su,names(su)[fn]),np.uint8),1); H,W=im.shape[:2]; h=round(W*9/16); im=im[(H-h)//2:(H-h)//2+h] if h<=H else im
        cv2.imwrite(f'ec/{u}-{k}.webp',cv2.resize(im,(1080,608),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,68])
print(len(os.listdir('ec')))
