"""Per-part data, people, echoes, unpainted passages. Run after build1.py and feat.py."""
import json,re,pickle,os,sys,glob,collections
sys.path.insert(0,'/home/claude/bible-epic/pipeline'); os.chdir('/home/claude/bible-epic'); import bsb
from PIL import Image
import cv2
O='/home/claude/app/site/'; TI=pickle.load(open('/home/claude/app/work/tiles.pkl','rb'))
P=json.load(open('compile/parts.json')); P=[p for p in P if p['cut']=='story']+[p for p in P if p['cut']!='story']
SP={u['id']:u for u in json.load(open('story-spine.json'))['units']}
import assemble; BK=dict(assemble.BOOKS); BK['SNG']='Song of Songs'; BK['PSA']='Psalm'
def pas(l): return ', '.join(f"{BK.get(x[:3],x[:3]).replace('Psalm','Psalms')} {x[4:]}" for x in l)
PEOPLE='''adam Adam ADAM|eve Eve EVE|noah Noah NOAH|abraham Abraham ABRAM ABRAHAM|sarah Sarah SARAI SARAH|hagar Hagar HAGAR HAGAR_OLDER|isaac Isaac ISAAC ISAAC_Y ISAAC_YOUTH ISAAC_ELDER ISAAC_BLIND|rebekah Rebekah REBEKAH REBEKAH_MATRON REBEKAH_OLD|jacob Jacob JACOB JACOB_D JACOB_M JACOB_G JACOB_O JACOB_147|leah Leah LEAH LEAH_M|rachel Rachel RACHEL RACHEL_M|joseph Joseph JOSEPH_R JOSEPH JOSEPH_S JOSEPH_P JOSEPH_K JOSEPH_C JOSEPH_V JOSEPH_56 JOSEPH_110|moses Moses MOSES_E MOSES MOSES_120|aaron Aaron AARON AARON_P AARON_L|miriam Miriam MIRIAM MIRIAM_W|joshua Joshua JOSHUA JOSHUA_70 JOSHUA_OLD|gideon Gideon GIDEON|samson Samson SAMSON SAMSON_M SAMSON_B|ruth Ruth RUTH|naomi Naomi NAOMI|hannah Hannah HANNAH|samuel Samuel SAMUEL_B SAMUEL_Y SAMUEL_M SAMUEL SAMUEL_OLD|saul Saul,_the_king SAUL_Y SAUL_K SAUL SAUL_D|david David DAVID DAVID_C DAVID_F DAVID_E DAVID_M DAVID_K DAVID_50 DAVID_O|jonathan Jonathan JONATHAN|bathsheba Bathsheba BATHSHEBA BATHSHEBA_50|solomon Solomon SOLOMON SOLOMON_30 SOLOMON_45 SOLOMON_OLD|elijah Elijah ELIJAH|elisha Elisha ELISHA ELISHA_P ELISHA_O|jonah Jonah JONAH JONAH_W|isaiah Isaiah ISAIAH|jeremiah Jeremiah JEREMIAH_Y JEREMIAH JEREMIAH_O|ezekiel Ezekiel EZEKIEL|daniel Daniel DANIEL DANIEL_50 DANIEL_80 DANIEL_O|job Job JOB JOB_A JOB_OLD|mary Mary,_mother_of_Jesus MARY MARY_M|josephn Joseph_of_Nazareth JOSEPH_N|johnb John_the_Baptist JOHN_B|jesus Jesus JESUS_12 JESUS JESUS_T JESUS_M JESUS_X JESUS_R JESUS_K|peter Peter PETER|john John JOHN_Z JOHN_OLD|magdalene Mary_Magdalene MAGD|thomas Thomas THOMAS|judas Judas_Iscariot JUDAS_I|stephen Stephen STEPHEN|paul Paul SAUL_T PAUL PAUL_OLD|barnabas Barnabas BARNABAS'''
PE=[(a[0],a[1].replace('_',' '),a[2:]) for a in (x.split() for x in PEOPLE.split('|'))]
K2={}
for i,(pid,_,ks) in enumerate(PE):
    for k in ks: K2.setdefault(k,i)
