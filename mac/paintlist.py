"""Makes jobs.json for the painter on the Mac (branch studio/in): the pictures of whole units, in the same words as pipeline/paint_free.py. usage: paintlist.py OUT.json UNIT ..."""
import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/pipeline/paint_free.py'; OUT, *UNITS = sys.argv[1:]; jobs = []
code = open(P, encoding='utf-8').read().split('if subprocess.run(')[0]; os.environ.setdefault('GH_TOKEN', '-'); os.environ.setdefault('GITHUB_REPOSITORY', '-')
for u in UNITS:
    sys.argv = [P, u, '0', '1', '-']; g = {'__file__': P, '__name__': 'x'}; exec(code, g)
    jobs += [dict(id=f"paint/{u}/{s['id']}", kind='paint', prompt=g['text'](s['prompt'])) for s in g['e']['stills'] if s['tag'] != 'REF']
json.dump(dict(jobs=jobs), open(OUT, 'w'), ensure_ascii=False, indent=0); print(len(jobs), 'jobs')
