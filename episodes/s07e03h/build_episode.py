#!/usr/bin/env python3
"""Builds episodes/s07e03h/episode.json (Esther 8-10, condensed; a Lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e03h'; f = L('s07e03f')
C = {k: f['characters'][k] for k in ['XERXES', 'ESTHER_Q', 'MORDECAI', 'HAMAN']}
C['MORDECAI_R'] = {"name": "Mordecai in royal garments", "ref": "refs/REF-MORDECAI-ROYAL.jpg", "voice": "am_michael", "desc": "Mordecai, a Jewish man of about fifty-five, lean, straight-backed and dignified, with warm olive-brown skin, a narrow, intelligent face with a high, lined forehead, a long, straight nose and kind, watchful brown eyes, short, wavy grey hair and a full, neat, grey beard, wearing a large, plain, high golden crown with a flat top, an ankle-length robe in broad panels of violet-blue and white, and over it a long, wide mantle of purple fine linen, and leather sandals"}
B = {k: f['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'SHEETBG', 'GRAVE', 'PPAL', 'PBG', 'SUSA', 'KGATE', 'GUARDP', 'NOBLESP', 'EUN', 'COURIER', 'JEWS']}
B.update({
 "RIDERS": "Persian royal couriers, lean, short-bearded men in knee-length brown riding coats, loose trousers and soft felt caps, each on a slender, swift horse with a plain saddle cloth",
 "TOWN": "a town of plain, flat-roofed mud-brick houses in a foreign land under a wide sky; no domes, no arches",
 "ROOMJ": "a plain, whitewashed room with a low wooden table, by the light of small, flat, open clay oil lamps; the wall fills the whole background, no sky and no landscape",
 "DEFEND": "Jewish men of all ages with full dark or grey beards, plain wool clothes and wound head cloths, with staffs, spears and round shields",
})
N, ES, X = 'N', 'ES', 'X'
VO = {"ES": C['ESTHER_Q'].get('voice') or 'af_heart', "X": f['voices']['X']}
def beat(c, v, *sp):
    tx = bsb.verse('EST', c, v); parts = [p.strip() for p in re.split('[“”]', tx) if p.strip()]; assert len(parts) == len(sp), (c, v, parts)
    author._beats.append({"id": f"best{c}_{v:02d}", "ref": {"book": "EST", "ch": c, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
PLAN = [(8, 1, N), (8, 2, N), (8, 3, N), (8, 4, N), (8, 5, ES, N, ES), (8, 6, ES), (8, 7, N, X), (8, 8, X), (8, 10, N), (8, 11, N), (8, 13, N), (8, 14, N), (8, 15, N), (8, 16, N), (8, 17, N), (9, 1, N), (9, 2, N), (9, 4, N), (9, 5, N), (9, 16, N), (9, 17, N), (9, 20, N), (9, 21, N), (9, 22, N), (9, 24, N), (9, 25, N), (9, 26, N), (9, 28, N), (10, 3, N)]
for c, v, *sp in PLAN: beat(c, v, *sp)
b26 = next(x for x in author._beats if x['id'] == 'best9_26'); b26['segs'][0]['text'] = b26['segs'][0]['text'].split('. ')[0] + '.'      # only the first sentence: the rest belongs to the next verse
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
NOBODY = " Nobody enters the picture and nobody leaves it."
def cnt(k): return f" Exactly {k} from the first frame to the last." + NOBODY
E1 = cnt('one person'); E2 = cnt('two people'); E3 = cnt('three people'); E4 = cnt('four people'); E0 = " No person appears in the picture."
STAY = " No one takes a step." + NOBODY; F = FROZEN; Q = " Lips barely part: no mouth opens wide and no teeth show."; Z = " Lips stay closed; the face stays as serious as it is painted."
exec(open(f'episodes/{ID}/pictures.py').read())
notes = ["Text (whole verses, one beat per verse, cut from the BSB by program; of 9:26 only the first sentence): Esther " + '; '.join(f"{c}:" + ', '.join(str(p[1]) for p in PLAN if p[0] == c) for c in (8, 9, 10)) + ". A condensed tier 2 unit with Lite clips.",
 "LEFT OUT: 8:9 and 12 (the scribes, the date), 9:3, 9:6-15 (the numbers killed in Susa, the ten sons of Haman, Esther's request for a second day and three hundred more dead), 9:18-19 (why Susa keeps the fifteenth), 9:23, 27, 29-32 (the letters that confirm Purim), 10:1-2. 8:11 and 9:5 and 16 (75,000 dead) are spoken as written.",
 "Speakers: N narrator, ES Esther, X Xerxes.",
 "Still ids: A = Esther 8, B = 9, D = 10, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized.",
 "Sheets: XERXES, ESTHER_Q, MORDECAI, HAMAN of s07e03f, word for word. New: REF-MORDECAI-ROYAL (MORDECAI_R, 8:15), derived from REF-MORDECAI.",
 "Violence: the fighting of chapter 9 is shown as people who stand together and hold their towns, attackers who flee, and empty weapons on the ground: no killing, no bodies, and neither women nor children in danger, although 8:11 speaks of them. 8:7 and 9:25 the gallows is only a tall, empty beam. God is not named in Esther and the film adds nothing."]
finish(ID, "Sorrow Turned to Joy", "Esther 8–10 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from Esther 8–10.", "The imagery is artistic interpretation."], f['style'], takes=2)
from collections import Counter
J = json.load(open(f'episodes/{ID}/episode.json')); M = dict(A=8, B=9, D=10); ids = {x['id'] for x in author._beats}
n = Counter(f"best{M[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in J['stills'] if not s['id'].startswith('REF'))
print('no beat', set(n) - ids, '| no picture', sorted(ids - set(n)))
print({x['id'][4:]: round(sum(len(s['text'].split()) for s in x['segs']) / max(n[x['id']], 1)) for x in author._beats})
cuts = json.load(open(f'episodes/{ID}/cuts.json')) if os.path.exists(f'episodes/{ID}/cuts.json') else {}
json.dump({"letters": {k: f'best{v}_' for k, v in M.items()}, "cut": cuts, "cues": {"tension": ["B01a", "B05a"], "swell": ["A15a", "A16a"], "strike": None, "resolve": "D03a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
