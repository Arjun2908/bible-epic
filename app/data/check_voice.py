"""Listen to 20 random passages of a packed edition with an open speech recognition model and compare with the script.
usage: check_voice.py DATA MODEL [seed]   needs: pip install sherpa-onnx, and MODEL = the unpacked sherpa-onnx-whisper-small.en.tar.bz2
from https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models. The passages come from 20 different parts, spread over the whole Bible; every second one lies across a join between two pieces."""
import json,sys,random,re,subprocess,difflib,numpy as np,sherpa_onnx
D,M=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/small.en'; random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 7); SR=24000
X=json.load(open(D+'index.json')); E=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'-encoder.int8.onnx',decoder=M+'-decoder.int8.onnx',tokens=M+'-tokens.txt',num_threads=2)
def cut(f,o,n):
    with open(D+f,'rb') as h: h.seek(o); return h.read(n)
def sound(pi,A,a,b): # what a browser plays from a to b
    out=np.zeros(round((b-a)*SR),np.float32)
    for i,(t,o,l,n,x) in enumerate(A):
        if t>=b or t+n/SR<=a: continue
        m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-f','s16le','-ar',str(SR),'pipe:1'],input=cut(f'a/{pi}.webp',o,l),capture_output=True,check=True).stdout,np.int16)[:n]/32768
        p=round((t-a)*SR); s=max(0,-p); q=m[s:s+len(out)-max(0,p)]; out[max(0,p):max(0,p)+len(q)]=q
    return out
N='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TY='twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n): return N[n] if n<20 else TY[n//10-2]+(' '+N[n%10] if n%10 else '') if n<100 else N[n//100]+' hundred'+(' '+say(n%100) if n%100 else '') if n<1000 else say(n//1000)+' thousand'+(' '+say(n%1000) if n%1000 else '')
def norm(t): t=re.sub(r'\d[\d,]*',lambda m:say(int(m[0].replace(',',''))) if int(m[0].replace(',',''))<10**6 else m[0],t); return re.sub(r"[^a-z ]",'',re.sub(r'[-—–]',' ',t.lower())).split()
said=hit=0; low=[]
parts=[i*len(X['parts'])//20+random.randrange(2) for i in range(20)]
for j,pi in enumerate(parts):
    u=random.choice([u for u in X['parts'][pi]['u'] if u[4]>0]); d=json.loads(cut(f'p/{pi}.webp',u[5],u[6])); B=d['beats']; J=[a[0] for a in d['a'][1:]]; end=lambda b:b[1][-1][2]
    c=[(a,b) for a in range(len(B)) for b in range(a,len(B)) if 14<end(B[b])-B[a][1][0][1]<27]; k=[(a,b) for a,b in c if any(B[a][1][0][1]+3<t<end(B[b])-3 for t in J)]
    a,b=random.choice(k if j%2 and k else c); t0,t1=B[a][1][0][1]-.4,end(B[b])+.4; s=E.create_stream(); s.accept_waveform(SR,sound(pi,d['a'],max(0,t0),t1)); E.decode_stream(s)
    want=norm(' '.join(x[0] for q in B[a:b+1] for x in q[1])); got=norm(s.result.text); m=sum(x.size for x in difflib.SequenceMatcher(None,want,got,autojunk=False).get_matching_blocks()); said+=len(want); hit+=m
    miss=[(' '.join(want[i1:i2]),' '.join(got[j1:j2])) for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,want,got,autojunk=False).get_opcodes() if tag!='equal']; low+=[u[0]] if m/len(want)<.85 else []
    print(f'{j+1:2} {u[0]} {B[a][0]} to {B[b][0]}, {t0:.0f}-{t1:.0f} s{", over a join" if any(t0<t<t1 for t in J) else ""}: {m}/{len(want)}',miss,flush=True)
print(f'{hit}/{said} words heard as written, {hit/said:.1%};',20-len(low),'of 20 passages match (85% of the words or more)',low); sys.exit(bool(low))
