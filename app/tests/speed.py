"""How fast and how heavy the canvas is on a phone. usage: speed.py STAGED_DIR [OUT.json]. ONLY=open,fly,pinch,fling,glow,wrap,walk,rest,memory picks parts. SLOW=4 is the processor slowdown, SIZE=390x844, SCALE=3.
script  milliseconds of our own JavaScript in one frame: everything in requestAnimationFrame and in touch handlers since the frame before, without the time inside the canvas's drawing calls. The aim is under 8.
canvas  milliseconds inside those calls, and how many there were. Without a graphics chip Chrome paints there and then when a list gets long, so this is drawing time and says little about a phone. The number of calls does.
frame   milliseconds from one frame to the next. Without a graphics chip this is mostly drawing, so a phone does far better.
memory  counted from outside the app: every ImageBitmap that was made and not closed, what is being unpacked at that moment, every canvas, the voice, and the screen's canvas three times, because browsers keep up to three copies."""
import sys,os,subprocess,time,json,shutil
from playwright.sync_api import sync_playwright
D=sys.argv[1]; OUT=sys.argv[2] if len(sys.argv)>2 else None; HERE=os.path.dirname(os.path.abspath(__file__)); PORT=int(os.environ.get('PORT','8801')); SLOW=float(os.environ.get('SLOW','4')); ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]; W,H=map(int,os.environ.get('SIZE','390x844').split('x')); SCALE=float(os.environ.get('SCALE','3'))
SPY='''(() => {
  const P = window.SPY = { on: false, f: [], acc: 0, last: 0, long: [], live: 0, peak: 0, voice: 0, now: 0, canv: [], cv: 0, n: 0 };
  for (const m of ['drawImage', 'fillRect', 'fillText', 'fill', 'stroke', 'strokeRect']) { const f = CanvasRenderingContext2D.prototype[m]; CanvasRenderingContext2D.prototype[m] = function (...a) { const t = performance.now(); f.apply(this, a); P.cv += performance.now() - t; P.n++; }; }
  const raf = window.requestAnimationFrame.bind(window); let q = []; // all callbacks of one frame together
  window.requestAnimationFrame = cb => { if (!q.length) raf(t => { const L = q; q = []; const a = performance.now(); for (const [f, id] of L) if (f) f(t); const b = performance.now(); if (P.on) { P.f.push([b - a + P.acc - P.cv, P.last ? t - P.last : 0, P.cv, P.n]); P.last = t; } P.acc = P.cv = P.n = 0; P.count(); }); q.push([cb, ++P.id || (P.id = 1)]); return P.id; };
  window.cancelAnimationFrame = id => { for (const x of q) if (x[1] === id) x[0] = null; };
  const add = EventTarget.prototype.addEventListener, seen = new WeakMap();
  EventTarget.prototype.addEventListener = function (n, f, o) { if (typeof f === 'function' && /^(pointer|wheel|click)/.test(n)) { const g = f; let w = seen.get(g); if (!w) seen.set(g, w = function (e) { const a = performance.now(); try { return g.call(this, e); } finally { P.acc += performance.now() - a; } }); f = w; } return add.call(this, n, f, o); };
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (P.on) P.long.push(Math.round(e.duration)); }).observe({ entryTypes: ['longtask'] });
  const make = window.createImageBitmap, size = new WeakMap(); // a picture made in a worker reaches the page as a message
  P.born = b => { if (size.has(b)) return b; const n = b.width * b.height * 4; size.set(b, n); P.live += n; P.count(); return b; };
  window.createImageBitmap = (...a) => make.apply(window, a).then(P.born);
  const close = ImageBitmap.prototype.close; ImageBitmap.prototype.close = function () { P.live -= size.get(this) || 0; size.delete(this); return close.call(this); };
  const od = Object.getOwnPropertyDescriptor(MessageEvent.prototype, 'data'); Object.defineProperty(MessageEvent.prototype, 'data', { get() { const d = od.get.call(this); if (d) for (const v of Object.values(d).flat()) if (v instanceof ImageBitmap && v.width) P.born(v); return d; } });
  const mk = document.createElement.bind(document); document.createElement = (t, o) => { const e = mk(t, o); if (t === 'canvas') P.canv.push(new WeakRef(e)); return e; };
  const dec = BaseAudioContext.prototype.decodeAudioData, V = []; BaseAudioContext.prototype.decodeAudioData = function (b) { return dec.call(this, b).then(x => { V.push(x.length * x.numberOfChannels * 4); P.voice = V.slice(-5).reduce((a, b) => a + b, 0); return x; }); };
  P.count = () => { const c = document.getElementById('c'), s = c ? c.width * c.height * 12 : 0; let o = 0; for (const r of P.canv) { const e = r.deref(); if (e) o += e.width * e.height * 4; } const w = typeof inWork === 'number' ? inWork * 1e6 : 0, sum = P.live + s + o + P.voice + w; P.now = sum; if (sum > P.peak) { P.peak = sum; P.at = { pictures: P.live, unpacking: w, screen: s, canvases: o, voice: P.voice }; } };
})()'''
def pct(a,p): a=sorted(a); return round(a[min(len(a)-1,int(len(a)*p))],1) if a else 0
res={}; bad=[]
srv=subprocess.Popen([sys.executable,HERE+'/serve.py',D,str(PORT)]); time.sleep(1)
want=lambda n: not ONLY or n in ONLY
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--autoplay-policy=no-user-gesture-required']); c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=SCALE,has_touch=True,is_mobile=True); g=c.new_page(); g.set_default_timeout(90000); g.on('pageerror',lambda e:bad.append(str(e))); g.add_init_script(SPY); x=c.new_cdp_session(g); x.send('Performance.enable'); x.send('Emulation.setCPUThrottlingRate',{'rate':SLOW})
    def met(): return {m['name']:m['value'] for m in x.send('Performance.getMetrics')['metrics']}
    def part(name,go,wait=None,secs=0):
        m0=met(); g.evaluate("Object.assign(SPY,{on:true,f:[],long:[],last:0,acc:0,peak:0})"); go()
        if wait: g.wait_for_function(wait)
        time.sleep(secs); r=g.evaluate("(SPY.on=false,{f:SPY.f,long:SPY.long,peak:SPY.peak,at:SPY.at})"); m1=met(); f=r['f'][1:] or [[0,0,0,0]]; s=[max(0,q[0]) for q in f]; d=[q[1] for q in f]; cv=[q[2] for q in f]; n=[q[3] for q in f]
        res[name]=dict(frames=len(f),script=dict(mid=pct(s,.5),p95=pct(s,.95),max=round(max(s),1),over8=sum(q>8 for q in s)),frame=dict(mid=pct(d,.5),p95=pct(d,.95),max=round(max(d))),main_per_frame=round((m1['TaskDuration']-m0['TaskDuration'])*1000/len(f),1),long=len(r['long']),canvas=dict(mid=pct(cv,.5),max=round(max(cv),1)),calls=dict(mid=pct(n,.5),max=max(n)),MB=round(r['peak']/1e6),at={k:round(v/1e6) for k,v in (r['at'] or {}).items()})
        q=res[name]; print(f"{name:8} frames {q['frames']:4}  script mid {q['script']['mid']:6} p95 {q['script']['p95']:6} max {q['script']['max']:6} over8 {q['script']['over8']:3} | canvas mid {q['canvas']['mid']:6} max {q['canvas']['max']:6} calls {q['calls']['mid']:4} to {q['calls']['max']:4} | frame mid {q['frame']['mid']:6} max {q['frame']['max']:6} | main {q['main_per_frame']:6} | peak {q['MB']} MB {q['at']}",flush=True)
    js=lambda s:(lambda:g.evaluate('()=>{'+s+'}'))
    pinch=lambda f,y=.4,speed=900:(lambda:x.send('Input.synthesizePinchGesture',dict(x=W*.5,y=H*y,scaleFactor=f,relativeSpeed=speed,gestureSourceType='touch')))
    def fling():
        for dx,dy in ((-1,-.4),(-1,.3),(.2,-1),(1,.2)): x.send('Input.synthesizeScrollGesture',dict(x=W*.5,y=H*.4,xDistance=dx*W*.38,yDistance=dy*W*.38,speed=1900,preventFling=False,gestureSourceType='touch')); time.sleep(.7)
    still="!fly&&!vel&&!morph&&!wish.size"
    g.goto(f'http://127.0.0.1:{PORT}/'); g.wait_for_function("mode==='intro'")
    if want('open'): part('open',lambda:None,"mode==='canvas'",.3)
    else: g.evaluate("skipIntro()"); g.wait_for_function("mode==='canvas'")
    g.evaluate("setHome(false)"); T="U.find(u=>u.id==='s05e01c')||U[60]"
    if want('rest'): time.sleep(1.5); part('rest',lambda:None,None,3)
    if want('fly'): part('fly in',js(f"enter({T},20)"),"!fly",.6); g.wait_for_function(still); part('fly out',js("$('bk').click()"),"!fly&&!morph",.4)
    if want('pinch'):
        def io():
            for k in range(3): pinch(6,.3+.1*k)()
            for k in range(4): pinch(.2)()
        part('pinch',io,None,.5); g.evaluate("leave&&mode==='walk'&&leave();overview(300)"); time.sleep(1.5)
    if want('fling'): g.evaluate(f"(()=>{{const u={T};Object.assign(cam,{{x:WW/2,y:u.y+u.h/2,z:9}});dirty=true}})()"); time.sleep(2); part('fling',fling,"!vel",.2); g.evaluate("overview(300)"); time.sleep(1)
    if want('glow'): g.evaluate("glow(X.people.reduce((a,p)=>p.t.length>a.t.length?p:a).t)"); part('glow in',lambda:None,"hlA===1",.2); part('glow pan',js("cam.z*=1.6"),None,.1); part('glow drag',lambda:[x.send('Input.synthesizeScrollGesture',dict(x=W*.5,y=H*.4,xDistance=d*W*.4,yDistance=d*W*.5,speed=500,gestureSourceType='touch')) for d in (-1,1)],"!vel",.1); g.evaluate("glow(null);overview(300)"); time.sleep(1.5)
    if want('wrap'): part('wrap',js("overview2()"),"!morph&&!fly",.2); part('unwrap',js("overview()"),"!morph&&!fly",.2); part('person',js("person(X.people.indexOf(X.people.reduce((a,p)=>p.t.length>a.t.length?p:a)))"),"!morph&&!fly&&hlA===1",.2); g.evaluate("closeSheet();overview(300)"); time.sleep(1.2)
    if want('walk'): g.evaluate(f"enter({T},20,{{play:true}})"); g.wait_for_function("playing&&pos.t>.5&&!fly"); part('walk',lambda:None,None,8); part('stand',js("stop()"),None,2); g.evaluate("$('bk').click()"); time.sleep(1.2)
    if want('memory'): # everywhere at the zoom where the sharp sheets come in, then deep inside
        def tour():
            for z in (24,40,110):
                for i in range(0,222,18): g.evaluate(f"(()=>{{const u=U.filter(u=>!u.blank)[{i}];Object.assign(cam,{{x:u.x+u.w/2,y:u.y+u.h/2,z:{z}}});keep();dirty=true}})()"); time.sleep(.35)
        part('memory',tour)
    b.close()
finally: srv.kill()
if OUT: json.dump(res,open(OUT,'w'),indent=1)
if bad: print('\n'.join('BAD '+q for q in bad)); sys.exit(1)
