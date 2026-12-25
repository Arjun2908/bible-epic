#!/usr/bin/env python3
"""Builds episodes/s03e06b/episode.json (Deuteronomy 8-17, selected verses). Run from the repo root. Paintings unit: no clips of its own.
stillfixes.json and selects.json are read by pipeline/author.py. MOSES_120 and JOSHUA_70 come from episodes/s03e05g/cast.json (sheets REF-MOSES-120, REF-JOSHUA-SEVENTY)."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e06b'; e3 = L('s03e03e'); c3 = L('s03e03c'); cast = json.load(open('episodes/s03e05g/cast.json'))
C = {'MOSES_120': cast['MOSES_120'], 'JOSHUA_70': cast['JOSHUA_70']}
B = {n: e3['blocks'][n] for n in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'IMAGINED', 'NOPEOPLE', 'NOWRITE', 'GOODLAND', 'NOBLOOD', 'FORMLESS']}
B.update({n: c3['blocks'][n] for n in ['FOUR']})
B.update({
 "MOAB": "the plains of Moab: a wide, flat, pale-green river plain with a few palms and acacia trees, dry brown hills behind, and far off, beyond a winding line of dark green trees along the Jordan, the blue hills of the land of Canaan",
 "MOABBG": "Behind there are only low cloth shelters far off, a pale-green plain and distant blue hills, out of focus: no walls, no buildings",
 "NEWGEN": "Israelites born in the wilderness, men with warm olive-brown skin, curly dark hair and dark beards in knee-length wool tunics of cream, brown and grey, and women in ankle-length long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves, none of them older than sixty",
 "HOUSE": "a well-built, plain, flat-roofed two-storey house of pale field stones with a wooden door in a frame of wooden posts, on a green hillside among olive trees; no domes, no arches, no columns, no glass",
 "HOUSEBG": "Behind there is only a plain wall of pale field stones in daylight, out of focus",
 "RICH": "a well-off Israelite farmer of about fifty with warm olive-brown skin, a broad, full face and a trimmed grey-black beard, in an ankle-length robe of deep-red wool with a wide woven sash",
 "POOR": "a poor Israelite man of about forty-five with warm olive-brown skin, hollow cheeks and a thin grey-black beard, in a worn, patched knee-length tunic of grey wool with a rope belt, barefoot",
 "WIDOW": "a widow, an Israelite woman of about forty with warm olive-brown skin and a tired, brave face, in an ankle-length dress of faded black-brown wool with a dark head scarf",
 "ORPHAN": "a boy of about eight with curly dark hair and large dark eyes, in an ankle-length patched tunic of brown wool",
 "FOREIGN": "a foreigner, a lean man of about thirty-five with dark-brown skin, close-cropped black hair and a thin black beard, in a long striped tunic of white and indigo wool with a travel-stained tan cloak",
 "LEVITE": "a Levite, a slim Israelite man of about fifty with a long grey beard, in a plain ankle-length tunic of white linen with a blue woven sash",
 "KING": "a young Israelite king of about thirty with warm olive-brown skin, short dark hair and a short dark beard, in a plain ankle-length robe of dark-blue wool, a narrow, plain gold band round his head",
 "FAMILY": "an Israelite father of about forty with a dark beard in a brown tunic, a mother in a grey-blue dress and a cream head scarf, a son of about ten and a daughter of about seven, all in simple long wool clothes",
 "SANCT": "one long, box-shaped tent of brown leather hides within a wide court fenced by a straight wall of plain white linen hangings, small on a green hilltop",
})
VO = {'MO': cast['MOSES_120']['voice']}
V = {8: [2, 3, 4, 7, 8, 10, 11, 12, 13, 14, 17, 18], 9: [6, 9, 15, 17, 18], 10: [12, 13, 14, 17, 18, 19, 22], 11: [11, 18, 19, 20, 26, 27, 28], 12: [5, 7], 13: [1, 2, 3, 4], 14: [2, 22, 28, 29], 15: [7, 8, 11, 12, 13, 15], 16: [1, 13, 14, 16, 18, 20], 17: [14, 15, 16, 17, 18, 19, 20]}
beats([('DEU', c, v, v) for c, vs in V.items() for v in vs], {('DEU', c, v): 'MO' for c, vs in V.items() for v in vs})
for b in author._beats:
    for s in b['segs']: s['sp'] = 'MO'      # the whole passage is Moses speaking; words he quotes (8:17, 13:2, 17:14, 17:16) stay in his voice
_reuse = []
def R(ch, v, unit, still, tag='T'):
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['id'].startswith(f"R{ch:02d}{v:02d}")); _reuse.append({"id": f"R{ch:02d}{v:02d}{'abc'[n]}", "v": f"{ch}:{v}", "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='I'): S(i, prompt, '', tag)

# ===== 8 remember
P('A02a', "{MOAB}. {MOSES_120}, stands on a low, grassy rise on the left and speaks with one arm lifted to a vast crowd of {NEWGEN}, who sit and stand before him to the right as far as the eye reaches. {NOHALO}. Early morning light, very wide view.")
R(8, 2, 's03e02b', 'L21a')
P('A02b', "Close view of {MOSES_120}, looking out over the people with love and gravity, his lips a little parted in speech. {ONE}. {MOABBG}. {NOHALO}. Head and shoulders.")
R(8, 3, 's03e02d', 'P14a'); R(8, 3, 's03e02d', 'P17b')
P('A03a', "Close view of a young Israelite mother in a grey-blue dress who breaks a flat piece of white manna bread and gives it to her small son, but looks up past it, listening, to someone who speaks. {TWO}. {MOABBG}. {NOHALO}.")
P('A04a', "Low, near view of the feet and hems of people who walk side by side over stony ground from left to right: worn but whole leather sandals and unfrayed hems of brown, cream and dull-red wool. No faces. Dust-gold light.", 'T')
P('A07a', "{EMPTY}. A clear brook springs out of a mossy rock and runs down through a green valley between terraced hills; other springs glitter on the far slopes. Fresh morning light. Wide view.", 'T')
P('A08a', "Seen from near: ripe yellow wheat and barley in front, behind it a low stone wall with a vine full of dark grapes, a fig tree, a pomegranate tree with red fruit and silver-green olive trees up the slope. {NOPEOPLE}. Medium view.", 'T')
P('A08b', "Close view on a rough wooden table: a clay bowl of golden olive oil, a piece of dripping honeycomb, split red pomegranates, figs, grapes and flat barley loaves. {NOPEOPLE}. {NOWRITE}. Side light.", 'T')
P('A10a', "{IMAGINED}. {FAMILY}, sit round a low table with bread, olives and fruit before their house; all four have lifted open hands and faces in thanks. {FOUR}. {HOUSEBG}. {NOHALO}. Medium view.", 'T')
P('A11a', "{MOSES_120}, seen from the side, lifts one warning finger, earnest and urgent, leaning toward the people. {ONE}. {MOABBG}. {NOHALO}. Medium close view.")
P('A12a', "{IMAGINED}. Workmen set the last stones on the wall of {HOUSE}, while {RICH}, stands with his hands on his hips in front of it and looks up at it, well pleased. Wide view.", 'T')
P('A13a', "{IMAGINED}. Great herds of brown cattle and white flocks fill a whole green valley at evening, and herdsmen, small, drive them toward stone folds. Very wide view.", 'T')
P('A13b', "Close view: a man's full hands coming from deep-red sleeves let broken pieces and rings of silver and gold run from one palm into the other over an open wooden chest. {HANDS}. No coins. {NOWRITE}.", 'T')
P('A14a', "{RICH}, seen half from below, stands on the flat roof of his house with lifted chin and folded arms and looks down on his lands, his face hard and self-satisfied. {ONE}. Evening sky behind. Medium view.", 'T')
R(8, 14, 's03e01a', 'A11c')
P('A17a', "Close view of {RICH}, looking at his own two strong open hands with a proud half smile. {ONE}. {HOUSEBG}. Head, chest and hands.", 'T')
P('A18a', "{RICH}, has knelt down in the dark, freshly ploughed earth of his field in thin rain, his head bare and bowed, his open hands held out empty before him. {ONE}. {NOHALO}. Medium-wide view.")

# ===== 9 the calf and the tablets
P('B06a', "Close view of five Israelites in the crowd, men and women of different ages, who listen with lowered eyes, ashamed. Exactly five people. {MOABBG}.")
R(9, 9, 's03e03c', 'B18a'); R(9, 9, 's03e03e', 'A28c')
R(9, 15, 's03e03d', 'A15a')
R(9, 17, 's03e03d', 'A19c')
R(9, 18, 's03e03d', 'A31a')
P('B18a', "Close view of {MOSES_120}, remembering, his eyes closed, his brow drawn with old pain, one hand laid on his breast. {ONE}. {MOABBG}. {NOHALO}.")

# ===== 10 what does the LORD ask
P('C12a', "{MOSES_120}, comes down among the people with both open hands held out to them; men, women and children sit close round him and look up at him. {NOHALO}. {MOABBG}. Medium-wide view.")
P('C12b', "Seen from behind: a man, a woman and two children of Israel walk hand in hand along a straight, pale path through green fields toward the first light of morning. {FOUR}. {IMAGINED}. Wide view.")
P('C13a', "Close view of an Israelite youth of about seventeen with curly dark hair, who listens with shining, resolute eyes. {ONE}. {MOABBG}. {NOHALO}.")
P('C14a', "{EMPTY}. Seen from a mountain top: the whole earth lies wide below with seas, mountains and forests, and above it, height above height, the immense heavens with the last stars and the dawn. No sun disk. Very wide view.", 'T')
P('C17a', "At the gate of a small town a rich man in a robe of purple-red wool holds out a purse with silver to an old Israelite judge in a dark-blue robe, who turns his face away and pushes the hand back with his open palm. {TWO}. {HOUSEBG}. {NOWRITE}. Medium view.")
P('C18a', "{WIDOW}, and {ORPHAN}, stand before a kind-faced old man in a brown robe, who puts folded cloaks of thick wool into their arms. {THREE}. {HOUSEBG}. Medium view.", 'T')
P('C18b', "At evening an Israelite woman in a dull-red dress sets a bowl of steaming lentils and bread before {FOREIGN}, who sits on a mat at her door and lays his hand on his heart in thanks. {TWO}. {HOUSEBG}. Medium view.", 'T')
R(10, 19, 's03e01a', 'A14b')
P('C19a', "An old Israelite man in a brown tunic embraces {FOREIGN}, on a country road like a brother. {TWO}. Green hills behind. Medium view.", 'T')
P('C22a', "Night over {MOAB}: the whole plain is covered with the countless small fires of Israel's camp, and above it the sky is just as full of countless stars. {EMPTY}. Very wide view from a hill.", 'T')

# ===== 11 these words; blessing and curse
P('D11a', "{EMPTY}. {GOODLAND}. A soft curtain of rain draws over the hills and valleys, and the wet terraces shine. Very wide view.", 'T')
P('D18a', "Close view: a woman's hands tie a narrow strip of plain leather round the wrist of a man's outstretched hand. {HANDS}. {NOWRITE}. Warm lamplight.")
P('D19a', "Evening in a plain stone house: {FAMILY}, sit on a mat round one small clay lamp; the father speaks and the children listen with open faces. {FOUR}. {NOWRITE}. Medium view.", 'T')
P('D19b', "An Israelite father with a dark beard in a brown tunic walks along a country road with his son of about ten and his daughter of about seven, and explains something to them with an open hand. {THREE}. Green hills, morning light. Medium-wide view.", 'T')
P('D19c', "Night: a mother in a grey-blue dress bends over a sleepy child under a wool blanket and speaks softly to it, one hand on its hair, by the light of one small clay lamp. {TWO}. Medium close view.", 'T')
P('D20a', "Close view: an old man's hand with a reed pen writes small, unreadable dark strokes on the pale wooden doorpost of a stone house. {HANDS}: exactly one hand. The strokes are far too small and rough to read.", 'T')
P('D26a', "{MOSES_120}, stands upright with both arms stretched out wide to the two sides, like a man who shows two ways, his face grave. {ONE}. Behind him only a wide sky with light on one side and dark cloud on the other. {NOHALO}. Medium view.")
P('D27a', "{EMPTY}. A green, sunlit valley of ripe fields and full streams between two hills. {IMAGINED}. Wide view.")
P('D28a', "{EMPTY}. A cracked, dry valley of dead fields and one bare, broken tree under a hard, dark-yellow sky. Wide view.")

# ===== 12-14 one place, one God, a holy people
P('E05a', "{IMAGINED}. From all sides long lines of small people with donkeys, sheep and baskets go up over green hills to {SANCT}. Very wide view.", 'T')
P('E07a', "On a green hilltop {FAMILY}, together with an old servant and a maid, sit on the grass round bread, roast meat and fruit and laugh and eat together; far behind, small, a white linen wall. Exactly six people. Medium view.", 'T')
P('F01a', "At dusk in a town square a tall man in a long, dark-green mantle with burning eyes stands on a step, one arm lifted to the sky, and speaks to a ring of staring townspeople. {NOWRITE}. {HOUSEBG}. Medium-wide view.")
P('F02a', "Close view of the same tall man in the dark-green mantle, smiling, one finger pointing back over his shoulder to a small, crude bronze idol of a standing bull on a stone in the shadow behind him. {ONE}. Dusk.")
P('F03a', "In the crowd an Israelite woman of about thirty-five in a grey-blue dress takes her son by the hand and turns away from the speaker, her face firm; the others still stare. {HOUSEBG}. Dusk. Medium view.")
P('F04a', "An Israelite man and his wife and son walk out of the dark gate of a small stone town into clear morning light, upright, toward us. {THREE}. Medium-wide view.")
P('G02a', "{MOSES_120}, seen from behind, stands with outstretched arms before the endless multitude of {NEWGEN}, all their faces turned to him, golden morning light over all. {NOHALO}. Wide view.", 'T')
P('G22a', "On a threshing floor of beaten earth {RICH}, counts out sheaves of wheat; nine lie on one side, and the tenth he lays by itself on a clean white cloth. {ONE}. {NOWRITE}. Medium view.", 'T')
P('G28a', "In the gate of a small stone town men and women set down sacks of grain, jars of oil and baskets of figs beside a wall, a great common store. {NOWRITE}. Daylight. Wide view.", 'T')
P('G29a', "Round one long, low table in the open gate of a town sit {LEVITE}, {FOREIGN}, {ORPHAN}, and {WIDOW}, side by side and eat bread and stew together. Exactly four people. {HOUSEBG}. Medium view.", 'T')
P('G29b', "Close view of {ORPHAN}, eating a piece of bread with both hands, his eyes bright. {ONE}. {HOUSEBG}.", 'T')

# ===== 15 the open hand
P('H07a', "At the door of a stone house {POOR}, stands with lowered eyes and an empty clay bowl; {RICH}, inside the doorway holds the half-closed door with one hand and hesitates. {TWO}. Medium view.", 'T')
P('H08a', "The door stands wide open: {RICH}, has stepped out and pours grain from a full basket into the sack of {POOR}, who looks up at him, moved. {TWO}. {HOUSEBG}. Medium view.", 'T')
P('H11a', "Very close view: a strong hand from a deep-red sleeve opens wide and lays pieces of silver and bread into two thin, cupped, dusty hands. {HANDS}: exactly three hands. No coins.", 'T')
P('H12a', "At sunrise in a farmyard {RICH}, takes the hands of a Hebrew servant, a lean man of about twenty-eight with a short black beard in a grey tunic, and lets him go free; the servant's face is full of joy. {TWO}. {HOUSEBG}. Medium view.", 'T')
P('H13a', "The freed servant, a lean man of about twenty-eight with a short black beard in a grey tunic, and his wife in a grey-blue dress go off along a road in the morning sun, with a loaded donkey, three sheep and two goats, full sacks and a wineskin. {TWO}. Wide view.", 'T')
R(15, 15, 's03e01a', 'B23b')
R(15, 15, 's03e02b', 'L03b')

# ===== 16 the feasts; justice
R(16, 1, 's03e02a', 'L47a'); R(16, 1, 's03e02a', 'L26a')
P('J13a', "In a green field after the vintage: {FAMILY}, build a hut of leafy branches, palm leaves and willow; baskets of grapes and sheaves stand by. {FOUR}. {NOWRITE}. Medium-wide view.", 'T')
P('J14a', "Evening before many small huts of green branches: {WIDOW}, {FOREIGN}, {LEVITE}, menservants and maids, parents and children hold hands and dance in one long line, laughing, by the light of clay lamps. Wide view.", 'T')
P('J16a', "Three men of Israel, an old one, one of middle age and a young one, walk up a stony path side by side, each carrying a gift: a lamb on the shoulders, a basket of first grain, a jar of new wine. {THREE}. Toward us. Medium-wide view.", 'T')
P('J18a', "In the town gate an old Israelite judge with a full grey beard, in an ankle-length robe of dark-blue wool, sits on a low stone bench and listens to {POOR}, on the left and to a rich man in purple-red wool on the right, his two open hands held level. {THREE}. {HOUSEBG}. Medium view.", 'T')
P('J20a', "Close view of the old judge with the full grey beard, in dark-blue wool, looking straight and steadily ahead with clear, just eyes. {ONE}. {HOUSEBG}. {NOHALO}.")
P('J20b', "The judge stands and lays his hand on the shoulder of {POOR}, before the people in the gate; the poor man lifts his head. The rich man in purple-red turns away on the right. {THREE} near us. {HOUSEBG}. Medium view.")

# ===== 17 the king
P('K14a', "{IMAGINED}. In the square of a stone town a crowd of elders and townspeople press forward with raised, empty hands and point to a high, empty wooden chair. {NOWRITE}. Wide view.", 'T')
P('K15a', "{IMAGINED}. {KING}, stands bareheaded among bearded farmers and shepherds, one of them, equally tall, while an old priest in white linen pours oil from a small horn on his dark hair. His gold band lies in the priest's other hand. Medium view.", 'T')
P('K16a', "Close, dark view of rows of splendid brown horses with bronze-studded leather harness in a long stone stable; one stall in front stands open and empty. {NOPEOPLE}. {NOWRITE}.", 'T')
R(17, 16, 's03e01a', 'A11b')
P('K17a', "{IMAGINED}. {KING}, turns his back on heaped gold vessels, silver bars and embroidered cushions in a shadowy hall and walks toward a plain, sunlit doorway. {ONE}. {NOWRITE}. Medium-wide view.")
P('K18a', "{KING}, sits at a plain wooden table and writes with a reed pen on a long parchment scroll, an open older scroll beside it; two priests in white linen stand behind him and watch. {THREE}. The writing is only rows of tiny strokes, far too small to read. Lamplight. Medium view.", 'T')
P('K19a', "Early morning at an open window without glass: {KING}, his gold band laid aside on the sill, reads alone in a scroll, one finger on the line, absorbed. {ONE}. The strokes are too small to read. Medium close view.", 'T')
P('K20a', "{KING}, kneels on one knee before a seated old farmer in the street and listens to him, his face at the height of the old man's face. {TWO}. {HOUSEBG}. Medium view.")
P('K20b', "{MOAB}, in the last gold of evening. {MOSES_120}, and {JOSHUA_70}, stand side by side, seen from behind, and look over the Jordan to the blue hills of the land. {TWO}. {NOHALO}. Wide view.")

N = {8: 20, 9: 29, 10: 22, 11: 32, 12: 32, 13: 18, 14: 29, 15: 23, 16: 22, 17: 20}
def gaps(c):
    r = []
    for v in (v for v in range(1, N[c] + 1) if v not in V[c]):
        if r and r[-1][1] == v - 1: r[-1][1] = v
        else: r.append([v, v])
    return ', '.join(str(a) if a == b else f'{a}-{b}' for a, b in r)
NOTES = ["Text: Deuteronomy 8-17, condensed to whole verses, one beat per verse, cut from the BSB by program. Everything is spoken by Moses (MO), also the words he quotes. Left out: " + '; '.join(f'chapter {c}: {gaps(c)}' for c in V) + ".",
 "Left out in particular: the driving out and destruction of the nations (9:1-5, 12:2-3, 12:29-31), the penalties for leading others to idols (13:5-18, 17:2-7) and for defying the court (17:12), the food laws (14:3-21) and the rules of offering (12:8-28). They are not denied or softened: 13:1-4 is spoken without its penalty in 13:5. Later units may take them up.",
 "Frame: Moses at 120 (Deuteronomy 31:2, 34:7) speaks to the generation born in the wilderness in the plains of Moab (1:5). MOSES_120 and JOSHUA_70 are the sheets of s03e05g. What he remembers (Egypt, the sea, manna, calf, tablets) is shown with pictures already banked, where he is eighty. What he foresees (houses, feasts, judges, a king) is painted as imagined.",
 "T from the text: the seven kinds of fruit (8:8), sandals and clothes not worn out (8:4), words on hand and doorpost (11:18-20), tithe store in the gates (14:28), servant freed with gifts (15:13-14), huts (16:13), the king's own copy (17:18). I: all faces, houses, the shape of the leather strip, which is plain and shows no later custom. 12:5 the chosen place is not named in the text, so it is a small tent court on an unnamed hill. The king of 17:14-20 is no particular king.",
 "Idols are shown small and crude; no worship is shown. No writing in any picture can be read.",
 "Paintings unit: no clips. Ids: A = 8, B = 9, C = 10, D = 11, E = 12, F = 13, G = 14, H = 15, J = 16, K = 17, then verse and letter; borrowed pictures are R + chapter + verse in 'reuse'."]
finish(ID, "Remember", "Deuteronomy 8-17", C, B, VO, NOTES, ["Every spoken word is Scripture: from Deuteronomy 8 to 17, condensed to whole verses.", "The imagery is artistic interpretation."], e3['style'].replace("The time of Moses in ancient Egypt and the deserts beside it", "The time of Moses and early Israel"), takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
LT = dict(A=8, B=9, C=10, D=11, E=12, F=13, G=14, H=15, J=16, K=17); have = {(LT[s['id'][0]], int(s['id'][1:3])) for s in J['stills']} | {tuple(map(int, r['v'].split(':'))) for r in _reuse}
want = {(c, v) for c, vs in V.items() for v in vs}; assert have == want, have ^ want
print(len(_reuse), 'borrowed', J['style'][:300])
