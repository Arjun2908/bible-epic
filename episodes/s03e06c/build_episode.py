#!/usr/bin/env python3
"""Builds episodes/s03e06c/episode.json (selected passages of Deuteronomy 18-28). Run from the repo root. A paintings unit: no clips. Moses at 120, the plains of Moab and the people of the examples come from s03e06b word for word."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e06c'; q = L('s03e06b')
C = {'MOSES_120': q['characters']['MOSES_120']}
B = {k: q['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'IMAGINED', 'NOPEOPLE', 'NOWRITE', 'GOODLAND', 'NOBLOOD', 'FORMLESS', 'MOAB', 'MOABBG', 'NEWGEN', 'HOUSE', 'HOUSEBG', 'RICH', 'POOR', 'WIDOW', 'ORPHAN', 'FOREIGN', 'LEVITE', 'FAMILY']}
B.update({
 "NOSMILE": "Nobody smiles",
 "PRIEST": "an Israelite priest of about fifty with warm olive-brown skin and a full, dark-grey beard, in an ankle-length long-sleeved tunic of white linen with a woven sash of blue, purple and scarlet and a white linen headband",
 "FARMER": "an Israelite farmer of about thirty-five with warm olive-brown skin, a round, honest face, curly black hair and a short, full black beard, in a knee-length tunic of dull-green wool with a leather belt and sandals",
 "NEIGHBOR": "an older Israelite farmer of about sixty with warm olive-brown skin, a grey beard and a brown head cloth, in a knee-length tunic of undyed cream wool",
 "WARM": "Clear, warm daylight",
 "DARKW": "Painted as a dark warning of something that has not yet happened: dim, bluish light, with the edges of the picture lost in shadow",
 "TOWNH": "a small walled hill town of plain tan stone houses with flat roofs; no domes, no towers with pointed roofs, no columns",
 "BASKET": "one round, flat reed basket filled with ears of barley and wheat, grapes, figs, pomegranates and olives",
 "ALTARS": "a low, square altar of rough, uncut field stones",
 "EXILES": "Israelite men, women and children with warm olive-brown skin, in dusty, torn, long wool clothes of grey and brown",
})
VO = {"MO": "bm_daniel -1", "G": "bm_george -2", "PE": "am_echo", "PR": "bm_lewis", "FA": "am_liam 1"}
D = 'DEU'
P_ = [(D, 18, 15, 19), (D, 20, 1, 4), (D, 21, 22, 23), (D, 22, 1, 4), (D, 22, 8, 8), (D, 24, 10, 15), (D, 24, 17, 22), (D, 25, 13, 16), (D, 26, 1, 11), (D, 26, 16, 19), (D, 27, 9, 10), (D, 28, 1, 6), (D, 28, 12, 14), (D, 28, 15, 19), (D, 28, 47, 49), (D, 28, 52, 52), (D, 28, 62, 67)]
SP = {(D, 18, 16): 'PE', (D, 18, 17): 'G', (D, 18, 18): 'G', (D, 18, 19): 'G', (D, 20, 3): 'PR', (D, 20, 4): 'PR', (D, 26, 3): 'FA', **{(D, 26, v): 'FA' for v in range(5, 11)}, (D, 27, 9): 'MO', (D, 27, 10): 'MO', **{(D, 28, v): 'MO' for v in range(1, 69)}}
for p in P_: author.beats([p], SP)
for b in author._beats:      # Moses speaks all of it; only 27:9 has a narrator
    for s in b['segs']:
        if s['sp'] == 'N' and (b['ref']['ch'], b['ref']['v'][0]) != (27, 9): s['sp'] = 'MO'
_reuse = []
def R(ch, v, unit, still, tag='T'):       # a picture that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still)
    n = sum(1 for x in _reuse if (x['ch'], x['v']) == (ch, v)); _reuse.append({"id": f"R{ch}{v:02d}{'abcdef'[n]}", "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": None, "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

# ===== A: 18:15-19 a prophet like me
P('A15a', "On {MOAB}: {MOSES_120}, stands on a low rock and speaks to an immense crowd of {NEWGEN}, seen from behind in the foreground. {ONE} on the rock. {NOHALO}. Early morning light. Wide view.")
P('A15b', "Close view of {MOSES_120}, looking far into the distance over our heads, as if he saw someone coming who is not yet there. {ONE}. {MOABBG}. {NOHALO}.")
R(18, 16, 's03e03a', 'B18b'); R(18, 16, 's03e03a', 'B19b')
P('A17a', "Remembered: {MOSES_120}, but forty years younger, with iron-grey hair and beard, kneels on dark rock before a wall of thick cloud lit from inside by formless golden light, and listens. {ONE}. {FORMLESS}. Medium-wide view.")
P('A18a', "{IMAGINED}. On a wide, empty road through green hills, far away and small, one single man walks toward us, his face not to be made out, and the light of early morning lies behind him. {ONE}. {NOHALO}. Very wide view.", 'I')
P('A19a', "Close view of four of {NEWGEN}, an old man, a young mother, a boy and a bearded man, who listen with open, earnest faces. {FOUR}. {MOABBG}. {NOSMILE}.")
# ===== B: 20:1-4 do not be afraid
P('B01a', "Seen from behind a small band of Israelite men with spears and plain shields on a hilltop: in the plain below stands an army many times larger, with rows of horses and two-wheeled chariots, dust over it. {NOBLOOD}. {NOWRITE}. Very wide view.")
P('B01b', "Close view of a young Israelite man of about twenty with a first beard, gripping his spear with both hands, his eyes wide with fear. {ONE}. Behind him only grey sky. {NOBLOOD}.", 'I')
R(20, 1, 's03e02b', 'M29a')
P('B02a', "{PRIEST}, steps out in front of long rows of Israelite men with spears and lifts one open hand to speak to them. {NOWRITE}. {NOBLOOD}. Medium-wide view.")
P('B03a', "Close view of {PRIEST}, speaking with a strong, calm face. {ONE}. Behind him only a row of upright spear shafts, out of focus.")
P('B04a', "The same rows of Israelite men stand upright now, their faces calm and firm, and over them the storm clouds open and a broad, clear, formless light falls on them. {FORMLESS}. {NOBLOOD}. Wide view from below.")
# ===== C: 21:22-23 before nightfall
P('C22a', "{EMPTY}. One single bare, old tree stands black on a hill against a heavy, dark-red evening sky. Nothing hangs on it. Wide, sombre view.")
P('C23a', "In the last light of day two men in dark cloaks, seen from behind, lay the final stones on a fresh grave covered with field stones; the sun is just going down. {TWO}. {NOBLOOD}. Wide view.")
P('C23b', "{EMPTY}. A quiet, green valley of the promised land in deep dusk, one first star over the hills. Very wide view.", 'I')
# ===== D: 22:1-4, 8 your brother's ox
P('D01a', "On a stony hillside {FARMER}, has stopped on his way and looks at a lost, red-brown ox and two sheep that stray alone among thorn bushes. {ONE}. Medium-wide view.")
P('D01b', "{FARMER}, leads the red-brown ox on a rope through an open gate in a low wall of field stones to {NEIGHBOR}, who lifts both arms for joy. {TWO}. {WARM}. Medium view.")
P('D02a', "In his own yard at evening {FARMER}, throws an armful of hay to a strange ox that stands beside his own two sheep. {ONE}. {HOUSEBG}. Medium view.")
P('D03a', "Close view: a man's brown hands lift a lost, folded, dusty blue wool cloak from a stone at the edge of a path. {HANDS}: exactly two hands.")
P('D04a', "On a steep, stony road a heavily loaded grey donkey has sunk down on its folded legs; {FARMER}, and {NEIGHBOR}, push and lift with all their strength, one on each side, to raise it up. {TWO}. The donkey is unhurt. Medium view.")
P('D08a', "On the flat roof of {HOUSE}: {FARMER}, builds a waist-high railing of stones and wooden posts along the roof's edge, while his two small children play safely behind it. {THREE}. {WARM}. Medium-wide view.")
# ===== E: 24:10-15, 17-22 the poor
P('E10a', "Before the door of a small, poor stone house {RICH}, stands waiting outside, his hands folded; {POOR}, comes out of the dark doorway and holds out to him his one worn, brown wool cloak. {TWO}. Medium view.")
P('E12a', "Night: {POOR}, lies on the bare floor of a dark hut without a blanket, his knees drawn up, his arms wrapped round himself, awake with cold. {ONE}. Pale moonlight. Medium view.", 'I')
P('E13a', "At sunset {RICH}, lays the worn, brown wool cloak back round the shoulders of {POOR}, who looks at him with wet, grateful eyes. {TWO}. {HOUSEBG}. Medium-close view.")
P('E14a', "In the glaring midday light {FOREIGN}, and {POOR}, side by side, bent low, hoe a stony field, sweat on their faces, while a well-dressed owner stands far behind in the shade of a tree. {THREE}. Medium-wide view.")
P('E15a', "At evening at the edge of a field {FARMER}, counts small pieces of raw silver, rough and uneven like pebbles, into the open, dirty hand of {FOREIGN}. {TWO}. No coins. Low sun behind them. Medium view.")
P('E15b', "Close view: a rough, cracked, earth-stained palm with three small, uneven lumps of raw silver in it, in the last sunlight. {HANDS}: exactly one hand. No coins, no round discs.")
P('E17a', "In the gate of {TOWNH}, before a seated old judge with a white beard stand {WIDOW}, and {ORPHAN}, small and close together, and look up at him. {THREE}. {NOWRITE}. Medium view.")
R(24, 18, 's03e01a', 'A14a')
P('E19a', "In a cut, golden wheat field at evening one single forgotten sheaf stands alone; far off the harvesters go home with a loaded donkey. Wide view.")
P('E19b', "{WIDOW}, bends down in the stubble field and lifts a big, golden sheaf in both arms; {ORPHAN}, beside her holds up a bunch of ears, laughing. {TWO}. {WARM}. Medium view.")
P('E20a', "An old, gnarled olive tree: three men beat its branches with long sticks, and dark olives rain down on cloths spread on the ground. {THREE}. {WARM}. Medium-wide view.")
P('E20b', "The same kind of olive tree when the harvesters are gone: {FOREIGN}, stretches up on his toes and picks the last olives into a fold of his cloak. {ONE}. Evening light. Medium view.")
P('E21a', "In a vineyard on a stone terrace {ORPHAN}, stands before a vine with reddening leaves and holds one heavy, dark-blue bunch of grapes in both hands, his mouth already stained. {ONE}. {WARM}. Medium-close view.")
R(24, 22, 's03e01a', 'A14b'); R(24, 22, 's03e03a', 'B02b')
# ===== F: 25:13-16 honest weights
P('F13a', "Close view: a man's hand reaches into a leather bag, in which two round, smooth weighing stones lie side by side, one clearly bigger than the other, both to be passed off as the same. {HANDS}: exactly one hand. {NOWRITE}: the stones are blank.")
P('F14a', "At a market stall a sleek merchant with a thin smile lays a stone in one pan of a simple hand scale and hides a second stone behind his back; {WIDOW}, stands before him with a small sack of grain and does not notice. {TWO}. {NOWRITE}. Medium view.")
P('F15a', "Close view: a simple bronze hand scale with two pans hangs perfectly level, in one pan golden wheat, in the other one smooth stone. {NOWRITE}. {WARM}, dark background.")
# ===== G: 26:1-11 the firstfruits
P('G01a', "{EMPTY}. {GOODLAND}, in the first light of a clear morning. Very wide view.")
P('G02a', "In his field {FARMER}, cuts the first ripe ears of barley with a small sickle of flint and wood and lays them in {BASKET}. {ONE}. {WARM}. Medium view.")
P('G02b', "{FARMER}, carries {BASKET}, on his shoulder up a stony road toward a green hill, his wife and two children walking behind him. {FOUR}. Morning light. Wide view.")
P('G03a', "{FARMER}, stands on the left before {PRIEST}, on the right and holds out {BASKET}, to him in both arms, his face solemn and glad. {TWO}. Behind them only a plain white linen hanging, out of focus. Medium view.")
P('G04a', "{PRIEST}, sets {BASKET}, down on the ground before {ALTARS}, on which a small, clear fire burns. {ONE}. Medium view.")
R(26, 5, 's02e05a', 'A01b')
P('G05a', "Remembered from long ago: one lonely old wanderer with a staff, a few sheep and a small tent on his donkey crosses an endless, dry steppe under a wide sky. {ONE}. Very wide view.")
R(26, 6, 's03e01a', 'A11c'); R(26, 6, 's03e01a', 'A13a')
P('G07a', "Remembered: before dawn in a brickyard Israelite men, women and old people in worn brown tunics have sunk to their knees and stretch their hands up to a dark sky, crying out. {NOBLOOD}. {NOWRITE}. Medium-wide view.")
R(26, 8, 's03e02b', 'M22a'); R(26, 8, 's03e02b', 'M27b')
P('G09a', "In the sunlit land a white stream of milk runs from a jug into a clay bowl beside a dripping, golden honeycomb on a board of olive wood, green hills with goats and vines behind. {NOPEOPLE}. Close view.")
P('G10a', "{FARMER}, kneels before {ALTARS}, and bows his forehead to the ground, {BASKET}, standing before him. {ONE}. {NOHALO}. Medium view from the side.")
P('G11a', "Under a big fig tree round a cloth with bread, fruit and cheese sit together {FARMER}, his wife and two children, {LEVITE}, and {FOREIGN}, eating and laughing. Exactly six people. {WARM}. Medium view.")
# ===== H: 26:16-19, 27:9-10 today
P('H16a', "Close view of {MOSES_120}, speaking with all his heart, one hand on his chest. {ONE}. {MOABBG}. {NOHALO}.")
P('H17a', "On {MOAB}: thousands of {NEWGEN}, all lift their right hands together, a whole people making a promise. {NOWRITE}. Very wide view from slightly above.")
P('H18a', "An Israelite father of about forty bends down and lifts his small, laughing daughter high in both arms, as a man holds up his greatest treasure. {TWO}. {MOABBG}. Medium view.", 'I')
P('H19a', "Seen from a height in clear morning light the whole huge camp of Israel lies on {MOAB}, tents in straight rows, small people going out in the first sun. Very wide view.")
P('N09a', "{MOSES_120}, stands with one hand lifted for silence, on both sides of him two {PRIEST}, before an endless, silent crowd of {NEWGEN}. {THREE} in front. {NOHALO}. Wide view.")
P('N10a', "Close view of an old woman and a young man side by side among many others, quite still, listening with closed lips. {TWO} in front. {MOABBG}. {NOSMILE}.", 'I')
# ===== J: 28:1-6, 12-14 blessing
P('J01a', "{IMAGINED}. {TOWNH}, shining in morning light high on a green hill over the plains, roads leading up to it from all sides with many small travellers. Very wide view.")
P('J03a', "{IMAGINED}. A lively lane of {TOWNH}, with people greeting one another over full baskets, and beyond the open gate golden fields. {NOWRITE}. Wide view.")
P('J04a', "{FAMILY}, stand laughing in a green pasture among red-brown cows with new calves and white ewes with lambs. {FOUR}. {WARM}. Medium-wide view.")
P('J05a', "Close view: a mother's flour-covered hands knead a big, soft lump of dough in a wooden bowl, next to it a basket brimming with bread. {HANDS}: exactly two hands. {WARM}.")
P('J06a', "At evening {FARMER}, comes in through the door of {HOUSE}, from the bright field with his hoe on his shoulder, and his small son runs toward him from inside. {TWO}. Medium view.")
P('J12a', "{EMPTY}. Heavy, silver-grey rain pours from an opened, golden-edged sky on green hills and dark, ploughed fields. No rays. Very wide view.")
P('J12b', "{FARMER}, stands in his field in the first warm rain with his head thrown back, his eyes shut and both palms open, soaked and happy. {ONE}. Medium view.", 'I')
P('J14a', "Seen from above: one straight, pale road runs on through green land to the horizon, and small on it a family walks without turning aside. {FOUR}. Very wide view.")
# ===== K: 28:15-19, 47-49, 52, 62-67 curse
P('K15a', "Close view of {MOSES_120}, his face dark with grief and warning, his brows drawn together, a storm sky behind him. {ONE}. {NOHALO}.")
P('K16a', "{DARKW}. The same kind of lane in {TOWNH}, empty: doors hanging open, overturned baskets, dust blowing. {NOPEOPLE}. {NOBLOOD}. Wide view.")
P('K17a', "{DARKW}. Close view: an empty, cracked wooden kneading bowl and an empty basket lie on a cold hearth. {NOPEOPLE}.")
P('K18a', "{DARKW}. {FARMER}, thin and dusty, kneels in a dried-up field and lets the dust of dead ears of grain run through his fingers. {ONE}. Medium view.")
P('K47a', "A rich, overloaded table with roast, bread, fruit and wine in a fine house, round it four well-dressed people with bored, empty faces who look past one another. {FOUR}. {NOWRITE}. Medium view.", 'I')
P('K48a', "{DARKW}. A line of {EXILES}, with a heavy wooden and iron yoke across the shoulders of the men in front, goes bent through the dust before a rider in strange dark armour. Everyone is fully dressed. {NOBLOOD}. {NOWRITE}. Wide view.")
P('K49a', "One huge, dark eagle with spread claws stoops out of a black storm sky straight toward a small, still, lighted town in the hills. {NOPEOPLE}. Exactly one bird. Very wide view.")
P('K49b', "{DARKW}. Along a whole horizon the dust of a foreign army comes nearer, countless riders and spears, tiny under a red sky. {NOBLOOD}. {NOWRITE}. Very wide view.")
P('K52a', "{DARKW}. {TOWNH}, ringed by enemy camp fires and earth ramps; a part of its high wall has broken down in dust. {NOPEOPLE}. {NOBLOOD}. Very wide view by night.")
P('K62a', "{EMPTY}. A night sky with countless stars over a dark plain, and on the plain only three small, far-apart fires. Very wide view.")
P('K63a', "Close view: an old olive tree torn out of the earth by a storm lies on its side, its bare roots in the air. {NOPEOPLE}. Grey light.")
P('K64a', "{DARKW}. {EXILES}, a long, thin column of them, go away from a far, smoking hill town into a wide, foreign, flat land. {NOBLOOD}. Very wide view.")
P('K65a', "At the edge of a foreign city wall of dark brick an old Israelite man sits on his bundle and rubs his sore, bare foot; his grandson leans on him, asleep. {TWO}. {NOWRITE}: the wall is plain. Dusk. Medium view.")
P('K66a', "Night in a bare, foreign room: an Israelite mother sits upright on the floor against the wall, her sleeping child in her arms, and stares at the door, listening. Exactly two people. One small clay lamp. Medium view.")
P('K67a', "Close view of a haggard Israelite man of about forty at a small window opening, half his face in cold morning light, his eyes red from sleeplessness. {ONE}. {NOBLOOD}.")
P('K67b', "Night on {MOAB}: {MOSES_120}, stands alone with bowed head, a few low fires and the sleeping tents behind him; over the far hills of Canaan lies one thin line of light. {ONE}. {NOHALO}. Wide view.", 'I')

NOTES = [
 "Text: selected, connected passages of Deuteronomy 18-28, every verse whole, cut from the BSB by program (pipeline/author.py): 18:15-19; 20:1-4; 21:22-23; 22:1-4, 8; 24:10-15, 17-22; 25:13-16; 26:1-11, 16-19; 27:9-10; 28:1-6, 12-14, 15-19, 47-49, 52, 62-67.",
 "Left out: 18:1-14, 20-22 (the Levites' portion, forbidden practices, the false prophet), chapter 19 (cities of refuge, witnesses: the cities are told in Numbers 35), the other laws of war of chapter 20, chapter 21 up to verse 21, 22:5-7, 9-30, chapter 23, 24:1-9 and 16, 25:1-12 and 17-19, 26:12-15, 27:1-8 and 11-26, and the greater part of the curses of chapter 28 (20-46, 50-51, 53-61, 68). The famine of 28:53-57 is not told. The death penalty laws of these chapters are not told and are named here as left out.",
 "Speakers: MO Moses (all of it is his speech; the voice of season 3); N only the opening of 27:9; G the LORD (18:17-19); PE the people at Horeb (18:16); PR the priest (20:3-4); FA the one who brings the firstfruits (26:3-10).",
 "Paintings unit: no clips. Still ids: A = 18, B = 20, C = 21, D = 22, E = 24, F = 25, G = 26:1-11, H = 26:16-19, N = 27, J = 28:1-14, K = 28:15-67, then verse and letter. R ids are borrowed pictures ('reuse', fetched at assembly by pipeline/reuse.py). Tags: T from the text, I inferred.",
 "18:15-18 'a prophet like me': Acts 3:22 and 7:37 take the words up. The picture is one far figure without a face on a road; it names no one, as Deuteronomy does not.",
 "21:22-23 is told because Joshua, the Gospels and Galatians 3:13 come back to it: an empty tree and a grave before nightfall, no body.",
 "28 is a warning, not yet history: those pictures are painted dark and unreal. The foreign nation has no badge and no known costume. No dead, no wounds and no nakedness are shown (28:48 is spoken).",
]
finish(ID, "Blessing and Curse", "Deuteronomy 18-28, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Deuteronomy 18 to 28.", "The imagery is artistic interpretation."], q['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
m = {'A': 18, 'B': 20, 'C': 21, 'D': 22, 'E': 24, 'F': 25, 'G': 26, 'H': 26, 'N': 27, 'J': 28, 'K': 28}
have = {(m[s['id'][0]], int(s['id'][1:3])) for s in J['stills']} | {(x['ch'], x['v']) for x in _reuse}
print(len(_reuse), 'reused; no picture of its own:', [b['id'] for b in J['beats'] if (b['ref']['ch'], b['ref']['v'][0]) not in have], sum(len(s['text'].split()) for b in J['beats'] for s in b['segs']), 'words')
