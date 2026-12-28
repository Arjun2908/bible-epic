"""The first minute, with a real finger: the wall, a place to begin, and every short line in its turn. usage: welcome.py STAGED_DIR. Needs the network for the films."""
import subprocess,sys,time,shutil,os
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/serve.py',sys.argv[1],'8838'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1); bad=0; err=[]; SHOTS=sys.argv[2] if len(sys.argv)>2 else None
def ck(n,ok,x=''):
    global bad; bad+=not ok; print('ok ' if ok else 'BAD',n,x,flush=True)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--autoplay-policy=no-user-gesture-required','--mute-audio'])
    def page(w=402,h=874,touch=True,**k): g=b.new_context(viewport=dict(width=w,height=h),has_touch=touch,is_mobile=touch,**k).new_page(); g.set_default_timeout(25000); g.on('pageerror',lambda e:err.append(str(e)[:300])); g.goto('http://localhost:8838/'); g.wait_for_function('document.documentElement.dataset.ready'); return g
    pic=lambda g,n:SHOTS and g.screenshot(path=f'{SHOTS}/{n}.png')
    g=page(); s=g.context.new_cdp_session(g); E=g.evaluate
    def drag(x0,y0,x1,y1,n=12):
        s.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x0,y=y0)]))
        for i in range(1,n+1): s.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x0+(x1-x0)*i/n,y=y0+(y1-y0)*i/n)])); time.sleep(.016)
        s.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
    def hint(i,t=45):
        try: g.wait_for_function(f"Hints.now==='{i}'",timeout=t*1000); time.sleep(.5); r=E("(()=>{const r=document.getElementById('hint').getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight})()"); pic(g,i); ck('the line '+i,r,g.inner_text('#hint'))
        except Exception as e: ck('the line '+i,False,[E('Hints.now'),E('Hints.seen')])
    g.wait_for_function('Welcome.step===1'); ck('the wall draws back',True); time.sleep(.7); pic(g,'wall'); g.click('#wgo'); time.sleep(1); pic(g,'begin'); ck('four places to begin',E("document.querySelectorAll('#wch button').length")==4); g.click('#wch button:nth-child(3)'); time.sleep(2.6); ck('and into the story',E('!Welcome.on&&Moment.on&&Moment.state.u')=='s05e02a',E('Moment.state'))
    y=E("document.getElementById('mrib').getBoundingClientRect().top+30"); hint('strip'); drag(300,y,120,y); hint('tap'); g.click('#peek'); hint('film'); hint('close'); drag(200,250,200,650); hint('swipe'); n=E('Home.at'); drag(330,350,60,350); time.sleep(.6); ck('the swipe works under the line',E('Home.at')==n+1); hint('tabs'); g.click('#tabs [data-v=canvas]'); hint('canvas'); g.click('#tabs [data-v=land]',timeout=12000); hint('land'); g.click('#tabs [data-v=home]'); g.click('#hgo'); hint('eye')
    g.reload(); g.wait_for_function('document.documentElement.dataset.ready'); time.sleep(1); ck('only the first time',not E('Welcome.on')); g.click('#habout'); time.sleep(.5); g.click('text=Show me around again'); time.sleep(.5); ck('and again when asked',E('Welcome.on')); g.wait_for_function('Welcome.step===1'); g.click('#wskip'); time.sleep(.8); ck('it can be skipped',not E('Welcome.on') and E('Home.at')>=0 and not E("document.getElementById('home').inert"))
    for w,h,t in ((320,568,True),(844,390,True),(1280,800,False)):
        q=page(w,h,t); q.wait_for_function('Welcome.step===1'); time.sleep(.8); pic(q,f'wall-{w}'); fit=lambda sel:q.evaluate("s=>[...document.querySelectorAll(s)].every(e=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth})",sel); a=fit('.wp.on h1,#wgo,#wskip'); q.click('#wgo'); time.sleep(1); pic(q,f'begin-{w}'); ck(f'{w}x{h}: everything is on the screen',a and fit('.wp.on h1,#wch button,#wown'))
    q=page(reduced_motion='reduce'); q.wait_for_function('Welcome.step===1',timeout=6000); q.keyboard.press('Escape'); time.sleep(.7); ck('without motion, and out with Escape',not q.evaluate('Welcome.on')); ck('no errors',not err,err); b.close()
finally: srv.kill()
print('all good' if not bad else f'{bad} faults'); sys.exit(bad>0)
