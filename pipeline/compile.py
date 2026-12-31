#!/usr/bin/env python3
"""Join finished sequence films into one watchable part: one title, no end card between sequences, one closing page with the accuracy notes.
usage: compile.py PART_ID OUT_DIR     (parts are listed in compile/parts.json; needs gh and ffmpeg; costs no credits)
The picture is copied, not encoded again, except the last seconds of each sequence (fade to black) and the title and closing pages. The sound is levelled per sequence and faded at each join."""
import sys, os, json, subprocess, re, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, soundfile as sf
from assemble import W, H, FPS, ROOT, IVORY, GOLD, ss, font, line_img, blit, wrap
REPO = 'Arjun2908/bible-epic'; SR = 48000; SPF = SR // FPS; TARGET = -17.0
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '5M', '-bufsize', '10M', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-video_track_timescale', '15360']
def run(*a, **k): return subprocess.run(a, check=True, **k)
def out(*a): return subprocess.run(a, check=True, capture_output=True, text=True).stdout
def frames(p): return int(out('ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', p).strip().strip(','))
def fetch(unit, path):
    if os.environ.get('UNITS_DIR'): import shutil; shutil.copy(f"{os.environ['UNITS_DIR']}/{unit}.mp4", path); return      # test films: units rendered in the same run
    a = next(x for x in json.loads(out('gh', 'api', f'repos/{REPO}/releases/tags/{unit}'))['assets'] if x['name'] == unit + '.mp4')
    for _ in range(4):
        with open(path, 'wb') as f: subprocess.run(['gh', 'api', '-H', 'Accept: application/octet-stream', f"repos/{REPO}/releases/assets/{a['id']}"], stdout=f)
        if os.path.getsize(path) == a['size']: return
    raise SystemExit(f'could not download {unit}')
def fit(text, name, size, weight, color, tracking=0, most=1700):
    ln = line_img(text, font(name, size, weight), color, tracking)
    while ln['w'] > most and size > 24: size -= 3; tracking = int(tracking * 0.93); ln = line_img(text, font(name, size, weight), color, tracking)
    return ln
def page(lines, seconds, back, path, fade=1.0):
    """lines: [(line image, y 0-1)]; back: a dimmed picture or None"""
    n = int(seconds * FPS); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *ENC, path], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS; f = np.zeros((H, W, 3), np.float32) if back is None else back.copy()
        a = float(ss(t, 0.3, 0.3 + fade) * (1 - ss(t, seconds - fade, seconds - 0.1)))
        f *= a
        for ln, y in lines: blit(f, ln, W / 2, y * H, a)
        p.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0; return n
