"""Narration in pieces of about a minute, cut in the middle of a pause. usage: voice.py WORK REPO [episode ...]
Reads voice.flac of every episode from its GitHub release and writes WORK/v/<episode>.bin and .json: [[start, offset, bytes, samples, extra]].
mp3, variable bit rate, quality 8.7, 24 kHz mono: about 31 kbit/s, clearly nearer to the original than constant 32 kbit/s, and every browser can decode it.
Encoders put silence in front. `extra` is what a browser that does not remove it has too much, in samples, so voice.js can tell (LEAD is the silence in front).
Every piece is decoded again and laid over the original: one that is off by more than 5 ms stops the build."""
import json,os,subprocess,struct,sys,time,numpy as np
from concurrent.futures import ThreadPoolExecutor
SR=24000; LEAD=1105; FF=['ffmpeg','-y','-v','error']
def lag(a,b): # samples by which b comes later than a
    n=1<<(len(a)+len(b)).bit_length(); c=np.fft.irfft(np.conj(np.fft.rfft(a,n))*np.fft.rfft(b,n),n); w=SR//4; c=np.concatenate([c[-w:],c[:w]]); return int(np.argmax(c))-w
def episode(u,W,R):
    V=f'{W}/v/{u}'
    if os.path.exists(V+'.json'): return
    for k in range(5):
        r=subprocess.run(['curl','-sL','--fail','--speed-limit','20000','--speed-time','20','--max-time','900',f'https://github.com/Arjun2908/bible-epic/releases/download/{u}/voice.flac','-o',V+'.flac'])
        if r.returncode==0: break
        time.sleep(2+2*k)
    raw=np.frombuffer(subprocess.run(FF+['-i',V+'.flac','-ac','1','-ar',str(SR),'-f','s16le','pipe:1'],capture_output=True,check=True).stdout,np.int16); os.remove(V+'.flac'); T=len(raw)/SR
    b=json.load(open(f'{R}/episodes/{u}/narr/timeline.json')); assert abs(b['total']-T)<.6,(u,T,b['total']); b=b['beats']; cut=[0]
    for x,y in zip(b,b[1:]):
        if x['end']-cut[-1]>55: cut.append(round((x['end']+y['start'])/2,2))
    out=[]; blob=b''; off=[]
    for s,e in zip(cut,cut[1:]+[T]):
        a=raw[round(s*SR):round(e*SR)]; f=V+'.mp3'
        subprocess.run(FF+['-f','s16le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-q:a','8.7','-map_metadata','-1','-id3v2_version','0',f],input=a.tobytes(),check=True); m=open(f,'rb').read()
        i=m.index(b'Xing',0,200); assert struct.unpack('>I',m[i+4:i+8])[0]&1; total=struct.unpack('>I',m[i+8:i+12])[0]*576
        d=np.frombuffer(subprocess.run(FF+['-i',f,'-f','s16le','pipe:1'],capture_output=True,check=True).stdout,np.int16); assert 0<=len(d)-len(a)<576,(u,s,len(d),len(a))
        L=[(a[z:z+SR*8].astype(np.float32),d[z:z+SR*8].astype(np.float32)) for z in (0,len(a)//2,max(0,len(a)-SR*8))]; L=[lag(x,y) for x,y in L if x.std()>100]; assert L or a.std()<100,(u,s); off+=L # silence has no place
        out.append([s,len(blob),len(m),len(a),total-len(a)]); blob+=m
    os.remove(V+'.mp3'); assert max(map(abs,off))<SR*.005,(u,off); open(V+'.bin','wb').write(blob); json.dump(out,open(V+'.json','w'))
    print(u,len(out),'pieces',len(blob),'bytes',round(len(blob)*8/T/1000,1),'kbit/s, worst place',round(max(map(abs,off))/SR*1000,2),'ms',flush=True)
def voices(W,R,units,threads=2):
    os.makedirs(W+'/v',exist_ok=True)
    with ThreadPoolExecutor(threads) as x: list(x.map(lambda u:episode(u,W,R),units))
if __name__=='__main__':
    W,R=sys.argv[1:3]; voices(W,R,sys.argv[3:] or [u for p in json.load(open(R+'/compile/parts.json')) for u in p['units']]); print('voice done')
