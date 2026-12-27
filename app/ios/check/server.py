"""Hands the public website's data to the simulator, so that a test can take the connection away, and does for the tests what only the Mac can: pictures of the screen, no connection, the end of the page's process.
usage: server.py SITE OUT_DIR UDID   (port 8805)"""
import http.server,json,os,re,signal,subprocess,sys,threading,time,urllib.error,urllib.parse,urllib.request
SITE,OUT,UDID=sys.argv[1:4]; T0=time.time(); LOCK=threading.Lock(); SHOTS=[0]; REC=[None]
S={'away':False,'sent':0,'asked':0}
def say(*a): print(f'{time.strftime("%H:%M:%S")} SERVER',*a,flush=True)
def simctl(*a): r=subprocess.run(['xcrun','simctl',*a],capture_output=True,text=True,timeout=60); return (r.stdout+r.stderr).strip()
def record(name):
    """Record the screen until the next call. An empty name only stops."""
    if REC[0]: REC[0].send_signal(signal.SIGINT); REC[0].wait(30); REC[0]=None
    if name: REC[0]=subprocess.Popen(['xcrun','simctl','io',UDID,'recordVideo','--codec=h264','--force',f'{OUT}/{name}.mov'],stderr=subprocess.PIPE,text=True); say('recording',name,REC[0].stderr.readline().strip()[:60])
def shot(name):
    with LOCK: SHOTS[0]+=1; f=f"{SHOTS[0]:02d}-{re.sub('[^A-Za-z0-9]+','-',name)}.png"
    simctl('io',UDID,'screenshot',f'{OUT}/{f}'); say('screen',f)
class H(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def text(s,t,code=200): b=t.encode(); s.send_response(code); s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_POST(s):
        b=s.rfile.read(int(s.headers.get('Content-Length') or 0)).decode(); p,_,q=s.path.partition('?'); q=urllib.parse.unquote(q); r='ok'
        if p=='/shot': shot(q)
        elif p=='/record': record(q)
        elif p=='/simctl': a=json.loads(b); r=simctl(a[0],UDID,*a[1:]); say('simctl',' '.join(a),r[:120])
        elif p=='/away': S['away']=q=='1'; say('no connection' if S['away'] else 'connected',f"after {S['asked']} requests, {S['sent']/1e6:.1f} MB")
        elif p=='/say': say(b)
        elif p=='/find': simctl('io',UDID,'screenshot','/tmp/find.png'); r=subprocess.run(['/tmp/find','/tmp/find.png',b],capture_output=True,text=True).stdout.strip(); say('text',repr(b),'at',r or 'no place')
        elif p=='/kill': # what iOS does when memory runs out. A simulator's processes are processes of the Mac
            L=[l.split(None,1) for l in subprocess.run(['ps','-axo','pid=,command='],capture_output=True,text=True).stdout.splitlines()]; L=[int(a) for a,c in L if 'com.apple.WebKit.WebContent' in c and ('Simulator' in c or 'simruntime' in c)]; [os.kill(i,9) for i in L]; say('ended',len(L),'page processes')
        s.text(r)
    def do_GET(s):
        if S['away']: s.close_connection=True; return s.connection.close()
        q=urllib.request.Request(SITE.rstrip('/')+s.path,headers={k:s.headers[k] for k in ('Range','Accept-Encoding') if s.headers.get(k)}); S['asked']+=1
        try: r=urllib.request.urlopen(q,timeout=30)
        except urllib.error.HTTPError as e: return s.text('not here',e.code)
        except OSError as e: say('the website does not answer',s.path,e); s.close_connection=True; return s.connection.close()
        d=r.read(); s.send_response(r.status)
        for k in ('Content-Range','Content-Type','Content-Encoding','Accept-Ranges'):
            if r.headers.get(k): s.send_header(k,r.headers[k])
        s.send_header('Content-Length',str(len(d))); s.end_headers(); S['sent']+=len(d)
        try: s.wfile.write(d)
        except (BrokenPipeError,ConnectionResetError): s.close_connection=True
http.server.ThreadingHTTPServer(('127.0.0.1',8805),H).serve_forever()
