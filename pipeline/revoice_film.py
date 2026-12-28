#!/usr/bin/env python3
"""Give a finished part film its new voices. The picture is copied, not touched; only the sound is made again and laid on the same frames.
usage: revoice_film.py PART_ID OUT_DIR [publish]      Costs nothing. Needs gh, ffmpeg, the voice model and episodes/.
publish: the first film stays on the release as first-voices-..., the new one takes its name; so do the voice.flac files that the app is built from."""
import sys, os, re, json, time, subprocess, numpy as np, soundfile as sf
from scipy.signal import correlate
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
REPO = 'Arjun2908/bible-epic'; SR = 48000; FPS = 30; SPF = SR // FPS; TARGET = -17.0
def run(*a, **k): return subprocess.run(a, check=True, **k)
def out(*a): return subprocess.run(a, check=True, capture_output=True, text=True).stdout
def frames(p): return int(out('ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', p).strip().strip(','))
def release(tag): return json.loads(out('gh', 'api', f'repos/{REPO}/releases/tags/{tag}'))
def asset(tag, name): return next((a for a in release(tag)['assets'] if a['name'] == name), None)
def swap(tag, path, name):      # the old file keeps living under another name, so this can be undone
    r = release(tag); old = next((a for a in r['assets'] if a['name'] == name), None); had = any(a['name'] == 'first-voices-' + name for a in r['assets']); tmp = 'new-' + name
    for a in r['assets']:
        if a['name'] == tmp: run('gh', 'api', '-X', 'DELETE', f"repos/{REPO}/releases/assets/{a['id']}")
    os.link(path, os.path.dirname(path) + '/' + tmp); run('gh', 'release', 'upload', tag, os.path.dirname(path) + '/' + tmp, '-R', REPO); os.remove(os.path.dirname(path) + '/' + tmp)
    new = asset(tag, tmp); assert new and new['size'] == os.path.getsize(path), (tag, name)
    if old and (had or name.endswith('-light.mp4')): run('gh', 'api', '-X', 'DELETE', f"repos/{REPO}/releases/assets/{old['id']}", stdout=subprocess.DEVNULL)      # a second try: the first voices are already kept
    elif old: run('gh', 'api', '-X', 'PATCH', f"repos/{REPO}/releases/assets/{old['id']}", '-f', 'name=first-voices-' + name, stdout=subprocess.DEVNULL)
    run('gh', 'api', '-X', 'PATCH', f"repos/{REPO}/releases/assets/{new['id']}", '-f', 'name=' + name, stdout=subprocess.DEVNULL)
def shape(x):      # how loud the speech is, 50 times a second
    n = SR // 50; x = x[:len(x) // n * n].reshape(-1, n); e = np.sqrt((x ** 2).mean(1)); return np.log(e + 1e-3)
def lag(a, b):
    a, b = shape(a), shape(b); n = min(len(a), len(b)); a, b = a[:n] - a[:n].mean(), b[:n] - b[:n].mean(); c = correlate(b, a, 'full', 'fft') / np.sqrt((a @ a) * (b @ b)); m = n - 1; w = c[m - 100:m + 101]; return (int(np.argmax(w)) - 100) / 50, float(w.max())
