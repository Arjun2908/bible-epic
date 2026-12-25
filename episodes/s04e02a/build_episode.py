#!/usr/bin/env python3
"""Builds episodes/s04e02a/episode.json and layout.json (Judges 1-3, selected). Run from the repo root. PAINTINGS unit: no clips."""
import sys, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e02a'; f = L('s04e01f'); d = L('s04e01d'); c = L('s04e01c'); b = L('s04e01b')
C = {'OTHNIEL': {**L('s04e01d')['characters']['OTHNIEL'], 'voice': ''}, 'OTHNIEL_OLD': {"name": "Othniel son of Kenaz, thirty years older", "ref": "refs/REF-OTHNIEL-OLD.jpg", "voice": "",
  "desc": "Othniel son of Kenaz at about sixty-five, a tall, still strong and upright Israelite man with sun-browned olive skin, an oval, calm, deeply lined face with a high forehead, a strong straight nose and deep-set dark-brown eyes, shoulder-length wavy iron-grey hair held by a narrow leather headband and a short, full grey beard, wearing a knee-length short-sleeved tunic of dark-red wool with a wide leather belt, a short grey-brown cloak, and leather sandals; no helmet and no armour"},
 'EHUD': {"name": "Ehud son of Gera", "ref": "refs/REF-EHUD.jpg", "voice": "am_eric",
  "desc": "Ehud son of Gera, a slim, wiry Israelite man of about thirty-five from the tribe of Benjamin, with olive-brown skin, a narrow, watchful face with a sharp chin, a slightly crooked nose and quick, light-brown eyes under thin black brows, close-cropped black hair and a short, thin black beard, wearing a knee-length tunic of dark olive-green wool with a rope belt, a long, wide, dark-brown wool cloak that covers him down to the calves, and leather sandals"},
 'EGLON': {"name": "Eglon king of Moab", "ref": "refs/REF-EGLON.jpg", "voice": "am_onyx -2",
  "desc": "Eglon king of Moab, a very heavy, obese man of about fifty with reddish-brown skin, a round, fleshy, proud face with small, clever dark eyes and a double chin, long, oiled black hair, a square-cut black beard and a plain gold band round his head, wearing an ankle-length, wide wrapped robe of purple-red wool with a fringed hem over a white tunic, and bronze arm rings"}}
