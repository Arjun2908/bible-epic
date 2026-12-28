"""Voices for God the Father to choose from, and how every name is spoken. usage: voices.py OUT [qwen]"""
import json,glob,re,sys,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import resample_poly,oaconvolve,butter,sosfilt
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True); SR=48000
E=[json.load(open(f)) for f in sorted(glob.glob('episodes/*/episode.json'))]
def find(w):
    for e in E:
        for b in e['beats']:
            for j,s in enumerate(b['segs']):
                if s['sp']=='G' and w in s['text']: return ([b['segs'][j-1]['text']] if j and b['segs'][j-1]['sp']=='N' else [None])+[s['text']]
LINES=[x for x in (find(w) for w in ('Let there be light','I AM WHO I AM','Where were you when I laid','I have loved you','This is My beloved Son')) if x]; print(LINES)
def hall(x,decay,wet):
    r=np.random.default_rng(2); n=int(SR*3); ir=sosfilt(butter(2,[120,4500],btype='band',fs=SR,output='sos'),r.normal(0,1,n)*np.exp(-np.arange(n)/SR/decay)); ir/=np.sqrt((ir**2).sum()); y=np.concatenate([x,np.zeros(SR)]); return y+oaconvolve(y,ir)[:len(y)]*wet
def lev(s): return s*0.085/np.sqrt((s**2).mean())
def write(name,parts,god):
    t=[np.zeros(SR//3)]
    for (n,g),(a,b) in zip(LINES,parts):
        if a is not None: t+=[hall(lev(a),.5,.15)[:-int(SR*.75)]]
        t+=[hall(lev(b),*god),np.zeros(SR//3)]
    x=np.concatenate(t); x*=.8/abs(x).max(); sf.write('t.wav',x,SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','t.wav','-b:a','96k',f'{OUT}/{name}.mp3'],check=True); print(name,round(len(x)/SR),'s',flush=True)
def clean(t): return re.sub(r'\b[A-Z]{2,}\b',lambda m:m[0].lower() if len(m[0])<=3 and m[0]!='GOD' else m[0].capitalize(),t).replace('’',"'").replace('“','"').replace('”','"').replace('—',': ')
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
def say(t,v,semi=0,speed=.9):
    s,sr=k.create(clean(t),voice=v,speed=speed*2**(-semi/12),lang='en-gb' if v[0]=='b' else 'en-us'); s=resample_poly(np.asarray(s,float),SR,sr); return resample_poly(s,round(1000*2**(-semi/12)),1000) if semi else s
nar=[say(n,'bm_george',0,.88) if n else None for n,_ in LINES]; ROOM=(.5,.15); HALL=(1.1,.34)
if len(sys.argv)<3:
    write('0-now',[(a,say(g,'bm_george',-2,.95)) for a,(_,g) in zip(nar,LINES)],ROOM)
    for i,(v,s) in enumerate((('am_onyx',-3),('bm_lewis',-3),('bm_daniel',-3),('am_fenrir',-3)),1): write(f'{i}-{v[3:]}',[(a,say(g,v,s,.84)) for a,(_,g) in zip(nar,LINES)],HALL)
    def two(g):
        a,b=lev(say(g,'am_onyx',-3,.84)),lev(say(g,'am_onyx',-7,.84*2**(0))); n=max(len(a),len(b)); b=np.interp(np.linspace(0,len(b),len(a)),np.arange(len(b)),b); return a+.45*b
    write('5-two-depths',[(a,two(g)) for a,(_,g) in zip(nar,LINES)],HALL)
    W={}
    for e in E:
        for b in e['beats']:
            for s in b['segs']:
                for w in re.findall(r"(?<![.!?“‘] )(?<!^)\b[A-Z][a-z]+(?:-[A-Z][a-z]+)*\b",s['text']): W[w]=W.get(w,0)+1
    from kokoro_onnx.tokenizer import Tokenizer
    T=Tokenizer(); p=T.phonemize("Then Pilate took Jesus and had Him flogged. Pilate answered, What I have written, I have written.",'en-gb'); w=T.phonemize('Pilate','en-gb').strip(); print('PILATE',w,p)
    for name,q in (('pilate-now',p),('pilate-new',p.replace(w,'pˈaɪlət'))):
        s,sr=k.create(q,voice='bm_george',speed=.88,lang='en-gb',is_phonemes=True); sf.write('t.wav',s,sr); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','t.wav','-b:a','96k',f'{OUT}/{name}.mp3'],check=True)
    open(OUT+'/names.txt','w').write('\n'.join(f"{w}\t{n}\t{T.phonemize(w,'en-gb')}" for w,n in sorted(W.items(),key=lambda x:-x[1])))
else:
    import torch; from qwen_tts import Qwen3TTSModel
    m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.float32)
    for name,how in (('6-designed-deep','A very deep, warm, resonant bass voice of an ancient king. Slow, calm and certain, with immense quiet authority and kindness. Never theatrical, never shouting. Neutral, classical English.'),('7-designed-tender','A deep, soft, intimate male voice, close and unhurried, full of tenderness and majesty at once, like a father speaking in a silent cathedral. Neutral, classical English.')):
        torch.manual_seed(7); w,sr=m.generate_voice_design(text=[clean(g) for _,g in LINES],language=['English']*len(LINES),instruct=[how]*len(LINES)); write(name,[(a,resample_poly(np.asarray(x,float),SR,sr)) for a,x in zip(nar,w)],HALL)
