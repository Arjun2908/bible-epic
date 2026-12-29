"""Contract checks that need no packed data. usage: check_data.py REPO. Fails if a file breaks CONTRACTS.md."""
import json,sys,os,subprocess,re
R=sys.argv[1].rstrip('/')+'/'; A=R+'app/'; bad=[]
def ok(c,m): bad.append(m) if not c else None
P=json.load(open(R+'compile/parts.json')); units=[u for p in P for u in p['units']]
F=json.load(open(A+'web/films.json')); fresh=json.loads(subprocess.check_output([sys.executable,A+'data/films.py',R])); ok([{k:v for k,v in f.items() if k!='light'} for f in F]==fresh,'web/films.json is out of date: run data/films.py'); ok(all(5e4<f.get('light',0)/f['s']<3e5 for f in F),'films.json: a light film has no size (collect.yml writes them)'); ok(len(F)==48 and sum(len(f['units']) for f in F)==222,'films.json: 48 films and 222 episodes expected')
f=A+'web/land.json'
if os.path.exists(f):
    L=json.load(open(f)); ids=set(L['places']); seen=set(); ok('CC BY 4.0' in L['source'],'land.json: the source credit is missing')
    for k,p in L['places'].items():
        ok(isinstance(p.get('name'),str) and -20<p['lon']<80 and 0<p['lat']<60,f'land.json place {k}: name or position'); ok(p.get('sure') in ('sure','likely','disputed','unknown'),f'land.json place {k}: sure')
    for s in L['scenes']:
        ok(s['unit'] in units,f"land.json scene {s}: episode"); ok(s['t0']<s['t1'],f"land.json scene {s}: times"); ok(s['place'] is None or s['place'] in ids,f"land.json scene {s}: place"); ok(s.get('why') in ('named','setting','vision','none'),f"land.json scene {s}: why"); ok(bool(s.get('ref')),f"land.json scene {s}: verse"); seen.add(s['unit'])
    ok(seen==set(units),f'land.json: {len(set(units)-seen)} episodes have no scene, for example {sorted(set(units)-seen)[:3]}')
h=open(A+'web/index.html').read(); src=re.findall(r'src="src/(\w+)\.js"',h); have={x[:-3] for x in os.listdir(A+'web/src')}; ok(set(src)==have,f'index.html and web/src differ: {set(src)^have}'); ok(src[0]=='core' and src[-1]=='main','core.js loads first and main.js last')
for x in have:
    t=open(A+f'web/src/{x}.js').read(); ok('innerHTML' not in t,f'{x}.js: use textContent and elements, not innerHTML'); r=subprocess.run(['node','--check',A+f'web/src/{x}.js'],capture_output=True,text=True); ok(r.returncode==0,f'{x}.js: {r.stderr[:300]}')
seen={}
for x in have:
    for n in re.findall(r'^(?:async )?(?:function|const|let) ([A-Za-z_$][\w$]*)',open(A+f'web/src/{x}.js').read(),re.M): ok(n not in seen,f'{n} is declared in both {seen.get(n)}.js and {x}.js'); seen[n]=x
# all files as one: finds a name declared twice even when several share a line
one='\n'.join(open(A+f'web/src/{x}.js').read() for x in src); r=subprocess.run(['node','--check','-'],input=one,capture_output=True,text=True); ok(r.returncode==0,'the files together: '+' '.join(r.stderr.split('\n')[3:6])[:300])
T=json.load(open(A+'TASKS.json')); I={t['id'] for t in T['tasks']}; own={}
for t in T['tasks']:
    ok(set(t['needs'])<=I,f"task {t['id']}: unknown need"); ok(t['state'] in ('open','doing','review','done','waits for Arjun'),f"task {t['id']}: state"); ok(os.path.exists(A+f"agents/{t['agent']}.md"),f"task {t['id']}: no brief for {t['agent']}")
for a,fs in T['owners'].items():
    for x in fs: ok(x not in own,f'{x} has two owners: {own.get(x)} and {a}'); own[x]=a
print('\n'.join('BAD '+b for b in bad) or 'all good'); sys.exit(bool(bad))
