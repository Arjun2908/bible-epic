"""The painter on the Mac. It takes jobs from the branch studio/in, paints them one after the other with open models, and sends them to studio/out.
What cannot be sent stays in ~/emmaus-studio/out. No paid service, no key, nothing outside this folder is read or changed."""
import gc, json, os, subprocess, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/out'; IN = HERE + '/in'; REPO = 'https://github.com/Arjun2908/bible-epic'; RAW = 'https://raw.githubusercontent.com/Arjun2908/bible-epic/studio/in/'; FAKE = os.environ.get('FAKE')
LOG = open(HERE + '/log.txt', 'a')
def say(*a): t = time.strftime('%H:%M ') + ' '.join(map(str, a)); print(t, flush=True); LOG.write(t + '\n'); LOG.flush()
def get(p, f=None):
    if FAKE: d = open(FAKE + '/' + p, 'rb').read()
    else: d = urllib.request.urlopen(f'{RAW}{p}?{int(time.time())}', timeout=60).read()
    if f: os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(d)
    return d
def git(*a, ok=False):
    r = subprocess.run(['git', '-C', OUT, '-c', 'user.name=emmaus-studio', '-c', 'user.email=bot@users.noreply.github.com', *a], capture_output=True, text=True, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'GCM_INTERACTIVE': 'never'})
    if r.returncode and not ok: raise RuntimeError(r.stderr[-300:])
    return r
if not os.path.isdir(OUT + '/.git'):
    os.makedirs(OUT, exist_ok=True); git('init', '-q', '-b', 'work'); git('remote', 'add', 'origin', os.environ.get('REPO', REPO))
    if git('fetch', '-q', '--depth', '1', 'origin', 'studio/out', ok=True).returncode == 0: git('reset', '-q', '--hard', 'FETCH_HEAD')
told = False
def send():
    global told
    git('add', '-A'); git('commit', '-qm', 'painted on the Mac', ok=True)
    if git('rev-parse', '-q', '--verify', 'HEAD', ok=True).returncode: return      # nothing painted yet, so nothing to send
    r = git('push', '-q', 'origin', 'HEAD:refs/heads/studio/out', ok=True)
    if r.returncode and not told: told = True; say('The pictures are safe in ~/emmaus-studio/out, but this Mac may not send them to GitHub. In the Claude app on this Mac, add the folder emmaus-studio to the chat, and Claude collects them.'); LOG.write(r.stderr[-400:] + '\n')
MEM = 32 if FAKE else int(subprocess.run(['sysctl', '-n', 'hw.memsize'], capture_output=True, text=True).stdout) // 2 ** 30; Q = 8 if MEM >= 30 else 4; model = kind = None
def load(k):
    global model, kind
    if kind == k: return
    model = None; gc.collect(); kind = k
    if FAKE: return
    import mlx.core as mx; mx.clear_cache(); say('Loading the', 'painter' if k == 'paint' else 'hairdresser', '(the first time it is downloaded, about', '11 GB)' if Q == 8 else '6 GB)')
    if k == 'paint': from mflux.models.z_image.variants.z_image import ZImage as M; model = M(model_path=f'mflux-community/z-image-turbo-mflux-q{Q}')
    else: from mflux.models.flux2.variants import Flux2KleinEdit as M; from mflux.models.common.config.model_config import ModelConfig; model = M(model_config=ModelConfig.flux2_klein_4b(), model_path=f'mflux-community/flux2-klein-4b-mflux-q{Q}')
def paint(j, f):
    load(j['kind']); w, h = j.get('w', 1344), j.get('h', 768); refs = []
    for r in j.get('refs', []):
        p = IN + '/' + r
        if not os.path.exists(p): get(r, p)
        refs.append(p)
    if FAKE: open(f, 'wb').write(b'x'); return
    x = model.generate_image(seed=j.get('seed', 11), prompt=j['prompt'], num_inference_steps=9 if j['kind'] == 'paint' else 4, width=w, height=h, **({} if j['kind'] == 'paint' else dict(image_paths=refs)))
    x.image.convert('RGB').save(f, quality=95, subsampling=0)
say(f'Hello. {MEM} GB of memory: the {Q}-bit models. Stop with Ctrl-C whenever you like.'); bad = {}; idle = False; done = 0; T = []
try:
    while True:
        try: J = json.loads(get('jobs.json'))['jobs']
        except Exception as e: say('No connection, trying again in a minute:', e); time.sleep(1 if FAKE else 60); continue
        L = [j for j in J if not os.path.exists(f"{OUT}/{j['id']}.jpg") and bad.get(j['id'], 0) < 2]
        if not L:
            if not idle: idle = True; send(); say('Everything is painted. Waiting for more; you can also stop with Ctrl-C.')
            if FAKE: break
            time.sleep(180); continue
        idle = False; j = L[0]; f = f"{OUT}/{j['id']}.jpg"; os.makedirs(os.path.dirname(f), exist_ok=True); t = time.time()
        try: paint(j, f); T.append(time.time() - t); T = T[-12:]; done += 1; say(f"{j['id']} in {T[-1]:.0f} s. {len(L) - 1} to go, about {(len(L) - 1) * sorted(T)[len(T) // 2] / 3600:.1f} hours")
        except Exception as e: bad[j['id']] = bad.get(j['id'], 0) + 1; say(j['id'], 'failed:', type(e).__name__, str(e)[:400]); kind = None; model = None
        if done < 15 or done % 5 == 0: send()
except KeyboardInterrupt: say('Stopped. Start it again whenever you like.'); send()
