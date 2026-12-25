#!/usr/bin/env python3
"""Builds episodes/s03e05g/episode.json (Numbers 32-36, a paintings unit: no clips are made; a few pictures of the exodus are borrowed from banked units with their clips). Run from the repo root."""
import sys, json, re; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's03e05g'; d = L('s03e05d'); K = json.load(open(f'episodes/{ID}/cast.json'))
C = {'MOSES_120': K['MOSES_120'], 'JOSHUA_70': K['JOSHUA_70'], 'ELEAZAR_H': d['characters']['ELEAZAR_H'], 'AARON': d['characters']['AARON'], 'TABT': d['characters']['TABT'],
     'MOSES': d['characters']['MOSES'], 'JOSHUA': L('s03e05c')['characters']['JOSHUA']}
B = {k: d['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'HEBREWS', 'LEADERS', 'LEV', 'MEN']}
B.update({
 "ZDAUGHTERS": K['blocks']['ZDAUGHTERS'],
 "MOAB": "the plains of Moab, a wide, flat, green-and-tan river plain beside the Jordan, with a line of dark-green trees along the river and a long wall of bare, purple-brown mountains beyond it",
 "CAMPM": "the great camp of the Israelites: a great many low tents of plain cream, brown and grey wool cloth, in orderly rows on a wide green-and-tan plain beside a river; no walls, no buildings",
 "CAMPBG": "Behind there are only a few low cream and brown cloth tents, far off and out of focus, and pale sky",
 "HERDMEN": "herdsmen of Reuben and Gad, broad, sun-browned Israelite men between thirty and fifty with thick dark beards, in knee-length tunics of brown and rust-red wool with sheepskin vests and long plain wooden herding sticks",
 "GILEAD": "the high land of Gilead: rolling green hills with deep grass, oak woods and clear streams under a wide sky",
 "FIGHTERS": "Israelite fighting men in knee-length wool tunics with round leather-covered wooden shields and plain wooden spears with short bronze points; no helmets, no armour",
 "TOWN": "a small Canaanite hill town of rough grey stone with a thick, plain, flat-topped wall, one square gateway under a straight wooden beam and low flat-roofed houses; no arches, no domes, no battlements",
 "RUNNER": "a lean, bearded young Israelite man in a torn, dusty, knee-length grey tunic",
 "AVENGER": "a broad, black-bearded man in a dark-red tunic with a short bronze sword in his belt",
 "TOWNELD": "town elders, grey- and white-bearded Israelite men in long brown, ochre and grey robes",
 "GRAVE": "Every face is grave, the lips closed; nobody smiles",
})
VO = {"MO": "bm_daniel -1", "G": "bm_george -2", "TR": "am_michael", "GH": "bm_lewis -1"}
n = 0
def b(ch, x, y, sp=None):
    global n
    n += beats([('NUM', ch, x, y)], {('NUM', ch, v): sp for v in range(x, y + 1)} if sp else {})
def say(ch, x, y, who):      # verses in the middle of a speech whose opening quotation mark stands in an earlier verse
    global n
    for v in range(x, y + 1):
        t = bsb.verse('NUM', ch, v).replace('“', '').replace('”', '').strip(); n += len(t.split())
        author._beats.append({"id": f"bnum{ch}_{v:02d}", "ref": {"book": 'NUM', "ch": ch, "v": [v, v]}, "segs": [{"sp": who, "text": t}]})
b(32, 1, 1); b(32, 5, 5, 'TR'); b(32, 6, 7, 'MO'); say(32, 13, 13, 'MO'); b(32, 16, 18, 'TR'); b(32, 20, 23, 'MO'); b(32, 25, 25, 'TR'); say(32, 27, 27, 'TR'); b(32, 33, 33)
b(33, 1, 4); b(33, 8, 9); b(33, 38, 39); b(33, 48, 48); b(33, 50, 53, 'G'); say(33, 55, 56, 'G')
b(34, 1, 2, 'G'); say(34, 6, 6, 'G'); say(34, 12, 12, 'G'); b(34, 13, 13, 'MO')
b(35, 9, 12, 'G'); say(35, 15, 15, 'G'); say(35, 22, 25, 'G'); say(35, 33, 34, 'G')
b(36, 1, 2, 'GH'); b(36, 5, 6, 'MO'); b(36, 10, 13)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
_reuse = []
def R(ch, v, unit, still):      # a banked picture (and its clip) of another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if r['id'].startswith(f"R{ch}{v:02d}")); _reuse.append({"id": f"R{ch}{v:02d}{'abcd'[k]}", "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": 'T', "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})

REF('REF-MOSES-120', "Character reference sheet of " + C['MOSES_120']['desc'] + ": full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. Forty years have passed: his hair and beard are now completely snow-white and his face has many deep wrinkles, but his eyes are clear and his back is straight. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", ['MOSES'])
REF('REF-JOSHUA-SEVENTY', "Character reference sheet of " + C['JOSHUA_70']['desc'] + ": full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. Forty years have passed: he is now an old soldier of seventy, his hair and beard are iron-grey, his face has deep lines round the eyes and mouth. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", ['JOSHUA'])

# ===== A: 32 Reuben and Gad
P('A01a', "{HERDMEN}, stand on a grassy ridge, seen half from behind, and look out with shining desire over {GILEAD}. Exactly five men. Wide view.")
P('A01b', "An immense herd of brown and black cattle with long horns, and behind it flocks of cream sheep, streams through deep green grass toward us, driven by {HERDMEN}. Wide view.")
P('A05a', "{HERDMEN}, stand before {MOSES_120}, and {ELEAZAR_H}, on the right; the foremost, a big man with a rust-red tunic, speaks and points back with his thumb to the green hills behind him. Exactly six people. {CAMPBG}. Medium-wide view.")
P('A05b', "Close view of a big, sun-browned herdsman with a thick dark beard and a sheepskin vest, speaking, his palm open, asking for something and not quite sure of himself. {ONE}. {CAMPBG}.")
P('A06a', "Close view of {MOSES_120}, his white brows drawn together, his eyes flashing with indignation. {ONE}. {CAMPBG}. {NOHALO}.")
P('A07a', "Seen from behind, a dense crowd of {HEBREWS}, stands on the bank of the broad, brown river Jordan and looks across at the purple-brown mountains on the other side; some turn their heads back, full of doubt. Wide view.")
P('A13a', "A long, thin line of weary {HEBREWS}, trudges through a boundless, burning, tan desert of gravel and rock; an old man leans on a stick, a woman carries a child. Hard midday light. Very wide view.")
P('A13b', "Many simple, low graves of heaped stones lie scattered in an empty desert plain at evening, and beside the nearest a young man in a brown tunic stands with bowed head. {ONE}. Very wide view.", 'I')
P('A16a', "{HERDMEN}, have come close to {MOSES_120}, and speak to him eagerly with open hands; he listens with folded arms. Exactly five people. {CAMPBG}. Medium view.")
P('A16b', "Painted as a picture of what is to come, in soft light: men build a sheepfold of rough grey field stones on a green hill, and white sheep already stand inside it. Medium-wide view.", 'I')
P('A17a', "The same herdsmen of Reuben and Gad, broad men with thick dark beards, have taken up round leather-covered wooden shields and wooden spears with short bronze points and march in front, ahead of a great column of {MEN}. Medium-wide view.")
P('A17b', "In the gateway of {TOWN}, women with small children on their arms and at their hands wave farewell to someone outside the picture. Medium view.")
P('A18a', "Close view of the big herdsman with the thick dark beard and the sheepskin vest, his right hand laid on his breast in a solemn promise. {ONE}. {CAMPBG}.")
P('A20a', "{MOSES_120}, on the left, lifts one finger and speaks earnestly to {HERDMEN}, who stand on the right and listen. Exactly five people. {CAMPBG}. Medium view.")
P('A21a', "Painted as a picture of what is to come: {FIGHTERS}, in great numbers wade through a shallow ford of a broad brown river, their shields on their backs, toward steep mountains on the other bank. Seen from the side. Wide view.")
P('A22a', "Painted as a picture of what is to come: a bearded fighting man comes home, lays his shield on the ground and kneels to embrace his little son before a stone house on a green hill, while his wife hurries toward them. Three people. Medium view.", 'I')
P('A22b', "Evening over a quiet stone house on a green hill of {GILEAD}; sheep come home into the fold, smoke rises straight from the roof, a shepherd leans on his stick. {ONE}. Wide view.", 'I')
P('A23a', "Close view of {MOSES_120}, looking us straight in the eyes with great seriousness, half of his face in shadow. {ONE}. Dark tent cloth behind him. {NOHALO}.")
P('A25a', "{HERDMEN}, bow deeply before {MOSES_120}, their hands on their breasts. Exactly four people. {CAMPBG}. Medium-wide view.")
P('A27a', "Close view of rough hands that tie a leather strap round the wooden handle of a round leather-covered shield; beside it on the ground lies a spear with a short bronze point. {HANDS}: exactly two hands.")
P('A27b', "{FIGHTERS}, stand in one long row, shield beside shield, their faces turned to the river, in low morning light. Seen from the side. Medium-wide view.")
P('A33a', "{MOSES_120}, stands on a high rock with {JOSHUA_70}, and {ELEAZAR_H}, and stretches out his hand over {GILEAD}, giving the land to the men of Reuben, Gad and Manasseh, who stand below and look. Wide view.")
P('A33b', "Men, women and children of the {HEBREWS}, carry baskets, beams and jars through the gateway into {TOWN}, and on the wall men repair the stones. Wide view.")

# ===== B: 33 the stages of the journey
P('B01a', "Seen from high above, an endless column of people, tents on donkeys, flocks and carts winds like a dark thread through a huge desert of red mountains and yellow plains. Very wide view from the air.")
P('B01b', "Close view of worn, dusty sandals and bare feet of many people walking over stony ground, with the hems of wool clothes and the hooves of a donkey. No faces. Low view.")
P('B02a', "In his tent {MOSES_120}, sits on a mat and writes with a reed pen on a sheet of pale leather that lies on a low board on his knees; the sheet is seen only from behind and at a sharp angle. {ONE}. Daylight from the open side of the tent. {NOWRITE}. Medium view.")
P('B02b', "Close view of the old, wrinkled hand of {MOSES_120}, holding a thin reed pen over a small clay pot of black ink. {HANDS}: exactly one hand. {NOWRITE}.")
R(33, 3, 's03e02a', 'L37a'); R(33, 3, 's03e02a', 'L51a')
P('B04a', "Grey dawn in Egypt: clean-shaven Egyptian men in white linen tunics carry a small body wrapped in linen on a bier through a street of mud-brick houses, and women with loosened black hair weep with their hands on their heads. No face of the dead is seen. {NOWRITE}. Medium-wide view.")
P('B04b', "In a dark Egyptian temple room of plain sandstone the statue of a falcon-headed god lies fallen and broken in two on the floor in one shaft of daylight. {NOPEOPLE}. {NOWRITE}. Medium view.", 'I')
R(33, 8, 's03e02b', 'M22a'); R(33, 8, 's03e02c', 'P23a'); R(33, 9, 's03e02c', 'P27a'); R(33, 9, 's03e02c', 'P27b')
P('B38a', "Seen from behind and below, three men climb a steep, bare, red mountain path, one behind the other: first an old man with white hair in a long pale robe, who leans on a stick, then two men who follow him. All backs to us. {THREE}. Very wide view.")
P('B38b', "On the bare top of a red mountain at evening lies {AARON}, on a mantle spread over the rock, his eyes closed, in peace; {MOSES}, kneels beside him and holds his hand. {TWO}. {NOHALO}. Medium view.")
P('B39a', "A lonely, bare, red mountain in the last evening light; far below at its foot the countless small tents of Israel lie in shadow. {EMPTY}. Very wide view.")
P('B48a', "{CAMPM}, seen from a mountain ridge in the evening; beyond the river, in the blue distance, a small walled town among palm trees at the foot of bare mountains. Very wide view.")
P('B50a', "{MOSES_120}, stands alone on the river plain before dawn and listens with bowed head; a soft, white-golden brightness fills the sky above the dark mountains. {ONE}. {FORMLESS}. {NOHALO}. No sun disc. Wide view.")
P('B51a', "{MOSES_120}, seen from behind, stands before a great crowd of {HEBREWS}, men, women and children, who sit on the grass and listen. {MOAB}. Wide view.")
P('B52a', "Israelite men topple a crude standing image of grey stone from a hilltop with ropes; round it lie broken small clay idols. {NOWRITE}. Exactly four men. Medium-wide view.")
P('B52b', "Close view: broken clay idols, no longer than a finger, like shards of old pottery, lie among thistles on a cracked stone platform. {NOPEOPLE}.")
P('B53a', "A family of the {HEBREWS}, a father, a mother and two children, stands before its own new stone house on a terraced hill with vines, figs and barley, in soft morning light. Exactly four people. Medium-wide view.")
P('B55a', "Close view: a man's bare forearm is caught in long, grey thorns of a bramble bush, and he tries to free it. {HANDS}: exactly one hand. No blood.")
P('B55b', "At dusk a farmer stands before his trampled barley field, his fists on his hips, and far off a troop of raiders drives his two oxen away over a ridge. Wide view.", 'I')
P('B56a', "Close view of {MOSES_120}, speaking a grave warning, deep sorrow in his clear eyes. {ONE}. A stormy evening sky behind him. {NOHALO}.")

# ===== C: 34 the borders
P('C01a', "{MOSES_120}, seen from behind, sits on a mountain ridge and looks far out over a land of brown hills, green valleys and a silver river. {ONE}. {NOHALO}. Very wide view.")
P('C02a', "The land of Canaan seen from a great height, from the south: on the left the long, straight coast of a blue sea, in the middle brown and green hills, on the right a deep valley with a river and a long, still, pale-blue salt lake, far in the north one white snow mountain. {EMPTY}. {NOWRITE}. Very wide view from the air.")
P('C06a', "Long, slow, blue-green waves run onto an endless, empty beach of yellow sand under a high sky. {EMPTY}. Very wide view.")
P('C12a', "The river Jordan winds through a deep, green gorge down to the still, pale, salt-white shore of a heavy, blue-grey lake between bare mountains. {EMPTY}. Very wide view.")
P('C13a', "{ELEAZAR_H}, on the right holds out a plain clay jar, and {JOSHUA_70}, on the left puts his hand into it to draw a lot; behind them stand {LEADERS}, and watch. Medium view.", 'I')
P('C13b', "Close view: a hand draws one small, flat, blank pebble out of a plain clay jar. {HANDS}: exactly one hand. {NOWRITE}.", 'I')

# ===== D: 35 cities of refuge
P('D09a', "In the tent {MOSES_120}, kneels on the ground, his hands on his knees, and listens; a soft, pale brightness comes through the open side of the tent. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('D10a', "Seen from the side: {MOSES_120}, stands and speaks with raised hand to {LEADERS}, who listen to him; on the river plain behind them the camp. Medium-wide view.")
P('D11a', "Six small walled hill towns of grey stone, each on its own hill, three on this side and three on the far side of a deep river valley, in clear morning light. {EMPTY}. Very wide view from the air.")
P('D11b', "{RUNNER}, runs for his life along a white road up a hill toward {TOWN}, whose gate stands open. Seen from the side. {ONE}. Wide view.")
P('D12a', "{AVENGER}, runs after someone along a road between stone walls, his face hard with pain and anger, his fists clenched, the sword still in his belt. {ONE}. Medium view.")
P('D12b', "In the gateway of {TOWN}, {TOWNELD}, have stepped between {RUNNER}, who has fallen on his knees behind them, and {AVENGER}, whom they hold back with open hands. Medium-wide view.")
P('D15a', "Before the open gate of {TOWN}, an elder holds out both hands to a dark-skinned foreigner with a striped cloak and a travel bundle, who looks at him with frightened, tired eyes. {TWO}: two men. Medium view.")
P('D15b', "Inside the town the same dark-skinned foreigner with a striped cloak sits at a low table among an Israelite family; the mother gives him bread, the children look at him curiously. {CAMPBG}. Medium view.".replace("{CAMPBG}", "A plain mud-brick room"), 'I')
P('D22a', "Two young Israelite men carry a long beam on a narrow path; one stumbles, and his shoulder strikes a third man who stands at the edge of a slope and loses his balance. {THREE}: three men. Medium view.")
P('D23a', "On top of a half-built wall a mason in a brown tunic pushes a heavy building stone over the edge without looking, his head turned back to someone behind him; the stone tips. Seen from below. {ONE}. No one stands below. Medium view.")
P('D23b', "Close view of the mason, who looks down from the wall, his eyes wide with horror, both hands before his mouth. {ONE}. Pale sky behind him.")
P('D24a', "In an open square before the gate the whole assembly sits in a half circle: {TOWNELD}; before them on the left stands {RUNNER}, on the right {AVENGER}, and between them an old judge listens with his chin on his hand. Wide view.")
P('D25a', "The old judge with a long white beard lays his hand on the shoulder of {RUNNER}, who weeps with relief; {AVENGER}, turns away in the background, his hand over his eyes. {THREE}: three men. {NOHALO}. Medium view.")
P('D25b', "Seen from the wall of the town: {RUNNER}, now in a clean brown tunic, sits on the wall in the evening and looks over the hills toward his far-off home. {ONE}. Wide view.", 'I')
P('D25c', "In a dim room an old high priest with a white beard, in a plain white linen tunic, lies on his death bed, a white turban with one small gold plate beside him, and two priests in white linen kneel at his side. {THREE}: three men. {NOHALO}. Medium view.", 'I')
P('D33a', "Dark, red-brown earth, seen close, on which one short bronze sword lies among dead grass, under a heavy, dark sky. {NOPEOPLE}. No blood. Low view.")
P('D33b', "A bent old mother in a black shawl kneels alone at a fresh grave of heaped stones on a bare hill at dusk, her hand on the stones. {ONE}. Wide view.", 'I')
P('D34a', "At night {TABT}, stands in the middle of the great dark camp on the plain, and over it a tall column of soft golden fire and cloud gives light to all the tents. {NOPEOPLE}. {FORMLESS}. Very wide view.")
P('D34b', "The first morning light over a peaceful green valley with a stream, vineyards and barley fields between brown hills. {EMPTY}. Very wide view.")

# ===== E: 36 the daughters of Zelophehad
P('E01a', "Four grey-bearded family heads of the tribe of Manasseh in long brown, ochre and dark-green robes stand before {MOSES_120}, who sits on a stone in front of his tent; the oldest speaks with a respectful, lifted hand. Exactly five men. {CAMPBG}. Medium-wide view.")
P('E01b', "Close view of the oldest of the family heads, a man with a long grey beard and a brown robe, speaking with care, one finger on his open palm. {ONE}. {CAMPBG}.")
P('E02a', "{ZDAUGHTERS}, stand side by side in one row at a little distance and listen anxiously. Exactly five women, no one else. {CAMPBG}. Medium view.")
P('E02b', "Close view of the faces of three of the sisters, in ochre-yellow, moss-green and cream head scarves, side by side, tense and hopeful. {THREE}: three women. {CAMPBG}.")
P('E05a', "Close view of {MOSES_120}, nodding, thoughtful and kind, his hand on his long white beard. {ONE}. {CAMPBG}. {NOHALO}.")
P('E06a', "{MOSES_120}, on the left, speaks kindly with an open hand to {ZDAUGHTERS}, who stand on the right and look at him. Exactly six people. {CAMPBG}. Medium-wide view.")
P('E06b', "Two of the sisters, in wine-red and grey-blue dresses, look at one another and take each other's hands with relief. {TWO}: two women. {CAMPBG}. Medium view.")
P('E11a', "A wedding evening in the camp: a sister in a wine-red dress and a bearded young man in a cream tunic hold hands under the open sky, round them women clap and a man plays a small wooden lyre by the light of a camp fire. Medium view.")
P('E11b', "Close view of the joined hands of a bride with a wine-red sleeve and a bridegroom with a cream wool sleeve. {HANDS}: exactly two hands.")
P('E12a', "Painted as a picture of what is to come: two of the sisters, one in an ochre-yellow dress, one in a moss-green dress, harvest grapes in a sunny terraced vineyard on a green hill, a small child between them. {THREE}: two women and one child. Medium view.", 'I')
P('E12b', "Close view: a woman's hand lets dark, rich earth run through the fingers over a sunny field. {HANDS}: exactly one hand.", 'I')
P('E13a', "{MOSES_120}, stands at sunset on the river plain, his staff in his hand, and looks across the Jordan to the mountains of Canaan. Seen from behind. {ONE}. {MOAB}. {NOHALO}. Very wide view.")
P('E13b', "Close view of {MOSES_120}, in the last evening light, looking into the distance, at peace, his white hair stirred by the wind. {ONE}. {NOHALO}. Dusky mountains behind him, out of focus.")

NOTES = [
 "Text: Numbers 32:1, 5-7, 13, 16-18, 20-23, 25, 27, 33; 33:1-4, 8-9, 38-39, 48, 50-53, 55-56; 34:1-2, 6, 12-13; 35:9-12, 15, 22-25, 33-34; 36:1-2, 5-6, 10-13, whole verses.",
 "Left out: the names of places (32:2-4, 34-42; 33:5-7, 10-37, 40-47, 49; 34:3-5, 7-11, 14-29), the rest of the negotiation (32:8-12, 14-15, 19, 24, 26, 28-32), the division by lot 33:54, the cities of the Levites 35:1-8, 13-14, the law on murder 35:16-21, 26-32 and 36:3-4, 7-9.",
 "A paintings unit (tier 2): no clips are made. Six pictures of the exodus are borrowed from s03e02a, b and c with their clips (list reuse); lay the shots with pipeline/layreuse.sh.",
 "Speakers: N narrator; MO Moses; G the LORD; TR the men of Reuben and Gad; GH the family heads of Gilead.",
 "Still ids: A = chapter 32, B 33, C 34, D 35, E 36, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Moses is 120 in this year (Deuteronomy 34:7; Numbers 33:38 dates Aaron's death in the fortieth year): sheet REF-MOSES-120. Joshua's age is not given (I: about seventy). Aaron's death (told in chapter 20) is shown as a memory with the sheets of that unit.",
 "33:4 the dead are covered shapes; 'judgment against their gods' is one fallen statue (I). 33:52 follows the command as written; no people are shown being driven out or harmed. 35: no dead and no blow are shown; the accident ends before anyone is hit.",
 "34: the land is painted as one view from the south; the course of the border is not marked, because several of its places are disputed.",
 "God is only a formless brightness.",
]
finish(ID, "On the Plains of Moab", "Numbers 32-36, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Numbers 32-36.", "The imagery is artistic interpretation."], d['style'], takes=2)
E2 = json.load(open(f'episodes/{ID}/episode.json')); E2['reuse'] = _reuse
for s in E2['stills']:
    if s['tag'] != 'REF' and ('{EMPTY}' in s['prompt'] or '{NOPEOPLE}' in s['prompt']): s['takes'] = 1
json.dump(E2, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
