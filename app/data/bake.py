"""One picture per episode for the canvas: all paintings in ten rows, at three sizes. WORK/blk/<episode>.f.webp, .m.webp and .s.png."""
import os,cv2,numpy as np
from epic import W,tiles
ROWS=10
def block(u,N):
    c=[(i+1)*N//ROWS-i*N//ROWS for i in range(ROWS)]; C=max(1,-(-N//ROWS)); bw,bh=C*320,ROWS*134; B=np.zeros((bh,bw,3),np.uint8); k=0
    for r,n in enumerate(c):
        for j in range(n):
            x0,x1=round(j*bw/n),round((j+1)*bw/n); im=cv2.imread(W+f'h/{u}/{k}.webp'); w=x1-x0; hh=min(360,round(640*134/w)); y=round((360-hh)*.22)
            B[r*134:r*134+134,x0:x1]=cv2.resize(im[y:y+hh],(w,134),interpolation=cv2.INTER_AREA); k+=1
    return B,C
def save(f,im,*q): cv2.imwrite(f+'.tmp'+f[-5:],im,[cv2.IMWRITE_WEBP_QUALITY,*q] if q else []); os.rename(f+'.tmp'+f[-5:],f)
def bake(u):
    f=W+f'blk/{u}'; os.makedirs(W+'blk',exist_ok=True)
    if all(os.path.exists(f+x) for x in ('.f.webp','.m.webp','.s.png')): return
    B,C=block(u,len(tiles(u))); save(f+'.f.webp',B,60); save(f+'.m.webp',cv2.resize(B,(C*80,340),interpolation=cv2.INTER_AREA),58); save(f+'.s.png',cv2.resize(B,(C*12,50),interpolation=cv2.INTER_AREA))
def again(u,q):
    """the large block once more at another quality"""
    o=W+f'blk{q}/{u}.webp'
    if not os.path.exists(o): os.makedirs(W+f'blk{q}',exist_ok=True); save(o,cv2.imread(W+f'blk/{u}.f.webp'),q)
    return o
