"""The land, people, echoes and films joined. First the truth rule (data/lives.py) against the Bible text for 12 people, then the main taps on a phone.
usage: land_join.py STAGED_DIR [OUT_DIR]. STAGED_DIR must hold the full data, not the small edition. PORT from the environment. ONLY=truth skips the browser; ONLY=phone,small,sideways,desktop picks sizes."""
import sys,os,subprocess,time,shutil,json,re
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../web'; sys.path.insert(0,H+'/../data')
from lives import lives,load,shown,ALSO
D=sys.argv[1].rstrip('/'); OUT=sys.argv[2] if len(sys.argv)>2 else None; PORT=int(os.environ.get('PORT','8790')); ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None; bad=[]
if OUT: os.makedirs(OUT,exist_ok=True)
def check(what,ok,note=''):
    if not ok: bad.append(f'{what} {note}')
    print('ok ' if ok else 'BAD',what,note if not ok else '',flush=True)
# where the Bible text puts them (all of these must be there), and where a painting or a sentence could mislead (none of these may be there)
KNOWN={
 'abraham':('Ur,Haran,Shechem,Bethel,Egypt,Oaks of Mamre,Gerar,Moriah,Hebron,Cave of Machpelah','Sodom,Nahor’s town (Haran),Jerusalem,Mount Sinai (Horeb)'),
 'isaac':('Moriah,Gerar,Rehoboth,Beersheba (of the patriarchs)','Haran,Nahor’s town (Haran),Egypt'),
 'rebekah':('Nahor’s town (Haran),Gerar,Beersheba (of the patriarchs)','Haran,Moriah'),
 'jacob':('Bethel,Haran,Mahanaim,Penuel,Shechem,Bethlehem,Hebron,Goshen','Dothan,Jerusalem,Sychar'),
 'joseph':('Haran,Hebron,Shechem,Dothan,Egypt,Goshen,Threshing floor of Atad,Cave of Machpelah','Canaan,Jerusalem'),
 'moses':('Egypt,Midian,Mount Sinai (Horeb),Red Sea crossing,Rephidim,Kadesh-barnea,Mount Nebo','Canaan,Jericho,Jerusalem,Shechem'),
 'joshua':('Rephidim,Jericho,Ai,Gilgal,Gibeon,Shiloh,Shechem','Egypt,Jerusalem'),
 'david':('Bethlehem,Valley of Elah,Nob,Gath,Adullam,En-gedi,Ziklag,Hebron,Jerusalem,Mahanaim','Carmel in Judah,Zela,Endor,Mount Gilboa,Pisidian Antioch,Abel-beth-maacah,Ammon'),
 'elijah':('Brook of Cherith,Zarephath,Mount Carmel,Jezreel,Bethel,Gilgal (of Elijah and Elisha),Mount Sinai (Horeb),Jericho,Jordan River','Damascus,Jerusalem'),
 'elisha':('Jordan River,Shunem,Samaria,Dothan,Damascus','Zarephath,Jerusalem'),
 'sarah':('Ur,Haran,Canaan,Egypt,Oaks of Mamre,Gerar,Hebron','Moriah,Sodom,Nahor’s town (Haran),Cave of Machpelah'),
 'miriam':('Red Sea crossing,Elim,Hazeroth,Kadesh-barnea','Plains of Moab (Shittim)'),
 'ruth':('Moab,Bethlehem','Jerusalem'),
 'mary':('Nazareth,Bethlehem,Jerusalem,Egypt,Cana,Capernaum,Golgotha','Eden,Pisidian Antioch'),
 'magdalene':('Golgotha','Bethlehem,Bethany,Emmaus'),
 'john':('Sea of Galilee,Capernaum,Caesarea Philippi,Gethsemane,Golgotha,Mount of Olives,Jerusalem,Samaria (the region),Patmos','Caesarea,Jordan River,Aenon,Salamis'),
 'peter':('Sea of Galilee,Capernaum,Caesarea Philippi,Jerusalem,Joppa,Caesarea','Damascus,Antioch in Syria,Rome'),
 'paul':('Damascus,Antioch in Syria,Lystra,Philippi,Athens,Corinth,Ephesus,Jerusalem,Caesarea,Malta,Rome','Colossae,Golgotha,Capernaum')}
