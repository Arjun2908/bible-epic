#!/usr/bin/env python3
"""Paint the pictures of a written unit with an open model (Z-Image-Turbo, Apache 2.0) on a free machine. No service, no key, no cost.
usage: paint_free.py UNIT K N OUT      paints every N-th picture from the K-th on; sends each to the branch paint/UNIT-K as soon as it is there, and leaves out what is there already.
With `again` at the end: only the pictures that were wrong, with the clearer words of repaint.json; they are called ID~2 (or ID~3 …, when the list says so) and the highest is used in place of ID."""
import json, os, re, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U, K, N, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; B = f'paint/{U}-{"again" if sys.argv[5:] == ["again"] else ""}{K}'; URL = f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}"
e = json.load(open(f'{ROOT}/episodes/{U}/episode.json', encoding='utf-8')); D = 'models/'
def text(p):
    for _ in range(5): p = re.sub(r'\{(\w+)\}', lambda m: e['blocks'].get(m[1]) or (e['characters'][m[1]]['desc'] if m[1] in e['characters'] else m[0]), p)
    assert not re.search(r'\{\w+\}', p), p
    return re.sub(r'\s+', ' ', p) + ' ' + e['style']
if subprocess.run(['git', 'clone', '-q', '--depth', '1', '-b', B, URL, OUT]).returncode: os.makedirs(OUT); subprocess.run(['git', 'init', '-q', '-b', B, OUT], check=True)
git = lambda *a: subprocess.run(['git', '-C', OUT, '-c', 'user.name=github-actions', '-c', 'user.email=github-actions@github.com', *a], check=True)
T0 = time.time(); R = json.load(open(ROOT + '/pipeline/repaint.json')).get(U, {}); S = [dict(id=i if '~' in i else i + '~2', prompt=p, seed='23') for i, p in R.items()][K::N] if sys.argv[5:] == ['again'] else [s for s in e['stills'] if s['tag'] != 'REF'][K::N]; print(U, len(S), 'pictures', flush=True)
for s in S:
    f = f"{OUT}/{s['id']}.jpg"
    if os.path.exists(f): continue
    if time.time() - T0 > 5 * 3600: print('time is over; start again for the rest'); break
    t = time.time(); r = subprocess.run(['./sd-cli', '--diffusion-model', D + 'zimage.gguf', '--vae', D + 'ae.safetensors', '--llm', D + 'qwen.gguf', '--steps', '8', '--cfg-scale', '1.0', '--diffusion-fa', '-W', '1344', '-H', '768', '--seed', s.get('seed', '11'), '-t', '4', '-p', text(s['prompt']), '-o', 'p.png'], capture_output=True, text=True)
    if not os.path.exists('p.png'): print(s['id'], 'FAILED', (r.stdout + r.stderr)[-800:], flush=True); continue
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'p.png', '-q:v', '1', f], check=True); os.remove('p.png'); print(s['id'], round(time.time() - t), 's', flush=True)
    git('add', '.'); git('commit', '-qm', s['id']); git('push', '-q', URL, f'HEAD:refs/heads/{B}')
