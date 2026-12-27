"""Can the app be used without seeing, without pointing, and with large letters? usage: access.py STAGED_DIR OUT_DIR. The full data or the small edition.
It runs in parts of at most about two minutes: phone-walk, phone-panels, the same for small, sideways, desktop and for the three with large letters (big, big-sideways, big-desktop), then keys, ways, voice, touch.
ONLY=phone,keys picks parts by the start of their names. On a machine with others, LOCK=/tmp/browser.lock takes that lock for each part and gives it back in between: do not put flock around the whole test.
Writes to OUT: a picture of every screen, and heard-*.txt, every screen in the order in which a screen reader says it. Read those files: a machine cannot judge them.
axe-core comes from AXE=path/to/axe.min.js, or from npm. Without a network that one check is left out, and the test says so."""
import sys,os,subprocess,time,shutil,tempfile,glob,io,fcntl
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
D,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True); H=os.path.dirname(os.path.abspath(__file__)); PORT=int(os.environ.get('PORT','8791')); ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
bad=[]; left_out=[]
def axe_():
    f=os.environ.get('AXE')
    if f: return open(f).read()
    c=os.path.join(tempfile.gettempdir(),'emmaus-axe'); f=c+'/package/axe.min.js'
    if not os.path.exists(f):
        os.makedirs(c,exist_ok=True)
        try: subprocess.run(['npm','pack','axe-core@4'],cwd=c,check=True,capture_output=True,timeout=90); subprocess.run(['tar','xzf',glob.glob(c+'/*.tgz')[0]],cwd=c,check=True)
        except Exception as e: left_out.append(f'axe-core could not be fetched ({type(e).__name__})'); return None
    return open(f).read()
AXE=axe_()
SIZES={'phone':dict(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True),'small':dict(viewport=dict(width=360,height=640),device_scale_factor=2,has_touch=True,is_mobile=True),'sideways':dict(viewport=dict(width=844,height=390),device_scale_factor=2,has_touch=True,is_mobile=True),'desktop':dict(viewport=dict(width=1440,height=860))}

def heard(cdp):
    """The accessibility tree as lines, in reading order."""
    N=cdp.send('Accessibility.getFullAXTree')['nodes']; I={n['nodeId']:n for n in N}; out=[]
    def go(i,d):
        n=I.get(i)
        if not n: return
        r=n.get('role',{}).get('value',''); t=n.get('name',{}).get('value','').strip(); P={p['name']:p['value'].get('value') for p in n.get('properties',[])}
        leaf=r in ('button','StaticText','img','image','heading','slider','searchbox','combobox','textbox','option','link'); show=not n.get('ignored') and r not in ('generic','none','InlineTextBox','RootWebArea','ListMarker','LineBreak') and (t or r in ('dialog','main','banner','navigation'))
        if show:
            S=[k if v is True else f'{k} {v}' for k,v in P.items() if k in ('expanded','pressed','focused','modal','level','live') and v not in (None,'','off') and not (k in('focused','modal') and v is False)]; desc=n.get('description',{}).get('value','')
            out.append('  '*d+f"{t}  [{r}{', '+', '.join(S) if S else ''}]"+(f'  ({desc})' if desc else ''))
        if show and (r in ('button','img','image','option','combobox','slider','searchbox') or r=='heading' and I.get((n.get('childIds') or ['-'])[0],{}).get('role',{}).get('value')!='button'): return
        for c in n.get('childIds',[]): go(c,d+(1 if show else 0))
    root=[n for n in N if not n.get('parentId')]; go(root[0]['nodeId'],0); return out

