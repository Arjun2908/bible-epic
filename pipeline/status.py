#!/usr/bin/env python3
"""Snapshot of production status for the live status page (artifact db doc status/current).
usage: status.py > status.json   (needs gh for recent workflow runs; works without it)"""
import json, glob, os, subprocess, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
units = json.load(open(os.path.join(ROOT, 'story-spine.json')))['units']
state = {}
for f in glob.glob(os.path.join(ROOT, 'state', '*.json')):
    s = json.load(open(f)); state[s['id']] = s
P_IMG, P_CLIP = 0.07, 0.22
ORDER = ['claimed', 'written', 'stills', 'selected', 'clips', 'banked', 'blocked']
out_units, spent_real, spent_est = [], 0.0, 0.0
for u in units:
    s = state.get(u['id'])
    c = (s or {}).get('cost_usd')
    est = (s or {}).get('images', 0) * P_IMG + (s or {}).get('clip_seconds', 0) * P_CLIP
    spent_real += c or 0; spent_est += c if c else est
    d = (dict(id=u['id'], s=u['season'], st=u['season_title'], e=u['episode'], et=u['episode_title'], p=' · '.join(u['passages']),
                          tier=u.get('tier', 1) if u.get('tier', 1) != 1 else 0, status=(s or {}).get('status', 'queued'), upd=(s or {}).get('updated_at', ''),
                          img=(s or {}).get('images', 0), clip=round((s or {}).get('clip_seconds', 0)),
                          next=((s or {}).get('next_step') or '')[:220]))
    if d['status'] != 'queued':
        if d['status'] == 'banked': d['next'] = ''
        out_units.append({k: v for k, v in d.items() if k in ('id', 'status', 'upd', 'img', 'clip', 'next') and v not in ('', 0)})
counts = {'queued': len(units) - len(out_units)}
for u in out_units: counts[u['status']] = counts.get(u['status'], 0) + 1
def sh(cmd):
    try: return subprocess.run(cmd, capture_output=True, text=True, timeout=60, cwd=ROOT).stdout
    except Exception: return ''
runs = []
raw = sh(['gh', 'api', 'repos/Arjun2908/bible-epic/actions/runs?per_page=15', '--jq', '.workflow_runs[] | [.created_at,.status,(.conclusion//""),.display_title] | @tsv'])
for line in raw.strip().splitlines():
    a = line.split('\t')
    if len(a) >= 3: runs.append(dict(t=a[0], status=a[1], concl=a[2]))
commits = []
for line in sh(['git', 'log', '-12', '--format=%cI%x09%s']).strip().splitlines():
    t, _, m = line.partition('\t'); commits.append(dict(t=t, m=m[:140]))
# the compile phase: every part of the finished series, for the watch list on the page
J = lambda p, d=None: json.load(open(os.path.join(ROOT, p), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, p)) else d
rel = set(sh(['gh', 'api', 'repos/Arjun2908/bible-epic/releases?per_page=100', '--paginate', '--jq', '.[]|.tag_name as $t|.assets[]|select(.name==($t+".mp4"))|$t']).split())
fin = {x['id'] for x in (J('compile/finish.json') or {'tasks': []})['tasks'] if (J(f"compile/state/{x['id']}.json") or {}).get('status') != 'done'}
parts = []
for q in J('compile/parts.json') or []:
    d = J(f"compile/done/{q['id']}.json"); left = [u for u in q['units'] if u in fin or u not in rel]; l = J(f"compile/done/{q['id']}.listen.json")
    parts.append(dict(id=q['id'], cut=q['cut'], n=q['n'], t=q['title'], p=q['passage'], ok=q['id'] in rel and bool(d), sec=round(d['seconds']) if d else 0, left=len(left), of=len(q['units']), heard=l['heard_share'] if l else None))
blocked = open(os.path.join(ROOT, 'STATE.md')).read().lstrip().startswith('# BLOCKED')
print(json.dumps(dict(
    updated=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'),
    total=len(units), queued=len(units) - len(out_units), core=sum(1 for u in units if u.get('tier', 1) == 1), counts=counts,
    images=sum(u.get('img', 0) for u in out_units), clip_seconds=sum(u.get('clip', 0) for u in out_units),
    spent_reported=round(spent_real), spent_est=round(spent_est), budget=24800, blocked=blocked,
    parts=parts, runs=runs, commits=commits), ensure_ascii=False, separators=(',', ':')))
