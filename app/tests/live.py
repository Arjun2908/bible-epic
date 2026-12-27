"""Opens the public website as a visitor would and checks that it works there. usage: live.py ADDRESS chrome|webkit [OUT_DIR]"""
import sys,os,time
from playwright.sync_api import sync_playwright
URL,KIND=sys.argv[1:3]; OUT=sys.argv[3] if len(sys.argv)>3 else None; bad=[]
if OUT: os.makedirs(OUT,exist_ok=True)
def check(what,ok,note=''):
    if not ok: bad.append(what)
    print('ok ' if ok else 'BAD',what,note,flush=True)
def step(what,f):
    try: check(what,*f())
    except Exception as e: check(what,False,str(e).split('\n')[0][:260])
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required','--mute-audio']) if KIND=='chrome' else p.webkit.launch()
    c=b.new_context(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True); g=c.new_page(); g.set_default_timeout(60000); err=[]; g.on('pageerror',lambda e:err.append(str(e)[:200])); got=[]; g.on('response',lambda r:got.append((r.status,r.url)) if r.status>=400 else None)
    pic=lambda n:g.screenshot(path=f'{OUT}/{KIND}-{n}.jpg',type='jpeg',quality=80) if OUT else None
    def opens():
        t=time.time(); g.goto(URL); g.wait_for_function("mode==='intro'||mode==='canvas'"); d=time.time()-t; g.mouse.click(200,200); g.wait_for_function("homeOn"); time.sleep(3); pic('home'); return True,f'{d:.1f} s'
    step('the page opens',opens)
    step('files are read piece by piece',lambda:(g.evaluate("fetch('p/0.webp',{headers:{Range:'bytes=100-199'}}).then(async r=>r.status+' '+(await r.arrayBuffer()).byteLength)")=='206 100',))
    def about(): g.click('#ha'); t=g.inner_text('#sb'); pic('about'); g.click('#sx'); return '© 2026 Arjun' in t,
    step('About has the copyright notice',about)
    def voice():
        g.click('#hb'); g.wait_for_function("pos.t>4"); w=g.inner_text('#wv'); pic('walk'); g.click('#wg'); return len(w)>10,repr(w[:60])
    step('the narration plays',voice)
    def far(): # the last part, from another pack
        g.evaluate("leave()"); g.evaluate("enter(U.find(u=>u.id==='s10e01a'),3)"); g.wait_for_function("$('wv').textContent.length>0"); time.sleep(2); pic('far'); return True,g.inner_text('#wr')
    step('a painting far away opens',far)
    for unit in ('s01e01b','s05e01c','s08e07b'):
        def film():
            g.evaluate("id=>{if(mode==='walk')leave();enter(U.find(u=>u.id===id),0,{t:60})}",unit); g.wait_for_function("$('wv').textContent.length>0&&Math.abs(pos.t-60)<1"); g.wait_for_selector('.mw:visible'); t=time.time(); g.click('.mw'); g.wait_for_function("(()=>{const m=movieState();return m&&m.shown&&!m.v.paused&&m.v.videoWidth>0})()"); d=time.time()-t; s=g.evaluate('movieState().second'); g.wait_for_function(f"movieState().second>{s+3}"); size=g.evaluate("movieState().v.videoWidth+' x '+movieState().v.videoHeight"); pic('film-'+unit); g.keyboard.press('Escape'); g.wait_for_function("!movieState()&&mode==='walk'"); return True,f'{size}, after {d:.1f} s'
        step(f'the film plays ({unit})',film)
    def land(): g.evaluate("leave()"); g.evaluate("setHome(false)"); g.click('#nav [data-m=land]'); g.wait_for_function("Land.labels.length>5"); time.sleep(2); pic('land'); return True,g.evaluate("Land.labels.slice(0,4).map(l=>l[0]).join(', ')")
    step('the land opens',land)
    def find(): g.click('#nav [data-m=find]'); g.fill('#q','David in Bethlehem'); g.wait_for_selector('#sb .way'); pic('find'); return True,g.inner_text('#sb .way').replace('\n',', ')
    step('Find answers',find)
    # the new design, beside it
    W=lambda s,ms=60000:g.wait_for_function(s,timeout=ms)
    def fresh():
        n=len(err); g.goto(URL+'next/'); W('document.documentElement.dataset.ready'); err[n:]=[e for e in err[n:] if 'access control checks' not in e]  # WebKit reports the pictures it stops loading when the page changes
        time.sleep(1.5); pic('new-home'); return g.evaluate('U.length')==222,g.inner_text('#ht').replace('\n',' ')
    step('new: the cover opens',fresh)
    def alive(): W('Home.alive',30000); pic('new-alive'); return True,
    step('new: the cover comes alive',alive)
    def moment(): g.evaluate("Home.to(byId.get('s05e02d'))"); g.click('#hgo'); t=time.time(); W('Moment.state.shown'); d=time.time()-t; W('Moment.state.t>3'); s=g.evaluate('Moment.state'); pic('new-moment'); g.click('#mn'); W(f"Moment.state.t>{s['t']}+1&&Moment.state.shown"); return s['size'][0]==1920 and abs(s['film']-s['t']-g.evaluate("Moment.spot.get('s05e02d')[1]"))<.5,f"after {d:.1f} s, {s['how']}"
    step('new: the film is the painting behind the verse',moment)
    def cinema(): g.click('#mf'); time.sleep(1.5); pic('new-film'); y=g.evaluate('Moment.state.cine'); g.evaluate("$('cx').click()"); time.sleep(1); g.click('#mx'); time.sleep(.8); return y and not g.evaluate('Moment.on'),
    step('new: the whole film, and back',cinema)
    def road(): g.click('#tabs [data-v=people]'); time.sleep(1); g.locator('#pgrid button',has_text='David').click(); W("!document.getElementById('pw').hidden&&document.querySelectorAll('#pl button').length>5"); time.sleep(1); pic('new-person'); g.click('#pw'); W('Land.state.shown>3'); time.sleep(2); pic('new-land'); return True,g.evaluate('Land.state.place')
    step('new: David and his road',road)
    def canvas(): g.click('#tabs [data-v=canvas]'); W("!Canvas.state.fly&&Canvas.state.have>8"); time.sleep(1); pic('new-canvas'); g.evaluate("go('canvas',{p:'david'})"); W("Canvas.state.lit"); time.sleep(1); pic('new-lit'); return True,g.inner_text('#cchipt')
    step('new: the canvas',canvas)
    def echoes(): g.evaluate("go('canvas',{e:1})"); W("document.querySelectorAll('#ecards .card').length>1"); time.sleep(2); pic('new-arcs'); g.evaluate('Echo.open(2)'); W("[1,2].every(s=>document.querySelector('#e'+s+' i').style.backgroundImage)"); time.sleep(1); pic('new-echo'); g.click('#e1'); W("Moment.state.shown&&Moment.state.t>0"); r=g.inner_text('#vrt'); return r=='Genesis 22:8' and g.is_visible('#mecho'),r
    step('new: an echo leads into the film',echoes)
    def more(): g.click('#mmore'); g.wait_for_selector('#shc .sw'); r=g.inner_text('#shc .big'); pic('new-more'); g.click('#shx'); time.sleep(.6); g.click('#mx'); time.sleep(.8); return len(r)>20,r[:60]
    step('new: what the painting shows',more)
    def finds(): g.evaluate("go('home')"); g.click('#hfind'); g.wait_for_selector('#shc .r'); g.fill('#shc input','do not be afraid'); W("document.querySelector('#shc mark')"); pic('new-find'); r=g.locator('#shc h3').first.inner_text(); g.click('#shx'); return True,r
    step('new: Find looks through every verse',finds)
    check('no error on the page',not err,str(err[:3])); check('nothing is missing',not got,str(got[:4])); b.close()
print('all good' if not bad else f'{len(bad)} faults'); sys.exit(bool(bad))