# every piece of text and every icon that can be seen: its colour, size and place
MARKS="""()=>{const out=[],seen=(e,r)=>{const x=r.left+r.width/2,y=r.top+r.height/2;if(r.width<2||r.height<2||x<0||y<0||x>innerWidth||y>innerHeight)return false;const t=document.elementFromPoint(x,y);return t&&(t===e||e.contains(t)||t.contains(e)||t.id==='ws'||t.closest('#ws'))};
const W=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=W.nextNode()){const e=n.parentElement;if(!n.data.trim()||!e.getClientRects().length||e.closest('.vh,#ws,#wd,script,option'))continue;const s=getComputedStyle(e);if(s.visibility==='hidden')continue;const R=document.createRange();R.selectNodeContents(n);for(const r of R.getClientRects()){let a=r.top,b=r.bottom,p=e;while(p=p.parentElement){const o=getComputedStyle(p);if(o.overflowY!=='visible'){const q=p.getBoundingClientRect();a=Math.max(a,q.top);b=Math.min(b,q.bottom-(p.id==='wv'?46:0))}}if(b-a<r.height*.6||!seen(e,r))continue;out.push(['text',n.data.trim().slice(0,30),s.color,parseFloat(s.fontSize),+s.fontWeight,r.left,a,r.right,b])}}
for(const v of document.querySelectorAll('svg')){const r=v.getBoundingClientRect();if(r.width&&v.checkVisibility({visibilityProperty:true})&&seen(v.parentElement,r))out.push(['icon',v.closest('button')?.getAttribute('aria-label')||v.closest('button')?.textContent||'',getComputedStyle(v).color,0,0,r.left,r.top,r.right,r.bottom])}return out}"""
def lum(c): c=np.asarray(c,float)/255; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); return c@np.array([.2126,.7152,.0722])
def contrast(g,where,worst):
    g.evaluate("$('toast').hidden=true"); M=g.evaluate(MARKS); st=g.add_style_tag(content="*,*::placeholder{color:transparent!important;transition:none!important;caret-color:transparent!important;outline-color:transparent!important}#toast{opacity:0}"); time.sleep(.15); im=Image.open(io.BytesIO(g.screenshot(type='png'))).convert('RGB'); st.evaluate('e=>e.remove()'); k=im.width/g.viewport_size['width']; A=np.asarray(im)
    for kind,t,c,fs,w,x0,y0,x1,y1 in M:
        P=A[max(0,int(y0*k)):int(y1*k)+1,max(0,int(x0*k)):int(x1*k)+1].reshape(-1,3)
        if not len(P): continue
        f=[float(x) for x in c[c.index('(')+1:-1].replace('/',',').split(',')[:3]]; lf=lum(f); lb=lum(P); r=np.where(lb>lf,(lb+.05)/(lf+.05),(lf+.05)/(lb+.05)); v=float(np.percentile(r,1)); need=3 if kind=='icon' else 4.5
        if v<worst.get(kind,(99,))[0]: worst[kind]=(round(v,2),t,where)
        if v<need: bad.append(f'{where}: contrast {v:.2f} for {kind} "{t}"')

