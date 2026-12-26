"""Local server with byte ranges. usage: serve.py DIR PORT"""
import http.server,os,re,sys
D,PORT=sys.argv[1],int(sys.argv[2])
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        f=s.translate_path(s.path)
        if os.path.isdir(f): f=os.path.join(f,'index.html')
        if not os.path.exists(f): return s.send_error(404)
        n=os.path.getsize(f); a,b=0,n-1; m=re.match(r'bytes=(\d+)-(\d*)',s.headers.get('Range') or '')
        if m: a=int(m[1]); b=min(int(m[2] or n-1),n-1); s.send_response(206); s.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        else: s.send_response(200)
        s.send_header('Accept-Ranges','bytes'); s.send_header('Content-Type',s.guess_type(f)); s.send_header('Content-Length',str(b-a+1)); s.end_headers()
        try:
            with open(f,'rb') as h: h.seek(a); s.wfile.write(h.read(b-a+1))
        except (BrokenPipeError,ConnectionResetError): pass
http.server.ThreadingHTTPServer(('127.0.0.1',PORT),lambda *a,**k:H(*a,directory=D,**k)).serve_forever()
