#!/usr/bin/env python3
"""Jobs of the kind `hair` from the branch studio/in, done on a free machine with FLUX.2 klein (Apache 2.0). usage: hair_free.py K N OUT   every N-th job from the K-th; results on hair/K"""
import json, os, subprocess, sys, time, urllib.request
K, N, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; RAW = 'https://raw.githubusercontent.com/Arjun2908/bible-epic/studio/in/'; LIST = os.environ.get('JOBS') or 'jobs.json'; B = f"hair/{K + int(os.environ.get('FIRST') or 0)}"; URL = f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}"; D = 'models/'
get = lambda p: urllib.request.urlopen(RAW + p, timeout=60).read()
if subprocess.run(['git', 'clone', '-q', '--depth', '1', '-b', B, URL, OUT]).returncode: os.makedirs(OUT); subprocess.run(['git', 'init', '-q', '-b', B, OUT], check=True)
git = lambda *a: subprocess.run(['git', '-C', OUT, '-c', 'user.name=github-actions', '-c', 'user.email=github-actions@github.com', *a], check=True); T0 = time.time()
for j in [j for j in json.loads(get(LIST))['jobs'] if j['kind'] == 'hair'][K::N]:
    f = f"{OUT}/{j['id']}.jpg"
    if os.path.exists(f): continue
    if time.time() - T0 > 4.8 * 3600: print('time is over; start again for the rest'); break
    r = []
    for i, p in enumerate(j['refs']): open(f'r{i}.jpg', 'wb').write(get(p)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'r{i}.jpg', *(['-vf', 'scale=512:512'] if i else []), f'r{i}.png'], check=True); r += ['-r', f'r{i}.png']      # the portrait only shows the hair: small is enough, and faster
    t = time.time(); p = subprocess.run(['./sd-cli', '--diffusion-model', D + 'klein.gguf', '--vae', D + 'vae2.safetensors', '--llm', D + 'qwen.gguf', '--steps', '4', '--cfg-scale', '1.0', '--diffusion-fa', '-W', str(j.get('w', 1344)), '-H', str(j.get('h', 768)), '--seed', '7', '-t', '4', *r, '-p', j['prompt'], '-o', 'p.png'], capture_output=True, text=True)
    if not os.path.exists('p.png'): print(j['id'], 'FAILED', (p.stdout + p.stderr)[-800:], flush=True); continue
    os.makedirs(os.path.dirname(f), exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'p.png', '-q:v', '1', f], check=True); os.remove('p.png'); print(j['id'], round(time.time() - t), 's', flush=True); git('add', '.'); git('commit', '-qm', j['id']); git('push', '-q', URL, f'HEAD:refs/heads/{B}')
