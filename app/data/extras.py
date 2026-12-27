"""The shared pictures: faces of the people, the two paintings of every echo, and the eight scenes with sound and movement."""
import os,io,subprocess,cv2,numpy as np
from PIL import Image
from epic import R,W,ep,tiles,table,media,fetch,Pack,rd
from hi import original
FF=['ffmpeg','-y','-v','error']
def faces():
    """faces.webp, twelve in a row; tables/people.json says which picture and which square of it. Returns the bytes and the numbers per person."""
    por=[]; no=[]
    for x in table('people'):
        no.append([])
        for f,x0,y0,s in x['faces']: no[-1].append(len(por)); por.append(cv2.resize(cv2.imread(R+f)[y0:y0+s,x0:x0+s],(160,160),interpolation=cv2.INTER_AREA))
    S=Image.new('RGB',(12*160,-(-len(por)//12)*160))
    for k,c in enumerate(por): S.paste(Image.fromarray(c[:,:,::-1]),((k%12)*160,(k//12)*160))
    b=io.BytesIO(); S.save(b,'WEBP',quality=78,method=5); return b.getvalue(),no
def art(u,k): return next(a for a,i in tiles(u).items() if i==k)
def echo(u,k):
    f=W+f'ec/{u}-{k}.webp'; os.makedirs(W+'ec',exist_ok=True)
    if not os.path.exists(f):
        im=cv2.imdecode(np.frombuffer(original(u,art(u,k)),np.uint8),1); H,w=im.shape[:2]; h=round(w*9/16); im=im[(H-h)//2:(H-h)//2+h] if h<=H else im
        cv2.imwrite(f+'.tmp.webp',cv2.resize(im,(1080,608),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,68]); os.rename(f+'.tmp.webp',f)
    return rd(f)
def scene(x,out):
    """out/<id>.webp the paintings, .mp4 the silent moving version in step with the sound (.small.mp4 for the small edition), .mp3 the sound of the film. Returns {number of the painting: [offset, bytes, look from, look to, 1 if it moves]}."""
    k,u,a,b=x['id'],x['episode'],x['start'],x['end']; S=W+f'scenes/{k}/'; os.makedirs(S,exist_ok=True); os.makedirs(out,exist_ok=True)
    e=ep(u); fi=tiles(u); sh=[y for y in e['shots'] if y['t1']>a+.3 and y['t0']<b-.3 and y['art']!='END']; arts=list(dict.fromkeys(y['art'] for y in sh)); pk=Pack(); ar={}; segs=[]
    want={c['id']+'.mp4':c['from'] for c in e['clips'] if c['from'] in arts}; clip=lambda t:S+t+'.clip.mp4'; todo={n for n,t in want.items() if not os.path.exists(clip(t))}
    for i in range(20):
        if not todo: break
        try: z=media(f'{u}/clips-{i:02d}.zip')
        except IOError: break
        for n in sorted(todo&set(z.names)): open(clip(want[n])+'.part','wb').write(z.read(n)); os.rename(clip(want[n])+'.part',clip(want[n])); todo.discard(n)
    assert not todo,(k,todo)
    for t in arts:
        f=S+t+'.webp'
        if not os.path.exists(f): im=Image.open(io.BytesIO(original(u,t))).convert('RGB'); im.resize((1280,round(im.size[1]*1280/im.size[0])),Image.LANCZOS).save(f+'.part','WEBP',quality=74,method=5); os.rename(f+'.part',f)
        ar[fi[t]]=pk.add(rd(f))+x['look'].get(t,[.4,.6])+[int(os.path.exists(clip(t)))]
    pk.save(f'{out}/{k}.webp')
    if not os.path.exists(S+'sound.mp3'):
        fetch(f'{u}/{u}.mp4',S+'film.mp4'); d=b-a
        subprocess.run(FF+['-ss',str(a),'-t',str(d),'-i',S+'film.mp4','-vn','-af',f'afade=t=in:d=0.4,afade=t=out:st={d-1.2}:d=1.2','-ac','2','-b:a','96k',S+'part.mp3'],check=True); os.rename(S+'part.mp3',S+'sound.mp3'); os.remove(S+'film.mp4')
    if not (os.path.exists(S+'moving.mp4') and os.path.exists(S+'moving-small.mp4')):
        for i,y in enumerate(sh): # one piece per shot, nearly without loss
            t=y['art']; t0,t1=max(a,y['t0']),min(b,sh[i+1]['t0'] if i+1<len(sh) else b); d=t1-t0; o=S+f'{i}.seg.mp4'; segs.append(o); src=['-i',clip(t)] if os.path.exists(clip(t)) else ['-loop','1','-t',str(d+1),'-i',S+t+'.webp']
            subprocess.run(FF+src+['-an','-vf','scale=896:504:force_original_aspect_ratio=increase,crop=896:504,fps=24,tpad=stop_mode=clone:stop_duration=20','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o],check=True)
        open(S+'list.txt','w').write(''.join(f"file '{o}'\n" for o in segs)); enc=lambda n,rate,*o:subprocess.run(FF+['-f','concat','-safe','0','-i',S+'list.txt','-c:v','libx264','-preset','slow','-b:v',f'{rate}k','-pass',n,'-passlogfile',S+'pass','-g','24','-pix_fmt','yuv420p','-movflags','+faststart',*o],check=True)
        enc('1',x['kbit'],'-f','null','-') # in two passes, so the size is known beforehand (kbit in tables/scenes.json); a second between two key frames, so that a jump is quick
        for n,q in (('moving',1),('moving-small',.85)): enc('2',int(x['kbit']*q),S+'part.mp4'); os.rename(S+'part.mp4',S+n+'.mp4')
        for o in segs: os.remove(o)
    for f,g in (('sound.mp3','mp3'),('moving.mp4','mp4'),('moving-small.mp4','small.mp4')): open(f'{out}/{k}.{g}','wb').write(rd(S+f))
    return ar