TARGETS="""()=>[...document.querySelectorAll('button,input,select,[role=slider]')].filter(e=>e.getClientRects().length&&e.checkVisibility({visibilityProperty:true})&&!e.disabled).map(e=>{const r=e.getBoundingClientRect();return [e.getAttribute('aria-label')||e.textContent.slice(0,30)||e.id,Math.round(r.width*10)/10,Math.round(r.height*10)/10]}).filter(a=>a[1]<43.9||a[2]<43.9)"""
# nothing wider than the screen, no letter cut off by its box, no control under another one
CUT="""()=>{const out=[];const vis=e=>e.getClientRects().length&&e.checkVisibility({visibilityProperty:true})&&!e.closest('.vh,#ws,#wd,.sn,.st,[aria-hidden=true]:not(#ww)');
for(const e of document.querySelectorAll('button,h1,h2,h3,p,b,small,output,label,select')){if(!vis(e))continue;const r=e.getBoundingClientRect(),n=(e.textContent||'').trim().slice(0,34);if(!r.width||!n)continue;if(r.left<-1||r.right>innerWidth+1)out.push('off the side: '+n);if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline'&&e.clientWidth)out.push('too wide for its box: '+n);if(e.tagName==='BUTTON'&&e.scrollHeight>e.clientHeight+3)out.push('too high for its box: '+n)}
const B=[...document.querySelectorAll('button,#wr,#wh')].filter(e=>vis(e)&&!e.closest('#sb,#home,#land,.hf'));for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){if(B[i].contains(B[j]))continue;const box=e=>{const R=document.createRange();R.selectNodeContents(e);const r=e.tagName==='BUTTON'?e.getBoundingClientRect():R.getBoundingClientRect(),c=e.closest('#wa,#wm,#wl'),q=c?c.getBoundingClientRect():{top:-1e9,bottom:1e9};return {left:r.left,right:r.right,top:Math.max(r.top,q.top),bottom:Math.min(r.bottom,q.bottom)}},a=box(B[i]),b=box(B[j]),top=e=>{const r=e.getBoundingClientRect(),t=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return t&&(e===t||e.contains(t))};if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>2&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2&&top(B[i])&&top(B[j]))out.push('overlap: '+B[i].textContent.trim().slice(0,20)+B[i].id+' / '+B[j].textContent.trim().slice(0,20)+B[j].id)}
for(const e of document.querySelectorAll('.ctl button,.hd button,#nav button')){if(!vis(e))continue;const r=e.getBoundingClientRect();if(r.top<-1||r.bottom>innerHeight+1)out.push('off the bottom: '+(e.getAttribute('aria-label')||e.textContent))}
const v=document.getElementById('wv');if(vis(v)&&v.clientHeight<(document.querySelector('#wa:not([hidden]),#wm:not([hidden])')?50:90))out.push('room for the words is only '+v.clientHeight+' px');return out}"""

# a stand-in for the voice of the device, which a test machine does not have
VOICE="""window.SPOKEN=[];Object.defineProperty(window,'speechSynthesis',{value:{speak(u){if(!u.text.trim())return;SPOKEN.push(u.text);setTimeout(()=>u.onstart&&u.onstart(),50);this.t=setTimeout(()=>u.onend&&u.onend(),2500)},cancel(){clearTimeout(this.t)},getVoices(){return[]}}})"""
class Page:
    def __init__(s,b,who,conf,big=0):
        s.who=who+('-big' if big else ''); s.c=b.new_context(**conf,reduced_motion='reduce'); s.c.add_init_script(VOICE); s.g=g=s.c.new_page(); g.set_default_timeout(60000); g.on('pageerror',lambda e:bad.append(f'{s.who}: {e}')); s.cdp=s.c.new_cdp_session(g); s.n=0; s.worst={}
        if big: s.cdp.send('Page.enable'); s.cdp.send('Page.setFontSizes',{'fontSizes':{'standard':16*big,'fixed':13*big}})
        g.goto(f'http://127.0.0.1:{PORT}/'); g.wait_for_function("mode==='canvas'&&$('load').hidden"); time.sleep(.5)
    def ok(s,what,js,arg=None):
        v=s.g.evaluate(js,arg)
        if not v: bad.append(f'{s.who}: {what}')
        print(s.who,'ok ' if v else 'BAD',what,flush=True); return v
    def look(s,name,axe=True):
        g=s.g; s.n+=1; time.sleep(.5); g.screenshot(path=f'{OUT}/{s.who}-{s.n:02d}-{name}.jpg',type='jpeg',quality=80); L=heard(s.cdp); open(f'{OUT}/heard-{s.who}-{s.n:02d}-{name}.txt','w').write('\n'.join(L)+'\n')
        for x in g.evaluate(CUT): bad.append(f'{s.who} {name}: {x}')
        for x in g.evaluate(TARGETS): bad.append(f'{s.who} {name}: small target {x}')
        contrast(g,f'{s.who} {name}',s.worst)
        if AXE and axe:
            if not g.evaluate("!!window.axe"): g.evaluate(AXE)
            for v in g.evaluate("axe.run(document,{resultTypes:['violations'],rules:{'color-contrast':{enabled:false}}}).then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.length,v.nodes[0].html.slice(0,140)]))"): bad.append(f'{s.who} {name}: axe {v}')
        print(s.who,'saw',name,flush=True)

