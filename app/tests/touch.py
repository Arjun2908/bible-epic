"""The app with a real finger: swipes, the ribbons, a moment, the map, the way back. usage: touch.py STAGED_DIR. Needs the network for the films."""
import os,sys,subprocess,time,shutil
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'serve.py'),sys.argv[1],'8832'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1); bad=0
def ck(n,ok,x=''):
    global bad; bad+=not ok; print('ok ' if ok else 'BAD',n,x)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--autoplay-policy=no-user-gesture-required','--mute-audio']); c=b.new_context(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True); c.add_init_script("for(const [k,v] of [['welcomed',1],['hints',{strip:1,tap:1,film:1,close:1,eye:1,swipe:1,tabs:1,canvas:1,land:1}]])try{localStorage.setItem('emmaus.next.'+k,JSON.stringify(v))}catch{}"); g=c.new_page(); err=[]; g.on('pageerror',lambda e:err.append(str(e)[:200])); s=c.new_cdp_session(g)
    def drag(x0,y0,x1,y1,n=12,hold=0):
        P=lambda x,y:[dict(x=x,y=y,id=1)]
        s.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=P(x0,y0)))
        for i in range(1,n+1): s.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=P(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n))); time.sleep(.012)
        time.sleep(hold); s.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
    E=g.evaluate; g.goto('http://localhost:8832/'); g.wait_for_function('document.documentElement.dataset.ready'); time.sleep(.6)
    drag(330,300,60,310); time.sleep(.8); ck('a swipe turns to the next part',E('Home.at')==1,E('Home.at'))
    drag(60,300,340,300); time.sleep(.8); ck('and back',E('Home.at')==0); drag(60,300,340,300); time.sleep(.8); ck('the first cover holds',E('Home.at')==0)
    y=E("(()=>{const r=document.getElementById('hrib').getBoundingClientRect();return r.top+r.height/2})()"); drag(300,y,100,y); time.sleep(1.8); n=E('Home.at'); ck('the filmstrip scrolls',n>5,n)
    g.touchscreen.tap(330,y); time.sleep(.9); m=E('Home.at'); ck('a tap on it goes a few pictures on',0<m-n<10,m-n); drag(150,y,350,y); time.sleep(1.8); ck('and back',E('Home.at')<m)
    g.touchscreen.tap(195,250); g.wait_for_function('Moment.on'); ck('a tap on the cover opens it',True); g.wait_for_function('Moment.state.shown',timeout=20000); time.sleep(1.5); ck('the film runs',E('Moment.state.t')>.5,E('Moment.state.t'))
    a=E('Moment.state.camera'); drag(300,300,120,300,hold=.05); d=E('Moment.state.camera'); ck('a finger looks around the painting',abs(d-a)>.05,f'{a:.2f} {d:.2f}'); C=[]; [(C.append(E('Moment.state.camera')),time.sleep(.25)) for _ in range(14)]; ck('and the camera comes back',max(abs(x-C[-1]) for x in C)>.03,[round(x,2) for x in C])
    t=E('Moment.state.t'); g.click('#mn'); time.sleep(2.5); ck('next verse',E('Moment.state.t')>t+1,E('Moment.state.t'))
    y=E("(()=>{const r=document.getElementById('mrib').getBoundingClientRect();return r.top+r.height/2})()"); a=E('Moment.state.t'); drag(320,y,80,y); time.sleep(1.2); q=E('Moment.state'); ck('looking around leaves the film alone',E('Moment.peeking') and a<q['t']<a+4,[a,q['t']])
    g.click('#peek'); time.sleep(3); q=E('Moment.state'); ck('a tap goes there',q['shown'] and q['t']>a+20 and not E('Moment.peeking'),q['t']); drag(80,y,320,y); time.sleep(9); ck('left alone, it glides back',not E('Moment.peeking') and E('Moment.state.t')>q['t']+5)
    g.click('#mf'); time.sleep(1.2); ck('the whole film',E('Moment.state.cine')); drag(330,420,120,420); time.sleep(1); ck('drawn down, the words are back',not E('Moment.state.cine'))
    drag(195,200,195,560); time.sleep(.9); ck('drawing it down closes it',not E('Moment.on') and E("document.getElementById('moment').hidden")); ck('its place is kept',g.inner_text('#hgot')=='Continue')
    g.go_forward() if 0 else None; g.click('#hgo'); time.sleep(1.5); g.go_back(); time.sleep(.8); ck('the back gesture closes it too',not E('Moment.on') and E('view')=='home')
    g.click('#tabs [data-v=land]'); time.sleep(3); n=E('Land.state.n'); y=E("document.getElementById('cards').getBoundingClientRect().top+60"); drag(320,y,80,y); time.sleep(1.6); ck('a card swiped goes to the next place',E('Land.state.n')==n+1); z=E('Land.state.cam.x'); drag(200,300,100,300); time.sleep(.3); ck('the map moves with a finger',abs(E('Land.state.cam.x')-z)>.05)
    g.click('#tabs [data-v=people]'); time.sleep(.6); g.click('#pgrid button:nth-child(2)'); time.sleep(1); g.go_back(); time.sleep(.6); ck('back from a person to the people',E('view')=='people')
    g.click('#tabs [data-v=canvas]'); g.wait_for_function("!Canvas.state.fly&&Canvas.state.have>0"); time.sleep(3.5); z=E('Canvas.state.cam')
    def pinch(cx,cy,a,b_,n=14):
        P=lambda r:[dict(x=cx-r,y=cy,id=1),dict(x=cx+r,y=cy,id=2)]
        s.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=P(a)))
        for i in range(1,n+1): s.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=P(a+(b_-a)*i/n))); time.sleep(.014)
        s.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
    for _ in range(3): pinch(195,400,20,140); time.sleep(.5)
    q=E('Canvas.state.cam'); ck('two fingers open the canvas',q['z']>z['z']*20,round(q['z']/z['z'],1)); drag(250,400,120,330); time.sleep(.8); r=E('Canvas.state.cam'); ck('one finger moves it',r['x']>q['x'] and r['y']>q['y']); time.sleep(1.5); g.touchscreen.tap(195,400); g.wait_for_function('Moment.state.shown'); ck('a painting opens as its moment',True,E("document.getElementById('vrt').textContent"))
    w=E('Moment.state.t'); g.click('#mmore'); time.sleep(.7); ck('the film waits while its painting is explained',len(g.inner_text('#shc .big'))>20 and not E("document.getElementById('sheet').hidden")); g.locator('#shc .seg').nth(1).locator('button').first.click(); time.sleep(.8); ck('a time to stop',g.inner_text('#shc .soft:last-of-type').startswith('Ends after') or 'Ends after' in g.inner_text('#shc'),E('Moment.state.stopAt')); g.click('#shx'); time.sleep(1.6); ck('and goes on',E('Moment.state.t')>w)
    g.go_back(); time.sleep(1); ck('back on the canvas',E('view')=='canvas' and not E('Moment.on')); g.click('#cecho'); time.sleep(3); y=E("document.getElementById('ecards').getBoundingClientRect().top+60"); n=E('Canvas.state.sel'); drag(320,y,80,y); time.sleep(1); ck('the next echo',E('Canvas.state.sel')!=n,E('Canvas.state.sel')); g.touchscreen.tap(150,y); time.sleep(1.2); ck('an echo opens',E('Echo.on')); h=g.inner_text('#et'); drag(320,300,60,310); time.sleep(.7); ck('a swipe brings another',g.inner_text('#et')!=h,g.inner_text('#et')); g.go_back(); time.sleep(.8); ck('and back',not E('Echo.on') and E('view')=='canvas')
    g.click('#tabs [data-v=home]'); time.sleep(.5); g.click('#htog'); time.sleep(.5); g.click('#shc .acts .solid'); time.sleep(1.5); ck('Together lights the canvas',E('view')=='canvas' and 'Together' in g.inner_text('#cchipt'),g.inner_text('#cchipt')); ck('no errors',not err,err[:3]); b.close()
finally: srv.kill()
print('BAD' if bad else 'all good',bad)
sys.exit(bool(bad))
