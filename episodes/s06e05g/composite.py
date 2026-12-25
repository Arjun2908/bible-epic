"""Five prophets set from their sheets into paintings of this unit (pipeline/compose); nothing generated."""
import sys; sys.path.insert(0,'/tmp/claude-0'); from scene import *
U='s06e05g'; A=U+'/'; J,N,H,Z,O='JOEL','NAHUM','HABAKKUK','ZEPHANIAH','OBADIAH-PROPHET'
b=bg(A+'K25a_t2',None,.95,2); man(b,J,1080,650,1500,br=.95); out(U,'JOEL1',b)
b=bg(A+'J12a_t1',None,.8,12); port(b,J,1300,'R',.95); out(U,'JOEL2',b)
b=bg(A+'N03a_t1',None,1,1.5); man(b,N,1150,1750,1500,br=.85); out(U,'NAHUM1',b)
b=bg(A+'N05a_t2',None,.75,12); port(b,N,1300,'R',.92); out(U,'NAHUM2',b)
b=bg(A+'I04b_t1',None,.9,6); port(b,H,1300,'R',.72,(1.1,.98,.85)); out(U,'HAB1',b)
b=bg(A+'K02a_t2',None,1,1.5); man(b,H,1150,700,1500,br=.68,tint=(.95,.98,1.08)); out(U,'HAB2',b)
b=bg(A+'Z15a_t1',(.42,.0,.58),1,2); man(b,H,1400,620,1900,br=.88); out(U,'HABTOWER',b)
b=bg(A+'L17a_t1',None,1.05,0); glow(b,1500,300,800,.35); man(b,H,960,1450,1330,br=.95,tint=(1.05,1,.92)); out(U,'HABTREE',b)
b=bg(A+'L19a_t2',(.4,.1,.6),1,3); man(b,H,1400,1700,1900,br=.98,tint=(1.06,1,.9)); out(U,'HABDAWN',b)
b=bg(A+'Z14a_t1',(0,0,.35),.8,14); port(b,Z,1300,'R',.95); out(U,'ZEPH1',b)
b=bg(A+'Y15a_t2',None,1,1.5); man(b,Z,1150,1800,1500,br=.8); out(U,'ZEPH2',b)
b=bg(A+'X21b_t2',None,1,1.5); man(b,O,1050,1000,1480,br=.95,tint=(1.05,1,.92)); out(U,'OBAD1',b)
b=bg(A+'X15a_t2',None,.8,12); port(b,O,1300,'R',.95); out(U,'OBAD2',b)
sheet()
