"""Eight openings: paintings in a pack, a silent moving version in step with the sound, and where to look."""
import json,os,subprocess,sys,cv2,numpy as np,pickle
sys.argv=['x','0']; exec(open('index.py').read().split("for d in 'pha'")[0])
from feat_s import S
NM={'light':'Let there be light','moriah':'Abraham and Isaac on the mountain','sea':'Through the sea','giant':'David and the giant','whisper':'Elijah at the cave','shepherds':'The shepherds at night','garden':'The garden at dawn','new':'All things new'}
fc=cv2.CascadeClassifier(W+'cv/face.xml'); out=[]; os.makedirs(O+'s',exist_ok=True); os.makedirs('seg',exist_ok=True)
at={u[0]:(i,j) for i,p in enumerate(parts) for j,u in enumerate(p['units'])}
for k,(u,a,b) in S.items():
    e=json.load(open(R+f'episodes/{u}/episode.json')); fi=TI[u][1]; sh=[x for x in e['shots'] if x['t1']>a+.3 and x['t0']<b-.3 and x['art']!='END']; pk=Pack(); arts={}; segs=[]
    for i,x in enumerate(sh):
        t=x['art']; f=O+f'f/{k}-{t}.webp'; m=O+f'f/{k}-{t}.mp4'
        if fi[t] not in arts:
            g=cv2.imread(f,0); H,Wd=g.shape; F=[(q[0]+q[2]/2)/Wd for q in fc.detectMultiScale(g,1.08,9,minSize=(Wd//16,)*2)]; arts[fi[t]]=pk.add(open(f,'rb').read())+[round(min(F or [.4]),2),round(max(F or [.6]),2),int(os.path.exists(m))]
        t0,t1=max(a,x['t0']),min(b,sh[i+1]['t0'] if i+1<len(sh) else b); d=t1-t0; o=f'seg/{k}{i}.mp4'; segs.append(o)
        if not os.path.exists(o):
            src=['-i',m] if os.path.exists(m) else ['-loop','1','-t',str(d+1),'-i',f]
            subprocess.run(['ffmpeg','-y','-v','error']+src+['-an','-vf',f'scale=960:540:force_original_aspect_ratio=increase,crop=960:540,fps=24,tpad=stop_mode=clone:stop_duration=20','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','25','-g','24','-pix_fmt','yuv420p',o],check=True)
    open('seg/l.txt','w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs)); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i','seg/l.txt','-c','copy','-movflags','+faststart',O+f's/{k}.mp4'],check=True); subprocess.run(['cp',O+f'f/{k}.mp3',O+f's/{k}.mp3']); pk.save(O+f's/{k}.webp')
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',O+f's/{k}.mp4'])); i,j=at[u]; D=json.load(open(O+f'd/{i}.json'))[[x for x in parts[i]['units'] if x[4]>=0].index(parts[i]['units'][j])]
    bs=[x[0] for x in D['beats'] if x[1][-1][2]>a+.5 and x[1][0][1]<b-.5]; out.append(dict(id=k,t=NM[k],r=[bs[0],bs[-1]],p=i,j=j,a=a,b=b,arts=arts)); print(k,len(sh),'shots',round(d,1),'want',round(b-a,1),bs[0],bs[-1],os.path.getsize(O+f's/{k}.mp4')>>10,[v[2:4] for v in arts.values()][:4],flush=True)
json.dump(out,open('scn.json','w'))
