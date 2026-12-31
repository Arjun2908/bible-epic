"""Build web/land.json: where every scene happens, how sure we can be, and the verse that proves it.
usage: land_build.py REPO GEO_DIR BSB_JSON     (GEO_DIR holds OpenBible.info's data/ancient.jsonl and modern.jsonl, CC BY 4.0)

The judgements are written by hand in data/land/*.txt, episode by episode:
  @unit                       an episode; every episode of compile/parts.json must be there
  START PLACE < REF ! # note  a scene from the first passage that holds START to the next scene (or to the end card)
START and REF are "2SA 5:6", or "5:6" in the same book as the line before (an episode begins in the book of its first passage); START@2 is the second passage that holds that verse. Without "< REF" the proof is START.
PLACE is the dataset's name with its number (Bethel 1), "-" where the text gives no place, "~" for a vision. Both have no place on the map.
"why" is worked out, not typed: "named" when REF lies inside the scene and names the place, else "setting".
"!" says a person has read REF and it does set the scene there, though in other words ("the mountain of God"). "?" is the same for a carried setting.
places.txt holds the names shown and how sure we are; journeys.txt the journeys. Every rule that is broken stops the build."""
import json,sys,os,re,glob,collections
R,G,BS=sys.argv[1:4]; R=R.rstrip('/')+'/'; D=R+'app/data/land/'; bad=[]
def no(m): bad.append(m)
BSB=json.load(open(BS)); P=json.load(open(R+'compile/parts.json')); UNITS=[u for p in P for u in p['units']]
M={}; A={}; NM={}
for l in open(G+'/data/modern.jsonl'): m=json.loads(l); M[m['id']]=m
for l in open(G+'/data/ancient.jsonl'): a=json.loads(l); A[a['id']]=a; NM[a['friendly_id']]=a['id']
names=collections.defaultdict(set)
for i,a in A.items():
    for v in a.get('verses',()): names[v['usx']].add(i)
def text(r): b,c,v=r; return BSB.get(b,{}).get(str(c),{}).get(str(v))
def say(r): return f'{r[0]} {r[1]}:{r[2]}'
FULL=dict(GEN='Genesis',EXO='Exodus',LEV='Leviticus',NUM='Numbers',DEU='Deuteronomy',JOS='Joshua',JDG='Judges',RUT='Ruth',EZR='Ezra',NEH='Nehemiah',EST='Esther',JOB='Job',PSA='Psalm',PRO='Proverbs',ISA='Isaiah',JER='Jeremiah',LAM='Lamentations',EZK='Ezekiel',DAN='Daniel',HOS='Hosea',JOL='Joel',AMO='Amos',OBA='Obadiah',JON='Jonah',MIC='Micah',NAM='Nahum',HAB='Habakkuk',ZEP='Zephaniah',MAL='Malachi',MAT='Matthew',MRK='Mark',LUK='Luke',JHN='John',ACT='Acts',ROM='Romans',EPH='Ephesians',PHP='Philippians',HEB='Hebrews',JAS='James',REV='Revelation')
FULL.update({'1SA':'1 Samuel','2SA':'2 Samuel','1KI':'1 Kings','2KI':'2 Kings','1CH':'1 Chronicles','2CH':'2 Chronicles','1CO':'1 Corinthians','1TH':'1 Thessalonians','1PE':'1 Peter','1JN':'1 John'})
for k,v in dict(HAG='Haggai',ZEC='Zechariah',MAL='Malachi',ECC='Ecclesiastes',SNG='Song of Songs',ROM='Romans',GAL='Galatians',EPH='Ephesians',PHP='Philippians',COL='Colossians',PHM='Philemon',TIT='Titus',HEB='Hebrews',JAS='James',JUD='Jude').items(): FULL.setdefault(k,v)
FULL.update({'2CO':'2 Corinthians','2TH':'2 Thessalonians','1TI':'1 Timothy','2TI':'2 Timothy','2PE':'2 Peter','2JN':'2 John','3JN':'3 John'})
def pretty(r): return f'{FULL[r[0]]} {r[1]}:{r[2]}'
# --- places
PL={}
for l in open(D+'places.txt'):
    l=l.split('#')[0].strip()
    if not l: continue
    k,show,sure,alias,extra=([x.strip() for x in l.split('|')]+['']*5)[:5]; at=re.search(r'\bat (.+)',extra)
    if k not in NM: no(f'places.txt: {k} is not in the dataset'); continue
    a=A[NM[k]]; s=sorted((a.get('modern_associations') or {}).items(),key=lambda x:-x[1]['score']); s=[(m,x) for m,x in s if M.get(m,{}).get('lonlat')]
    if not s: no(f'places.txt: {k} has no position in the dataset'); continue
    if at:
        s2=[x for x in s if x[1]['name']==at[1].strip()]; s=s2 or s; s2 or no(f'places.txt: {k}: the dataset has no {at[1]}')
    lo,la=map(float,M[s[0][0]]['lonlat'].split(',')); lead=s[0][1]['score']
    if sure not in ('sure','likely','disputed','unknown'): no(f'places.txt: {k}: sure is {sure!r}')
    if sure=='sure' and lead<500: no(f'places.txt: {k} is called sure, but its best score is {lead}')
    PL[k]=dict(id=NM[k],name=show or re.sub(r' \d$','',k),lon=round(lo,4),lat=round(la,4),sure=sure,alias=[x.strip() for x in alias.split(';') if x.strip()],area='area' in extra)
