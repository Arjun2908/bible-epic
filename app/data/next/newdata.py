import os,sys,json
sys.path[:0]=['/tmp/wt/app/app/data']; os.environ['EPIC']='/tmp/wt/app'; os.environ['WORK']='/home/claude/app/work'
import epic,words
words.P=[p for p in epic.P[48:] if os.path.exists(f"/tmp/wt/app/compile/done/{p['id']}.json")]
T=words.make(); D={}
for p,d in zip(T['parts'],T['days']):
    for u,x in zip([u for u in p['units'] if u[4]>=0],d): D[u[0]]=dict(shots=x['shots'],tiles=x['tiles'],title=u[1],ref=u[2],beats=x['beats'])
json.dump(D,open('/home/claude/nx/newdata.json','w')); print(len(D),T['tags'],T['words'],round(T['secs']/60))
