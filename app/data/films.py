"""Where each episode sits inside its finished film. Film second = at + second in the episode. usage: films.py [REPO] > web/films.json"""
import json,sys,os
R=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('EPIC') or os.path.dirname(os.path.abspath(__file__))+'/../..').rstrip('/')+'/'
P=json.load(open(R+'compile/parts.json')); P=[p for p in P if p['cut']=='story']+[p for p in P if p['cut']!='story']; out=[]
for p in P:
    d=json.load(open(R+f"compile/done/{p['id']}.json")); assert d['units']==p['units'],p['id']; U=[]
    for i,u in enumerate(p['units']):
        e=json.load(open(R+f'episodes/{u}/episode.json')); n=next(s['t0'] for s in e['shots'] if s['art']=='END'); at=d['joins'][i]; nx=d['joins'][i+1] if i+1<len(d['joins']) else d['end']
        assert abs(at+n-nx)<.1,(p['id'],u,at,n,nx); U.append([u,at,round(n,2)])
    out.append(dict(id=p['id'],url=f"https://github.com/Arjun2908/bible-epic/releases/download/{p['id']}/{p['id']}.mp4",s=d['seconds'],units=U))
json.dump(out,sys.stdout,separators=(',',':'))
