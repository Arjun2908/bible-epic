import json,subprocess,os,io,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import rz
R='/home/claude/bible-epic/'; O='/home/claude/app/site/f/'; os.makedirs(O,exist_ok=True); os.makedirs('raw',exist_ok=True)
S={'light':('s01e01a',0,38),'moriah':('s02e02d',67.1,143.6),'sea':('s03e02b',401.4,442.4),'giant':('s05e02a',672.9,742.8),'whisper':('s06e01d',113.8,158.4),'shepherds':('s08e01c',54.6,107.1),'garden':('s08e08a',153.7,231.9),'new':('s10e01e',166.6,216.7)}
def run(k):
    u,a,b=S[k]; e=json.load(open(R+f'episodes/{u}/episode.json')); sel=e['selects']; cl={c['from']:c['id'] for c in e['clips']}
    sh=[x for x in e['shots'] if x['t1']>a+.3 and x['t0']<b-.3 and x['art']!='END']; arts=list(dict.fromkeys(x['art'] for x in sh))
    A={x['name']:x['size'] for x in json.loads(subprocess.check_output(['gh','api',f'repos/Arjun2908/bible-epic/releases/tags/{u}']))['assets']}
    z=rz.opn(u,'media.zip',A['media.zip']); names={n.split('/')[-1]:n for n in z.namelist()}
    for t in arts:
        f=O+f'{k}-{t}.webp'
        if not os.path.exists(f):
            im=Image.open(io.BytesIO(z.read(names[f'{t}_t{sel.get(t,1)}.jpg']))).convert('RGB'); im.save(f'raw/{k}-{t}.jpg',quality=92); im.resize((1280,round(im.size[1]*1280/im.size[0])),Image.LANCZOS).save(f,quality=74,method=5)
    want={cl[t]+'.mp4':t for t in arts if t in cl}
    for zn in sorted(n for n in A if n.startswith('clips-')):
        todo=[w for w in want if not os.path.exists(O+f'{k}-{want[w]}.mp4')]
        if not todo: break
        z=rz.opn(u,zn,A[zn]); nm={n.split('/')[-1]:n for n in z.namelist()}
        for w in todo:
            if w in nm:
                open(f'raw/{k}-{w}','wb').write(z.read(nm[w])); out=O+f'{k}-{want[w]}.mp4'
                subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'raw/{k}-{w}','-an','-vf','scale=960:-2','-c:v','libx264','-preset','medium','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); os.remove(f'raw/{k}-{w}')
    if not os.path.exists(O+k+'.mp3'):
        subprocess.run(['curl','-sL','--fail','-o',f'raw/{u}.mp4',rz.B+f'{u}/{u}.mp4'],check=True); d=b-a
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(a),'-t',str(d),'-i',f'raw/{u}.mp4','-vn','-af',f'afade=t=in:d=0.4,afade=t=out:st={d-1.2}:d=1.2','-ac','2','-b:a','96k',O+k+'.mp3'],check=True); os.remove(f'raw/{u}.mp4')
    print(k,len(arts),'arts',sum(os.path.exists(O+f'{k}-{t}.mp4') for t in arts),'clips',flush=True)
with ThreadPoolExecutor(3) as p: list(p.map(run,S))
