#!/usr/bin/env python3
"""Builds episodes/s04e03c/episode.json (Judges 19-20, condensed). Run from the repo root. Paintings unit: no clips. Violence is implied, never shown (unit note)."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's04e03c'; w = L('s04e02e')
C = {
 'LEVITE': {"name": "the Levite", "ref": "refs/REF-LEVITE-EPHRAIM.jpg", "voice": "bm_daniel",
  "desc": "the Levite from Ephraim, an Israelite man of about fifty, broad, heavy and round-shouldered, with sallow olive skin, a square, fleshy, closed face with a low brow, a flat, broad nose, a heavy double chin and small, cool, grey-brown eyes, short-cropped, receding, pepper-and-salt hair and a short, square, bristly grey beard, wearing an ankle-length long-sleeved tunic of dark-brown wool with a wide black leather belt and a mantle of plain mustard-brown wool over his left shoulder"},
 'CONCUBINE': {"name": "the woman from Bethlehem", "ref": "refs/REF-LEVITES-CONCUBINE.jpg", "voice": "",
  "desc": "the woman from Bethlehem, an Israelite woman of about thirty with warm olive-brown skin, an oval, quiet, sad face with a small, straight nose and large dark-brown eyes, long black hair in one thick braid under a plain dark-red linen head scarf, wearing an ankle-length long-sleeved, high-necked dress of dull ochre-yellow wool with a dark-red woven belt"}}
B = {k: w['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'ISRM', 'HILLS', 'HILLBG', 'VILL', 'NOWRITE', 'EMPTY', 'PEOPLEJ', 'NOGORE', 'FORMLESS']}
B.update({
 "SHEETBG": "The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other people anywhere",
 "SERVY": "his servant, a beardless Israelite boy of about seventeen with curly black hair in a knee-length brown tunic",
 "FATHERB": "her father, a stout, friendly Israelite man of about sixty-five with a round, ruddy face, a bald head and a short, white, curly beard, in an ankle-length tunic of olive-green wool",
 "OLDE": "an old field worker of about seventy-five, small and bent, with deep-brown, wrinkled skin, a long, thin white beard and a rough grey-brown knee-length tunic, a hoe over his shoulder",
 "OLDM": "the old man of the house, small and bent, about seventy-five, with deep-brown, wrinkled skin, a long, thin white beard and a rough grey-brown knee-length tunic",
 "DONK": "two grey-brown donkeys with plain wool blankets",
 "GIBEAH": "Gibeah, a small, walled hill town of low, flat-roofed houses of rough fieldstone and mud plaster on a bare ridge; no arches, no domes, no columns",
 "SQUAREG": "the empty, unpaved town square of Gibeah between low, flat-roofed fieldstone houses with closed doors",
 "ROOMO": "a low, plain room with fieldstone walls, mats on the floor and one small clay oil lamp; no windows, no pictures",
 "DOORG": "a heavy, plain plank door in a wall of rough fieldstone",
 "BENJ": "Benjamite fighting men, lean, bearded Israelite men with curly dark hair in knee-length tunics of dark-green and dark-red wool with leather belts, with bronze swords, slings and small round hide shields; no helmets, no armour",
 "ASSEMB": "on the wide, stony top of a hill among scattered oaks",
 "ALTARJ": "a large, low altar of rough, unhewn field stones with a quiet fire and thin smoke on it",
 "CURT": "a high curtain of blue, purple and dark-red woven cloth between plain wooden boards",
 "RIMMON": "the rock of Rimmon, one huge, steep, bare, pale limestone crag full of caves above a dry, lonely wilderness",
})
VO = {"LE": "bm_daniel", "FA": "am_michael", "SV": "am_puck", "OM": "bm_lewis -2", "MOB": "am_onyx -2", "PE": "am_echo", "ME": "am_eric", "G": "bm_george -2", "BE": "am_fenrir -1", "IS": "am_liam"}
V = lambda c, v, s: (('JDG', c, v), s)
SP = dict([V(19, 8, 'FA'), V(19, 9, 'FA'), V(19, 11, 'SV'), V(19, 12, 'LE'), V(19, 17, 'OM'), V(19, 18, 'LE'), V(19, 19, 'LE'), V(19, 20, 'OM'), V(19, 22, 'MOB'), V(19, 23, 'OM'), V(19, 24, 'OM'), V(19, 28, 'LE'), V(19, 30, 'PE'),
  V(20, 3, 'IS'), V(20, 4, 'LE'), V(20, 5, 'LE'), V(20, 6, 'LE'), V(20, 7, 'LE'), V(20, 8, 'PE'), V(20, 12, 'ME'), V(20, 13, 'ME'), V(20, 18, ['IS', 'G']), V(20, 23, ['IS', 'G']), V(20, 28, ['IS', 'G']), V(20, 32, ['BE', 'IS'])])
beats([('JDG', 19, 1, 4), ('JDG', 19, 8, 12), ('JDG', 19, 14, 30), ('JDG', 20, 1, 8), ('JDG', 20, 12, 14), ('JDG', 20, 16, 18), ('JDG', 20, 21, 23), ('JDG', 20, 25, 29), ('JDG', 20, 31, 34), ('JDG', 20, 40, 42), ('JDG', 20, 46, 48)], SP)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

REF('REF-LEVITE-EPHRAIM', "Character reference sheet of {LEVITE}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")
REF('REF-LEVITES-CONCUBINE', "Character reference sheet of {CONCUBINE}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: 19:1-12 Bethlehem and the road
P('A01a', "{EMPTY}. {HILLS}, with one single, lonely fieldstone house on a far ridge in late, dull light. Very wide view.")
P('A01b', "{LEVITE}, and {CONCUBINE}, walk one behind the other along a stony path before a lonely fieldstone house, a wide space between them, neither looking at the other. {TWO}. {GRAVE}. Wide view.")
P('A02a', "{CONCUBINE}, seen from the side, walks alone with a small bundle along a road toward {VILL}, on a hill among barley fields; her father's house. {ONE}. Early light. Wide view.")
P('A03a', "{LEVITE}, strides along a hill road, seen from the side, going from right to left, and behind him {SERVY}, leads {DONK}, on ropes. {TWO}: a man and a boy, and exactly two donkeys. Wide view.")
P('A03b', "At the door of a village house {FATHERB}, opens both arms wide in joy to {LEVITE}, who stands before him; {CONCUBINE}, stands in the shadow of the doorway behind her father and looks at the ground. {THREE}. Medium view.")
P('A04a', "In {ROOMO}: {FATHERB}, laughs and fills the clay cup of {LEVITE}, who sits on a mat before bread, olives and a jug; in the background {CONCUBINE}, stands silent with a bowl. {THREE}. Medium view.")
P('A08a', "In a courtyard at midday {FATHERB}, holds {LEVITE}, by the sleeve and points with the other hand at a mat with bread and grapes. {TWO}. {HILLBG}. Medium view.")
P('A08b', "In a warm afternoon courtyard {FATHERB}, and {LEVITE}, sit across from each other on mats and eat bread and grapes together; long shadows reach toward them. {TWO}. {HILLBG}. Medium-wide view.")
P('A09a', "Late afternoon: {LEVITE}, already stands beside {DONK}, his hand on the rope; {FATHERB}, points to the low sun and spreads his hands, pleading. {TWO}. Long shadows. Medium-wide view.")
P('A09b', "Close view of {FATHERB}, pleading with a worried smile, one hand on his heart. {ONE}. Low, golden evening light. {HILLBG}.")
P('A09c', "{EMPTY}. A stony road runs from a small village on a hill northward into hills that are already growing dark; the sun touches the horizon. Wide view.")
P('A10a', "Seen from behind, {LEVITE}, {CONCUBINE}, on one of the donkeys, and {SERVY}, travel along a ridge road in the last, red evening light; across a dark valley lies a small, walled, pale stone hill city. {THREE}, exactly two donkeys. No temple, no domes. Wide view.")
P('A10b', "Close view, low: the legs of two donkeys and the dusty sandals of a man and a boy on a stony road, long red evening light behind them. {NOWRITE}. No faces are seen.")
P('A11a', "Close view: {SERVY}, points with a worried face to the left, to a city outside the picture, and looks up at someone beside him. {ONE}. Dusk. {HILLBG}.")
P('A12a', "Close view of {LEVITE}, cool and decided, shaking his head, the dark road before him. {ONE}. Dusk. {HILLBG}.")

# ===== B: 19:14-21 in the square of Gibeah
P('B14a', "{EMPTY}. {GIBEAH}, black against a sky from which the last red light is going. Very wide view.")
P('B15a', "{LEVITE}, {CONCUBINE}, and {SERVY}, sit on the ground close to {DONK}, in the middle of {SQUAREG}, at nightfall; nobody else is there. {THREE}. {GRAVE}. Wide view.")
P('B15b', "Close view of a wooden shutter in a fieldstone house, closed from inside; one narrow strip of warm lamplight shows at its edge. {NOPEOPLE}. {NOWRITE}. Dusk.", 'I')
P('B16a', "Seen from inside a small walled hill town at dusk: through the open town gate, from the dark fields outside, {OLDE}, comes in toward us into a narrow lane between fieldstone houses. {ONE}. Medium-wide view.")
P('B16b', "Close view of {OLDE}, tired from the day's work, lifting his eyes and noticing something ahead of him. {ONE}. Dark house walls behind.")
P('B17a', "In {SQUAREG}, at dusk {OLDE}, has stopped, surprised, and speaks with an open hand to {LEVITE}, who has stood up from the ground. {TWO}. Medium view.")
P('B18a', "Close view of {LEVITE}, answering, tired and offended, with a gesture at the closed doors round him. {ONE}. Dark, blurred house walls behind.")
P('B18b', "{SQUAREG}, seen all round at nightfall: one closed door beside the other, no one in the street, a little lamplight behind one shutter. {NOPEOPLE}. Wide view.")
P('B19a', "Close view: a sack of straw, two flat loaves of bread and a goatskin of wine lie on the ground beside the hoof of a donkey. {NOPEOPLE}. {NOWRITE}. Dusk.")
P('B20a', "Close view of the wrinkled, kind and frightened face of {OLDM}, who looks quickly over his shoulder into the dark street while he speaks. {ONE}. Dusk.")
P('B21a', "In {ROOMO}: {OLDM}, pours water from a jug over the feet of {LEVITE}, into a clay basin, while {CONCUBINE}, and a girl of about sixteen in a cream dress set bread on the mat. {FOUR}. Warm lamplight. Medium-wide view.")

# ===== C: 19:22-30 the night
P('C22a', "Night outside: a dark crowd of men, only black backs and shoulders, presses close round a small fieldstone house in whose door crack a strip of lamplight shows. No faces are seen, no weapons. Wide view.")
P('C22b', "Inside a dark room: {DOORG}, seen from within, shakes under blows; dust falls from the beams, the wooden bar bends. {NOPEOPLE}. Close view.")
P('C23a', "Night: {OLDM}, stands small with his back against his closed plank door and stretches both arms across it against a wall of dark shapes in the foreground, seen only as black shoulders. Medium view.")
P('C23b', "Close view of {OLDM}, imploring, his hands clasped, tears in his eyes, deep night round him. {ONE}. {NOHALO}.")
P('C24a', "Inside, in the dark corner of a room, {CONCUBINE}, and a girl of about sixteen in a cream dress hold each other tightly and stare at the door with wide eyes. {TWO}. {GRAVE}. One small lamp. Medium-close view.")
P('C25a', "Inside a dark room: {LEVITE}, seen from behind, stands before the plank door, his hand on the wooden bar; his long shadow falls back over the empty floor. {ONE}. Medium view.")
P('C25b', "Night: a dark, empty lane between closed houses; a dark-red linen head scarf lies alone on the ground in the moonlight. {NOPEOPLE}. {NOGORE}. Wide view.", 'I')
P('C25c', "{EMPTY}. A black night sky over the flat roofs of a small hill town, every window dark, and at the horizon a first, thin, grey strip of dawn. Very wide view.")
P('C26a', "Grey first light in a stony lane: far away, small, {CONCUBINE}, fully dressed, her head bare, comes slowly along, leaning with one hand on the wall of a house, seen from behind. {ONE}. {NOGORE}. Wide view.")
P('C27a', "Close view, low: the two still hands of a woman, coming from sleeves of dull ochre-yellow wool, lie on a worn stone threshold before the foot of a closed plank door, in cold morning light. {HANDS}: exactly two hands. {NOGORE}.")
P('C27b', "Morning: seen from inside the dark house through the open door: {LEVITE}, stands as a black outline in the doorway and looks down at the threshold before his feet. What lies there is not seen. {ONE}. Bright, cold light outside. Medium view.")
P('C28a', "In an empty village square in cold morning light, seen from the side: one donkey stands with a long bundle laid across its back, as long as a person and completely wrapped from end to end in plain cream linen cloth tied with cords; {LEVITE}, holds the rope with his head bowed and turned away. {ONE}, exactly one donkey. Nothing of what is in the bundle is seen. {NOGORE}. Medium-wide view.")
P('C29a', "The inside of a bare fieldstone house: {LEVITE}, seen from behind, stands before a plain, closed inner curtain, his head sunk, his arms hanging down. {ONE}. No knife, no table. {NOGORE}. Dim light. Medium view.")
P('C29b', "Seen from a great height: small, single messengers on foot go out from one lonely house along many paths in all directions over {HILLS}. {NOWRITE}. Grey light. Very wide view.")
P('C30a', "At a village gate a crowd of {HEBREWS}, stands frozen with horror, women with their hands before their mouths, an old man turned away with covered face; before them a messenger with bowed head. {NOGORE}. Medium-wide view.")
P('C30b', "Close view of an old, white-bearded Israelite elder, shaken, who has lifted one hand and speaks with burning eyes. {ONE}. Dark, blurred background.")

# ===== D: 20:1-18 Mizpah
P('D01a', "From all sides endless columns of {ISRM}, stream over the hills and together {ASSEMB}, under a stormy sky. {NOWRITE}, no banners. Very wide view from above.")
P('D01b', "Close view of the dusty feet and sandals of hundreds of marching {ISRM}, on a stony path, spear shafts among them. No faces are seen.")
P('D02a', "{PEOPLEJ}, far more than can be counted, stands shoulder to shoulder {ASSEMB}, silent, facing the middle. {GRAVE}. Wide view.")
P('D02b', "Close view along a dense row of bearded {ISRM}, standing with bronze swords at their belts, grave and silent, one face behind the other. {GRAVE}.")
P('D03a', "Two Benjamites in dark-green tunics stand on a rocky ridge and look, hidden behind a bush, at a far hill black with people. {TWO}. {HILLBG}. Medium-wide view.")
P('D04a', "{LEVITE}, stands alone on a flat rock in the middle of a wide ring of silent {ISRM}, and speaks, his face pale and still. {NOHALO}. Medium-wide view.")
P('D05a', "Close view of {LEVITE}, speaking slowly, his eyes avoiding everyone. {ONE}. Behind him only blurred, dark figures of men.")
P('D06a', "Close view of four faces in the crowd, two bearded warriors, an old elder and a young man, listening with horror and anger. {FOUR}: four men. {GRAVE}. {HILLBG}.")
P('D08a', "All the people have risen at once: a sea of {ISRM}, stands upright {ASSEMB}, every man with one hand laid on his chest. {NOWRITE}. Wide view.")
P('D12a', "Three elders of Israel with plain staffs stand before the closed gate of a hill town and speak up to {BENJ}, who stand on the wall. {NOWRITE}. Medium-wide view.")
P('D13a', "Close view of a hard-faced Benjamite leader of about forty-five with a black beard in a dark-red tunic on a town wall, who folds his arms and turns his head away. {ONE}. {HILLBG}.")
P('D14a', "{BENJ}, in long lines pour from several small hill towns toward {GIBEAH}. Seen from above. Wide view.")
P('D16a', "A young, left-handed Benjamite in a dark-green tunic, seen in full profile, faces toward the left edge of the picture; the arm nearest to us, his left arm, is drawn back and swings a long leather sling with a stone in it, while his other, far arm points forward to the left at a single thin twig on a far wall. {ONE}. {HILLBG}.")
P('D17a', "{ISRM}, an army without end, fills a wide valley from slope to slope, spears like a forest, under a pale sky. {NOWRITE}, no banners. Very wide view from above.")
P('D18a', "Before {ALTARJ}, {ISRM}, kneel with bowed heads, their spears on the ground beside them; an old priest in plain white linen, seen from behind, lifts his hands to a sky of grey cloud. {NOHALO}. Wide view.")
P('D18b', "{EMPTY}. A break in heavy grey clouds over bare hills, through which a pale, soft light falls. {FORMLESS}. Very wide view.")

# ===== E: 20:21-48 the war of brothers
P('E21a', "{BENJ}, storm out of the open gate of {GIBEAH}, down a slope toward the viewer. {NOGORE}. Wide view.")
P('E21b', "Evening on a wide, stony field: hundreds of spears and hide shields lie abandoned on the ground, ravens over them in a red sky. {NOPEOPLE}. {NOGORE}. Very wide view.")
P('E22a', "{ISRM}, stand up again in long, tired rows in morning mist, one lifts his fallen neighbour by the hand. {NOGORE}. Medium-wide view.")
P('E23a', "Dusk: hundreds of {ISRM}, sit on the ground before {ALTARJ}, and weep, their faces in their hands. {GRAVE}. Wide view.")
P('E23b', "Close view of a weeping, bearded Israelite warrior of about forty in a cream tunic, tears in his beard, his forehead against the shaft of his spear. {ONE}. {NOGORE}. Dusk.")
P('E25a', "A second time {BENJ}, press forward in a dense wedge over a hillside, and rows of {ISRM}, break before them and turn to flee. {NOGORE}. Wide view from the side.")
P('E26a', "{PEOPLEJ}, sits on the ground {ASSEMB}, in torn clothes, dust on their heads, weeping and fasting, empty bowls beside them; smoke rises from {ALTARJ}. Wide view.")
P('E26b', "Close view of an old Israelite woman in a grey-blue dress and a young warrior beside her, both with dust on their heads, sitting on the ground and weeping. {TWO}. {GRAVE}. {HILLBG}.")
P('E27a', "In a dim, high tent of plain cloth stands {CURT}, closed; a soft golden light comes out at its lower edge. {NOPEOPLE}. {FORMLESS}. Medium view.")
P('E28a', "An old high priest with a long white beard in plain white linen with a woven sash of blue, purple and scarlet, seen from the side, kneels before {CURT}, his forehead bowed almost to the ground. {ONE}. {NOHALO}. Dim light. Medium view.")
P('E28b', "Outside before a high, plain tent the leaders of Israel, bearded men in brown and grey robes, kneel on the ground and wait with bowed heads. {GRAVE}. Evening. Medium-wide view.")
P('E29a', "Night: {ISRM}, crouch hidden behind rocks and bushes in a hollow, the dark outline of a hill town above them; a hand is lifted for silence. No fire. Medium-wide view.")
P('E31a', "Seen from above: a small host of {BENJ}, chases a long line of fleeing {ISRM}, far away from the town along two roads that part in the valley. {NOGORE}. Very wide view.")
P('E31b', "{BENJ}, seen from the side, run in a loose pack down a dusty road between fields, shouting, leaving the shelter of their hill town far behind them. {NOGORE}. Medium-wide view.")
P('E32a', "Close view of three laughing {BENJ}, running, sure of victory. {THREE}: three men. {HILLBG}.")
P('E33a', "At first light {ISRM}, rise by hundreds from the grass and the rocks behind {GIBEAH}, whose gate stands open and unguarded. Wide view.")
P('E33b', "Close view of five {ISRM}, springing up from behind rocks and bushes in the first light, swords in their hands. {NOGORE}. {HILLBG}.")
P('E34a', "Two dense lines of men with shields, {ISRM}, on the left and {BENJ}, on the right, crash together, shield against shield, in dust and low sunlight. {NOGORE}. Medium-wide view.")
P('E34b', "Close view of two shields pressed hard against one another, one rectangular of brown hide, one small and round, dust between them; the straining hands behind the rims. No faces are seen. {NOGORE}.")
P('E40a', "{EMPTY}. One immense, black column of smoke rises straight up from a burning hill town into a yellow sky. Very wide view.")
P('E40b', "{BENJ}, in the foreground have turned round and stare in terror at a huge column of black smoke that rises over their town far behind them. {GRAVE}. Medium view, from behind and the side.")
P('E41a', "Close view of {BENJ}, three of them, as they understand: their faces ash-grey, mouths open, the light of a distant fire on them. {THREE}: three men. {NOGORE}.")
P('E42a', "{BENJ}, flee, small and scattered, over a wide, dry wilderness toward the east; a dark line of pursuers on the ridge behind them. {NOGORE}. Very wide view.")
P('E46a', "Evening light on an endless field of abandoned round hide shields and bronze swords in dry grass. {NOPEOPLE}. {NOGORE}. Wide view, low.")
P('E47a', "{RIMMON}, and on its ledges, tiny, some hundreds of men in dark tunics, crouching before the caves. Cold evening light. Very wide view.")
P('E47b', "Close view of four exhausted {BENJ}, in torn tunics sitting in the mouth of a cave, staring before them without a word. {FOUR}: four men. {GRAVE}. {NOGORE}.")
P('E48a', "{EMPTY}. Night over the land of Benjamin: on one hill after another burn small, far towns, exactly like red embers in the dark. Very wide view.")
P('E48b', "An old Israelite warrior with a grey beard sits alone on a stone at dawn, his sword on the ground before him, his face in his hands; thin smoke far behind. {ONE}. {NOGORE}. Medium view.", 'I')

NOTES = [
 "Text: selected whole verses of Judges 19-20, one beat per verse, cut from the BSB by program: 19:1-4, 19:8-12, 19:14-30, 20:1-8, 20:12-14, 20:16-18, 20:21-23, 20:25-29, 20:31-34, 20:40-42, 20:46-48. Left out: the further days of hospitality (19:5-7), 19:13, the provisions and musters (20:9-11, 20:15) and the repeated accounts of the battles.",
 "Unit note: violence is implied, never shown. The crime of 19:25 is spoken as written and pictured only by a door, an empty lane and the dawn; 19:27 by two still hands on a threshold; 19:29 by the man seen from behind and by messengers. No wound, no blade against a person, no body. In the battles only the start, the flight and the empty field are painted.",
 "Speakers: N narrator; LE the Levite; FA the woman's father; SV the servant; OM the old man; MOB the men of the city; PE the people; IS the Israelites; ME their messengers; BE the Benjamites; G the LORD.",
 "The text judges by its refrain that there was no king in Israel (19:1); the film does not excuse the Levite or the old man: their faces and backs are shown as the words are spoken. That 20:5 differs from 19:22-25 (the Levite's account) is left to the listener.",
 "Still ids: A = 19:1-12, B = 19:14-21, C = 19:22-30, D = 20:1-18, E = 20:21-48, then verse and letter. Paintings unit: no clips. Tags: T from the text, I inferred, D dramatized. The Levite and the woman have sheets (I: the text does not describe them, nor name them). Phinehas (20:28) is an old man in white linen seen from the side. The ark is behind a closed curtain.",
]
finish(ID, "No King in Israel", "Judges 19-20", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Judges 19 and 20.", "The imagery is artistic interpretation."], w['style'], takes=2)
