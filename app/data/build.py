"""Build the data of the app from the repository and its public releases. Needs ffmpeg, curl and requirements.txt; no account and no key.

  build.py all             everything, one part after the other, then the final step: hours on a small machine
  build.py part 7 [8 ...]  only these parts (0 to 57): OUT/parts/part-7. Parts don't need each other, so they can run side by side
  build.py final           the shared files from all 58 parts: OUT/full (249 episodes with voice, under 1,025,000,000 bytes) and OUT/small (six parts with voice, under 256 MB with the page)
  build.py list            what is downloaded for each part and for the final step
  build.py files           the pictures from refs/ that the final step reads, for `git sparse-checkout add --stdin`

--work DIR  downloads and half-finished pieces, about 3 GB for all parts; a second run goes on where the first stopped (standard: $WORK or REPO/out/app-work)
--out DIR   the result (standard: $OUT or REPO/out/app)
--repo DIR  the repository (standard: $EPIC or the one this file is in). Needed from it: app/data, pipeline, assets/fonts, episodes, compile, story-spine.json; for the final step also refs (build.py files)."""
import argparse,json,os,sys,shutil
A=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); A.add_argument('step',choices=['all','part','final','list','files']); A.add_argument('n',nargs='*',type=int)
for x in ('work','out','repo'): A.add_argument('--'+x)
A=A.parse_args()
if A.work: os.environ['WORK']=os.path.abspath(A.work)
if A.repo: os.environ['EPIC']=os.path.abspath(A.repo)
import cv2,numpy as np
import epic
from epic import R,W,P,Pack,ep,tiles,table,rd,dump
OUT=os.path.abspath(A.out or os.environ.get('OUT') or R+'out/app')+'/'
SMALL={0,7,15,26,30,36} # the parts that have voice and sharp paintings in the small edition
QUALITY=dict(full=42,small=40) # of the canvas blocks
LIMIT=dict(full=1_025_000_000,small=256*2**20-4_000_000) # GitHub Pages takes 1,000,000,000 bytes; the scenes (50 MB) are not used by the website, and the page itself needs about 25 MB (app/tests/site.py checks the sum); a claude.ai artifact takes 256 MB with the page
FLY={0,1,2,3,4,5,9,10,11,12,20,21,22,25,26,27,31,32,33,34,38,39} # episodes, counted over the whole canvas, that the opening flies past closely enough to need more than micro.webp
def part(pi,T):
    import hi,voice,bake
    us=P[pi]['units']; O=OUT+f'parts/part-{pi}/'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'s'); hi.paintings(us); voice.voices(W,R,us,os.cpu_count() or 2); D=T['days'][pi]
    mk,hk,ak=Pack(),Pack(),Pack(); pk={e:Pack() for e in QUALITY}; rows={e:[] for e in QUALITY}; di=0
    for uid,title,ref,N,sec in T['parts'][pi]['units']:
        if sec<0:
            for e in pk: rows[e].append([uid,title,ref,N,-1]+pk[e].add(dump(T['blank'][uid]).encode()))
            continue
        d=D[di]; di+=1; bake.bake(uid); shutil.copy(W+f'blk/{uid}.s.png',O+'s/'); h=[]
        for k in range(N): h+=hk.add(rd(W+f'hq/{uid}/{k}.webp'))
        o=ak.add(rd(W+f'v/{uid}.bin'))[0]; a=[[t,o+x,l,n,e] for t,x,l,n,e in json.load(open(W+f'v/{uid}.json'))]; m=mk.add(rd(W+f'blk/{uid}.m.webp'))
        for e in pk:
            v=e=='full' or pi in SMALL; rows[e].append([uid,title,ref,N,sec]+pk[e].add(dump(dict(d,h=h if v else [],a=a if v else [])).encode())+m+pk[e].add(rd(bake.again(uid,QUALITY[e]))))
    for e in pk: pk[e].save(O+f'p-{e}.webp')
    for f,x in (('m',mk),('h',hk),('a',ak)): x.save(O+f+'.webp')
    json.dump(rows,open(O+'rows.json','w'),ensure_ascii=False); print('part',pi,P[pi]['id'],*(f'{f} {os.path.getsize(O+f)/1e6:.1f}' for f in ('p-full.webp','m.webp','h.webp','a.webp')),'MB',flush=True)
def micro(T,out):
    """every episode as a strip of 50 pixels high, with stronger colours. Returns where each one is."""
    M=1680; x=y=0; im=np.zeros((1200,M,3),np.uint8); at={}
    for pi,p in enumerate(T['parts']):
        for u in p['units']:
            if u[4]<0: continue
            s=cv2.imread(OUT+f'parts/part-{pi}/s/{u[0]}.s.png')
            if x+s.shape[1]>M: x=0; y+=50
            im[y:y+50,x:x+s.shape[1]]=s; at[u[0]]=[x,y]; x+=s.shape[1]
    im=im[:y+50]; g=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); hu=g[...,0]; warm=(hu<34)|(hu>170); g[...,1]=np.minimum(255,g[...,1]*np.where(warm,1.18,2.0)+3); v=g[...,2]/255; g[...,2]=255*np.clip(1.3*v+.01,0,1)
    cv2.imwrite(out,cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_HSV2BGR),[cv2.IMWRITE_WEBP_QUALITY,74]); return at
