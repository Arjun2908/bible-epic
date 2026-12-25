#!/bin/sh
# Lay the shots of an episode that borrows pictures ("reuse"). usage: sh pipeline/layreuse.sh s09e01e     (needs episodes/<id>/narr/timeline.json and layout.json; borrowed ids R.. are named in layout.json like any still)
# Runs autoshots.py and the gate on the merged copy out/<id>/episode.json and copies shots, cues and cuts back into episodes/<id>/episode.json.
set -e; cd "$(dirname "$0")/.."; e=$1
mkdir -p "out/$e/narr"; cp "episodes/$e/narr/timeline.json" "out/$e/narr/"
python pipeline/reuse.py "episodes/$e/episode.json" --no-fetch
cp "episodes/$e/layout.json" "out/$e/layout.json"
cut=$(python -c "import json;print(json.dumps({c['from']:c['cut'] for c in json.load(open('out/$e/episode.json'))['clips'] if c.get('cut')}))")
python - "$e" "$cut" <<'P'
import json,sys
e,cut=sys.argv[1:]; p=f'out/{e}/layout.json'; l=json.load(open(p)); l['cut']={**json.loads(cut),**l.get('cut',{})}; json.dump(l,open(p,'w'))
P
python pipeline/autoshots.py "out/$e/episode.json"; python pipeline/gate.py "out/$e/episode.json"
python - "$e" <<'P'
import json,sys
e=sys.argv[1]; m=json.load(open(f'out/{e}/episode.json')); p=f'episodes/{e}/episode.json'; r=json.load(open(p)); r['shots'],r['cues']=m['shots'],m['cues']; cut={c['id']:c.get('cut') for c in m['clips']}
for c in r['clips']:
    c.pop('cut',None)
    if cut.get(c['id']): c['cut']=cut[c['id']]
json.dump(r,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
P
