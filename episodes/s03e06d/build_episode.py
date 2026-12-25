#!/usr/bin/env python3
"""Builds episodes/s03e06d/episode.json (Deuteronomy 29-34, condensed; a Lite unit: 720p clips). Run from the repo root.
Borrowed pictures ("reuse") are fetched at assembly by pipeline/reuse.py; lay the shots with pipeline/layreuse.sh."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's03e06d'; b = L('s03e06b'); n = L('s03e05b')
C = {k: b['characters'][k] for k in ['MOSES_120', 'JOSHUA_70']}
B = {k: b['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'MOAB', 'MOABBG', 'NEWGEN', 'GOODLAND', 'FOREIGN', 'IMAGINED']}
B.update({k: n['blocks'][k] for k in ['TENTM', 'ARKB']})
B.update({
 "PRIESTS": "Levite priests, grown Israelite men with warm olive-brown skin and full dark or grey beards, in ankle-length tunics of plain white linen with woven sashes and white linen caps, barefoot",
 "ELDERSM": "elders of Israel, grey-bearded men of fifty to sixty with warm olive-brown skin, in ankle-length robes of plain brown, ochre and dark-blue wool",
 "NEBO": "the bare, wind-swept stony summit of Mount Nebo, high above everything, with pale rocks and thin dry grass",
 "VIEW": "far below, in clear evening light, the deep green Jordan valley with its winding river, a green oasis full of palm trees, the shining northern end of the Dead Sea, and beyond it row behind row of blue and golden hills to a thin bright line of sea on the horizon",
 "SCROLL": "a leather scroll covered with rows of tiny ink marks far too small to read",
 "SKYBG": "Behind there is only a wide, soft evening sky, out of focus",
 "GRIEF": "Every face is full of grief; nobody smiles",
})
G, M, N = 'G', 'MO', 'N'
VO = {"MO": C['MOSES_120']['voice'], "G": "bm_george -2"}
def beat(ch, v, sp):                     # sp: the speakers of the pieces between the double quotation marks, in their order
    t = bsb.verse('DEU', ch, v); parts = [p.strip() for p in re.split('[“”]', t) if p.strip()]; assert len(parts) == len(sp), (ch, v, parts)
    author._beats.append({"id": f"bdeu{ch}_{v:02d}", "ref": {"book": "DEU", "ch": ch, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
def run(ch, x, y, who, **sp):
    for v in range(x, y + 1): beat(ch, v, sp.get(f'v{v}', [who]))
run(29, 1, 2, N, v2=[N, M]); run(29, 10, 13, M); run(29, 29, 29, M); run(30, 11, 20, M)
run(31, 1, 3, N, v2=[N, M], v3=[M]); run(31, 6, 8, M, v7=[N, M]); run(31, 9, 9, N); run(31, 14, 15, N, v14=[N, G, N]); run(31, 23, 23, N, v23=[N, G]); run(31, 30, 30, N)
run(32, 1, 4, M); run(32, 9, 12, M); run(32, 48, 52, G, v48=[N]); run(33, 1, 1, N); run(33, 26, 29, M); run(34, 1, 12, N, v4=[N, G])
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
_reuse = []
def R(ref, unit, still, tag='I'):        # ref = chapter * 100 + verse
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); take = e['selects'].get(still, 1); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if r['v'] == ref); _reuse.append({"id": f"R{ref}{'abcdef'[k]}", "v": ref, "unit": unit, "still": still, "take": take, "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
NOBODY = " Nobody enters the picture and nobody leaves it."
def cnt(k): return f" Exactly {k} from the first frame to the last." + NOBODY
E1 = cnt('one person'); E2 = cnt('two people'); E3 = cnt('three people'); E4 = cnt('four people')
STAY = " No one takes a step." + NOBODY; F = FROZEN; Q = " Lips barely part: no mouth opens wide and no teeth show."; Z = " Lips stay closed; the face stays as serious as it is painted."
exec(open(f'episodes/{ID}/pictures.py').read())
notes = ["Text: Deuteronomy 29:1-2, 10-13, 29; 30:11-20; 31:1-3, 6-9, 14-15, 23, 30; 32:1-4, 9-12, 48-52; 33:1, 26-29; 34:1-12, one beat per verse, every verse whole, cut from the BSB by program. A condensed tier 2 unit with Lite clips.",
 "LEFT OUT: 29:3-9 and 14-28 (more of the review and the warning), 30:1-10 (return from exile), 31:4-5, 10-13, 16-22 and 24-29 (the reading of the law, the foretold falling away, the book beside the ark), 32:5-8, 13-43 and 44-47 (the greater part of the song: Israel's unfaithfulness, judgment and vindication) and 33:2-25 (the blessings of the single tribes).",
 "Speakers: N narrator, MO Moses, G the LORD. The song (32) and the blessing (33) are spoken by Moses.",
 "Still ids: A = chapter 29, B = 30, C = 31, D = 32, E = 33, F = 34, then verse and letter; clips V-<still id>; pictures without a clip are held with a camera move. BORROWED ART (ids R<chapter><verse><letter>) comes from s02e01c, s03e01e, s03e02c and s03e03c. Tags: T from the text, I inferred, D dramatized.",
 "Sheets: MOSES_120 and JOSHUA_70 of s03e06a, word for word; no new sheets. 34:7 says his eyes were not weak and his vitality had not diminished: he climbs upright.",
 "The LORD is a pillar of cloud (31:15), voice and formless light only. 34:5-6: the death is spoken; the picture shows his staff and mantle on the empty summit, and the burial only a quiet, unknown valley: no body, no grave, no figure, because the text says no one knows the place. Assembly must not add anything. 33:27 'the everlasting arms' are not pictured. 32:11 the eagle is a real eagle.",
 "34:1-3: the regions are shown as one wide view without a map. 34:10 is spoken as written."]
finish(ID, "He Saw the Land", "Deuteronomy 29-34 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from Deuteronomy 29–34.", "The imagery is artistic interpretation."], b['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
CH = dict(A=29, B=30, C=31, D=32, E=33, F=34); bo = {r['id']: f"bdeu{r['v'] // 100}_{r['v'] % 100:02d}" for r in _reuse}
have = {f"bdeu{CH[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in J['stills']} | set(bo.values()); ids = {x['id'] for x in author._beats}
assert have <= ids, have - ids; print('verses without a picture of their own:', sorted(ids - have), '|', len(_reuse), 'borrowed')
lay = {"letters": {k: f'bdeu{v}_' for k, v in CH.items()}, "beat_of": {**bo, "C08a": "bdeu31_07"}, "cut": J2 if (J2 := (json.load(open(f'episodes/{ID}/cuts.json')) if os.path.exists(f'episodes/{ID}/cuts.json') else {})) else {}, "cues": {"swell": ["B19a", "B20a"], "strike": None, "resolve": "F09a"}}
json.dump(lay, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