B = {k: f['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'ISRM', 'HILLS', 'HILLBG', 'VILL', 'NOWRITE', 'EMPTY', 'GOODLAND', 'PEOPLEJ', 'SHEETBG'] if k in f['blocks']}
for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL', 'SHEETBG', 'CTOWN', 'CHARIOTS', 'CANAAN']: B.setdefault(k, d['blocks'][k])
B.update({
 "ANGELG": "the angel of the LORD, a very tall, grave, clean-shaven man without age with short dark hair, in a long, plain, softly shining white robe, his hands empty, without wings and without a halo",
 "ADONIB": "Adoni-bezek, a broad, cruel-faced Canaanite king of about sixty with olive skin, a long, forked grey beard, grey hair and a plain gold band round his head, in an ankle-length dark-green robe with a fringed hem",
 "ARAMK": "Cushan-rishathaim, king of Aram-naharaim, a tall, bony man of about fifty with pale olive skin, a long, tightly curled black beard and a high, cone-shaped felt cap with a plain gold band, in an ankle-length, fringed dark-blue robe",
 "ARAMY": "Aramean soldiers, men with curled black beards and pointed leather caps in knee-length blue and white wool tunics with bronze spears and tall wicker shields",
 "MOABM": "Moabite warriors, strong, bearded men with reddish-brown skin in knee-length wrapped kilts and tunics of dark red and brown wool, with bronze spears and round leather shields",
 "MSERV": "servants of the king of Moab, bearded men with reddish-brown skin in ankle-length brown and dark-red wool robes",
 "BAAL": "a small, crude bronze figure of a striding man with a tall cap and one raised arm, on a rough stone block",
 "ROOMU": "the king's cool upper room, a wide, bare room with whitewashed mud-brick walls, a floor of clay, a wooden lattice through which thin strips of sun fall, and one heavy wooden chair",
 "PALMS": "the oasis of palm trees by the ruins of Jericho in the hot, flat Jordan valley, bare brown mountains behind it",
 "FORD": "a shallow ford of the river Jordan, green water between reeds and tamarisks, stony banks",
 "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
})
VO = {"PE": "am_echo", "G": "bm_george -2", "AB": "bm_lewis -2", "AN": "am_michael -1", "EH": "am_eric", "EG": "am_onyx -2", "SV": "am_liam"}
sel = {1: [1, 2, 4, 5, 6, 7, 19, 21, 28, 34], 2: [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19], 3: [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]}
SP = {('JDG', 1, 1): 'PE', ('JDG', 1, 2): 'G', ('JDG', 1, 7): 'AB', ('JDG', 2, 1): 'AN', ('JDG', 2, 2): 'AN', ('JDG', 2, 3): 'AN', ('JDG', 3, 19): ['EH', 'EG'], ('JDG', 3, 20): 'EH', ('JDG', 3, 24): 'SV', ('JDG', 3, 28): 'EH'}
n = 0
for ch, vs in sel.items():
    runs = []
    for v in vs:
        if runs and runs[-1][-1] == v - 1: runs[-1].append(v)
        else: runs.append([v])
    n += beats([('JDG', ch, r[0], r[-1]) for r in runs], SP)
print('total', len(author._beats), n)
ORDER = {}
def P(i, prompt, tag='T'): ORDER.setdefault(f"bjdg{'ABC'.index(i[0]) + 1}_{int(i[1:3]):02d}", []).append(i); S(i, prompt, '', tag)

REF('REF-OTHNIEL-OLD', "Character reference sheet of the same man thirty years older, {OTHNIEL_OLD}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His whole head and his feet are in the picture. His hands are empty, his lips are closed. {SHEETBG}.", ['OTHNIEL'])
REF('REF-EHUD', "Character reference sheet of {EHUD}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His whole head and his feet are in the picture. His hands are empty, no weapon is seen, his lips are closed. {SHEETBG}.")
REF('REF-EGLON', "Character reference sheet of {EGLON}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His whole head and his feet are in the picture. His hands are empty, his lips are closed, he is dignified. {SHEETBG}.")

# ===== A: chapter 1
P('A01a', "Dusk on a green mountain slope: a long, silent crowd of {HEBREWS}, seen from behind, stands before a closed grave cave in a rock face, a great stone before its mouth. Wide view.")
P('A01b', "Leaders of Israel, five old bearded men in ankle-length brown and grey robes, stand on an open hilltop at first light with lifted faces and open, empty hands and ask. {GRAVE}. {NOHALO}. Medium view.")
P('A02a', "A wide land of hills and valleys at dawn, and over it a clear, golden-white light breaks out of the parting clouds. {FORMLESS}. {EMPTY}. Very wide view.")
P('A02b', "Men of Judah, a dense line of {ISRM}, rise from the grass at first light, take up their spears and look toward the hills. {GRAVE}. Medium-wide view.")
P('A04a', "{ISRM}, run up a stony slope toward a walled hill town, seen from behind, while on the ridge before it a dark crowd of enemy warriors breaks apart and scatters. {NOGORE}. Wide view.")
P('A05a', "{ADONIB}, stands in the gateway of his town with a bronze sword and looks for the first time in his life afraid, dust and noise before him. {ONE}. {NOGORE}. Medium view.")
P('A06a', "{ADONIB}, his gold band lost, flees stumbling through a rocky gorge and looks back over his shoulder; behind him, small, five {ISRM}, come running. {NOGORE}. Medium-wide view.")
P('A06b', "Close view: two big, old hands wholly wrapped in thick, clean linen bandages lie on the knees of a dark-green robe. {HANDS}: exactly two hands, no fingers are seen. {NOGORE}.")
P('A07a', "Painted as a dark memory: under a long royal table in lamplight crouch many ragged, bearded old men with bandaged hands and gather crusts of bread from the floor; above, only the hem of a dark-green robe and the table's edge are seen. {NOGORE}. Low view.")
P('A07b', "Close view of {ADONIB}, without his gold band, sitting on the ground, grey and broken, seeing at last what he has done. {ONE}. {NOGORE}. Dark stone wall behind.")
P('A19a', "{ISRM}, with families and flocks behind them, stand on the crest of green, terraced hills and take possession of the land. {HILLS}. Wide view.")
P('A19b', "On a wide, flat plain a long row of {CHARIOTS}, comes rolling toward us through the dust. Two men stand in each chariot. {NOGORE}. Low, wide view.")
P('A21a', "A strong walled city of pale stone on a narrow ridge between two deep valleys at evening; on its wall stand defiant, black-bearded men with folded arms, and below, at the foot of the hill, Israelite shepherds have pitched their tents. No domes, no arches. Wide view.")
P('A28a', "Black-bearded Canaanite workmen in dark-red and ochre kilts carry heavy stones and baskets of earth past a well-dressed Israelite overseer in a brown mantle, who counts them. {NOGORE}. Medium view.")
P('A34a', "Israelite families with bundles, children and goats climb wearily back up a steep, stony hill path and look back at a green, wide plain, where a line of spearmen bars the way. {GRAVE}. Medium-wide view.")

# ===== B: chapter 2
P('B01a', "{ANGELG}, walks alone up a dusty road out of the hot Jordan valley toward the hills in early light; two shepherds at the roadside have fallen to their knees. {THREE}. {NOHALO}. Wide view.")
P('B01b', "{ANGELG}, stands on a rock before {PEOPLEJ}, who have stopped as if struck, and speaks. {NOHALO}. Medium-wide view.")
P('B02a', "A Canaanite altar of squared stones stands untouched on a green hilltop under a dark tree, a thin smoke rising from it; before it an Israelite and a Canaanite in a red-striped robe clasp each other's forearms in a pact. {TWO}. Medium-wide view.")
P('B03a', "Close view: a man's bare foot stops just before a tangle of long, sharp thorns on a path, and beside it a cord snare lies half hidden in the grass. No blood. {NOWRITE}. Low view.", 'I')
P('B04a', "{PEOPLEJ}, weep aloud: men have torn their tunics at the neck, women hide their faces, an old man has thrown himself on the ground. {NOHALO}. Medium-wide view.")
P('B05a', "A simple altar of rough, unhewn field stones with a quiet fire on it at evening, round it a crowd of kneeling Israelites with bowed heads. {HILLBG}. Wide view.")
P('B07a', "Under an old oak three white-haired elders of Israel tell the young people round them of the great works of the LORD, one with both arms lifted high like a wall of water. Exactly three old men; {HEBREWS}, sit before them. Medium-wide view.")
P('B08a', "Night: an old man's still, folded hands lie on a rust-red wool cloak in the light of one small clay oil lamp; a plain staff leans at the bed. {HANDS}: exactly two hands. {NOWRITE}.")
P('B09a', "Early morning: a long procession of {HEBREWS}, seen from behind, carries a plain bier with a body wholly wrapped in linen up a green mountain slope toward a cave in the rock. Very wide view.")
P('B10a', "Autumn dusk: a hillside with many old, plain rock graves closed with round stones, dry leaves blowing over the grass. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('B10b', "Young Israelites, five laughing men and women of about twenty in bright wool clothes, walk past a big, upright, moss-grown memorial stone without looking at it. {NOWRITE}. Medium view.")
P('B11a', "Night on a hilltop: {HEBREWS}, bow down to the ground before {BAAL}, lit by a smoky fire. {NOHALO}. Medium-wide view.")
P('B12a', "Painted as a memory in soft golden light: a very long column of people walks between two high, dark blue-green walls of standing sea water toward the morning. Wide view.")
P('B12b', "At a stone altar under a green tree Canaanite women in striped shawls draw an Israelite man and his wife by the hand into the ring of people round {BAAL}. Medium view.")
P('B14a', "Raiders on camels and on foot with covered faces and spears drive away the cattle and carry off sacks of grain from a burning Israelite village at night. {NOGORE}. Wide view.")
P('B15a', "A beaten column of {ISRM}, comes home in rain with broken spears, holding one another up, past silent women at the roadside. {GRAVE}. {NOGORE}. Medium-wide view.")
P('B16a', "One single Israelite man, seen from behind, stands up out of a crowd of kneeling, frightened people and goes with a spear toward a red dawn. {NOHALO}. Wide view.")
P('B17a', "Israelites with garlands of leaves stream laughing past a lonely old judge with a grey beard, who stands at the roadside and stretches out his hands to hold them back; not one looks at him. {NOWRITE}. Medium view.")
P('B18a', "Close view of an Israelite woman with her child in the dark doorway of a poor hut, both looking up out of deep misery, tears on their faces, into the first ray of a warm light. {TWO}. {NOHALO}.")
P('B19a', "A judge's fresh grave of piled stones on a hillside with a spear planted beside it; in the background, already, {HEBREWS}, dance by firelight round a stone block with a small bronze figure. Wide view.")

# ===== C: chapter 3
P('C04a', "Close view: two hands hold a rolled-up leather scroll from which dust falls, found in the corner of a dark house. {HANDS}: exactly two hands. {NOWRITE}. The scroll is closed.", 'I')
P('C05a', "A market street in a hill town of Canaan: Israelite farmers in cream and brown tunics sit and trade side by side with {CANAAN}. No arches, no domes. {NOWRITE}. Medium-wide view.")
P('C06a', "A wedding: a bearded Israelite in a cream tunic and a grown Canaanite woman of about thirty in a red-striped dress and shawl stand hand in hand under a green tree, and behind them, on a stone block, stands a small bronze idol with flowers. Medium view.")
P('C07a', "A hilltop shrine: a tall, plain, carved wooden pole and {BAAL}; Israelite men and women bring baskets of their own grain and figs to it. {NOWRITE}. Medium view.")
P('C08a', "{ARAMK}, sits on a high-wheeled wooden wagon and looks coldly down on a line of kneeling Israelites who lay sacks of grain before him; {ARAMY}, stand guard. {GRAVE}. Medium-wide view.")
P('C09a', "A dense crowd of ragged {HEBREWS}, kneels in a stony field at night and cries to heaven with lifted arms. {NOHALO}. Wide view.")
P('C09b', "{OTHNIEL_OLD}, rises from his seat before a stone house, his face lifted, as one who has been called, and reaches for his spear at the wall. {ONE}. {NOHALO}. Medium view.")
P('C10a', "On a windy ridge {OTHNIEL_OLD}, stands before a host of {ISRM}, clear morning light on his face, his spear lifted. {NOHALO}. Medium-wide view.")
P('C10b', "{ARAMY}, seen from behind, flee over a stony plain and throw away their tall wicker shields; far behind them on the hill stands one long line of Israelite spearmen. {NOGORE}. Wide view.")
P('C10c', "{ARAMK}, without his cap, stands with bowed head and bound hands between two {ISRM}, before {OTHNIEL_OLD}. Exactly four people. {NOGORE}. Medium view.", 'I')
P('C11a', "Peace: {GOODLAND}, in evening light; in front an old farmer sleeps under his fig tree and two children feed a lamb. {THREE}. Wide view.")
P('C12a', "{EGLON}, sits upon a heavy wooden chair on the flat roof of a mud-brick palace and looks westward over the river Jordan toward the hills of Israel, one hand stretched out. {ONE}. Low, reddish light. Medium-wide view.")
P('C13a', "Three columns of warriors join on a plain beside the river: {MOABM}, in front, behind them men in yellow and men in black desert cloaks. {NOGORE}. Wide view.")
P('C13b', "{PALMS}; {MOABM}, plant their spears in the ground among the trees, and Israelites with bundles flee toward the hills. {NOGORE}. Wide view.")
P('C14a', "Israelite men and women with bent backs carry heavy sacks and jars in a long line up to the gate of a mud-brick palace among palm trees, watched by {MOABM}. {GRAVE}. Medium-wide view.")
P('C15a', "{EHUD}, on his knees among other praying Israelites, lifts his head: he alone looks up, alert and resolved. {NOHALO}. {HILLBG}. Medium-close view.")
P('C15b', "{EHUD}, walks at the head of six Israelite men who carry sacks, wool and jars as tribute on poles and shoulders down a dusty road toward palm trees. Exactly seven people. Medium-wide view.")
P('C16a', "Close view by lamplight: a man's left hand draws a short, straight, double-edged bronze sword, as long as a forearm, over a whetstone. {HANDS}. {NOWRITE}. Dark background.")
P('C16b', "{EHUD}, in a dark room, has thrown back his wide brown cloak and straps a short, straight sword in a plain leather sheath to the outside of his right thigh over his tunic. {ONE}. Lamplight. Medium view.")
P('C17a', "In a hall of mud brick {EGLON}, sits broad and satisfied on a heavy wooden chair, and before him {EHUD}, wrapped in his brown cloak, bows low; Israelite men lay sacks and jars on the floor. {MSERV}, stand at the wall. Medium-wide view.")
P('C18a', "{EHUD}, wrapped in his brown cloak, sends six Israelite carriers with empty hands away along a road and stays behind, alone. Exactly seven people. Palm trees. Medium-wide view.")
P('C19a', "At the roadside stand several old, crude, carved stone images, weathered and leaning; {EHUD}, wrapped in his brown cloak, has stopped beside them and looks back the way he came. {ONE}. {NOWRITE}. Medium view.")
P('C19b', "In the hall {EHUD}, wrapped in his cloak, stands before {EGLON}, bends forward and speaks low; the king lifts one heavy hand for silence, and behind them the last servants go out through the door. Medium view.")
P('C20a', "In {ROOMU}, {EGLON}, sits alone, and {EHUD}, wrapped in his brown cloak, comes slowly toward him. {TWO}. Medium-wide view.")
P('C20b', "In {ROOMU}, {EGLON}, has risen heavily from his chair, solemn and curious; {EHUD}, stands close before him, his right hand open, his left hand hidden under his cloak. {TWO}. Medium view.")
P('C21a', "Close view: a man's left hand reaches under a dark-brown cloak to a sword hilt at his right thigh. {HANDS}: exactly one hand. {NOGORE}. Dark, sharp side light.")
P('C21b', "Only shadows: on a whitewashed wall striped with sunlight fall the shadows of two men, one very broad, one slim, close together. No person is seen, no weapon. {NOGORE}.")
P('C22a', "In {ROOMU}, the heavy wooden chair stands empty, a plain gold head band lies on the clay floor in a strip of sunlight. {NOPEOPLE}. {NOGORE}.")
P('C23a', "{EHUD}, seen from the side, on a shaded wooden porch, draws two heavy wooden doors shut and turns the wooden lock, calm and quick. {ONE}. {NOGORE}. Medium view.")
P('C24a', "{MSERV}, exactly three of them, stand before two closed, heavy wooden doors and look at one another, embarrassed, one with a finger on his lips. {THREE}. Medium view.")
P('C25a', "The same three {MSERV}, sit and pace before the closed wooden doors, now worried; long evening shadows; one holds a big wooden key. {THREE}. Medium view.")
P('C25b', "Seen from inside a dark room: the doors have been thrown open, and in the bright doorway {MSERV}, exactly three, stand frozen with horror and look down at the floor below the picture. {THREE}. {NOGORE}.")
P('C26a', "{EHUD}, his cloak flying, runs in the evening light past old, leaning, crudely carved stones up toward wooded hills. {ONE}. Wide view.")
P('C27a', "On a high, wooded hilltop at red dawn {EHUD}, blows a long, curved ram's horn with all his strength. {ONE}. Medium view.")
P('C27b', "From all sides {ISRM}, come running down out of the forests and villages of the hill country, streaming together into one valley. Wide view.")
P('C28a', "{EHUD}, strides ahead down a hillside, turned back to his men, and waves them on with his left arm; a host of {ISRM}, follows. Medium-wide view.")
P('C28b', "{FORD}: a wall of {ISRM}, stands knee-deep in the water, shoulder to shoulder, spears lowered, and bars the way. {GRAVE}. {NOGORE}. Wide view.")
P('C29a', "{FORD}, at evening after a battle: round leather shields and bronze spears drift and lie among the reeds, no living soul on the bank. {NOPEOPLE}. {NOGORE}. Wide view.")
P('C30a', "{MOABM}, lay down their spears in a heap before {EHUD}, and bow their heads. {ISRM}, stand behind him. {NOGORE}. Medium-wide view.")
P('C30b', "Many years of peace: an old grandfather, a grown son and small grandchildren gather olives together on a terrace, a whole green, quiet land behind them. {FOUR}. {HILLS}. Wide view.")
P('C31a', "A sun-darkened, broad-shouldered Israelite ploughman of about forty with a wild black beard, in a short brown wool tunic, stands alone in a half-ploughed field before two oxen, a long, pointed wooden oxgoad in both hands, and faces the horizon. {ONE}. Low view, medium-wide.")
P('C31b', "On a flat, wide field a host of warriors with short tunics, round shields and headbands of upright reeds turns to flee toward the sea, before one single, small, distant man with a long wooden pole. {NOGORE}. Very wide view.")

NOTES = [
 "PAINTINGS unit. Text: selected whole verses of Judges 1-3, one beat per verse, cut from the BSB by program: " + '; '.join(f"{k}:{','.join(map(str, v))}" for k, v in sel.items()) + ".",
 "Left out: 1:3, 8-18, 20 (Simeon, Jerusalem, Hebron, Debir; the story of Othniel and Acsah is told in s04e01d), 1:22-27, 29-33, 35-36 (Bethel and the lists of what each tribe did not drive out; 1:28 and 1:34 stand for them), 2:6, 13, 20-23, 3:1-3 (the nations that were left).",
 "Speakers: N narrator, PE Israel (1:1), G the LORD (1:2), AB Adoni-bezek (1:7), AN the angel of the LORD (2:1-3, the voice of Numbers 22), EH Ehud, EG Eglon, SV the servants (3:24).",
 "Violence is spoken as written and not shown: 1:6 is a pair of bandaged hands, 3:21-22 a hand at a hilt, two shadows and an empty chair, 3:29 an empty ford, 3:31 a man with a goad and a host that flees.",
 "New sheets: OTHNIEL_OLD (derived from REF-OTHNIEL of s04e01d: about thirty years after the capture of Debir), EHUD, EGLON. Eglon is painted as the text describes him (3:17), with dignity.",
 "T: left hand, right thigh, sword of a cubit, cloak, locked doors, idols near Gilgal, ram's horn, fords, oxgoad. I: the looks of all persons, the angel without wings, the capture of Cushan-rishathaim (3:10 says only that he was delivered into Othniel's hand), the scroll in the dust (3:4), the thorns and the snare (2:3).",
 "Still ids: A-C = chapters 1-3, then verse and letter; layout.json is written by the build script.",
]
style = f['style'].replace('in the time of Joshua', 'in the time of the judges')
finish(ID, "They Did Not Know the LORD", "Judges 1-3, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Judges 1 to 3.", "The imagery is artistic interpretation."], style, takes=2)
have = {x['id'] for x in author._beats}; assert set(ORDER) <= have, set(ORDER) - have; print('beats without a picture:', sorted(have - set(ORDER)))
json.dump({"letters": {}, "beat_of": {**{i: k for k, o in ORDER.items() for i in o}, 'C21a': 'bjdg3_16'}, "skip": ['C16b'],      # C21a came out as the sword strapped to the right thigh: it belongs to 3:16
  "again": {'bjdg2_14': ['C13b'], 'bjdg2_17': ['B12b', 'C07a'], 'bjdg2_18': ['B16a'], 'bjdg2_19': ['B11a'], 'bjdg3_08': ['B18a'], 'bjdg3_12': ['C07a'], 'bjdg3_22': ['C21b']}, "cues": {"tension": ["C19b", "C22a"], "swell": ["C27a", "C28a"], "strike": None, "resolve": "C30b"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