V=json.load(open(W+'/lives.json')); L=json.load(open(W+'/land.json')); X=json.load(open(D+'/index.json')); S={(s['unit'],s['t0']):s for s in L['scenes']}; at={}; g=0
for p in X['parts']:
    for a in p['u']: at[a[0]]=(g,a[3]); g+=a[3]
check('lives.json is what data/lives.py makes',lives(D,W)==V,'run data/lives.py')
pics={}
for p in X['people']:
    s=0; pics[p['id']]=set()
    for d in p['t']: s+=d; pics[p['id']].add(s)
check('every scene of a life is in land.json, named or setting',all((u,t) in S and S[u,t]['why'] in('named','setting') for R in V['people'].values() for u,t,*_ in R))
HAND={(p,u,a[0]) for (p,u,_),a in ALSO.items() if a[0] is not None and at[u][0]+a[0] not in pics[p]} # seen in the painting, but not in its list of people: the child Jesus, and the disciple whom Jesus loved
check('only six paintings are known to show somebody whom their list leaves out',len(HAND)==6 and {h[0] for h in HAND}=={'jesus','john'},HAND)
U_={u['id']:u.get('d') for u in load(D,W)[2]}; wrong=[]; rows=0
for i,R in V['people'].items():
    for u,t,k,a,ref in R: # what walk.js does with this second: the painting, the verse
        rows+=1; d=U_[u]; q=next(q for q in d['shots'] if q[1]>a); s=S[u,t]
        if q[2]!=k or shown(d,a)!=ref or not s['t0']-1<=a<s['t1'] or not (at[u][0]+k in pics[i] or (i,u,k) in HAND): wrong.append((i,u,t))
check(f'all {rows} rows open on a painting that shows the person, with the verse spoken there',not wrong,wrong[:5])
for i,(yes,no) in KNOWN.items():
    A={L['places'][S[u,t]['place']]['name'] for u,t,*_ in V['people'][i]}; miss=[x for x in yes.split(',') if x not in A]; wrong=[x for x in no.split(',') if x in A]; check(f'{i}: {len(A)} places, as in the Bible text',not miss and not wrong,f'missing {miss}, wrong {wrong}')
for i in V['people']: # after a death nobody is anywhere: the speeches in Acts show Abraham, Moses and David
    if i in 'abraham moses david samuel jacob joseph eve noah saul'.split(): check(f'{i} is not in the New Testament scenes',not any(u>='s08' for u,t,*_ in V['people'][i]))
