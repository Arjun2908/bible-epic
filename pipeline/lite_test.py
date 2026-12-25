"""Side-by-side test: the clips already in the films (left) against a cheaper video model made from the same painting and the same prompt (right).
usage: lite_test.py UNIT:CLIP,CLIP UNIT:CLIP ...   Set XAI_VIDEO_MODEL and XAI_VIDEO_RES before running. Changes no unit, no state file and no release of a unit."""
import sys, os, json, glob, zipfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xai
os.makedirs('t/out', exist_ok=True); report = []
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def pull(unit, name):
    for z in sorted(glob.glob(f't/{unit}/*.zip')):
        zf = zipfile.ZipFile(z); m = next((n for n in zf.namelist() if n.endswith(name)), None)
        if m: return zf.extract(m, f't/{unit}')
    raise FileNotFoundError(f'{unit} {name}')
for arg in sys.argv[1:]:
    unit, ids = arg.split(':'); ep = json.load(open(f'episodes/{unit}/episode.json')); clips = {c['id']: c for c in ep['clips']}
    for cid in ids.split(','):
        c = clips[cid]; still = pull(unit, f"stills/{c['from']}_t{ep['selects'].get(c['from'], 1)}.jpg"); old = pull(unit, f'clips/{cid}.mp4')
        before = xai.COST['ticks']; new, tag = f't/out/{unit}_{cid}_new.mp4', f'{unit}_{cid}'
        try: data = xai.video(c['prompt'], still, duration=c.get('duration', 6))
        except Exception as e: report.append(dict(clip=tag, error=str(e)[:300])); print(tag, 'FAILED', e, flush=True); continue
        open(new, 'wb').write(data)
        size = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', new], text=True).strip()
        report.append(dict(clip=tag, cost=round((xai.COST['ticks'] - before) / 1e10, 4), video=size)); print(report[-1], flush=True)
        up = 'scale=1920:1080:flags=lanczos,unsharp=5:5:0.5:5:5:0,fps=24,setsar=1'
        ff('-i', old, '-i', new, '-filter_complex', f'[0:v]scale=1920:1080,fps=24,setsar=1[a];[1:v]{up}[b];[a][b]hstack=shortest=1[v]', '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', f't/out/{tag}_pair.mp4')
        ff('-i', f't/out/{tag}_pair.mp4', '-vf', "select='eq(n,2)+eq(n,48)+eq(n,96)+eq(n,136)',scale=1600:-2,tile=1x4", '-fps_mode', 'vfr', '-frames:v', '1', '-q:v', '3', f't/out/{tag}_frames.jpg')
        ff('-ss', '3', '-i', f't/out/{tag}_pair.mp4', '-frames:v', '1', '-q:v', '2', f't/out/{tag}_full.jpg')
json.dump(dict(model=xai.VIDEO_MODEL, resolution=os.environ.get('XAI_VIDEO_RES'), total=round(xai.COST['ticks'] / 1e10, 3), clips=report), open('t/out/report.json', 'w'), indent=1)
