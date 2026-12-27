"""Gives the simulator the data packs and a film, and does for the tests what only the Mac can: pictures of the screen, a stall, no connection.
usage: server.py DATA_DIR FILM.mp4 OUT_DIR UDID   (port 8805)"""
import http.server,json,os,re,signal,subprocess,sys,threading,time,urllib.parse
DATA,FILM,OUT,UDID=sys.argv[1:5]; T0=time.time(); LOCK=threading.Lock(); SHOTS=[0]; REC=[None]
S={'away':False,'stall':0.,'sent':0,'asked':0}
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
        elif p=='/stall': S['stall']=time.time(); say('every open film connection falls silent')
        elif p=='/say': say(b)
        elif p=='/find': simctl('io',UDID,'screenshot','/tmp/find.png'); r=subprocess.run(['/tmp/find','/tmp/find.png',b],capture_output=True,text=True).stdout.strip(); say('text',repr(b),'at',r or 'no place')
        elif p=='/kill': # what iOS does when memory runs out. A simulator's processes are processes of the Mac
            L=[l.split(None,1) for l in subprocess.run(['ps','-axo','pid=,command='],capture_output=True,text=True).stdout.splitlines()]; L=[int(a) for a,c in L if 'com.apple.WebKit.WebContent' in c and ('Simulator' in c or 'simruntime' in c)]; [os.kill(i,9) for i in L]; say('ended',len(L),'page processes')
        s.text(r)
    def do_GET(s):
        p=urllib.parse.unquote(s.path.partition('?')[0])
        if p=='/film.mp4': return s.film()
        if S['away']: s.close_connection=True; return s.connection.close()
        f=os.path.normpath(DATA+p)
        if not f.startswith(DATA) or not os.path.isfile(f): return s.text('not here',404)
        s.file(f,'application/octet-stream')
    def film(s):
        """A film whose link goes dead: after /stall no request gets another byte, until the film is opened anew, which starts with a request for its first bytes."""
        if S['stall'] and (s.headers.get('Range') or 'bytes=0-').startswith('bytes=0-'): S['stall']=0; say('the film is opened anew')
        s.file(FILM,'video/mp4',True)
    def file(s,f,kind,slow=False):
        n=os.path.getsize(f); a,b=0,n-1; m=re.match(r'bytes=(\d+)-(\d*)',s.headers.get('Range') or '')
        if m: a=int(m[1]); b=min(int(m[2] or n-1),n-1); s.send_response(206); s.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        else: s.send_response(200)
        for k,v in {'Accept-Ranges':'bytes','Content-Type':kind,'Content-Length':str(b-a+1)}.items(): s.send_header(k,v)
        s.end_headers(); t=time.time(); S['asked']+=1
        try:
            with open(f,'rb') as h:
                h.seek(a); left=b-a+1
                while left>0:
                    if slow:
                        if S["stall"]: # silent, but still connected
                            t1=S['stall']
                            while S['stall']==t1: time.sleep(.3)
                            time.sleep(60); s.close_connection=True; return
                        time.sleep(.1) # about 2 MB a second, so that the player cannot get far ahead
                    c=h.read(min(left,1<<18 if not slow else 200000)); s.wfile.write(c); left-=len(c); S['sent']+=len(c)
        except (BrokenPipeError,ConnectionResetError): s.close_connection=True
http.server.ThreadingHTTPServer(('127.0.0.1',8805),H).serve_forever()