# the brightest paintings, where letters are hardest to read
BRIGHT="""()=>{const c=document.createElement('canvas');c.width=micro.width;c.height=micro.height;const x=c.getContext('2d');x.drawImage(micro,0,0);const d=x.getImageData(0,0,c.width,c.height).data,B=[];for(const u of U){if(u.blank)continue;for(let k=0;k<u.N;k++){const r=rect(u,k),w=u.C*12/r.n;let s=0,n=0;for(let a=Math.floor(u.mx+r.c*w);a<u.mx+(r.c+1)*w-.5;a++)for(let b=Math.floor(u.my+r.r*5);b<u.my+r.r*5+5;b++){const i=4*(b*c.width+a);s+=d[i]+d[i+1]+d[i+2];n++}B.push([s/n/3,u.i,k])}}B.sort((a,b)=>b[0]-a[0]);const seen=new Set();return B.filter(b=>!seen.has(b[1])&&seen.add(b[1])).slice(0,3)}"""

def screens(b,who,conf,big,half):
    p=Page(b,who,conf,big); g=p.g; p.n=0 if half=='walk' else 20; wait="$('ww').textContent.length>5"
    if half=='walk': walks(p,g,wait,big)
    else: panels(p,g)
    print(p.who,'lowest contrast',p.worst); p.c.close()
def walks(p,g,wait,big):
    if big: p.ok('the page takes the shape for large letters',"document.documentElement.classList.contains('xl')")
    p.look('home'); bright=g.evaluate(BRIGHT)
    for i,(v,u,k) in enumerate(bright): g.evaluate(f'enter(U[{u}],{k})'); g.wait_for_function(wait); time.sleep(.6); p.look(f'bright{i}',i==0)
    # the longest verse and the longest title
    g.evaluate("enter(U.reduce((a,u)=>u.title.length>a.title.length&&!u.blank?u:a),0)"); g.wait_for_function(wait); g.evaluate("(()=>{const d=pos.u.d,b=d.beats.reduce((a,x)=>x[1].map(y=>y[0]).join().length>a[1].map(y=>y[0]).join().length?x:a);pos.t=b[1][0][1]+.1;sync(true)})()"); p.look('longest')
    g.click('#wz'); p.look('letters'); g.click('#wa .sz button:nth-child(3)'); g.keyboard.press('Escape'); p.look('largest-verse'); g.evaluate("setLetters(0)")
    g.click('#wc'); g.click('#wm button:nth-child(1)'); time.sleep(.6); p.look('time'); g.evaluate("stop();fold()")
    g.evaluate("enter(X.parts[8].units[1],20,{play:true})"); g.wait_for_function('playing&&pos.t>0'); time.sleep(1.5); p.look('playing'); g.evaluate("stop();setLift(true)"); p.look('lifted')
    g.evaluate("leave();enter(U.find(u=>u.blank),2)"); g.wait_for_function(wait); p.look('unpainted')
    g.evaluate("leave();enterScene(X.scenes[0])"); time.sleep(2.5); p.look('scene')
def panels(p,g):
    for m in ('people','echoes','find','together'): g.evaluate("setHome(false)"); g.click(f'#nav [data-m={m}]'); time.sleep(1.5); p.look(m); g.keyboard.press('Escape')
    g.evaluate('person(18)'); time.sleep(1.2); p.look('person'); g.evaluate("closeSheet();find({q:'bread',open:[],key:'',top:0})"); g.wait_for_function("document.querySelectorAll('.li.sr').length>0"); time.sleep(1.2); p.look('found'); g.evaluate("closeSheet();scenes()"); time.sleep(1.5); p.look('scenes')
    g.evaluate("closeSheet();openPair(7)"); time.sleep(1.2); p.look('pair'); g.evaluate("$('pair').hidden=true;closeSheet()"); g.click('#nav [data-m=land]'); time.sleep(3); p.look('land'); g.click('#landp'); time.sleep(1.5); p.look('places')

