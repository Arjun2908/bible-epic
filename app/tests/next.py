"""The new design with a real finger: swipes, the ribbons, a moment, the map, the way back. usage: next.py STAGED_DIR. Needs the network for the films."""
import os,sys,subprocess,time,shutil
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'serve.py'),sys.argv[1],'8832'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1); bad=0
def ck(n,ok,x=''):
    global bad; bad+=not ok; print('ok ' if ok else 'BAD',n,x)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--autoplay-policy=no-user-gesture-required','--mute-audio']); c=b.new_context(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True); g=c.new_page(); err=[]; g.on('pageerror',lambda e:err.append(str(e)[:200])); s=c.new_cdp_session(g)
    def drag(x0,y0,x1,y1,n=12,hold=0):
        P=lambda x,y:[dict(x=x,y=y,id=1)]
        s.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=P(x0,y0)))
        for i in range(1,n+1): s.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=P(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n))); time.sleep(.012)
        time.sleep(hold); s.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
    E=g.evaluate; g.goto('http://localhost:8832/next/'); g.wait_for_function('document.documentElement.dataset.ready'); time.sleep(.6)
    drag(330,300,60,310); time.sleep(.8); ck('a swipe turns to the next part',E('Home.at')==1,E('Home.at'))
    drag(60,300,340,300); time.sleep(.8); ck('and back',E('Home.at')==0); drag(60,300,340,300); time.sleep(.8); ck('the first cover holds',E('Home.at')==0)
    y=E("(()=>{const r=document.getElementById('hrib').getBoundingClientRect();return r.top+r.height/2})()"); drag(20,y,300,y); time.sleep(.6); n=E('Home.at'); ck('the ribbon travels',n>10,n)
    drag(200,y,200+390/E('U.length')*1,y); time.sleep(.3)
    g.touchscreen.tap(195,250); g.wait_for_function('Moment.on'); ck('a tap on the cover opens it',True); g.wait_for_function('Moment.state.shown',timeout=20000); time.sleep(1.5); ck('the film runs',E('Moment.state.t')>.5,E('Moment.state.t'))
    a=E('Moment.state.camera'); drag(300,300,120,300,hold=.05); d=E('Moment.state.camera'); ck('a finger looks around the painting',abs(d-a)>.05,f'{a:.2f} {d:.2f}'); time.sleep(3.5); ck('and the camera comes back',abs(E('Moment.state.camera')-d)>.03,E('Moment.state.camera'))
    t=E('Moment.state.t'); g.click('#mn'); time.sleep(2.5); ck('next verse',E('Moment.state.t')>t+1,E('Moment.state.t'))
    y=E("(()=>{const r=document.getElementById('mrib').getBoundingClientRect();return r.top+r.height/2})()"); drag(60,y,260,y); time.sleep(3); q=E('Moment.state'); ck('the ribbon of the part',q['shown'] and q['t']>100,q['t'])
    drag(195,200,195,560); time.sleep(.9); ck('drawing it down closes it',not E('Moment.on') and E("document.getElementById('moment').hidden")); ck('its place is kept',g.inner_text('#hgot')=='Continue')
    g.go_forward() if 0 else None; g.click('#hgo'); time.sleep(1.5); g.go_back(); time.sleep(.8); ck('the back gesture closes it too',not E('Moment.on') and E('view')=='home')
    g.click('#tabs [data-v=land]'); time.sleep(3); n=E('Land.state.n'); y=E("document.getElementById('cards').getBoundingClientRect().top+60"); drag(320,y,80,y); time.sleep(1.6); ck('a card swiped goes to the next place',E('Land.state.n')==n+1); z=E('Land.state.cam.x'); drag(200,300,100,300); time.sleep(.3); ck('the map moves with a finger',abs(E('Land.state.cam.x')-z)>.05)
    g.click('#tabs [data-v=people]'); time.sleep(.6); g.click('#pgrid button:nth-child(2)'); time.sleep(1); g.go_back(); time.sleep(.6); ck('back from a person to the people',E('view')=='people'); ck('no errors',not err,err[:3]); b.close()
finally: srv.kill()
print('BAD' if bad else 'all good',bad)
sys.exit(bool(bad))
