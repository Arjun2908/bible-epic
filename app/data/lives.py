"""Where each person's life happened: web/lives.json, from the packed data and land.json. usage: lives.py DATA_DIR [--check] [--show]. Owner: agent land-map.
A person counts as being at a place only when ALL of this is true (the truth rule):
1. The scene there is `named` or `setting` in land.json. Never `vision`, never `none`.
2. Paintings that belong mostly to that scene show the person, not counting imagined ones: 2 or more, or 1 where the place is already sure for them.
3. The person is really in the scene, not only spoken of. Either they stand in a fifth of its paintings or more and its verses name them;
   or in half or more and the episode names them; or its verses name them and they stand in 3 or more of its paintings, and in 6 or more at that place;
   or its verses name them and one of the ways above has already made the place sure for them.
4. The scene begins before the verse of their death (or of the ascension): Stephen's speech and Paul's sermon show Abraham, Moses and David, but those men were not there.
5. It is not in NOT: scenes that pass 1 to 4, but where the Bible text puts the person elsewhere.
ALSO adds by hand what the rule misses: the text puts them there and a painting shows them, but only one or two do. Each line has its verse. Where no painting shows them, the place is left out.
Every row opens on the first painting of the scene that shows the person, with the verse spoken while it is seen.
Who fails this everywhere gets no places at all."""
import json,re,sys,os
NAME={'abraham':'Abra(?:ha)?m','sarah':'Sara[ih]','eve':'Eve|woman|wife','jacob':'Jacob|Israel','saul':'Saul|the king','josephn':'Joseph|[Pp]arents','mary':'Mary|[Mm]other','john':'John|sons of Zebedee|disciple whom|other disciple','johnb':'John','paul':'Paul|Saul','peter':'Peter|Simon|Cephas','judas':'Judas','magdalene':'Mary','david':'David|the king','solomon':'Solomon|the king','ezra':'Ezra|I|me','nehemiah':'Nehemiah|I|me','esther':'Esther|the queen|Hadassah'} # Ezra and Nehemiah tell much of it themselves; how the verses name them, where it is more than the name itself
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
NOT.update({
 ('joshua','s04e01a','Joshua 2:1','Jericho'):'Joshua sent the two spies from Shittim',
 ('jonathan','s05e01e','1 Samuel 13:2','Michmash'):'Saul was at Michmash, Jonathan at Gibeah',
 ('saul','s05e01e','1 Samuel 13:3','Geba'):'Jonathan struck the outpost; the text does not say where Saul was',
 ('david','s05e02d','1 Samuel 23:19','Gibeah'):'the Ziphites came to Saul at Gibeah',
 ('david','s05e02e','1 Samuel 25:1','Ramah (Samuel’s home)'):'Samuel was buried at Ramah; David went down to the wilderness',
 ('david','s05e04a','2 Samuel 11:1','Rabbah'):'David stayed in Jerusalem',
 ('david','s05e04b','2 Samuel 15:9','Hebron'):'Absalom went to Hebron; David stayed in Jerusalem',
 ('david','s05e04e','2 Samuel 21:6','Gibeah'):'David handed the men over; the text does not take him to Gibeah',
 ('josephn','s08e02d','Luke 4:16','Nazareth'):'the crowd only names him',
 ('jesus','s08e06a','John 11:1','Bethany'):'He was still beyond the Jordan when the message came'})
ALSO={ # (person, episode, the second at which the scene begins): (their painting in it, or None for the first that lists them, why)
 ('jesus','s08e01c',20.71):(12,'Luke 2:7. The child is in the painting, but its list names only the parents'),
 ('jesus','s08e01c',161.97):(41,'Luke 2:22. The same'),
 ('jesus','s08e01d',122.82):(31,'Matthew 2:14. The same'),
 ('jesus','s08e01d',189.27):(47,'Matthew 2:23. The same'),
 ('john','s08e07e',52.18):(29,'John 19:26: the disciple whom Jesus loved stands beside His mother, seen from behind; the list does not name him'),
 ('john','s08e08a',0):(16,'John 20:2-8: the other disciple, whom Jesus loved, runs with Peter to the tomb. The same'),
 ('elijah','s06e02a',118.18):(18,'2 Kings 1:15: Elijah went down with him to the king'),
 ('john','s10e01a',87.38):(11,'Revelation 1:9: I, John, was on the island of Patmos')}
