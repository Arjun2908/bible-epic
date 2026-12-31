"""Is this data the same as that data, in everything that matters?
usage: compare.py NEW OLD [small]   two data folders, or a folder and a summary. With `small` NEW may have voice and sharp paintings for some parts only
       compare.py summary DATA > tables/full.json
tables/full.json is the summary of the full edition with the printed words and the new descriptions (27 Dec 2026), so a rebuilt one can be judged anywhere:
  compare.py OUT/full tables/full.json
Must be equal: every word with its time, every shot, every description, the number and order of the paintings, the voice pieces with start and length, people, echoes, scenes, the text for find.
Must look equal: every painting, as nine shades of grey (a painting in another place, or another picture, shows), the canvas blocks, faces, echoes.
EXPECT="words voice" in the environment: new voices were recorded on purpose, so the times of the words and the voice pieces may differ. The words themselves are still compared, by the text for find.
EXPECT="more": episodes and people were added on purpose. Every episode of the old table must still be there in the old order and the same, but for the numbers of the people in `tiles`; what is counted over all episodes may differ.
Reported only: sizes and whether the bytes are the same."""
import json,sys,os,io,hashlib,base64,subprocess,numpy as np
from multiprocessing import Pool
from PIL import Image
NEAR=6 # of 255: how far one of the shades may be off
def h(x): return hashlib.sha256((x if isinstance(x,bytes) else json.dumps(x,ensure_ascii=False,separators=(',',':')).encode())).hexdigest()[:16]
def cut(f,o,n):
    with open(f,'rb') as x: x.seek(o); d=x.read(n); assert len(d)==n,(f,o,n); return d
def grey(d,w=3,k=3): im=Image.open(io.BytesIO(d)); im.load(); return im.size,im.convert('L').resize((w,k),Image.BOX).tobytes()
b64=lambda b:base64.b64encode(b).decode()
def episode(x):
    D,pi,v,u=x; d=json.loads(cut(f'{D}p/{pi}.webp',u[5],u[6])); r=dict(id=u[0],name=u[1:3],n=u[3],s=u[4],words=h(d['beats']),shots=h(d['shots']),tiles=h(d['tiles']),verses=len(d['beats']),spoken=sum(len(s[0].split()) for b in d['beats'] for s in b[1]))
    m,b=cut(f'{D}m/{pi}.webp',u[7],u[8]),cut(f'{D}p/{pi}.webp',u[9],u[10]); sm,_=grey(m); sb,g=grey(b,12,10); r.update(blocks=[*sm,*sb],block=b64(g))
    if v:
        A=d['a']; H=d['h']; assert len(H)==2*u[3],u[0]; P=[cut(f'{D}h/{pi}.webp',*H[2*k:2*k+2]) for k in range(u[3])]; G=[grey(p) for p in P]; assert all(s==(640,360) for s,_ in G),u[0]
        S=[cut(f'{D}a/{pi}.webp',a[1],a[2]) for a in A]; assert all(s[0]==255 and s[1]>>5==7 for s in S),u[0]
        r.update(voice=[[a[0],a[3],a[4]] for a in A],voicebytes=sum(map(len,S)),picbytes=sum(map(len,P)),bytes=h(b''.join(P+S)),paintings=b64(b''.join(g for _,g in G)))
    return r
def summary(D):
    D=D.rstrip('/')+'/'; X=json.load(open(D+'index.json')); J=[(D,pi,p['v'],u) for pi,p in enumerate(X['parts']) for u in p['u']]
    with Pool() as p: E=p.map(episode,[j for j in J if j[3][4]>=0],chunksize=1)
    size={}
    for r,_,fs in os.walk(D):
        for f in fs: k=os.path.relpath(r,D).replace('.','root'); size[k]=size.get(k,0)+os.path.getsize(os.path.join(r,f))
    sc=[]
    for s in X['scenes']:
        t=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f"{D}s/{s['id']}.{e}"])) for e in ('mp4','mp3')]; assert max(abs(x-(s['b']-s['a'])) for x in t)<.3,(s['id'],t)
        sc.append(dict({k:s[k] for k in 'itrpjab' if k in s},id=s['id'],arts=[[k]+a[2:] for k,a in s['arts'].items()],look=b64(b''.join(grey(cut(f"{D}s/{s['id']}.webp",*a[:2]))[1] for a in s['arts'].values()))))
    for k,n in X['start'].items(): f,o=k.split(':'); assert cut(D+'start.webp',*n)==cut(D+f,int(o),n[1]),k
    F=json.load(open(D+'find.json')); assert len(F)==len(J)
    shared=dict(parts=[[p[k] for k in 'cntrs']+[[u[0],u[3],u[4]] for u in p['u']] for p in X['parts']],unpainted={u[0]:h(cut(f'{D}p/{pi}.webp',u[5],u[6])) for _,pi,_,u in J if u[4]<0},people=h([[p['id'],p['name'],len(p['faces']),p['t']] for p in X['people']]),tags=dict(sorted(X['tags'].items())),words=X['words'],secs=X['secs'],echoes=[[e[0]]+[x[:3] for x in e[1:]] for e in X['echoes']],find=h(F),opening=list(X['start'])and len(X['start']))
    looks=dict(faces=b64(grey(open(D+'faces.webp','rb').read(),24,20)[1]),micro=b64(grey(open(D+'micro.webp','rb').read(),24,20)[1]),echoes=b64(b''.join(grey(cut(D+'echo.webp',*x[3:5]))[1] for e in X['echoes'] for x in e[1:])))
    return dict(shared=shared,looks=looks,scenes=sc,size=dict(sorted(size.items())),episodes=E)
