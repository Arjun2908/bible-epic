#!/usr/bin/env python3
"""Builds episodes/s06e05e/episode.json (Jeremiah 19-36, selected; a paintings unit: no clips). Run from the repo root.
plan.py = the verses and their speakers; stillfixes.json and selects.json are read by pipeline/author.py."""
import sys, re, json; sys.path.insert(0, 'pipeline'); sys.path.insert(0, 'episodes/s06e05e')
import author, bsb; from author import *; from plan import PLAN
ID = 's06e05e'; f1 = L('s06e01f'); b5 = L('s06e05b')
C = {'TEMPLE_P': L('s05e06c')['characters']['TEMPLE_P'], 'JEHOIAKIM': b5['characters']['JEHOIAKIM']}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
C['JEREMIAH'] = L('s06e05d')['characters']['JEREMIAH']      # chapters 19-20
CH('JEREMIAH_O', 'Jeremiah the prophet', 'REF-JEREMIAH-FIFTY', C['JEREMIAH']['voice'], "Jeremiah the prophet, a lean, slightly stooping Judean man of about fifty with light olive-brown skin, a long, bony, deeply furrowed face with hollow cheeks, a narrow, slightly crooked nose, very deep-set, dark, sorrowful eyes under straight, grizzled brows, short, thinning, iron-grey hair receding from a high forehead and a short, sparse, untrimmed grey beard, wearing an ankle-length tunic of coarse, undyed grey-brown wool with a narrow rope belt, a threadbare, dull dark-blue mantle and worn leather sandals")
CH('BARUCH', 'Baruch the scribe', 'REF-BARUCH', 'am_liam', "Baruch the scribe, a neat, slender Judean man of about thirty with light olive-brown skin, a narrow, clever face with thick, arched black brows, a pointed nose and lively brown eyes, short, tightly curled black hair and a closely trimmed black beard, wearing an ankle-length robe of cream linen with a slate-blue cloth belt, in which a small, flat wooden writing case is stuck")
CH('HANANIAH', 'Hananiah the prophet', 'REF-HANANIAH', 'am_eric 1', "Hananiah the prophet, a handsome, well-fed Judean man of about fifty with ruddy olive skin, a broad, smooth, confident face with a wide mouth and a fleshy nose, long, well-combed chestnut-brown hair with a white streak over the forehead and a full, combed chestnut-brown beard, wearing an ankle-length robe of mustard-yellow wool and a wide, plum-coloured mantle")
B = {n: f1['blocks'][n] for n in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'GRAVE', 'JERU', 'TCOURT', 'COURTBG', 'JUDAH']}
B.update({n: b5['blocks'][n] for n in ['BABSOL', 'EXILESJ', 'GUARDJ']}); B['BABYLON'] = L('s06e04a')['blocks']['BABYLON']
B.update({
 "PRIESTSJ": "priests of Judah, bearded men in ankle-length robes of plain white linen with white linen turbans",
 "ELDERSJ": "elders of Judah, bearded men between fifty and seventy with olive-brown skin in ankle-length wool robes of brown, ochre, dark green and grey-blue, with plain wound head cloths",
 "OFFICIALS": "royal officials of Judah, dignified bearded men in ankle-length robes of dark green, ochre and grey-blue wool with broad belts",
 "PASHHUR": "Pashhur the priest, a tall, hard-faced man of about sixty with a long, iron-grey beard, in an ankle-length robe of plain white linen with a white turban and a heavy bronze chain of office",
 "HANAMEL": "his cousin Hanamel, a stout, sunburnt farmer of about forty with a round face and a bushy brown beard, in a knee-length ochre wool tunic and a straw-coloured head cloth",
 "YOKE": "an ox yoke: one thick, rounded, plain wooden beam, as wide as his shoulders, lying across the back of his neck and tied with leather straps",
 "HINNOM": "the Valley of Ben-hinnom, a deep, stony, barren valley below the south wall of Jerusalem, its slopes covered with heaps of broken brown pottery",
 "GUARDC": "the courtyard of the guard: a small, bare, paved yard between high, plain walls of pale limestone, with one heavy, shut wooden door; no arches, no columns",
 "ROOMJ": "a small, plain room with whitewashed walls, a woven mat, one low wooden table and a clay oil lamp; no windows, no pictures",
 "ROOMBG": "Behind there is only a plain, dim, whitewashed wall, out of focus",
 "SCROLLB": "a scroll: one long, narrow, pale strip of papyrus rolled up from both ends, with columns of tiny, unreadable dark strokes",
 "WINTER": "the winter room of the king: a rich, dark room with walls of cedar wood painted dull red, thick carpets, and in the middle a low, round, bronze fire bowl on short feet with glowing coals and flames",
 "CANAL": "a broad, calm irrigation canal with date palms and reeds on a wide, flat, green plain; far away in the haze the brown walls of Babylon",
 "MUDH": "low, flat-roofed houses of light-brown mud brick",
})
VO = {'JR': C['JEREMIAH']['voice'], 'HA': C['HANANIAH']['voice'], 'G': 'bm_george -2', 'OF': 'am_michael 1'}
W = 0
for c, v, *sp in PLAN:
    cut = sp.pop() if isinstance(sp[-1], dict) else {}
    t = bsb.verse('JER', c, v)
    if cut: t = t[:t.index(cut['end']) + len(cut['end'])]
    parts = [p.strip() for p in re.split('[“”]', t) if p.strip()]; assert len(parts) == len(sp), (c, v, parts); W += len(t.split())
    author._beats.append({"id": f"bjer{c}_{v:02d}", "ref": {"book": "JER", "ch": c, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
print(len(author._beats), 'beats', W, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
FACE = "{ONE}, only one head and one pair of shoulders"
SH = "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times, the whole head with some space above it in both. The hands are empty, the lips are closed. {SHEETBG}."
for k in ('BARUCH', 'HANANIAH'): REF(C[k]['ref'][5:-4], SH % k)
REF('REF-JEREMIAH-FIFTY', SH % 'JEREMIAH_O', ('JEREMIAH',))
exec(open(f'episodes/{ID}/pictures.py').read())
M = dict(A=19, B=20, C=23, D=27, E=28, F=29, G=31, H=32, I=33, K=36)
NOTES = ["Text: Jeremiah, selected verses, one beat per verse, cut from the BSB by program: " + '; '.join(f"{c}:" + ', '.join(str(p[1]) + ('a' if isinstance(p[-1], dict) else '') for p in PLAN if p[0] == c) for c in dict.fromkeys(p[0] for p in PLAN)) + ". 'a' marks a verse of which only the first sentences are spoken; none of them changes its meaning by the cut. Everything else in Jeremiah 19-36 is left out, among it the oracles against the kings (21-22), the baskets of figs (24), the cup of wrath (25), the trial in the temple (26), Jeremiah 30, the slaves (34) and the Rechabites (35).",
 "The chapters stand in the order of the book, which is not the order of time: chapter 36 (fourth and fifth year of Jehoiakim) is earlier than 28-29 (Zedekiah) and 32 (the siege). The film follows the book and does not explain it.",
 "Speakers: N narrator, JR Jeremiah (also where he writes in the first person: 20, 27:2, 28:1, 29:4, 31, 32), G the LORD (voice only, never pictured), HA Hananiah, OF the officials.",
 "Sheets made here: REF-JEREMIAH-FIFTY (JEREMIAH_O, chapters 27-36, derived from REF-JEREMIAH of s06e05d, who is used in chapters 19-20), REF-BARUCH, REF-HANANIAH. JEHOIAKIM of s06e05b, TEMPLE_P of s05e06c. Looks are inferred (I). Jeremiah looks the same in 27-36, although some twenty years lie between them.",
 "20:2 the beating is spoken; the picture shows him in the stocks, no wound. 28:17 Hananiah's death is shown as an empty place and a broken yoke. 31:15 Rachel is a mourning woman seen from behind on the road at Ramah; the New Testament unit quotes this verse. 31:31-34 the new covenant is pictured only as hearts and homes of Israel and Judah; what it leads to is left to Luke 22 and Hebrews 8.",
 "Still ids: A = chapter 19, B = 20, C = 23, D = 27, E = 28, F = 29, G = 31, H = 32, I = 33, K = 36, then verse and letter. No clips (paintings unit)."]
finish(ID, "A Yoke, a Field and a Burning Scroll", "Jeremiah 19–36 (selected verses)", C, B, VO, NOTES, ["Every spoken word is Scripture: verses from Jeremiah 19–36.", "The imagery is artistic interpretation."], f1['style'].replace('The kingdom of Israel in the time of King Ahab, almost three thousand years ago', 'Jerusalem and Babylon in the time of the prophet Jeremiah, about two thousand six hundred years ago'), takes=2)
from collections import Counter
J = json.load(open(f'episodes/{ID}/episode.json')); ids = {x['id'] for x in author._beats}
n = Counter(f"bjer{M[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in J['stills'] if not s['id'].startswith('REF'))
print('no beat', set(n) - ids, '| no picture', sorted(ids - set(n))); print({x['id'][4:]: round(sum(len(s['text'].split()) for s in x['segs']) / max(n[x['id']], 1)) for x in author._beats})
lay = json.load(open(f'episodes/{ID}/layfix.json')) if os.path.exists(f'episodes/{ID}/layfix.json') else {}
json.dump({"letters": {k: f'bjer{v}_' for k, v in M.items()}, "cues": {"tension": ["E10a", "E11a"], "swell": ["G31a", "G34a"], "strike": "K23a", "resolve": "K32b"}, **lay}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
