#!/usr/bin/env python3
"""Builds episodes/s05e06c/episode.json (1 Kings 7-8, condensed; a Lite unit: 720p clips). Run from the repo root.
Borrowed pictures ("reuse") are fetched at assembly; lay the shots with pipeline/layreuse.sh, only after the last generate run."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's05e06c'; a = L('s05e06a'); b = L('s05e06b'); t = L('s05e03d')
C = {'ARK': t['characters']['ARK']}
def ch(k, name, ref, desc, voice=''): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
C['SOLOMON'] = a['characters']['SOLOMON']; C['TEMPLE'] = b['characters']['TEMPLE']
ch('SOLOMON_30', "Solomon at about thirty", 'REF-SOLOMON-THIRTY', "Solomon, king of Israel, an upright, slender Israelite man of about thirty-two with a warm, ruddy olive-brown complexion, an oval face with strong cheekbones, a high, smooth forehead, a straight nose, large, dark, thoughtful eyes and a gentle, serious mouth, curly dark auburn-brown hair to his ears and a full, short, neatly trimmed auburn-brown beard, a plain narrow gold band round his head, wearing an ankle-length long-sleeved robe of fine cream linen with a woven gold and crimson border, a wide crimson sash, a deep crimson wool mantle over his shoulders and leather sandals", "am_michael 1")
ch('HURAM', "Huram the bronze worker", 'REF-HURAM-CRAFTSMAN', "Huram of Tyre, a master craftsman in bronze, a powerful, thickset man of about forty-five with olive-brown skin darkened by heat and soot, a broad, calm face with a short, flat nose, keen black eyes with many fine creases and heavy brows, short, tightly curled black hair with grey at the temples and a short, curly, black-and-grey beard, thick forearms with old pale burn scars, wearing a knee-length short-sleeved tunic of dull brick-red wool under a long, scorched brown leather apron, a broad leather wrist band on each arm and leather sandals")
ch('TEMPLE_P', "the temple of Solomon with its two bronze pillars", 'REF-TEMPLE-PILLARS', "the temple that Solomon built: one tall, long, rectangular, flat-roofed house of smooth, finely dressed, pale golden limestone blocks, three times as long as it is wide; at its narrow front a high, deep, plain, square open porch as wide as the house, and behind it a tall double door overlaid with gold; just in front of the porch stand exactly two gigantic, round, smooth, free-standing pillars of shining bronze, one to the left and one to the right of the doorway, three quarters as high as the house and carrying nothing, each ending in a wide bronze capital in the shape of an open lily; along its two long sides and its back a lower annex of three low storeys of small chambers, half as high as the house; above the annex one row of narrow, high windows; no other pillars or columns, no gable, no arches, no dome, no towers")
ch('SEA', "the bronze Sea, which is a huge basin and not a person,", 'REF-BRONZE-SEA', "the bronze Sea, one gigantic, round, open basin of smooth, burnished bronze, twice as high as a man's chest and wider than five men lying in a line, its rim curved outward like the brim of a cup, like an open lily, with two fine rows of small round buds under the rim; it rests on the backs of twelve life-sized bronze oxen that stand under it in four groups of three, each group facing outward to another side, their hindquarters hidden under the basin; seen from the front three oxen face us, three face to the left and three face to the right, and the last three are hidden behind")
ch('STAND', "one of the ten bronze stands, which is a wheeled stand and not a person,", 'REF-BRONZE-STAND', "a movable stand of burnished bronze: a square, box-shaped bronze frame as high as a man's chest on four bronze wheels with spokes like chariot wheels, its flat side panels showing lions, oxen and palm trees in low relief with wreaths under them, a short upright handle at each of its four top corners, and on top one wide, round, open bronze basin")
B = {k: b['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'AIR', 'CITY', 'THALL', 'THRONE', 'ISR', 'WORKM', 'TYRM', 'OFFIC', 'GOLDHALL', 'INNER', 'CHERUBS2']}
B.update({
 "NOBLOOD": t['blocks']['NOBLOOD'], "MEMORY": t['blocks'].get('MEMORY', "Memory of an earlier day, in soft, hazy light"),
 "SKYBG": "Behind there is only a wide, soft morning sky, out of focus: no buildings, no people",
 "WALLBG": "Behind there is only one smooth, plain wall of pale golden stone, out of focus, that fills the whole background: no roof, no sky, no columns",
 "PRIESTS": "priests of the LORD, bearded Israelite men with warm olive-brown skin, all alike in ankle-length long-sleeved robes of white linen with white linen sashes and plain wrapped white linen caps, barefoot",
 "LEVITES": t['blocks']['LEVITES'],
 "ELDERS": "elders of Israel, grey-bearded men between fifty and seventy with olive-brown skin in ankle-length wool robes of brown, ochre, dark blue and olive, with plain head cloths",
 "COURT": "the wide, open court of the temple, paved with large pale stone slabs and enclosed by a low, plain wall of dressed stone with a row of cedar beams on top; hills with olive trees beyond",
 "BALTAR": "one huge, square, box-shaped altar of dull bronze, higher than two men, with one short upright horn at each of its four top corners and a broad stone ramp at its back, a steady fire on its top",
 "INDOOR": "This is deep inside a closed building: golden walls, golden floor and golden ceiling fill the whole picture from edge to edge; no landscape, no sky, no plants, no earth",
 "WALLED": "The smooth, pale golden stone front wall of the temple fills the whole background from edge to edge and the ground is smooth, pale paving; no landscape, no hills, no rocks, no plants, no ruins",
 "FOUNDRY": "an open-air bronze foundry on a flat, hot clay plain beside a green river: low, dome-shaped clay furnaces with glowing mouths, heaps of charcoal, and wide pits with moulds of brown clay",
 "SMITHBG": "Behind there is only a dark, smoky workshop wall, out of focus",
 "CLOUD": "a thick, dense, luminous cloud, pale gold and pearl grey, soft as wool and lit from within",
 "FAR": "On the far horizon, tiny and shining, stands a pale golden city on a hill",
 "FOREIGN1": "a dark-skinned Cushite nobleman of about forty with short black hair and a short beard, in a long white cotton robe with a striped red and ochre shoulder cloth and ivory bracelets",
 "NATIONS": "people of many peoples of the ancient world, each in the clothes of his own land: dark-skinned Cushites in white cotton with ivory bracelets, Egyptians in pleated white linen, curly-bearded men of Mesopotamia in fringed wool, islanders in bright kilts, desert people in striped cloaks",
 "CAPTIVES": "Israelite captives, tired men, women and children with olive-brown skin and dark hair in torn, dusty wool tunics and dresses of cream, brown and faded blue, barefoot, with small bundles",
 "EXILEBG": "a flat, foreign, brown river plain with date palms, a straight canal and a low wall of mud brick",
})
N, SO = 'N', 'SO'
VO = {"SO": "am_michael 1"}
def beat(c, v, *sp):
    tx = bsb.verse('1KI', c, v); parts = [p.strip() for p in re.split('[“”]', tx) if p.strip()]; assert len(parts) == len(sp), (c, v, parts)
    author._beats.append({"id": f"b1ki{c}_{v:02d}", "ref": {"book": "1KI", "ch": c, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
PLAN = [(7, v, N) for v in (13, 14, 15, 16, 21, 23, 25, 26, 27, 39, 46, 47, 48, 49, 51)] + [(8, v, N) for v in (1, 3, 4, 5, 6, 7, 9, 10, 11)] + [(8, 12, N, SO), (8, 13, SO), (8, 22, N), (8, 23, N, SO)] + [(8, v, SO) for v in (24, 27, 29, 30, 35, 36, 41, 42, 43, 46, 47, 48, 49, 50)] + [(8, 54, N), (8, 55, N), (8, 56, SO), (8, 57, SO), (8, 61, SO), (8, 63, N), (8, 65, N), (8, 66, N)]
for c, v, *sp in PLAN: beat(c, v, *sp)
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
_reuse = []
def R(ref, unit, still, tag='I'):        # ref = chapter * 100 + verse
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if r['v'] == ref); _reuse.append({"id": f"R{ref}{'abcdef'[k]}", "v": ref, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
NOBODY = " Nobody enters the picture and nobody leaves it."
def cnt(k): return f" Exactly {k} from the first frame to the last." + NOBODY
E1 = cnt('one person'); E2 = cnt('two people'); E3 = cnt('three people'); E4 = cnt('four people'); E0 = " No person appears in the picture."
STAY = " No one takes a step." + NOBODY; F = FROZEN; Q = " Lips barely part: no mouth opens wide and no teeth show."; Z = " Lips stay closed; the face stays as serious as it is painted."
exec(open(f'episodes/{ID}/pictures.py').read())
notes = ["Text (every verse whole, one beat per verse, cut from the BSB by program): 1 Kings " + '; '.join(f"{c}:" + ', '.join(str(p[1]) for p in PLAN if p[0] == c) for c in (7, 8)) + ". A condensed tier 2 unit with Lite clips.",
 "LEFT OUT: 7:1-12 (Solomon's own palace, thirteen years in building), 7:17-20, 22, 24, 28-38 and 40-45 (further measurements and lists of the bronze work), 7:50 (small golden vessels), 8:2, 8:8 (the ends of the poles), 8:14-21 (the first blessing, which recalls the promise to David), 8:25-26, 28, 31-34, 37-40, 44-45, 51-53 (further petitions of the prayer), 8:58-60, 62 and 64. 2 Chronicles 7:1-3 (fire from heaven at the dedication) is not told by Kings and is not pictured.",
 "Speakers: N narrator, SO Solomon.",
 "Still ids: A = 1 Kings 7, B = 1 Kings 8, then verse and letter; clips V-<still id>. BORROWED ART (ids R<chapter><verse><letter>) from s05e03d and s03e06d (E01a). Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-HURAM-CRAFTSMAN (not Hiram the king), REF-SOLOMON-THIRTY (SOLOMON_30, derived from REF-SOLOMON-YOUNG: the temple took seven years and was begun in his fourth, 6:37-38), REF-TEMPLE-PILLARS (TEMPLE_P, derived from REF-TEMPLE of s05e06b: from 7:21 on), REF-BRONZE-SEA, REF-BRONZE-STAND.",
 "The pillars are painted free-standing before the porch; whether they carried its roof is disputed (I). The Sea on twelve oxen: three to each side (7:25). The ark is REF-ARK; it holds only the two stone tablets (8:9). The glory of the LORD is cloud and formless light only (8:10-11). Solomon stands with spread hands in 8:22 and kneels from 8:27 on, because 8:54 says he had been kneeling. No slaughter is shown.",
 "The cases of the prayer (8:35-50) are pictured as things not yet happened: unnamed people in unnamed places; the land of the captors is not named in the text and is painted as a river plain (I)."]
finish(ID, "The House and the Cloud", "1 Kings 7–8 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from 1 Kings 7–8.", "The imagery is artistic interpretation."], b['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
M = dict(A=7, B=8); bo = {r['id']: f"b1ki{r['v'] // 100}_{r['v'] % 100:02d}" for r in _reuse}
ids = {x['id'] for x in author._beats}; have = {f"b1ki{M[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in J['stills'] if not s['id'].startswith('REF')}
print('no beat', have - ids, set(bo.values()) - ids, '| no picture', sorted(ids - have - set(bo.values())), '|', len(_reuse), 'borrowed')
from collections import Counter
n = Counter(f"b1ki{M[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in J['stills'] if not s['id'].startswith('REF')) + Counter(bo.values())
print({x['id'][4:]: round(sum(len(s['text'].split()) for s in x['segs']) / max(n[x['id']], 1)) for x in author._beats})
cuts = json.load(open(f'episodes/{ID}/cuts.json')) if os.path.exists(f'episodes/{ID}/cuts.json') else {}
json.dump({"letters": {k: f'b1ki{v}_' for k, v in M.items()}, "beat_of": bo, "cut": cuts, "cues": {"tension": ["B10a", "B11b"], "swell": ["B22a", "B23a"], "strike": None, "resolve": "B66c"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