JN=[i for i,x in enumerate(PE) if x[0]=='josephn'][0]
def who(k,u): return JN if k=='JOSEPH' and u.startswith('s08') else K2.get(k)
FN={'daniel':['DAN'],'jeremiah':['JEREM','JPO','JCO','PJ','PHJ'],'ezekiel':['EZEK'],'elijah':['ELIJAH'],'elisha':['ELISHA']}
SKIP=re.compile(r'^(exactly|no |only |everything|medium|wide|very wide|close view\.?$|painted as|landscape|the other hand|both hands)',re.I)
ADJ=set('bare stately round wide broad long short great high low tall small big plain simple strong thick thin old young dark light pale deep heavy narrow steep dense rough smooth white black brown grey red blue green golden dry wet rich poor open empty quiet calm soft clear bright whitewashed wise huge vast large curly curled slim lean sturdy square stone wooden dusty rocky stony bald bearded stout solemn gentle tawny full close'.split())
def desc(s,e):
    p=s['prompt']; C=e['characters']; B=e.get('blocks',{})
    def tok(m):
        k=m[1]
        if k in C: return C[k]['name']
        b=B.get(k,'')
        if not b or SKIP.match(b) or re.match(r'(exactly|no|only|not|nobody|nothing|every|all|the (picture|light|background))\b',b,re.I): return ''
        h=re.split(r'[;.:(]',b)[0].strip()
        if len(h.split())<=16: return h
        c=h.split(', '); o=c[0]; i=1
        while i<len(c) and (o.split()[-1].lower() in ADJ or len(o.split())<2): o+=', '+c[i]; i+=1
        o=re.sub(r' with (a|an|the)?\s*[\w-]*$','',o)
        return o if len(o.split())<=20 else ''
    p=re.sub(r'\},\s+(?!(?:as|his|is|its|less|perhaps|always|besides)\b)([a-z]+(?:s|es)\b)',r'} \1',p)
    p=re.sub(r'\{([A-Z0-9_]+)\}',tok,p)
    m=re.match(r'^(.{8,240}?):\s+(.*)$',p,re.S)
    if m and s.get('verses') and not re.match(r'(close|wide|medium|very|seen|night|morning|evening|painted|on|at|in|under|inside)\b',m[1],re.I): p=m[2]
    p=re.sub(r'^\s*(Painted as [^:]*:)\s*','',p); out=''
    for q in re.split(r'(?<=[.!?])\s+',p):
        q=q.strip(' ,;:')
        if len(q.split())<4 or SKIP.match(q) or q.rstrip('.').split()[-1].lower() in ADJ-{'white','old','bright','calm','clear','open','empty','full','bare','close','wide','low','high'}: continue
        out=(out+' '+q).strip()
        if len(out)>110: break
    out=re.sub(r'\s+',' ',out).replace(' ,',',').replace(' .','.').replace(',.','.').replace(',,',',').replace(': .','.')
    if len(out)>230: out=out[:226].rsplit(' ',1)[0]+'…'
    out=re.sub(r',? from (the|his|her) (character )?sheets?','',out); out=re.sub(r'\s*\([^)]*\.py\)','',out); out=re.sub(r',? (with|and)?\s*(no|without( a| any)?) halo\w*','',out)
    return out[:1].upper()+out[1:] if out else ''