def main():
    pid, d = sys.argv[1], os.path.abspath(sys.argv[2]); publish = sys.argv[3:] == ['publish']; os.makedirs(d, exist_ok=True); part = next(p for p in json.load(open(ROOT + '/compile/parts.json')) if p['id'] == pid); done = json.load(open(f'{ROOT}/compile/done/{pid}.json'))
    import revoice
    name = pid + '.mp4'; film = d + '/old.mp4'; a = asset(pid, 'first-voices-' + name) or asset(pid, name)
    for _ in range(6):
        with open(film, 'wb') as f: subprocess.run(['gh', 'api', '-H', 'Accept: application/octet-stream', f"repos/{REPO}/releases/assets/{a['id']}"], stdout=f)
        if os.path.getsize(film) == a['size']: break
        time.sleep(15)
    assert os.path.getsize(film) == a['size']; total = frames(film); snd = np.zeros((total * SPF, 2), np.float32)
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', film, '-vn', '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', '-rf64', 'auto', d + '/old.wav'); old = sf.SoundFile(d + '/old.wav')
    for i, u in enumerate(part['units']):
        revoice.unit(u); ep = json.load(open(f'{ROOT}/episodes/{u}/episode.json', encoding='utf-8')); o = f'{ROOT}/out/{u}'; json.dump(ep, open(o + '/episode.json', 'w')); run(sys.executable, HERE + '/mix.py', o + '/episode.json')
        w = o + '/narr/mix.wav'; r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', w, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); assert lufs > -30, (u, lufs)
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-af', f'volume={10 ** ((TARGET - lufs) / 20):.5f},alimiter=limit=0.89:attack=4:release=60:level=disabled:latency=1', '-c:a', 'pcm_f32le', d + '/b.wav'); x, _ = sf.read(d + '/b.wav', dtype='float32', always_2d=True)
        at = round(done['joins'][i] * FPS); end = next(s['t0'] for s in ep['shots'] if s['art'] == 'END'); nxt = round(done['joins'][i + 1] * FPS) if i + 1 < len(part['units']) else round(done['end'] * FPS); n = min(round(end * FPS), nxt - at); assert nxt - at - 3 <= round(end * FPS) <= nxt - at + 3, (u, nxt - at, end * FPS)
        x = x[:n * SPF].copy(); m = int(1.4 * SR); x[-m:] *= np.linspace(1, 0, m, dtype=np.float32)[:, None] ** 1.5; snd[at * SPF:at * SPF + len(x)] = x
        old.seek(at * SPF); s, c = lag(old.read(len(x), dtype='float32'), x.mean(1)); print(f'{u} at {at / FPS:.2f} s, {lufs:.1f} LUFS, the old and the new speech: {s:+.2f} s apart, alike {c:.2f}', flush=True); assert abs(s) <= .16 and c > .3, (u, s, c)      # a chapter that God speaks alone is read much more slowly than before: 0.44
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', o + '/narr/voice.wav', '-c:a', 'flac', o + '/voice.flac'); os.remove(w); os.remove(o + '/narr/voice.wav')
        os.makedirs(f'{d}/timelines/episodes/{u}/narr', exist_ok=True); os.replace(o + '/narr/timeline.json', f'{d}/timelines/episodes/{u}/narr/timeline.json')
    old.close(); os.remove(d + '/old.wav'); sf.write(d + '/all.wav', snd, SR, subtype='PCM_16', format='RF64'); new = f'{d}/{name}'
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', film, '-i', d + '/all.wav', '-map', '0:v', '-map', '1:a', '-map_metadata', '0', '-map_chapters', '0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', new); os.remove(d + '/all.wav')
    dur = float(out('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', new)); assert frames(new) == total and abs(dur - total / FPS) < .2, (frames(new), total, dur)
    h = lambda p: out('ffmpeg', '-v', 'error', '-i', p, '-map', '0:v', '-c', 'copy', '-f', 'md5', '-'); assert h(film) == h(new), 'the picture has changed'
    os.remove(film); print(pid, 'the picture is the same, frame for frame;', round(dur / 60, 1), 'min,', os.path.getsize(new), 'bytes', flush=True)
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(done['joins'][0] + 20), '-i', new, '-t', '90', '-vn', '-b:a', '96k', d + '/sample.mp3')
    small = f'{d}/{pid}-light.mp4'      # for keeping on a phone: a quarter of the size, nearly the same to the eye on a small screen
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', new, '-map', '0:v', '-map', '0:a', '-map_metadata', '0', '-map_chapters', '-1', '-vf', 'scale=1280:720:flags=lanczos', '-c:v', 'libx265', '-crf', '32', '-preset', 'medium', '-tag:v', 'hvc1', '-pix_fmt', 'yuv420p', '-x265-params', 'log-level=none:keyint=60:min-keyint=30', '-c:a', 'aac', '-b:a', '96k', '-ac', '2', '-movflags', '+faststart', small)
    assert frames(small) == total; print('light copy', os.path.getsize(small), 'bytes,', round(os.path.getsize(small) / dur * 3600 / 1e6), 'MB an hour', flush=True)
    if publish:
        for u in part['units']: swap(u, f'{ROOT}/out/{u}/voice.flac', 'voice.flac')
        swap(pid, new, name); swap(pid, small, pid + '-light.mp4'); print('published', flush=True)
if __name__ == '__main__': main()
