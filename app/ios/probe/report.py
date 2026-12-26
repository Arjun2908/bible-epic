"""Print what a run measured, short enough to read in the job log. usage: report.py OUT_DIR"""
import json,sys,collections
MEM=[]; L=[json.loads(l) for l in open(sys.argv[1]+'/log.jsonl')]; run=[]
r=lambda v:round(v,2) if isinstance(v,float) else [r(x) for x in v] if isinstance(v,list) else v
def show(e): print('LOG',json.dumps({k:r(v) for k,v in e.items() if k!='from'},ensure_ascii=False)[:900])
def flush():
    """One line for a stretch of seconds in which nothing changed but the time."""
    global run
    if not run: return
    a,b=run[0],run[-1]; s=lambda e:(e.get('sound') or {}); d={'ev':a['ev'],'at':a['at'],'to':b['at'],'n':len(run),'longest_gap':max([y['at']-x['at'] for x,y in zip(run,run[1:])] or [0])}
    if a['ev']=='beat': d.update({k:a.get(k) for k in ('who','mode','playing','visible','w','h','full','fullable','canvas')}); d.update(kept=b.get('kept'),watch=a.get('watch'),pos=[a.get('pos'),b.get('pos')],sound=s(a).get('state'),sound_t=[s(a).get('t'),s(b).get('t')],page_clock=[a['clock'],b['clock']],loud=max(e.get('loud') or 0 for e in run),frames=round(sum(e['frames'] for e in run)/len(run)))
    else: d.update({k:a.get(k) for k in ('voice','playing','state','unlocked')}); d['t']=[a.get('t'),b.get('t')]
    if a.get('movie'): d['film']=[{k:e['movie'][k] for k in ('second','frame','muted','ready','tracks','heard','box')} for e in (a,b)]; [d.pop(k,None) for k in ('kept','page_clock','canvas','sound_t','watch','longest_gap')]
    show(d); run=[]
def brief(e):
    m=e.get('movie'); return m and [m['shown'],m['quiet'],m['paused'],m['closing']]
key=lambda e:(str(brief(e)),bool(e.get('watch')))+tuple(str(e.get(k)) for k in ('ev','who','mode','playing','visible','w','h','voice','state','unlocked'))+((e.get('sound') or {}).get('state'),)
seen=collections.Counter()
for e in L:
    v=e['ev']; seen[v]+=1
    if v in ('beat','narration') and 'error' not in e:
        if run and (key(run[-1])!=key(e) or e['at']-run[-1]['at']>30): flush()
        if v!='beat' or e.get('visible')=='visible' or e.get('playing'): run.append(e)
        continue
    if v in ('missing','screenshot','shot'): continue
    if v=='memory': MEM.append(e); continue
    if v=='media' and not e['path'].startswith(('lapsing','redirect','signed')): continue
    if v=='refused' and seen[v]>3: continue
    if v=='js-error' and seen['js-error']>40: continue
    flush(); show(e)
flush()
for e in MEM: print('MEM',e['tag'],'|',e['process'],e['pid'],'footprint',e['footprint'],'peak',e['peak'],'rss',e['rss_mb'],'MB')
print('COUNTS',dict(seen)); print('MISSING',sorted({e['path'] for e in L if e['ev']=='missing' and not e['path'].startswith(('/p/','/h/','/a/'))}))
