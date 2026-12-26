"""Serves the app, the fixture and a film to the simulator, and writes down what the pages, the app and the tests report.
usage: server.py SITE_DIR FILM.mp4 OUT_DIR UDID   (port 8805)"""
import http.server,json,os,re,signal,subprocess,sys,threading,time,urllib.parse
SITE,FILM,OUT,UDID=sys.argv[1:5]; HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(OUT,exist_ok=True)
T0=time.time(); LOCK=threading.Lock(); EVENTS=set(); CMDS=[]; SHOTS=[0]; LOG=open(OUT+'/log.jsonl','a',buffering=1)
def log(**k):
    with LOCK: EVENTS.add(k.get('ev')); LOG.write(json.dumps({'at':round(time.time()-T0,2),**k})+'\n')
def sh(*a): return subprocess.run(a,capture_output=True,text=True,timeout=50).stdout
FILMING=[None]; GAVE=[]
def film(name):
    """Record the screen until the next call. An empty name only stops."""
    if FILMING[0]: FILMING[0].send_signal(signal.SIGINT); FILMING[0].wait(30); FILMING[0]=None; log(ev='recording stopped')
    if name:
        FILMING[0]=p=subprocess.Popen(['xcrun','simctl','io',UDID,'recordVideo','--codec=h264','--force',f'{OUT}/{name}.mov'],stderr=subprocess.PIPE,text=True)
        said=p.stderr.readline(); log(ev='recording',name=name,said=said.strip()[:80])
def shot(name):
    with LOCK: SHOTS[0]+=1; f=f"{SHOTS[0]:02d}-{re.sub('[^A-Za-z0-9]+','-',name)}.png"
    sh('xcrun','simctl','io',UDID,'screenshot',f'{OUT}/{f}'); log(ev='screenshot',file=f)
def system_mb():
    """All memory in real use on the Mac. Pictures that a simulator keeps in shared surfaces are missing from the footprint of the page, but not from this."""
    v={k:int(n) for k,n in re.findall(r'"?([\w -]+)"?:\s+(\d+)\.',sh('vm_stat'))}; return round((v['Anonymous pages']+v['Pages wired down'])*16384/1e6)
def memory(tag):
    log(ev='system',tag=tag,used_mb=system_mb())
    """Footprint is the number iOS judges an app by. The processes of a simulator are ordinary processes of the Mac."""
    for l in sh('ps','-axo','pid=,rss=,command=').splitlines():
        m=re.match(r'\s*(\d+)\s+(\d+)\s+(.*)',l)
        if not m: continue
        n=re.search(r'com\.apple\.WebKit\.(WebContent|GPU)|/(Emmaus)\.app/Emmaus|(SimMetalHost|MTLSimDriverHost|SimRenderServer)',m[3])
        if not n or n[1] and 'CoreSimulator' not in m[3]: continue
        f=sh('footprint',m[1]); g=lambda k:(re.search(k+r':\s*([\d.]+ \w+)',f) or [0,None])[1]
        log(ev='memory',tag=tag,process=n[1] or n[2] or n[3],pid=int(m[1]),rss_mb=round(int(m[2])/1024),footprint=g('phys_footprint'),peak=g('phys_footprint_peak'))
