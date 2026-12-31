"""Makes jobs.json for the painter on the Mac (branch studio/in): the pictures of whole units, in the same words as pipeline/paint_free.py. usage: paintlist.py OUT.json UNIT ... ; UNIT:A01a~2,B02b~3 = only these repaints of pipeline/repaint.json. HAVE=file with lines 'UNIT ID' leaves out what is painted already"""
import json, os, sys, zlib
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/pipeline/paint_free.py'; OUT, *UNITS = sys.argv[1:]; jobs = []
code = open(P, encoding='utf-8').read().split('if subprocess.run(')[0]; os.environ.setdefault('GH_TOKEN', '-'); os.environ.setdefault('GITHUB_REPOSITORY', '-')
R = json.load(open(os.path.dirname(P) + '/repaint.json', encoding='utf-8'))
for u in UNITS:
    u, _, some = u.partition(':')
    sys.argv = [P, u, '0', '1', '-']; g = {'__file__': P, '__name__': 'x'}; exec(code, g)
    if some:
        by = {s['id']: s['prompt'] for s in g['e']['stills']}; jobs += [dict(id=f'paint/{u}/{i}', kind='paint', prompt=g['text'](R[u][i] or by[i.split('~')[0]]), seed=10 + int(i.split('~')[1])) for i in some.split(',')]; continue
    jobs += [dict(id=f"paint/{u}/{s['id']}", kind='paint', prompt=g['text'](s['prompt']), seed=100 + zlib.crc32(f"{u}/{s['id']}".encode()) % 9000) for s in g['e']['stills'] if s['tag'] != 'REF']
have = {f"paint/{l.replace(' ', '/').strip()}" for l in open(os.environ['HAVE'])} if os.environ.get('HAVE') else set(); jobs = [j for j in jobs if j['id'] not in have]
json.dump(dict(jobs=jobs), open(OUT, 'w'), ensure_ascii=False, indent=0); print(len(jobs), 'jobs')
