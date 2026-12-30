#!/usr/bin/env python3
"""Fetch pictures and clips that an episode borrows from units already banked (list "reuse" in episode.json), before assembly.
usage: reuse.py EPISODE.json [--units s01e01a,... | --no-fetch]   (needs gh; copies files, generates nothing, costs nothing; --no-fetch only writes the merged episode.json, enough for laying shots)
Writes out/<id>/stills/<reuse id>_t1.jpg and out/<id>/clips/V-<reuse id>.mp4, and out/<id>/episode.json: the episode with an ordinary still and clip entry for every borrowed picture.
Lay the shots in that copy (or copy the shots back) and give it to gate.py, mix.py and assemble.py. Never give it to generate.py."""
import sys, os, glob, io, json, shutil, subprocess, time, urllib.request, zipfile, tempfile
REPO = 'Arjun2908/bible-epic'
def gh(*a):
    if os.environ.get('NO_GH'): return urllib.request.urlopen(urllib.request.Request('https://api.github.com/' + a[-1], headers={'User-Agent': 'emmaus-studio'}), timeout=60).read()      # the Mac: the repo is public, no sign-in needed
    return subprocess.run(['gh', 'api', *a], check=True, capture_output=True).stdout
class Far(io.RawIOBase):      # a file on the web, read piece by piece: a borrowed picture or clip is a few MB, its zip up to 3 GB
    def __init__(s, url, size): s.url, s.size, s.at = url, size, 0
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.at
    def seek(s, o, w=0): s.at = (0, s.at, s.size)[w] + o; return s.at
    def readinto(s, b):
        if s.at >= s.size or not len(b): return 0
        for k in range(5):
            try:
                with urllib.request.urlopen(urllib.request.Request(s.url, headers={'Range': f'bytes={s.at}-{min(s.size, s.at + len(b)) - 1}'}), timeout=90) as r:
                    assert r.status == 206; d = r.read()
                b[:len(d)] = d; s.at += len(d); return len(d)
            except (OSError, AssertionError) as e: err = e; time.sleep(3 * k)
        raise OSError(f'could not read {s.url}: {err}')
def main():
    path = sys.argv[1]; ep = json.load(open(path, encoding='utf-8')); root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(path))))
    only = set(sys.argv[3].split(',')) if len(sys.argv) > 3 and sys.argv[2] == '--units' else None
    out = os.path.join(root, 'out', ep['id']); os.makedirs(out + '/stills', exist_ok=True); os.makedirs(out + '/clips', exist_ok=True); missing = []
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(path)), 'made', '*_t1.jpg')): shutil.copy(f, out + '/stills/')      # pictures made in code without credits (pipeline/cutout.py), kept in the repo
    for r in ep.get('reuse', []):                                  # a picture that lies in the repo (a crop of a character sheet, a map, a text card): {"id", "tag", "file": "episodes/<id>/art/X.jpg", "note"}
        if r.get('file'): shutil.copy(os.path.join(root, r['file']), f"{out}/stills/{r['id']}_t1.jpg")
    lent = [r for r in ep.get('reuse', []) if not r.get('file')]
    for unit in dict.fromkeys(r['unit'] for r in lent) if '--no-fetch' not in sys.argv else []:
        if only and unit not in only: continue
        want = {}
        for r in lent:
            if r['unit'] != unit: continue
            want.setdefault(f"stills/{r['still']}_t{r['take']}.jpg", []).append(f"{out}/stills/{r['id']}_t1.jpg")      # a list: one picture may be borrowed twice
            if r['clip']: want.setdefault(f"clips/{r['clip']}.mp4", []).append(f"{out}/clips/V-{r['id']}.mp4")
        want = {k: v for k, v in want.items() if not all(os.path.exists(x) and os.path.getsize(x) for x in v)}
        for asset in json.loads(gh(f'repos/{REPO}/releases/tags/{unit}'))['assets'] if want else []:
            if not asset['name'].endswith('.zip') or not want: continue
            if asset['name'] == 'media.zip' and not any(k.startswith('stills/') for k in want): continue
            if asset['name'].startswith('clips-') and not any(k.startswith('clips/') for k in want): continue
            try:
                with zipfile.ZipFile(io.BufferedReader(Far(asset['browser_download_url'], asset['size']), 1 << 20)) as f:
                    for n in [n for n in f.namelist() if n in want]:
                        data = f.read(n)
                        for x in want.pop(n): open(x, 'wb').write(data)
                continue
            except (OSError, zipfile.BadZipFile) as e: print(unit, asset['name'], 'whole, because', e, flush=True)
            with tempfile.TemporaryDirectory(dir=out) as tmp:
                z = os.path.join(tmp, 'a.zip')
                for _ in range(4):                                   # downloads break off now and then
                    with open(z, 'wb') as f: subprocess.run(['gh', 'api', '-H', 'Accept: application/octet-stream', f"repos/{REPO}/releases/assets/{asset['id']}"], stdout=f)
                    if os.path.getsize(z) == asset['size']: break
                else: raise SystemExit(f"could not download {unit} {asset['name']}")
                with zipfile.ZipFile(z) as f:
                    for n in f.namelist():
                        if n in want:
                            data = f.read(n)
                            for x in want.pop(n): open(x, 'wb').write(data)
        for r in lent:                                             # no clip was kept for this picture: the painting itself with a camera move
            if r['unit'] == unit and f"clips/{r['clip']}.mp4" in want: print(unit, r['still'], 'has no clip any more'); r['clip'] = None
        missing += [f'{unit}: {k}' for k in want if k.startswith('stills/')]; print(unit, 'done', flush=True)
    for r in ep.get('reuse', []):
        ep['stills'].append({'id': r['id'], 'tag': r['tag'], 'refs': [], 'prompt': f"(from the repo: {r['file']}) {r.get('note', '')}" if r.get('file') else f"(borrowed from {r['unit']} {r['still']})"}); ep['selects'][r['id']] = 1
        if r.get('clip'):
            src = json.load(open(os.path.join(root, 'episodes', r['unit'], 'episode.json'), encoding='utf-8')); cut = next((c.get('cut') for c in src['clips'] if c['id'] == r['clip']), None)
            ep['clips'].append({'id': 'V-' + r['id'], 'from': r['id'], 'duration': 6, 'prompt': f"(borrowed from {r['unit']} {r['clip']})", **({'cut': cut} if cut else {})})   # only the good seconds of a borrowed clip
    json.dump(ep, open(out + '/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('missing:', missing or 'nothing'); return 1 if missing else 0
if __name__ == '__main__': sys.exit(main())
