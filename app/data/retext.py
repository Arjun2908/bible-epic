"""Put new words and descriptions into packs that are already built, without touching a picture or a sound.
usage: retext.py PACKS OUT   (PACKS holds index.json and p/; OUT gets every file, links where nothing changed)"""
import sys,os,json,shutil
import epic
from epic import Pack,table,dump
epic.bible()
import words,exact
S,O=[os.path.abspath(a)+'/' for a in sys.argv[1:3]]; T=words.make()
X=json.load(open(S+'index.json')); shutil.rmtree(O,ignore_errors=True)
for r,_,fs in os.walk(S):
    for f in fs:
        a=os.path.join(r,f); b=O+os.path.relpath(a,S); os.makedirs(os.path.dirname(b),exist_ok=True); os.link(a,b)
new=lambda f,d:(os.remove(O+f),open(O+f,'w').write(d))
moved={}; n=0
for pi,(p,q) in enumerate(zip(X['parts'],T['parts'])):
    raw=open(S+f'p/{pi}.webp','rb').read(); pk=Pack(); D=iter(T['days'][pi])
    for u,w in zip(p['u'],q['units']):
        assert u[0]==w[0] and u[3]==w[3],(u[:5],w); old=json.loads(raw[u[5]:u[5]+u[6]]); a=u[5]
        if u[4]<0: u[5:7]=pk.add(dump(T['blank'][u[0]]).encode()); continue
        d=next(D); assert d['shots']==old['shots'] and [b[0] for b in d['beats']]==[b[0] for b in old['beats']] and [s[1:] for b in d['beats'] for s in b[1]]==[s[1:] for b in old['beats'] for s in b[1]],u[0]
        assert [t[1:] for t in d['tiles']]==[t[1:] for t in old['tiles']],u[0]
        old.update(beats=d['beats'],tiles=d['tiles']); u[5:7]=pk.add(dump(old).encode()); moved[f'p/{pi}.webp:{a}']=u[5:7]; a=u[9]; u[9:11]=pk.add(raw[u[9]:u[9]+u[10]]); moved[f'p/{pi}.webp:{a}']=u[9:11]; n+=1
    os.remove(O+f'p/{pi}.webp'); pk.save(O+f'p/{pi}.webp')
sp=open(S+'start.webp','rb').read(); pk=Pack(); st={}
for k,(o,l) in X['start'].items():
    f=k.split(':')[0]
    if k in moved: o2,l2=moved[k]; st[f'{f}:{o2}']=pk.add(open(O+f,'rb').read()[o2:o2+l2])
    else: st[k]=pk.add(sp[o:o+l])
X['start']=st; os.remove(O+'start.webp'); pk.save(O+'start.webp')
for e,x in zip(X['echoes'],table('echoes')):
    for k,y in ((1,x['old']),(2,x['new'])): e[k][1]=exact.verse(*y['verse'])
X['words']=T['words']; new('index.json',dump(X)); new('find.json',dump(words.find(T)))
print(n,'episodes;',exact.stats,sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(O) for f in fs),'bytes')
