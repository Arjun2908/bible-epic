"""How the pictures listed as MADE in build_episode.py were painted together from takes of this unit (some of them rejected takes that no longer lie on the release). Results: extra.zip on the release."""
import sys; sys.path.insert(0, "pipeline"); import cutout; cutout.D = "out/s07e01a/stills/"; cutout.X = "out/s07e01a/made/"; X = cutout.X
from cutout import *
R=np.random.default_rng(1)
ci,ca=cut2('REF-CHERUB-EZEKIEL_t1.jpg',(520,0,1780,1570),16,34); ca[1375:,:1255]=0; ca[1375:,1605:]=0; CB=(520,0,1760,1560)
fi,fa=cut2('REF-EZEKIEL_t1.jpg',(330,0,780,1584),14,34)
kk=(fa>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(1-kk)
for i in range(1,n):
    if st[i,4]<60000: fa[l==i]=1
fa[1560:]=0; q=cv2.cvtColor(cv2.GaussianBlur(fi,(0,0),5),cv2.COLOR_BGR2LAB).astype(int); fa[1450:]*=cv2.GaussianBlur((~((q[1450:,:,0]>58)&(np.hypot(q[1450:,:,1]-128,q[1450:,:,2]-128)<34))).astype(np.float32),(0,0),3)
p1,a1=cutp('REF-EZEKIEL_t1.jpg',1240,25,60,136); p2,a2=cutp('REF-EZEKIEL_t2.jpg',1040)
def shade(b,cx,cy,w,h): 
    y,x=np.mgrid[0:b.shape[0],0:b.shape[1]].astype(np.float32); b*=(1-.6*np.exp(-((x-cx)/w)**2-((y-cy)/h)**2))[...,None]
def glow(b,cx,cy,r,s=1.0,flat=1.0):
    H,W=b.shape[:2]; y,x=np.mgrid[0:H,0:W].astype(np.float32); d=np.sqrt((x-cx)**2+((y-cy)*flat)**2)/r
    g=np.exp(-d**2*1.6)*s; b[:]=b+(np.array([120,205,255],np.float32)-b*.55)*np.clip(g,0,1)[...,None]
    for k,c in enumerate([(210,110,170),(200,150,70),(110,190,100),(80,210,235),(70,140,240),(80,80,215)]):
        q=np.exp(-((d-(1.25+.055*k))/.04)**2)*.42*s; b[:]=b*(1-q[...,None])+np.array(c,np.float32)*q[...,None]
soft=lambda b,s: cv2.GaussianBlur(b,(0,0),s)
row=lambda b,h,y,xs,br=1.0: [put(b,ci,ca,CB,h,x,y,br) for x in xs]
b=load('A04b_t1.jpg'); put(b,ci,ca,CB,1500,1408,1570,1.05); save('A06a',b)
save('A10a',cv2.resize(b[90:90+720,768:768+1280],(2816,1584),interpolation=cv2.INTER_LANCZOS4))
b=load('A04b_t2.jpg'); row(b,785,1360,(395,1071,1747,2423)); save('A11a',b)
w=np.pad(load('A16a_t2.jpg'),((0,0),(900,0),(0,0)),mode='reflect')[:,450:3266].copy(); put(w,ci,ca,CB,1230,650,1500,.95); save('A15a',w)
b=load('A26a_t2.jpg'); save('A26a',b[0:1262,290:290+2244])
b=load('A27a_t1.jpg'); save('A27a',b); save('A27b',b[0:1000,520:520+1778])
b=load('B10a_t1.jpg'); save('B09a',b[30:30+796,1400:2816]); b=load('B10a_t2.jpg'); save('B10a',b[470:470+821,640:640+1460])
b=load('E18a_t1.jpg'); save('E18a',b[90:90+1001,0:1780])
save('B03a',load('B03a_t2.jpg')); save('D03c',load('D03c_t1.jpg'))
b=load('A13a_t2.jpg')[:1100,430:2386]; b=cv2.resize(b,(2816,1584)); glow(b,1408,330,300,.95); row(b,720,1560,(395,1071,1747,2423)); save('E18b',b)
b=load('D03b_t1.jpg'); glow(b,1408,250,230,.95); row(b,330,640,(790,1130,1690,2030)); save('E19a',b)
b=load('D03b_t2.jpg'); b=b*.8; glow(b,1500,230,230,1.); row(b,400,720,(760,1180,1820,2240)); save('F22a',b)
b=load("E04b_t1.jpg"); shade(b,960,1530,330,45); put(b,fi,fa,(330,0,780,1584),1120,900,1540,1.03,(.95,1.0,1.06)); save('E20a',b)
b=load("A28a_t1.jpg"); shade(b,820,1550,320,45); put(b,fi,fa,(330,0,780,1584),1050,760,1560,1.0); save('B02a',b)
P1=(1240,0,1576,1584); P2=(1040,0,1776,1584)
def por(name,bg,im,al,box,flip=False,br=1.0,tint=None,cx=None):
    b=soft(bg,9); w=box[2]; put(b,im,al,box,1584,cx or (box[0]+w/2 if not flip else 2816-box[0]-w/2),1584,br,tint,flip); save(name,b)
por('A01b',cv2.resize(load('E04b_t1.jpg')[:700,700:1944],(2816,1584)),p1,a1,P1,br=1.08)
save('A03a',load('REF-EZEKIEL_t1.jpg')[0:1584-342,2816-2208:]) if False else por('A03a',load('A04a_t1.jpg')[:1100,:1956] if False else cv2.resize(load('A24a_t1.jpg')[:300,:533],(2816,1584)),p1,a1,P1)
por('A28b',load('A04b_t1.jpg'),p2,a2,P2,br=1.12,tint=(.9,1.0,1.1))
por('B08a',cv2.resize(load('A28a_t2.jpg')[100:600,300:1189],(2816,1584)),p2,a2,P2,flip=True)
por('C17b',cv2.resize(load('C17a_t1.jpg')[300:900,1500:2567],(2816,1584)),p1,a1,P1,flip=True,br=1.05)
por('D01a',np.full((1584,2816,3),(18,26,38),np.float32)+cv2.resize(load('D12a_t1.jpg')[:500,:889],(2816,1584))*.5,p1,a1,P1,br=.88,tint=(.85,.97,1.05))
por('C16a',cv2.resize(load('A28a_t1.jpg')[0:270,1000:1480],(2816,1584))*.6,p2,a2,P2,br=.8,tint=(1.12,1.0,.88))
por('C01a',cv2.resize(load('A28a_t2.jpg')[60:760,1500:2744],(2816,1584)),p1,a1,P1,flip=True)
por('F24a',cv2.resize(load('F23a_t2.jpg')[900:1400,0:889],(2816,1584)),p2,a2,P2,flip=True,br=.95)

