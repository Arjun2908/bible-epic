"""Covers, places to look, portraits and the ribbon for the 27 parts of December 2026 (choosenew.json, chosen by eye). Adds to app/web/art; what was there stays."""
import json,os,io,sys,base64,colorsys,numpy as np
from PIL import Image
E=os.environ.setdefault('EPIC','/tmp/wt/app'); os.environ.setdefault('WORK','/home/claude/app/work'); sys.path[:0]=[E+'/app/data']
import epic,hi
OUT=E+'/app/web/art/'; D=json.load(open('newdata.json')); C=json.load(open('choosenew.json')); X=json.load(open('coverx.json')) if os.path.exists('coverx.json') else {}
FACE={'ezra':('s07e03b',48),'esther':('s07e03f',42),'mordecai':('s07e03f',27),'nehemiah':('s07e04a',10)}
foc=lambda u:json.load(open(f'foc/{u}.json'))
def art(u,k): return Image.open(io.BytesIO(hi.original(u,next(a for a,i in epic.tiles(u).items() if i==k)))).convert('RGB')
def cut(im,x,rat,w,h): cw=im.height*rat; c=min(max(x*im.width,cw/2),im.width-cw/2); return im.crop((int(c-cw/2),0,int(c+cw/2),im.height)).resize((w,h),Image.LANCZOS)
def dark(im): a=np.asarray(im.resize((40,80)),float)[44:].reshape(-1,3); m=a.mean(0); h,l,s=colorsys.rgb_to_hls(*(m/255)); s=min(.42,max(.16,s*.95)); r=colorsys.hls_to_rgb(h,.085,s); return [round(v*255) for v in r]
ui=json.load(open(OUT+'ui.json')); look=json.load(open(OUT+'look.json'))
for u,k in C.items():
    s=max([s for s in D[u]['shots'] if s[2]==k],key=lambda s:s[1]-s[0]); f=foc(u); x=X.get(u,f[k][0]); c=cut(art(u,k),x,720/1560,640,1387); c.save(f'{OUT}c/{u}.webp',quality=52,method=6)
    ui['units'][u]=dict(k=k,x=x,t=round(s[0]+.25,2),e=round(s[1]-.1,2),c=dark(c)); assert len(f)==len(D[u]['tiles']),u
    look[u]=base64.b64encode(bytes(v for r in f for v in (round(r[0]*250),255 if r[1]<0 else round(r[1]*250)))).decode()
PE=json.load(open(E+'/app/data/tables/people.json')); B={x['id']:x for x in PE}
for p,(u,k) in FACE.items():
    im=art(u,k); q=foc(u)[k]; c=cut(im,q[4],720/1560,640,1387); c.save(f'{OUT}p/{p}.webp',quality=52,method=6); ui['people'][p]=dict(u=u,k=k,c=dark(c))
    s=int(min(im.height,q[3]*im.width*2.1)); cx,cy=q[4]*im.width,q[5]*im.height; x0=int(min(max(cx-s/2,0),im.width-s)); y0=int(min(max(cy-s*.5,0),im.height-s)); fn=f'refs/FACE-{p.upper()}.jpg'
    os.makedirs(E+'/refs',exist_ok=True); im.crop((x0,y0,x0+s,y0+s)).resize((640,640),Image.LANCZOS).save(E+'/'+fn,quality=90); B[p]['faces']=[[fn,0,0,640]]
open(E+'/app/data/tables/people.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in PE)+'\n]\n')
ui['people']={x['id']:ui['people'][x['id']] for x in PE if x['id'] in ui['people']}; order=[u for p in epic.P for u in p['units'] if u in ui['units']]; ui['units']={u:ui['units'][u] for u in order}
json.dump(ui,open(OUT+'ui.json','w'),separators=(',',':')); json.dump({u:look[u] for u in order},open(OUT+'look.json','w'),separators=(',',':'))
s=Image.new('RGB',(37*60,((len(order)+36)//37)*136))
for i,u in enumerate(order): c=Image.open(f'{OUT}c/{u}.webp').convert('RGB').crop((0,60,720,1120)); w=c.height*60//136; s.paste(c.crop((320-w//2,0,320+w//2,c.height)).resize((60,136),Image.LANCZOS),(i%37*60,i//37*136))
s.save(OUT+'ribbon.webp',quality=62,method=6); print(len(order),len(ui['people']))
S=Image.new('RGB',(12*165,360*-(-(len(C)+4)//12)))
for i,f in enumerate([f'{OUT}c/{u}.webp' for u in C]+[f'{OUT}p/{p}.webp' for p in FACE]): S.paste(Image.open(f).convert('RGB').resize((162,351)),(i%12*165,i//12*360))
S.save('cn.jpg',quality=90)
F=Image.new('RGB',(4*200,200)); [F.paste(Image.open(E+f'/refs/FACE-{p.upper()}.jpg').resize((196,196)),(i*200,0)) for i,p in enumerate(FACE)]; F.save('fn.jpg')
