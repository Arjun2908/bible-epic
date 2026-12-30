"""Puts finished parts together on the Mac: voices, score, camera, check. The list comes from films.json on the branch studio/in; everything stays in ~/emmaus-studio/film and ~/emmaus-studio/films.
The finished film goes to the branch studio/film-UNIT. No paid service, no key, nothing outside ~/emmaus-studio is read or changed."""
import json, os, shutil, subprocess, sys, time, traceback, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); W = HERE + '/film'; OUT = HERE + '/films'; REPO = os.environ.get('REPO', 'https://github.com/Arjun2908/bible-epic'); RAW = 'https://raw.githubusercontent.com/Arjun2908/bible-epic/studio/in/films.json'
os.makedirs(OUT, exist_ok=True); os.makedirs(HERE + '/bin', exist_ok=True); LOG = open(HERE + '/film-log.txt', 'a'); PY = sys.executable
def say(*a): t = time.strftime('%H:%M ') + ' '.join(map(str, a)); print(t, flush=True); LOG.write(t + '\n'); LOG.flush()
ENV = {**os.environ, 'PATH': HERE + '/bin:' + os.environ['PATH'], 'DEPTH': HERE + '/models/depth.onnx', 'KOKORO': HERE + '/models/kokoro', 'NO_GH': '1', 'GIT_TERMINAL_PROMPT': '0', 'GCM_INTERACTIVE': 'never', 'PAINT_GIT': HERE + '/film-paint', 'LISTEN_WAV': HERE + '/film-listen.wav', 'PYTHONUNBUFFERED': '1'}
def run(*a, cwd=W, ok=False):
    r = subprocess.run(['nice', '-n', '5', *a], cwd=cwd, env=ENV, capture_output=True, text=True); LOG.write('$ ' + ' '.join(a)[:200] + '\n' + (r.stdout + r.stderr)[-3000:] + '\n'); LOG.flush()
    if r.returncode and not ok: raise RuntimeError(f"{' '.join(a)[:120]}: {(r.stderr or r.stdout)[-500:]}")
    return r
git = lambda *a, cwd=W, ok=False: run('git', '-c', 'user.name=emmaus-studio', '-c', 'user.email=bot@users.noreply.github.com', *a, cwd=cwd, ok=ok)
def fetch(url, f):
    if os.path.exists(f): return
    os.makedirs(os.path.dirname(f), exist_ok=True); say('Downloading', os.path.basename(f)); run('curl', '-fsSL', '--retry', '4', '-o', f + '.part', url, cwd=HERE); os.rename(f + '.part', f)
def ready():
    import imageio_ffmpeg
    if not os.path.exists(HERE + '/bin/ffmpeg'): os.symlink(imageio_ffmpeg.get_ffmpeg_exe(), HERE + '/bin/ffmpeg')
    fetch('https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vits.onnx', HERE + '/models/depth.onnx')
    for f in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'): fetch('https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/' + f, HERE + '/models/kokoro/' + f)
    if not os.path.isdir(W + '/.git'): say('Fetching the scripts'); git('clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', REPO, W, cwd=HERE); git('sparse-checkout', 'set', 'pipeline', 'episodes', 'assets')
    git('fetch', '-q', '--depth', '1', 'origin', 'main'); git('reset', '-q', '--hard', 'FETCH_HEAD')
