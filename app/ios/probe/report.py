"""Print what a run measured, short enough to read in the job log. usage: report.py OUT_DIR"""
import json,sys,collections
L=[json.loads(l) for l in open(sys.argv[1]+'/log.jsonl')]; last=None; run=[]
def show(e): print('LOG',json.dumps({k:v for k,v in e.items() if k!='from'},ensure_ascii=False)[:640])
def flush():
    """One line for a stretch of seconds in which nothing changed but the time."""
    global run
    if not run: return
    a,b=run[0],run[-1]; s=lambda e:(e.get('sound') or {}); d={'ev':a['ev'],'at':a['at'],'to':b['at'],'n':len(run)}
    if a['ev']=='beat': d.update({k:a.get(k) for k in ('who','mode','playing','visible','w','h','canvas')}); d.update(kept=b.get('kept'),pos=[a.get('pos'),b.get('pos')],sound=s(a).get('state'),sound_t=[s(a).get('t'),s(b).get('t')],page_clock=[a['clock'],b['clock']],loud=max(e.get('loud') or 0 for e in run),frames=round(sum(e['frames'] for e in run)/len(run)))
    else: d.update({k:a.get(k) for k in ('control','playing','state','unlocked')}); d['t']=[a.get('t'),b.get('t')]
    show(d); run=[]
key=lambda e:tuple(str(e.get(k)) for k in ('ev','who','mode','playing','visible','w','h','control','state','unlocked'))+((e.get('sound') or {}).get('state'),)
seen=collections.Counter()
for e in L:
    v=e['ev']; seen[v]+=1
    if v in ('beat','narration') and 'error' not in e:
        if run and (key(run[-1])!=key(e) or e['at']-run[-1]['at']>4): flush()
        run.append(e); continue
    if v in ('missing','screenshot','shot'): continue
    if v=='media' and not e['path'].startswith(('lapsing','redirect','signed')): continue
    if v=='js-error' and seen['js-error']>40: continue
    flush(); show(e)
flush(); print('COUNTS',dict(seen)); print('MISSING',sorted({e['path'] for e in L if e['ev']=='missing' and not e['path'].startswith(('/p/','/h/','/a/'))}))
