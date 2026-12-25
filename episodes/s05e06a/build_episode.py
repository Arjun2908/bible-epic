#!/usr/bin/env python3
"""Builds episodes/s05e06a/episode.json (1 Kings 1-3, condensed; a Lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's05e06a'; f = L('s05e04f'); d = L('s05e04d'); e4 = L('s05e04c')
C = {'DAVID_O': f['characters']['DAVID_O'], 'NATHAN': L('s05e03d')['characters']['NATHAN'], 'BATHSHEBA': L('s05e04a')['characters']['BATHSHEBA'], 'ARK': L('s05e01b')['characters']['ARK']}
C.update({k: (d['characters'].get(k) or e4['characters'][k]) for k in ['ZADOK_50', 'ABIATHAR_50', 'JOAB_50', 'BENAIAH_50', 'JONATHAN_A']})
def ch(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
ch('SOLOMON', "Solomon as a young king", 'REF-SOLOMON-YOUNG', "am_michael 1", "Solomon, the young son of David and Bathsheba, a slender, upright Israelite man of about twenty with a warm, ruddy olive-brown complexion, an oval face with strong cheekbones, a high, smooth forehead, a straight nose, large, dark, thoughtful eyes and a gentle, serious mouth, curly dark auburn-brown hair to his ears and a first short, soft auburn-brown beard along the jaw, a plain narrow gold band round his head, wearing an ankle-length long-sleeved robe of fine cream linen with a woven gold and crimson border, a wide crimson sash, a deep crimson wool mantle over his shoulders and leather sandals")
ch('ADONIJAH', "Adonijah", 'REF-ADONIJAH', "am_adam", "Adonijah, a son of David, a tall, broad-shouldered, strikingly handsome Israelite man of about thirty-five with a ruddy olive-brown complexion, a long, proud face with arched brows, a straight nose, light-brown eyes and a self-satisfied mouth, thick, wavy, oiled dark-brown hair to his shoulders and a carefully trimmed, pointed dark-brown beard, wearing an ankle-length robe of bright saffron-yellow wool with a broad purple fringed border, a purple sash, a heavy silver arm ring and fine leather sandals; no crown")
ch('NATHAN_O', "Nathan the prophet in old age", 'REF-NATHAN-OLD', "bm_lewis -1", "Nathan the prophet at about seventy-five, a lean, still straight-backed old Israelite man with warm brown, deeply furrowed skin, a long, honest face, a strong nose, clear, fearless grey-brown eyes under thick white brows, thick white hair combed back to his collar and a full, square white beard, bareheaded, wearing an ankle-length long-sleeved robe of rough undyed oatmeal wool with a plain rope belt, a coarse dark-green wool cloak over his shoulders and worn leather sandals")
ch('BATHSHEBA_50', "Bathsheba at fifty", 'REF-BATHSHEBA-FIFTY', "af_sarah", "Bathsheba at about fifty, a dignified, still beautiful woman with warm olive-brown skin with fine lines, an oval face with strong cheekbones, a firm jaw, a straight nose, a full, serious mouth and large, dark, thoughtful eyes, dark-brown hair streaked with grey pinned up under a head shawl of soft rose-red linen that leaves her whole face seen, wearing an ankle-length long-sleeved dress of deep forest-green wool closed to the neck, with a cream woven sash, and leather sandals")
ch('WOMAN1', "the first woman", 'REF-SOLOMON-MOTHER', "af_heart", "the first woman, a poor Israelite woman of about thirty-five, unmistakably a mature adult woman, with weathered olive-brown skin, a thin, tender, careworn face with hollow cheeks, fine lines round the eyes and mouth, a straight nose and large grey-green eyes, light-brown hair with a few grey strands under a frayed cream linen head scarf, in a plain, patched, ankle-length long-sleeved dress of faded blue wool closed to the neck, barefoot")
ch('WOMAN2', "the other woman", 'REF-SOLOMON-OTHER-WOMAN', "af_nicole", "the other woman, a poor Israelite woman of about thirty with olive-brown skin, a broad, hard, bitter face with a strong chin, a short nose and narrow black eyes, black hair under a dark-brown head scarf, in a plain, ankle-length long-sleeved dress of dull rust-red wool closed to the neck, barefoot")
B = {k: f['blocks'][k] for k in ['HANDS', 'EMPTY', 'NOWRITE', 'NOHALO', 'ONE', 'TWO', 'NOBLOOD', 'CITY', 'PALROOM', 'PALBG', 'THRONE', 'FOLK', 'GUARD', 'CHAMBERBG', 'SHEETBG', 'OPENBG'] if k in f['blocks']}
for k in ['HANDS', 'EMPTY', 'NOWRITE', 'NOHALO', 'ONE', 'TWO', 'NOBLOOD', 'CITY', 'PALROOM', 'PALBG', 'THRONE', 'FOLK', 'GUARD', 'CHAMBERBG', 'SHEETBG', 'OPENBG', 'HORN', 'COURT', 'PALACE', 'MIGHTY']:
    if k not in B: B[k] = next(x['blocks'][k] for x in (d, e4, L('s05e04b'), L('s05e04a'), L('s05e03d')) if k in x['blocks'])
B.update({
 "THREE": "Exactly three people in the picture, no one else", "FOUR": "Exactly four people in the picture, no one else",
 "GRAVE": "Every face is serious, every mouth is closed, nobody smiles",
 "BEDR": "the king's dim bedroom with walls of smooth pale stone and a ceiling of cedar beams, one low wooden bed heaped with wool blankets, and a clay brazier with a small glow of charcoal",
 "MULE": "a large, sleek, dark-brown mule with a plain blue saddle cloth and a leather bridle",
 "GIHON": "the spring of Gihon: clear water that wells up in a rocky basin at the foot of a steep green hill in a narrow valley below the city wall",
 "FEAST": "a feast in a green valley beside a spring, with a great flat stone, mats and low tables with roasted meat, bread and wine jugs under olive trees",
 "PRINCES": "princes and guests, bearded Israelite men between twenty-five and fifty in colourful ankle-length robes of ochre, blue, dull red and green",
 "HALTAR": "a square, chest-high altar of plain bronze with one short upright horn at each of its four corners, before a plain cream-white tent",
 "GIBEON": "the high place of Gibeon: the broad, bare top of a high hill with one big, square bronze altar with a horn at each corner, wide lands below",
 "DREAMW": "Painted as a dream in soft, luminous blue and gold, with quiet, even light from everywhere",
 "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 "BABY": "a small baby wrapped from neck to feet in plain cream cloth, asleep",
 "SWORDM": "a palace guard, a tall bearded man of about forty in a knee-length dark-blue tunic and a brown leather corselet",
 "HALL": "a plain, high throne hall with walls of smooth pale stone and posts of red-brown cedar; no carving, no pictures, no writing, no arches",
})
G, N = 'G', 'N'
VO = {"SV": "am_echo", "AD": "am_adam", "NA": "bm_lewis -1", "BA": "af_sarah", "D": f['voices']['D'], "BN": C['BENAIAH_50'].get('voice') or "am_onyx", "PE": "am_eric", "J": "bm_fable -1", "JN": "am_eric -1", "SO": "am_michael 1", "G": f['voices']['G'], "W1": "af_heart", "W2": "af_nicole"}
def beat(c, v, *sp):
    t = bsb.verse('1KI', c, v); parts = [p.strip() for p in re.split('[“”]', t) if p.strip()]; assert len(parts) == len(sp), (c, v, parts)
    author._beats.append({"id": f"b1ki{c}_{v:02d}", "ref": {"book": "1KI", "ch": c, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
for c, v, *sp in [(1,1,N),(1,5,N,'AD',N),(1,7,N),(1,8,N),(1,11,N,'NA'),(1,16,N,'D'),(1,18,'BA'),(1,20,'BA'),(1,29,N,'D'),(1,30,'D'),(1,32,N,'D',N),(1,33,'D',N,'D'),(1,34,'D'),(1,35,'D'),(1,38,N),(1,39,N,'PE'),(1,40,N),(1,41,N,'J',N),(1,42,N,'AD',N,'AD'),(1,43,'JN',N,'JN'),(1,49,N),(1,50,N),(1,51,N,'SV'),(1,52,N,'SO'),(1,53,N,'SO'),
 (2,1,N),(2,2,'D'),(2,3,'D'),(2,10,N),(2,12,N),(3,5,N,G),(3,7,'SO'),(3,9,'SO'),(3,10,N),(3,12,G),(3,13,G),(3,15,N),(3,16,N),(3,17,N,'W1'),(3,18,'W1'),(3,19,'W1'),(3,20,'W1'),(3,21,'W1'),(3,22,'W2',N,'W2',N,'W1',N),(3,24,N,'SO',N),(3,25,N,'SO'),(3,26,N,'W1',N,'W1',N,'W2'),(3,27,N,'SO'),(3,28,N)]:
    beat(c, v, *sp)
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
NOBODY = " Nobody enters the picture and nobody leaves it."
def cnt(k): return f" Exactly {k} from the first frame to the last." + NOBODY
E1 = cnt('one person'); E2 = cnt('two people'); E3 = cnt('three people'); E4 = cnt('four people')
STAY = " No one takes a step." + NOBODY; F = FROZEN; Q = " Lips barely part: no mouth opens wide and no teeth show."; Z = " Lips stay closed; the face stays as serious as it is painted."
exec(open(f'episodes/{ID}/pictures.py').read())
notes = ["Text (every verse whole, one beat per verse, cut from the BSB by program): 1 Kings 1:1, 5, 7-8, 11, 16, 18, 20, 29-30, 32-35, 38-43, 49-53; 2:1-3, 10, 12; 3:5, 7, 9-10, 12-13, 15-22, 24-28. A condensed tier 2 unit with Lite clips.",
 "LEFT OUT: 1:2-4 and 15 (Abishag), 1:6, 9-10, 12-14, 17, 19, 21-28, 31, 36-37 and 44-48 (Nathan's plan and his own words to the king, Benaiah's Amen, the longer report), 2:4-9 (the promise and David's charges about Joab, Barzillai's sons and Shimei), 2:11 (the years of the reign), 2:13-46 (the deaths of Adonijah, Joab and Shimei and the exile of Abiathar), 3:1-4, 6, 8, 11, 14 and 23. After 1:20 the king's oath follows at once; that Nathan confirmed her words in between is not told here.",
 "Speakers: N narrator, AD Adonijah, NA Nathan, BA Bathsheba, D David, PE the people, J Joab, JN Jonathan, SV the messenger, SO Solomon, G God, W1 and W2 the two women.",
 "Still ids: A = 1 Kings 1, B = 2, D = 3, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, X dramatized.",
 "New sheets: REF-SOLOMON-YOUNG (SOLOMON, about twenty, for 1 Kings 1-8; an older Solomon should be derived from it), REF-ADONIJAH, REF-NATHAN-OLD, REF-BATHSHEBA-FIFTY, REF-SOLOMON-MOTHER, REF-SOLOMON-OTHER-WOMAN. Solomon's age is not told; 'only a little child' (3:7) is his own humble word (I).",
 "1:39 the horn is held above his head, no oil is seen pouring. 3:5 God is formless light only. 3:16 the women are called prostitutes in the text and are painted simply as two poor women, fully dressed. 3:19-21 the death is spoken; the pictures show a dark house and a grieving mother, no dead child. 3:24-25 the sword is held upright and never near the baby.",
 "Shots with autoshots.py."]
finish(ID, "The Wisdom of Solomon", "1 Kings 1-3 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from 1 Kings 1–3.", "The imagery is artistic interpretation."], f['style'], takes=2)
ids = {x['id'] for x in author._beats}; M = dict(A=1, B=2, D=3); have = {f"b1ki{M[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in author._stills if not s['id'].startswith('REF')}
print('no beat', have - ids, '| no picture', sorted(ids - have))
cuts = json.load(open(f'episodes/{ID}/cuts.json')) if os.path.exists(f'episodes/{ID}/cuts.json') else {}
json.dump({"letters": {k: f'b1ki{v}_' for k, v in M.items()}, "cut": cuts, "cues": {"tension": ["D24a", "D26a"], "swell": ["A39a", "A40a"], "strike": "D26a", "resolve": "D27a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
