"""The painted ground of the land: three pictures, web/map/near.webp (the Holy Land), mid.webp (Egypt to Syria) and wide.webp (Rome to Babylon).
Shapes: Natural Earth 1:10m, public domain. Paint: small scraps cut from our own landscape paintings (no people), laid stroke by stroke.
No height data is used. The hills are an impression of well-known ranges, listed in HILLS; they are not a measurement.
Modern water is left out: reservoirs, canals and salt pans. The Dead Sea is drawn as one basin.
usage: nice python3 map.py NE_GEOJSON_DIR PAINTINGS_DIR LANDSCAPES.json OUT_DIR [near|mid|wide]
LANDSCAPES.json is made by  python3 map.py --landscapes SITE_DIR LANDSCAPES.json"""
import json,sys,re,math,os
import numpy as np, cv2
cv2.setNumThreads(2)

# ---------- the frames: web/src/land.js holds the same numbers ----------
FRAMES={'wide':dict(lon=(5,55),lat=(17,50.5),ppd=48),'mid':dict(lon=(29,41.5),lat=(27.4,36.4),ppd=160),'near':dict(lon=(33.2,37.4),lat=(29.9,34.1),ppd=470)}
merc=lambda lat:np.degrees(np.log(np.tan(np.pi/4+np.radians(lat)/2)))

# ---------- which water is old ----------
LAKES={'Sea of Galilee','Dead Sea','Lake Van','Lake Urmia','Lake Tuz','Lake Sevan','Eğirdir','Beyşehir','Lago di Garda','Lago di Bracciano','Syvash'}
RIVERS={'Nile':2.6,'Rosetta Branch':1.7,'Damietta Branch':1.7,'Jordan':1.5,'Euphrates':2.2,'Al Furat':2.2,'Firat':1.9,'Tigris':2.2,'Dicle':1.7,'Shatt al Arab':2.6,'Danube':2,'Bratul Chillia':1.5,'Po':1.4,'Tevere':1.1,'Evros':1.1,'Strymnas':1,'Haliacmon':1,'Sakarya':1.1,'Kiz?lirmak':1.3,'Byk Menderes':1.1,'Orontes':1,'Asi':1,'Ceyhan':1,'Seyhan':1,'Aras':1.1,'Kura':1.1,'Karun':1.2,'Karkheh':1,'Murat':1.1,'Khabur':1,'Balikh':1}