def listen(g): g.evaluate("window.LOG=[];new MutationObserver(()=>{const t=$('say').textContent;if(t)LOG.push(t)}).observe($('say'),{childList:true,characterData:true,subtree:true})")
def said_(g): time.sleep(.6); return g.evaluate("LOG.splice(0)")

def keys(b):
    """The whole app with nothing but a keyboard, and what is announced on the way."""
    p=Page(b,'keys',SIZES['desktop']); g=p.g; K=g.keyboard; foc="(document.activeElement.id||document.activeElement.textContent.slice(0,40))"
    listen(g)
    def tab(n=1,k='Tab'): [K.press(k) for _ in range(n)]
    def said(): return said_(g)
    seen=[]
    for _ in range(12): tab(); seen.append(g.evaluate(foc)); g.evaluate("document.activeElement===document.body||document.activeElement.matches(':focus-visible')&&parseFloat(getComputedStyle(document.activeElement).outlineWidth)>=2") or bad.append('keys: no visible focus on '+seen[-1])
    print('keys tab order at home',seen); p.ok('Tab reaches the canvas, the three buttons and the menu',"s=>['c','hb','hi','Canvas','Land','People','Echoes','Find','Together'].every(x=>s.includes(x))",seen)
    # the arrow keys
    g.evaluate('cv.focus()'); K.press('ArrowRight'); s=said(); print('keys said',s); p.ok('whole canvas: an arrow key names an episode','s=>s.length===1&&/paintings/.test(s[0])',s); a=g.evaluate('chosen.u.i'); K.press('ArrowRight'); p.ok('and moves to the next one',f'chosen.u.i==={a}+1'); K.press('ArrowDown'); p.ok('down goes to another line',f'chosen.u.y>U[{a}].y'); said(); p.look('ring-episode',False)
    for _ in range(9): K.press('+')
    said(); p.ok('close enough to see one painting','isClose()'); a=g.evaluate('chosen.k'); K.press('ArrowRight'); s=said(); print('keys said',s); p.ok('close: an arrow key moves one painting and describes it',f"s=>chosen.k==={a}+1&&s.length===1&&s[0].length>60",s); K.press('ArrowDown'); p.ok('down moves a row',f'rowOf(chosen.u,chosen.k)>rowOf(chosen.u,{a})'); K.press('ArrowUp'); p.ok('up comes back',f'chosen.k==={a}+1'); said(); p.look('ring-painting',False)
    p.ok('200 steps to the right never stick',"(()=>{const S=new Set();for(let i=0;i<200;i++){canvasKey({key:'ArrowRight'});S.add(chosen.u.g+chosen.k)}return S.size>190})()"); said()
    K.press('Enter'); g.wait_for_function("mode==='walk'&&$('ww').textContent.length>5"); p.ok('Enter steps in, and the focus is on the title',"document.activeElement===$('wh')"); p.ok('the canvas behind is passed over',"cv.getAttribute('aria-hidden')==='true'&&cv.tabIndex===-1"); said()
    order=[]
    for _ in range(9): tab(); order.append(g.evaluate("document.activeElement.getAttribute('aria-label')||document.activeElement.textContent.slice(0,30)||document.activeElement.id"))
    print('keys tab order while walking',order)
    p.c.close()

