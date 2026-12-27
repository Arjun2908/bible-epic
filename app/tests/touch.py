"""Fingers on the canvas, with real touch events: pinch, second finger, fling, tap, double tap, swipe, and motion turned off. usage: touch.py STAGED_DIR [OUT_DIR for screens]"""
import sys,os,subprocess,time,shutil
from playwright.sync_api import sync_playwright
D=sys.argv[1]; OUT=sys.argv[2] if len(sys.argv)>2 else None; HERE=os.path.dirname(os.path.abspath(__file__)); PORT=int(os.environ.get('PORT','8801')); bad=[]
if OUT: os.makedirs(OUT,exist_ok=True)
srv=subprocess.Popen([sys.executable,HERE+'/serve.py',D,str(PORT)]); time.sleep(1)
def check(what,ok,note=''):
    print('ok ' if ok else 'BAD',what,note,flush=True); ok or bad.append(what)
def page(b,**kw):
    g=b.new_context(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True,**kw).new_page(); g.set_default_timeout(30000); g.on('pageerror',lambda e:bad.append(str(e)))
    g.goto(f'http://127.0.0.1:{PORT}/'); g.wait_for_function("mode==='intro'||mode==='canvas'"); g.evaluate("skipIntro()"); g.wait_for_function("mode==='canvas'"); g.evaluate("setHome(false)"); x=g.context.new_cdp_session(g)
    def t(kind,*p): x.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=[dict(x=a,y=b,id=i) for a,b,i in p]))
    return g,t
