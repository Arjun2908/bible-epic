"""Without seeing, without pointing, with large letters, on a small phone. usage: access.py STAGED_DIR [OUT_DIR]. Needs the network for the films."""
import os,sys,subprocess,time,shutil
from playwright.sync_api import sync_playwright
OUT=sys.argv[2] if len(sys.argv)>2 else None; OUT and os.makedirs(OUT,exist_ok=True); bad=0
srv=subprocess.Popen([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'serve.py'),sys.argv[1],'8836'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
def ck(n,ok,x=''):
    global bad; bad+=not ok; print('ok ' if ok else 'BAD',n,x,flush=True)
# every control that can be seen: has it a name, is it big enough for a finger, does it hang over the edge, is it covered by another
LOOK='''()=>{const out=[],seen=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>1&&r.height>1&&s.visibility!=='hidden'&&+s.opacity>.1&&!e.closest('[hidden],[inert]')&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth};
for(const e of document.querySelectorAll('button,input,select,[role=slider],[tabindex="0"]')){if(!seen(e))continue;const r=e.getBoundingClientRect(),n=(e.getAttribute('aria-label')||(e.getAttribute('aria-labelledby')?'x':'')||e.innerText||(e.labels&&e.labels[0]&&e.labels[0].innerText)||'').trim(),id=e.id||n.slice(0,20)||e.className;if(!n)out.push('no name: '+id);if(e.tagName==='BUTTON'&&(r.width<43.5||r.height<43.5)&&e.id!=='vim')out.push(`small: ${id} ${Math.round(r.width)}x${Math.round(r.height)}`);if(document.documentElement.scrollWidth>innerWidth+1)out.push('the page is wider than the screen')}
for(const im of document.images)if(!im.hasAttribute('alt'))out.push('picture without alt');return [...new Set(out)].slice(0,8)}'''
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--autoplay-policy=no-user-gesture-required','--mute-audio'])
    for size,px in ((390,844),16),((320,568),16),((390,844),30),((844,390),16),((1280,800),16):
        c=b.new_context(viewport=dict(width=size[0],height=size[1]),has_touch=size[0]<1000,is_mobile=size[0]<1000,reduced_motion='reduce' if size[0]==320 else 'no-preference'); c.add_init_script("for(const [k,v] of [['welcomed',1],['hints',{strip:1,tap:1,film:1,close:1,eye:1,swipe:1,tabs:1,canvas:1,land:1}]])try{localStorage.setItem('emmaus.next.'+k,JSON.stringify(v))}catch{}"); g=c.new_page(); g.set_default_timeout(20000); err=[]; g.on('pageerror',lambda e:err.append(str(e)[:200])); E=g.evaluate; at=f'{size[0]}x{size[1]}'+(' large letters' if px>16 else '')
        def look(n):
            q=E(LOOK); ck(f'{at}: {n}',not q,q or ''); OUT and g.screenshot(path=f"{OUT}/{at.replace(' ','-')}-{n.replace(' ','-')}.jpg",type='jpeg',quality=75)
        g.goto('http://localhost:8836/'); g.wait_for_function('document.documentElement.dataset.ready'); px>16 and g.add_style_tag(content=f'html{{font-size:{px}px!important}}'); time.sleep(1); look('story')
        for v in ('canvas','land','people'): g.click(f'#tabs [data-v={v}]'); time.sleep(3); look(v)
        E("go('person',{p:'david'})"); time.sleep(1); look('person'); E("go('canvas',{e:1})"); time.sleep(2); look('echoes'); E('Echo.open(2)'); time.sleep(1); look('an echo'); g.keyboard.press('Escape'); time.sleep(.6); ck(f'{at}: Escape leaves the echo',not E('Echo.on'))
        E("go('home')"); time.sleep(.6)
        for n,q in ('together','#htog'),('about','#habout'),('find','#hfind'): g.click(q); time.sleep(.6); look(n); ck(f'{at}: the pointer of the keyboard is in {n}',E("document.getElementById('sheet').contains(document.activeElement)")); g.keyboard.press('Escape'); time.sleep(.3); ck(f'{at}: Escape closes {n}',E("document.getElementById('sheet').hidden"))
        E("openMoment(byId.get('s08e07b'),30)"); g.wait_for_function('Moment.state.shown'); time.sleep(1); ck(f'{at}: the verse is there for a screen reader',len(g.locator('#vs').text_content())>10)
        if not E('Moment.state.cine'): look('moment'); g.click('#mmore'); time.sleep(.6); look('this painting'); g.keyboard.press('Escape'); time.sleep(.4)
        g.keyboard.press('Escape'); time.sleep(.8); g.keyboard.press('Escape') if E('Moment.on') else 0; time.sleep(.8); ck(f'{at}: Escape leaves the film',not E('Moment.on'))
        if size[0]==1280: # only the keyboard
            seen=[]
            for _ in range(14): g.keyboard.press('Tab'); seen.append(E("document.activeElement.id||document.activeElement.innerText"))
            ck('Tab reaches the main controls',{'hgo','hfind','hrib'}<=set(seen),seen)
        ck(f'{at}: no errors',not err,err[:3]); c.close()
    b.close()
finally: srv.kill()
print('BAD' if bad else 'all good',bad); sys.exit(bool(bad))