sh=collections.Counter(p['name'] for p in PL.values())
for n,c in sh.items():
    if c>1: no(f'places.txt: {c} places are shown as {n}')
    if re.search(r' \d$',n): no(f'places.txt: {n} still has its number')
def named(k,r):
    t=text(r) or ''; p=PL[k]; return p['id'] in names[say(r)] or any(re.search(r'(?i)\b'+re.escape(w)+r'\b',t) for w in [re.sub(r' \d$','',k)]+p['alias'])
# --- the judgements
TWINS={('Jericho 1','Jericho 2'),('Syria 1','Syria 2'),('Moab 2','Moab 1'),('Samaria 2','Samaria 1')} # one place under two records, or a part of the other: read and agreed
SRC={}; unit=None; book=None
for f in sorted(glob.glob(D+'[0-9]_*.txt')):
    for n,l in enumerate(open(f),1):
        l=l.split('#')[0].rstrip()
        if not l: continue
        at=f'{os.path.basename(f)}:{n}'
        if l[0]=='@':
            unit=l[1:].strip(); (unit in SRC) and no(f'{at}: {unit} twice'); SRC[unit]=[]
            if unit in UNITS: book=json.load(open(R+f'episodes/{unit}/episode.json'))['beats'][0]['ref']['book']
            continue
        m=re.match(r'^(?:([1-3A-Z]{3}) )?(\d+):(\d+)(?:@(\d))? (.+?)(?: < (?:([1-3A-Z]{3}) )?(\d+):(\d+))?( [!?])?\s*$',l)
        if not m: no(f'{at}: cannot read {l!r}'); continue
        book=m[1] or book; r=(book,int(m[2]),int(m[3])); q=(m[6] or book,int(m[7]),int(m[8])) if m[7] else r
        SRC[unit].append((at,r,int(m[4] or 1),m[5].strip(),q,(m[9] or '').strip()))
for u in UNITS:
    if u not in SRC: no(f'{u}: no judgement')
for u in SRC:
    if u not in UNITS: no(f'{u}: not an episode of the films')
S=[]; why=collections.Counter(); used=set()
for u in UNITS:
    if u not in SRC: continue
    E=json.load(open(R+f'episodes/{u}/episode.json')); T={b['id']:b for b in json.load(open(R+f'episodes/{u}/narr/timeline.json'))['beats']}; B=E['beats']
    end=next(s['t0'] for s in E['shots'] if s['art']=='END'); starts=[]
    for at,r,nth,k,q,force in SRC[u]:
        hit=[i for i,b in enumerate(B) if (b['ref']['book'],b['ref']['ch'])==r[:2] and b['ref']['v'][0]<=r[2]<=b['ref']['v'][1]]
        if len(hit)<nth: no(f'{at} {u}: {say(r)} is not a passage of this episode'); continue
        i=hit[nth-1]
        if starts and i<=starts[-1][0]: no(f'{at} {u}: {say(r)} does not come after the scene before it'); continue
        starts.append((i,at,r,k,q,force))
    if starts and starts[0][0]!=0: no(f'{u}: the first scene starts at {say(starts[0][2])}, not at the first passage')
    for j,(i,at,r,k,q,force) in enumerate(starts):
        z=starts[j+1][0] if j+1<len(starts) else len(B); t0=0 if i==0 else T[B[i]['id']]['start']; t1=T[B[z]['id']]['start'] if z<len(B) else end
        if not t0<t1: no(f'{at} {u}: times {t0} to {t1}')
        if text(q) is None: no(f'{at} {u}: {say(q)} is not a verse'); continue
        span=[(b['ref']['ch'],v) for b in B[i:z] if b['ref']['book']==q[0] for v in b['ref']['v']]; inside=bool(span) and min(span)<=q[1:]<=max(span)
        if k in '-~': w='vision' if k=='~' else 'none'; p=None
        else:
            if k not in PL: no(f'{at} {u}: {k} is not in places.txt'); continue
            ok=named(k,q); used.add(k); p=PL[k]['id']; w='named' if force=='!' or (inside and ok and not force) else 'setting'
            twin=[A[i]['friendly_id'] for i in names[say(q)] if i!=p and re.sub(r' \d$','',A[i]['friendly_id'])==re.sub(r' \d$','',k)]
            if twin and p not in names[say(q)] and (k,twin[0]) not in TWINS: no(f'{at} {u}: the dataset reads {say(q)} as {twin[0]}, not {k}')
            if not ok and not force: no(f'{at} {u}: {say(q)} does not name {k}: {text(q)[:150]}')
            # the proof may stand a little after the scene's start, never in another passage far ahead
            if q[0]==r[0] and q[1:]>(max(span) if span else r[1:]) and q[1]-r[1]>1: no(f'{at} {u}: the proof {say(q)} comes long after {say(r)}')
        why[w]+=1; S.append(dict(unit=u,t0=round(t0,2),t1=round(t1,2),place=p,why=w,ref=pretty(q))); S[-1]['_']=(at,r,(B[i]['ref'],B[z-1]['ref']),k,q)
