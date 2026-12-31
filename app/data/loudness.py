"""How many decibels each episode needs so that all speak at the same level: web/loudness.json. usage: loudness.py [episode ...]  Reads voice.flac from the releases; after new voices, run it for all."""
import json,subprocess,re,sys,os
from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=A+'/web/loudness.json'; LEVEL=-21
P=json.load(open(A+'/../compile/parts.json')); P=P if isinstance(P,list) else P['parts']; all_=[u for p in P for u in p['units']]
def level(u):
    r=subprocess.run(f'curl -sL --fail --retry 3 https://github.com/Arjun2908/bible-epic/releases/download/{u}/voice.flac | ffmpeg -hide_banner -nostats -i - -af aresample=24000,ebur128 -f null -',shell=True,capture_output=True,text=True).stderr
    return u,round(LEVEL-float(re.findall(r'I: +(-?[\d.]+) LUFS',r)[-1]),1)
if __name__=='__main__':
    T=json.load(open(F))
    with ThreadPoolExecutor(4) as e: T.update(e.map(level,sys.argv[1:] or all_))
    json.dump({u:T[u] for u in all_ if u in T},open(F,'w'),separators=(',',':')); print(len(T),'of',len(all_),'from',min(T.values()),'to',max(T.values()))
