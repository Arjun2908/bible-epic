"""Movie mode with the real films: opens two episodes, checks the second, the painting and the return, then a page where films are blocked.
Fails if any check fails. usage: movie.py STAGED_DIR [OUT_DIR]. PORT from the environment. Needs the network."""
import sys,os,subprocess,time,shutil,json,io
from playwright.sync_api import sync_playwright
from PIL import Image
D=sys.argv[1]; OUT=sys.argv[2] if len(sys.argv)>2 else None; H=os.path.dirname(os.path.abspath(__file__)); PORT=int(os.environ.get('PORT','8790')); URL=f'http://127.0.0.1:{PORT}/'; bad=[]
if OUT: os.makedirs(OUT,exist_ok=True)
F=json.load(open(D+'/films.json')); AT={a[0]:a[1] for f in F for a in f['units']}; X=json.load(open(D+'/index.json')); PART={a[0]:i for i,p in enumerate(X['parts']) for a in p['u']}
SIZES={'phone':dict(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True),'desktop':dict(viewport=dict(width=1440,height=860))}
def check(what,ok,note=''):
    if not ok: bad.append(f'{what} {note}')
    print('ok ' if ok else 'BAD',what,note,flush=True)
def look(png): # a small grey picture of the part above the captions
    a=list(Image.open(io.BytesIO(png)).convert('L').resize((48,27)).crop((0,0,48,19)).tobytes()); m=sum(a)/len(a); d=(sum((x-m)**2 for x in a)/len(a))**.5 or 1; return [(x-m)/d for x in a]
def page(b,who,csp=None):
    c=b.new_context(**SIZES[who]); g=c.new_page(); g.set_default_timeout(60000); g.on('pageerror',lambda e:bad.append(f'{who}: {e}'))
    if csp: g.route(URL,lambda r:(lambda x:r.fulfill(response=x,headers={**x.headers,'content-security-policy':csp}))(r.fetch()))
    g.goto(URL); g.wait_for_function("mode==='intro'||mode==='canvas'"); g.mouse.click(200,200); g.wait_for_function("mode==='canvas'"); return g
def film(g,who,unit,t):
    g.evaluate("([id,t])=>{if(mode==='walk')leave();enter(U.find(u=>u.id===id),0,{t})}",[unit,t]); g.wait_for_function(f"$('wv').textContent.length>0&&Math.abs(pos.t-{t})<1"); g.wait_for_selector('.mw:visible')
    g.click('.mw'); g.wait_for_function('movieState()&&movieState().shown'); s=g.evaluate('movieState().frame'); check(f'{who} {unit}: the film opens at the right second',abs(s-AT[unit]-t)<1,f'asked {AT[unit]+t:.2f}, saw {s:.2f}'); check(f'{who} {unit}: nothing but the film',g.evaluate("getComputedStyle($('mv')).position==='fixed'&&!$('mv').classList.contains('on')"))
    g.wait_for_function("document.body.classList.contains('mv')"); g.evaluate('movieState().v.pause()'); time.sleep(.5); r=g.evaluate("(()=>{const m=movieState();return {f:m.frame,k:m.u.d.shots.filter(q=>q[0]<=pos.t).pop()[2],n:m.u.N,h:m.u.d.h}})()")
    g.evaluate("$('mv').querySelector('.mv-o').style.visibility='hidden'"); box=g.evaluate("(()=>{const r=movieState().v.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}})()"); im=Image.open(io.BytesIO(g.screenshot(clip=box)));
    if im.height>im.width: im=im.rotate(90,expand=True)
    if OUT: im.convert('RGB').save(f'{OUT}/movie-{who}-{unit}.jpg')
    o=io.BytesIO(); im.save(o,'PNG'); a=look(o.getvalue()); p=f'{D}/h/{PART[unit]}.webp'
    if os.path.exists(p) and r['h']:
        B=open(p,'rb').read(); sc=[]
        for k in range(r['n']): i,n=r['h'][2*k],r['h'][2*k+1]; sc.append(sum(x*y for x,y in zip(a,look(B[i:i+n])))/len(a) if n else -9)
        check(f'{who} {unit}: the film shows this painting',max(sc)==sc[r['k']],f"painting {r['k']}, best match {sc.index(max(sc))}")
    g.evaluate("$('mv').querySelector('.mv-o').style.visibility=''"); g.keyboard.press('Escape'); g.wait_for_function("!movieState()&&mode==='walk'"); time.sleep(.2); q=g.evaluate("({id:pos.u.id,t:pos.t,kept:here.t,full:!!document.fullscreenElement,free:!document.body.classList.contains('mv')})"); d=AT[q['id']]+q['t']-r['f']
    check(f'{who} {unit}: leaving returns within half a second',abs(d)<.5 and abs(q['kept']-q['t'])<.01,f'{d:+.3f} s'); check(f'{who} {unit}: the page is back',q['free'] and not q['full'])
srv=subprocess.Popen([sys.executable,H+'/serve.py',D,str(PORT)]); time.sleep(1)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--autoplay-policy=no-user-gesture-required','--mute-audio'])
        for who,unit,t in (('phone','s01e01b',200),('desktop','s08e07b',188)):
            try: film(page(b,who),who,unit,t)
            except Exception as e: bad.append(f'{who} {unit}: {str(e)[:300]}')
        try:
            g=page(b,'phone',"media-src 'self' blob:"); g.evaluate("enter(U[1],5)"); g.wait_for_function("$('wv').textContent.length>0"); time.sleep(5); check('blocked: no Watch button',g.locator('.mw:visible').count()==0); check('blocked: openMovie refuses',g.evaluate("openMovie(pos.u,pos.t)")is False and g.evaluate('mode')=='walk')
        except Exception as e: bad.append(f'blocked: {str(e)[:300]}')
        b.close()
finally: srv.kill()
print('\n'.join(['']+['BAD '+x for x in bad]) if bad else 'all good'); sys.exit(bool(bad))
