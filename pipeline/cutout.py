"""Cut painted figures out of their character sheets and set them into other paintings (compile phase, no credits). Written for s07e01a; example: episodes/s07e01a/composite.py.
Set D (folder with trailing slash that holds the takes) and X (output folder) first. cut2: full figure on the plain grey sheet background; cutp: portrait half of a sheet; put: paste with height, position, brightness, tint, flip.
Then zip stills/<new id>_t1.jpg, upload it to the unit release as extra.zip (assemble.yml unzips every zip) and select take 1. Always look at the result: edges, feet, holes in white cloth. Needs opencv-python-headless."""
import cv2,numpy as np
D=''; X=''
def put(bg,im,al,box,h,cx,by,bright=1.0,tint=None,flip=False):
    x,y,w,hh=box; o=im[y:y+hh,x:x+w].astype(np.float32); a=al[y:y+hh,x:x+w]
    sc=h/hh; o=cv2.resize(o,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); a=cv2.resize(a,(o.shape[1],o.shape[0]),interpolation=cv2.INTER_AREA)
    if flip: o=o[:,::-1]; a=a[:,::-1]
    o=o*bright
    if tint is not None: o=o*np.array(tint,np.float32)
    H,W=bg.shape[:2]; x0=int(cx-o.shape[1]/2); y0=int(by-o.shape[0]); X0,Y0=max(x0,0),max(y0,0); X1,Y1=min(x0+o.shape[1],W),min(y0+o.shape[0],H)
    o=o[Y0-y0:Y1-y0,X0-x0:X1-x0]; a=a[Y0-y0:Y1-y0,X0-x0:X1-x0,None]; bg[Y0:Y1,X0:X1]=bg[Y0:Y1,X0:X1]*(1-a)+o*a
def load(f): return cv2.imread(f if '/' in f else D+f).astype(np.float32)
def save(n,im): cv2.imwrite(X+n+'_t1.jpg',np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
def cut2(f,box,t0,t1,grab=True,shadow_y=None):
    """box: region holding the figure; background modelled as a quadratic surface fitted outside; returns image, alpha"""
    im=cv2.imread(D+f); s=2; sm=cv2.GaussianBlur(cv2.resize(im,None,fx=1/s,fy=1/s,interpolation=cv2.INTER_AREA),(0,0),2.0)
    lab=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB).astype(np.float32); H,W=lab.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); yy/=H; xx/=W
    x,y,w,h=[v//s for v in box]; inside=np.zeros((H,W),bool); inside[y:y+h,x:x+w]=True
    A=np.stack([np.ones_like(xx),xx,yy,xx*yy,xx**2,yy**2],-1); good=~inside
    good[:, :max(x-260,0)]=False; good[:, x+w+260:]=False
    for it in range(4):
        P=np.linalg.lstsq(A[good][::17],lab[good][::17],rcond=None)[0]; d=lab-A@P; dist=np.sqrt((d[...,0]*.6)**2+(d[...,1]*2)**2+(d[...,2]*2)**2)
        good=(dist<t0*.8); good[:, :max(x-260,0)]=False; good[:, x+w+260:]=False
    m=np.full((H,W),cv2.GC_BGD,np.uint8); m[inside]=cv2.GC_PR_BGD; m[inside&(dist>t0)]=cv2.GC_PR_FGD; m[inside&(dist>t1)]=cv2.GC_FGD; m[inside&(dist<t0*.45)]=cv2.GC_BGD
    if grab: a=np.zeros((1,65));b=np.zeros((1,65)); cv2.grabCut(cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA),m,None,a,b,4,cv2.GC_INIT_WITH_MASK)
    k=((m==1)|(m==3)).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(1-k)
    for i in range(1,n):
        if st[i,4]<250: k[l==i]=1
    k=cv2.erode(k,np.ones((3,3),np.uint8)).astype(np.float32); k=cv2.GaussianBlur(cv2.resize(k,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),2.5); return im,np.clip((k-.3)/.45,0,1)
def cutp(f,x0,C=17,Lm=62,am=133):
    im=cv2.imread(D+f); s=2; sm=cv2.GaussianBlur(cv2.resize(im,None,fx=1/s,fy=1/s,interpolation=cv2.INTER_AREA),(0,0),3)
    lab=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB).astype(np.float32); L=lab[...,0]; ch=np.hypot(lab[...,1]-128,lab[...,2]-128); H,W=L.shape
    bg=((L>Lm)&(ch<C)&(lab[...,1]<am)).astype(np.uint8); bg[:,:x0//s]=1
    bg=cv2.morphologyEx(bg,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(bg)
    keep=set(np.unique(l[0,:]))|{l[H//2,0]}|set(np.unique(l[:H//3,-1])); keep.discard(0); k=(~np.isin(l,list(keep))).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    k=cv2.erode(k,np.ones((5,5),np.uint8)).astype(np.float32); k=cv2.GaussianBlur(cv2.resize(k,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),4); return im,np.clip((k-.3)/.5,0,1)
