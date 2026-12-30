#!/usr/bin/env python3
"""Shares the pictures that are still missing among many small jobs. usage: paint_plan.py REPOSITORY-URL SIZE UNIT ...   -> k=[{"u": unit, "k": number, "ids": "A01a,A02a"}, ...] for the matrix of paint_all.yml"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); URL, SIZE, *UNITS = sys.argv[1:]; G = '/tmp/plan'; g = lambda *a: subprocess.run(['git', '-C', G, *a], check=True, capture_output=True, text=True).stdout
os.makedirs(G, exist_ok=True); g('init', '-q'); g('fetch', '-q', '--depth', '1', '--filter=blob:none', URL, '+refs/heads/paint/*:refs/p/*'); have = {u: set() for u in UNITS}
for r in g('for-each-ref', '--format=%(refname)', 'refs/p').split():
    u = r.split('/')[2].split('-')[0]
    if u in have and '-again' not in r: have[u] |= {f[:-4] for f in g('ls-tree', '-r', '--name-only', r).split() if f.endswith('.jpg')}
if subprocess.run(['git', '-C', G, 'fetch', '-q', '--depth', '1', '--filter=blob:none', URL, '+refs/heads/studio/out:refs/mac'], capture_output=True).returncode == 0:
    for f in g('ls-tree', '-r', '--name-only', 'refs/mac').split():
        if f.startswith('paint/') and f.endswith('.jpg') and f.split('/')[1] in have: have[f.split('/')[1]].add(f.split('/')[-1][:-4])
out = []
for u in UNITS:
    L = [s['id'] for s in json.load(open(f'{ROOT}/episodes/{u}/episode.json', encoding='utf-8'))['stills'] if s['tag'] != 'REF' and s['id'] not in have[u]]; print(u, len(L), 'missing', file=sys.stderr)
    out += [dict(u=u, k=i // int(SIZE), ids=','.join(L[i:i + int(SIZE)])) for i in range(0, len(L), int(SIZE))]
assert len(out) <= 256, len(out); print('k=' + json.dumps(out))
