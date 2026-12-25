#!/usr/bin/env python3
"""Score and final mix for an episode: synthesized underscore ducked under the narration.
usage: mix.py EPISODE.json   (reads out/<id>/narr/voice.wav + timeline.json, writes out/<id>/narr/mix.wav)
Cue times come from the episode's "cues": {"tension": [t0, t1], "swell": [t0, t1], "strike": t, "resolve": t}.
"strike": null = no blow and no low pulse (quiet chapters). Before "resolve" the harmony moves in D minor, after it in D major."""
import sys, os, json
import numpy as np
from scipy.signal import fftconvolve, oaconvolve, butter, sosfilt
from scipy.io import wavfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(sys.argv[1], encoding='utf-8')); media = os.path.join(ROOT, 'out', ep['id'], 'narr')
tl = json.load(open(media + '/timeline.json')); DUR = ep['shots'][-1]['t1']; cues = ep.get('cues', {})
SR = 48000; N = int(SR * DUR); t = np.arange(N) / SR; TAU = 2 * np.pi; rng = np.random.default_rng(11)
def ss(x, a, b):
    k = np.clip((x - a) / max(b - a, 1e-3), 0, 1); return k * k * (3 - 2 * k)      # equal times used to give 0/0, and one such sample made a whole film silent (s08e08b, 25 Dec 2026)
def tone(f, harm=(1.0,), det=0.0, ph=0.0):
    return sum(a * np.sin(TAU * f * k * (1 + det) * t + ph * k) for k, a in enumerate(harm, 1))
def band(x, lo, hi): return sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)
def st(fn): return np.stack([fn(0), fn(1)], axis=1)
def reverb(x, decay, length=3.2, seed=1):
    r = np.random.default_rng(seed); n = int(SR * length); ti = np.arange(n) / SR; out = np.zeros_like(x)
    for c in range(2):
        ir = band(r.normal(0, 1, n) * np.exp(-ti / decay), 150, 6000); ir /= np.sqrt(np.sum(ir ** 2)); out[:, c] = oaconvolve(x[:, c], ir)[:len(x)]
    return out
resolve = cues.get('resolve', DUR * 0.85); tens = cues.get('tension', [DUR * 0.55, resolve]); strike = cues.get('strike', resolve - 2.5); calm = strike is None; strike = DUR + 9 if calm else strike; swell = cues.get('swell', [resolve - 20, resolve - 15])
if len(swell) == 1: swell = [swell[0], swell[0] + 5]      # a layout that names only the start: five seconds, like the default
L = np.zeros((N, 2)); h = (1.0, 0.5, 0.33, 0.2, 0.12)
drone = ss(t, 0, 3) * (1 - ss(t, DUR - 4, DUR))
for f, a in ((73.42, 0.9), (110.0, 0.30), (146.83, 0.5)):
    L += a * 0.05 * st(lambda c: tone(f, h, 0.0012 if c else -0.0012, c * 0.7)) * drone[:, None]
# Slow moving harmony over the D pedal: soft pads, nine seconds a chord, and now and then a plucked note of the chord. Changes colour at the resolve.
NOTE = lambda m: 440.0 * 2 ** ((m - 69) / 12.0)
MINOR = [(50, 57, 62, 65), (50, 58, 62, 65), (53, 57, 60, 65), (52, 55, 60, 64), (50, 57, 62, 65), (50, 55, 58, 62), (50, 58, 62, 65), (52, 57, 60, 64)]    # Dm Bb F C Dm Gm Bb Am
MAJOR = [(50, 57, 62, 66), (50, 55, 59, 62), (50, 59, 62, 66), (52, 57, 61, 64), (50, 57, 62, 66), (52, 55, 59, 64), (50, 55, 59, 62), (50, 57, 62, 66)]    # D G Bm A D Em G D
def add(t0, sig):      # sig: (n, 2)
    i = int(t0 * SR); j = max(-i, 0); n = min(len(sig), N - i)
    if n > j: L[i + j:i + n] += sig[j:n]
def pads(chords, start, stop, gain):
    k, at0 = 0, start
    while at0 < stop:
        ln = min(9.2, stop - at0 + 2.0); n = int((ln + 3.0) * SR); x = np.arange(n) / SR; env = ss(x, 0, 3.0) * (1 - ss(x, ln, ln + 3.0)); sig = np.zeros((n, 2))
        for v, m in enumerate(chords[k % len(chords)]):
            f = NOTE(m)
            for c in range(2):
                for det in (-0.0013, 0.0011): sig[:, c] += sum(a * np.sin(TAU * f * h_ * (1 + det * (1 if c else -1)) * x + v + h_ * c) for h_, a in ((1, 1.0), (2, 0.35), (3, 0.16), (4, 0.06)))
        add(at0, sig * (gain * env * (0.85 + 0.15 * np.sin(TAU * 0.07 * (x + at0))))[:, None])
        for p_ in range(3):      # plucked notes, a harp far away
            d0 = 0.6 + p_ * 2.7 + rng.uniform(-0.25, 0.25); m = chords[k % len(chords)][int(rng.integers(1, 4))] + 12; n2 = int(3.2 * SR); y = np.arange(n2) / SR; pan = rng.uniform(0.35, 0.65)
            s_ = sum(a * np.sin(TAU * NOTE(m) * h_ * y) * np.exp(-y * (1.3 + 0.9 * h_)) for h_, a in ((1, 1.0), (2, 0.5), (3, 0.25), (4, 0.12))) * ss(y, 0, 0.006)
            if d0 < ln: add(at0 + d0, np.stack([s_ * (1 - pan), s_ * pan], axis=1) * gain * 4.0)
        k += 1; at0 += 9.2