# ---------- hills: [height, half width in degrees, snow 0-1, points] ----------
HILLS={'wide':[
 [1,.62,.35,(30,36.8),(31.5,36.9),(33,36.8),(34.5,37.3),(35.8,37.9),(37.5,38.1),(39.5,38.3),(41.5,38.3),(43.6,37.7)],[.75,.45,.1,(31,41),(34,41.4),(37,40.7),(40,40.7),(42,41.1)],[1.35,.24,1,(44.3,39.7),(44.32,39.72)],[.7,1,.15,(39.5,39.6),(42,39.6),(44,39.2)],
 [1.1,.75,.3,(44.5,36.8),(46,35.2),(47.5,33.9),(49.5,32.3),(51.5,30.4),(54.5,28.6)],[1.4,.5,.9,(39,44),(42,43.3),(45,42.6),(48.2,41)],[1,.38,.4,(48.6,37.3),(51,36.1),(55,36.6)],
 [.8,.4,.1,(20.8,40.7),(21.5,39),(22.2,38),(22.3,37)],[1,.13,.5,(22.35,40.08),(22.36,40.1)],[.75,.5,.1,(14.5,45.6),(16.5,44.1),(18.5,43.1),(20.2,42)],[.7,.28,.1,(22.7,43.3),(25,42.75),(27,42.8)],[.7,.36,.1,(23.5,41.7),(25,41.6)],[.9,.5,.2,(22.8,45.4),(25.5,45.5),(26.3,47),(24.2,48.3)],
 [1.5,.7,1,(6,44.8),(7.5,46),(11,46.7),(14,47.1)],[.8,.36,.1,(8.8,44.4),(11,44.1),(13,42.8),(14.2,41.8),(15.8,40.6),(16.3,39.2)],[1,.14,.5,(15,37.75),(15.01,37.76)],[.45,.6,0,(27.6,38.5),(29.6,38.7)],[.7,.12,.1,(23.9,35.3),(24.8,35.2),(25.5,35.1)],[.6,.2,0,(32.8,34.95),(33,34.9)],
 [.95,.16,.6,(35.62,33.5),(36.15,34.35)],[.85,.15,.4,(35.85,33.4),(36.5,34.1)],[.6,.2,0,(36.1,36.2),(36.6,37)],[.42,.17,0,(35.3,32.5),(35.2,31.9),(35,31.2)],[.55,.24,0,(35.8,32.4),(35.75,31.2),(35.5,30.3),(35.4,29.5)],[1,.42,0,(33.8,28.8),(34.1,28.3)],[.6,.5,0,(32.8,28),(33.6,26.6),(34.4,25),(35.6,23),(36.6,20)],[.8,.65,0,(35.6,28.2),(37,26.5),(38.8,24),(40,21.5),(42,18.4),(43,16)],[.6,.5,0,(7,35.6),(9.5,36)],[.35,.4,0,(21,32.5),(22.3,32.7)]],
'near':[
 [1.15,.115,.55,(35.5,33.3),(35.62,33.55),(35.85,33.85),(36.1,34.15)],[1.5,.085,1,(35.83,33.4),(35.9,33.46)],[.95,.12,.35,(35.95,33.5),(36.3,33.85),(36.6,34.15)],
 [.62,.15,0,(35.22,33.12),(35.42,32.97)],[.34,.12,0,(35.25,32.78),(35.45,32.74)],[.4,.026,0,(35.39,32.687),(35.392,32.688)],[.62,.05,0,(34.99,32.8),(35.08,32.69),(35.17,32.6)],[.5,.05,0,(35.39,32.5),(35.45,32.42)],
 [.78,.135,0,(35.27,32.42),(35.26,32.15),(35.24,31.92),(35.19,31.72),(35.09,31.5),(34.98,31.28)],[.24,.1,0,(35,31.95),(34.93,31.65),(34.86,31.45)],[.55,.2,0,(34.85,30.95),(34.7,30.6),(34.7,30.25),(34.8,29.8)],
 [.5,.16,0,(35.83,33.12),(35.82,32.9)],[.8,.145,0,(35.78,32.5),(35.76,32.25),(35.78,32.05)],[.78,.14,0,(35.8,31.85),(35.76,31.5),(35.73,31.1)],[1.05,.12,0,(35.62,30.85),(35.53,30.45),(35.45,30.1),(35.4,29.7)],[.7,.17,.1,(36.62,32.78),(36.78,32.55)],[.5,.25,0,(33.8,30.1),(34.2,29.7)]]}
HILLS['mid']=[h for h in HILLS['wide'] if h[3][0]>30 and not (33<h[3][0]<36.5 and 31<h[3][1]<36) and h[3]!=(35.8,32.4)]+[h for h in HILLS['near'] if h[3]!=(33.8,30.1)]+[[.95,.13,0,(35.4,29.8),(35.25,29.2),(35,28.4)]]
RIFT=[(35.62,33.25),(35.6,32.9),(35.56,32.5),(35.53,32),(35.48,31.5),(35.42,31),(35.25,30.5),(35.05,29.8)] # the Jordan valley, sunk between two walls

class Frame:
    def __init__(s,name):
        f=FRAMES[name]; s.name=name; s.p=f['ppd']; (s.x0,s.x1),(a,b)=f['lon'],f['lat']; s.y0,s.y1=merc(b),merc(a); s.w=round((s.x1-s.x0)*s.p); s.h=round((s.y0-s.y1)*s.p)
    def xy(s,P): P=np.asarray(P,float); return np.stack([(P[:,0]-s.x0)*s.p,(s.y0-merc(np.clip(P[:,1],-80,84)))*s.p],1)

def noise(rng,h,w,cell,octaves=5,ridged=False):
    out=np.zeros((h,w),np.float32); a=1; t=0
    for o in range(octaves):
        c=max(2,cell/2**o); g=rng.random((int(h/c)+4,int(w/c)+4)).astype(np.float32); n=cv2.resize(g,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC); oy,ox=int(c),int(c); n=n[oy:oy+h,ox:ox+w]
        if n.shape!=(h,w): n=cv2.resize(n,(w,h))
        if ridged: n=1-np.abs(2*n-1)
        out+=a*n; t+=a; a*=.55
    return out/t