def voice(b):
    """What is announced, and the paintings described aloud."""
    p=Page(b,'voice',SIZES['desktop']); g=p.g; K=g.keyboard; listen(g); said=lambda:said_(g)
    # steps: said once each, with the words, and never while the narration plays
    g.evaluate("enter(U[0],0)"); g.wait_for_function("$('ww').textContent.length>5"); said(); g.focus('#wn'); steps=[]
    for _ in range(4): K.press('Enter'); x=said(); steps.append(x)
    print('keys steps',steps); p.ok('each step is announced exactly once','s=>s.every(x=>x.length===1)',steps); p.ok('the focus stays on Next painting',"document.activeElement===$('wn')")
    g.evaluate("describe=true"); K.press('Enter'); s=said(); print('keys described',s); p.ok('with descriptions on, the painting is described too',"s=>s.length===1&&s[0].includes(pos.u.d.tiles[focus.k][0])",s); g.evaluate("describe=false")
    g.focus('#wg'); K.press('Enter'); g.wait_for_function('playing&&pos.t>0'); time.sleep(2); K.press('ArrowRight'); time.sleep(1); g.evaluate("toast('A message')"); s=said(); p.ok('nothing is announced over the narration','s=>s.length===0',s); g.focus('#wg'); K.press('Enter'); s=said(); p.ok('what was held back is said at the pause',"s=>s.length===1&&s[0]==='A message'",s)
    # descriptions aloud: the narration waits at the end of the verse and then goes on
    g.evaluate("enter(U[0],0).then(()=>{describe=true;const b=pos.u.d.beats[1];pos.t=end(b)-1;sync(true);start()})"); g.wait_for_function('!!telling',timeout=20000); t=g.evaluate('pos.t'); p.ok('the narration is silent while the paintings are described',"!vo&&SPOKEN.length===1&&pos.u.d.tiles.filter(t=>t[0]&&SPOKEN[0].includes(t[0])).length===1"); time.sleep(1); p.ok('and the place stands still',f'pos.t==={t}'); g.wait_for_function(f'!telling&&pos.t>{t}+.5',timeout=60000); p.ok('and goes on by itself','playing&&!!vo'); g.evaluate("describe=false;stop()"); said()
    # one description for a verse, and each painting once, also where a painting spans two verses
    for unit in ('s01e01a','s02e01a'):
        g.evaluate("""id=>{SPOKEN.length=0;describe=true;speechSynthesis.speak=u=>{if(u.text.trim()){SPOKEN.push([pos.beat,u.text]);setTimeout(()=>u.onend(),10)}};const u=U.find(x=>x.id===id);enter(u,0).then(()=>{start();window.JUMP=setInterval(()=>{if(telling||pos.u!==u)return;const b=u.d.beats,e=end(b[pos.beat]);if(pos.t<e-.6){pos.t=e-.4;describing.t=pos.t;sync();speak(u,pos.t)}},60)})}""",unit)
        g.wait_for_function("SPOKEN.length>9||pos.beat>24",timeout=90000); L=g.evaluate("clearInterval(JUMP),describe=false,stop(),SPOKEN.slice()"); print('voice told',unit,[a for a,_ in L]); p.ok('at most one description for a verse','L=>L.length>5&&new Set(L.map(x=>x[0])).size===L.length',L); p.ok('and no painting told twice','L=>new Set(L.map(x=>x[1])).size===L.length',L)
    g.evaluate("leave();find()"); time.sleep(.3); p.ok('nothing that was said lies about on a later page',"$('say').textContent===''"); p.c.close()

