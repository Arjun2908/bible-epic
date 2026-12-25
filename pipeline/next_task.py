#!/usr/bin/env python3
"""The queue of the compile phase (COMPILE.md). usage: next_task.py [--claim | --summary | --done ID "note"]
First the unfinished sequences (compile/finish.json), then sequences whose film is missing or older than its shot list, then parts (compile/parts.json) whose sequences are all filmed and that are not compiled yet or hold an older film."""
import sys, os, json, glob, subprocess, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); now = dt.datetime.now(dt.timezone.utc); ago = lambda s: (now - dt.datetime.fromisoformat(s)).total_seconds() / 3600
J = lambda p, d=None: json.load(open(p, encoding='utf-8')) if os.path.exists(p) else d
def save(k, **v): os.makedirs('compile/state', exist_ok=True); json.dump(dict(id=k, updated_at=now.isoformat(timespec='seconds'), **v), open(f'compile/state/{k}.json', 'w'), indent=1)
if '--done' in sys.argv: i = sys.argv.index('--done'); save(sys.argv[i + 1], status='done', note=' '.join(sys.argv[i + 2:])); sys.exit(print('done', sys.argv[i + 1]))
rel = {}
for line in subprocess.run(['gh', 'api', 'repos/Arjun2908/bible-epic/releases?per_page=100', '--paginate', '--jq', '.[]|.tag_name as $t|.assets[]|select(.name==($t+".mp4"))|[$t,.updated_at]|@tsv'], check=True, capture_output=True, text=True).stdout.split('\n'):
    if line: a, b = line.split('\t'); rel[a] = b.replace('Z', '+00:00')
fin = J('compile/finish.json'); parts = J('compile/parts.json'); st = lambda k: J(f'compile/state/{k}.json', {}); free = lambda k: not st(k) or (st(k)['status'] == 'claimed' and ago(st(k)['updated_at']) > 2)
open_seq = [t for t in fin['tasks'] if st(t['id']).get('status') != 'done']; ids = {t['id'] for t in fin['tasks']}
nofilm = [u for p in parts for u in p['units'] if u not in ids and u not in rel]
def ready(p): return all(u in rel and u not in {t['id'] for t in open_seq} for u in p['units'])
def stale(p): return p['id'] not in rel or any(rel[u] > rel[p['id']] for u in p['units'])
todo = [p['id'] for p in parts if ready(p) and stale(p)]
if '--summary' in sys.argv:
    print(f"sequences to finish {len(open_seq)}: {' '.join(t['id'] for t in open_seq)}\nfilms missing {len(nofilm)}: {' '.join(nofilm)}\nparts compiled {sum(p['id'] in rel for p in parts)} of {len(parts)}, ready to compile {len(todo)}: {' '.join(todo)}"); sys.exit()
cand = [('PART', k, 'compile') for k in todo if free('part-' + k) or st('part-' + k).get('status') == 'done'][:1]      # joining is quick, so it goes first
cand += [('SEQUENCE', t['id'], t['how']) for t in open_seq if free(t['id'])] + [('FILM', u, 'render') for u in nofilm if free('film-' + u) or (st('film-' + u).get('status') == 'done')]
if not cand: print('NOTHING TO DO' if not open_seq and not nofilm and not todo else 'NOTHING TO CLAIM: the rest is in progress'); sys.exit(1)
kind, k, how = cand[0]; print(f'{kind} {k} ({how}). See "{kind}" in COMPILE.md')
if '--claim' in sys.argv: save({'PART': 'part-', 'FILM': 'film-'}.get(kind, '') + k, status='claimed'); print('claimed', k)
