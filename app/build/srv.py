import http.server,os,re,sys
NR='norange' in sys.argv
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        f=s.translate_path(s.path); r=s.headers.get('Range')
        if os.path.isdir(f): f+='/index.html'
        if not os.path.exists(f): return s.send_error(404)
        n=os.path.getsize(f); a,b=0,n-1; m=re.match(r'bytes=(\d+)-(\d*)',r or '') if not NR else None
        if m: a=int(m[1]); b=min(int(m[2] or n-1),n-1); s.send_response(206); s.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        else: s.send_response(200)
        s.send_header('Accept-Ranges','bytes'); s.send_header('Content-Type',s.guess_type(f)); s.send_header('Content-Length',str(b-a+1)); s.end_headers()
        try:
            with open(f,'rb') as h: h.seek(a); s.wfile.write(h.read(b-a+1))
        except BrokenPipeError: pass
http.server.ThreadingHTTPServer(('127.0.0.1',8123 if not NR else 8124),lambda *a,**k:H(*a,directory='/home/claude/app/site',**k)).serve_forever()
