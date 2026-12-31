"""Everything that is text or numbers: verses with their times, what each painting shows, who is in it, the unpainted passages, and the text for `find`.
Read from episodes/, compile/, story-spine.json and the packed Bible text in pipeline/. Nothing is downloaded. Seconds of work, so every job does it for all parts."""
import json,re,os,collections
import epic,describe
from epic import R,P,tiles,table
import bsb,assemble,exact
BK=dict(assemble.BOOKS); BK['SNG']='Song of Songs'; BK['PSA']='Psalm'
def pas(l): return ', '.join(f"{BK.get(x[:3],x[:3]).replace('Psalm','Psalms')} {x[4:]}" for x in l)
PE=[(x['id'],x['name'],x['keys']) for x in table('people')]
K2={}
for i,(pid,_,ks) in enumerate(PE):
    for k in ks: K2.setdefault(k,i)
JN=[i for i,x in enumerate(PE) if x[0]=='josephn'][0]
def who(k,u): return JN if k=='JOSEPH' and u.startswith('s08') else K2.get(k)
FN={'daniel':['DAN'],'jeremiah':['JEREM','JPO','JCO','PJ','PHJ'],'ezekiel':['EZEK'],'elijah':['ELIJAH'],'elisha':['ELISHA']}
X=table('phrases'); describe.NAMES.update(X['names']); describe.PHRASES.update(X['phrases'])
NEW=table('descriptions_new') # the same for the 27 parts of December 2026, by the id of the picture
REPAINT={u:q for u,q in json.load(open(R+'pipeline/repaint.json',encoding='utf-8')).items() if u in epic.FREE}
SEEN={(x['unit'],x['tile']):x['text'] for x in table('descriptions')} # written by looking at the painting; they go before the rules
def desc(s,e):
    if 'spoken' not in e: e['spoken']=' '.join(x['text'] for b in e['beats'] for x in b['segs'])
    return describe.describe(s['prompt'],e['characters'],e.get('blocks',{}),e['spoken'])
