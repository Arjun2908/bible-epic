"""Bake each episode into one block of ten rows at three sizes and pack everything per part. usage: bake.py [first last]"""
import json,os,sys,pickle,struct,io,cv2,numpy as np
from PIL import Image
R='/home/claude/bible-epic/'; W='/home/claude/app/work/'; O='/home/claude/app/site/'; os.makedirs(O+'p',exist_ok=True); os.makedirs(W+'blk',exist_ok=True)
TI=pickle.load(open(W+'tiles.pkl','rb')); ROWS=10
def counts(N): return [(i+1)*N//ROWS-i*N//ROWS for i in range(ROWS)]
def load(u,k):
    f=W+f'h/{u}/{k}.webp'
    if os.path.exists(f): return cv2.imread(f)
    at=cv2.imread(O+f't/{u}.webp'); q=at[k//8*134:k//8*134+134,k%8*320:k%8*320+320]; return cv2.resize(np.vstack([q,q[::-1][:46]]),(640,360))
def block(u,N):
    c=counts(N); C=max(1,-(-N//ROWS)); bw,bh=C*320,ROWS*134; B=np.zeros((bh,bw,3),np.uint8); k=0
    for r,n in enumerate(c):
        for j in range(n):
            x0,x1=round(j*bw/n),round((j+1)*bw/n); im=load(u,k); w=x1-x0; hh=min(360,round(640*134/w)); y=round((360-hh)*.22)
            B[r*134:r*134+134,x0:x1]=cv2.resize(im[y:y+hh],(w,134),interpolation=cv2.INTER_AREA); k+=1
    return B,C
def webp(b,q):
    return cv2.imencode('.webp',b,[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes()
if __name__=='__main__':
    P=json.load(open(R+'compile/parts.json')); us=[u for p in P for u in p['units']]
    import multiprocessing as mp
    def job(u):
        f=W+f'blk/{u}'
        if os.path.exists(f+'.s.png') or len([x for x in os.listdir(W+f'h/{u}') if not x.endswith('.tmp.webp')] if os.path.isdir(W+f'h/{u}') else [])<TI[u][0]-3: return
        B,C=block(u,TI[u][0]); open(f+'.f.webp','wb').write(webp(B,60)); m=cv2.resize(B,(C*80,340),interpolation=cv2.INTER_AREA); open(f+'.m.webp','wb').write(webp(m,58)); cv2.imwrite(f+'.s.png',cv2.resize(B,(C*12,50),interpolation=cv2.INTER_AREA))
    with mp.Pool(2) as x: x.map(job,us,chunksize=1)
    print(len([x for x in os.listdir(W+'blk') if x.endswith('.s.png')]),'of',len(us))
