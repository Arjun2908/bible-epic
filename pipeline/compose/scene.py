import sys; sys.path.insert(0,'/tmp/claude-0'); from cut import *
from PIL import Image,ImageDraw
import glob
W0,H0=2400,1350; ROOT='/home/claude/bible-epic/'; made=[]
SPL={'DANIEL-YOUNG':.468,'ABEDNEGO':.468,'NEBUCHADNEZZAR':.47,'DANIEL-OLD':.40,'DARIUS-MEDE':.468}
def bg(path,crop=None,dark=1.0,blur=0,tint=None,flip=False):
    """path 'unit/ID_tN' (media in med/) or a file; crop = x0,y0,width in fractions (16:9)"""
    f=path if os.path.exists(path) else f'/tmp/claude-0/med/{path.split("/")[0]}/stills/{path.split("/")[1]}.jpg'
    if not os.path.exists(f): f=ROOT+path
    im=cv2.imread(f); assert im is not None,f; H,W=im.shape[:2]
    if crop: x,y,w=int(crop[0]*W),int(crop[1]*H),int(crop[2]*W); h=int(w*9/16); y=max(0,min(y,H-h)); x=min(x,W-w); im=im[y:y+h,x:x+w]
    else: h=int(W*9/16); im=im[(H-h)//2:(H-h)//2+h] if h<=H else im
    im=cv2.resize(im,(W0,H0),interpolation=cv2.INTER_LANCZOS4 if im.shape[1]<W0 else cv2.INTER_AREA).astype(np.float32)
    if flip: im=im[:,::-1].copy()
    if blur: im=cv2.GaussianBlur(im,(0,0),blur)
    im*=dark
    if tint: im*=np.array(tint[::-1],np.float32)
    return im
def hallclean():
    p='/tmp/claude-0/hall.png'
    if not os.path.exists(p):
        im=cv2.imread('/tmp/claude-0/med/s06e05c/stills/A28b_t1.jpg'); H,W=im.shape[:2]; o=im.copy().astype(np.float32); X=int(.648*W); y1,yw,y2=int(.355*H),int(.645*H),int(.76*H)
        wall=im[y1-(yw-y1):y1][::-1].astype(np.float32); o[y1:yw,:X]=wall[:,:X]*.92
        xa,xb=int(.45*W),int(.645*W); fl=im[yw:,xa:xb].astype(np.float32); fl[:int(.12*H)]=im[int(.77*H):int(.77*H)+int(.12*H),xa:xb][::-1]*.9; w=xb-xa; x=xa; k=0
        while x>0:
            q=fl[:,::-1] if k%2==0 else fl; o[yw:,max(x-w,0):x]=q[:,max(w-x,0):]*(.93**(k+1)); x-=w; k+=1
        o[yw:,xa:xb]=fl; g=cv2.GaussianBlur(o[yw-10:yw+14,:X],(0,0),4); o[yw-10:yw+14,:X]=g*.6
        e=np.clip((np.arange(W)-(X-60))/60,0,1)[None,:,None]; o=o*(1-e)+im*e
        cv2.imwrite(p,o)
    return p
def shade(b,cx,cy,w,h,s=.55):
    y,x=np.mgrid[0:b.shape[0],0:b.shape[1]].astype(np.float32); b*=(1-s*np.exp(-((x-cx)/w)**2-((y-cy)/h)**2))[...,None]
def man(b,n,h,cx,by,part='body',br=1.0,tint=None,flip=False,shadow=True):
    im,a,bx=fig(n,part,SPL.get(n)); 
    if shadow and by<H0+20: shade(b,cx,by-h*.012,bx[2]/bx[3]*h*.62,h*.03)
    put(b,im,a,bx,h,cx,by,br,None if tint is None else tint[::-1],flip)
def port(b,n,h=1300,cx=1200,br=1.0,tint=None,flip=False):
    if cx=='R': bx=fig(n,'port',SPL.get(n))[2]; w=bx[2]/bx[3]*h; cx=W0-w/2+4 if not flip else w/2-4
    man(b,n,h,cx,H0+2,'port',br,tint,flip,False)
def glow(b,cx,cy,r,s=.8,col=(255,205,120),flat=1.0):
    y,x=np.mgrid[0:H0,0:W0].astype(np.float32); g=np.exp(-(((x-cx)/r)**2+((y-cy)*flat/r)**2)*1.4)*s; b[:]=b+(np.array(col[::-1],np.float32)-b*.4)*g[...,None]*.8
def light(b,n,h,cx,by,flip=False):      # a figure made only of light, no features
    im,a,bx=fig(n,'body',SPL.get(n)); x,y,w,hh=bx; m=a[y:y+hh,x:x+w]; sc=h/hh; m=cv2.resize(m,None,fx=sc,fy=sc); L=np.zeros((H0,W0),np.float32); x0=int(cx-m.shape[1]/2); y0=int(by-m.shape[0]); 
    yy=max(y0,0); L[yy:min(by,H0),x0:x0+m.shape[1]]=m[yy-y0:yy-y0+min(by,H0)-yy]
    g=np.clip(cv2.GaussianBlur(L,(0,0),9)*1.0+cv2.GaussianBlur(L,(0,0),60)*.8,0,1); b[:]=b*(1-g[...,None])+np.array([205,245,255],np.float32)*g[...,None]
def front(b,src,mask_fn):      # put the lower flames etc. of the background back in front
    m=mask_fn(); b[:]=b*(1-m[...,None])+src*m[...,None]
def grain(b): b+=np.random.default_rng(3).normal(0,2.0,b.shape[:2]+(1,))
def out(u,n,b):
    os.makedirs(f'{ROOT}episodes/{u}/art',exist_ok=True); grain(b); f=f'{ROOT}episodes/{u}/art/{n}.jpg'; cv2.imwrite(f,np.clip(b,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); made.append((n,f))
def sheet():
    c=4; W=Image.new('RGB',(c*480,-(-len(made)//c)*270))
    for k,(n,f) in enumerate(made):
        im=Image.open(f).resize((480,270)); ImageDraw.Draw(im).text((5,5),n,fill=(255,255,0)); W.paste(im,(k%c*480,k//c*270))
    W.save('/tmp/claude-0/made.jpg',quality=88)
