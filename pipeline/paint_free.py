#!/usr/bin/env python3
"""Paint the pictures of a written unit with an open model (Z-Image-Turbo, Apache 2.0) on a free machine. No service, no key, no cost.
usage: paint_free.py UNIT K N OUT      paints every N-th picture from the K-th on; sends each to the branch paint/UNIT-K as soon as it is there, and leaves out what is there already.
With `again` at the end: only the pictures that were wrong, with the clearer words of repaint.json; they are called ID~2 (or ID~3 …, when the list says so) and the highest is used in place of ID."""
import json, os, re, subprocess, sys, time, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U, K, N, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; B = f'paint/{U}-{"again" + os.environ.get("GITHUB_RUN_ID", "") + "x" if sys.argv[5:] == ["again"] else os.environ.get("QUEUE", "")}{K}'; URL = f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}"
e = json.load(open(f'{ROOT}/episodes/{U}/episode.json', encoding='utf-8')); D = 'models/'
CITY = 'Jerusalem in the fifth century before Christ, a small ancient hill town: low, square, flat-roofed houses of rough, pale limestone close together inside one plain stone wall, and on the highest place one plain rectangular stone building with a flat roof and a dark open doorway; all roofs are flat and low'
def plain(p):
    """This painter paints what it reads, also after the word no ("no towers" gave towers). So it hears only what is there."""
    p = re.sub(r'(?<=[.!?] )(No|Nobody|Nothing|Never|There (is|are) no)\b[^.]*\.', '', re.sub(r'\s+', ' ', p)); p = re.sub(r'[;,]?( and| or)? \bno [\w-]+( [\w-]+)?(?=[,.;:])', '', p); return re.sub(r'\s+', ' ', re.sub(r'\.( ?\.)+', '.', p)).strip()
if 'CITYZ' in e['blocks']: e['blocks']['CITYZ'] = CITY
if 'FORMLESS' in e['blocks']: e['blocks']['FORMLESS'] = 'The light is pure, empty, formless light, like sun through morning mist, soft and even' # God is never shown with a figure; every such painting is looked at
if 'HANDS' in e['blocks']: e['blocks']['HANDS'] = 'The frame holds only hands and forearms, cropped close at the elbows'
e['blocks'].update({k: v for k, v in {'NOPEOPLE': 'The place is deserted and silent', 'EMPTY': 'A pure, deserted landscape of earth, plants, water and sky',
    'RUBBLE': 'the ruins of a small ancient hill town: broken walls of pale grey-beige limestone, low heaps of rubble with grass growing on them, a few poor, flat-roofed huts between them'}.items() if k in e['blocks']})
def text(p):
    lonely = '{NOPEOPLE}' in p or '{EMPTY}' in p or bool(re.search(r'\bNo people\.', p)); p = re.sub(r'\bNo people\.', 'The place is empty and silent.', p)      # it paints what is named, even after "no"
    for _ in range(5): p = re.sub(r'\{(\w+)\}', lambda m: e['blocks'].get(m[1]) or (e['characters'][m[1]]['desc'] if m[1] in e['characters'] else m[0]), p)
    assert not re.search(r'\{\w+\}', p), p
    st = re.sub(r'where people are described[^.]*\.', '' if lonely else 'the people wear simple garments of linen or wool of that time.', e['style']); st = st.replace('ago: Cin', 'ago. Cin').replace(':  Cin', '. Cin')
    return plain(p + ' ' + st)
if subprocess.run(['git', 'clone', '-q', '--depth', '1', '-b', B, URL, OUT]).returncode: os.makedirs(OUT); subprocess.run(['git', 'init', '-q', '-b', B, OUT], check=True)
git = lambda *a: subprocess.run(['git', '-C', OUT, '-c', 'user.name=github-actions', '-c', 'user.email=github-actions@github.com', *a], check=True)
def send():      # a push that fails once (GitHub is busy) must not end the job
    for k in range(6):
        try: return git('push', '-q', URL, f'HEAD:refs/heads/{B}')
        except subprocess.CalledProcessError:
            if k == 5: raise
            time.sleep(20 * (k + 1))
T0 = time.time(); R = json.load(open(ROOT + '/pipeline/repaint.json')).get(U, {}); S = [dict(id=i if '~' in i else i + '~2', prompt=p or next(s['prompt'] for s in e['stills'] if s['id'] == i.partition('~')[0]), seed='23') for i, p in R.items() if not os.environ.get('ONLY') or i in os.environ['ONLY'].split(',')][K::N] if sys.argv[5:] == ['again'] else [s for s in e['stills'] if s['tag'] != 'REF' and s['id'] in os.environ['IDS'].split(',')] if os.environ.get('IDS') else [s for s in e['stills'] if s['tag'] != 'REF'][K::N]; print(U, len(S), 'pictures', flush=True)
for s in S:
    f = f"{OUT}/{s['id']}.jpg"
    if os.path.exists(f): continue
    try: urllib.request.urlopen(urllib.request.Request(f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/studio/out/paint/{U}/{s['id']}.jpg", method='HEAD'), timeout=30); print(s['id'], 'is painted on the Mac', flush=True); continue
    except OSError: pass
    if time.time() - T0 > 5 * 3600: print('time is over; start again for the rest'); break
    t = time.time(); r = subprocess.run(['./sd-cli', '--diffusion-model', D + 'zimage.gguf', '--vae', D + 'ae.safetensors', '--llm', D + 'qwen.gguf', '--steps', '8', '--cfg-scale', '1.0', '--diffusion-fa', '-W', '1344', '-H', '768', '--seed', s.get('seed', '11'), '-t', '4', '-p', text(s['prompt']), '-o', 'p.png'], capture_output=True, text=True)
    if not os.path.exists('p.png'): print(s['id'], 'FAILED', (r.stdout + r.stderr)[-800:], flush=True); continue
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'p.png', '-q:v', '1', f], check=True); os.remove('p.png'); print(s['id'], round(time.time() - t), 's', flush=True)
    git('add', '.'); git('commit', '-qm', s['id']); send()
