import json,os,subprocess,time
from concurrent.futures import ThreadPoolExecutor
R='/home/claude/bible-epic/'; P=json.load(open(R+'compile/parts.json')); U=[u for c in (1,0) for p in P if (p['cut']=='story')==bool(c) for u in p['units']]; t0=time.time(); SR=24000
def go(u):
    if os.path.exists(f'a/{u}.json'): return
    for k in range(4):
        r=subprocess.run(f"curl -sL --fail https://github.com/Arjun2908/bible-epic/releases/download/{u}/voice.flac -o a/{u}.flac && ffmpeg -y -v error -i a/{u}.flac -ac 1 -ar {SR} -f s16le a/{u}.raw",shell=True)
        if r.returncode==0: break
        time.sleep(2+k)
    raw=open(f'a/{u}.raw','rb').read(); os.remove(f'a/{u}.raw'); os.remove(f'a/{u}.flac'); T=len(raw)/2/SR
    b=json.load(open(R+f'episodes/{u}/narr/timeline.json')); assert abs(b['total']-T)<.6,(u,T,b['total']); b=b['beats']; cut=[0]
    for x,y in zip(b,b[1:]):
        if x['end']-cut[-1]>55: cut.append(round((x['end']+y['start'])/2,2))
    cut.append(T); out=[]; blob=b''
    for s,e in zip(cut,cut[1:]):
        m=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','32k','-f','mp3','pipe:1'],input=raw[int(s*SR)*2:int(e*SR)*2],capture_output=True).stdout
        assert len(m)>1000; out.append([s,len(blob),len(m)]); blob+=m
    open(f'a/{u}.bin','wb').write(blob); json.dump(out,open(f'a/{u}.json','w')); print(u,len(out),len(blob),round(time.time()-t0),flush=True)
with ThreadPoolExecutor(3) as x: list(x.map(go,U))
print('ALL DONE')