for who_,u_,t_,why_ in [ # the first painting of the scene that lists them
 ('abraham sarah','s02e01a',37.8,'Genesis 12:5: they came to the land of Canaan'),
 ('sarah','s02e01a',72.2,'Genesis 12:5 and 13:1: Sarai was with Abram on the way'),
 ('sarah','s02e01a',179.56,'Genesis 13:1: he and his wife went up into the Negev'),
 ('sarah','s02e02e',0,'Genesis 23:2: she died at Hebron'),
 ('hagar','s02e02c',170.35,'Genesis 21:21: Ishmael lived in Paran, and his mother found him a wife'),
 ('isaac','s02e03a',76.78,'Genesis 25:11: Isaac lived near Beer-lahai-roi'),
 ('isaac','s02e03a',141.65,'Genesis 25:11, 25:21: Isaac prays, still at home there'),
 ('isaac','s02e03a',458.98,'Genesis 26:20: he named the well Esek'),
 ('jacob','s02e03e',448.24,'Genesis 33:17: Jacob built a house at Succoth'),
 ('jacob','s02e05a',379.47,'Genesis 47:11: Joseph settled his father in the district of Rameses'),
 ('leah rachel joseph','s02e03e',0,'Genesis 32:21-22: they are in the camp that night'),
 ('leah rachel','s02e03e',196.18,'Genesis 32:22: his two wives crossed the Jabbok'),
 ('leah rachel joseph','s02e03e',294.45,'Genesis 33:1-7: they bow before Esau'),
 ('joseph','s02e03d',0,'Genesis 30:24-25: Joseph was born in Haran'),
 ('joseph','s02e03d',164.06,'Genesis 31:17, 31:55: Jacob’s children are with him, and Laban kisses them'),
 ('joseph','s02e05c',77.72,'Genesis 50:10: Joseph mourns seven days at the threshing floor of Atad'),
 ('joseph','s02e05c',103.51,'Genesis 50:13-14: Joseph buries his father at Machpelah'),
 ('moses','s03e01d',113.42,'Exodus 7:15, 7:20: Moses meets Pharaoh at the Nile'),
 ('moses','s03e02a',361.88,'Exodus 12:37: from Rameses to Succoth'),
 ('moses','s03e02b',0,'Exodus 13:3: Moses speaks to the people'),
 ('moses aaron','s03e02b',179.56,'Exodus 13:20: they camped at Etham'),
 ('moses','s03e02b',279.39,'Exodus 14:13: Moses calms the people by the sea'),
 ('moses','s03e02c',161.35,'Exodus 15:22: Moses led them into the Desert of Shur'),
 ('moses miriam','s03e02c',220.41,'Exodus 15:27: they camped at Elim'),
 ('moses','s03e05c',77.05,'Numbers 11:2: Moses prayed and the fire died down'),
 ('moses','s03e05g',165.36,'Numbers 33:3: they set out from Rameses'),
 ('moses','s03e03b',0,'Exodus 20:21: Moses in the thick darkness'),
 ('moses','s03e06b',0,'Deuteronomy 1:5: Moses goes on speaking there'),
 ('aaron','s03e01d',113.42,'Exodus 7:19-20: Aaron strikes the Nile'),
 ('aaron','s03e02b',401.67,'Numbers 33:1, 33:8: led by Moses and Aaron through the sea'),
 ('aaron','s03e02c',0,'Numbers 33:1, 33:8: led by Moses and Aaron through the sea'),
 ('aaron','s03e02d',344.62,'Exodus 17:10-12: Aaron holds up Moses’ hand'),
 ('miriam','s03e02c',0,'Exodus 15:20-21: Miriam’s song by the sea'),
 ('miriam','s03e05d',388.88,'Numbers 20:1: Miriam died at Kadesh'),
 ('joshua','s03e03c',0,'Exodus 24:13: Joshua goes up with Moses'),
 ('joshua','s03e03d',0,'Exodus 32:17, 33:11'),
 ('joshua','s03e05c',98.12,'Numbers 11:28: Joshua speaks up'),
 ('joshua','s03e05c',449.71,'Numbers 14:6: Joshua and Caleb tear their clothes'),
 ('joshua','s04e01a',245.33,'Joshua 3:1-6: Joshua leads them over the Jordan'),
 ('gideon','s04e02d',0,'Judges 8:4: Gideon crossed the Jordan'),
 ('samson','s04e03a',201.82,'Judges 13:25: the Spirit stirs him at Mahaneh-dan'),
 ('ruth','s04e04a',14.2,'Ruth 1:4: the sons took Moabite wives, Orpah and Ruth'),
 ('saul','s05e01e',8.45,'1 Samuel 13:2: two thousand were with Saul at Michmash'),
 ('saul','s05e01e',458.12,'1 Samuel 14:20: Saul marched to the battle'),
 ('saul jonathan','s05e01e',175.77,'1 Samuel 13:16: Saul and Jonathan were staying in Geba'),
 ('saul','s05e01f',36.09,'1 Samuel 15:4: Saul numbered them at Telaim'),
 ('saul','s05e02f',9.21,'1 Samuel 26:2: Saul went down to the Wilderness of Ziph'),
 ('david','s05e02b',514.71,'1 Samuel 19:18: David came to Samuel at Ramah'),
 ('david','s05e02d',433.67,'1 Samuel 23:14: David stayed in the Wilderness of Ziph'),
 ('david','s05e03c',406.71,'2 Samuel 5:25: David struck them from Gibeon on'),
 ('david','s05e03c',422.12,'2 Samuel 6:2: David went to bring up the ark'),
 ('david','s05e04e',142.39,'2 Samuel 21:12: David went and took the bones from the men of Jabesh-gilead'),
 ('jonathan','s05e01e',26.01,'1 Samuel 13:3: Jonathan struck the outpost at Geba'),
 ('jonathan','s05e02g',433.35,'1 Samuel 31:2: Jonathan falls on Mount Gilboa'),
 ('elijah elisha','s06e02a',145.87,'2 Kings 2:1: Elijah and Elisha set out from Gilgal'),
 ('elijah','s06e02a',154.56,'2 Kings 2:2: they went down to Bethel'),
 ('jeremiah','s06e05e',0,'Jeremiah 19:2, 19:14: Jeremiah came back from there'),
 ('jeremiah','s06e05f',439.91,'Jeremiah 40:6: Jeremiah went to Gedaliah at Mizpah'),
 ('jeremiah','s06e05f',556.28,'Jeremiah 43:6-8: Jeremiah was taken to Tahpanhes'),
 ('ezekiel','s07e01a',241.38,'Ezekiel 3:15: I came to the exiles at Tel-abib'),
 ('ezekiel','s07e01a',264.21,'Ezekiel 3:15-17'),
 ('ezekiel','s07e01c',155.92,'Ezekiel 33:21: a fugitive came to me'),
 ('mary','s08e02b',139.51,'John 2:1: the mother of Jesus was there'),
 ('mary','s08e02b',227.7,'John 2:12: down to Capernaum with His mother'),
 ('mary','s08e07e',52.18,'John 19:25: near the cross stood His mother'),
 ('mary','s08e01c',297.93,'Luke 2:39: they returned to Nazareth'),
 ('mary josephn','s08e01d',219.11,'Luke 2:41: His parents went to Jerusalem every year'),
 ('josephn','s08e01d',296.11,'Luke 2:51: He went down to Nazareth with them'),
 ('mary','s09e01a',143.59,'Acts 1:14, 2:1: they were all together'),
 ('jesus','s08e02b',227.7,'John 2:12: He went down to Capernaum'),
 ('jesus','s08e06d',255.71,'Matthew 24:3: He goes on speaking on the Mount of Olives'),
 ('peter','s08e02b',0,'John 1:41-42: Andrew brought Simon to Jesus'),
 ('peter','s08e02b',139.51,'John 2:2: Jesus and His disciples were invited'),
 ('peter john','s08e02d',291.6,'Mark 1:21, 1:29: they went to Capernaum'),
 ('john','s08e02d',196.68,'Luke 5:10: James and John, his partners, by the lake'),
 ('john','s08e03a',0,'Mark 1:29: with James and John to the home of Simon'),
 ('peter john','s08e03a',71.78,'Mark 1:36-39: Simon and his companions; through Galilee'),
 ('peter john','s08e03b',35.35,'Matthew 5:1: His disciples came to Him'),
 ('peter john','s08e03c',0,'Matthew 5:1: His disciples came to Him'),
 ('peter john','s08e04b',0,'Mark 4:35-38: the disciples in the boat'),
 ('peter john','s08e04c',218.9,'Luke 9:10-16: the apostles with Him at Bethsaida'),
 ('john','s08e04c',309.14,'John 6:16-19: His disciples on the lake'),
 ('john thomas judas','s08e04d',131.8,'John 6:67-71: the Twelve at Capernaum'),
 ('peter john','s08e04d',319.22,'Matthew 15:21-23: His disciples with Him near Tyre'),
 ('peter','s08e05a',0,'Mark 8:22: they came to Bethsaida'),
 ('john','s08e05a',42.89,'Matthew 16:13-20: He asked His disciples'),
 ('john','s08e05b',0,'Matthew 18:1: the disciples came to Jesus'),
 ('peter john','s08e05b',349.75,'Luke 10:38: as they travelled'),
 ('peter john','s08e05f',231.75,'Matthew 19:23-27: He speaks with His disciples'),
 ('peter john thomas','s08e06a',23.62,'John 11:7-16: He speaks with His disciples'),
 ('peter john thomas','s08e06a',111.2,'John 11:15-16: the disciples go with Him to Lazarus'),
 ('peter john','s08e06b',226.46,'John 12:1-4: His disciples at Bethany'),
 ('judas','s08e06b',226.46,'John 12:4: Judas Iscariot speaks'),
 ('peter john','s08e06b',293.74,'Luke 19:29: His disciples near Bethphage'),
 ('john','s08e06b',348.84,'Luke 19:37: the whole crowd of disciples'),
 ('peter john','s08e06c',0,'Mark 11:12-14: His disciples heard it'),
 ('peter john','s08e06d',18.12,'Mark 13:3: Peter, James, John and Andrew ask Him'),
 ('peter john','s08e06d',255.71,'Mark 13:3: He goes on speaking to them'),
 ('john','s08e07c',0,'Matthew 26:37: the two sons of Zebedee'),
 ('judas','s08e07c',0,'Matthew 26:47: Judas arrived'),
 ('peter john thomas','s08e08c',133.12,'Matthew 28:16: the eleven went to Galilee'),
 ('peter john thomas','s08e08c',196.07,'Acts 1:12-13: they returned from the Mount of Olives'),
 ('john','s09e01c',0,'Acts 5:18, 5:29: the apostles'),
 ('paul barnabas','s09e03a',30.84,'Acts 13:4: down to Seleucia'),
 ('paul barnabas','s09e03a',39.57,'Acts 13:5: they preached at Salamis'),
 ('paul barnabas','s09e03a',122.73,'Acts 13:13: Paul and his companions came to Perga'),
 ('paul','s09e03a',644.52,'Acts 14:20: he left with Barnabas for Derbe'),
 ('paul barnabas','s09e03a',676.4,'Acts 14:24: they came to Pamphylia'),
 ('paul barnabas','s09e03a',681.12,'Acts 14:25: they spoke the word in Perga'),
 ('paul','s09e03b',26.01,'Acts 15:3: through Phoenicia'),
 ('paul','s09e03c',44.49,'Acts 16:6: through Phrygia'),
 ('paul','s09e03c',55.09,'Acts 16:7: they came to the border of Mysia'),
 ('paul','s09e03d',147.73,'Acts 18:18: at Cenchrea he had his hair cut'),
 ('paul','s09e02a',576.63,'Acts 9:30: the brothers took him to Caesarea'),
 ('paul','s09e04a',385.4,'Acts 20:1: he set out for Macedonia'),
 ('paul','s09e04a',715.13,'Acts 21:1: to Patara'),
 ('paul','s09e04a',770.74,'Acts 21:7: they landed at Ptolemais'),
 ('paul','s09e04b',535.23,'Acts 23:31: the soldiers brought Paul to Antipatris'),
 ('paul','s09e04d',25.96,'Acts 27:3: at Sidon he may see his friends'),
 ('paul','s09e04d',43.36,'Acts 27:5: they landed at Myra'),
 ('barnabas','s09e01b',0,'Acts 4:36-37: Barnabas lays the money at the apostles’ feet'),
 ('barnabas','s09e02a',537.15,'Acts 9:27: Barnabas brought him to the apostles'),
 ('barnabas','s09e02d',234.78,'Acts 12:25: Barnabas and Saul returned from Jerusalem'),
 ('barnabas','s09e03b',37.83,'Acts 15:4, 15:12: Barnabas speaks at Jerusalem')]:
    for i_ in who_.split(): ALSO[i_,u_,t_]=(None,why_)