# a cure to try: no finger on any part of the page may zoom the page itself
FIX='<style>*{touch-action:none!important}#wv,#sb{touch-action:pan-y!important}</style>'
class H(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def text(s,t,code=200,kind='text/plain'): b=t.encode(); s.send_response(code); s.send_header('Content-Type',kind); s.send_header('Content-Length',str(len(b))); s.send_header('Cache-Control','no-store'); s.end_headers(); s.wfile.write(b)
    def do_POST(s):
        b=s.rfile.read(int(s.headers.get('Content-Length') or 0)).decode(); p,_,q=s.path.partition('?'); q=urllib.parse.unquote(q)
        if p=='/shot': shot(q); return s.text('ok')
        if p=='/mem': memory(q); return s.text('ok')
        if p=='/simctl': a=json.loads(b); log(ev='simctl',did=a,said=sh('xcrun','simctl',a[0],UDID,*a[1:])[:200]); return s.text('ok')
        if p=='/film': film(q); return s.text('ok')
        if p=='/cmd': CMDS.append(b); return s.text('ok')
        if p=='/ask': # run it in the page and bring back what it gives
            n=len(GAVE); CMDS.append(b); t=time.time()
            while len(GAVE)==n and time.time()-t<15: time.sleep(.1)
            return s.text(json.dumps(GAVE[-1]) if len(GAVE)>n else 'null')
        e=json.loads(b); e.setdefault('from','page'); log(**e)
        if e['ev']=='did': GAVE.append(e.get('gave'))
        if e['ev']=='shot': shot(e['name'])
        s.text(CMDS.pop(0) if p=='/beat' and e['visible']=='visible' and CMDS else '')
    def do_GET(s):
        p,_,q=s.path.partition('?')
        if p=='/seen': return s.text('yes' if q in EVENTS else 'no')
        if p.startswith('/media/'): return s.media(p[7:],q)
        if p in ('/','/index.html'): return s.text(open(SITE+'/index.html').read().replace('<head>','<head><script src="/probe/watch.js"></script>'+(FIX if q=='fix' else ''),1),kind='text/html; charset=utf-8')
        f=os.path.normpath((HERE if p.startswith('/probe/') else SITE)+p.removeprefix('/probe'))
        if not os.path.isfile(f): log(ev='missing',path=p); return s.text('not here',404)
        s.file(f,{'.html':'text/html; charset=utf-8','.js':'text/javascript','.json':'application/json','.css':'text/css','.webp':'image/webp','.mp4':'video/mp4','.mp3':'audio/mpeg'}.get(os.path.splitext(f)[1],'application/octet-stream'))
    do_HEAD=do_GET
    def media(s,p,q):
        """mp4: a normal film. octet: with GitHub's headers. redirect: GitHub's headers after a redirect. lapsing: the redirect goes to a link that stops working after 20 s, with GitHub's own code for that (618)."""
        kind=p.split('/')[0]; octet={'Content-Disposition':'attachment; filename=film.mp4'}
        log(ev='media',path=p+(q and '?'+q),range=s.headers.get('Range'),agent=(s.headers.get('User-Agent') or '')[:60])
        if kind in ('redirect','lapsing'):
            s.send_response(302); s.send_header('Location','/media/signed/film'+(f'?{time.time()+20}' if kind=='lapsing' else '')); s.send_header('Cache-Control','no-cache'); s.send_header('Content-Length','0'); return s.end_headers()
        if kind=='signed' and q and time.time()>float(q): log(ev='refused',range=s.headers.get('Range')); return s.text('link has lapsed',618)
        s.file(FILM,'video/mp4' if kind=='mp4' else 'application/octet-stream',{} if kind=='mp4' else octet)
    def file(s,f,kind,more={}):
        n=os.path.getsize(f); a,b=0,n-1; m=re.match(r'bytes=(\d+)-(\d*)',s.headers.get('Range') or '')
        if m: a=int(m[1]); b=min(int(m[2] or n-1),n-1); s.send_response(206); s.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        else: s.send_response(200)
        for k,v in {'Accept-Ranges':'bytes','Content-Type':kind,'Content-Length':str(b-a+1),**more}.items(): s.send_header(k,v)
        s.end_headers()
        if s.command=='HEAD': return
        try:
            with open(f,'rb') as h:
                h.seek(a); left=b-a+1
                while left>0:
                    c=h.read(min(left,1<<18)); s.wfile.write(c); left-=len(c)
        except (BrokenPipeError,ConnectionResetError): s.close_connection=True
http.server.ThreadingHTTPServer(('127.0.0.1',8805),H).serve_forever()