def near_line(F,pts,scale=4): # distance in degrees to a line, and how far along it
    m=np.full((F.h//scale+1,F.w//scale+1),255,np.uint8); cv2.polylines(m,[np.round(F.xy(pts)/scale).astype(np.int32)],False,0,1); d=np.minimum(cv2.distanceTransform(m,cv2.DIST_L2,5),9999)*scale/F.p; return cv2.resize(d,(F.w,F.h),interpolation=cv2.INTER_LINEAR)
def rings(g):
    if not g: return
    for poly in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']): yield poly
def lines(g):
    if not g: return
    for l in ([g['coordinates']] if g['type']=='LineString' else g['coordinates']):
        if len(l)>1: yield l
def fill(F,m,polys,val=255):
    S=m.shape[0]//F.h
    for poly in polys:
        P=[F.xy([q[:2] for q in r]) for r in poly if len(r)>2]
        if P and P[0][:,0].max()>-50 and P[0][:,0].min()<F.w+50 and P[0][:,1].max()>-50 and P[0][:,1].min()<F.h+50: cv2.fillPoly(m,[np.round(np.clip(p,-4000,F.w+4000)*S*16).astype(np.int32) for p in P],val,cv2.LINE_AA,4)

def shapes(F,NE):
    rd=lambda n:json.load(open(f'{NE}/ne_10m_{n}.geojson'))['features']; S=3 if F.name!='mid' else 2; m=np.zeros((F.h*S,F.w*S),np.uint8)
    for q in rd('land'): fill(F,m,rings(q['geometry']))
    canal=np.zeros_like(m); cv2.polylines(canal,[np.round(F.xy([(32.56,29.98),(32.55,30.2),(32.4,30.4),(32.31,30.6),(32.32,31),(32.33,31.24)])*S).astype(np.int32)],False,255,int(.1*F.p*S)); m=np.maximum(m,canal) # no Suez Canal
    lake=np.zeros_like(m); dead=[]
    for q in rd('lakes'):
        n=q['properties'].get('name')
        if n not in LAKES: continue
        P=list(rings(q['geometry']))
        if n=='Dead Sea': dead+=[p for poly in P for p in poly[0]]; 
        fill(F,lake,P)
    # one basin: the two modern halves, joined through the Lisan strait on the western side
    
    if dead: fill(F,lake,[[[(35.385,31.40),(35.53,31.40),(35.50,31.33),(35.468,31.27),(35.475,31.21),(35.52,31.19),(35.545,31.12),(35.53,31.04),(35.47,30.99),(35.41,31.0),(35.375,31.08),(35.37,31.2),(35.372,31.3)]]])
    river=np.zeros((F.h*S,F.w*S),np.uint8); nile=np.full((F.h,F.w),255,np.uint8); k={'wide':1.15,'mid':2.4,'near':5}[F.name]
    for q in rd('rivers_lake_centerlines'):
        n=(q['properties'].get('name') or '')
        if n not in RIVERS: continue
        for l in lines(q['geometry']):
            P=F.xy([a[:2] for a in l]); 
            if P[:,0].max()<0 or P[:,0].min()>F.w or P[:,1].max()<0 or P[:,1].min()>F.h: continue
            cv2.polylines(river,[np.round(P*S*16).astype(np.int32)],False,255,max(1,round(RIVERS[n]*k*S*.62)),cv2.LINE_AA,4)
            if n in('Nile','Rosetta Branch','Damietta Branch','Jordan','Euphrates','Al Furat','Tigris','Shatt al Arab','Karun','Karkheh','Dicle','Orontes','Asi'): cv2.polylines(nile,[np.round(P).astype(np.int32)],False,0,1)
    dn=lambda x:cv2.resize(x,(F.w,F.h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    return dn(m),dn(lake),dn(river),cv2.distanceTransform(nile,cv2.DIST_L2,5)/F.p

def lonlat(F):
    lon=np.linspace(F.x0,F.x1,F.w,dtype=np.float32)[None].repeat(F.h,0); y=np.linspace(F.y0,F.y1,F.h); lat=np.degrees(2*np.arctan(np.exp(np.radians(y)))-np.pi/2).astype(np.float32)[:,None].repeat(F.w,1); return lon,lat
def blob(lon,lat,x,y,rx,ry): return np.exp(-(((lon-x)/rx)**2+((lat-y)/ry)**2))

def relief(F,rng):
    z=np.zeros((F.h,F.w),np.float32); snow=z.copy(); near=F.name=='near'; mid_=F.name=='mid'; warp=(noise(rng,F.h,F.w,F.p*(.3 if near else .5 if mid_ else 1.4),4)-.5)
    ridge=noise(rng,F.h,F.w,F.p*(.13 if near else .24 if mid_ else .75),5,True)
    for h,wd,sn,*pts in HILLS[F.name]:
        d=near_line(F,pts)+warp*wd*.9; g=np.exp(-(np.maximum(d,0)/wd)**2); z=np.maximum(z,h*g*(.45+.75*ridge)); snow=np.maximum(snow,sn*g*(ridge>.0)*ridge)
    lon,lat=lonlat(F); fine=noise(rng,F.h,F.w,F.p*(.085 if near else .18 if mid_ else .5),5,True)
    if near or mid_: rough=.1+.26*blob(lon,lat,35.3,32.4,.35,1.1)+.22*blob(lon,lat,35.8,32,.25,1.6)+.2*blob(lon,lat,34.8,30.4,.5,.5)+mid_*(.3*blob(lon,lat,33.9,28.7,.8,.8)+.25*blob(lon,lat,36,29,1.2,2.5)+.25*blob(lon,lat,32.6,28.4,.6,1.4)+.2*blob(lon,lat,37,36.6,3,.8))
    else: rough=.05+.5*blob(lon,lat,33,38.8,9,2)+.45*blob(lon,lat,22,40,3.5,4)+.45*blob(lon,lat,49,34,6,4)+.3*blob(lon,lat,12.5,43,3,3)+.2*blob(lon,lat,35.8,32,1,3)+.3*blob(lon,lat,25,46.5,4,2.5)+.15*blob(lon,lat,36,24,5,5)
    z+=rough*fine
    if near or mid_: z-=.34*np.exp(-(near_line(F,RIFT)/.062)**2)
    return z,snow

C=lambda *a:np.array(a,np.float32)
def mixc(a,b,t): return a+(b-a)*np.clip(t,0,1)[...,None]
def colours(F,land,lake,river,rd,rng):
    lon,lat=lonlat(F); near=F.name=='near'; mid_=F.name=='mid'; z,snow=relief(F,rng); n1=noise(rng,F.h,F.w,F.p*(.35 if near else .8 if mid_ else 2),5); n2=noise(rng,F.h,F.w,F.p*(.07 if near else .17 if mid_ else .5),4)
    # how green the land is: rain from the sea in the north and west, desert in the south and east, gardens by the great rivers
    def close(): g=.36+.66*np.clip((lat-31.2)/1.5,0,1)-.75*np.clip((lon-35.95)/.75,0,1)*np.clip((33.6-lat)/.8,.2,1); g-=.62*blob(lon,lat,35.4,31.55,.13,.36); g-=.3*np.clip((31.3-lat)/.7,0,1); g+=.6*np.exp(-(rd/.04)**2)*(lat>31.75); g+=.3*blob(lon,lat,35.3,32.6,.22,.1); g+=.3*blob(lon,lat,36.3,33.5,.16,.12); g+=.2*np.clip((35.0-lon)/.4,0,1)*(lat>31.4); return g
    def far(): g=np.clip((lat-32.5)/6,0,1)*.95+.85*blob(lon,lat,35.4,33.4,.8,2)-.45*blob(lon,lat,33,38.6,2.6,1)-.5*blob(lon,lat,41,34.6,4,1.8)-.55*np.clip((lon-46)/4,0,1)*np.clip((37-lat)/2,0,1); g+=1.5*np.exp(-(rd/.24)**2)*(lat<38)+.55*blob(lon,lat,44.6,32.6,1.6,1.2)*np.exp(-(rd/.7)**2); g+=1.5*blob(lon,lat,31.1,30.95,.85,.6)*(lat>29.9); g+=.35*blob(lon,lat,21.7,32.7,1,.35)+.4*blob(lon,lat,9.5,36.7,2.5,.8)+.5*blob(lon,lat,33.1,34.9,1,.45)+.45*blob(lon,lat,36.1,35.6,.55,1.2); return g
    if near: g=close()
    elif mid_: k=np.clip(np.minimum(np.minimum(lon-33.6,37.2-lon)/.8,np.minimum(lat-30.2,34.2-lat)/.7)+.6,0,1); k=k*k*(3-2*k); g=close()*k+far()*(1-k)
    else: g=far()
    g=np.clip(g+(n1-.5)*.75+(n2-.5)*.3,0,1)
    # light from the upper left, as in the paintings
    zz=cv2.GaussianBlur(z,(0,0),1.6 if near else 1.1); gy,gx=np.gradient(zz*F.p*(.15 if near else .24 if mid_ else .55)); sh=gx*.68+gy*.68; lit=np.clip(.5+.5*sh/np.sqrt(1+gx*gx+gy*gy)*1.25,0,1)
    sand=mixc(C(92,62,38),C(178,134,80),lit*1.85); sand=mixc(sand,C(233,197,136),(lit-.52)*2.3)
    grn=mixc(C(32,37,24),C(92,98,48),lit*1.85); grn=mixc(grn,C(186,176,98),(lit-.52)*2.2)
    rock=mixc(C(48,36,28),C(134,103,72),lit*1.85); rock=mixc(rock,C(222,190,146),(lit-.52)*2.2)
    L=mixc(sand,grn,np.clip((g-.12)*1.35,0,1)*.92); L=mixc(L,rock,np.clip((z-.5)*1.5,0,.75)); L=mixc(L,mixc(C(128,140,146),C(255,248,232),lit*1.6),np.clip((snow-.36)*5,0,.97)); 
    big=noise(rng,F.h,F.w,F.p*(1.1 if near else 2.6 if mid_ else 7),4); mid=noise(rng,F.h,F.w,F.p*(.22 if near else .5 if mid_ else 1.5),4); val=np.clip(.96+.75*(big-.5)+.5*(mid-.5),.62,1.3); L*=val[...,None]; L=mixc(L,L*C(1.1,.98,.8),(big-.5)*3); L=mixc(L,L*C(.86,.95,1.0),(.45-mid)*2.5)
    # water: deep green-blue out at sea, pale and warm against the shore
    water=np.maximum(1-land,lake); wm=(water>.5).astype(np.uint8); ds=cv2.distanceTransform(wm,cv2.DIST_L2,5)/F.p; r=(.05 if near else .12 if mid_ else .34)*(.6+.9*n1)
    Wt=mixc(C(148,164,138),C(62,104,100),ds/(r*.55)); Wt=mixc(Wt,C(27,62,66),(ds-r*.45)/(r*2.2)); Wt=mixc(Wt,C(17,42,48),(ds-r*2)/(r*7)); sw=noise(rng,F.h,F.w,F.p*(.5 if near else 1.1 if mid_ else 2.6),4); sw=cv2.resize(cv2.resize(sw,(F.w,F.h//3)),(F.w,F.h)); Wt=Wt*np.clip(.55+.95*sw,.7,1.35)[...,None]; Wt=mixc(Wt,C(96,122,104),np.clip((sw-.55)*1.6,0,.35))
    dl=cv2.distanceTransform(1-wm,cv2.DIST_L2,5)
    return L,Wt,water,lit,z,dl,ds

# ---------- paint: scraps of our own landscapes ----------
def scraps(PD,LS,rng,n=5200,s=56):
    o=json.load(open(LS)); rng.shuffle(o); out=[]; mean=[]; ang=[]
    for u,k in o:
        im=cv2.imread(f'{PD}/{u}/{k}.webp')
        if im is None: continue
        im=im[...,::-1].astype(np.float32); G=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32); H,W=G.shape
        for _ in range(14):
            y,x=int(rng.integers(0,H-s)),int(rng.integers(0,W-s)); p=im[y:y+s,x:x+s]; q=G[y:y+s,x:x+s]; low=cv2.GaussianBlur(q,(0,0),9); fine=q-low
            if low.std()>13 or not 5<fine.std()<15 or np.abs(fine).max()>58 or (p.reshape(-1,3)/(q.reshape(-1,1)+8)).std(0).max()>.16: continue # brushwork, not a thing you could recognise
            gx,gy=cv2.Sobel(q,5,1,0),cv2.Sobel(q,5,0,1); a=.5*math.atan2(2*(gx*gy).mean(),(gx*gx-gy*gy).mean())+math.pi/2
            pl=np.dstack([cv2.GaussianBlur(p[...,c],(0,0),12) for c in range(3)]); out.append(p-pl); mean.append(pl.mean((0,1))); ang.append(a)
        if len(out)>=n: break
    print('scraps',len(out)); return np.array(out,np.float32),np.array(mean),np.array(ang)
def brushes(rng,s=56,n=24):
    B=[]
    yy,xx=np.mgrid[0:s,0:s].astype(np.float32); u=(xx-s/2)/(s/2); v=(yy-s/2)/(s/2)
    for _ in range(n):
        br=cv2.GaussianBlur(rng.random((s,1)).astype(np.float32),(1,0) if 0 else (1,3),0).repeat(s,1); edge=.40+.12*rng.random(); ends=.84+.3*(br-.5); a=np.clip((edge-np.abs(v+.08*np.sin(u*2+rng.random()*6)))*9,0,1)*np.clip((ends-np.abs(u))*6,0,1)*(.55+.6*br); B.append(np.clip(a,0,1))
    return B
def paint(T,flow,lib,br,rng,sizes,gain=1.0,start=None,busy=None):
    P,M,A=lib; h,w=T.shape[:2]; cvs=T.copy() if start is None else start; Ml=M.mean(1); order=np.argsort(Ml); sm=Ml[order]; thick=np.zeros((h,w),np.float32)
    for size,cover,al in sizes:
        n=int(h*w/(size*size)*cover); xs=rng.random(n)*w; ys=rng.random(n)*h; Tb=cv2.GaussianBlur(T,(0,0),size*.14)
        if busy is not None and size==sizes[-1][0]: keep=rng.random(n)<.1+busy[np.minimum(ys.astype(int),h-1),np.minimum(xs.astype(int),w-1)]; xs,ys=xs[keep],ys[keep]
        for x,y in zip(xs,ys):
            xi,yi=min(w-1,int(x)),min(h-1,int(y)); t=Tb[yi,xi]; j=np.searchsorted(sm,t.mean()); i=order[int(np.clip(j+rng.integers(-260,260),0,len(sm)-1))]; f=flow[yi,xi]+rng.normal(0,.22); S=int(size*1.5)|1; k=size/56; R=S/2
            def rot(a): c,s_=math.cos(a)*k,math.sin(a)*k; return np.array([[c,-s_,R-28*c+28*s_],[s_,c,R-28*s_-28*c]],np.float32)
            x0,y0=int(x-R),int(y-R); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(w,x0+S),min(h,y0+S)
            if X1<=X0 or Y1<=Y0: continue
            tex=cv2.warpAffine(P[i],rot(f-A[i]),(S,S),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); m=cv2.warpAffine(br[rng.integers(len(br))],rot(f),(S,S),flags=cv2.INTER_LINEAR)
            sl=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0)); a=(m[sl]*al)[...,None]; q=t*(1+rng.normal(0,.055)+rng.normal(0,.03,3))+tex[sl]*gain*(.5+t.mean()/150)
            cvs[Y0:Y1,X0:X1]=cvs[Y0:Y1,X0:X1]*(1-a)+q*a; thick[Y0:Y1,X0:X1]=thick[Y0:Y1,X0:X1]*(1-a[...,0])+a[...,0]*(m[sl]*.6+tex[sl].mean(2)/40)
    return cvs,thick

def make(name,NE,PD,LS,OUT):
    rng=np.random.default_rng(dict(wide=7,mid=5,near=11)[name]); F=Frame(name); near=name=='near'; mid_=name=='mid'; print(name,F.w,F.h,flush=True)
    land,lake,river,rd=shapes(F,NE); L,Wt,water,lit,z,dl,ds=colours(F,land,lake,river,rd,rng); lib=scraps(PD,LS,rng); br=brushes(rng)
    zs=cv2.GaussianBlur(z,(0,0),7 if near else 4); gy,gx=np.gradient(zs); fl=np.arctan2(gx,-gy); weak=np.hypot(gx,gy)<np.percentile(np.hypot(gx,gy),25); turn=(noise(rng,F.h,F.w,F.p*(.8 if near else 2 if mid_ else 5),3)-.5)*5+.3; fl=np.where(weak,turn,fl); busy=np.clip(cv2.GaussianBlur(np.hypot(*np.gradient(lit)),(0,0),6)*(26 if near else 14)+(dl<9)*.6,0,1) # strokes follow the slope
    # near a shore the water runs along it; far out it lies flat
    d=cv2.GaussianBlur(ds.astype(np.float32),(0,0),9); gy,gx=np.gradient(d); fw=np.arctan2(gx,-gy); r=.09 if near else .2 if mid_ else .5; nz=noise(rng,F.h,F.w,F.p*(.4 if near else 1 if mid_ else 2.5),3); fw=np.where(ds<r,fw,.12+(nz-.5)*1.1)
    print('land strokes',flush=True); PL,t1=paint(L,fl,lib,br,rng,[(120,2.4,.95),(66,2,.9),(36,1.7,.85),(20,3,.85)] if near else [(84,2.4,.95),(44,2,.9),(24,1.5,.85),(13,3.2,.85)],1.3,busy=busy)
    print('water strokes',flush=True); PW,t2=paint(Wt,fw,lib,br,rng,[(110,2.2,.95),(58,2,.85),(34,.9,.6)] if near else [(72,2.2,.95),(36,2,.85),(20,.9,.6)],1.05)
    e=noise(rng,F.h,F.w,9,3)-.5; soft=cv2.GaussianBlur(water,(0,0),1.1); m=np.clip((soft-.5+e*.35)*3.2+.5,0,1); im=PL*(1-m[...,None])+PW*m[...,None]; th=t1*(1-m)+t2*m
    # the shore: a broken line of thick light paint on the water side, a little shade on the land side
    px=1.6 if near else 1; foam=np.exp(-((ds*F.p-2.2*px)/(1.5*px))**2)*np.clip((noise(rng,F.h,F.w,26*px,3)-.36)*4,0,1)*m; im=im*(1-.62*foam[...,None])+C(226,217,184)*.62*foam[...,None]; im*=(1-.34*np.exp(-(dl/(3.4*px))**2)*(1-m))[...,None]
    rv=np.clip(cv2.GaussianBlur(river,(0,0),.7)*1.25,0,1)*(1-m)*(.72+.5*(noise(rng,F.h,F.w,18,3))); rv=np.clip(rv,0,1); bank=cv2.GaussianBlur(river,(0,0),2.4 if near else 1.5)*(1-m); im*=(1-.4*bank)[...,None]; rc=np.where((nz>.5)[...,None],C(92,134,128),C(132,162,146)); im=im*(1-rv[...,None])+(rc+(th[...,None]-.5)*24)*rv[...,None]
    # raking light over the thickness of the paint
    gy,gx=np.gradient(cv2.GaussianBlur(th.astype(np.float32),(0,0),.8)); im*=np.clip(1+(gx+gy)*.7,.7,1.4)[...,None]; im=np.clip(im,0,255)
    # edges: both pictures thin out until the bare ground shows
    H,W=F.h,F.w; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); ed=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))
    if name!='wide': a=np.clip((ed-10)/170+(noise(rng,H,W,90,4)-.5)*.9,0,1)*np.clip(ed/40,0,1); a=a*a*(3-2*a)
    else:
        a=np.clip((ed-14)/200+(noise(rng,H,W,120,4)-.5)*.8,0,1)*np.clip(ed/50,0,1); a=a*a*(3-2*a)
    from PIL import Image
    Image.fromarray(np.dstack([im,a*255]).astype(np.uint8),'RGBA').save(f'{OUT}/{name}.webp',quality=80,alpha_quality=60,method=6); print(name,os.path.getsize(f'{OUT}/{name}.webp'))

def landscapes(site,out):
    X=json.load(open(site+'/index.json')); L=[]
    for pi,p in enumerate(X['parts']):
        f=open(f'{site}/p/{pi}.webp','rb')
        for u in p['u']:
            if u[4]<0: continue
            f.seek(u[5]); d=json.loads(f.read(u[6])); L+=[[u[0],k] for k,t in enumerate(d['tiles']) if 'landscape with no human being' in t[0] and not t[2] and not re.search(r'house|town|city|room|wall|temple|ship|boat|star|night|fire|smoke',t[0])]
    json.dump(L,open(out,'w')); print(len(L),'landscapes')
if __name__=='__main__':
    if sys.argv[1]=='--landscapes': landscapes(*sys.argv[2:4])
    else:
        for n in sys.argv[5:] or ['wide','mid','near']: make(n,*sys.argv[1:5])
