import sys; sys.path[:0]=['/home/claude/bible-epic/pipeline','/tmp/claude-0']; import cutout,cv2,numpy as np,os,pickle
from cutout import put
R='/home/claude/bible-epic/refs/REF-%s.jpg'
def fig(n,part='body',split=None):
    """part body = the standing figure, port = the head and shoulders half"""
    p=f'/tmp/claude-0/fig_{n}_{part}.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    from matte import matte
    im=cv2.imread(R%n); H,W=im.shape[:2]
    if split is None:
        m=matte(im).max(0); lo,hi=int(.2*W),int(.62*W); q=m[lo:hi]<.3; best=(0,0); st=None
        for i,v in enumerate(list(q)+[False]):
            if v and st is None: st=i
            if not v and st is not None:
                if i-st>best[1]-best[0]: best=(st,i)
                st=None
        assert best[1]>best[0],('no gap between the halves',n); split=(lo+(best[0]+best[1])/2)/W; print(n,'split',round(split,3))
    s=int(split*W); im=im[:,:s-6] if part=='body' else im[:,s+8:]
    if part=='body':
        a0=matte(im); xs=np.where(a0.max(0)>.5)[0]; x0,x1=max(xs.min()-60,0),min(xs.max()+60,im.shape[1]); im=im[:,x0:x1]
    a=matte(im); a=np.clip((a-.25)/.5,0,1); k=(a>.4).astype(np.uint8); _,l,st,_=cv2.connectedComponentsWithStats(k); a[l!=1+np.argmax(st[1:,4])]=0
    if part=='port':
        if n=='NEBUCHADNEZZAR': m=np.zeros(a.shape,np.uint8); cv2.fillPoly(m,[np.array([(1838-s-8,0),(2303-s-8,0),(2340-s-8,440),(1790-s-8,440)])],1); a=np.maximum(a,cv2.GaussianBlur(m.astype(np.float32),(0,0),2))
        k=cv2.copyMakeBorder((a>.3).astype(np.uint8),60,60,60,60,cv2.BORDER_REPLICATE); k[:60]=0; k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((55,55),np.uint8)); f=np.zeros_like(k); cs,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(f,cs,-1,1,-1); f=cv2.erode(f,np.ones((9,9),np.uint8))[60:-60,60:-60].astype(np.float32); a=np.maximum(a,cv2.GaussianBlur(f,(0,0),3)*(f>0))
    ys,xs=np.where(a>.4); b=(int(xs.min()),int(ys.min()),int(xs.max()-xs.min()),int(ys.max()-ys.min())); r=(im,a,b); pickle.dump(r,open(p,'wb')); return r