SIZES={'phone':dict(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True),'small':dict(viewport=dict(width=360,height=640),device_scale_factor=2,has_touch=True,is_mobile=True),'sideways':dict(viewport=dict(width=844,height=390),device_scale_factor=2,has_touch=True,is_mobile=True),'desktop':dict(viewport=dict(width=1440,height=860))}
SMALL="[...document.querySelectorAll('#sheet button,#landh button,#landt button,.ea button')].filter(b=>b.offsetParent&&(b.offsetHeight<44||b.offsetWidth<44)).map(b=>b.textContent||b.ariaLabel)"
def run(b,who,conf):
    c=b.new_context(**conf); g=c.new_page(); g.set_default_timeout(30000); g.on('pageerror',lambda e:bad.append(f'{who}: {e}')); touch=conf.get('has_touch')
    def tap(q): (g.tap if touch else g.click)(q)
    def ok(what,js): r=g.evaluate(js); check(f'{who}: {what}',r is True or r==[],str(r)[:200])
    def still(): g.wait_for_function('landOn&&Land.still'); time.sleep(.4)
    def shot(n): OUT and g.screenshot(path=f'{OUT}/join-{who}-{n}.jpg',type='jpeg',quality=82)
    g.goto(f'http://127.0.0.1:{PORT}/'); g.wait_for_function("mode==='intro'||mode==='canvas'"); w,h=conf['viewport'].values(); g.mouse.click(w/2,h/3); g.wait_for_function("mode==='canvas'"); time.sleep(.4)
    # 1. a person's page, their map, the land with only them lit, and back
    g.evaluate("person(X.people.findIndex(p=>p.id==='david'))"); g.wait_for_function("document.querySelector('.lcard canvas').width>400&&document.querySelector('.lct b').textContent"); time.sleep(.3); shot('person')
    ok('David goes from Bethlehem to Jerusalem',"document.querySelector('.lct b').textContent==='Bethlehem to Jerusalem'"); ok('his map is in sight without scrolling',"(()=>{const r=document.querySelector('.lcard').getBoundingClientRect(),s=$('sheet').getBoundingClientRect();return r.top>=s.top&&r.bottom<=s.bottom+1})()"); ok('no small targets on his page',SMALL)
    tap('.lcard'); g.wait_for_function("landOn&&Land.who&&Land.who.name==='David'"); time.sleep(1); still(); shot('life'); ok('only his places are lit',"Land.spots.filter(p=>p.to>0).every(p=>Land.who.on.includes(p))&&Land.spots.filter(p=>p.to>0).length===Land.who.on.length"); ok('Bethlehem, Hebron and Jerusalem are named',"['Bethlehem','Hebron','Jerusalem'].filter(n=>!Land.labels.some(l=>l[0]===n))")
    g.evaluate("$('landr').value=5;$('landr').oninput()"); time.sleep(1); still(); shot('moment'); ok('the slider runs through his life only',"Land.who.E.every(u=>u.p>14&&u.p<20)&&$('landr').max==Land.who.E.length*10-1&&Math.floor(Land.now)===Land.who.E[0].i"); ok('no small targets on his land',SMALL)
    r=g.evaluate("""async()=>{await Promise.all(U.filter(u=>!u.blank).map(u=>data(u)));const bad=[];let n=0;for(const w of Land.lives)if(w)for(const s of w.A){n++;const m=Land.seenAt(s,w),q=s.u.d.shots.find(q=>q[1]>m.t);if(q[2]!==m.k||w.S.get(s).k!==m.k)bad.push(w.name+' '+s.u.id)}return [n,bad]}""") if who=='phone' else [rows,[]]; check(f'{who}: the page opens every row there too',r==[rows,[]],r)
    g.evaluate("Land.place('Bethlehem')"); time.sleep(1); still(); ok('his place shows only his scenes',"/^David is seen here in \\d scenes/.test($('sb').textContent)&&!document.querySelector('.lwho')"); ok('and every row names the verse at his painting',"[...document.querySelectorAll('.ls .rf')].map(e=>e.textContent).join()===Land.who.A.filter(s=>s.p.name==='Bethlehem').map(s=>Land.who.S.get(s).ref).join()")
    g.evaluate("document.querySelector('.lsb').click()"); g.wait_for_function("mode==='walk'&&pos.u.d&&pos.shot>=0"); time.sleep(.4); ok('a tap opens a painting with David in it, and its verse',"(()=>{const k=pos.u.d.shots[pos.shot][2];return pos.u.d.tiles[k][2].includes(X.people.findIndex(p=>p.id==='david'))})()"); tap('#bk'); g.wait_for_function("landOn&&Land.who&&$('sh').textContent==='Bethlehem'"); still(); g.evaluate("$('sx').click()")
    tap('#landp'); g.wait_for_function("sheetOn==='landlist'"); ok('the Places button lists all his places, in words',"document.querySelectorAll('#sb .li').length===Land.who.P.length+Land.who.lost&&$('sh').textContent==='Places of David'"); ok('no small targets in that list',SMALL); shot('list'); g.evaluate("$('sx').click()")
    if who=='desktop': # nothing but keys
        K=g.keyboard; g.focus('#landc'); K.press('Enter'); g.wait_for_function("sheetOn==='landlist'"); time.sleep(.3); [K.press('Tab') for _ in range(4)]; n=g.evaluate("document.activeElement.querySelector('b')&&document.activeElement.querySelector('b').textContent"); K.press('Enter'); g.wait_for_function("sheetOn==='landplace'"); check('desktop: a place opened with keys only',bool(n) and g.evaluate("$('sh').textContent")==n,n); K.press('Escape'); time.sleep(.3); ok('Escape comes back to his land',"landOn&&!sheetOn&&!!Land.who")
    still(); tap('#landf'); g.wait_for_function("!landOn&&sheetOn==='person'&&$('sh').textContent==='David'"); check(f'{who}: back from his land leads to his page',True)
    # 2. a place and its people, and back again
    tap('#nav [data-m=land]'); g.wait_for_function('landOn&&Land.all.length'); g.evaluate('Land.view(false)'); time.sleep(1); g.evaluate("Land.setNow(null)"); still(); g.evaluate("Land.place('Bethlehem')"); time.sleep(1); still(); shot('place')
    ok('people seen at Bethlehem, in story order',"[...document.querySelectorAll('.lwho button')].map(b=>b.textContent).join()==='Jacob,Rachel,Ruth,Naomi,Samuel,David,Mary,Joseph of Nazareth,Jesus'"); ok('no small targets on a place',SMALL); ok('its lists scroll under a finger',"getComputedStyle(document.querySelector('.lwho')).touchAction.includes('pan-x')&&getComputedStyle($('sb')).touchAction==='pan-y'")
    tap('.lwho button:nth-child(3)'); g.wait_for_function("!landOn&&sheetOn==='person'&&$('sh').textContent==='Ruth'"); tap('.pbk'); g.wait_for_function("landOn&&sheetOn==='landplace'&&$('sh').textContent==='Bethlehem'"); check(f'{who}: a face leads to the person, and back to the place',True)
    # 3. an echo: film where it can be played, the map where the verse has a place
    tap('#nav [data-m=echoes]'); g.evaluate("openPair(X.echoes.findIndex(e=>e[0]==='The ladder'))"); g.wait_for_function("[...document.querySelectorAll('.ea button')].some(b=>b.textContent==='On the land')"); time.sleep(1); shot('echo'); ok('Watch stands exactly where the film can play',"[...document.querySelectorAll('.ea')].every((d,s)=>[...d.children].some(b=>b.textContent==='Watch')===canWatch(tileOf(X.echoes[pairI][s+1][2]).u))"); ok('no small targets on an echo',SMALL)
    ok('nothing lies over Close or another button',"(()=>{const B=[...document.querySelectorAll('#pair .ea button,#px,.mid button')].map(b=>b.getBoundingClientRect());return B.every((a,i)=>B.every((b,j)=>i>=j||a.right<=b.left||b.right<=a.left||a.bottom<=b.top||b.bottom<=a.top)&&a.left>=0&&a.right<=innerWidth)})()")
    g.evaluate("[...document.querySelectorAll('.ea button')].find(b=>b.textContent==='On the land').click()"); g.wait_for_function("landOn&&$('sh').textContent==='Bethel'"); time.sleep(.6); tap('#landf'); g.wait_for_function("!landOn&&!$('pair').hidden&&$('pt').textContent==='The ladder'"); check(f'{who}: from the land back to the echo',True); tap('#pb'); g.wait_for_function("mode==='walk'"); time.sleep(.6); ok('the way back says Echo',"$('bkt').textContent==='Echo'"); tap('#bk'); g.wait_for_function("mode==='canvas'&&!$('pair').hidden"); tap('#px')
    # 4. a journey walked with its person
    tap('#nav [data-m=land]'); g.wait_for_function('landOn'); time.sleep(.5); g.evaluate("Land.journey('paul2')"); time.sleep(1); still(); shot('journey'); ok('no small targets on a journey',SMALL); tap('.lgo .p'); g.wait_for_function("mode==='walk'&&walkWith&&walkWith.name==='Paul'&&pos.u.d&&pos.shot>=0"); time.sleep(.5); ok('it starts on that journey, on a painting of Paul',"walkWith.set.has(pos.u.g+pos.u.d.shots[pos.shot][2])&&pos.u.id>='s09e03b'&&pos.u.id<'s09e04'"); tap('#bk'); g.wait_for_function("landOn&&sheetOn==='landway'"); check(f'{who}: back from the walk leads to the journey',True)
    if who=='phone': # every map, every name on it
        r=g.evaluate("""async()=>{const bad=[];for(let i=0;i<X.people.length;i++){person(i);let c;for(let n=0;n<60&&!((c=document.querySelector('.lcard canvas'))&&c.dataset.names!=null);n++)await new Promise(r=>setTimeout(r,60));const N=(c&&c.dataset.names||'').split('|').filter(Boolean),w=Land.lives[i];if(!N.length)bad.push(w.name+': no name');for(const n of N)if(!w.P.some(p=>p.short===n||p.late===n))bad.push(w.name+': '+n)}closeSheet();return bad}"""); check('phone: the 47 maps name only places of that person',not r,r); tap('#nav [data-m=land]'); g.wait_for_function('landOn'); time.sleep(.6)
        r=g.evaluate("""async()=>{const bad=[];for(const w of Land.lives){Land.life(w.i,{label:w.name,go(){}});await new Promise(r=>setTimeout(r,700));for(const [n] of Land.labels)if(!w.P.some(p=>p.name===n))bad.push(w.name+': '+n)}return bad}"""); check('phone: and so do the 47 lands',not r,r)
    # 5. Elijah and Carmel; and Find knows a person in a place
    g.evaluate("$('sx').click();$('sx').click();Land.life(X.people.findIndex(p=>p.id==='elijah'),{label:'Elijah',go(){person(X.people.findIndex(p=>p.id==='elijah'))}})"); time.sleep(1.5); still(); shot('elijah'); ok('Carmel is named on his land',"Land.labels.some(l=>l[0]==='Mount Carmel')"); tap('#landf'); time.sleep(1.5); shot('elijah-page')
    tap('#nav [data-m=find]'); g.fill('#q','David in Bethlehem'); g.wait_for_function("document.querySelector('.li.way')"); ok('Find offers David in Bethlehem',"document.querySelectorAll('.li.way').length===1&&/^David in Bethlehem/.test(document.querySelector('.li.way').textContent)&&!/Nothing/.test($('sb').textContent)"); shot('find'); tap('.li.way'); g.wait_for_function("landOn&&Land.who&&Land.who.name==='David'&&$('sh').textContent==='Bethlehem'"); time.sleep(.6); still(); tap('#landf'); g.wait_for_function("sheetOn==='find'&&$('q').value==='David in Bethlehem'"); ok('and back, with Find marked in the menu',"document.querySelector('#nav [data-m=find]').hasAttribute('aria-current')")
    # 6. the known small thing
    tap('#nav [data-m=land]'); g.wait_for_function('landOn&&!Land.who'); time.sleep(.5)
    g.evaluate("Land.setNow(U.find(u=>u.title==='David and Goliath').i+.5)"); time.sleep(1); still(); shot('goliath'); ok('David and Goliath names Bethlehem and the Valley of Elah',"['Bethlehem','Valley of Elah'].filter(n=>!Land.labels.some(l=>l[0]===n))"); c.close()
if not ONLY or ONLY!=['truth']:
    from playwright.sync_api import sync_playwright
    srv=subprocess.Popen([sys.executable,H+'/serve.py',D,str(PORT)]); time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--autoplay-policy=no-user-gesture-required'])
        for who,conf in SIZES.items():
            if ONLY and who not in ONLY: continue
            try: run(b,who,conf)
            except Exception as e: bad.append(f'{who}: {str(e)[:300]}')
        b.close()
    srv.kill()
print('\n'.join(['']+['BAD '+x for x in bad]) if bad else 'all good'); sys.exit(bool(bad))
