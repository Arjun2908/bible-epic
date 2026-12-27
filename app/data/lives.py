"""Where each person's life happened: web/lives.json, from the packed data and land.json. usage: lives.py DATA_DIR [--check] [--show]. Owner: agent land-map.
A person counts as being at a place only when ALL of this is true (the truth rule):
1. The scene there is `named` or `setting` in land.json. Never `vision`, never `none`.
2. At least 2 different paintings that belong mostly to that scene show the person, not counting imagined ones.
3. The person is really in the scene, not only spoken of: either they stand in a fifth of its paintings or more and its verses name them;
   or in half or more and the episode names them; or its verses name them and they stand in 3 or more of its paintings, and in 6 or more at that place.
4. The scene begins before the verse of their death (or of the ascension): Stephen's speech and Paul's sermon show Abraham, Moses and David, but those men were not there.
5. It is not in NOT: scenes that pass 1 to 4, but where the Bible text puts the person elsewhere. Each has its reason. ALSO adds the few that the rule misses. Both lists were read by hand against the text.
Who fails this everywhere gets no places at all."""
import json,re,sys,os
NAME={'abraham':'Abra(?:ha)?m','sarah':'Sara[ih]','eve':'Eve|woman|wife','jacob':'Jacob|Israel','saul':'Saul|the king','josephn':'Joseph|[Pp]arents','mary':'Mary|[Mm]other','john':'John|sons of Zebedee|disciple whom|other disciple','johnb':'John','paul':'Paul|Saul','peter':'Peter|Simon|Cephas','judas':'Judas','magdalene':'Mary','david':'David|the king','solomon':'Solomon|the king'} # how the verses name them, where it is more than the name itself
END={'adam':'Genesis 5:5','eve':'Genesis 5:5','noah':'Genesis 9:29','sarah':'Genesis 23:2','abraham':'Genesis 25:8','rachel':'Genesis 35:19','isaac':'Genesis 35:29','jacob':'Genesis 49:33','joseph':'Genesis 50:26','miriam':'Numbers 20:1','aaron':'Numbers 20:28','moses':'Deuteronomy 34:5','joshua':'Joshua 24:29','gideon':'Judges 8:32','samson':'Judges 16:30','samuel':'1 Samuel 25:1','jonathan':'1 Samuel 31:2','saul':'1 Samuel 31:4','david':'1 Kings 2:10','solomon':'1 Kings 11:43','elijah':'2 Kings 2:11','elisha':'2 Kings 13:20','judas':'Matthew 27:5','jesus':'Acts 1:9','stephen':'Acts 7:60'} # the verse of their death; the ascension for Jesus; Elijah is taken up; Eve’s death is not told, so Adam’s stands for it
NOT={ # (person, episode, the scene's verse, its place): why not
 ('aaron','s03e01b','Exodus 3:1','Mount Sinai (Horeb)'):'Exodus 4:14: God speaks of Aaron, who is still on his way',
 ('joshua','s04e01b','Joshua 7:2','Ai'):'Joshua sent men from Jericho to Ai',
 ('joshua','s04e01b','Joshua 9:17','Gibeon'):'the text does not say where Joshua spoke',
 ('samuel','s05e01d','1 Samuel 11:1','Jabesh-gilead'):'the text does not say that Samuel was at Jabesh',
 ('saul','s05e01f','1 Samuel 15:34','Ramah (Samuel’s home)'):'Samuel went to Ramah, but Saul to Gibeah',
 ('saul','s05e02a','1 Samuel 15:34','Ramah (Samuel’s home)'):'Samuel mourns for Saul, who is not there',
 ('david','s05e02d','1 Samuel 22:6','Gibeah'):'Saul at Gibeah speaks of David',
 ('david','s05e02e','1 Samuel 25:2','Carmel in Judah'):'David sent ten men; Abigail came to meet him on the way',
 ('david','s05e02e','1 Samuel 25:40','Carmel in Judah'):'David’s servants went to Carmel',
 ('david','s05e03b','2 Samuel 2:8','Mahanaim'):'David was at Hebron; Abner sent him messengers',
 ('david','s05e04e','2 Samuel 21:14','Zela'):'the bones were buried there at the king’s command',
 ('david','s05e04f','2 Samuel 23:13','Adullam'):'told back in time: it belongs to 1 Samuel 22',
 ('david','s05e04f','2 Samuel 23:16','Bethlehem'):'the three men went to Bethlehem; David stayed in the stronghold',
 ('elijah','s06e02a','2 Kings 1:2','Samaria'):'Elijah met the messengers on the road'}
