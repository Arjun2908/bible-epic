"""Cyrus scenes and text cards of bridge01, made in code (pipeline/compose); nothing generated."""
import sys; sys.path.insert(0,'/tmp/claude-0'); from scene import *
from PIL import ImageFont,ImageFilter
U='bridge01'; C='CYRUS'; HC=(1.15,.95,.72)
hall=lambda d=1.0,bl=0: bg(hallclean(),(.18,.18,.80),d,bl,HC)
b=hall(); man(b,C,900,1500,1290,br=.95); out(U,'CYHALL',b)
b=hall(.75,14); port(b,C,1300,1500,.95); out(U,'CYF',b)
b=bg('s07e02a/B38a_t1',None,1,1.5); man(b,C,1100,1750,1500,br=.98,tint=(1.06,1,.9)); out(U,'CYCITY',b)
b=hall(.9); out(U,'THRONE',b)
b=hall(.45,4); out(U,'THRONED',b)
def card(name,src,crop,lines,dark=.34,blur=10,tint=None):
    b=bg(src,crop,dark,blur,tint); im=Image.fromarray(np.clip(b[:,:,::-1],0,255).astype(np.uint8)); F=ImageFont.truetype(ROOT+'assets/fonts/Cinzel[wght].ttf',104); F.set_variation_by_axes([500])
    y=600-75*len(lines)+0
    for i,l in enumerate(lines): 
        sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).text((W0//2,y+150*i),l.upper(),font=F,fill=255,anchor='mm'); im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(230,v*2))); ImageDraw.Draw(im).text((W0//2,y+150*i),l.upper(),font=F,fill=(246,238,218),anchor='mm')
    out(U,name,np.asarray(im)[:,:,::-1].astype(np.float32).copy())
bash=None
card('CARDEST','s07e02a/B38a_t1',None,['for such a time','as this'],.4,14,(.8,.85,1.1))
card('CARDMAL','s06e05h/C23a_t1',None,['see, He is coming'],.55,8)
sheet()