def ways(b):
    """In and out of every panel with the keys. Escape does what the visible way back does."""
    p=Page(b,'ways',SIZES['desktop']); g=p.g; K=g.keyboard; listen(g); said=lambda:said_(g)
    def tab(n=1,k='Tab'): [K.press(k) for _ in range(n)]
    g.evaluate("enter(U[0],0)"); g.wait_for_function("$('ww').textContent.length>5")
    g.focus('#wz'); K.press('Enter'); p.ok('the drawer takes the focus',"$('wa').contains(document.activeElement)"); K.press('Escape'); p.ok('Escape closes it and gives the focus back',"$('wa').hidden&&document.activeElement===$('wz')&&mode==='walk'")
    K.press('Escape'); p.ok('Escape leaves the painting',"mode==='canvas'&&document.activeElement===cv")
    for m in ('people','echoes','find','together'):
        g.focus(f'#nav [data-m={m}]'); K.press('Enter'); time.sleep(.5); p.ok(m+': the focus goes in',"$('sheet').contains(document.activeElement)"); n=g.evaluate("stops($('sheet')).length"); tab(3); ins=g.evaluate("$('sheet').contains(document.activeElement)"); tab(n+1); p.ok(m+': and stays in, forwards and back',f"{str(ins).lower()}&&$('sheet').contains(document.activeElement)"); g.focus('#sx'); tab(1,'Shift+Tab'); p.ok(m+': round the corner',"$('sheet').contains(document.activeElement)"); K.press('Escape'); time.sleep(.3); p.ok(m+': Escape closes it and gives the focus back',f"$('sheet').hidden&&document.activeElement.dataset.m==='{m}'"); said()
    # a book, an episode, and the way back to the same row
    g.focus('#nav [data-m=find]'); K.press('Enter'); time.sleep(.4); g.evaluate("[...document.querySelectorAll('#sb h4 button')][8].focus()"); K.press('Enter'); tab(2); w=g.evaluate("document.activeElement.textContent"); K.press('Enter'); g.wait_for_function("mode==='walk'&&$('ww').textContent.length>5"); p.ok('the back button leads to Find',"$('bkt').textContent==='Find'"); K.press('Escape'); time.sleep(.5); p.ok('back on the same episode in the list','w=>document.activeElement.textContent===w',w)
    K.press('Escape'); p.ok('Escape closes the list',"$('sheet').hidden"); g.focus('#nav [data-m=find]'); K.press('Enter'); g.focus('#q'); K.type('bread'); g.wait_for_function("document.querySelectorAll('.li.sr').length>0"); s=said(); print('keys found',s); p.ok('the number of finds is announced',"s=>s.length>0&&/passages/.test(s[s.length-1])",s); K.press('Escape'); p.ok('Escape works from the search field',"$('sheet').hidden")
    g.evaluate('echoes()'); time.sleep(.3); g.evaluate("$('sb').querySelector('.sn button').focus()"); K.press('Enter'); p.ok('a pair takes the focus',"document.activeElement===$('pt')"); tab(9); p.ok('and keeps it',"$('pair').contains(document.activeElement)"); said(); K.press('ArrowRight'); s=said(); p.ok('the next pair is read out','s=>s.length===1&&s[0].length>60',s); K.press('Escape'); time.sleep(.2); p.ok('Escape goes back to the list of pairs',"$('pair').hidden&&$('sheet').contains(document.activeElement)"); K.press('Escape')
    g.focus('#nav [data-m=land]'); K.press('Enter'); time.sleep(1); g.focus('#landp'); K.press('Enter'); time.sleep(.6); p.ok('places: the focus goes in',"$('sheet').contains(document.activeElement)"); K.press('Escape'); time.sleep(.3); p.ok('places: and comes back',"$('sheet').hidden&&$('land').contains(document.activeElement)"); K.press('Escape'); p.ok('Escape leaves the Land','!landOn')
    marked="document.querySelector('#nav [aria-current]').dataset.m"
    g.evaluate("find({q:'',open:[0],key:'',top:0})"); p.ok('the menu marks Find, whoever opened it',marked+"==='find'"); g.evaluate("[...$('sb').querySelectorAll('.inn button')][1].click()"); g.wait_for_function("mode==='walk'"); g.evaluate("$('bk').click()"); p.ok('and after the way back',marked+"==='find'"); g.evaluate("closeSheet();openPair(3);$('pa').click()"); g.wait_for_function("mode==='walk'"); time.sleep(.5); K.press('Escape'); time.sleep(.3); p.ok('back to an echo: the echo is open and the menu marks Echoes',"!$('pair').hidden&&"+marked+"==='echoes'"); K.press('Escape'); K.press('Escape')
    g.evaluate("Land.open()"); g.wait_for_function("landOn&&Land.all.length"); g.evaluate("Land.place('Bethlehem')"); g.wait_for_function("document.querySelector('.lwho button')"); g.evaluate("document.querySelector('.lwho button').click()"); g.wait_for_function("sheetOn==='person'"); K.press('Escape'); time.sleep(.5); p.ok('a person opened from a place: Escape leads back to the place',"landOn&&sheetOn==='landplace'&&$('sh').textContent==='Bethlehem'"); g.evaluate("Land.close();closeSheet(true)")
    g.evaluate("enterScene(X.scenes.find(s=>s.id==='giant'))"); g.wait_for_function("pos.u.d&&pos.shot>=0&&pos.t>scene.a+1.5"); g.evaluate("stop();(()=>{const S=pos.u.d.shots,i=S.findIndex(s=>s[0]>scene.a&&s[1]<scene.b&&pos.u.d.tiles[s[2]][2].length);pos.t=S[i][0]+.3;sync(true)})();setLift(true)"); a=g.evaluate("pos.t"); g.evaluate("document.querySelector('#wl .fs button').click()"); g.wait_for_function("sheetOn==='person'"); K.press('Escape'); time.sleep(1); p.ok('a person opened inside a scene: back into the scene, at the same moment',f"!!scene&&scene.id==='giant'&&Math.abs(pos.t-{a})<.2&&!playing&&!$('sc').hidden"); g.evaluate("start()"); time.sleep(2); p.ok('and it plays on from there',f"playing&&pos.t>{a}+.5&&pos.t<{a}+6"); g.evaluate("leaveScene();stop()")
    p.c.close()

