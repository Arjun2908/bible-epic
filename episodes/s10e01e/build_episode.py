#!/usr/bin/env python3
"""Builds episodes/s10e01e/episode.json (Revelation 20-22). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's10e01e'; a = L('s10e01a'); b1 = L('s10e01b')
C = {k: a['characters'][k] for k in ['JOHN_OLD', 'JESUS_R']}; C['LAMB'] = b1['characters']['LAMB']
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE', 'EMPTYH', 'PATMOS', 'ROCKBG', 'DARKV', 'THRONE', 'SEA', 'PEOPLEA', 'HOUSEA', 'SOLEMN']}
B.update({k: b1['blocks'][k] for k in ['ANGELH', 'ANGELS', 'PEOPLEW', 'ROBESW', 'EARTHLY', 'NOTANIMAL', 'NOBLOOD']})
# the dragon is designed in s10e01c (Revelation 12): character or block DRAGON; until that file exists the words below stand in
X = L('s10e01c') if os.path.exists('episodes/s10e01c/episode.json') else {'characters': {}, 'blocks': {}}
if 'DRAGON' in X['characters']: C['DRAGON'] = X['characters']['DRAGON']
elif 'DRAGON' in X['blocks']: B['DRAGON'] = X['blocks']['DRAGON']
else: print('WAITING: no DRAGON in s10e01c yet'); B['DRAGON'] = "the great red dragon with exactly seven heads and ten horns"
B.update({
 "ABYSS": "one huge, round, bottomless black shaft in a bare, dark, stony plain",
 "LAKE": "a wide lake of dark red fire and yellow burning sulphur under a black sky",
 "NOWHITE": "a great, high, simple throne of pure, blinding white light, on which there is only a formless white radiance: no person, no face, no hands, no body is seen in it",
 "CITY": "the holy city, new Jerusalem: one immense, radiant city of countless shining houses, terraces, streets, stairs and hanging green gardens of clear, transparent golden glass, built up tier over tier to one perfectly square, foursquare whole, exactly as high as it is wide, lit from within by a clear, white-golden light, surrounded at its foot by a straight, smooth wall of clear, pale-green jasper with shining white gates; a living, beautiful city, not a solid block, not a plain cube, no spires, no domes, no crosses, no churches",
 "CITYBG": "Behind there is only a soft, clear, golden brightness, out of focus",
 "NEWEARTH": "a new, fresh, green earth with clear rivers, flowering meadows, woods and blue mountains in pure, clear morning light; no sea",
 "STREET": "the wide main street of the city, smooth and golden and as clear as glass, between plain, high walls of clear golden glass",
 "RIVER": "a river of living water, bright and as clear as crystal",
 "TREE": "a strong, wide, very green tree full of leaves, bearing twelve different kinds of ripe fruit",
 "GATEP": "one high, plain gateway that is cut out of a single, huge, softly shining white pearl, standing wide open in a wall of clear, pale-green jasper",
 "ROD": "one long, straight, slender, plain golden measuring rod",
 "SAINTS": "men, women and children of every nation of the earth, dark brown, light, olive-skinned and East Asian, in long, plain, pure white robes",
 "NOTREES": "No trees, no animals",
})
VO = {"JN": "bm_lewis -2", "JS": "am_adam 1", "G": "bm_george -2", "VC": "am_echo -2", "AN": "am_michael -1", "SB": "af_heart", "HR": "am_puck"}
V = lambda c, v, w: {('REV', c, v): w}
SP = {**V(21, 3, 'VC'), **V(21, 4, 'VC'), **V(21, 5, 'G'), **V(21, 6, 'G'), **V(21, 7, 'G'), **V(21, 8, 'G'), **V(21, 9, 'AN'), **V(22, 6, 'AN'), **V(22, 7, 'JS'), **V(22, 9, 'AN'), **V(22, 10, 'AN'), **V(22, 11, 'AN'), **V(22, 12, 'JS'), **V(22, 13, 'JS'), **V(22, 16, 'JS'), **V(22, 17, ['SB', 'HR']), **V(22, 20, 'JS')}
beats([('REV', 20, 1, 15), ('REV', 21, 1, 27), ('REV', 22, 1, 21)], SP)
for b in author._beats:
    for s in b['segs']: s['sp'] = 'JN' if s['sp'] == 'N' else s['sp']      # John speaks all the narration of the book (s10e01a)
    if b['id'] == 'brev22_08':      # misprint in the BSB snapshot ('I, John, amd the one'): the misprinted word is left out, never corrected
        x, y = b['segs'][0]['text'].split(' amd '); b['segs'] = [{"sp": "JN", "text": x}, {"sp": "JN", "text": y}]
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN + " No one new enters from any side."
GL = " His face shines the whole time, from the first moment to the last, exactly as bright as it is painted; his hair stays white. No rays, no ring and no new light appear."
HO = " The light stays exactly as it is painted: no figure and no ray appears in it."
WA = " The water is a clear painted surface that hardly moves."

# ===== A: 20:1-6 the thousand years
S('A01a', "{ANGELH}, comes down through dark clouds, upright and calm; in his right hand he holds one big, old, plain iron key and over his left arm hangs one heavy, long iron chain. {ONE}. Below him a dark, stony plain. Wide view.",
  "He sinks slowly and evenly a very little way down, upright, the key and the chain in his hands. Exactly one man. Lips stay closed." + EYES + FR)
P('A01b', "Close view: a strong hand from a wide white sleeve holds one big, old, plain iron key; a heavy iron chain is wound round the wrist. {HANDS}: exactly one hand. {NOWRITE}. Dark clouds behind.")
S('A02a', "{DRAGON}, seen from the front, alone, filling the whole width of the picture, its seven long necks spread in one wide, even fan: three heads on the left, one head in the middle, three heads on the right, exactly seven heads. It crouches low on a dark plain, bound: one heavy iron chain is wound tight round its body and round the feet of its necks, and the taut end of the chain runs out of the picture at the lower left corner. {NOPEOPLE}. {NOBLOOD}. Wide view.",
  "The bound dragon strains once against the chain and sinks back; the chain stays taut. Exactly seven heads the whole time. No fire comes out of any mouth. Everything else stays in its place." + FR)
P('A02b', "Very close view of the scaly hide of a huge reptile, row upon row of big, overlapping, dull dark-red scales like roof slates, filling the whole picture from edge to edge; thick links of a heavy iron chain lie tight across it. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}. Hard side light.")
S('A03a', "At the edge of {ABYSS}, {ANGELH}, stands seen from the side, his arm stretched out downward; deep in the shaft the bound, dark-red dragon vanishes, already small, into the blackness. Night, cold light on the edge. Wide view.",
  "The angel stands still at the edge; the small dark-red shape sinks deeper into the blackness and is gone. No fire, no smoke." + FR)
S('A03b', "Close view: a huge, thick, round stone lid lies over a shaft in a bare, dark plain and closes it completely; {ANGELH}, kneels on it and presses his hand on a broad seal of dark-red wax. {ONE}. {NOWRITE}: the seal is quite plain.",
  "He kneels still, his hand resting on the seal. The lid does not move. Exactly one man. Lips stay closed." + FR)
P('A03c', "{EMPTY}. Quiet, clear dawn over a wide, open, green land with villages, fields and rivers; no smoke, no storm. Very wide view.", 'I')
S('A04a', "In clear, golden light stands a long, curved row of simple thrones of white stone, and on them sit, calm and upright, {PEOPLEW}, in long, plain white robes. No crowns. {NOWRITE}. Wide view.",
  "They sit quite still and upright and look ahead with calm faces." + HO + FR)
S('A04b', "Close view of three people side by side in plain white robes, whole and alive: an old woman, a dark-skinned man of about forty and a young man, looking with quiet, clear faces toward a light on the right. {THREE}. {NOHALO}. {NOBLOOD}. {CITYBG}.",
  "The three stand still and breathe deeply and look to the right. Exactly three people. Lips stay closed." + EYES + FR)
P('A04c', "Painted as a memory in cold, grey light: in the foreground four people in simple tunics stand upright with their backs to a tall, dark, stiff statue far behind, before which a great crowd lies on its knees. {NOWRITE}. {NOBLOOD}. Wide view.")
S('A04d', "{JESUS_R}, sits on a plain white stone seat in clear golden light, and on both sides of him stand men and women in long, plain white robes, his friends, close to him, joyful and calm. Exactly seven people in all: three on the left, three on the right and he in the middle. {NOWRITE}. Medium-wide view.",
  "He sits still and looks at his friends; they stand close and still." + GL + " Exactly seven people. Lips stay closed." + FR)
P('A05a', "{EMPTY}. A wide, silent valley full of old, plain, closed stone graves under a pale, still sky. {NOWRITE}, no crosses. Very wide view.")
S('A06a', "A young woman of about thirty in a long, plain white robe opens her eyes and lifts her face into clear morning light, amazed and full of joy. {ONE}. {NOHALO}. A plain, pale morning sky behind. Close view.",
  "She breathes in deeply and looks into the light; her eyes stay open. Exactly one woman. Lips stay closed." + EYES + SKY + FR)
S('A06b', "Seen from the side: a row of men and women in long, plain white robes stand before a great, golden, formless light on the right with lifted, open hands, like priests in prayer. Exactly six people. {FORMLESS}. {EMPTYH}. {NOHALO}. Medium-wide view.",
  "They stand still with lifted hands. Exactly six people. Lips stay closed." + HO + FR)

# ===== B: 20:7-15 the last battle and the judgment
P('B07a', "In a bare, dark plain the thick, round stone lid of a shaft has burst in two halves and lies thrown aside; black, cold darkness stands in the open shaft. {NOPEOPLE}. {NOWRITE}. Night. Wide view.")
S('B07b', "{DRAGON}, rises out of {ABYSS}, against a dark red sky, the broken end of an iron chain hanging from its body. {NOPEOPLE}. {NOBLOOD}. Wide view.",
  "It lifts its body slowly a little higher out of the shaft; its mouths stay closed. No fire, no smoke." + SKY + FR)
S('B08a', "Seen from a great height: four endless, dark streams of armed people come together from the four edges of a wide, brown land toward its middle. {NOWRITE}, no banners. Very wide view.",
  "The four dark streams creep slowly on toward the middle. The land stays as it is painted." + AIR + FR)
P('B08b', "Close view: an open hand lets fine sand run through its fingers onto an endless beach of sand. {HANDS}: exactly one hand. Low evening light.", 'I')
S('B09a', "Night: a small, quiet, walled city of plain, flat-roofed, pale stone houses on a low hill, with simple tents before its wall and warm lamplight in it, is ringed closely on all sides by an immense, dark army with countless spears. {NOWRITE}, no banners. Very wide view from above.",
  "The lamplight in the little city stays warm and steady; the dark ring round it stands still." + FR)
P('B09b', "In the small camp between simple tents a group of men, women and children in plain tunics kneel close together and look up, quiet and unafraid; far behind them in the night the dark line of an army. {NOHALO}. Medium-wide view.", 'I')
S('B09c', "{EMPTY}. Out of a torn, black sky one broad, immense stream of white-golden fire falls on a wide, dark plain in the distance and spreads there; on a low hill in the foreground the small, walled city lies untouched. No people are seen. Very wide view.",
  "The far stream of fire falls steadily; the little city in the foreground stays dark, whole and still. The fire does not come nearer.")
S('B10a', "{LAKE}, seen from its dark, rocky shore; far out the dark-red shape of the dragon sinks into the burning surface. {NOPEOPLE}. {NOBLOOD}. Very wide view.",
  "The far dark-red shape sinks slowly down and is gone; low flames move on the surface. The camera stays far away.")
P('B10b', "{EMPTY}. {LAKE}, without any living thing, reaching from edge to edge to the horizon. {NOPEOPLE}. Low, very wide view.")
S('B11a', "{DARKV}; in the middle stands {NOWHITE}. {NOPEOPLE}. Very wide, solemn view.",
  "The throne of light stands quite still and stays exactly as bright and as large as it is painted. No figure appears in the light. The people before it stand quite still, seen from behind; no one turns round.")
P('B11b', "{EMPTY}. Mountains, islands, clouds and stars dissolve like mist and draw away on both sides from one pure, white, formless brightness in the middle. {FORMLESS}. Very wide view.")
S('B12a', "Before a great, pure, white, formless light at the far end stands an endless multitude, seen from behind: kings in purple mantles beside slaves in torn tunics, old people, soldiers, mothers with children. {FORMLESS}. {EMPTYH}. Very wide view.",
  "The multitude stands quite still, seen from behind; no one turns round." + HO + FR)
S('B12b', "Close view of four very different people side by side in white light from the front, a grey-bearded king with a gold circlet, a dark-skinned slave girl of fifteen, a fat merchant and an old beggar woman, all looking up with the same awe. {FOUR}. {NOSMILE}. Dark background.",
  "The four stand still and look up; their eyes do not leave the light. Exactly four people. Lips stay closed." + EYES + FR)
P('B12c', "On a wide floor of clear, white stone lie many old, big book rolls, unrolled side by side, and in the middle, apart from them, one single great roll that shines softly golden. {NOWRITE}: no writing can be made out on them. {NOPEOPLE}. Clear white light from above. Medium view.")
P('B12d', "Close view: one great, open book roll of pale parchment, shining softly with golden light, on plain white stone. {NOWRITE}: the sheet is quite blank. {NOPEOPLE}.")
S('B13a', "Out of a dark, flat, still sea, in pale light, people of every kind walk up onto the shore, wrapped in simple, wet grey cloths from neck to foot, sailors, women, old men, their faces turned to a white light on the right. {NOBLOOD}. {NOHALO}. Wide view.",
  "The people stand in the shallow water and on the shore and slowly lift their faces to the light. The sea is a still painting." + HO + FR)
P('B13b', "A huge, black gate of rock in a mountain side stands wide open, and out of the darkness behind it comes a long, silent line of people in simple grey cloths, going toward a white light on the left. {NOBLOOD}. {NOWRITE}. Wide view.")
S('B14a', "Two very tall, faceless shapes like empty, black, hooded cloaks of shadow, one behind the other, fall headlong toward {LAKE}, far below. Exactly two shapes. {NOPEOPLE}. Wide view.",
  "The two black shapes sink slowly down toward the burning lake and grow smaller. Exactly two shapes." + FR)
P('B14b', "{EMPTY}. Dark red fire on a black lake, seen close and low, with thin yellow sulphur flames; nothing else. {NOPEOPLE}.")
S('B15a', "One man of about fifty in a dark cloak stands alone with bowed head, his back to us, before a white light; on the clear stone floor before him lies one great, open, blank book roll. {ONE}. {NOWRITE}. Wide view.",
  "He stands quite still with bowed head, his back to us." + HO + " Exactly one man." + FR)

# ===== C: 21:1-8 all things new
S('C01a', "{EMPTY}. {NEWEARTH}. Very wide view from a height.",
  "A light wind goes over the meadows; the river glitters. No clouds, no birds and no people appear." + SKY)
P('C01b', "{EMPTY}. A new, deep, clear blue heaven over an untouched green land with the first, tender light of morning at the horizon; not a trace of smoke or ruin. No sun disc. Very wide view.")
S('C01c', "{JOHN_OLD}, stands on a green, flowering height, seen from the side, and looks out in wonder over a new, bright land. {ONE}. {NOHALO}. Clear morning light. Medium-wide view.",
  "He stands still, his hand on his breast, and looks out over the land. Exactly one man. Lips stay closed." + EYES + SKY + FR)
S('C02a', "In the middle of an opened, golden-white morning sky, high among the clouds and far above the ground, floats {CITY}; bright clouds are above it, beside it and under it, and deep below lies {NEWEARTH}. {NOPEOPLE}. Very wide view.",
  "The shining city sinks slowly and evenly a very little way down, whole and upright. It keeps its shape, its size and its colours." + SKY)
P('C02b', "Close view of a young woman of about twenty-five as a bride on her wedding morning, in a white linen dress with a fine white veil over her dark hair and a narrow, plain golden headband, looking ahead full of joy. {ONE}. {NOHALO}. Soft golden light, plain background.")
P('C03a', "{DARKV}; in it stands {THRONE}, and a broad stream of clear light goes out from it toward us. {NOPEOPLE}. Wide view.")
S('C03b', "In the middle of {SAINTS}, who sit and stand together in a green meadow, lies a calm, soft, golden brightness, like a guest among them; all faces are turned to it. {FORMLESS}. {NOHALO}. Wide view.",
  "The people sit and stand still and look at the brightness with quiet joy." + HO + FR)
S('C03c', "Close view: a father in a white robe holds his small daughter on his arm; both look up to the left into warm golden light, safe and at home. {TWO}. {NOHALO}. {CITYBG}.",
  "The father holds the child close; both look up to the left. Exactly two people. Lips stay closed." + EYES + FR, 'I')
S('C04a', "Close view of the face of an old man with a short white beard in a white robe: his cheeks are still wet, but the tears are wiped away; soft, warm light rests on his face and he begins to smile. {ONE}. {NOHALO}. {CITYBG}.",
  "He breathes out deeply and a quiet smile comes into his eyes. Exactly one man. Lips stay closed." + EYES + FR)
S('C04b', "On a bright meadow a mother in a white robe has her grown son back, whom she had lost, and holds him in her arms with closed eyes; both in white robes. {TWO}. {NOHALO}. Clear morning light. Medium view.",
  "The two hold each other from the first frame to the last. Exactly two people. Lips stay closed." + SKY + FR, 'I')
P('C04c', "Close view: a dark mourning shawl, a walking crutch and an empty, broken clay cup lie left behind in fresh, green, flowering grass in the light of morning. {NOPEOPLE}. {NOWRITE}.", 'I')
S('C05a', "{THRONE}, seen from nearer, and all round it a dark, dead, grey ground turns green: fresh grass and white flowers spread from it on every side toward us. {NOPEOPLE}. Wide view.",
  "The fresh grass and the flowers stand still and a light wind goes over them." + HO)
S('C05b', "{JOHN_OLD}, kneels on dark rock, the sheet of papyrus on his knee, and writes with a reed pen, clear, golden light on him from the right, from outside the picture. {ONE}. {NOWRITE}: the sheet is seen only from behind. {ROCKBG}. Medium view.",
  "His hand with the pen rests on the sheet; he looks up to the right and listens. Exactly one man. Lips stay closed." + EYES + FR)
P('C06a', "{DARKV}; from edge to edge one immense, calm, white-golden radiance. {FORMLESS}. {NOPEOPLE}. Very wide view.")
S('C06b', "Close view: out of a cleft in white rock a clear spring breaks forth, bright as crystal, and fills a small stone hollow; the light of morning is in it. {NOPEOPLE}. Fresh green round it.",
  "The clear water runs quietly from the rock into the hollow; it stays the same small spring. Nothing else moves.")
S('C06c', "A thirsty, dusty traveller of about forty, dark-skinned, kneels at a clear spring between white rocks and drinks from his two hands, his eyes closed with relief. {ONE}. Morning light. Medium view.",
  "He holds the water in his hands at his lips, drinks and breathes out. Exactly one man." + EYES + FR)
S('C07a', "A tired, scarred man of about forty-five in a worn, grey cloak has reached the end of a long road; before him an open gate of light; two people in white robes come to him and take him by the arms like a brother. {THREE}. {FORMLESS}. {NOBLOOD}. Medium view.",
  "The two hold him by the arms and stand with him; he lifts his face, moved. Exactly three people. Lips stay closed." + HO + FR, 'I')
P('C08a', "{EMPTY}. A dark, far shore with {LAKE}, seen from a great distance across a black, empty plain. {NOPEOPLE}. Very wide view.")
P('C08b', "Close view: on black, burnt ground lie a bloodless knife, a small, blank stone idol, a purse of silver and a smiling actor's mask of clay, left behind; red firelight from the side. {NOPEOPLE}. {NOWRITE}. {NOBLOOD}.", 'I')

# ===== D: 21:9-27 the holy city
S('D09a', "{ANGELH}, stands on the left, an empty, plain golden bowl hanging in his left hand, and beckons with his open right hand to {JOHN_OLD}, on the right, who looks up at him from a dark rock. {TWO}. Medium view.",
  "The angel holds out his open hand and speaks calmly; the old man listens with closed lips. Exactly two people." + LIPS + EYES + FR)
S('D10a', "On the flat top of a very high, great mountain stand, small, seen from behind, {ANGELH}, and beside him {JOHN_OLD}; before them, high in the air above a wide, bright, green valley, among golden-white clouds, floats {CITY}. {TWO}. Very wide view.",
  "The two stand quite still with their backs to us. The shining city sinks slowly a very little way down and keeps its shape. Exactly two people." + SKY + FR)
P('D11a', "{EMPTY}. {CITY}. It is close before us and fills the picture, clear and glittering like a jewel; green meadows lie at its foot. {NOPEOPLE}. Wide view from below.")
P('D11b', "Very close view of one large, clear, cut jewel of pale-green jasper, bright as crystal, with golden light in its depth. {NOPEOPLE}. {NOWRITE}. Dark background.")
S('D12a', "One long side of the great, high wall of clear, pale-green jasper with exactly three high, plain gateways of white pearl, standing open, and before each gateway stands one of the {ANGELS}: exactly three gateways and exactly three angels. {NOWRITE}. Wide view from in front.",
  "The three angels stand quite still in the three open gateways; the people before the wall stand still, seen from behind. Exactly three angels." + HO + FR)
S('D12b', "{ANGELH}, stands guard, seen from the front, upright and friendly, before {GATEP}. {ONE}. {NOWRITE}. Golden light behind him. Medium view.",
  "He stands quite still and looks at us calmly. Exactly one man. Lips stay closed." + EYES + FR)
P('D13a', "{EMPTY}. {CITY}. It is seen from high above one corner, so that two sides of its square wall are seen, with exactly three small, white, open gates in each of the two sides; green meadows and a bright river round it. {NOPEOPLE}. Very wide view.")
P('D14a', "The foot of a mighty wall of clear, pale-green jasper: under it lie broad, flat foundation layers of precious stone, one above the other like steps, each of another clear colour, blue, green, red, golden, violet. {NOPEOPLE}. {NOWRITE}. Wide view.")
S('D15a', "{ANGELH}, stands before a high, smooth wall of clear, pale-green jasper and holds upright in his right hand {ROD}, taller than himself. {ONE}. {NOWRITE}: no marks on the rod. Medium view.",
  "He holds the golden rod upright and looks up along the wall. The rod stays straight and keeps its length. Exactly one man. Lips stay closed." + EYES + FR)
S('D16a', "{ANGELH}, tiny, stands on a green meadow at the foot of a very long, high, smooth wall of clear, pale-green jasper and holds {ROD}, flat against its base; high above and behind the wall rise countless shining golden glass houses, terraces and hanging green gardens. {ONE}. Exactly one rod. {NOWRITE}. Very wide view.",
  "The small figure holds the rod against the wall and stands still. The rod stays straight. Exactly one man." + FR)
P('D16b', "{EMPTY}. {CITY}. It is seen from far away across a wide, green, flowering plain in clear morning light, exactly as wide as it is high. {NOPEOPLE}. Very wide view.")
P('D17a', "Close view: a strong hand from a white sleeve holds {ROD}, against the clear edge of a very thick wall of pale-green jasper. {HANDS}: exactly one hand. {NOWRITE}: no marks and no numbers.")
P('D18a', "{EMPTY}. A high, smooth city wall of clear, pale-green, transparent jasper, and behind and above it rise tier over tier many plain houses, terraces and arches of pure gold as clear as glass, shining through one another, with hanging green gardens between them; clear morning light, green grass at the foot of the wall. {NOPEOPLE}. {NOWRITE}.")
P('D19a', "Close view of exactly four broad, flat layers of polished precious stone, one above the other: pale-green jasper, deep blue sapphire, milky grey-blue chalcedony and dark green emerald. {NOPEOPLE}. {NOWRITE}. Clear light.")
P('D20a', "Close view of exactly four broad, flat layers of polished precious stone, one above the other: red-and-white banded sardonyx, deep red carnelian, golden-yellow chrysolite and sea-green beryl. {NOPEOPLE}. {NOWRITE}. Clear light.")
P('D20b', "Close view of exactly four broad, flat layers of polished precious stone, one above the other: honey-yellow topaz, apple-green chrysoprase, orange-red jacinth and violet amethyst. {NOPEOPLE}. {NOWRITE}. Clear light.")
S('D21a', "{EMPTY}. {GATEP}, seen from in front and very near; its white, rounded surface shimmers softly, and golden light comes through the opening. {NOPEOPLE}. {NOWRITE}. Medium-wide view.",
  "The gate stands quite still and wide open; a very soft shimmer goes over the pearl." + HO)
P('D21b', "{EMPTY}. {STREET}, empty, leading straight toward a far, golden-white light, which it mirrors. {NOPEOPLE}. {NOWRITE}. Wide view.")
S('D22a', "On a wide, open, bright square of clear gold, where no building stands, {LAMB}, stands in the middle of a great, calm, golden brightness; {SAINTS}, kneel round it at a distance. Exactly one lamb. {FORMLESS}. {NOTANIMAL}. Wide view.",
  "The Lamb stands quite still; the people kneel and look at it." + HO + " Exactly one lamb." + FR)
S('D23a', "Close view of {LAMB}, standing and shining softly from within like a clear lamp that lights the golden street and the walls round it. Exactly one lamb. {NOTANIMAL}. {NOPEOPLE}.",
  "The Lamb stands quite still and looks at us; its soft light stays exactly as it is painted. Its mouth stays closed. Exactly one lamb.")
S('D24a', "In clear, golden light a long line of {PEOPLEW}, in the clothes of many lands, goes up a green height toward {GATEP}, seen from behind; some kings among them carry plain golden bowls. {NOWRITE}. Wide view.",
  "The people walk slowly on toward the open gate, seen from behind the whole time. No one turns round." + AIR + SKY)
S('D24b', "Three kings of different nations, a dark-skinned king in a yellow robe, a light, red-bearded king in a blue cloak and an East Asian king in a green robe, kneel side by side at an open, bright gateway and set down their golden circlets. {THREE}. {NOWRITE}. Medium view.",
  "The three kneel still, their hands on the circlets on the ground. Exactly three men. Lips stay closed." + HO + FR)
P('D25a', "{EMPTY}. {GATEP}. It stands wide open in endless, clear day, seen from in front and near; the wall fills the whole background to both edges, and through the opening a bright golden street with green trees is seen. Soft light lies on the flowering meadow before it. {NOPEOPLE}. Wide view.")
S('D26a', "Inside a bright golden street {PEOPLEW}, in the clothes of many lands, bring in what is best among them: woven cloths, fruit, a harp, a child on a father's shoulders, and are welcomed by people in white robes. {NOWRITE}. {NOHALO}. Medium-wide view.",
  "The people stand together and greet one another by the hands. Everyone stays where he stands. Lips stay closed." + FR, 'I')
P('D27a', "Close view: one great book roll lies open on a plain white stone, shining softly golden, and before it stands {LAMB}. Exactly one lamb. {NOTANIMAL}. {NOWRITE}: the sheet is quite blank. {NOPEOPLE}.")

# ===== E: 22:1-5 the river and the tree of life
S('E01a', "{ANGELH}, points with his open hand, and {JOHN_OLD}, beside him looks in wonder at {RIVER}, which flows toward them down the middle of a golden street from a great, golden-white, formless light. {TWO}. {FORMLESS}. Wide view.",
  "The angel keeps his hand stretched out; the old man looks. The clear water flows quietly. Exactly two people. Lips stay closed." + HO + FR)
P('E01b', "{EMPTY}. {RIVER}, springs forth out of one great, high, golden-white, formless brightness and flows broad and quiet toward us between green, flowering banks and high walls of clear golden glass. {FORMLESS}. No throne, no chair and no mountain is seen. {NOPEOPLE}. Wide view.")
S('E02a', "{EMPTY}. In the middle of {STREET}, flows {RIVER}, and on its two banks stands {TREE}, on the left bank and on the right bank, their crowns meeting over the water. {NOPEOPLE}. Wide view.",
  "The clear water flows quietly; the leaves tremble a very little. Nothing falls.")
P('E02b', "Close view of a branch of the tree of life with deep green leaves and many different ripe fruits side by side, crimson, golden, violet, pale green, amber, each kind different. {NOPEOPLE}. Clear golden light.")
S('E02c', "Close view: the dark-skinned hand of an old man and the light hand of a woman lay one fresh, green leaf on the scarred forearm of a third person. {HANDS}: exactly three hands. {NOBLOOD}. Soft light.",
  "The hands lay the leaf on the arm and rest there. The leaf stays the same size. Exactly three hands.", 'I')
S('E02d', "Under a great, green tree at a clear river men of two nations that were enemies, a bearded man in a red cloak and a clean-shaven man in a grey one, hold each other by the forearms, reconciled. {TWO}. {EMPTYH}. Medium view.",
  "The two hold each other by the forearms from the first frame to the last and look at one another. Exactly two men. Lips stay closed." + FR, 'I')
S('E03a', "{SAINTS}, a great multitude, kneel on a floor of clear gold on both sides of {RIVER}, and worship before a great, golden-white, formless light, in front of which {LAMB}, stands. Exactly one lamb. {FORMLESS}. Very wide view.",
  "The people kneel still with bowed or lifted faces." + HO + " Exactly one lamb." + FR)
S('E04a', "Close view of five faces side by side, an old man, a girl of ten, a dark-skinned woman, an East Asian man and a young man, all in white robes, looking straight at something wonderful in front of them, out of the picture, their faces bright with clear light, full of love. Exactly five people. {NOHALO}. {NOWRITE}: nothing is written on their foreheads. {CITYBG}.",
  "The five look straight ahead and hardly breathe; joy comes into their eyes. Exactly five people. Lips stay closed." + EYES + FR)
S('E05a', "{SAINTS}, old and young, walk and sit together by a clear river under green trees in endless, clear, golden day; children play at the water. No lamp, no sun disc. {NOHALO}. Wide view.",
  "The people talk quietly with one another; the children sit at the water. Everyone stays where he is." + WA + FR)
P('E05b', "Close view: a small, plain, old clay oil lamp stands, gone out and no longer needed, on a clear golden sill in full, clear daylight. {NOPEOPLE}. {NOWRITE}.", 'I')

# ===== F: 22:6-21 'I am coming soon'
S('F06a', "{ANGELH}, stands on the left before {JOHN_OLD}, on the right, and speaks to him with great earnestness, one hand on his own breast. {TWO}. {CITYBG}. Medium view.",
  "The angel speaks calmly, his hand resting on his breast; the old man listens with closed lips. Exactly two people." + LIPS + EYES + FR)
S('F07a', "Close view of {JESUS_R}, looking straight at us, alive and near, speaking a promise. {ONE}. {DARKV}.",
  "He speaks one short sentence and looks straight at us." + LIPS + GL + FR)
P('F07b', "Close view of two hands holding one closed, plain parchment scroll against a brown wool tunic. {HANDS}: exactly two hands. {NOWRITE}.")
S('F08a', "{JOHN_OLD}, on the right, has fallen on his knees and bows his face to the ground before the feet of {ANGELH}, on the left. {TWO}. {CITYBG}. Medium-wide view.",
  "The old man stays bowed on his knees; the angel stands still. Exactly two people. Lips stay closed." + FR)
S('F09a', "{ANGELH}, bends down on the left with one hand lifted in refusal and with the other draws {JOHN_OLD}, on the right, up by the arm; he looks at him like a brother. {TWO}. {CITYBG}. Medium view.",
  "The angel speaks and holds the old man by the arm, who lifts his head. Exactly two people." + LIPS + EYES + FR)
P('F09b', "{ANGELH}, and {JOHN_OLD}, kneel side by side, seen from behind, before a great, golden-white, formless light. {TWO}. {FORMLESS}. Wide view.", 'I')
S('F10a', "Close view: a long, open papyrus scroll on a flat rock; the thin, old hand of a man lies beside it; a stick of dark-red sealing wax lies unused next to it. {HANDS}: exactly one hand. {NOWRITE}: the sheet is seen at a slant and is blank.",
  "The old hand rests beside the scroll; the edge of the sheet stirs a little in the wind. Exactly one hand.")
P('F11a', "Two roads part at a plain stone in grey light: on the left a man in a dark cloak walks away into darkness, on the right a woman in a white robe walks toward clear morning light; both seen from behind. {TWO}. {NOWRITE}. Wide view.", 'I')
S('F12a', "{JESUS_R}, comes toward us through clear, golden morning light, one open hand held out. {ONE}. {CITYBG}. Medium-wide view.",
  "He takes one slow, quiet step toward us, his open hand held out." + GL + " Exactly one man. The robe hangs still." + FR)
P('F13a', "{EMPTY}. One immense, still dawn: on the left the deep, starry dark of the beginning, on the right the clear, golden light of endless day, and both are one sky. {FORMLESS}. Very wide view.", 'I')
S('F14a', "At a clear, shallow river a man, a woman and a child wash long, plain, white robes, kneeling at the water, glad; behind them on a green height {GATEP}, stands open. {THREE}. {NOHALO}. Medium-wide view.",
  "The three hold the white cloth in the clear water and look at one another. Exactly three people. Lips stay closed." + WA + FR)
S('F14b', "{SAINTS}, about ten of them, go in through {GATEP}, seen from behind; through the opening the crown of a great, green tree full of fruit is seen. {NOWRITE}. Wide view.",
  "The people walk slowly on through the gate, seen from behind the whole time. No one turns round." + HO)
P('F15a', "{EMPTY}. Outside, far from a small, shining light on the horizon: a cold, black, stony waste in the night, in which a few half-wild, thin dogs stray. Wide view.")
S('F16a', "{JESUS_R}, stands facing us on a dark height before daybreak; low in the deep-blue sky beside him stands one single, clear, small, bright star. {ONE}. Medium-wide view.",
  "He stands still and speaks quietly." + LIPS + GL + " The one star stays exactly where it is and as small as it is." + SKY + FR)
P('F16b', "{EMPTY}. One single, clear, small, bright star stands low in a deep-blue sky before daybreak over the dark, quiet hills of Judea. Only one star in the whole sky, a tiny point without rays. Wide view.")
S('F17a', "In {HOUSEA}: {PEOPLEA}, about ten of them, stand close together with lifted faces and open, stretched-out hands, calling with great longing. {NOHALO}. {EMPTYH}. Medium view.",
  "They stand still with lifted hands and call softly. The small lamp flame stays small." + LIPS + FR)
S('F17b', "At a clear spring between white rocks a woman in a white robe holds out a plain clay cup of clear water toward us with a warm, inviting look. {ONE}. {NOHALO}. Morning light. Medium view.",
  "She holds the cup out toward us and keeps it; the water stays in the cup. Exactly one woman. Lips stay closed." + EYES + FR)
S('F17c', "A tired, dusty man of about fifty has come and drinks with both hands from a plain clay cup at a clear spring; beside him others come up the path, old and young. {NOHALO}. Morning light. Medium-wide view.",
  "He holds the cup at his lips and drinks; the others stand on the path. Everyone stays where he is." + FR)
S('F18a', "{JOHN_OLD}, sits on the rock of the island, both hands laid flat and protecting on the closed scroll on his knees, and looks straight at us in deep earnest. {ONE}. {ROCKBG}. {NOWRITE}. Medium-close view.",
  "He speaks slowly and earnestly, his hands quite still on the scroll. Exactly one man." + LIPS + EYES + FR)
P('F19a', "Close view: a knife lies beside a plain parchment scroll on dark stone; the scroll is whole and uncut, and a clear light falls on it from above. {NOPEOPLE}. {NOWRITE}.", 'I')
P('F19b', "{EMPTY}. Seen from far outside in the dark: on the horizon the small, shining, square city and beside it one great, green tree in clear light. Very wide view.", 'I')
S('F20a', "Very close view of the face of {JESUS_R}, looking straight at us with infinite love, a promise on his lips. {ONE}. {DARKV}.",
  "He speaks one short sentence and looks straight at us." + LIPS + GL + FR)
S('F20b', "{JOHN_OLD}, stands on the highest rock of {PATMOS}, at daybreak, both arms stretched out toward the light in the east, his face full of longing. {ONE}. {NOHALO}. Wide view.",
  "He stands with stretched-out arms and speaks a short prayer. Exactly one man." + LIPS + SKY + FR)
S('F21a', "In {HOUSEA}: {PEOPLEA}, sit and stand together after the reading; the reader has closed the scroll, an old woman blesses a young slave with her hand on his head; warm, first morning light falls in through the open door. {NOWRITE}. Medium-wide view.",
  "The old woman's hand rests on the young man's head and stays there; the others are quiet. Lips stay closed." + FR, 'I')
P('F21b', "{EMPTY}. A wide, green earth and a calm, golden sky at the first moment of morning, all still, all well. No sun disc. {FORMLESS}. Very wide view.", 'I')

NOTES = [
 "Text: Revelation 20:1 to 22:21, complete, one beat per verse, cut from the BSB by program (pipeline/author.py). 22:8: the local BSB snapshot misprints one word ('amd'); that word is left out (ellipsis on screen), restore it if the snapshot is corrected.",
 "Speakers: JN John (all narration of the book, as in s10e01a; also the unquoted words 22:18-19 and 'Amen. Come, Lord Jesus!'); VC the loud voice from the throne (21:3-4); G the One seated on the throne (21:5-8); AN the angel (21:9, 22:6, 22:9-11); JS Jesus (22:7, 22:12-13, 22:16, 22:20); SB the Spirit and the bride; HR the one who hears.",
 "Still ids: A = 20:1-6, B = 20:7-15, C = 21:1-8, D = 21:9-27, E = 22:1-5, F = 22:6-21, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. Lean unit (budget): things and places have no clip.",
 "RULE of the unit notes: what John says he saw is painted and no interpretive school is chosen. The thousand years are not dated or explained; Gog and Magog are not identified with any people; 'soon' is spoken as written.",
 "God on the throne is never a figure: only light (20:11, 21:3-6, 22:1-3). 'They will see His face' (22:4) is painted on the faces of those who look. The Lamb is REF-LAMB of s10e01b, Jesus in glory REF-JESUS-GLORY of s10e01a, the dragon that of s10e01c.",
 "20:4 'beheaded': the witnesses are shown whole and alive. 20:10 and 20:14-15: the lake is seen from far away; no person is seen in it. Death and Hades are two empty, black cloaks (I). 21:8 and 22:15 lists of sins are things left behind and an empty waste, not people.",
 "The city is as the text measures it: foursquare, about as high as it is wide, jasper wall, pearl gates, clear gold; that its houses rise in tiers is the painter's reading, since the text names the measures but not the shape (I). A plain cube was tried and looked like a block of metal. The names on gates and foundations and the measures are spoken and not painted (no lettering in pictures). The twelve foundation stones are painted in the order of 21:19-20, four at a time; what some of the ancient stone names meant is uncertain (I).",
 "22:2 the tree of life stands on both banks, as the BSB words it. 22:18-19 the warning is pictured by an uncut scroll.",
]
finish(ID, "All Things New", "Revelation 20-22", C, B, VO, NOTES, ["Every spoken word is Scripture: Revelation 20 to 22, complete except one misprinted word of 22:8.", "The imagery is artistic interpretation."], a['style'].replace("Judea and Galilee in the first century, two thousand years ago: where people are described they are Jewish people of that land, fully dressed in simple tunics and mantles of wool or linen; no person", "A vision seen in the first century, two thousand years ago: all people are fully dressed in simple tunics, mantles or long robes; no person"))