SC=pickle.load(open('/home/claude/app/work/scenes.pkl','rb')) if os.path.exists('/home/claude/app/work/scenes.pkl') else {}
BL={'story-26-exile-and-return':[('s07e02c',['s07e02d','s07e02e','s07e03a','s07e03b','s07e03c','s07e03d','s07e03e','s07e03f','s07e03g','s07e03h','s07e04a','s07e04b','s07e04c','s07e04d'])],'companion-06-psalms-and-proverbs':[(None,['s05e06f'])],'companion-11-letters':[(None,['s09e01f','s09e03e','s09e03f','s09e04e','s09e04f','s09e04g','s09e05a','s09e05b','s09e05c','s09e05d','s09e05e','s09e05f'])]}
kf={}; gt=0; parts=[]; thr=[[] for _ in PE]; first={}; tags=collections.Counter(); beatat={}; secs=0; words=0; sz=0; os.makedirs(O+'b',exist_ok=True); nb=0
for pi,p in enumerate(P):
    dn=json.load(open(f"compile/done/{p['id']}.json")); lines=[l for l in dn['description'].split('\n') if re.match(r'^\d+:\d\d',l)][1:]
    tit=[re.sub(r'^[\d:]+ ','',l) for l in lines]; U=[]; D=[]; assert len(tit)==len(p['units']),(p['id'],len(tit),len(p['units']))
    bl={a or p['units'][-1]:b for a,b in BL.get(p['id'],[])}
    for ui,u in enumerate(p['units']):
        e=json.load(open(f'episodes/{u}/episode.json')); t=json.load(open(f'episodes/{u}/narr/timeline.json')); N,fi=TI[u]; st={s['id']:s for s in e['stills']}; ru={r['id']:r for r in e.get('reuse',[])}
        m=re.match(r'^(.*?) \((.*)\)$',tit[ui]); name,ref=(m[1],m[2]) if m else (tit[ui],'')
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
            tl[k]=[d,'TID'.find(tg) if tg in 'TID' else 1,w]; tags[tl[k][1]]+=1
            for x in w: thr[x].append(gt+k)
            if s:
                for x in q: kf.setdefault(x,gt+k)
        sh=[[round(x['t0'],2),round(x['t1'],2),fi[x['art']]] for x in e['shots'] if x['art']!='END']; bs=[]
        for b,x in zip(e['beats'],t['beats']):
            r=b['ref']; v=r['v']; txt=[[s['text'],round(y['start'],2),round(y['end'],2)] for s,y in zip(b['segs'],x['segs'])]
            rf=f"{BK[r['book']]} {r['ch']}:{v[0]}"+(f'-{v[1]}' if v[1]!=v[0] else ''); bs.append([rf,txt]); words+=sum(len(s['text'].split()) for s in b['segs'])
            k=next((y[2] for y in sh if y[1]>x['start']+.2),0); beatat.setdefault((r['book'],r['ch'],v[0]),(gt+k,rf,' '.join(s['text'] for s in b['segs'])))
        D.append(dict(shots=sh,beats=bs,tiles=tl)); U.append([u,name,ref,N,round(sh[-1][1])]); first[u]=gt; gt+=N; secs+=sh[-1][1]
        for bu in bl.get(u,[]):
            s=SP[bu]; vs=[]
            for q in s['passages']:
                m=re.match(r'^(\w{3}) (\d+)(?:-(\d+))?$',q)
                for ch in range(int(m[2]),int(m[3] or m[2])+1):
                    v=1
                    while True:
                        try: tx=bsb.verses(m[1],ch,v,v)
                        except Exception: tx=None
                        if not tx: break
                        vs.append([f'{BK[m[1]]} {ch}:{v}',re.sub(r'\s+',' ',tx).strip()]); v+=1
            assert len(vs)>=s['verses']-3,(bu,len(vs),s['verses']); json.dump(vs,open(O+f'b/{bu}.json','w'),ensure_ascii=False,separators=(',',':')); n=max(24,min(110,s['verses']//3)); U.append([bu,pas(s['passages']),'',n,-1]); gt+=n; nb+=len(vs)
    json.dump(D,open(O+f'd/{pi}.json','w'),ensure_ascii=False,separators=(',',':')); parts.append(dict(id=p['id'],cut=p['cut'],n=p['n'],title=p['title'],passage=p['passage'],secs=round(dn['seconds']),units=U))
print('tiles',gt,'painted',sum(TI[u][0] for p in P for u in p['units']),'secs',secs/3600,'words',words,'tags',tags,'blank verses',nb)
def enc(a): a=sorted(set(a)); return [a[0]]+[y-x for x,y in zip(a,a[1:])] if a else []
# portraits
fc=cv2.CascadeClassifier('/home/claude/app/work/cv/face.xml'); por=[]; pl=[]
refp={}
for p in P:
    for u in p['units']:
        for k,c in json.load(open(f'episodes/{u}/episode.json'))['characters'].items():
            if c.get('ref'): refp.setdefault((k,'s08' if u.startswith('s08') else ''),c['ref']); refp.setdefault((k,'any'),c['ref'])
for i,(pid,nm,ks) in enumerate(PE):
    stg=[]; seen=set()
    for k in sorted(ks,key=lambda k:kf.get(k,1e9)):
        r=refp.get((k,'s08')) if pid=='josephn' else refp.get((k,'')) or refp.get((k,'any'))
        if not r or r in seen or not os.path.exists(r): continue
        seen.add(r); im=cv2.imread(r); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); h,w=g.shape; f=fc.detectMultiScale(g,1.08,6,minSize=(h//9,h//9))
        if len(f): x,y,a,b=max(f,key=lambda q:q[2]); cx,cy,s=x+a/2,y+b*.47,a*1.75
        else: cx,cy,s=w*.72,h*.36,h*.6
        s=min(s,h,w); x0=int(max(0,min(w-s,cx-s/2))); y0=int(max(0,min(h-s,cy-s/2))); c=cv2.resize(im[y0:y0+int(s),x0:x0+int(s)],(160,160),interpolation=cv2.INTER_AREA); stg.append(len(por)); por.append(c); print(pid,k,len(f),end=' | ')
    pl.append(dict(id=pid,name=nm,faces=stg,t=enc(thr[i])))
C=12; S=Image.new('RGB',(C*160,-(-len(por)//C)*160))
for k,c in enumerate(por): S.paste(Image.fromarray(c[:,:,::-1]),((k%C)*160,(k//C)*160))
S.save(O+'faces.webp',quality=78,method=5)
pickle.dump((beatat,first,parts,pl,dict(tags),words,secs),open('/home/claude/app/work/b2.pkl','wb'))
print('\n',[(x['name'],len(x['t']),len(x['faces'])) for x in pl]); print(os.path.getsize(O+'faces.webp'))
