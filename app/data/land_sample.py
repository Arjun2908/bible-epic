"""Random scenes from web/land.json with their Bible text, to check by hand. usage: land_sample.py REPO BSB_JSON [HOW_MANY] [SEED]"""
import json,sys,random
R=sys.argv[1].rstrip('/')+'/'; B=json.load(open(sys.argv[2])); n=int(sys.argv[3]) if len(sys.argv)>3 else 60; random.seed(sys.argv[4] if len(sys.argv)>4 else None)
L=json.load(open(R+'app/web/land.json'))
for s in random.sample(L['scenes'],n):
    E=json.load(open(R+f"episodes/{s['unit']}/episode.json")); T={b['id']:b['start'] for b in json.load(open(R+f"episodes/{s['unit']}/narr/timeline.json"))['beats']}
    b=[x for i,x in enumerate(E['beats']) if s['t0']-.01<=(0 if i==0 else T[x['id']])<s['t1']-.01]; p=L['places'].get(s['place'],{}); print(f"\n* {s['unit']} {s['t0']}-{s['t1']} | {p.get('name','no place')} {p.get('sure','')} | {s['why']} | proof {s['ref']}")
    for x in b[:2]+([] if len(b)<3 else b[-1:]): r=x['ref']; print(f"   {r['book']} {r['ch']}:{r['v'][0]} {B[r['book']][str(r['ch'])][str(r['v'][0])][:160]}")
