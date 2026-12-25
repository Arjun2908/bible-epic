#!/usr/bin/env python3
"""Machine listening: transcribe a compiled part and compare what is heard with the script, segment by segment. usage: listen.py FILM.mp4 PART.json OUT.json
Finds missing, cut-off or garbled narration. It does not judge tone, and unusual Bible names are often misheard, so read the flagged lines before changing anything."""
import sys, os, json, re, difflib, subprocess
import soundfile as sf
from faster_whisper import WhisperModel
film, part, dst = sys.argv[1:]; part = json.load(open(part)); root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', film, '-vn', '-ac', '1', '-ar', '16000', '/tmp/a.wav'], check=True)
segs, _ = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=os.cpu_count()).transcribe(sf.read('/tmp/a.wav', dtype='float32')[0], word_timestamps=True, vad_filter=True, condition_on_previous_text=False)
W = [(w.start, w.end, w.word) for s in segs for w in s.words]; norm = lambda t: re.sub(r"[^a-z' ]", ' ', t.lower().replace('’', "'")).split()
rows, said, hit = [], 0, 0
for u, off in zip(part['units'], part['joins']):
    ep = json.load(open(f'{root}/episodes/{u}/episode.json')); tl = json.load(open(f'{root}/episodes/{u}/narr/timeline.json'))
    for b, t in zip(ep['beats'], tl['beats']):
        for s, x in zip(b['segs'], t['segs']):
            a, z = x['start'] + off, x['end'] + off; want = norm(s['text']); got = [q for w in W if w[1] > a - 0.35 and w[0] < z + 0.35 for q in norm(w[2])]
            m = sum(k.size for k in difflib.SequenceMatcher(None, want, got, autojunk=False).get_matching_blocks()); said += len(want); hit += m
            if len(want) >= 4 and m / len(want) < 0.6: r = b['ref']; rows.append(dict(at=f'{int(a) // 60}:{int(a) % 60:02d}', unit=u, ref=f"{r['book']} {r['ch']}:{r['v'][0]}", match=round(m / len(want), 2), script=s['text'], heard=' '.join(got)))
json.dump(dict(part=part['id'], words=said, heard_share=round(hit / max(said, 1), 4), flagged=sorted(rows, key=lambda r: r['match'])), open(dst, 'w'), indent=1, ensure_ascii=False)
print(part['id'], said, 'words', f'{hit / max(said, 1):.1%} heard as written,', len(rows), 'lines flagged')
