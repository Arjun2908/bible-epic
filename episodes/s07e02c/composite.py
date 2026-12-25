import sys; sys.path.insert(0,'/tmp/claude-0'); from scene import *
import scene
_p=port
def port(b,n,h,cx,br=1.0,tint=None):
    if n=='DARIUS-MEDE': man(b,n,2300,1290,2330,'port',br,tint,False,False)
    else: _p(b,n,h,cx,br,tint)
U='s07e02c'; A='s07e02c/'; B2='s07e02a/'; D='DANIEL-OLD'; K='DARIUS-MEDE'
hall=lambda d=1.0,bl=0: bg(hallclean(),(.18,.18,.80),d,bl,(1.12,.95,.75))
b=hall(); man(b,K,900,1500,1290,br=.95); out(U,'KING',b)
b=hall(.75,14); port(b,K,1500,1650,.95); out(U,'KINGF',b)
b=hall(); man(b,K,860,1680,1240,br=.92); man(b,D,880,620,1330,br=.95); out(U,'DANKING',b)
b=hall(.75,14); port(b,D,1300,'R',.95); out(U,'DANF',b)
b=bg(B2+'B38a_t1',None,1,2); man(b,K,1000,1650,1340,br=.95,tint=(1.06,1,.88)); man(b,D,960,1080,1345,br=.97,tint=(1.06,1,.88)); out(U,'TERRACE',b)
b=bg(A+'A11a_t1',(.5,0,.36),1.05); out(U,'WINDOW',b)
b=bg(A+'A11a_t1',(.55,.1,.3),.8,25); glow(b,300,350,900,.6); port(b,D,1300,'R',.98,(1.1,1,.82)); out(U,'DANPRAY',b)
b=bg(B2+'B38a_t1',(0,0,.7),.75,14); port(b,K,1500,1650,.8,(1.1,.95,.85)); out(U,'KINGSUN',b)
b=bg(A+'A24b_t1',(0,.1,.62),1.05); man(b,D,760,520,1290,br=.75,tint=(1.0,.96,.95)); out(U,'DANHOLE',b)
b=bg(A+'A24b_t1',(0,.1,.62),1.0); man(b,K,820,2020,1330,br=.72,tint=(1.05,.97,.92)); out(U,'KINGHOLE',b)
b=bg(A+'A24b_t2',(.0,.0,.6),.5,14,(.8,.9,1.2)); port(b,K,1500,1650,.62,(.85,.93,1.12)); out(U,'KINGNIGHT',b)
b=bg(A+'A24b_t2',(0,0,.63),1.5,0,(.95,1,1.12)); glow(b,1500,150,1300,.55,(205,215,225),1.8); man(b,K,860,560,1330,br=.85,tint=(.95,1,1.08)); out(U,'KINGDAWN',b)
b=bg(A+'A22b_t2',(.47,.28,.53),1.05); man(b,D,1150,470,1345,br=.82,tint=(1.05,.98,.88)); out(U,'LIONS',b)
b=bg(A+'A22b_t2',(.0,.0,1.0),1.05); man(b,D,1130,560,1345,br=.78,tint=(1.05,.98,.88)); out(U,'ANGEL',b)
b=bg(A+'A22b_t1',(.62,.40,.38),1.0,3); out(U,'LION1',b)
b=bg(A+'A22b_t2',(.47,.28,.53),.8,12); port(b,D,1300,'R',.9,(1.06,.98,.85)); out(U,'DANDEN',b)
b=bg(B2+'B38a_t2',None,1.05,2,(1,1.02,1.05)); man(b,K,1000,1480,1340,br=.98); man(b,D,960,880,1345,br=1.0); out(U,'MORNING',b)
b=bg(B2+'B11a_t2',None,1); man(b,D,1500,1850,2150,br=.62,tint=(.85,.95,1.15)); out(U,'STARS',b)
b=bg(A+'B02a_t2',(0,0,.6),.75,14); port(b,D,1300,'R',.68,(.82,.94,1.2)); out(U,'DREAMF',b)
b=bg(A+'B13b_t2',(.0,.0,1),.8,14); port(b,D,1300,'R',.85,(1.1,1,.8)); out(U,'AWE',b)
b=bg(A+'B02a_t2',(0,0,.6),1.1); out(U,'SEA2',b)
b=bg(A+'B02a_t1',(0,0,.7),1.1); out(U,'SEA1',b)
b=bg(A+'A26b_t1',None,.85,16,(.95,1,1.05)); port(b,D,1300,'R',.88,(.95,1,1.02)); out(U,'WINDAWN',b)


sheet()