def film(u):
    shutil.rmtree(f'{W}/out/{u}', ignore_errors=True); shutil.rmtree(HERE + '/film-paint', ignore_errors=True); D = f'{OUT}/{u}'; shutil.rmtree(D, ignore_errors=True); os.makedirs(D); E, O = f'episodes/{u}/episode.json', f'out/{u}/episode.json'; P = lambda s, *a: run(PY, f'pipeline/{s}.py', *a)
    P('bsb', 'build'); P('gate', E); say(u, 'pictures'); P('collect_paint', u, REPO); say(u, 'voices'); P('revoice', 'fresh', u); say(u, 'borrowed scenes'); P('reuse', E)
    shutil.copy(f'{W}/episodes/{u}/layout.json', f'{W}/out/{u}/layout.json'); P('autoshots', O); P('gate', O); P('mix', O); say(u, 'film (the long step)'); raw = f'{D}/raw.mp4'; P('assemble', O, raw); say(u, 'two sizes')
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '5M', '-bufsize', '10M', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', f'{D}/{u}.mp4')
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-vf', 'scale=1280:-2', '-c:v', 'libx264', '-preset', 'medium', '-crf', '25', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', f'{D}/{u}-light.mp4'); os.remove(raw)
    import soundfile as sf; d, r = sf.read(f'{W}/out/{u}/narr/voice.wav'); sf.write(D + '/voice.flac', d, r, subtype='PCM_16')
    e, o = json.load(open(f'{W}/{E}', encoding='utf-8')), json.load(open(f'{W}/{O}', encoding='utf-8')); e['shots'], e['cues'] = o['shots'], o['cues']; json.dump(e, open(D + '/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); shutil.copy(f'{W}/out/{u}/narr/timeline.json', D)
    say(u, 'are all words heard'); os.makedirs(f'{W}/episodes/{u}/narr', exist_ok=True); shutil.copy(D + '/timeline.json', f'{W}/episodes/{u}/narr/timeline.json'); json.dump(dict(id=u, units=[u], joins=[0]), open(D + '/part.json', 'w'))
    try: P('listen', f'{D}/{u}.mp4', D + '/part.json', D + '/listen.json')
    except RuntimeError as x: say(u, 'the listening check did not run:', str(x)[-200:])
    os.remove(D + '/part.json'); F = D + '/f'; os.makedirs(F)
    for n, s in enumerate(o['shots']): run('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(max(s['t1'] - .5, s['t0'])), '-i', f'{D}/{u}.mp4', '-frames:v', '1', '-vf', 'scale=480:-2', '-q:v', '4', f'{F}/{n:04d}.jpg')
    run('ffmpeg', '-y', '-loglevel', 'error', '-framerate', '1', '-i', F + '/%04d.jpg', '-vf', 'tile=4x8:padding=4', '-q:v', '4', D + '/film_%02d.jpg'); shutil.rmtree(F); shutil.rmtree(f'{W}/out/{u}', ignore_errors=True)
def send(u):      # GitHub takes no file over 100 MB: the films go in pieces, one orphan branch a film
    D, S = f'{OUT}/{u}', HERE + '/film-send'; shutil.rmtree(S, ignore_errors=True); os.makedirs(S)
    for f in sorted(os.listdir(D)):
        if not f.endswith('.mp4'): shutil.copy(f'{D}/{f}', S); continue
        with open(f'{D}/{f}', 'rb') as x:
            for n in range(100):
                b = x.read(45_000_000)
                if not b: break
                open(f'{S}/{f}.{n:02d}', 'wb').write(b)
    git('init', '-q', '-b', 'work', cwd=S); git('add', '-A', cwd=S); git('commit', '-qm', f'film: {u}', cwd=S); git('config', 'http.postBuffer', '524288000', cwd=S); git('push', '-q', '-f', REPO, f'HEAD:refs/heads/studio/film-{u}', cwd=S); shutil.rmtree(S, ignore_errors=True)
say('The film maker is here. Stop with Ctrl-C whenever you like.'); bad = {}; idle = False
try:
    while True:
        try: L = json.loads(urllib.request.urlopen(f'{RAW}?{int(time.time())}', timeout=60).read())['films'] if not os.environ.get('ONLY') else [dict(unit=os.environ['ONLY'], n=1)]
        except Exception as x: say('No list yet, trying again in two minutes:', x); time.sleep(120); continue
        L = [j for j in L if not os.path.exists(f"{OUT}/{j['unit']}.{j.get('n', 1)}.done") and bad.get((j['unit'], j.get('n', 1)), 0) < 2]
        if not L:
            if os.environ.get('ONLY'): break
            if not idle: idle = True; say('No film is waiting. The next one starts by itself when its pictures are painted and checked.')
            time.sleep(120); continue
        idle = False; j = L[0]; u, n = j['unit'], j.get('n', 1); t = time.time()
        try:
            ready(); film(u)
            if not os.environ.get('NO_SEND'): say(u, 'sending'); send(u)
            open(f'{OUT}/{u}.{n}.done', 'w').close(); say(u, f'is finished, in {(time.time() - t) / 60:.0f} minutes. You can watch it: ~/emmaus-studio/films/{u}/{u}.mp4')
        except Exception as x: bad[(u, n)] = bad.get((u, n), 0) + 1; say(u, 'failed:', type(x).__name__, str(x)[-500:]); LOG.write(traceback.format_exc()); LOG.flush()
except KeyboardInterrupt: say('Stopped. Start it again whenever you like.')
