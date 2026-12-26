"""What the page downloads until the home screen is there, and how long that takes. usage: check_start.py STAGED [mbit/s]   Phone and desktop, with and without byte ranges. PORT from the environment."""
import sys,os,subprocess,time,shutil
from playwright.sync_api import sync_playwright
D,MB=sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else 10; PORT=int(os.environ.get('PORT','8804'))
code0=open(os.path.dirname(os.path.abspath(__file__))+'/../tests/serve.py').read()
SZ={'phone':dict(viewport=dict(width=390,height=844),device_scale_factor=3,has_touch=True,is_mobile=True),'desktop':dict(viewport=dict(width=1440,height=860))}
def run(WHO,RG):
    code=code0 if RG else code0.replace("s.headers.get('Range') or ''","''").replace("s.send_header('Accept-Ranges','bytes'); ","")
    srv=subprocess.Popen([sys.executable,'-c',code,D,str(PORT)]); time.sleep(1)
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium')); g=b.new_context(**SZ[WHO]).new_page(); s=g.context.new_cdp_session(g); s.send('Network.enable'); s.send('Network.emulateNetworkConditions',dict(offline=False,latency=40,downloadThroughput=MB*125000,uploadThroughput=MB*125000)); T=[0]
            s.on('Network.dataReceived',lambda e:T.__setitem__(0,T[0]+e['dataLength'])); t0=time.time(); g.goto(f'http://127.0.0.1:{PORT}/',wait_until='commit'); o=[]
            for what,js in (('opening',"typeof mode!=='undefined'&&(mode==='intro'||mode==='canvas')"),('home',"mode==='canvas'&&!$('home').hidden")): g.wait_for_function(js,timeout=120000); o.append(f'{what} after {time.time()-t0:.1f} s and {T[0]/1e6:.2f} MB')
            b.close(); print(WHO,'with ranges:' if RG else 'without ranges:',', '.join(o),flush=True); return T[0]
    finally: srv.kill()
most=max(run(w,r) for w in SZ for r in (1,0)); print('good' if most<=3e6 else 'too much: the limit is 3 MB'); sys.exit(most>3e6)
