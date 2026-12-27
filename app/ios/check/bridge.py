"""The page's side of the iPhone bridge, in Chrome, against a stand-in for the app. usage: bridge.py STAGED_DIR   (needs part 36 with its voice)"""
import os,shutil,subprocess,sys,time
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); PORT=int(os.environ.get('PORT','8805')); bad=[]
srv=subprocess.Popen([sys.executable,H+'/../../tests/serve.py',sys.argv[1],str(PORT)]); time.sleep(1)
def check(what,ok): print('ok ' if ok else 'BAD',what,flush=True); ok or bad.append(what)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium')); g=b.new_context(viewport=dict(width=393,height=852),has_touch=True,is_mobile=True).new_page(); g.on('pageerror',lambda e:check(f'page error: {e}',False)); g.set_default_timeout(30000)
    g.add_init_script("window.sent=[]; window.webkit={messageHandlers:{emmaus:{postMessage:m=>sent.push(JSON.parse(JSON.stringify(m)))}}}")
    last=lambda k:g.evaluate("k=>sent.filter(m=>m.do===k).pop()||null",k); E=g.evaluate
    g.goto(f'http://127.0.0.1:{PORT}/'); g.wait_for_function("sent.some(m=>m.do==='ready')"); g.mouse.click(200,300); g.wait_for_function("mode==='canvas'"); check('a button for parts to keep',E("[...document.querySelectorAll('#home button')].some(b=>b.textContent==='Keep on this phone')"))
    E("enter(X.parts[36].units[0],33,{})"); g.wait_for_function("sent.some(m=>m.do==='landed')"); check('a tap when the painting lands',True)
    E("start()"); m=last('speak'); check(f'asks the app to speak: {m}',m['i']==192 and not E('AC')); time.sleep(.5); check('waits for the voice',abs(E('clock()')-m['t'])<.01)
    E(f"iphone.voice({m['turn']},192,{m['t']+3},'on')"); time.sleep(1); d=E('pos.t')-m['t']; check(f'follows the voice ({d:.2f} s on)',3.6<d<4.8)
    E("iphone.voice(0,193,50,'on')"); check('ignores late news',E('pos.u.i')==192)
    E(f"iphone.voice({m['turn']},192,{m['t']+9},'off')"); check('stops when the lock screen says so',not E('playing')); E(f"iphone.voice({m['turn']},192,{m['t']+9},'on')"); check('and goes on',E('playing'))
    E(f"iphone.voice({m['turn']},193,20,'on',true)"); g.wait_for_function("pos.shot>0&&pos.u.i===193"); check('goes with the voice to the next episode: '+E("$('wr').textContent"),E("playing&&Math.abs(pos.t-20)<3") and last('speak')['i']==192)
    E("stop()"); check('hush',last('hush')['turn']>m['turn'])
    # a film, through the real openMovie, which first asks whether films can be reached
    F=E("fetch('films.json').then(r=>r.json())"); n=next(i for i,f in enumerate(F) if f['id'].startswith('story-37')); at=F[n]['units'][1][1]
    E("stopAt={i:193,t:130}"); g.wait_for_function("canWatch(pos.u)",timeout=60000)
    E("openMovie(pos.u,100)"); m=last('film'); check(f'hands the film over: {m}',m['film']==n and abs(m['s']-at-100)<.1 and abs(m['until'][1]-at-130)<.1 and m['seat'][2]>300); check('no player of its own',not E('movieState()')); check('only once',E("openMovie(pos.u,100)") and E("sent.filter(m=>m.do==='film').length")==1)
    r=E(f"iphone.back({n},{at+220},'left')"); check(f'back at the same moment: {r}',abs(E('pos.t')-220)<.5 and E("mode==='walk'&&!playing&&stopAt.t===130&&!fly"))
    E("openMovie(pos.u,200)"); r=E(f"iphone.back({n},{at+600},'finale')"); time.sleep(1); check('the end of a row opens the whole canvas',E("mode==='canvas'"))
    b.close()
srv.kill(); print('\n'.join(bad) or 'all good'); sys.exit(bool(bad))