def main():
    part = next(p for p in json.load(open(os.path.join(ROOT, 'compile', 'parts.json'))) if p['id'] == sys.argv[1]); d = os.path.abspath(sys.argv[2]); os.makedirs(d, exist_ok=True); tmp = d + '/tmp'; os.makedirs(tmp, exist_ok=True)
    seq, audio, chapters, notes, at = [], [], [], [], 0
    def add(path, n, snd=None):
        nonlocal at
        real = frames(path); assert real == n, (path, real, n)
        seq.append((path, n)); x = np.zeros((n * SPF, 2), np.float32)
        if snd is not None: m = min(len(x), len(snd)); x[:m] = snd[:m]
        audio.append(x); at += n
    for i, u in enumerate(part['units']):
        ep = json.load(open(os.path.join(ROOT, 'episodes', u, 'episode.json'), encoding='utf-8')); src = f'{tmp}/{u}.mp4'; fetch(u, src)
        total = frames(src); end = next(s['t0'] for s in ep['shots'] if s['art'] == 'END'); cut = min(int(round(end * FPS)), total)
        assert abs(total - round(ep['shots'][-1]['t1'] * FPS)) < 20, (u, 'film and shot list differ in length: render the film again', total, ep['shots'][-1]['t1'] * FPS)
        if i == 0:
            run('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(min(ep['shots'][0]['t1'] * 0.8, 4)), '-i', src, '-frames:v', '1', tmp + '/b.png')
            pic = cv2.imread(tmp + '/b.png')[:int(H * 0.68), int(W * 0.16):int(W * 0.84)]      # the part above the caption
            back = cv2.GaussianBlur(cv2.resize(pic, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 6).astype(np.float32) * 0.28
            n = page([(fit(part['title'].upper(), 'Cinzel[wght].ttf', 100, 500, IVORY, 14), 0.38), (fit(part['passage'], 'CormorantGaramond[wght].ttf', 48, 500, GOLD), 0.53)], 5.5, back, tmp + '/title.mp4'); add(tmp + '/title.mp4', n)
        keys = sorted(float(x.split(',')[0]) for x in out('ffprobe', '-v', 'error', '-select_streams', 'v', '-skip_frame', 'nokey', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', src).split() if x.strip(','))
        k = max(int(round(x * FPS)) for x in keys if round(x * FPS) <= cut - 45)
        if k:
            run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_times', f'{(k - 0.5) / FPS:.5f}', '-segment_format', 'mp4', '-reset_timestamps', '1', f'{tmp}/{u}_%d.mp4')
        run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{k / FPS - 0.004 if k else 0:.5f}', '-i', src, '-map', '0:v', '-frames:v', str(cut - k), '-vf', f'fade=t=out:st={(cut - k) / FPS - 1.0:.3f}:d=0.95', *ENC, f'{tmp}/{u}_tail.mp4')
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vn', '-ac', '2', '-ar', str(SR), '-c:a', 'pcm_f32le', tmp + '/a.wav'); x, _ = sf.read(tmp + '/a.wav', dtype='float32')
        r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp + '/a.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
        assert lufs > -30, (u, 'has no sound or almost none: render it again before compiling', lufs)
        g = 10 ** ((TARGET - lufs) / 20)      # level by loudness; a limiter with look-ahead catches the few peaks
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', tmp + '/a.wav', '-af', f'volume={g:.5f},alimiter=limit=0.89:attack=4:release=60:level=disabled:latency=1', '-c:a', 'pcm_f32le', tmp + '/b.wav'); y, _ = sf.read(tmp + '/b.wav', dtype='float32')
        assert abs(len(y) - len(x)) < 100, (len(x), len(y)); x = y[:cut * SPF].copy(); m = int(1.4 * SR); x[-m:] *= np.linspace(1, 0, m, dtype=np.float32)[:, None] ** 1.5
        chapters.append((at, part.get('titles', {}).get(u) or ep.get('card_title', ep['title']), re.sub(r'[,;]? *\(?selected verses\)?$', '', ep['passage']))); print(f"{at / FPS / 60:6.2f} min {u} {ep['passage']}: {cut / FPS:.1f} s, {lufs:.1f} LUFS, gain {20 * math.log10(g):+.1f} dB", flush=True)
        if k: add(f'{tmp}/{u}_0.mp4', k, x[:k * SPF])
        add(f'{tmp}/{u}_tail.mp4', cut - k, x[k * SPF:]); os.remove(src); 
        if os.path.exists(f'{tmp}/{u}_1.mp4'): os.remove(f'{tmp}/{u}_1.mp4')
        for l in ep.get('card_notes', []):
            if l not in notes: notes.append(l)
    F = font('CormorantGaramond-Italic[wght].ttf', 34, 500); body = [w for l in notes for w in wrap(l, F, 1500)]; pages = [body[j:j + 11] for j in range(0, len(body), 11)] or [[]]
    for j, pg in enumerate(pages):
        head = [(fit(part['title'].upper(), 'Cinzel[wght].ttf', 56, 500, IVORY, 8), 0.12), (fit(f"{part['passage']}  ·  Berean Standard Bible", 'CormorantGaramond[wght].ttf', 40, 500, GOLD), 0.21)]
        n = page(head + [(line_img(l, F, IVORY), 0.32 + 0.052 * q) for q, l in enumerate(pg)], max(5, 2 + 1.1 * len(pg)), None, f'{tmp}/end{j}.mp4', 0.7); add(f'{tmp}/end{j}.mp4', n)
    with open(tmp + '/list.txt', 'w') as f:
        for p, n in seq: f.write(f"file '{p}'\nduration {n / FPS:.6f}\n")
    sf.write(tmp + '/all.wav', np.concatenate(audio), SR, subtype='PCM_16', format='RF64'); audio.clear()
    meta = ';FFMETADATA1\ntitle=' + part['title'] + '\n'
    for q, (s, t, p) in enumerate(chapters): meta += f"[CHAPTER]\nTIMEBASE=1/{FPS}\nSTART={s}\nEND={(chapters[q + 1][0] if q + 1 < len(chapters) else at)}\ntitle={t} ({p})\n"
    open(tmp + '/meta.txt', 'w').write(meta); film = f"{d}/{part['id']}.mp4"
    run('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', tmp + '/list.txt', '-i', tmp + '/all.wav', '-i', tmp + '/meta.txt', '-map', '0:v', '-map', '1:a', '-map_metadata', '2', '-map_chapters', '2', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', film)
    got = frames(film); dur = float(out('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', film)); bad = subprocess.run(['ffmpeg', '-v', 'error', '-i', film, '-map', '0:v', '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
    assert got == at and abs(dur - at / FPS) < 0.2, (got, at, dur, at / FPS); assert not bad, bad[:800]
    clock = lambda n: f"{n // FPS // 60:d}:{n // FPS % 60:02d}"
    json.dump(dict(id=part['id'], title=part['title'], passage=part['passage'], seconds=round(at / FPS, 1), bytes=os.path.getsize(film), units=part['units'], joins=[round(s / FPS, 2) for s, _, _ in chapters], end=round((at - sum(n for p, n in seq if '/end' in p)) / FPS, 2),
                   description=f"{part['passage']}. Every spoken word is from the Berean Standard Bible (public domain). The images are AI-generated paintings and are artistic interpretation.\n\n0:00 {part['title']}\n" + '\n'.join(f"{clock(s)} {t} ({p})" for s, t, p in chapters)), open(d + '/part.json', 'w'), indent=1, ensure_ascii=False)
    print(film, clock(at), os.path.getsize(film))
if __name__ == '__main__': main()
