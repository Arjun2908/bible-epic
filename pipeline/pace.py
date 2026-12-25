#!/usr/bin/env python3
"""Give picture-rich verses room to breathe: sets the `pause` after a beat (silence with music and moving pictures) so that its shots average at least TARGET seconds.
usage: pace.py EPISODE.json [target=3.6] [most_extra=6]     (needs out/<id>/narr/timeline.json of a first narration; afterwards narrate again, then autoshots.py)
Only silence is added: no spoken word changes. Pictures that still do not fit are left out by "min_shot" in layout.json."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); path = sys.argv[1]; target = float(sys.argv[2]) if len(sys.argv) > 2 else 3.6; most = float(sys.argv[3]) if len(sys.argv) > 3 else 6.0
ep = json.load(open(path, encoding='utf-8')); tl = {b['id']: b for b in json.load(open(os.path.join(ROOT, 'out', ep['id'], 'narr', 'timeline.json')))['beats']}
lay = json.load(open(os.path.join(os.path.dirname(os.path.abspath(path)), 'layout.json'))); n = {b['id']: 0 for b in ep['beats']}
for s in ep['stills']:
    i = s['id']
    if s.get('tag') == 'REF' or i.startswith('REF-'): continue
    b = lay.get('beat_of', {}).get(i)
    if not b and s.get('verses') and not lay.get('letters'):
        m = re.match(r'(?:(\d+):|v)?(\d+)', str(s['verses'])); ch, v = m[1] and int(m[1]), int(m[2])
        b = next(x['id'] for x in ep['beats'] if (ch is None or x['ref']['ch'] == ch) and x['ref']['v'][0] <= v <= x['ref']['v'][1])
    if not b: m = re.fullmatch(r'([A-Z]+)(\d+)([a-z]?)', i); b = f"{lay['letters'][m[1]]}{int(m[2]):02d}"
    n[b] += 1
extra = 0
for b in ep['beats']:
    b.pop('pause', None); spoken = tl[b['id']]['end'] - tl[b['id']]['start']; p = min(max(target * n[b['id']] - spoken, 0.85), 0.85 + most)
    if p > 1.0: b['pause'] = round(p, 2); extra += p - 0.85
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print(f"{ep['id']}: {extra:.0f} s of silence added in {sum('pause' in b for b in ep['beats'])} of {len(ep['beats'])} beats")