if resolve > 6: pads(MINOR, 2.0, resolve - 1.0, 0.0085)
pads(MAJOR, max(resolve, 0.0), DUR - 4, 0.0095)
tension = 0 * t if calm else ss(t, tens[0], tens[0] + 6) * (1 - ss(t, strike - 0.2, strike))             # low pulse through the confrontation
beat = 0.92; ph = np.mod(t - tens[0], beat)
thump = np.sin(TAU * 52 * ph) * np.exp(-ph / 0.16) * (0.5 + 0.5 * ss(t, tens[0], strike))
L += 0.16 * (thump * tension)[:, None]
L += 0.022 * st(lambda c: tone(155.56, (1, 0.5, 0.25), 0.002 if c else -0.002)) * (tension * (0.5 + 0.5 * np.sin(TAU * 0.11 * t)))[:, None]   # uneasy minor second
sw = ss(t, swell[0], swell[1]) * (1 - ss(t, swell[1], swell[1] + 2.5))                 # rising pad under the declaration
for f in (220.0, 293.66, 440.0):
    L += 0.022 * st(lambda c: tone(f, (1, 0.5, 0.3, 0.15), 0.0015 if c else -0.0015)) * sw[:, None]
tb = np.clip(t - strike, 0, None); hit = (t >= strike) * np.exp(-tb / 1.2)
L += 0.30 * (np.sin(TAU * (38 * tb - 4 * tb ** 2 * (tb < 1))) * hit * ss(t, strike, strike + 0.02))[:, None]
for f, a in ((587.33, 1.0), (880.0, 0.6), (1174.66, 0.4)):
    L += 0.022 * a * st(lambda c: np.sin(TAU * f * (1 + (0.0007 if c else -0.0007)) * t)) * ((t >= strike) * np.exp(-tb / 2.4))[:, None]
maj = (ss(t, resolve, resolve + 5) ** 1.3) * (1 - ss(t, resolve + 9, resolve + 16))           # one full D major chord at the resolve, then the pads carry it
hh = tuple(1 / k ** 1.35 for k in range(1, 7))
for f, a in zip((146.83, 220.0, 293.66, 369.99, 440.0, 587.33, 739.99), (0.9, 0.8, 1.0, 0.9, 0.8, 0.6, 0.4)):
    for det in (-0.0016, 0.0, 0.0016):
        L += 0.0035 * a * st(lambda c: tone(f, hh, det + (0.0004 if c else -0.0004), det * 900 + c)) * maj[:, None]
music = L * 0.72 + reverb(L, 1.0) * 0.5; music *= (ss(t, 0, 0.6) * (1 - ss(t, DUR - 1, DUR)))[:, None]; music = np.tanh(music * 0.26 / np.sqrt(np.mean(music ** 2)))      # set by loudness, not by the peak: one loud strike must not make the rest inaudible
sr, v = wavfile.read(media + '/voice.wav'); v = v.astype(np.float64) / (32768.0 if v.dtype == np.int16 else 1.0)
if v.ndim > 1: v = v[:, 0]
assert sr == SR, sr
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]; voice *= 0.085 / (np.sqrt(np.mean(voice[np.abs(voice) > 1e-4] ** 2)) + 1e-9)
active = np.zeros(N)
for b in tl['beats']:
    for s in b['segs']: active[max(int((s['start'] - 0.25) * SR), 0):min(int((s['end'] + 0.35) * SR), N)] = 1
win = np.hanning(int(0.35 * SR)); duck = oaconvolve(active, win / win.sum(), mode='same')
vs = np.stack([voice, voice], axis=1); vmix = vs + reverb(vs, 0.5, 2.0, 2) * 0.15
mix = music * (0.36 * (1 - 0.55 * duck))[:, None] + vmix * 2.3
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.15) / np.tanh(1.15) * 0.89
assert np.isfinite(mix).all() and np.sqrt(np.mean(mix ** 2)) > 0.01, 'the mix is silent or broken: look at the cue times'
wavfile.write(media + '/mix.wav', SR, (mix * 32767).astype(np.int16))
db = lambda x: round(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12), 1)
print('mix written | voice dB', db((vmix * 2.3)[active > 0.5]), '| music under voice dB', db((music * (0.36 * (1 - 0.55 * duck))[:, None])[active > 0.5]))
