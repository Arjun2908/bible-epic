"""Walk through every screen on a phone, a sideways phone and a desktop. Fails on any page error. Screens go to OUT. usage: smoke.py STAGED_DIR OUT_DIR. ONLY=phone,small picks sizes while you work; run all four before you report."""
import sys,os,subprocess,time,shutil
from playwright.sync_api import sync_playwright
D,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True); H=os.path.dirname(os.path.abspath(__file__)); PORT=int(os.environ.get('PORT','8790'))
srv=subprocess.Popen([sys.executable,H+'/serve.py',D,str(PORT)]); time.sleep(1); bad=[]
SIZES={'phone':dict(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True),'small':dict(viewport=dict(width=360,height=640),device_scale_factor=2,has_touch=True,is_mobile=True),'sideways':dict(viewport=dict(width=844,height=390),device_scale_factor=2,has_touch=True,is_mobile=True),'desktop':dict(viewport=dict(width=1440,height=860))}
def run(b,who,conf):
    c=b.new_context(**conf); g=c.new_page(); g.set_default_timeout(60000); g.on('pageerror',lambda e:bad.append(f'{who}: {e}')); n=[0]
    def shot(name): n[0]+=1; g.screenshot(path=f'{OUT}/{who}-{n[0]:02d}-{name}.jpg',type='jpeg',quality=80)
    def check(what,js):
        ok=g.evaluate(js)
        if not ok: bad.append(f'{who}: {what}')
        print(who,'ok ' if ok else 'BAD',what,flush=True)
    fits="[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&!b.closest('.sn,.st,#sb')).every(b=>{const r=b.getBoundingClientRect();return !r.width||(r.left>-1&&r.right<innerWidth+1)})"
    g.goto(f'http://127.0.0.1:{PORT}/'); g.wait_for_function("mode==='intro'||mode==='canvas'"); time.sleep(1.5); shot('opening'); w,h=conf['viewport'].values(); g.mouse.click(w/2,h/3); g.wait_for_function("mode==='canvas'"); time.sleep(.8); shot('home'); check('home buttons are on the screen',fits)
    check('nothing wider than the screen','document.documentElement.scrollWidth<=innerWidth'); check('all 249 episodes on the canvas','U.length===249&&U.every(u=>u.w>0)')
    names=g.evaluate("[...document.querySelectorAll('#nav button')].map(b=>b.dataset.m)")
    for m in names:
        if m=='canvas': continue
        g.click(f'#nav [data-m={m}]'); time.sleep(2.2); shot(m); check(m+' opens a panel',"!$('sheet').hidden||landOn")
    g.click('#nav [data-m=find]'); g.fill('#q','bread'); g.wait_for_function("document.querySelectorAll('.li.sr').length>0"); time.sleep(1); shot('found'); g.click('.li.sr'); g.wait_for_function("mode==='walk'&&$('wv').textContent.length>5"); time.sleep(1.5); shot('walk')
    check('the verse found is the verse shown',"/bread/i.test($('wv').textContent)")
    g.evaluate("leave();enter(X.parts.find(p=>p.v).units[1],3,{play:true})"); time.sleep(6); check('narration moves the place','playing&&pos.t>1'); a=g.evaluate('pos.t'); time.sleep(2); check('and keeps moving',f'pos.t>{a}+1'); shot('playing'); check('every button is on the screen',fits)
    g.evaluate("setLift(true)"); time.sleep(.5); shot('lifted'); g.evaluate("setLift(false);stop();leave();enter(U.find(u=>u.blank),2)"); g.wait_for_function("$('wv').textContent.length>20"); time.sleep(1); shot('unpainted'); check('unpainted passages show their words',"/Still being painted/.test($('wv').textContent)")
    g.evaluate("leave();openPair(2)"); time.sleep(1.5); shot('pair'); g.evaluate("$('pair').hidden=true;enterScene(X.scenes[1])"); time.sleep(6); shot('scene'); check('a scene plays','playing&&pos.t>X.scenes[1].a+1'); g.evaluate("leaveScene();stop();leave()"); c.close()
with sync_playwright() as p:
    x=shutil.which('google-chrome') or shutil.which('chromium'); b=p.chromium.launch(executable_path=x,args=['--autoplay-policy=no-user-gesture-required'])
    for who,conf in SIZES.items():
        if os.environ.get('ONLY') and who not in os.environ['ONLY'].split(','): continue
        try: run(b,who,conf)
        except Exception as e: bad.append(f'{who}: {str(e)[:300]}')
    b.close()
srv.kill(); print('\n'.join(['']+['BAD '+x for x in bad]) if bad else 'all good'); sys.exit(bool(bad))
