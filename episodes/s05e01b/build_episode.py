#!/usr/bin/env python3
"""Builds episodes/s05e01b/episode.json (1 Samuel 3-6). Run from the repo root."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); sys.path.insert(0, 'episodes/s05e01b'); sys.dont_write_bytecode = True
import bsb, sheets_part as sp
OUT = 'episodes/s05e01b/episode.json'
old = json.load(open(OUT))
C = dict(sp.C)
from_a = json.load(open('episodes/s05e01a/episode.json')) if os.path.exists('episodes/s05e01a/episode.json') else None
from cast import CAST, SHEETS2, BLOCKS2        # characters shared with s05e01a, word for word, and Samuel at twelve
C.update(CAST(from_a))

B = {
 'SHEETBG': sp.SHEETBG,
 'ONE': "Exactly one person in the picture, no one else",
 'TWO': "Exactly two people in the picture, no one else",
 'NOPEOPLE': "No people anywhere",
 'EMPTY': "A pure landscape with no human being in it: not one person, figure or silhouette anywhere, near or far",
 'HANDS': "Only hands and forearms are in the frame, no faces",
 'NOHALO': "No halo, no rays and no glow around any person, and no bright patch behind anyone's head",
 'MEMORY': "Painted as a memory, in muted, dusty colours with the edges of the picture fading into shadow",
 'IMAGINED': "Painted as something spoken of that has not yet happened, in soft, pale light with the edges of the picture fading into haze",
 'NOBLOOD': "No blood, no wounds and no bodies anywhere",
 'GODLIGHT': "a calm, soft white-gold light with no lamp, no figure and no shape in it",
 'ELIROOM': "a small, bare room with plain mud-plastered walls, a low wooden bed with wool blankets and one small clay oil lamp burning in a niche in the wall",
 'ELIBG': "Behind him there is only the plain mud-plastered wall in shadow",
 'MAT': "a thin sleeping mat of plain grey wool felt with a brown wool blanket on the floor",
 'LAMPSTAND': "a golden lampstand with seven branches, each branch holding one small oil lamp, only a few of them still burning with small low flames",
 'SHILOHTOWN': "the town of Shiloh: a small hill town of low, flat-roofed houses of rough pale stone on a rounded hill, among higher terraced hills with olive trees",
 'GATE': "the town gate of Shiloh, a plain opening in a rough stone wall with heavy timber posts and a timber beam",
 'ISR': "Israelite fighting men, bearded, with black or brown hair and warm brown skin, in knee-length belted tunics of undyed brown, cream and grey wool with cloth head wraps, carrying plain wooden spears and round shields of wood and hide; no helmets, no armour, no banners",
 'ELDERS': "elders of Israel, old bearded men with grey and white hair, in ankle-length tunics and wool mantles of brown, grey and dull blue",
 'PHIL': "Philistine soldiers, clean-shaven men with olive-brown skin, in tall headdresses of upright stiff reddish feathers held by a bronze band, short tunics of deep red and blue with tasselled hems and stiff leather breastplates, carrying long spears and large round bronze-faced shields",
 'ICAMP': "the camp of Israel: many low tents of undyed brown cloth among rocks and scattered oaks on a low hill at the edge of a wide plain",
 'PCAMP': "the camp of the Philistines: rows of square, pale canvas-coloured cloth tents on a green coastal plain beside a slow stream with reeds",
 'PLAIN': "a wide grassy plain between low rocky hills and a flat coastland",
 'PTOWN': "a Philistine town on the coastal plain: low, flat-roofed houses of mud brick on stone footings, plastered pale ochre and dull white, with narrow earth streets; no domes, no arches, no towers",
 'PMEN': "Philistine townsmen, clean-shaven, with olive-brown skin and short dark hair, in knee-length wool tunics of deep red, blue and ochre with tasselled hems",
 'PPEOPLE': "Philistine townspeople, clean-shaven men in knee-length tunics of deep red, blue and ochre with tasselled hems, and women in long dresses of ochre and blue wool with their hair tied up in cloths",
 'RULERS': "the five rulers of the Philistines, five mature clean-shaven men with olive-brown skin and short dark or grey hair, each with a plain gold band round his head and an ankle-length robe with a fringed hem, side by side: from left to right the first in a crimson robe, the second in a deep-blue robe, the third in an ochre-yellow robe, the fourth in a dark-green robe and the fifth, grey-haired, in a cream robe",
 'DIVINERS': "priests and diviners of the Philistines, clean-shaven men in long, straight robes of dark purple-brown wool with fringed hems and low round felt caps",
 'TEMPLE': "the inside of the temple of Dagon at Ashdod: a long, dim hall with plain pale plastered mud-brick walls, two rows of round wooden pillars on flat stone bases and a low mud-brick platform at the far end",
 'THRESHOLD': "the broad, flat stone threshold of the temple doorway",
 'COWS': "two milk cows, reddish-brown, with short curved horns and full udders, standing side by side under one wooden yoke",
 'CART': "a small new cart of pale fresh wood with a flat bed and two solid wheels, each wheel a flat round disc of joined wooden planks with no spokes",
 'CHEST': "a small plain wooden box with a flat lid",
 'NODRIVER': "No one drives or leads the cows: no person walks beside them or rides on the cart",
 'VALLEY': "a broad valley of ripe golden wheat between low, rounded limestone hills",
 'BSH': "men and women of Beth-shemesh, Israelites, the men bearded, in simple knee-length or ankle-length tunics of undyed cream, brown and grey wool, the women with head shawls",
 'ROCK': "one large, flat-topped grey limestone rock, as high as a man's chest and as broad as a cart, standing alone in a harvested field of golden stubble",
 'LEVITES': "four Levites, bearded Israelite men in plain ankle-length tunics of white linen with white cloth head wraps",
 'BGHILL': "Behind him there are only grassy hills and an evenly clouded sky: no tents, no walls, no buildings, no animals",
}
B.update(BLOCKS2(from_a))

T = " Keep the oil-painting look and the same faces. No new people or objects appear."
ST = " Camera holds perfectly steady, no zoom."
stills, clips = [], []
def S(i, v, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "verses": v, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})
LIPS = "His lips barely part: his mouth never opens wide and no teeth show."
LIGHT = "The light stays calm, formless light: no figure, no face, no wings, no bird, no rays and no sun disc ever appear in it."
ARKST = "The golden chest stays exactly as it is painted: it does not move, open, change shape or glow, and the two small golden figures on its lid stay motionless metal."
CARRY = "The golden chest keeps its exact shape and stays level on its poles, and the two small golden figures on its lid stay motionless metal."
STILL = "Nothing moves: every object stays exactly where it is and keeps its shape and colour."
NC = lambda n: f"Exactly {n} people from beginning to end."
AIR = "The air stays clear: no dust, no smoke, no mist."
stills += sp.SHEETS + SHEETS2

exec(open('episodes/s05e01b/scenes_a.py', encoding='utf-8').read())
exec(open('episodes/s05e01b/scenes_b.py', encoding='utf-8').read())

# ---------- beats, cut from the BSB text itself: narrator outside double quotation marks, the named speaker inside
SPK = {(3,4):'S',(3,5):'SEE',(3,6):'LSEE',(3,8):'S',(3,9):'EE',(3,10):'LS',(3,11):'L',(3,16):'ES',(3,17):'EE',(3,18):'EE',
 (4,3):'I',(4,6):'P',(4,7):'PP',(4,14):'E',(4,16):'BBE',(4,17):'B',(4,20):'W',(4,21):'H',(4,22):'HH',
 (5,7):'A',(5,8):'AR',(5,10):'K',(5,11):'K',(6,2):'Q',(6,3):'D',(6,4):'QDD',(6,20):'T',(6,21):'M'}
beats = []; cur = None; words = 0; buf = ''
for ch, last in ((3, 21), (4, 22), (5, 12), (6, 21)):
    for v in range(1, last + 1):
        text = bsb.verse('1SA', ch, v) if hasattr(bsb, 'verse') else bsb.verses('1SA', ch, v, v)
        q = list(SPK.get((ch, v), '')); segs = []; buf = ''
        def flush(who):
            global buf
            t = buf.strip(); buf = ''
            if t: segs.append({'sp': who, 'text': t})
        for c in text:
            if c == '\u201c':
                flush('N'); cur = q.pop(0)
            elif c == '\u201d':
                flush(cur); cur = None
            else: buf += c
        flush(cur or 'N')
        assert not q, (ch, v, q)
        joined = ' '.join(s['text'] for s in segs)
        plain = re.sub(r'\s+', ' ', text.replace('\u201c', '').replace('\u201d', '')).strip()
        assert re.sub(r'\s+', '', joined) == re.sub(r'\s+', '', plain), (ch, v, joined, plain)
        b = {'id': 'b%d_%02d' % (ch, v), 'ref': {'book': '1SA', 'ch': ch, 'v': [v, v]}, 'segs': segs}
        if text.rstrip('\u201d\u2019')[-1] in ',:': b['pause'] = 0.15
        beats.append(b); words += len(plain.split())
assert cur is None

notes = [
 "Text: 1 Samuel 3:1-21, 4:1-22, 5:1-12 and 6:1-21 in full, no verses skipped or abridged (76 verses, one beat per verse, %d words), cut from the BSB text by program with a check that every word is spoken. Speakers: N narrator, L the LORD, S Samuel at about twelve, E Eli, I the elders of Israel, P the Philistines (4:6-9), B the Benjamite, W the women, H the wife of Phinehas, A the men of Ashdod, R the rulers, K the Ekronites, Q the Philistines' question, D their priests and diviners, T the men of Beth-shemesh, M their messengers. Every verse was read in the local BSB snapshot; no slips found." % words,
 "Still tags: T = from the text, I = inferred, D = dramatized, REF = reference sheet (not used in the film, no clip). Still ids: A = chapter 3, B = chapter 4, C = chapter 5, D = chapter 6, then the verse number and a letter; clips are V-<still id>.",
 "Division with s05e01a (1 Samuel 1-2): Eli, Hophni, Phinehas, Samuel as a boy and the look of the sanctuary come from that unit. New here: refs/REF-ARK.jpg (the ark of the covenant), refs/REF-DAGON.jpg, refs/REF-BENJAMITE.jpg, refs/REF-PHINEHAS-WIFE.jpg and refs/REF-SAMUEL-YOUTH.jpg.",
 "The ark: size, wood, gold, moulding, rings, poles, lid and two facing cherubim with wings spread upward are T from Exodus 25:10-22 and 37:1-9. The kneeling pose and human-like form of the cherubim are I (the text does not describe their bodies). The poles run along the two long sides (I). 1 Samuel does not say whether the ark was covered when it was carried (Numbers 4:5-6 orders a covering of skin and blue cloth for the marches); it is painted uncovered throughout so that it can be recognised, and this is I.",
 "3:1-14 The LORD is never pictured: 'came and stood there' (3:10) is a calm light with no figure. Samuel's age is not given; he is about twelve here (I). He sleeps on a mat before the curtain that hides the ark: 3:3 says he was lying in the temple where the ark was. The lamp of God is the seven-branched lampstand (T from Exodus 25:31-37; that it is this lamp is I). 3:13-14 are pictured with a memory of Eli's sons and with the altar; the blasphemy itself is not shown.",
 "4:1-11 Battle is shown as lines, flight and the empty field afterwards: no blows landing, no blood, no bodies. The numbers four thousand and thirty thousand are spoken and not counted in pictures. 4:3-4 That bringing the ark was wrong is not said in the chapter, so nothing in the pictures says it. 4:8 the plagues are a recollection of the river turned to blood (T from Exodus 7). 4:11 the deaths of Hophni and Phinehas are two priestly linen head wraps lying on the ground.",
 "4:18 Eli's fall is shown as the chair tipping and then the overturned chair; his body is not shown. 4:19-22 the birth is not shown: the mother lies covered on a bed with women beside her, the child is a wrapped newborn, and her death is an empty, quiet bed.",
 "5:1-12 Dagon's appearance is not described in the text and is disputed (grain god or fish god): he is painted as a robed, bearded stone man because 5:4 gives him a face, a head, hands and a torso (I). 5:4 head and both hands lie on the threshold and only the torso remains (T). The tumors are never shown: sick people lie or sit covered, holding their sides. What the disease was is not decided.",
 "6:4-5, 17-18 the gold tumors are five smooth rounded lumps of gold and the rats five small golden figures (shape I). The rats that ravage the land (6:5) are shown in a grain field and a storeroom.",
 "6:7-14 the cows are two, without a driver (T from 6:9, 6:12); the calves are penned up. The burnt offering is wood burning on stones, seen from a distance, with no slaughter. The rock is T; its shape is I.",
 "6:19 follows the BSB main text, seventy men. The looking into the ark is shown from behind, the lid only touched; the deaths are not shown, only the mourning. 6:21 ends the unit with the messengers; the men of Kiriath-jearim (7:1) belong to the next unit.",
 "Samuel: REF-SAMUEL-YOUTH (about twelve) and REF-SAMUEL-MAN (about thirty, for 3:19-21) wear their uncut hair (1:11) in one braid. The braid is I: loose hair made the boy read as a girl and the man as the usual picture of Jesus. 3:20 'Dan to Beersheba' is a view of the land without names. The lampstand has exactly seven lamps in every chosen take; the text of 3:3 says only that the lamp had not yet gone out.",
 "Clips: ids ending in b or c are retakes; the rejected mp4s stay in the release zips, so assemble only the clips listed here.",
 "Narration is not generated in this unit; shots are laid at assembly.",
]
ep = {"id": "s05e01b", "title": "Samuel and Saul, part 2 of 6: The word at Shiloh and the ark among the Philistines", "passage": "1 Samuel 3-6", "translation": "Berean Standard Bible", "takes": 3,
      "style": sp.STYLE, "characters": C, "blocks": B,
      "voices": {"L": "bm_george -2", "S": "af_nova 1", "E": "bm_lewis -2", "I": "am_echo", "P": "am_fenrir", "B": "am_liam", "W": "af_sarah", "H": "af_heart", "A": "am_onyx", "R": "am_fenrir -1", "K": "am_eric", "Q": "am_echo -1", "D": "bm_daniel -1", "T": "am_adam", "M": "am_puck"},
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": old.get('selects', {}), "cues": {},
      "card_title": "The Ark Among the Philistines", "card_notes": ["Every spoken word is Scripture: 1 Samuel 3:1\u20136:21, complete.", "The imagery is artistic interpretation."], "notes": notes}
if os.path.exists('episodes/s05e01b/overrides.py'): exec(open('episodes/s05e01b/overrides.py', encoding='utf-8').read())
tok = set(C) | set(B)
for s in stills:
    for t in re.findall(r'\{([A-Z0-9_]+)\}', s['prompt']): assert t in tok, (s['id'], t)
    for r in s['refs']: assert r in C, (s['id'], r)
for k, v in B.items(): assert not re.search(r'\{[A-Z0-9_]+\}', v), k
assert len({s['id'] for s in stills}) == len(stills)
json.dump(ep, open(OUT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', len(ep['clips']), 'clips', len(beats), 'beats', words, 'words')