def enc(a): a=sorted(set(a)); return [a[0]]+[y-x for x,y in zip(a,a[1:])] if a else []
def make():
    """parts: what index.json says of each part and episode. days: per part, per painted episode, the words, shots and paintings. blank: the words of the unpainted passages."""
    os.chdir(R); SP={u['id']:u for u in json.load(open('story-spine.json'))['units']}; BL={}
    for x in table('unpainted'): BL.setdefault(x['part'],{})[x['after']]=x['passages']
    gt=0; parts=[]; thr=[[] for _ in PE]; tags=collections.Counter(); secs=0; words=0; days=[]; blank={}
    for pi,p in enumerate(P):
        dn=json.load(open(f"compile/done/{p['id']}.json")); lines=[l for l in dn['description'].split('\n') if re.match(r'^\d+:\d\d',l)][1:]
        tit=[re.sub(r'^[\d:]+ ','',l) for l in lines]; U=[]; D=[]; assert len(tit)==len(p['units']),(p['id'],len(tit),len(p['units']))
        bl=BL.get(p['id'],{})
        for ui,u in enumerate(p['units']):
            e=json.load(open(f'episodes/{u}/episode.json')); t=json.load(open(f'episodes/{u}/narr/timeline.json')); fi=tiles(u); N=len(fi); st={s['id']:s for s in e['stills']}; ru={r['id']:r for r in e.get('reuse',[])}
            m=re.match(r'^(.*?) \((.*)\)$',tit[ui]); name,ref=(m[1],m[2]) if m else (tit[ui],'')
            for x,q in REPAINT.get(u,{}).items(): # what was painted again was painted from other words
                x,_,n=x.partition('~'); n=int(n or 2); y=st.get(x)
                if y and q and n>=y.get('again',0): y['prompt'],y['again']=q,n
            tl=[None]*N
            for a,k in fi.items():
                s=st.get(a); r=ru.get(a)
                if s:
                    q=set(re.findall(r'\{([A-Z0-9_]+)\}',s['prompt']))|set(s.get('refs',[])); w=sorted({who(x,u) for x in q}-{None}|({i for i,y in enumerate(PE) if s['prompt'].startswith(y[1])} if '.py)' in s['prompt'] else set())); tg=s.get('tag') or 'I'; d=desc(s,e)
                else:
                    r=r or {}; w=[]; tg=r.get('tag') or 'I'; d=''; su,sa=r.get('unit'),r.get('still')
                    if su:
                        e2=json.load(open(f'episodes/{su}/episode.json')); s2=next((y for y in e2['stills'] if y['id']==sa),None)
                        if s2: q=set(re.findall(r'\{([A-Z0-9_]+)\}',s2['prompt']))|set(s2.get('refs',[])); w=sorted({who(x,su) for x in q}-{None}); d=desc(s2,e2)
                    elif r.get('file'):
                        f=(r['file'].split('/')[-1]+' '+r.get('note','')).upper(); w=sorted({i for i,x in enumerate(PE) if x[0] in FN and any(z in f for z in FN[x[0]])}); d='A portrait of '+' and '.join(PE[i][1] for i in w)+', set before another painting.' if w else ''
                d=SEEN.get((u,k)) or NEW.get(u,{}).get(a) or d; tl[k]=[d,'TID'.find(tg) if tg in 'TID' else 1,w]; tags[tl[k][1]]+=1
                for x in w: thr[x].append(gt+k)
            sh=[[round(x['t0'],2),round(x['t1'],2),fi[x['art']]] for x in e['shots'] if x['art']!='END']; bs=[]
            for b,x in zip(e['beats'],t['beats']):
                r=b['ref']; v=r['v']; say=exact.segs(r['book'],r['ch'],tuple(v),[s['text'] for s in b['segs']],re.sub(r'\s+',' ',bsb.verses(r['book'],r['ch'],*v))); txt=[[q,round(y['start'],2),round(y['end'],2)] for q,y in zip(say,x['segs'])]
                rf=f"{BK[r['book']]} {r['ch']}:{v[0]}"+(f'-{v[1]}' if v[1]!=v[0] else ''); bs.append([rf,txt]); words+=sum(len(s['text'].split()) for s in b['segs'])
            D.append(dict(shots=sh,beats=bs,tiles=tl)); U.append([u,name,ref,N,round(sh[-1][1])]); gt+=N; secs+=sh[-1][1]
            for bu in bl.get(u,[]):
                s=SP[bu]; vs=[]
                for q in s['passages']:
                    m=re.match(r'^(\w{3}) (\d+)(?:-(\d+))?$',q)
                    for ch in range(int(m[2]),int(m[3] or m[2])+1):
                        for v in sorted(int(k.split(':')[1]) for k in exact.REF[m[1]] if k.startswith(f'{ch}:')):
                            if exact.verse(m[1],ch,v): vs.append([f'{BK[m[1]]} {ch}:{v}',exact.verse(m[1],ch,v)])
                assert len(vs)>=s['verses']-3,(bu,len(vs),s['verses']); blank[bu]=vs; n=max(24,min(110,s['verses']//3)); U.append([bu,pas(s['passages']),'',n,-1]); gt+=n
        days.append(D); parts.append(dict(id=p['id'],cut=p['cut'],n=p['n'],title=p['title'],passage=p['passage'],secs=round(dn['seconds']),units=U))
    return dict(parts=parts,days=days,blank=blank,threads=[enc(x) for x in thr],tags=dict(tags),words=words,secs=secs)
def find(W):
    """find.json: per episode every verse with its painting, and every description"""
    out=[]
    for p,D in zip(W['parts'],W['days']):
        D=iter(D)
        for u in p['units']:
            if u[4]<0: out.append(0); continue
            d=next(D); bs=[]
            for r,s in d['beats']:
                t=s[0][1]; k=next((x[2] for x in d['shots'] if x[1]>t+.2),0); bs.append([r,' '.join(x[0] for x in s),k])
            out.append([bs,[t[0] for t in d['tiles']]])
    return out
