#!/usr/bin/env python3
"""Fetch the pictures of a unit from the branches paint/UNIT-*; the highest repaint (ID~3 before ID~2 before ID) wins.
usage: collect_paint.py UNIT REPOSITORY-URL   -> out/UNIT/stills/ID_t1.jpg ; stops if a picture is missing"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U, URL = sys.argv[1:3]; G = os.environ.get('PAINT_GIT', '/tmp/paint'); g = lambda *a: subprocess.run(['git', '-C', G, *a], check=True, capture_output=True).stdout
os.makedirs(G, exist_ok=True); g('init', '-q'); best = {}
r = subprocess.run(['git', '-C', G, 'fetch', '-q', '--depth', '1', URL, f'+refs/heads/paint/{U}-*:refs/p/*'], capture_output=True, text=True)
assert not r.returncode or (r.returncode == 1 and not r.stderr.strip()), r.stderr      # 1 without a word: no such branch, everything was painted on the Mac
for r in g('for-each-ref', '--format=%(refname)', 'refs/p').decode().split():
    for f in g('ls-tree', '-r', '--name-only', r).decode().split():
        if f.endswith('.jpg'): i, _, n = f[:-4].partition('~'); best[i] = max(best.get(i, (0,)), (int(n or 1), r, f))
if subprocess.run(['git', '-C', G, 'fetch', '-q', '--depth', '1', URL, '+refs/heads/studio/out:refs/mac'], capture_output=True).returncode == 0:      # painted on the Mac
    for f in g('ls-tree', '-r', '--name-only', 'refs/mac').decode().split():
        if f.startswith(f'paint/{U}/') and f.endswith('.jpg'): i, _, n = f[:-4].split('/')[-1].partition('~'); best[i] = max(best.get(i, (0,)), (int(n or 1), 'refs/mac', f))
need = [s['id'] for s in json.load(open(f'{ROOT}/episodes/{U}/episode.json', encoding='utf-8'))['stills'] if s['tag'] != 'REF']; miss = [i for i in need if i not in best]; assert not miss, ('not painted yet', miss)
D = f'{ROOT}/out/{U}/stills'; os.makedirs(D, exist_ok=True)
from heal import heal
healed = 0
for i in need:
    data = g('show', f'{best[i][1]}:{best[i][2]}')
    if best[i][:2] == (1, 'refs/mac'): data, h = heal(data); healed += h      # one white fleck in the Mac's first pictures
    open(f'{D}/{i}_t1.jpg', 'wb').write(data)
print(U, len(need), 'pictures,', healed, 'healed, painted again:', *(best[i][2][:-4] for i in need if best[i][0] > 1))
