"""Jeremiah, Baruch, Hananiah and Jehoiakim set from their sheets into paintings of this unit (pipeline/compose); nothing generated."""
import sys; sys.path.insert(0,'/tmp/claude-0'); from scene import *
U='s06e05e'; A=U+'/'; J,B,Hn,K='JEREMIAH','BARUCH','HANANIAH','JEHOIAKIM'
def P(n,p,src,crop=None,dark=.75,br=.92,tint=None,blur=13): b=bg(src,crop,dark,blur); port(b,p,1300,'R',br,tint); out(U,n,b)
def M(n,p,h,x,y,src,crop=None,dark=1.0,br=.92,tint=None,blur=1.5): b=bg(src,crop,dark,blur); man(b,p,h,x,y,br=br,tint=tint); out(U,n,b)
COURT=A+'B01a_t2'
P('JPOTTER',J,A+'H14b_t1',(0,.3,.6),.6,.88,(1.06,.98,.88))
M('JHINNOM',J,1150,650,1520,A+'A11c_t1',None,1,.72,(.95,.98,1.05))
P('JNIGHT',J,A+'B09c_t1',None,.8,.72,(1.15,.93,.78),6)
P('JCOURT',J,COURT,(.6,.1,.4),.9,.95)
P('HAN',Hn,COURT,(.6,.1,.4),.95,1.0)
b=bg(COURT,(.55,.12,.45),1,2); man(b,Hn,1300,700,1590,br=.97); man(b,J,1300,1700,1600,br=.95); out(U,'HANJER',b)
P('JDUSK',J,A+'F13a_t2',(0,0,.7),.9,.8)
P('JLETTER',J,A+'K02a_t2',(0,0,.7),.75,.85,(1.1,.98,.82))
P('JWRITE',J,A+'K32b_t1',(.0,.0,.6),.7,.85,(1.1,.98,.82))
P('BAR',B,A+'K04b_t1',(.3,.2,.7),.65,.88,(1.08,.98,.85))
b=bg(A+'K02a_t2',(0,0,1),.55,12); man(b,J,2300,700,2570,br=.8,tint=(1.1,.98,.82)); man(b,B,2250,1750,2600,br=.8,tint=(1.1,.98,.82)); out(U,'JERBAR',b)
M('BARCOURT',B,1250,1330,1600,'s06e01f/D13a_t1',None,1,.97)
P('JGUARD',J,COURT,(.62,.0,.38),.6,.75,(.95,.98,1.03))
M('JSTARS',J,1100,700,1480,A+'H27a_t2',None,1,.6,(.85,.94,1.12))
P('KING',K,A+'K27a_t1',(.35,.0,.65),.7,.92,(1.1,.97,.86))
P('KINGFIRE',K,A+'K23b_t1',None,.85,.9,(1.18,.95,.76),7)
M('JCITY',J,1150,1850,1500,A+'C05b_t1',None,1,.9,(1.05,1,.9))
sheet()