def load(D,W):
    X=json.load(open(D+'/index.json')); L=json.load(open(W+'/land.json')); U=[]; g=0
    for pi,p in enumerate(X['parts']):
        for a in p['u']:
            u={'i':len(U),'id':a[0],'p':pi,'g':g}; g+=a[3]; U.append(u)
            if a[4]>=0:
                with open(f'{D}/p/{pi}.webp','rb') as f: f.seek(a[5]); u['d']=json.loads(f.read(a[6]))
    return X,L,U
def shown(d,t): # the verse that walk.js shows at this second
    B=d['beats']; b=0
    while b+1<len(B) and B[b][1][-1][2]+.35<t: b+=1
    return B[b][0]
def moment(d,s,k): # the second at which to open painting k, and the verse shown there: the verse that is seen longest with it, from the first moment of both
    q=next(q for q in d['shots'] if q[2]==k and min(q[1],s['t1'])-max(q[0],s['t0'])>.5*(q[1]-q[0])); T=[round(q[0]+.05+i*.1,2) for i in range(max(1,int((q[1]-q[0]-.1)/.1)+1))]; V=[shown(d,t) for t in T]; best=max(dict.fromkeys(V),key=V.count); return T[V.index(best)],best
def lives(D,W,why=None):
    X,L,U=load(D,W); by={}; O={}; hand=[]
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
                Q=[q for q in d['shots'] if inside(q[0],q[1])]; K={q[2] for q in Q}; M=list(dict.fromkeys(q[2] for q in Q if i in d['tiles'][q[2]][2] and d['tiles'][q[2]][1]!=2)) # in the order in which they are seen
                a_=ALSO.get((p['id'],u['id'],s['t0'])); hand+=[(p['id'],u['id'],s['t0'])] if a_ else []
                if a_ and a_[0] is not None: M=[a_[0]]+[k for k in M if k!=a_[0]]
                if a_ and (not M or M[0] not in K): raise SystemExit(f"lives.py: no painting for {p['id']} {u['id']} {s['t0']}")
                if not M: continue
                r={'i':i,'u':u,'s':s,'M':M,'n':len(M),'of':len(K),'named':any(me.search(l[0]) for l in lines if inside(l[1],l[2])),'said':said,'also':a_ and a_[1],'late':(u['id'],s['t0'])>=end,'not':NOT.get((p['id'],u['id'],s['ref'],L['places'][s['place']]['name']))}; R.append(r)
                if r['named'] and r['n']>=3 and not r['late'] and not r['not']: sums[s['place']]=sums.get(s['place'],0)+r['n']
        for r in R:
            n,f=r['n'],r['n']/r['of']; r['ok']=bool(r['also']) or n>=2 and not r['late'] and not r['not'] and (f>=.2 and r['named'] or f>=.5 and r['said'] or n>=3 and r['named'] and sums.get(r['s']['place'],0)>=6)
        sure={r['s']['place'] for r in R if r['ok']}; ok=[]
        for r in R:
            r['ok']=r['ok'] or r['named'] and not r['late'] and not r['not'] and r['s']['place'] in sure
            if why is not None: why.append((p['name'],L['places'][r['s']['place']]['name'],r))
            if r['ok']: ok.append([r['u']['id'],r['s']['t0'],r['M'][0],*moment(r['u']['d'],r['s'],r['M'][0])])
        if ok: O[p['id']]=ok
    lost=set(ALSO)-set(hand)
    if lost: raise SystemExit(f'lives.py: ALSO without a scene: {sorted(lost)}')
    return {'rule':'See data/lives.py. For each person: [episode, start of the scene in land.json, their first painting in it, the second at which it opens, the verse spoken there]','people':O}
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
