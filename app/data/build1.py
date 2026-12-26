"""Atlases, micro mosaic and per-part data for every painting of the finished films."""
import json,glob,os,re,sys
from multiprocessing import Pool
from PIL import Image
R='/home/claude/bible-epic/'; O='/home/claude/app/site/'
P=json.load(open(R+'compile/parts.json')); P=[p for p in P if p['cut']=='story']+[p for p in P if p['cut']!='story']
for d in ('t','m','d'): os.makedirs(O+d,exist_ok=True)
TW,TH=320,134
def unit(u):
    e=json.load(open(R+f'episodes/{u}/episode.json')); sh=[x for x in e['shots']]; first={}; tiles=[]
    n=len(glob.glob(R+f'review/{u}/film_*.jpg')); assert n>=-(-len(sh)//30),(u,n,len(sh))
    for i,x in enumerate(sh):
        if x['art']=='END' or x['art'] in first: continue
        first[x['art']]=len(tiles); tiles.append((i,x['art']))
    N=len(tiles); C=8; at=Image.new('RGB',(C*TW,-(-N//C)*TH)); mid=[]; mic=[]; cur=None; ck=-1
    for k,(i,a) in enumerate(tiles):
        if i//30!=ck: ck=i//30; cur=Image.open(R+f'review/{u}/film_{ck+1:02d}.jpg').convert('RGB')
        c,r=(i%30)%5,(i%30)//5; f=cur.crop((c*484+2,r*274+2,c*484+478,r*274+201))
        t=f.resize((TW,TH),Image.LANCZOS); at.paste(t,((k%C)*TW,(k//C)*TH)); mid.append(t.resize((48,20),Image.BOX).tobytes()); mic.append(t.resize((6,3),Image.BOX).tobytes())
    at.save(O+f't/{u}.webp',quality=58,method=4)
    return u,N,first,b''.join(mid),b''.join(mic)
if __name__=='__main__':
    us=[u for p in P for u in p['units']]
    with Pool(2) as p: res=dict((r[0],r) for r in p.imap_unordered(unit,us))
    import pickle; pickle.dump({u:(r[1],r[2]) for u,r in res.items()},open('tiles.pkl','wb'))
    mic=b''
    for i,p in enumerate(P):
        b=b''.join(res[u][3] for u in p['units']); n=len(b)//(48*20*3); C=32; im=Image.new('RGB',(C*48,-(-n//C)*20))
        for k in range(n): im.paste(Image.frombytes('RGB',(48,20),b[k*2880:(k+1)*2880]),((k%C)*48,(k//C)*20))
        im.save(O+f'm/{i}.webp',quality=62,method=5); mic+=b''.join(res[u][4] for u in p['units'])
    n=len(mic)//54; C=150; im=Image.new('RGB',(C*6,-(-n//C)*3))
    for k in range(n): im.paste(Image.frombytes('RGB',(6,3),mic[k*54:(k+1)*54]),((k%C)*6,(k//C)*3))
    im.save(O+'m/all.webp',quality=80,method=6); print('tiles',n)
