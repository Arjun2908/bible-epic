"""Map of the return from exile, drawn in code from Natural Earth coastlines (public domain, npm world-atlas). usage: map.py OUT.jpg"""
import json,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T=json.load(open('/tmp/claude-0/npm/wa/package/land-10m.json')); sx,sy=T['transform']['scale']; tx,ty=T['transform']['translate']
arcs=[np.cumsum(np.array(a,float),0)*[sx,sy]+[tx,ty] for a in T['arcs']]
W,H=2400,1350; lon0,lon1=30.5,52.5; k=np.cos(np.radians(33.5)); S=W/((lon1-lon0)*k); latc=33.0
P=lambda p:((np.asarray(p)[...,0]-lon0)*k*S, H/2-(np.asarray(p)[...,1]-latc)*S)
land=Image.new('L',(W,H),0); d=ImageDraw.Draw(land)
def ring(r):
    pts=[]
    for i in r: a=arcs[i] if i>=0 else arcs[~i][::-1]; pts.append(a if not pts else a[1:])
    return np.concatenate(pts)
for g in T['objects']['land']['geometries']:
    for poly in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
        for n,r in enumerate(poly):
            q=ring(r); 
            if q[:,0].max()<28 or q[:,0].min()>56 or q[:,1].max()<24 or q[:,1].min()>43: continue
            x,y=P(np.clip(q,[20,15],[65,50])); d.polygon(list(zip(x,y)),fill=0 if n else 255)
RIV={'e':[(38.8,39.4),(38.6,38.5),(38.0,37.6),(38.0,36.8),(38.3,36.0),(39.0,35.95),(40.1,35.4),(40.9,34.5),(41.9,34.2),(42.8,33.6),(43.6,33.4),(44.3,32.8),(44.45,32.3),(44.9,31.7),(45.9,31.2),(47.0,30.95),(47.6,30.7),(48.3,30.2),(48.6,29.95)],'t':[(39.6,38.4),(40.3,37.9),(41.4,37.6),(42.3,37.2),(43.1,36.4),(43.4,35.5),(43.9,34.5),(44.4,33.4),(45.0,32.6),(45.9,32.5),(46.7,31.9),(47.3,31.2),(47.6,30.7)],'j':[(35.62,33.1),(35.58,32.7),(35.55,32.0),(35.5,31.75)]}
def smooth(p):
    p=np.array(p); t=np.arange(len(p)); u=np.linspace(0,len(p)-1,len(p)*14); q=np.stack([np.interp(u,t,p[:,i]) for i in (0,1)],1); w=np.array([1,3,5,6,5,3,1.])/24; r=np.stack([np.convolve(np.pad(q[:,i],3,'edge'),w,'valid') for i in (0,1)],1); r+=np.stack([np.sin(u*9)*.03,np.cos(u*7)*.03],1); return r
rng=np.random.default_rng(4); noise=lambda s: cv2.resize(rng.normal(0,1,(H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
tex=noise(90)*.5+noise(30)*.35+noise(8)*.25; m=np.asarray(land.filter(ImageFilter.GaussianBlur(1.2)),np.float32)[...,None]/255; edge=np.asarray(land.filter(ImageFilter.GaussianBlur(26)),np.float32)[...,None]/255
L=np.array([176,142,92],np.float32)+tex[...,None]*np.array([13,12,10]); sea=np.array([44,66,78],np.float32)+tex[...,None]*8+edge*np.array([40,38,26])
# green river land
g=Image.new('L',(W,H),0); gd=ImageDraw.Draw(g)
for r in RIV.values(): x,y=P(smooth(r)); gd.line(list(zip(x,y)),fill=255,width=60)
gm=np.asarray(g.filter(ImageFilter.GaussianBlur(34)),np.float32)[...,None]/255*.6; L=L*(1-gm)+np.array([112,116,62])*gm
L*= (1-.35*np.clip((edge-.5)*-2,0,1)); f=L*m+sea*(1-m)
y,x=np.mgrid[0:H,0:W]; f*=(1-.5*np.clip(np.hypot((x-W/2)/W*1.9,(y-H/2)/H*1.9)-.55,0,1))[...,None]
im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
for r in RIV.values(): X,Y=P(smooth(r)); d.line(list(zip(X,Y)),fill=(52,78,90),width=7,joint='curve')
for lo,la,a,b in((35.48,31.45,.09,.36),(35.59,32.82,.07,.1)):
    x,y=P((lo,la)); d.ellipse([x-a*S,y-b*S,x+a*S,y+b*S],fill=(48,72,86))
F=lambda n,s,w:(lambda q:(q.set_variation_by_axes([w]),q)[1])(ImageFont.truetype(f'/home/claude/bible-epic/assets/fonts/{n}',s)); c1=F('Cinzel[wght].ttf',58,600); c2=F('CormorantGaramond-Italic[wght].ttf',50,600)
route=smooth([(44.42,32.54),(43.3,33.5),(41.6,34.5),(40.0,35.5),(38.2,36.0),(37.0,35.6),(36.6,34.4),(36.2,33.4),(35.7,32.6),(35.23,31.78)]); X,Y=P(route); pts=np.stack([X,Y],1); seg=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]
for a in np.arange(0,seg[-1],44):
    q=[(np.interp(b,seg,X),np.interp(b,seg,Y)) for b in np.linspace(a,min(a+25,seg[-1]),5)]; d.line(q,fill=(120,28,20),width=10)
def place(n,lo,la,dx,dy,anc):
    x,y=[float(v) for v in P((lo,la))]; d.ellipse([x-15,y-15,x+15,y+15],fill=(238,214,162),outline=(60,30,16),width=5); t=(x+dx,y+dy); sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).text(t,n,font=c1,fill=255,anchor=anc); sh=sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(255,v*2)); im.paste((30,18,10),(0,0),sh.point(lambda v:int(v*.75))); ImageDraw.Draw(im).text(t,n,font=c1,fill=(246,238,218),anchor=anc)
place('Jerusalem',35.23,31.78,-40,62,'mm'); place('Babylon',44.42,32.54,30,46,'lm'); place('Susa',48.25,32.19,28,-44,'lm')
im.save(sys.argv[1],quality=92)