ALSO={ # (person, episode, the second at which the scene begins): (their painting in it, why). Seen in the painting, but too few paintings, or not listed as that person
 ('jesus','s08e01c',20.71):(12,'Luke 2:7. The child is in the painting, but its list names only the parents'),
 ('jesus','s08e01c',161.97):(41,'Luke 2:22. The same'),
 ('jesus','s08e01d',122.82):(31,'Matthew 2:14. The same'),
 ('jesus','s08e01d',189.27):(47,'Matthew 2:23. The same'),
 ('elijah','s06e02a',118.18):(18,'2 Kings 1:15: Elijah went down with him to the king'),
 ('john','s10e01a',87.38):(11,'Revelation 1:9: I, John, was on the island of Patmos')}
def load(D,W):
    X=json.load(open(D+'/index.json')); L=json.load(open(W+'/land.json')); U=[]; g=0
    for pi,p in enumerate(X['parts']):
        for a in p['u']:
            u={'i':len(U),'id':a[0],'p':pi,'g':g}; g+=a[3]; U.append(u)
            if a[4]>=0:
                with open(f'{D}/p/{pi}.webp','rb') as f: f.seek(a[5]); u['d']=json.loads(f.read(a[6]))
    return X,L,U
def lives(D,W,why=None):
    X,L,U=load(D,W); by={}; O={}
    for s in L['scenes']: by.setdefault(s['unit'],[]).append(s)
    def when(ref):
        b,v=ref.rsplit(':',1)
        for u in U:
            for B in u['d']['beats'] if 'd' in u else []:
                m=re.match(r'(.*):(\d+)(?:[-–](\d+))?$',B[0])
                if m and m[1]==b and int(m[2])<=int(v)<=int(m[3] or m[2]): return u['id'],B[1][0][1]
        raise SystemExit('lives.py: no verse '+ref)
    for i,p in enumerate(X['people']):
        me=re.compile(r'\b(?:%s)\b'%NAME.get(p['id'],p['name'])); end=when(END[p['id']]) if p['id'] in END else ('~',0); R=[]; sums={}
        for u in U:
            if 'd' not in u: continue
            d=u['d']; lines=[l for b in d['beats'] for l in b[1]]; said=any(me.search(l[0]) for l in lines)
            for s in sorted(by.get(u['id'],[]),key=lambda s:s['t0']):
                if s['why'] not in('named','setting'): continue
                inside=lambda a,z: min(z,s['t1'])-max(a,s['t0'])>.5*(z-a)
                a_=ALSO.get((p['id'],u['id'],s['t0'])); K={q[2] for q in d['shots'] if inside(q[0],q[1])}; M=sorted(k for k in K if i in d['tiles'][k][2] and d['tiles'][k][1]!=2)
                if a_: M=[a_[0]]
                if not M: continue
                r={'u':u,'s':s,'M':M,'n':len(M),'of':len(K),'named':any(me.search(l[0]) for l in lines if inside(l[1],l[2])),'said':said,'also':a_ and a_[1],'late':(u['id'],s['t0'])>=end,'not':NOT.get((p['id'],u['id'],s['ref'],L['places'][s['place']]['name']))}; R.append(r)
                if r['named'] and r['n']>=3 and not r['late'] and not r['not']: sums[s['place']]=sums.get(s['place'],0)+r['n']
        ok=[]
        for r in R:
            n,f=r['n'],r['n']/r['of']; r['ok']=bool(r['also']) or n>=2 and not r['late'] and not r['not'] and (f>=.2 and r['named'] or f>=.5 and r['said'] or n>=3 and r['named'] and sums.get(r['s']['place'],0)>=6)
            if why is not None: why.append((p['name'],L['places'][r['s']['place']]['name'],r))
            if r['ok']: ok.append([r['u']['id'],r['s']['t0'],r['M'][0]])
        if ok: O[p['id']]=ok
    return {'rule':'See data/lives.py. For each person: [episode, start of the scene in land.json, their first painting in it]','people':O}
if __name__=='__main__':
    D=sys.argv[1].rstrip('/'); W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','web'); why=[]; o=lives(D,W,why)
    if '--show' in sys.argv:
        last=None
        for n,pl,r in why:
            if n!=last: print('##',n); last=n
            print(' ','YES' if r['ok'] else 'no ',pl,'|',r['u']['id'],r['s']['why'][0],r['s']['ref'],f"{r['n']}/{r['of']}",'named' if r['named'] else '','after' if r['late'] else '',r['not'] or '',r['also'] or '')
    t=json.dumps(o,ensure_ascii=False,separators=(',',':')); f=W+'/lives.json'
    if '--check' in sys.argv: sys.exit(0 if json.load(open(f))==o else 'web/lives.json is out of date: run data/lives.py')
    open(f,'w').write(t+'\n'); print(len(o['people']),'people,',sum(map(len,o['people'].values())),'scenes,',len(t),'bytes')
