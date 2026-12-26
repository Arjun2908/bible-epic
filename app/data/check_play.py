"""Play 10 random episodes in a headless browser, each across a join, and compare what really sounds with what the page's clock says.
usage: check_play.py STAGED WORK [seed] [plain]   With `plain` the browser is made to keep the silence that encoders add, as some do. PORT from the environment."""
import sys,os,subprocess,time,json,random,shutil,base64,numpy as np
from playwright.sync_api import sync_playwright
D,W=sys.argv[1:3]; random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 3); PLAIN='plain' in sys.argv; PORT=int(os.environ.get('PORT','8804')); SR=24000; H=os.path.dirname(os.path.abspath(__file__)); srv=subprocess.Popen([sys.executable,H+'/../tests/serve.py',D,str(PORT)]); time.sleep(1); bad=[]
REC="""async()=>{wakeAudio();await AC.audioWorklet.addModule(URL.createObjectURL(new Blob([`registerProcessor('rec',class extends AudioWorkletProcessor{process(i){const c=i[0][0];this.port.postMessage([currentTime,c?c.slice():new Float32Array(128)]);return true}})`],{type:'text/javascript'})));
window.R=[];window.rec=new AudioWorkletNode(AC,'rec');rec.port.onmessage=e=>R.push(e.data);rec.connect(AC.destination);const o=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...a){if(d===AC.destination&&this!==rec)o.call(this,rec);return o.call(this,d,...a)};
if(PLAIN){const f=AC.decodeAudioData.bind(AC);AC.decodeAudioData=async b=>{const h=new Uint8Array(b);for(let i=0;i<200;i++)if(h[i]===88&&h[i+1]===105&&h[i+2]===110&&h[i+3]===103){h[i]=h[i+1]=h[i+2]=h[i+3]=0;break}return f(b)}} return AC.sampleRate}""".replace('PLAIN',str(PLAIN).lower())
def pcm(u,a,b):
    A=json.load(open(f'{W}/v/{u}.json')); B=open(f'{W}/v/{u}.bin','rb').read(); out=np.zeros(round((b-a)*SR),np.float32)
    for t,o,l,n,x in A:
        if t>=b or t+n/SR<=a: continue
        m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-f','s16le','pipe:1'],input=B[o:o+l],capture_output=True).stdout,np.int16)[:n]/32768; p=round((t-a)*SR); s=max(0,-p); q=m[s:s+len(out)-max(0,p)]; out[max(0,p):max(0,p)+len(q)]=q
    return out
def lag(a,b): n=1<<(len(a)+len(b)).bit_length(); c=np.fft.irfft(np.conj(np.fft.rfft(a,n))*np.fft.rfft(b,n),n); w=SR//2; c=np.concatenate([c[-w:],c[:w]]); return int(np.argmax(c))-w
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--autoplay-policy=no-user-gesture-required']); g=b.new_page(); g.on('pageerror',lambda e:bad.append(str(e))); g.goto(f'http://127.0.0.1:{PORT}/'); g.wait_for_function("typeof mode!=='undefined'&&(mode==='intro'||mode==='canvas')"); g.mouse.click(400,300); g.wait_for_function("mode==='canvas'"); print('sound runs at',g.evaluate(REC),'Hz')
    ids=g.evaluate("U.filter(u=>!u.blank).map(u=>u.id)")
    for u in random.sample(ids,10):
        J=[r[0] for r in json.load(open(f'{W}/v/{u}.json'))][1:]; j=random.choice(J) if J else 20; t=j-6
        g.evaluate("([id,t])=>{R.length=0;window.K=[];const u=U.find(u=>u.id===id);enter(u,0,{t,play:true})}",[u,t]); g.wait_for_function("playing&&vo&&vo.q&&vo.q.length",timeout=30000)
        for _ in range(12): g.wait_for_timeout(1000); g.evaluate("K.push([AC.currentTime,clock(),pos.t])")
        K,r=g.evaluate("[K,(()=>{const q=new Float32Array(R.length*128);R.forEach((x,i)=>q.set(x[1],i*128));let s='';const y=new Uint8Array(q.buffer);for(let i=0;i<y.length;i+=32768)s+=String.fromCharCode(...y.subarray(i,i+32768));return [R[0][0],btoa(s),R.every((x,i)=>!i||Math.abs(x[0]-R[i-1][0]-128/AC.sampleRate)<1e-6)]})()]"); g.evaluate("stop();leave()")
        t0,x,whole=r; x=np.frombuffer(base64.b64decode(x),np.float32); res=[]
        for a,c,_ in K[1:-1]: # a second of sound before each reading of the clock, against the narration at that place
            z=x[round((a-t0-2)*SR):round((a-t0)*SR)]; y=pcm(u,c-2,c)
            if len(z)==len(y) and min(z.std(),y.std())>.004: res.append((c,lag(y,z)/SR*1000,float(np.corrcoef(y,z)[0,1])))
        rate=(K[-1][1]-K[0][1])/(K[-1][0]-K[0][0]); w=max((abs(q[1]) for q in res),default=999); ok=len(res)>3 and w<50 and abs(rate-1)<.01 and K[-1][1]>j and abs(K[-1][2]-K[-1][1])<.2; bad+=[] if ok else [u]
        print('ok ' if ok else 'BAD',u,f'from {t:.1f} s over the join at {j} s: clock runs at {rate:.4f}, sound is {w:.1f} ms off at worst in {len(res)} readings, likeness {min((q[2] for q in res),default=0):.3f}',flush=True)
    b.close()
finally: srv.kill()
print('BAD '+', '.join(bad) if bad else 'all good'); sys.exit(bool(bad))
