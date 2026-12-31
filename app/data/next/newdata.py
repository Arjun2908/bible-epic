import os,sys,json
sys.path[:0]=['/tmp/wt/app/app/data']; os.environ['EPIC']='/tmp/wt/app'; os.environ['WORK']='/home/claude/app/work'
import epic,words
words.P=[p for p in epic.P[48:] if os.path.exists(f"/tmp/wt/app/compile/done/{p['id']}.json")]
def ready(u): return os.path.exists(f'/tmp/wt/app/episodes/{u}/narr/timeline.json') and 'shots' in json.load(open(f'/tmp/wt/app/episodes/{u}/episode.json'))
tmp=[]
for p in epic.P[48:]:
    if p in words.P: continue
    us=[u for u in p['units'] if ready(u)]
    if us:
        q=dict(p,id='tmp-'+p['id'],units=us); f=f"/tmp/wt/app/compile/done/{q['id']}.json"; json.dump(dict(seconds=1,description='\n'.join(['0:00 x']+[f'0:0{i} {u}' for i,u in enumerate(us)])),open(f,'w')); tmp.append(f); words.P.append(q)
try: T=words.make()
finally: [os.remove(f) for f in tmp]; D={}
for p,d in zip(T['parts'],T['days']):
    for u,x in zip([u for u in p['units'] if u[4]>=0],d): D[u[0]]=dict(shots=x['shots'],tiles=x['tiles'],title=u[1],ref=u[2],beats=x['beats'])
json.dump(D,open('/home/claude/nx/newdata.json','w')); print(len(D),T['tags'],T['words'],round(T['secs']/60))
