"""Draft place data: which Bible places does each spoken passage name, by verse (OpenBible.info geocoding data, CC BY 4.0). No guess is made here. usage: draft.py GEO_DIR OUT_DIR"""
import json,sys,collections,re,os
G,OUT=sys.argv[1:3]; R=(os.environ.get('EPIC') or os.path.dirname(os.path.abspath(__file__))+'/../..').rstrip('/')+'/'
M={json.loads(l)['id']:json.loads(l) for l in open(G+'/data/modern.jsonl')}; PL={}; V=collections.defaultdict(set); nogeo=[]
for l in open(G+'/data/ancient.jsonl'):
    a=json.loads(l); s=a.get('modern_associations') or {}; best=sorted(s.items(),key=lambda x:-x[1]['score']); c=[]
    for m,x in best[:3]:
        ll=M.get(m,{}).get('lonlat')
        if ll: lo,la=map(float,ll.split(',')); c.append([round(lo,4),round(la,4),x['score'],x['name']])
    if not c: nogeo.append(a['friendly_id'])
    PL[a['id']]=dict(name=a['friendly_id'],types=a.get('types'),at=c)
    for v in a.get('verses',()): V[v['usx']].add(a['id'])
P=json.load(open(R+'compile/parts.json')); B=[]; st=collections.Counter(); use=collections.Counter(); un={}
for pi,p in enumerate(P):
    for u in p['units']:
        e=json.load(open(R+f'episodes/{u}/episode.json')); hit=0; rows=[]
        for b in e['beats']:
            r=b['ref']; ids=sorted({i for v in range(r['v'][0],r['v'][1]+1) for i in V.get(f"{r['book']} {r['ch']}:{v}",())}); ids=[i for i in ids if PL[i]['at']]
            rows.append([b['id'],ids]); hit+=bool(ids); st['beats']+=1; st['named']+=bool(ids)
            for i in ids: use[i]+=1
        un[u]=(p['cut'],hit,len(rows)); B.append(dict(unit=u,beats=rows))
used={i:PL[i] for i in use}
json.dump(dict(source='OpenBible.info Bible Geocoding Data, CC BY 4.0; coordinates partly OpenStreetMap, ODbL',places=used,units=B),open(OUT+'/places.draft.json','w'),ensure_ascii=False,separators=(',',':'))
print(dict(st),'places used',len(used),'confident (top score>=500)',sum(1 for x in used.values() if x['at'][0][2]>=500))
for c in ('story','companion'): q=[v for v in un.values() if v[0]==c]; print(c,'units',len(q),'with a named place',sum(1 for v in q if v[1]),'with 5+',sum(1 for v in q if v[1]>=5),'none:',[k for k,v in un.items() if v[0]==c and not v[1]])
print([(PL[i]['name'],n,PL[i]['at'][0][:3]) for i,n in use.most_common(28)])
inb=[x for x in used.values() if 34<=x['at'][0][0]<=37 and 29<=x['at'][0][1]<=34]; print('inside the Holy Land map',len(inb))
