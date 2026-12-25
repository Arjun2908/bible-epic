"""Ezekiel and the man like bronze set from their sheets into paintings of this unit (pipeline/compose); nothing generated."""
import sys; sys.path.insert(0,'/tmp/claude-0'); from scene import *
U='s07e01d'; A=U+'/'; E,Z='EZEKIEL','MAN-LIKE-BRONZE'
def P(n,p,src,crop=None,dark=.75,br=.92,tint=None,blur=13): b=bg(src,crop,dark,blur); port(b,p,1300,'R',br,tint); out(U,n,b)
def M(n,p,h,x,y,src,crop=None,dark=1.0,br=.92,tint=None,blur=1.5): b=bg(src,crop,dark,blur); man(b,p,h,x,y,br=br,tint=tint); out(U,n,b)
def water(b,src,y0,soft=26):      # the picture itself again in front of the legs below the water line
    y,x=np.mgrid[0:H0,0:W0].astype(np.float32); m=np.clip((y-(y0+7*np.sin(x/33)+4*np.sin(x/11)))/soft,0,1); front(b,src,lambda:m*.93)
P('EZ1',E,A+'C01b_t1',None,.75,.9)
b=bg(A+'E02b_t1',None,1,1); man(b,Z,880,1700,1330,br=.98); out(U,'BRONZE',b)
P('BRONZEF',Z,A+'F01a_t1',None,.75,.98)
b=bg(A+'E02b_t1',None,1,1); man(b,Z,900,1650,1335,br=.98); man(b,E,860,780,1335,br=.85); out(U,'GATE2',b)
P('EZGLORY',E,A+'E02a_t1',None,.95,.98,(1.1,1,.85),12)
for n,y0 in(('ANKLE',1205),('KNEE',1080),('WAIST',860)):
    s=bg(A+'F07a_t1',(.22,.42,.58),1,1); b=s.copy(); man(b,E,960,1180,1290,br=.95,tint=(1.03,1,.93),shadow=False); water(b,s,y0); out(U,n,b)
M('BANK',E,1080,560,1500,A+'F09b_t1',None,1,.97,(1.04,1,.92))
b=bg(A+'F09b_t1',None,1,1.5); man(b,E,1080,520,1500,br=.97,tint=(1.04,1,.92)); man(b,Z,1100,1050,1500,br=1.0); out(U,'BANK2',b)
sheet()
