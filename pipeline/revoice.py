#!/usr/bin/env python3
"""Speak a finished film again with better voices, on exactly the same clock: every line begins where it began, so pictures, captions and the app's words stay right.
usage: revoice.py UNIT...   -> out/UNIT/narr/voice.wav + timeline.json (then mix.py)     KOKORO=folder of the model (default ./tts)
pipeline/cast.json says who speaks: "N" the narrator, "G" God the Father (every part that had his old voice). names.txt says how names are spoken."""
import sys, os, re, json, time, numpy as np, soundfile as sf
from scipy.signal import resample_poly, oaconvolve, butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE); import names
from kokoro_onnx import Kokoro
T = os.environ.get('KOKORO', os.path.join(ROOT, 'tts')); k = Kokoro(T + '/kokoro-v1.0.onnx', T + '/voices-v1.0.bin'); SR = 48000
CAST = json.load(open(HERE + '/cast.json')); OLD_GOD = 'bm_george -2'
def style(v): return sum(k.get_voice_style(n) * w for n, w in v.items()) if isinstance(v, dict) else v
def clean(t): return re.sub(r'\b[A-Z]{2,}\b', lambda m: m[0].lower() if len(m[0]) <= 3 and m[0] != 'GOD' else m[0].capitalize(), t).replace('’', "'").replace('“', '"').replace('”', '"').replace('—', ': ')
def hall(x, decay, wet):      # a wide room, only for the voice of God
    r = np.random.default_rng(2); n = int(SR * 3); ir = sosfilt(butter(2, [120, 4500], btype='band', fs=SR, output='sos'), r.normal(0, 1, n) * np.exp(-np.arange(n) / SR / decay)); ir /= np.sqrt((ir ** 2).sum()); y = np.concatenate([x, np.zeros(SR * 2)]); return y + oaconvolve(y, ir)[:len(y)] * wet
def speak(c, text, speed):
    british = c['lang'] == 'en-gb'; s, sr = k.create(names.phon(clean(text), c['lang']), voice=style(c['voice']), speed=float(np.clip(speed * 2 ** (-c['semi'] / 12), .5, 2)), lang=c['lang'], is_phonemes=True); s = np.asarray(s, np.float64)
    i = np.where(np.abs(s) > .012 * np.abs(s).max())[0]; s = resample_poly(s[max(i[0] - int(.02 * sr), 0):min(i[-1] + int(.1 * sr), len(s))], SR, sr)
    return resample_poly(s, round(1000 * 2 ** (-c['semi'] / 12)), 1000) if c['semi'] else s
def who(sp, spec, all_):
    if sp == 'N': return CAST['N']
    if spec == OLD_GOD: return CAST['G']
    v, *n = spec.split()
    if v == 'bm_lewis': v = 'am_onyx' if any(x.startswith('bm_fable') for x in all_) else 'bm_fable'      # his voice belongs to God the Father now, and is half of the narrator's: nobody else sounds like that
    return dict(voice=v, semi=float(n[0]) if n else 0., speed=.95, lang='en-gb' if v[0] == 'b' else 'en-us')
def unit(u):
    ep = json.load(open(f'{ROOT}/episodes/{u}/episode.json', encoding='utf-8')); tl = json.load(open(f'{ROOT}/episodes/{u}/narr/timeline.json', encoding='utf-8')); out = f'{ROOT}/out/{u}/narr'; os.makedirs(out, exist_ok=True)
    S = [s for b in tl['beats'] for s in b['segs']]; mix = np.zeros(int((tl['total'] + 1) * SR)); worst = 1; t = time.time()
    for i, s in enumerate(S):
        c = who(s['sp'], ep.get('voices', {}).get(s['sp'], ''), ep.get('voices', {}).values()); room = (S[i + 1]['start'] if i + 1 < len(S) else tl['total']) - s['start'] - (.14 if i + 1 < len(S) and S[i + 1]['start'] - s['end'] < .5 else .32)
        x = speak(c, s['text'], c['speed']); fast = 1
        for _ in range(3):      # a calmer reader takes longer: what does not fit is read a little faster, never cut
            if len(x) / SR <= room: break
            fast *= len(x) / SR / room * 1.015; x = speak(c, s['text'], c['speed'] * fast)
        assert len(x) / SR < room + .12, (u, s, len(x) / SR, room); worst = max(worst, fast); s['end'] = round(s['start'] + len(x) / SR, 2)
        x *= .085 / np.sqrt(np.mean(x ** 2)); n = int(.008 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
        if c.get('hall'): x = hall(x, *c['hall'])
        j = int(s['start'] * SR); m = min(len(x), len(mix) - j); mix[j:j + m] += x[:m]
    for b in tl['beats']: b['end'] = b['segs'][-1]['end']
    sf.write(out + '/voice.wav', mix[:int(tl['total'] * SR)] * (.85 / np.abs(mix).max()), SR, subtype='PCM_16'); json.dump(tl, open(out + '/timeline.json', 'w'), indent=1, ensure_ascii=False)
    print(u, len(S), 'lines', round(tl['total']), 's, made in', round(time.time() - t), 's, fastest line', round(worst, 2), flush=True)
def fresh(u):
    """A part that was never a film: spoken from the start in its own time, like narrate.py, with the voices of cast.json."""
    ep = json.load(open(f'{ROOT}/episodes/{u}/episode.json', encoding='utf-8')); out = f'{ROOT}/out/{u}/narr'; os.makedirs(out, exist_ok=True); V = ep.get('voices', {}); t = 1.0; beats = []; track = []
    for b in ep['beats']:
        segs = []; t0 = t
        for j, s in enumerate(b['segs']):
            assert s['sp'] == 'N' or s['sp'] in V, ('no voice for', s['sp']); c = who(s['sp'], V.get(s['sp'], ''), V.values()); x = speak(c, s['text'], c['speed']); x *= .085 / np.sqrt(np.mean(x ** 2)); n = int(.008 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); e = t + len(x) / SR
            segs.append(dict(sp=s['sp'], text=s['text'], start=round(t, 2), end=round(e, 2))); track.append((t, hall(x, *c['hall']) if c.get('hall') else x)); t = e + (.3 if j < len(b['segs']) - 1 else 0)
        beats.append(dict(id=b['id'], start=round(t0, 2), end=round(t, 2), segs=segs)); t += b.get('pause', .85)
    total = t + 1.5; mix = np.zeros(int((total + 3) * SR))
    for st, x in track: j = int(st * SR); mix[j:j + len(x)] += x[:len(mix) - j]
    sf.write(out + '/voice.wav', mix[:int(total * SR)] * (.85 / np.abs(mix).max()), SR, subtype='PCM_16'); json.dump(dict(total=round(total, 2), beats=beats), open(out + '/timeline.json', 'w'), indent=1, ensure_ascii=False); print(u, 'spoken new,', round(total), 's', flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'fresh': [fresh(u) for u in sys.argv[2:]]
    else: [unit(u) for u in sys.argv[1:]]