# --- journeys: "@id | name | sure", then stops "unit START"
J=[]; at0={(s['unit'],s['_'][1],s['_'][3]):s for s in S}
for l in open(D+'journeys.txt') if os.path.exists(D+'journeys.txt') else ():
    l=l.split('#')[0].strip()
    if not l: continue
    if l[0]=='@': i,n,su=[x.strip() for x in l[1:].split('|')]; J.append(dict(id=i,name=n,sure=su,stops=[])); continue
    m=re.match(r'^(\S+) (\w{3}) (\d+):(\d+)(?: = (.+?))?(?: < (\d+):(\d+))?( !)?$',l)
    if not m: no(f'journeys.txt: cannot read {l!r}'); continue
    u,r=m[1],(m[2],int(m[3]),int(m[4])); q=(m[2],int(m[6]),int(m[7])) if m[6] else r
    if m[5]:
        k=m[5]; E=json.load(open(R+f'episodes/{u}/episode.json'))['beats']; T={b['id']:b['start'] for b in json.load(open(R+f'episodes/{u}/narr/timeline.json'))['beats']}
        i=next((i for i,b in enumerate(E) if (b['ref']['book'],b['ref']['ch'])==r[:2] and b['ref']['v'][0]<=r[2]<=b['ref']['v'][1]),None)
        if i is None or k not in PL: no(f'journeys.txt: {l}: no such passage or place'); continue
        if not named(k,q): no(f'journeys.txt: {l}: {say(q)} does not name it')
        used.add(k); J[-1]['stops'].append(dict(place=PL[k]['id'],unit=u,t0=round(T[E[i]['id']],2) if i else 0,ref=pretty(q))); continue
    hit=[s for s in S if s['unit']==u and s['_'][1]==r and s['place']]
    if not hit: no(f'journeys.txt: {l}: no placed scene starts there'); continue
    s=hit[0]
    if m[6] and not m[8] and not named(s['_'][3],q): no(f'journeys.txt: {l}: {say(q)} does not name it')
    J[-1]['stops'].append(dict(place=s['place'],unit=u,t0=s['t0'],ref=pretty(q) if m[6] else s['ref']))
for j in J:
    for x,y in zip(j['stops'],j['stops'][1:]):
        if x['place']==y['place']: no(f"journeys.txt: {j['id']}: the same stop twice at {y['ref']}")
        if (UNITS.index(x['unit']),x['t0'])>(UNITS.index(y['unit']),y['t0']): no(f"journeys.txt: {j['id']}: {y['ref']} is out of order")
for k in PL:
    if k not in used: no(f'places.txt: {k} is not used by a scene or a journey')
if bad: print('\n'.join('BAD '+b for b in bad)); sys.exit(1)
out=dict(source='OpenBible.info Bible Geocoding Data, CC BY 4.0 (openbible.info/geo); some positions from OpenStreetMap, ODbL. Scene judgements: Emmaus.',
    places={PL[k]['id']:{x:PL[k][x] for x in ('name','lon','lat','sure')}|({'area':True} if PL[k]['area'] else {}) for k in PL},scenes=[{k:v for k,v in s.items() if k!='_'} for s in S],journeys=J)
with open(R+'app/web/land.json','w') as f:
    f.write('{"source":'+json.dumps(out['source'],ensure_ascii=False)+',\n"places":{\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,ensure_ascii=False,separators=(',',':')) for k,v in out['places'].items())+'},\n"scenes":[\n'+',\n'.join(json.dumps(s,ensure_ascii=False,separators=(',',':')) for s in out['scenes'])+'],\n"journeys":[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in J)+']}\n')
print(len(S),'scenes in',len({s['unit'] for s in S}),'episodes;',dict(why),'; places',len(PL),dict(collections.Counter(p['sure'] for p in PL.values())),'; scenes by certainty',dict(collections.Counter(PL[s['_'][3]]['sure'] for s in S if s['place'])),'; journeys',{j['id']:len(j['stops']) for j in J})