def write(S): # one episode per line
    print('{'+',\n'.join(f'{json.dumps(k)}:{json.dumps(S[k],ensure_ascii=False,separators=(",",":"))}' for k in S if k!='episodes')+',\n"episodes":[\n'+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in S['episodes'])+'\n]}')
def off(a,b): a,b=(np.frombuffer(base64.b64decode(x),np.uint8).astype(int) for x in (a,b)); return abs(a-b) if len(a)==len(b) else np.array([999])
def main():
    if sys.argv[1]=='summary': write(summary(sys.argv[2])); return
    N,O=(summary(x) if os.path.isdir(x) else json.load(open(x)) for x in sys.argv[1:3]); N=json.loads(json.dumps(N)); O=json.loads(json.dumps(O)); bad=[]; worst=[]; W=os.environ.get('EXPECT','').split()
    if 'more' in W: W+=['tiles']; old={e['id'] for e in O['episodes']}; print('new episodes:',*(e['id'] for e in N['episodes'] if e['id'] not in old)); N['episodes']=[e for e in N['episodes'] if e['id'] in old]; O['shared']={k:v for k,v in O['shared'].items() if k in ('echoes',) }; O['looks']={k:v for k,v in O['looks'].items() if k=='echoes'}
    if 'more' in W: # places are counted over the whole canvas, so they moved
        for S in (N,O): S['shared']['echoes']=[[e[0]]+[x[:2] for x in e[1:]] for e in S['shared']['echoes']]
    def same(what,a,b):
        if a!=b: bad.append(what)
        return a==b
    def like(what,a,b):
        d=int(off(a,b).max()); worst.append((d,what))
        if d>NEAR: bad.append(f'{what} looks different ({d} of 255)')
    for k in O['shared']: print('ok ' if same(k,N['shared'][k],O['shared'][k]) else 'BAD',k,O['shared'][k] if isinstance(O['shared'][k],(int,str)) else '')
    for k in O['looks']: like(k,N['looks'][k],O['looks'][k])
    same('scenes',[{k:v for k,v in s.items() if k!='look'} for s in N['scenes']],[{k:v for k,v in s.items() if k!='look'} for s in O['scenes']]); [like('scene '+a['id'],a['look'],b['look']) for a,b in zip(N['scenes'],O['scenes'])]
    same('the list of episodes',[e['id'] for e in N['episodes']],[e['id'] for e in O['episodes']]); eq=n=0
    for a,b in zip(N['episodes'],O['episodes']):
        both=[k for k in b if k in a and k not in W]; [same(f"{b['id']}: {k}",a[k],b[k]) for k in both if k in ('name','n','s','words','shots','tiles','verses','spoken','voice','blocks')]; like(b['id']+' canvas',a['block'],b['block'])
        if 'voice' in b and 'voice' not in a and 'small' not in sys.argv: bad.append(b['id']+': no voice and no sharp paintings')
        if 'voice' in a and 'voice' in b:
            d=off(a['paintings'],b['paintings']); worst.append((int(d.max()),b['id'])); n+=1; eq+=a['bytes']==b['bytes']; [bad.append(f"{b['id']} painting {k} looks different ({int(d[k*9:k*9+9].max())} of 255)") for k in range(len(d)//9) if d[k*9:k*9+9].max()>NEAR]
            if len(d)!=9*b['n']: bad.append(b['id']+': number of paintings')
    T=lambda S:(len(S['episodes']),sum(e['n'] for e in S['episodes']),sum(e['verses'] for e in S['episodes']),sum(e['spoken'] for e in S['episodes']),sum(len(e['voice']) for e in S['episodes'] if 'voice' in e),h([e['words'] for e in S['episodes']]),h([e.get('voice') for e in S['episodes']]))
    print(f"\n{'':24}{'new':>18}{'old':>18}"); [print(f'{w:24}{str(x):>18}{str(y):>18}') for w,x,y in zip(('episodes','paintings','verses','words','voice pieces','words and times, hash','voice timing, hash'),T(N),T(O))]
    for k in O['size']: print(f"bytes {k:18}{N['size'].get(k,0):18,}{O['size'][k]:18,}")
    t=[sum(S['size'].values()) for S in (N,O)]; print(f"{'bytes in all':24}{t[0]:18,}{t[1]:18,}\n\nlargest difference in a shade: {max(worst)[0]} of 255 ({max(worst)[1]}); {eq} of {n} episodes have the very same bytes of paintings and voice")
    print('\n'.join('BAD '+b for b in bad[:60]) or 'the same in everything that matters'); print(len(bad),'differences') if bad else 0; sys.exit(bool(bad))
if __name__=='__main__': main()