def touch(b):
    """The unseen words lie over the painting: fingers must still reach the canvas under them."""
    p=Page(b,'touch',SIZES['phone']); g=p.g; T=lambda kind,*P: p.cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(P)]})
    g.evaluate("enter(U[0],3)"); g.wait_for_function("$('ww').textContent.length>5"); time.sleep(.5); p.ok('a finger on the painting finds its description',"document.elementFromPoint(150,180)===$('wd')&&$('wd').textContent.length>30"); p.ok('a finger on the verse finds the whole verse',"document.elementFromPoint(120,$('ws').getBoundingClientRect().top+12).parentElement===$('ws')")
    g.touchscreen.tap(150,180); time.sleep(.8); p.ok('a tap on the painting plays','playing'); g.touchscreen.tap(150,180); time.sleep(.5); p.ok('and another stops','!playing'); k=g.evaluate('focus.k')
    T('touchStart',(300,180)); [T('touchMove',(300-20*i,180)) for i in range(1,11)]; T('touchEnd'); time.sleep(1); p.ok('a swipe brings the next painting',f'focus.k!=={k}')
    T('touchStart',(120,180),(280,180)); [T('touchMove',(120+6*i,180),(280-6*i,180)) for i in range(1,11)]; T('touchEnd'); time.sleep(1); p.ok('pinching steps back to the canvas',"mode==='canvas'"); p.ok('no frame round anything after a touch',"getComputedStyle(document.activeElement).outlineStyle==='none'"); p.c.close()

srv=subprocess.Popen([sys.executable,H+'/serve.py',D,str(PORT)]); time.sleep(1)
try:
    with sync_playwright() as pw:
        LOCK=os.environ.get('LOCK'); lock=open(LOCK,'w') if LOCK else None; P=[(w+'-'+h,(lambda b,w=w,h=h:screens(b,w,SIZES[w],0,h))) for w in SIZES for h in ('walk','panels')]+[(n+'-'+h,(lambda b,w=w,h=h:screens(b,w,SIZES[w],2,h))) for n,w in (('big','small'),('big-sideways','sideways'),('big-desktop','desktop')) for h in ('walk','panels')]+[('keys',keys),('voice',voice),('ways',ways),('touch',touch)]
        for name,f in P:
            if ONLY and not any(name==o or name in (o+'-walk',o+'-panels') for o in ONLY): continue
            if lock: fcntl.flock(lock,fcntl.LOCK_EX)
            t0=time.time(); b=pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--autoplay-policy=no-user-gesture-required'])
            try: f(b)
            except Exception as e: bad.append(f'{name}: {str(e)[:400]}')
            b.close(); print(f'part {name}: {time.time()-t0:.0f} s',flush=True)
            if lock: fcntl.flock(lock,fcntl.LOCK_UN)
finally: srv.kill()
for x in left_out: print('LEFT OUT',x)
print('\n'.join(['']+['BAD '+x for x in dict.fromkeys(bad)]) if bad else 'all good'); sys.exit(bool(bad))
