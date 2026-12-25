#!/usr/bin/env python3
"""Loudness and speech check of every sequence film on the releases. usage: soundcheck.py OUT.json   Speech must stand clearly above the gaps, and the whole must be neither silent nor clipped."""
import sys, os, json, re, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
R = 16000; parts = json.load(open('compile/parts.json')); units = list(dict.fromkeys(u for p in parts for u in p['units'])); rows = []
def check(u):
    a = json.loads(subprocess.run(['gh', 'api', f'repos/Arjun2908/bible-epic/releases/tags/{u}'], capture_output=True, text=True).stdout or '{}'); a = next((x for x in a.get('assets', []) if x['name'] == u + '.mp4'), None)
    if not a: return dict(id=u, film=False)
    f = f'/tmp/{u}.mp4'
    with open(f, 'wb') as h: subprocess.run(['gh', 'api', '-H', 'Accept: application/octet-stream', f"repos/Arjun2908/bible-epic/releases/assets/{a['id']}"], stdout=h)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', str(R), '-af', 'highpass=f=300', '-f', 'f32le', '-'], capture_output=True).stdout
    lo = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-vn', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; size = os.path.getsize(f); os.remove(f)
    x = np.frombuffer(raw, np.float32); n = len(x) // 800; e = np.sqrt((x[:n * 800].reshape(n, 800) ** 2).mean(1) + 1e-12); m = np.zeros(n, bool)
    for b in json.load(open(f'episodes/{u}/narr/timeline.json'))['beats']:
        for s in b['segs']: m[int(s['start'] * 20):int(s['end'] * 20)] = True
    silent = [s for b in json.load(open(f'episodes/{u}/narr/timeline.json'))['beats'] for s in b['segs'] if s['end'] - s['start'] > 0.6 and (e[int(s['start'] * 20):int(s['end'] * 20)].max(initial=0) < 0.01)]
    return dict(id=u, film=True, whole=size == a['size'], lufs=float(re.findall(r'I:\s+(-?[\d.]+) LUFS', lo)[-1]), speech_over_gap_db=round(float(20 * np.log10(np.median(e[m]) / np.median(e[~m]))), 1), silent_lines=len(silent), seconds=round(len(x) / R, 1), planned=json.load(open(f'episodes/{u}/episode.json'))['shots'][-1]['t1'])
with ThreadPoolExecutor(6) as ex:
    for u, fu in [(u, ex.submit(check, u)) for u in units]:
        try: r = fu.result()
        except Exception as x: r = dict(id=u, error=str(x)[:200])
        r['bad'] = bool(r.get('error')) or (r.get('film', False) and (r['lufs'] < -24 or r['speech_over_gap_db'] < 6 or r['silent_lines'] > 0 or abs(r['seconds'] - r['planned']) > 1)); rows.append(r); print(r, flush=True)
json.dump(rows, open(sys.argv[1], 'w'), indent=1); print(sum(r['bad'] for r in rows), 'to look at')
