"""Makes the job list for the painter on the Mac (branch studio/in). usage: jobs.py REPO OUT hair=u:id,u:id... paint=u,u..."""
import json,re,sys,os,io,subprocess,zipfile
R,O=sys.argv[1:3]; A=dict(a.split('=',1) for a in sys.argv[3:]); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../app/data/next'); sys.path.insert(0,'/tmp/wt/app/app/data/next')
ep=lambda u:json.load(open(f'{R}/episodes/{u}/episode.json',encoding='utf-8'))
def text(e,p,jesus=False):
    J='Jesus, the bearded man in the plain undyed tunic and cream mantle'
    for _ in range(5): p=re.sub(r'\{(\w+)\}',lambda m:(J if jesus and (m[1].startswith('JESUS') or m[1]=='JTOWEL') else None) or e['blocks'].get(m[1]) or (e['characters'][m[1]]['desc'] if m[1] in e['characters'] else m[0]),p)
    assert not re.search(r'\{\w+\}',p),p; return re.sub(r'\s+',' ',p)
os.makedirs(O+'/frames',exist_ok=True); jobs=json.load(open(O+'/jobs.json'))['jobs'] if os.path.exists(O+'/jobs.json') else []; have={j['id'] for j in jobs}; Z={}
def clip(u,i):
    import rz
    if u not in Z: Z[u]=[]; 
    n=f'clips/V-{i}.mp4'
    for k in range(9):
        while len(Z[u])<=k:
            try: Z[u].append(zipfile.ZipFile(io.BufferedReader(rz.H(f'https://github.com/Arjun2908/bible-epic/releases/download/{u}/clips-{len(Z[u]):02d}.zip'),1<<20)))
            except Exception: return None
        if n in Z[u][k].namelist(): return Z[u][k].read(n)
HAIR='Change only the hair of Jesus: it is now dark brown, wavy and long, parted in the middle and falling to his shoulders, exactly like the hair of the man in the second picture, and his beard is a little fuller. Where he is seen from behind or from far away, his long hair falls over his neck and shoulders. Keep his face, eyes, expression, skin, clothes and pose exactly the same. Keep every other person with their own hair, and the background, light, colours and oil-painting brushwork, exactly the same. The first picture shows this scene: '
for x in filter(None,A.get('hair','').split(',')):
    u,i=x.split(':'); e=ep(u); id_=f'hair/{u}/{i}'; f=f'frames/{u}-{i}.jpg'
    if id_ in have: continue
    s=next(s for s in e['stills'] if s['id']==i); b=clip(u,i); assert b,(u,i); open('/tmp/c.mp4','wb').write(b); d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','/tmp/c.mp4'],capture_output=True,text=True).stdout)
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{d/2:.3f}','-i','/tmp/c.mp4','-frames:v','1','-vf','scale=1344:768:flags=lanczos','-q:v','1',O+'/'+f],check=True); jobs.append(dict(id=id_,kind='hair',at=round(d/2,3),prompt=HAIR+text(e,s['prompt'],True),refs=[f,'frames/jesus.jpg'])); print(id_,round(d,1),flush=True)
for u in filter(None,A.get('paint','').split(',')):
    e=ep(u)
    for s in e['stills']:
        id_=f"paint/{u}/{s['id']}"
        if s['id'].startswith('REF') or s.get('tag')=='REF' or id_ in have: continue
        jobs.append(dict(id=id_,kind='paint',prompt=text(e,s['prompt'])+' '+e['style']))
json.dump(dict(jobs=jobs),open(O+'/jobs.json','w'),ensure_ascii=False,indent=0); print(len(jobs),'jobs')