def drag(t,x0,y0,x1,y1,n=8,gap=.016,end=True,i=0):
    t('Start',(x0,y0,i))
    for k in range(1,n+1): t('Move',(x0+(x1-x0)*k/n,y0+(y1-y0)*k/n,i)); time.sleep(gap)
    if end: t('End')
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--autoplay-policy=no-user-gesture-required']); g,t=page(b); cam=lambda:g.evaluate("({x:cam.x,y:cam.y,z:cam.z})"); at=lambda X,Y:g.evaluate(f"[wx({X}),wy({Y})]"); still=lambda:g.wait_for_function("!fly&&!vel&&!morph&&!(swipe&&swipe.run)"); shot=lambda n:OUT and g.screenshot(path=f'{OUT}/{n}.jpg',type='jpeg',quality=80)
    mid=lambda z=12:(g.evaluate(f"flyTo({{x:WW/2,y:WH/3,z:{z}}},0)"),time.sleep(.3))
    mid(); a=at(200,300); t('Start',(160,300,0)); c0=cam(); t('Start',(160,300,0),(240,300,1)); time.sleep(.1); c1=cam(); check('a second finger moves nothing',c0==c1)
    for k in range(1,13): t('Move',(160-6*k,300,0),(240+6*k,300,1)); time.sleep(.016)
    time.sleep(.1); q=at(200,300); z=cam()['z']; check('pinch keeps the place between the fingers',abs(a[0]-q[0])*z<2 and abs(a[1]-q[1])*z<2,f'{(a[0]-q[0])*z:.2f} px'); check('and zooms by the spread',abs(z/12-224/80)<.1,round(z/12,2))
    c0=cam(); t('End',(312,300,1)); time.sleep(.05); c1=cam(); t('Move',(88,300,0)); t('Move',(90,302,0)); time.sleep(.06); c2=cam(); check('lifting one finger moves nothing',c0==c1 and abs(c2['x']-c1['x'])*z<4); t('Start',(90,302,0),(300,600,1)); t('Move',(90,302,0),(302,602,1)); t('Move',(90,302,0),(302,602,1),); time.sleep(.05); c3=cam(); check('a finger that comes back moves nothing',abs(c3['x']-c2['x'])*z<5 and abs(c3['z']/c2['z']-1)<.03,[c2,c3]); t('End'); time.sleep(.3); check('and nothing flies off afterwards',g.evaluate("!vel"))
    mid(); c0=cam(); t('Start',(160,300,0)); t('Move',(160,300,0),(240,300,1)); [t('Move',(160,300+4*k,0),(240,300+4*k,1)) for k in range(1,15)]; time.sleep(.1); c1=cam(); t('End'); check('two fingers also carry the canvas',abs((c0['y']-c1['y'])*12-52)<9,round((c0['y']-c1['y'])*12,1))
    mid(); drag(t,300,400,200,400,6); time.sleep(.02); v0=g.evaluate("vel?Math.hypot(vel.x,vel.y):0"); c0=cam(); time.sleep(.3); v1=g.evaluate("vel?Math.hypot(vel.x,vel.y):0"); c1=cam(); still(); c2=cam(); check('a fling goes on and slows down',v0>.15 and 0<v1<v0 and c2['x']>c1['x']>c0['x'],f"{v0:.2f} to {v1:.2f} px/ms, {(c2['x']-c0['x'])*12:.0f} px")
    mid(); drag(t,300,400,200,400,6); time.sleep(.1); t('Start',(200,400,0)); c0=cam(); time.sleep(.1); t('End'); time.sleep(.4); check('a touch stops it, and only that',cam()==c0 and g.evaluate("mode==='canvas'&&!fly"))
    g.evaluate("overview(1)"); time.sleep(.4)
    t('Start',(200,300,0)); t('End'); still(); w=g.evaluate("cam.z*2.39"); check('a tap comes closer',cam()['z']>30,f"{cam()['z']:.0f}"); one=cam()['z']; g.evaluate("overview(1)"); time.sleep(.6)
    for _ in 'ab': t('Start',(200,300,0)); t('End'); time.sleep(.09)
    time.sleep(.2); still(); check('a double tap comes closer still, and stays on the canvas',cam()['z']>one*1.8 and g.evaluate("mode==='canvas'"),f"{cam()['z']:.0f}")
    for _ in 'ab': t('Start',(200,300,0)); t('End'); time.sleep(.09)
    g.wait_for_function("mode==='walk'&&pos.shot>=0"); time.sleep(1.2); still(); check('a double tap on a near painting opens it and does not start the voice',g.evaluate("!playing"))
    g.evaluate("enter(U.find(u=>u.id==='s05e01c'),20)"); time.sleep(2); still(); g.wait_for_function("pos.shot>=0"); k=lambda:g.evaluate("[pos.u.i,pos.shot,focus.k]")
    for name,shotk in (('beside','pos.u.d.shots.findIndex((q,i,S)=>S[i+1]&&S[i+1][2]===q[2]+1&&rowOf(pos.u,q[2])===rowOf(pos.u,q[2]+1)&&i>4)'),('elsewhere','pos.u.d.shots.findIndex((q,i,S)=>S[i+1]&&S[i+1][2]!==q[2]&&(S[i+1][2]!==q[2]+1||rowOf(pos.u,q[2])!==rowOf(pos.u,S[i+1][2]))&&i>4)')):
        g.evaluate(f"enter(pos.u,0,{{t:pos.u.d.shots[{shotk}][0]+.05}})"); time.sleep(2); still(); k0=k(); h=cam()
        drag(t,300,250,240,250,5,end=False); time.sleep(.15); x=g.evaluate("swipe&&swipe.x"); check(f'next is {name}: the painting follows the finger',x is not None and -62<x<-40,x); shot(f'swipe-{name}-1')
        [t('Move',(240-v,250,0)) for v in (40,80,110)]; time.sleep(.15); shot(f'swipe-{name}-2'); [t('Move',(130+v,250,0)) for v in (40,80,120,150)]; time.sleep(.2); t('End'); time.sleep(.1); still(); time.sleep(.2); c=cam(); check('let go early, it springs back',k()==k0 and abs(c['x']-h['x'])*h['z']<1 and g.evaluate("!swipe&&focus.f===1"))
        drag(t,320,250,140,250,8,end=False); time.sleep(.1); t('End'); T=[]; e=time.time()
        while time.time()-e<1.4: T.append(g.evaluate("[swipe?1:0,swipe?Math.abs(swipe.x)/swipe.far:-1,focus.f]")); time.sleep(.02)
        f=g.evaluate("frameFor(focus.u,focus.k)"); c=cam(); xs=[q[1] for q in T if q[0]]; check('let go late, the next one comes, without a step back',k()[2]!=k0[2] and abs(c['x']-f['x'])*f['z']<1 and all(b>=a-.01 for a,b in zip(xs,xs[1:])),f'{k0} {k()}'); shot(f'swipe-{name}-3')
        drag(t,120,250,200,250,3,.008); time.sleep(1.2); check('a quick flick back returns to it',k()==k0,k())
    k0=k(); drag(t,300,250,200,250,25,.04); time.sleep(1.4); check('a slow drag of 100 px, a quarter of the width, turns the page',k()[1]>k0[1],f'{k0} {k()}'); k0=k(); drag(t,300,250,240,250,15,.04); time.sleep(1.2); check('a slow drag of 60 px springs back',k()==k0,k())
    for gap in (.03,.08,.16,.3): k0=k(); drag(t,300,250,200,250,4,.008); time.sleep(gap); drag(t,300,250,200,250,4,.008); time.sleep(1.5); a=k(); check(f'two quick swipes {gap} s apart go two paintings on',a[1]>=k0[1]+2,f'{k0} {a}')
    g.evaluate("(()=>{const u=pos.u;enter(u,0,{t:u.s-.2})})()"); time.sleep(2); u0=k()[0]; drag(t,320,250,120,250,6); time.sleep(1.6); check('a swipe over the end of an episode opens the next one',k()[0]==u0+1 and g.evaluate("!swipe&&focus.f===1"),k())
    drag(t,120,250,320,250,6); time.sleep(1.6); check('and back',k()[0]==u0,k()); g.evaluate("enter(U[0],0)"); time.sleep(2); drag(t,120,250,330,250,6); time.sleep(1.2); check('before the first painting it only gives a little',k()[0]==0 and g.evaluate("!swipe&&!$('toast').hidden"))
    t('Start',(150,250,0)); t('Move',(150,250,0),(250,250,1)); [t('Move',(150+3*q,250,0),(250-3*q,250,1)) for q in range(1,12)]; t('End'); time.sleep(.3); check('a pinch steps out of the painting',g.evaluate("mode==='canvas'&&!swipe")); time.sleep(1.5); n=g.evaluate("drawn"); f=g.evaluate("frame"); time.sleep(1.5); check('at rest nothing is drawn and the loop sleeps',g.evaluate(f"drawn-{n}<=1&&frame-{f}<=31&&!awake"),g.evaluate(f"[drawn-{n},frame-{f}]"))
    g.context.close(); g,t=page(b,reduced_motion='reduce'); z=g.evaluate("cam.z"); t('Start',(200,300,0)); t('End'); time.sleep(.15); check('motion off: a tap is there at once',g.evaluate("!fly&&cam.z>30")); time.sleep(.5); t('Start',(200,300,0)); t('End'); g.wait_for_function("mode==='walk'&&pos.shot>=0"); check('motion off: a painting opens at once',g.evaluate("!fly")); time.sleep(.3); a=g.evaluate("focus.k+pos.u.i*1000"); drag(t,300,250,180,250,6,end=False); time.sleep(.05); check('motion off: nothing slides',g.evaluate("!swipe")); t('End'); time.sleep(.3); check('motion off: a swipe still turns the page',g.evaluate("focus.k+pos.u.i*1000")!=a)
    g.evaluate("start()"); time.sleep(3); check('motion off: the voice goes on and nothing drifts',g.evaluate("playing&&pos.t>1&&!fly")); g.evaluate("$('bk').click()"); time.sleep(.3); check('motion off: back to the whole at once',g.evaluate(f"!fly&&Math.abs(cam.z-{z})<.01")); drag(t,300,400,200,400,6); time.sleep(.1); check('motion off: no fling',g.evaluate("!vel")); g.evaluate("person(0)"); time.sleep(.2); check('motion off: a person lights up at once',g.evaluate("hlA===1&&!morph"))
    b.close()
finally: srv.kill()
print('\n'.join('BAD '+q for q in bad) or 'all good'); sys.exit(bool(bad))