def final(T):
    import exact,words,extras
    gone=[i for i in range(len(P)) if not os.path.exists(OUT+f'parts/part-{i}/rows.json')]
    if gone: sys.exit(f'parts missing: {gone}')
    S=OUT+'shared/'; shutil.rmtree(S,ignore_errors=True); os.makedirs(S+'s'); parts=T['parts']; at=micro(T,S+'micro.webp'); f,no=extras.faces(); open(S+'faces.webp','wb').write(f); open(S+'find.json','w').write(dump(words.find(T)))
    people=[dict(id=x['id'],name=x['name'],faces=n,t=t) for x,n,t in zip(table('people'),no,T['threads'])]; G={}; g=0; place={}
    for i,p in enumerate(parts):
        for j,u in enumerate(p['units']): G[u[0]]=g; g+=u[3]; place[u[0]]=(i,j)
    ek=Pack(); echoes=[]
    for x in table('echoes'): echoes.append([x['title']]+[[f'{words.BK[b]} {c}:{v}',exact.verse(b,c,v),G[y['episode']]+y['painting']]+ek.add(extras.echo(y['episode'],y['painting'])) for y in (x['old'],x['new']) for b,c,v in [y['verse']]])
    ek.save(S+'echo.webp'); scenes=[]
    for x in table('scenes'):
        i,j=place[x['episode']]; a,b=x['start'],x['end']; D=T['days'][i][[u[0] for u in parts[i]['units'] if u[4]>=0].index(x['episode'])]; r=[y[0] for y in D['beats'] if y[1][-1][2]>a+.5 and y[1][0][1]<b-.5]
        scenes.append(dict(id=x['id'],t=x['title'],r=[r[0],r[-1]],p=i,j=j,a=a,b=b,arts=extras.scene(x,S+'s'))); print('scene',x['id'],flush=True)
    for e in QUALITY:
        O=OUT+e+'/'; shutil.rmtree(O,ignore_errors=True); shutil.copytree(S,O); [(os.replace if e=='small' else lambda a,b:os.remove(a))(O+f's/{x["id"]}.small.mp4',O+f's/{x["id"]}.mp4') for x in scenes]; [os.makedirs(O+d) for d in 'pmha']; PJ=[]; near=[]; n=0
        for pi,p in enumerate(parts):
            Q=OUT+f'parts/part-{pi}/'; v=e=='full' or pi in SMALL; rows=json.load(open(Q+'rows.json'))[e]
            assert [x[:5] for x in rows]==[list(u) for u in p['units']],f'part {pi} was built from other files: build it again'
            for a,b in ((f'p-{e}','p'),('m','m'))+((('h','h'),('a','a')) if v else ()):
                try: os.link(Q+a+'.webp',O+f'{b}/{pi}.webp')
                except OSError: shutil.copy(Q+a+'.webp',O+f'{b}/{pi}.webp')
            for u in rows:
                if u[4]<0: continue
                if n in FLY: near.append((f'm/{pi}.webp',u[7:9]))
                if n==0: words0=('p/0.webp',u[5:7]); block0=('p/0.webp',u[9:11])
                u+=at[u[0]]; n+=1
            PJ.append(dict(c=1 if p['cut']!='story' else 0,n=p['n'],t=p['title'],r=p['passage'],s=p['secs'],v=int(v),u=rows))
        pk=Pack(); start={} # what the opening needs, once more in one small file
        for f,x in [words0,('s/light.webp',scenes[0]['arts'][5][:2]),near[0],block0]+near[1:]: start[f'{f}:{x[0]}']=pk.add(rd(O+f)[x[0]:x[0]+x[1]])
        pk.save(O+'start.webp'); open(O+'index.json','w').write(dump(dict(parts=PJ,people=people,echoes=echoes,scenes=scenes,tags=T['tags'],words=T['words'],secs=round(T['secs']),m=1,start=start)))
        t=sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(O) for f in fs); print(e,f'{t:,} bytes, {LIMIT[e]-t:,} left',flush=True)
        if t>=LIMIT[e]: sys.exit(f'{e}: too big, the limit is {LIMIT[e]:,}')
def downloads():
    print('from',epic.B)
    for i,p in enumerate(P):
        z=set(); 
        for u in p['units']:
            t=tiles(u); own={x['id'] for x in ep(u)['stills']}&set(t); z|=({u} if own else set())|{x['unit'] for x in ep(u).get('reuse',[]) if x['id'] in t and x.get('unit')}
        print(f"part {i} {p['id']}: voice.flac of",*p['units'],'; paintings out of media.zip of',*sorted(z))
    print('final:',*(f"{x['episode']}/{x['episode']}.mp4 and some of its clips-*.zip and media.zip;" for x in table('scenes')),'media.zip of',*sorted({y['episode'] for x in table('echoes') for y in (x['old'],x['new'])}))
if A.step=='files': print('\n'.join(sorted({'/'+f[0] for x in table('people') for f in x['faces']})))
elif A.step=='list': downloads()
else:
    epic.bible(); import words; T=words.make(); n=A.n if A.step=='part' else range(len(P)) if A.step=='all' else []
    if A.step=='part' and not n: sys.exit('which part?')
    for i in n: part(i,T)
    if A.step!='part': final(T)
