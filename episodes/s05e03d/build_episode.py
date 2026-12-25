#!/usr/bin/env python3
"""Builds episodes/s05e03d/episode.json (2 Samuel 7-8). Run from the repo root. selects.json and fixes.py sit beside it."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
ID = 's05e03d'; D = f'episodes/{ID}'; path = f'{D}/episode.json'
L = lambda u: json.load(open(f'episodes/{u}/episode.json'))
p = L('s05e03c'); a3 = L('s05e03a'); sea = L('s03e02b')

C = {k: p['characters'][k] for k in ['DAVID_K', 'DAVID', 'JOAB', 'ARK', 'ZADOK']}
C['ABISHAI'] = a3['characters']['ABISHAI']; C['SAUL'] = a3['characters']['SAUL']; C['MOSES'] = sea['characters']['MOSES']
C['NATHAN'] = {"name": "Nathan the prophet", "ref": "refs/REF-NATHAN.jpg", "voice": "bm_lewis -1",
  "desc": "Nathan the prophet, a lean, straight-backed Israelite man of about fifty with warm brown skin, a long, honest, furrowed face, a strong nose, clear, fearless grey-brown eyes under thick dark brows, thick dark-brown hair with much grey combed back to his collar and a full, square, dark beard with two broad grey streaks, bareheaded, wearing an ankle-length long-sleeved robe of rough undyed oatmeal wool with a plain rope belt, a coarse dark-green wool cloak over his shoulders and worn leather sandals"}
C['BENAIAH'] = {"name": "Benaiah", "ref": "refs/REF-BENAIAH.jpg",
  "desc": "Benaiah the son of Jehoiada, a huge, calm, heavily muscled Israelite warrior of about thirty-two with sun-browned skin, a broad, square, good-natured face, a flat nose, steady dark brown eyes, short, thick, curly black hair and a full, curly black beard, three long pale scars like the marks of a lion's claws across his left forearm, wearing a knee-length tunic of dark ochre-yellow wool, a sleeveless corselet of brown leather, a wide leather belt with a sheathed bronze sword, and leather sandals laced to the shin; bareheaded, no cloak"}
B = {k: p['blocks'][k] for k in ['HANDS', 'NOHALO', 'ONE', 'TWO', 'THREE', 'NOBLOOD', 'EMPTY', 'NOMAN', 'SHEETBG', 'FORMLESS', 'DMEN', 'ARMS', 'MEMORY', 'IMAGINED', 'OPENBG', 'UNARMED', 'PHIL',
     'CITY', 'BUILDERS', 'PALACE', 'PALROOM', 'PALBG', 'CROWD', 'LEVITES', 'NOHANDS', 'TENT', 'TENTIN', 'NOBODY', 'NOSWORD', 'ARKSMALL']}
for k in ['HOST', 'PILLARC', 'CAMP', 'WALLS']: B[k] = sea['blocks'][k]
B.update({
 "TENTIN": "inside a large, plain tent: walls of heavy cream-white cloth hanging from wooden poles, and overhead a ceiling of the same heavy cloth from wall to wall, so that no sky is seen; a floor of clean earth, no lamps, no furniture, no animals",
 "TABERN": "the tent of the LORD in the wilderness: one long, plain, flat-roofed tent covered with dark goat-hair cloth, standing in an open court fenced with a row of plain white linen curtains on wooden posts",
 "NATROOM": "a small, bare room with rough stone walls, a low bed of plain planks with a wool blanket and one small clay oil lamp",
 "TENTBG": "Behind there is only heavy cream-white tent cloth hanging in folds, out of focus: no lamps, no furniture, no animals",
 "THRONE": "a plain, high-backed chair of red-brown cedar wood on one low stone step",
 "ISRAEL": "Israelites, bearded men with warm olive-brown skin in knee-length wool tunics of cream, brown and grey, and women in ankle-length long-sleeved wool dresses of dull red, ochre and grey-blue with plain linen head scarves",
 "FARM": "a small Israelite hill village of low flat-roofed stone houses among terraces of vines, fig trees, olive trees and small wheat fields",
 "MOAB": "Moabite men with olive-brown skin and short pointed black beards, in knee-length tunics of rust-brown and black striped wool with fringed hems",
 "ARAM": "Aramean men with olive-brown skin, long wavy black hair to the shoulders and full, squared black beards, in ankle-length robes of dark red and dark blue wool with long fringes wound round the body, bareheaded with a narrow cloth band",
 "EDOM": "Edomite men with ruddy, sunburnt skin and shaggy reddish-brown hair and beards, in knee-length tunics of rough dark-red wool and brown goatskin cloaks",
 "TOI": "Toi king of Hamath, a stout, cheerful old man with olive skin, a long, waved white beard and white hair under a narrow silver band, in an ankle-length robe of dark-blue wool with long white fringes",
 "JORAM": "Joram, a slim, courteous man of about thirty with olive skin, wavy black hair to the shoulders and a short, squared black beard, bareheaded, in an ankle-length robe of bright blue wool with long white fringes wound round the body",
 "HADAD": "Hadadezer king of Zobah, a big, proud man of about fifty with olive skin, long wavy black hair, a long, squared black beard and heavy brows, wearing a plain silver band round his head and an ankle-length robe of dark crimson wool with long black fringes",
 "CHARIOTS": "light two-wheeled Aramean war chariots of dark wood with spoked wheels, each drawn by two horses in plain leather harness",
 "SHIELDS": "round shields the size of a large tray, faced with plain, warm, hammered gold",
 "RECORDER": "Jehoshaphat the recorder, a neat, thin Israelite man of about forty-five with a short grey beard, in an ankle-length robe of pale grey wool",
 "SCRIBE": "Seraiah the scribe, a small, round-shouldered Israelite man of about forty with a thin brown beard, in an ankle-length robe of ochre wool, a reed pen behind his ear",
 "AHIM": "the priest Ahimelech, a slight, fine-boned Israelite man of about thirty with a narrow face, short curly black hair and a short, soft black beard, in an ankle-length long-sleeved white linen robe and sash and a plain wrapped white linen cap",
 "GUARDSD": "the king's guards, clean-shaven foreign warriors with olive-brown skin and short dark hair, in knee-length tunics of dull blue wool with plain brown leather corselets and spears held upright",
 "NOROME": "Nobody wears metal armour, a crested helmet or a red cloak",
 "NOTEMPLE": "No domes, no arches, no columns of marble, no flags",
 "NODEAD": "No dead and no wounded people or animals are to be seen",
 "NOSCRIPT": "No letters and no writing can be seen anywhere",
})
VO = {"D": "am_puck", "G": "bm_george -2", "P": "bm_lewis -1"}

# ---------- beats
SP = {(7, 2): 'D', (7, 3): 'P', **{(7, v): 'G' for v in range(5, 17)}, **{(7, v): 'D' for v in range(18, 30)}}
beats = []; inq = False; said = 0
def beat(book, ch, v, sub='', t=None, sp=None):
    global inq, said
    full = bsb.verse(book, ch, v); t = t or full; segs = []
    for part in re.split('([“”])', t):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip(): segs.append({"sp": (sp or SP[ch, v]) if inq else 'N', "text": part.strip()}); said += len(part.split())
    beats.append({"id": f"b{book if book != '2SA' else ''}{ch}_{v:02d}{sub}", "ref": {"book": book, "ch": ch, "v": [v, v]}, "segs": segs})
for ch, n in ((7, 29), (8, 18)):
    for v in range(1, n + 1):
        beat('2SA', ch, v)
        if (ch, v) == (8, 8): beat('1CH', 18, 8, t=bsb.verse('1CH', 18, 8).split('bronze, ')[1] if 'bronze, ' in bsb.verse('1CH', 18, 8) else None)
        if (ch, v) == (8, 13): beat('1CH', 18, 12)
assert not inq
print(len(beats), 'beats', said, 'words', '|', bsb.verse('1CH', 18, 8), '|', bsb.verse('1CH', 18, 12))

# ---------- pictures
stills, clips = [], []
AIR = " The air stays clear: no dust, no smoke, no mist."
EYES = " Eyes stay natural and do not glow."
ST = " Camera holds perfectly steady: no zoom, no push-in, no pull-back. Keep the oil-painting look and the same faces. No new people or objects appear."
LIPS = " His lips barely part: his mouth never opens wide and no teeth show."
MANT = " The blue mantle hangs still; it does not blow, lift or spread."
LIGHT = " The light stays exactly as it is painted: no sun disc, no rays, no beams, no shape in it."
FROZEN = " Everything else in the picture is a still painting and stays exactly as it is painted."
def S(i, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "tag": tag, "refs": refs, "prompt": prompt})
    if tag != 'REF': clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST})
SHEET = ": full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}."
S('REF-NATHAN', 'REF', [], "Character reference sheet of {NATHAN}" + SHEET, '')
S('REF-BENAIAH', 'REF', [], "Character reference sheet of {BENAIAH}" + SHEET, '')

S('A01a', 'T', [], "Morning over {CITY}. Near its upper end stands {PALACE}. Peaceful fields and terraces below; a shepherd leads a small flock along the slope. No soldiers. {NOTEMPLE}. Very wide view.",
  "The far shepherd and his flock move slowly on, staying small." + FROZEN)
S('A01b', 'T', ['DAVID_K'], "{DAVID_K}, stands at rest in {PALROOM}, and lays one hand on a smooth cedar-wood post, looking up along it. {ONE}. {UNARMED}. Medium-wide view.",
  "The king's hand moves slowly down the smooth post; he looks up along it and breathes." + MANT)
S('A01c', 'I', [], "A row of spears and round hide-faced shields leans unused against a pale stone wall in the sun, and a small grey bird sits on the rim of one shield. {NOMAN}. Medium view.",
  "The small bird turns its head and stays on the rim of the shield." + FROZEN)
S('A02a', 'T', ['DAVID_K', 'NATHAN'], "In {PALROOM}: {DAVID_K}, on the left, speaks with a troubled face and points with one open hand to the cedar-wood beams above; {NATHAN}, on the right, listens. {TWO}. Medium-wide view.",
  "The king speaks quietly, his open hand raised toward the beams; the prophet listens with closed lips." + LIPS + MANT)
S('A02b', 'T', [], "Evening on an open place of pale stone in a small hill town: {TENT}, stands alone under a wide darkening sky, a little light on its cloth. {NOMAN}. {NOTEMPLE}. Wide view.",
  "The tent cloth moves very slightly." + FROZEN)
S('A02c', 'T', ['ARK'], "{ARK}, stands alone {TENTIN}. {NOMAN}. {ARKSMALL}. Soft dim light. Medium view.",
  "Nothing moves but the soft light on the cloth behind, very slightly. The golden chest and the two cherubim stay exactly as they are painted.")
S('A03a', 'T', ['NATHAN'], "Close view from the chest up of {NATHAN}, answering warmly with a slight smile, lips closed, one open hand on his chest. {ONE}. {PALBG}. {NOHALO}.",
  "The prophet speaks a few warm words and nods once." + LIPS)
S('A03b', 'T', ['DAVID_K', 'NATHAN'], "{DAVID_K}, and {NATHAN}, stand facing each other before an open cedar-wood door at sunset and part as friends, the king glad and eager. {TWO}. {UNARMED}. Medium view.",
  "The two men look at each other; the prophet bows his head a little and the king smiles with closed lips. They do not touch." + MANT)
S('A04a', 'T', ['NATHAN'], "Deep night in {NATROOM}: {NATHAN}, sits upright on the edge of the bed, suddenly awake, his face lifted, soft clear light from outside the picture on him. {ONE}. {FORMLESS}. {NOHALO}. Medium view.",
  "The prophet sits quite still, listening and breathing; his lips stay closed. The small flame stays small." + LIGHT + EYES)
S('A04b', 'I', [], "Night over {CITY}. All roofs lie dark and still under a deep-blue sky with a few stars; one single small window is lit. {NOTEMPLE}. {NOMAN}. Wide view.",
  "Every star stays exactly where it is." + FROZEN)
S('A05a', 'I', ['NATHAN'], "Close view of the face of {NATHAN}, by night, listening in awe with open eyes and closed lips, soft light on his face from above the picture. {ONE}. Behind him only a dark rough stone wall. {NOHALO}.",
  "The prophet listens; he blinks and breathes slowly. His lips stay closed." + LIGHT + EYES)
S('A05b', 'T', ['DAVID_K'], "{IMAGINED}: {DAVID_K}, stands before a wide, empty building place of bare pale rock with a measuring cord in his hands and looks at it, asking himself a question. {ONE}. {OPENBG}. Medium-wide view.",
  "The king stands still, the cord hanging quietly in his hands, and looks over the empty ground." + MANT)
S('A06a', 'T', [], "{MEMORY}: seen from behind, {HOST}, walks away from us out of the green river land of Egypt into the desert, and far ahead of them stands {PILLARC}. No pyramids. Very wide view.",
  "The people walk slowly away from us; nobody turns round. The pillar of cloud stays one upright column of the same size in the same place." + AIR)
S('A06b', 'T', [], "{MEMORY}: in a wide desert valley stands {TABERN}, and around it, at a distance, lies {CAMP}. Very wide view from a height.",
  "The people of the camp move only a little." + FROZEN)
S('A06c', 'I', [], "{MEMORY}: Six {LEVITES}, carry long rolled tent curtains and wooden posts on their shoulders along a desert track. Exactly six people. {OPENBG}. Medium-wide view.",
  "The men walk slowly forward in step and stay fully in the picture; they keep their loads on their shoulders." + AIR)
S('A07a', 'I', [], "{MEMORY}: an old Israelite leader with a white beard and a plain staff, in a brown wool robe, sits under a palm tree and speaks to a small group of {ISRAEL}, who sit before him on the ground. {UNARMED}. {OPENBG}. Medium-wide view.",
  "The old leader speaks quietly and lifts one hand a little; the people sit and listen." + LIPS)
S('A07b', 'I', [], "The bare trunk of a great cut cedar tree lies in a mountain forest, its cut end showing red-brown rings, nobody near it, tall dark-green cedars standing behind. {NOMAN}. Medium-wide view.",
  "The far branches sway very slightly." + FROZEN)
S('A08a', 'T', ['DAVID'], "{MEMORY}: seen from behind, {DAVID}, follows his flock up a green hill pasture at sunrise, a plain wooden staff in his hand: all the white and brown sheep walk ahead of him, away from us, and we see only their backs and his back. No sheep is behind him. {ONE}. {OPENBG}. Wide view.",
  "The youth walks slowly after the sheep, which move on in the direction they already face; he stays fully in the picture." + AIR)
S('A08b', 'I', [], "{MEMORY}: Close view of a youth's strong brown hand resting on the thick wool of a sheep's back. {HANDS}. Green pasture behind, out of focus.",
  "The hand strokes the wool slowly. One hand only.")
S('A08c', 'T', ['DAVID_K'], "{DAVID_K}, stands on the steps before {PALACE}, and below him stands a great crowd of {ISRAEL}, looking up to him. {UNARMED}. Wide view.",
  "The king stands still and looks over his people; they look up to him." + MANT)
S('A09a', 'I', ['DAVID'], "{MEMORY}: {DAVID}, stands alone on a stony valley floor with a sling hanging from one hand, small under a huge sky, and looks up. {ONE}. No giant, no soldiers. {FORMLESS}. {OPENBG}. Wide view.",
  "The youth stands still and breathes; the sling hangs quietly." + LIGHT)
S('A09b', 'I', [], "{MEMORY}: far below in a dry valley many tiny {PHIL}, run away from us in every direction, scattered and disordered, not in a line, some shields thrown away on the ground. {NOBLOOD}. {NODEAD}. Very wide view from a height.",
  "The tiny figures hurry on away from us and stay tiny." + FROZEN)
S('A09c', 'T', ['DAVID_K'], "{DAVID_K}, stands on a hilltop at sunrise and looks out over endless ranges of hills with many far towns. He is seen from behind and a little to one side. {ONE}. {OPENBG}. Very wide view.",
  "The king stands still and looks out; he never turns round." + MANT + LIGHT)
S('A10a', 'T', [], "{IMAGINED}: {FARM}. An Israelite family plants a young olive tree in the earth: the father holds the slender tree upright, the mother and two children press the earth round it with their hands. Exactly four people. Medium-wide view.",
  "The father holds the young tree still; the others press the earth gently with their hands. Exactly four people.")
S('A10b', 'T', [], "{IMAGINED}: evening in {FARM}. Old and young people sit in peace under vines before the doors, and children play. {UNARMED}. Wide view.",
  "The children play on the spot; the old people sit and talk quietly." + AIR)
S('A10c', 'T', [], "{MEMORY}: raiders with covered faces, in dark cloaks, drive off the oxen of a stone village through the dusk, while an Israelite family crouches hidden behind a low wall in the foreground. {NOBLOOD}. {NODEAD}. No fire. Wide view.",
  "The raiders and the oxen move slowly away in the direction they already face; the family behind the wall crouches still.")
S('A11a', 'I', [], "{MEMORY}: an Israelite leader of old, a bearded man in a plain brown tunic, blows a curved ram's horn on a rocky hill at dawn, and men with staffs climb up toward him from below. {NOROME}. {OPENBG}. Wide view.",
  "The man holds the horn to his lips; the men below climb slowly on. The horn stays the same size.")
S('A11b', 'I', ['NATHAN'], "{NATHAN}, kneels by night on the stone floor of {NATROOM}, with his face lifted and his open hands on his knees, overwhelmed. {ONE}. {FORMLESS}. {NOHALO}. Medium view.",
  "The prophet kneels and breathes deeply, his face lifted, his lips closed." + LIGHT + EYES)
S('A11c', 'I', ['DAVID_K'], "{IMAGINED}: {DAVID_K}, sits on a mat in the middle of his large family: grown women in plain wool dresses, boys and girls of many ages, a small child on his knee. {UNARMED}. {PALROOM}. Medium-wide view.",
  "The king looks at the children; the small child on his knee leans against him. Everyone stays in place.")
S('A12a', 'T', [], "{IMAGINED}: the plain, closed stone door of a tomb cut into a pale limestone hillside at evening, an old olive tree beside it. {NOMAN}. {NOSCRIPT}. No columns. Medium-wide view.",
  "The leaves of the olive tree stir a little." + FROZEN)
S('A12b', 'T', [], "{IMAGINED}: seen from behind against a pale golden sky, an old king in a long robe, the dark outline of his figure bent with age, lays his hand on the shoulder of a tall young man who stands straight beside him. Faces are not seen. {TWO}. Medium-wide view.",
  "The two figures stand still, the old man's hand on the young man's shoulder. They never turn round." + LIGHT)
S('A12c', 'T', [], "{IMAGINED}: a young king with dark curly hair, seen from behind, his face not seen, in a long cream robe and a plain gold band, walks up one low step to {THRONE}. {ONE}. {PALROOM}. Medium-wide view.",
  "The young king stands before the chair with his back to us and slowly lays his hand on its arm. He never turns round.")
S('A13a', 'T', [], "{IMAGINED}: on a broad hilltop {BUILDERS}, many of them, raise the first courses of a great rectangular building of huge squared pale stones, with ramps of earth and wooden sledges; the building is only as high as a man. {NOTEMPLE}. Wide view.",
  "The far builders work slowly on the spot; no stone moves by itself." + AIR)
S('A13b', 'T', [], "{THRONE}, stands empty in a quiet stone hall in clear morning light. {NOMAN}. {FORMLESS}. Medium view.",
  "Nothing moves; only the light on the floor warms very slightly." + LIGHT)
S('A14a', 'T', [], "{IMAGINED}: an Israelite father kneels and steadies his small son, who takes his first steps on a village path, with both hands ready round him. {TWO}. {OPENBG}. Medium view.",
  "The small boy takes one unsteady step; the father's hands stay close round him. Exactly two people.")
S('A14b', 'I', [], "{IMAGINED}: a young king with dark curly hair, seen from behind, his face not seen, in a long cream robe, stands with bowed head among bare thorn bushes under a stormy sky; far off on the ridges stand the dark, small shapes of foreign soldiers. No one touches him. {NOBLOOD}. Wide view.",
  "The figure stands with bowed head and breathes; he never turns round. The far soldiers stand still.")
S('A15a', 'T', ['SAUL'], "{MEMORY}: {SAUL}, sits alone in a dark stone hall on a plain wooden chair, his head in his hand, his gold circlet lying on the floor before him. {ONE}. {NOSWORD}. Medium-wide view.",
  "The old king sits with his head in his hand and breathes heavily. The circlet lies still.")
S('A15b', 'I', [], "Dawn after a stormy night over the hills of Judah: dark clouds draw off and warm light lies on a green valley with one small stone house. {EMPTY}. Very wide view.",
  "The dark clouds drift very slowly." + LIGHT)
S('A16a', 'T', [], "{IMAGINED}: a long line of kings, one behind the other, father and son and son's son, walks along a ridge toward a bright horizon, seen as dark outlines from the side, each with a plain narrow band round his head. No faces. {OPENBG}. Very wide view.",
  "The far figures walk slowly on toward the brightness and stay small." + LIGHT)
S('A16b', 'T', [], "{THRONE}, stands alone on a hilltop under an endless sky full of quiet stars. {NOMAN}. {NOTEMPLE}. Wide view.",
  "Every star stays exactly where it is; no streak and no trail of light crosses the sky." + FROZEN)
S('A17a', 'T', ['NATHAN'], "First morning light in the stepped lanes of a small stone town: {NATHAN}, hurries up the steps toward {PALACE}. {ONE}. Medium-wide view.",
  "The prophet comes quickly down two more steps before the house and stays fully in the picture; he does not turn round. His cloak hangs still." + AIR)
S('A17b', 'T', ['DAVID_K', 'NATHAN'], "In {PALROOM}: {NATHAN}, on the right, stands and speaks earnestly with both open hands held out; {DAVID_K}, on the left, has risen from {THRONE}, and listens without moving. {TWO}. Medium-wide view.",
  "The prophet speaks quietly, his open hands held out; the king listens with closed lips." + LIPS + MANT)
S('A17c', 'T', ['DAVID_K'], "Close view from the chest up of {DAVID_K}, listening, amazed, his eyes wide and moist, lips closed. {ONE}. {PALBG}. {NOHALO}.",
  "The king listens and breathes; he slowly lowers his eyes. His lips stay closed. His face stays exactly as it is painted." + EYES)

S('A18a', 'T', ['DAVID_K'], "{DAVID_K}, seen from behind, walks alone across an open place of pale stone toward the open front of {TENT}. {ONE}. {NOTEMPLE}. Wide view.",
  "The king walks slowly away from us toward the tent; he never turns round." + MANT)
S('A18b', 'T', ['DAVID_K', 'ARK'], "{TENTIN}: {DAVID_K}, sits on the bare ground, small and quiet, with folded legs, a few paces before {ARK}. Only one person. {ARKSMALL}. {NOHALO}. Wide view.",
  "The king sits quite still on the ground with lowered head and breathes. The golden chest stays exactly as it is painted." + MANT)
S('A18c', 'T', ['DAVID_K'], "Close view of the face of {DAVID_K}, in prayer, looking up with humble wonder, speaking softly. Head and shoulders only. {ONE}. {TENTBG}. {NOHALO}.",
  "The king speaks a few soft words, his eyes lifted." + LIPS + EYES)
S('A18d', 'I', [], "{MEMORY}: a small stone farmhouse of Bethlehem among barley fields and olive trees; an old father stands in the doorway and eight sons work and walk about the yard. Exactly nine people. {UNARMED}. Wide view.",
  "The people in the yard move only a little, each on the spot; the old father stands in the doorway.")
S('A19a', 'T', ['DAVID_K'], "{DAVID_K}, sits on the ground and has opened both empty hands before him, shaking his head in wonder. Seen from the side. {ONE}. {TENTBG}. {NOHALO}. Medium view.",
  "The king looks down at his empty open hands and speaks softly. The hands stay empty." + LIPS + MANT)
S('A19b', 'T', [], "{IMAGINED}: an endless road runs over hill after hill into a far, bright morning, and on it, far away, walk a few small figures, fathers with children by the hand. {OPENBG}. Very wide view.",
  "The far figures walk slowly on and stay small." + LIGHT)
S('A20a', 'T', ['DAVID_K'], "Close view of {DAVID_K}, silent, his eyes closed and his hand laid over his mouth, words failing him. {ONE}. {TENTBG}. {NOHALO}.",
  "The king keeps his hand over his mouth and his eyes closed, and breathes slowly.")
S('A21a', 'I', ['ARK'], "Close view of the lid of {ARK}. Only the flat rectangular gold lid and the upper edge of the chest are in the frame. The two small figures wear long robes of hammered gold that cover them to the feet. Soft dim light. {NOMAN}. {TENTBG}.",
  "Nothing in the picture moves; only the soft light on the gold changes very slightly. The golden figures are lifeless metal and never move.")
S('A21b', 'T', ['DAVID_K'], "{DAVID_K}, bows forward from where he sits until his forehead almost touches the ground, his hands flat on the earth. {ONE}. {TENTIN}. {NOHALO}. Medium-wide view.",
  "The king stays bowed low, his hands on the ground, and breathes." + MANT)
S('A22a', 'T', [], "A vast night sky over dark, silent hills, thick with quiet stars. {EMPTY}. Very wide view.",
  "Every star stays exactly where it is; no streak, line or trail of light crosses the sky." + FROZEN)
S('A22b', 'I', [], "By the light of a small clay oil lamp an old Israelite grandmother in a grey-blue dress and linen head scarf tells a story to five children who sit close round her with wide eyes. Exactly six people. A plain stone wall behind. {UNARMED}. Medium view.",
  "The old woman speaks quietly and lifts one hand a little; the children listen. The small flame stays small." )
S('A23a', 'T', [], "{MEMORY}: {HOST}, walks toward us over dry sand between {WALLS}. No soldiers. Wide view.",
  "The people walk slowly forward and stay fully in the picture. The two walls of water stand still like dark glass; no water falls and the sand stays dry.")
S('A23b', 'T', ['MOSES'], "{MEMORY}: {MOSES}, stands on a rock in the desert with one hand raised, and around him, seen from behind, a great crowd of {ISRAEL}, looks up to him. {OPENBG}. He is the only man with a grey mantle. Medium-wide view.",
  "The old man holds his hand raised; the crowd stands still and never turns round. The grey mantle hangs still.")
S('A23c', 'T', [], "{MEMORY}: small crude idols of baked clay lie fallen and broken on the floor of an empty stone hilltop shrine, open to the sky, weeds growing between the stones. {NOMAN}. {NOSCRIPT}. Medium view.",
  "The weeds stir a little." + FROZEN)
S('A24a', 'T', [], "A great assembly of {CROWD}, families of all ages, stands on a green hillside in the morning, seen from the side, their faces lifted and calm. {UNARMED}. {OPENBG}. Wide view.",
  "The people stand quietly together and look up; a few children move their heads." + LIGHT)
S('A25a', 'T', ['DAVID_K'], "{DAVID_K}, kneels upright in prayer with both open hands lifted, his face earnest and bold, seen from the side. {ONE}. {TENTBG}. {NOHALO}. Medium view.",
  "The king speaks earnestly, his open hands lifted." + LIPS + MANT + EYES)
S('A26a', 'T', [], "{CROWD}, many of them, on an open place of pale stone lift their hands and call out in praise in the morning light. {UNARMED}. {NOTEMPLE}. Medium-wide view.",
  "The people hold their hands lifted and sway a little." + LIGHT)
S('A26b', 'I', [], "{CITY}, in clear morning light, a small, firm town on its ridge, seen from the hill across the valley. {NOMAN}. {NOTEMPLE}. Very wide view.",
  "A few small birds glide far off over the valley and stay small." + FROZEN)
S('A27a', 'T', [], "{IMAGINED}: a small family house of pale field stone grows on a hillside: the father sets a stone on the wall, three grown sons bring more stones. Exactly four people, all bearded Israelite men in wool tunics. {OPENBG}. Medium-wide view.",
  "The father presses the stone into its place with both hands; the sons stand holding their stones. Exactly four people.")
S('A27b', 'T', ['DAVID_K'], "Close view of the clasped hands of a king, coming from sleeves of fine cream wool with a dark-blue woven border, resting on his knees; the king is {DAVID_K}, but his face is outside the picture. Only the hands and lap are seen. {TENTBG}.",
  "The clasped hands tighten slowly and rest again. Two hands only.")
S('A28a', 'T', ['DAVID_K'], "Close view of the face of {DAVID_K}, in profile, at peace in prayer, his face lifted a little, his eyes half closed and dark brown, a quiet, trusting expression with closed lips. Head and shoulders only. {ONE}. {TENTBG}. No jars, no vessels, no tools. {NOHALO}.",
  "The king breathes slowly and closes his eyes in peace. His lips stay closed.")
S('A29a', 'T', ['DAVID_K', 'ARK'], "{TENTIN}, seen from the back of the tent: {DAVID_K}, kneels with his open hands on his knees, far smaller, beyond {ARK}, which stands in the foreground. Behind him through the open front the evening sky. Only one person. {ARKSMALL}. Wide view.",
  "The king kneels quietly and breathes. The golden chest and the cherubim stay exactly as they are painted." + MANT)
S('A29b', 'I', [], "Dusk: {TENT}, glows softly from within on an open place of a small stone town, the first stars above it. {NOMAN}. {NOTEMPLE}. Wide view.",
  "The soft glow of the tent stays exactly the same. Every star stays where it is." + FROZEN)

# ===== 2 Samuel 8
S('B01a', 'T', ['DAVID_K'], "{DAVID_K}, strides at the head of {DMEN}, {ARMS}, down from the hills toward a yellow plain in the early light. {NOROME}. {OPENBG}. Wide view.",
  "The king and his men walk slowly forward and stay fully in the picture; every spear stays upright." + MANT + AIR)
S('B01b', 'T', [], "Across a yellow plain, {PHIL}, turn and hurry away toward a far city, dropping a few round shields. {NOBLOOD}. {NODEAD}. Wide view.",
  "The soldiers hurry away from us and grow a little smaller; nobody turns round." + AIR)
S('B01c', 'I', [], "The open wooden gate of a Philistine town of mud brick: {DMEN}, stand in it at guard with upright spears, and an old Philistine elder without weapons, a clean-shaven man in a long dark-red fringed robe, bows before them. {NOBLOOD}. Medium-wide view.",
  "The elder stays bowed; the guards stand still and every spear stays upright.")
S('B02a', 'T', [], "Seen from a height: on a wide, bare plain beyond the Dead Sea many {MOAB}, disarmed, lie face down side by side in long rows on the ground, alive and waiting, while a few {DMEN}, stand at the ends of the rows. {NOBLOOD}. {NOSWORD}. Very wide view.",
  "The men on the ground lie still and breathe; the standing men do not move." + FROZEN)
S('B02b', 'T', [], "Close view of a long, plain measuring cord of twisted flax with knots, drawn tight just above dry, stony ground between two men's hands. {HANDS}. No blood, no weapons.",
  "The cord is drawn a little tighter and trembles. Two hands only.")
S('B02c', 'T', [], "{MOAB}, freed and alive, stand up slowly from the ground and look at one another with grave, stunned faces, dust on their clothes. {UNARMED}. {NOBLOOD}. {OPENBG}. Medium view.",
  "The men rise a little and look at one another in silence. Mouths stay closed." + AIR)
S('B02d', 'T', ['DAVID_K'], "Before {PALACE}: five {MOAB}, with bowed heads, set down baskets of wool, jars and a pair of white rams before {DAVID_K}, who stands on the steps. {UNARMED}. Wide view.",
  "The men stay bowed beside their gifts; the king looks at them gravely. The rams stand still." + MANT)
S('B03a', 'T', [], "{HADAD}, stands in one of many {CHARIOTS}, at the head of his army and points forward toward a broad, slow, brown river in the far distance. {ARAM}, on foot follow behind. {NOROME}. Wide view.",
  "The king of Zobah holds his arm pointed forward; the horses toss their heads and stay in place." + AIR)
S('B03b', 'T', [], "The Euphrates: a very broad, slow, brown-green river between flat banks with reeds, willows and poplars under a wide sky. {EMPTY}. No buildings. Very wide view.",
  "The broad water glides slowly, calm and flat: no waves, no foam. The reeds stir a little.")
S('B03c', 'T', ['DAVID_K', 'JOAB'], "On a ridge above a wide plain: {DAVID_K}, and {JOAB}, look down at a far, long, dark line of chariots coming through the dust. {TWO}. {OPENBG}. Medium-wide view from the side.",
  "The two men stand still and look down; the king's jaw tightens. Mouths stay closed." + MANT)
S('B04a', 'T', [], "Two armies meet on a wide plain, seen from far off: on the left a mass of small Israelite men on foot with round shields, on the right many small {CHARIOTS}, turning and breaking apart in confusion. {NOBLOOD}. {NODEAD}. Very wide view.",
  "The small chariots on the right wheel about and draw back; the men on foot move slowly forward. All figures stay small.")
S('B04b', 'T', [], "After the battle: a great number of empty {CHARIOTS}, without their horses, stand crowded together on the plain, their poles on the ground, and a few {DMEN}, walk among them. {NOBLOOD}. {NODEAD}. Wide view.",
  "The men walk slowly among the chariots; the chariots stay still." + AIR)
S('B04c', 'T', [], "A great column of captured {ARAM}, unarmed, their hands empty, walks across the plain between a few {DMEN}, with upright spears. {NOBLOOD}. Wide view.",
  "The column walks slowly on in the direction it already faces; every spear stays upright." + AIR)
S('B04d', 'I', [], "Evening on the plain: many brown and grey horses without harness stand quietly together with hanging heads, and one Israelite soldier with short black hair, a blue-grey cloth band round his forehead and a short, knee-length brown wool tunic with a leather belt strokes the neck of the nearest one with a sorrowful face. No wounds, {NOBLOOD}. Exactly one man. Wide view.",
  "The horses stand still with hanging heads; the man strokes the neck of the horse slowly.")
S('B05a', 'T', [], "The army of the Arameans of Damascus marches out of the gate of an oasis town of pale mud brick among green orchards and poplars: {ARAM}, with long spears held upright and round wicker shields. {NOROME}. {NOTEMPLE}. Wide view.",
  "The men march slowly forward in the direction they already face; every spear stays upright." + AIR)
S('B05b', 'T', [], "Close view of three Aramean shields of wicker and hide and two broken spears lying in dry grass on an empty battlefield at dusk, far hills behind. {NOMAN}. {NOBLOOD}. Close, low view.",
  "The dry grass stirs a little." + FROZEN)
S('B06a', 'T', [], "On the flat roof of a mud-brick gate tower above green orchards stand four {DMEN}, {ARMS}, on watch, and look out over an oasis town. Exactly four people. {NOTEMPLE}. Medium-wide view.",
  "The four men stand and look out; one turns his head a little. Every spear stays upright.")
S('B06b', 'T', [], "{ARAM}, lead a line of loaded donkeys with bales and jars along a road up toward {CITY}, to bring tribute. {UNARMED}. {NOTEMPLE}. Wide view.",
  "The men and donkeys walk slowly on up the road in the direction they already face." + AIR)
S('B06c', 'T', ['DAVID_K'], "{DAVID_K}, kneels alone on one knee on a stony height at sunrise after battle with bowed head, his sheathed sword laid on the ground before him. {ONE}. {FORMLESS}. {OPENBG}. {NOHALO}. Medium-wide view.",
  "The king kneels with bowed head and breathes; he does not touch the sword." + MANT + LIGHT)
S('B07a', 'T', [], "Seen from behind and from the side: a line of {DMEN}, climbs the road away from us up to the open gate of {CITY}, and each man carries on his back or in his arms one of {SHIELDS}. {ISRAEL}, watch from the roadside. The men walk toward the town, not away from it. {NOTEMPLE}. Medium-wide view.",
  "The men walk slowly on with the golden shields in their arms and stay fully in the picture; the people watch." + AIR)
S('B07b', 'T', [], "Close view of five {SHIELDS}, leaning against a pale stone wall in warm light. {NOMAN}. {NOSCRIPT}. Close view.",
  "Nothing moves; the soft light on the gold changes very slightly." + FROZEN)
S('B08a', 'T', ['DAVID_K'], "In a storehouse with walls of pale stone: {DAVID_K}, looks at great stacks of dull red-brown bronze ingots, bowls and rods, which {DMEN}, set down along the wall. {NOSCRIPT}. {NOSWORD}. Medium-wide view.",
  "The king looks along the stacks; one man bends and lays his hands on a stack. Nothing falls." + MANT)
S('B08b', 'T', [], "{IMAGINED}: many years later, a huge round basin of dull bronze, higher than two men, stands on the backs of bronze oxen in a paved court of pale stone, and one small priest in a white linen robe stands beside it and looks up. {ONE}. {NOSCRIPT}. {NOTEMPLE}. Wide view.",
  "The small priest stands and looks up." + FROZEN)
S('B09a', 'T', [], "In a hall with walls of dark basalt stone: {TOI}, sits forward on a plain chair and listens with growing delight to a dusty messenger in a brown tunic who kneels before him. {TWO}. {NOSCRIPT}. No statues. Medium view.",
  "The messenger speaks breathlessly; the old king listens and nods, smiling with closed lips. Exactly two people.")
S('B10a', 'T', [], "{JORAM}, rides on a grey mule at the head of a small caravan of men in blue and white fringed robes and loaded donkeys through green hills. {UNARMED}. {OPENBG}. Wide view.",
  "The mule and the caravan walk slowly on in the direction they already face." + AIR)
S('B10b', 'T', ['DAVID_K'], "In {PALROOM}: {JORAM}, on the right, bows deeply with a hand on his heart before {DAVID_K}, on the left, who has risen from {THRONE}, to greet him. {TWO}. Medium-wide view.",
  "The visitor stays bowed with his hand on his heart; the king nods to him kindly and does not bow." + MANT)
S('B10c', 'T', [], "Close view of gifts on a woven blue cloth: three plain silver bowls, two gold cups and a tall jug of polished bronze. {NOMAN}. {NOSCRIPT}. Behind them only a pale stone wall.",
  "Nothing moves; the soft light on the metal changes very slightly." + FROZEN)
S('B11a', 'T', ['DAVID_K', 'ZADOK'], "Before the open front of {TENT}: {DAVID_K}, holds out a silver bowl with both hands to {ZADOK}, who receives it with both hands; around their feet stand many vessels of silver, gold and bronze. {TWO}. {NOHALO}. Medium view.",
  "The priest in white holds the bowl with both hands; the king lets go, lowers his hands and stands straight. At the end only the priest holds the bowl. Exactly two people." + MANT)
S('B11b', 'T', [], "Inside a storeroom with thick walls of pale stone: rows of silver bowls, gold cups, bronze jars and closed wooden chests stand on wooden shelves, untouched, in the light of one small oil lamp. {NOMAN}. {NOSCRIPT}. Medium-wide view.",
  "The small flame wavers a little." + FROZEN)
S('B12a', 'T', [], "Seen from high above, a wide land with roads from every side leading to one small walled town on a ridge in the middle, and on each road a tiny caravan moves toward the town. {NOTEMPLE}. Very wide view from the air.",
  "The tiny caravans creep very slowly toward the town. No clouds and no cloud shadows appear." + FROZEN)
S('B13a', 'T', ['DAVID_K'], "{DAVID_K}, comes home at the head of {DMEN}, up the road to the gate of a small town with a wall of huge, rough boulders, and {CROWD}, line the road and call his name with lifted hands. {NOTEMPLE}. Wide view.",
  "The king walks slowly forward and stays fully in the picture; the people wave their lifted hands." + MANT + AIR)
S('B13b', 'T', [], "The Valley of Salt: a long, white, glaring valley floor of dry salt between bare, dark-red mountains under a pale sky; the tracks of many feet cross the salt. {EMPTY}. Very wide view.",
  "Nothing moves in the still heat." + FROZEN + AIR)
S('B13c', 'T', ['ABISHAI'], "{ABISHAI}, stands on a rock above a white salt valley between dark-red mountains, his dagger in its sheath, one arm raised to hold back {DMEN}, who stand behind him with upright spears. {NOBLOOD}. {NODEAD}. {NOROME}. Medium-wide view.",
  "The warrior keeps his arm raised and looks down into the valley; the men behind him stand still. Every spear stays upright.")
S('B14a', 'T', [], "A small, square guard post of rough red stone on a height in dark-red rocky mountains, three {DMEN}, on its wall with upright spears. Exactly three people. {NOTEMPLE}. Wide view.",
  "The three men stand and look out over the mountains. Every spear stays upright." + AIR)
S('B14b', 'T', [], "Six {EDOM}, unarmed, stand with lowered heads before two {DMEN}, with upright spears, in a village of rough stone huts under dark-red cliffs. {NOBLOOD}. Medium-wide view.",
  "The unarmed men stand with lowered heads and breathe; the two guards stand still. Every spear stays upright.")
S('B15a', 'T', ['DAVID_K'], "In the open gate of a town with a wall of huge boulders, {DAVID_K}, sits on a plain stone seat and hears a poor widow in a patched brown dress, who stands before him with a small boy and speaks with open hands; elders with grey beards stand at the side. {UNARMED}. Medium-wide view.",
  "The widow speaks quietly with open hands; the king leans forward and listens. The boy holds her dress." + MANT)
S('B15b', 'T', ['DAVID_K'], "{DAVID_K}, stands between two quarrelling Israelite shepherds, one in a cream and one in a brown tunic, and lays his open hand flat on the head of the one lamb that stands between them, giving a calm judgment. {THREE}. {OPENBG}. Medium view.",
  "The king speaks calmly and looks from one man to the other; his hand rests on the lamb. Exactly three people and one lamb." + LIPS + MANT)
S('B15c', 'I', [], "Close view of a simple hand balance of bronze with two small pans, hanging exactly level, a few round grey weighing stones in each. {NOMAN}. {NOSCRIPT}. A pale stone wall behind.",
  "The two pans tremble a little and stay level. The weighing stones stay dull grey stone.")
S('B16a', 'T', ['JOAB'], "{JOAB}, stands with folded arms before long ranks of {DMEN}, {ARMS}, on a drill field outside a stone town. {NOROME}. Medium-wide view.",
  "The commander stands with folded arms and looks along the ranks; the men stand still. Every spear stays upright.")
S('B16b', 'T', [], "{RECORDER}, sits at a low cedar-wood table in a plain stone room and holds a closed, rolled scroll of leather in both hands, more rolled scrolls beside him. {ONE}. {NOSCRIPT}. Medium view.",
  "The man turns the closed scroll slowly in his hands and looks at it thoughtfully. The scroll stays rolled up.")
S('B17a', 'T', ['ZADOK'], "{ZADOK}, on the left, and {AHIM}, on the right, stand side by side in white linen before the cream-white cloth of a large tent, their hands empty and folded. {TWO}. {NOHALO}. Medium view.",
  "The two priests stand quietly and breathe; one nods to the other. Exactly two people. Mouths stay closed.")
S('B17b', 'T', [], "{SCRIBE}, sits cross-legged on a mat with a wooden writing board on his knees, seen from the front so that the side with writing faces away from us, and looks up attentively. {ONE}. {NOSCRIPT}. {PALBG}. Medium view.",
  "The scribe looks up and listens, then lowers his eyes to the board. His hands stay still on it.")
S('B18a', 'T', ['BENAIAH'], "{BENAIAH}, stands with one hand on his belt before a row of {GUARDSD}, in the courtyard of a house of pale stone. {NOROME}. Medium-wide view.",
  "The big man stands calmly and breathes; the guards behind him stand still. Every spear stays upright.")
S('B18b', 'T', ['DAVID_K'], "{DAVID_K}, stands in {PALROOM}, with six of his sons before him, boys and youths between eight and eighteen with dark auburn hair, in clean ankle-length robes of cream wool, and looks at them with pride. Exactly seven people. {UNARMED}. Medium-wide view.",
  "The king looks from one son to the next; the boys stand quietly. Exactly seven people. Mouths stay closed." + MANT)
S('B18c', 'I', ['DAVID_K'], "Evening: {DAVID_K}, stands alone on the flat roof of his house, seen from behind, and looks out over the quiet lamps of a small stone town and the wide dark hills beyond. {ONE}. {NOTEMPLE}. Very wide view.",
  "The king stands still and looks out; he never turns round. The small lamps stay the same." + MANT)

NOTES = [
 "Text: 2 Samuel 7:1-29 and 8:1-18 in full, no verse skipped or abridged (47 verses). Added from the parallel 1 Chronicles 18: the end of 18:8 (what Solomon later made of the bronze) after 2 Samuel 8:8, and 18:12 (Abishai in the Valley of Salt) after 8:13. 1 Chronicles 17 runs parallel to 2 Samuel 7 and is not repeated. Beats are cut from the BSB by program. Speakers: N narrator, D David, P Nathan, G the LORD (7:5-16 in one voice; Nathan is seen receiving the word). Every verse was read; no slips found.",
 "Still ids: A = 2 Samuel 7, B = 2 Samuel 8; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized, REF character sheet (no clip).",
 "New sheets: refs/REF-NATHAN.jpg (NATHAN, about fifty; returns in 2 Samuel 12 and 1 Kings 1) and refs/REF-BENAIAH.jpg (BENAIAH; returns in 2 Samuel 20 and 23 and 1 Kings 1-2; the scars on his forearm look ahead to the lion of 23:20, I). Reused word for word: DAVID_K, DAVID, JOAB, ABISHAI, ARK, ZADOK, SAUL, MOSES. Toi, Joram, Hadadezer, Jehoshaphat, Seraiah and Ahimelech son of Abiathar are blocks only.",
 "7:12-16 the promised son is seen only from behind and never named; the building of 7:13 is shown only as first courses of stone; 'forever' is an empty throne under the stars and a line of kings in outline. Which descendant or descendants the words reach to is not decided in the pictures. 7:14 'the rod of men' is far foreign soldiers; no blow is shown.",
 "7:18 David sits before the LORD: on the bare ground in the tent before the ark (T for sitting; the tent and the ark I from 6:17). God is light and voice only.",
 "8:2 the measuring of the Moabites is shown as rows of living men on the ground and a cord; the execution is spoken, not shown. 8:4 the hamstringing is spoken; the picture is unwounded horses standing with hanging heads. No dead, no wounds, no blood anywhere. The numbers are spoken as written and not pictured as counts (1 Chronicles 18:4 and 2 Samuel 8:4 differ in some manuscripts; not discussed).",
 "8:1 Metheg-ammah is not identified; the picture is a town gate handed over (I). 8:13 'Edomites' follows the BSB. 2 Samuel 8:13 names David and 1 Chronicles 18:12 names Abishai for the same battle: both are spoken one after the other, unresolved. 8:17 'Ahimelech son of Abiathar' as written. 8:18 'priestly leaders' as the BSB has it; the sons wear plain robes, no priestly dress.",
]
SEL = f'{D}/selects.json'
ep = {"id": ID, "title": "A House for David", "passage": "2 Samuel 7-8; 1 Chronicles 18:8, 12", "translation": "BSB", "takes": 3, "style": p['style'], "characters": C, "blocks": B, "voices": VO,
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": json.load(open(SEL)) if os.path.exists(SEL) else {}, "cues": {}, "card_title": "A House for David",
      "card_notes": ["Every spoken word is Scripture: 2 Samuel 7:1–8:18, complete, with 1 Chronicles 18:8 (part) and 18:12.", "The imagery is artistic interpretation."], "notes": NOTES}
if os.path.exists(f'{D}/fixes.py'): exec(open(f'{D}/fixes.py').read())
ids = [s['id'] for s in stills]; assert len(set(ids)) == len(ids)
for s in stills:
    for k in re.findall(r'\{(\w+)\}', s['prompt']): assert k in C or k in B, (s['id'], k)
    if s['tag'] != 'REF':
        for c in C: assert (('{' + c + '}') in s['prompt']) == (c in s['refs']), (s['id'], c)
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', sum(c['duration'] for c in clips), 'clip seconds')
