#!/usr/bin/env python3
"""Builds episodes/s04e01a/episode.json (Joshua 1-6, selected; a LITE unit). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e01a'; k = L('s05e01b')
C = {'JOSHUA': json.load(open('episodes/s03e05g/cast.json'))['JOSHUA_70'], 'ARK': k['characters']['ARK']}
C['RAHAB'] = {"name": "Rahab", "ref": "refs/REF-RAHAB.jpg", "voice": "af_heart", "desc": "Rahab of Jericho, a mature adult Canaanite woman of about thirty-five with olive-brown skin, a strong, clever face with high cheekbones, a firm jaw, fine lines beside her eyes and dark, watchful eyes, thick black hair pinned up under a head shawl of dull saffron-yellow linen, wearing an ankle-length, long-sleeved, high-necked dress of brick-red wool with a dark-blue woven belt, and leather sandals"}
C['SPY1'] = {"name": "the first spy", "ref": "refs/REF-SPY-JERICHO-1.jpg", "voice": "am_puck -1", "desc": "the first spy, an Israelite man of about twenty-eight, tall and lean, with warm olive-brown skin, a long face with a straight nose and calm brown eyes, short curly black hair and a short black beard, wearing a knee-length long-sleeved tunic of dull green wool, a dark-brown mantle, a plain leather belt and leather sandals; no weapon"}
C['SPY2'] = {"name": "the second spy", "ref": "refs/REF-SPY-JERICHO-2.jpg", "voice": "am_eric", "desc": "the second spy, an Israelite man of about twenty-five, short and sturdy, with warm olive-brown skin, a round, quick face with a broad nose and bright dark eyes, cropped brown hair and a thin brown beard, wearing a knee-length long-sleeved tunic of ochre-yellow wool, a grey mantle, a plain leather belt and leather sandals; no weapon"}
B = {
 "ONE": "Exactly one person in the picture, no one else", "TWO": "Exactly two people in the picture, no one else", "THREE": "Exactly three people in the picture, no one else", "FOUR": "Exactly four people in the picture, no one else",
 "HANDS": "Only hands and forearms are in the frame, no faces", "NOPEOPLE": "No people and no human figures anywhere, not even small or far away",
 "NOHALO": "No halo, no rays and no glow around any person", "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 "SHEETBG": "The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other people anywhere",
 "NOGORE": "No blood, no wounds and no dead bodies anywhere", "GRAVE": "Every face is serious, every mouth is closed, nobody smiles",
 "HEBREWS": "Israelites: men with warm olive-brown skin, curly dark hair and full dark beards, in knee-length tunics of rough wool in undyed cream, brown and grey, and women in ankle-length long-sleeved wool dresses of dull red, brown and grey-blue with plain linen head scarves",
 "HOST": "an immense multitude of Israelites on foot, men, women, children and old people in simple wool clothes of cream, brown, grey and dull red, with loaded donkeys, sheep and goats among them",
 "CAMP": "the camp of Israel: a great many low tents of brown and grey wool cloth pitched on a green plain, reaching far into the distance",
 "CAMPBG": "Behind there are only low brown and grey wool tents, far off and out of focus: no walls, no buildings",
 "TROOPS": "Israelite fighting men, bearded men with curly dark hair in knee-length tunics of rough undyed cream, brown and grey wool, with bronze-headed spears held upright and plain oblong hide shields; no helmets, no armour",
 "PRIESTS": "Levitical priests, bearded Israelite men in plain ankle-length tunics of white linen with woven sashes and plain white linen headbands, barefoot",
 "JERICHO": "Jericho, one small, compact Canaanite city on a low mound in a wide green plain, ringed by one very high, thick, continuous wall of yellow-brown mud brick on a base of rough stones, with a flat top, crowded flat-roofed mud-brick houses behind it and a few date palms outside; no arches, no domes, no pointed towers",
 "WALLBG": "Behind there is only a high, plain wall of yellow-brown mud brick, out of focus",
 "RROOM": "a plain room in a mud-brick house with bare clay-plastered walls, a low ceiling of wooden poles, a woven mat and a few clay jars; the only lamp is one tiny, flat, open clay bowl with a small bare flame; no glass, no tall lamp, no chairs",
 "RROOMBG": "Behind there is only a bare clay-plastered wall in dim light, out of focus",
 "ROOF": "a flat mud-brick roof with a low parapet, on which long bundles of dry flax stalks lie in high heaps",
 "GUARDSJ": "soldiers of Jericho, black-bearded Canaanite men in knee-length kilts and tunics of dark-red and tan wool, with bronze-headed spears and small round hide shields; no helmets",
 "KINGJ": "the king of Jericho, a heavy Canaanite man of about fifty with a curled, square black beard, a plain gold band round his head and an ankle-length robe of dark purple wool with a fringed border",
 "HILLS": "steep, bare, pale limestone hills with dark caves",
 "JORDANF": "the river Jordan in flood, a wide, brown, full river between flooded reeds and willows on a green plain",
 "BED": "the dry bed of the river Jordan, a broad road of pale stones and firm sand between two green, reed-grown banks, with no water in it at all",
 "HORN": "a ram's horn, one plain, curved, ridged animal horn, brown and cream, no longer than a forearm",
 "COMMANDER": "a tall man in a plain, pale, ankle-length linen robe, seen only from behind, a drawn bronze sword held upright in his right hand, its dull golden-brown, leaf-shaped blade running straight into a plain wooden grip without any cross-guard, his head covered with a plain pale cloth, so that his face is never seen; no wings, no halo, no armour",
}
VO = {"G": "bm_george -2", "JO": "am_fenrir", "KJ": "bm_fable -2", "RP": "am_echo", "RA": "af_heart", "SP": "am_puck -1", "CM": "bm_daniel"}
J = 'JOS'
def R(c, x, y, who): return {(J, c, v): who for v in range(x, y + 1)}
SP = {**R(1, 1, 9, 'G'), (J, 2, 1): 'JO', (J, 2, 2): 'RP', (J, 2, 3): 'KJ', **R(2, 4, 13, 'RA'), (J, 2, 14): 'SP', **R(2, 17, 18, 'SP'), (J, 2, 21): 'RA', (J, 2, 24): 'SP', (J, 3, 5): 'JO', (J, 3, 6): 'JO', **R(4, 1, 3, 'G'), **R(4, 20, 22, 'JO'),
      (J, 5, 13): 'JO', (J, 5, 14): ['CM', 'CM', 'JO'], (J, 5, 15): 'CM', **R(6, 1, 5, 'G'), (J, 6, 10): 'JO', **R(6, 14, 17, 'JO'), (J, 6, 22): 'JO'}
W = beats([(J, 1, 1, 3), (J, 1, 5, 6), (J, 1, 9, 9)], SP)
W += beats([(J, 2, 1, 6), (J, 2, 8, 15), (J, 2, 17, 18)], SP)
W += beats([(J, 2, 21, 21), (J, 2, 23, 24), (J, 3, 5, 6), (J, 3, 14, 17), (J, 4, 1, 3), (J, 4, 8, 8), (J, 4, 18, 18), (J, 4, 20, 22)], SP)
W += beats([(J, 5, 13, 15), (J, 6, 1, 5), (J, 6, 10, 11), (J, 6, 14, 17)], SP)
W += beats([(J, 6, 20, 23), (J, 6, 25, 25), (J, 6, 27, 27)], SP); print('spoken words', W)
FR = " Nobody enters the picture and nobody leaves it; no new person, animal or thing appears. Nobody turns to look at the viewer and nobody smiles. Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted."
LP = " His lips barely part and no teeth show."
def M(i, prompt, motion, tag='T'): S(i, prompt, motion + FR, tag, 5)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
def sheet(i, key): REF(i, "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. Hands empty, lips closed. {SHEETBG}." % key)
sheet('REF-RAHAB', 'RAHAB'); sheet('REF-SPY-JERICHO-1', 'SPY1'); sheet('REF-SPY-JERICHO-2', 'SPY2')

# ===== A: Joshua 1
P('A01a', "Before sunrise: {CAMP}, below a high, bare, dark mountain ridge; a single star over the ridge. {NOPEOPLE}. Very wide view.")
M('A01b', "{JOSHUA}, stands alone on a hillock above a wide river plain at first light and listens, his head a little bowed. {ONE}. {NOHALO}. Medium-wide view.", "He stands still and breathes; only his chest rises and falls. Exactly one man.")
P('A02a', "A plain, old wooden shepherd's staff lies alone on a folded charcoal-grey mantle with one broad crimson stripe, on a flat stone in grey morning light. {NOPEOPLE}. Close view.", 'I')
P('A02b', "Seen from high above at sunrise: {JORDANF}, winds through a green plain, and beyond it rises a land of hills and valleys in golden haze. {NOPEOPLE}. Very wide view.")
P('A03a', "Close view of two strong feet in worn leather sandals standing on dry earth and young grass, the hem of a cream tunic above them. Only the feet and the hem, no face.")
M('A05a', "Close view of {JOSHUA}, his face lifted a little in soft morning light, troubled and listening, his lips closed. {ONE}. Behind him only pale sky, out of focus. {NOHALO}.", "He stands still like a portrait; only his eyes move a little. The light does not change. Exactly one man.")
P('A06a', "{FORMLESS}: soft golden-white light lies over range after range of green hills, vineyards and valleys. {NOPEOPLE}. No sun disc. Very wide view.")
M('A09a', "{JOSHUA}, on one knee on the hillock, his hand closed firmly round the grip of his sheathed sword at his belt, looks up with new courage, his lips closed. {ONE}. {NOHALO}. Early light. Medium view.", "He draws a deep breath and his shoulders straighten a little. The sword stays in its sheath. Exactly one man.")

# ===== B: Joshua 2
M('B01a', "In a dim tent of brown wool cloth: {JOSHUA}, in the middle, speaks low to {SPY1}, on the left, and {SPY2}, on the right. {THREE}. {GRAVE}. Medium view.", "The older man speaks quietly; the two young men listen and do not move. Exactly three men." + LP)
P('B01b', "Late afternoon: {JERICHO}, far off across fields of ripe barley; on the path two small men in dark mantles, seen from behind, walk toward it. {TWO}. Wide view.")
M('B01c', "In a narrow mud-brick lane at dusk {RAHAB}, stands at her open house door and lets in {SPY1}, and {SPY2}, who look over their shoulders. {THREE}. Medium view.", "The woman stands still at the door and looks at the two men; the men stand still. Exactly three people.")
M('B02a', "In a plain hall of mud brick with bare plastered walls {KINGJ}, sits on a wooden chair, and a bearded man in a brown tunic bends before him and reports. {TWO}. {GRAVE}. Medium view.", "The standing man speaks low; the king's hand closes on the arm of his chair. Exactly two men.")
M('B03a', "In a dark lane by the light of one small torch three {GUARDSJ}, stand before a closed wooden house door; the first has lifted his fist to knock. {THREE}. Medium view.", "The three men stand before the door; the first keeps his fist lifted. The flame stays small. Exactly three men.")
M('B04a', "{RAHAB}, stands in her half-open house door, lit from the left by torchlight, and answers men outside the picture on the left with a calm face and one open hand. {ONE}. Medium-close view.", "She speaks calmly, her open hand still. Exactly one woman. Her lips barely part.")
P('B05a', "Seen from inside the city at nightfall: two men in dark-red kilts push shut the heavy wooden leaves of a city gate, a plain square opening under one straight beam in a high mud-brick wall; outside lies an empty road in blue dusk. {TWO}. Medium-wide view.")
M('B06a', "By night on {ROOF}: {RAHAB}, bends down and lays an armful of flax stalks over {SPY1}, and {SPY2}, who lie flat between the bundles so that only their faces are still seen. {THREE}. Moonlight. Medium view.", "She lays the stalks down and holds them there; the two men lie completely still. Exactly three people.")
M('B08a', "By night on {ROOF}: {RAHAB}, comes up a wooden ladder and looks across the roof, a small clay lamp in her hand; the lights of the city are out. {ONE}. Moonlight. Medium-wide view.", "She stands still on the ladder; the small flame stays small. Exactly one woman.")
M('B09a', "By night on {ROOF}: {RAHAB}, kneels on the left and speaks earnestly to {SPY1}, and {SPY2}, who sit opposite her on the right among the flax. {THREE}. Moonlight. {GRAVE}. Medium view.", "The woman speaks low; the two men listen and do not move. Exactly three people.")
M('B09b', "Close view of {RAHAB}, by moonlight, speaking with awe, her eyes wide and earnest. {ONE}. Behind her only a dark night sky, no moon. {NOHALO}.", "She speaks quietly. Her head stays as it is painted. Exactly one woman. Her lips barely part.")
P('B10a', "Painted as something told, pale and hazy: a broad road of dry sand runs between two high, sheer, smooth walls of dark blue-green water that stand upright like cliffs of glass, and far down the road goes {HOST}, tiny, with their backs to us. Very wide view.")
P('B10b', "Close view of {SPY1}, listening in astonishment, his lips closed, moonlight on his face. {ONE}. Behind him only dark heaps of flax and night sky. {NOHALO}.", 'I')
M('B11a', "By dim lamplight in {RROOM}: four Canaanite townspeople, two men and two women in dull red and brown wool, sit pressed together against the wall with frightened faces. {FOUR}. Medium view.", "The four people sit still and stare ahead; only their breathing moves. Exactly four people.", 'I')
P('B11b', "{RAHAB}, seen from behind on a flat roof at night, small, looks up at a great, wide sky full of small stars over the dark plain. {ONE}. Wide view.")
M('B12a', "Close view of {RAHAB}, pleading, both her hands held together before her breast, her eyes full of worry, no tears. {ONE}. {RROOMBG}.", "She speaks earnestly, her hands staying together. Exactly one woman. Her lips barely part.")
M('B13a', "In {RROOM}: an old Canaanite father with a white beard, an old mother in a brown shawl, two grown sons and a daughter sit round a low mat and eat bread together. Exactly five people. Medium view.", "The five people sit still; the old mother slowly breaks a piece of bread. Exactly five people.", 'I')
M('B14a', "Close view of {SPY1}, and {SPY2}, side by side; the taller one has laid his flat hand on his own breast as an oath. {TWO}. Dark night sky behind them. {GRAVE}.", "The taller man speaks low, his hand on his breast; the other listens. Exactly two men." + LP)
M('B15a', "By night, seen from outside and below: a very high, plain mud-brick wall; from one small, square window high in it a man in a dull green tunic hangs on a thick rope and climbs down; a woman in a yellow head shawl leans out above and holds the rope. {TWO}. Moonlight. Wide view.", "The man hangs still on the rope, both hands holding it; the woman holds the rope. Exactly two people.")
M('B17a', "By night at the foot of a high mud-brick wall {SPY1}, and {SPY2}, stand close to the wall, look up and speak softly to someone above, outside the picture. {TWO}. Moonlight. Medium view.", "The two men look up; the taller one speaks softly. They stay where they stand. Exactly two men." + LP)
P('B18a', "Close view: a man's hand from a dull green sleeve holds up a thick cord twisted of scarlet thread. {HANDS}: exactly one hand. Dark blue night behind.")
M('B21a', "Seen from inside a dim room in the first grey light: {RAHAB}, ties a scarlet cord to a wooden bar across a small, square window opening. {ONE}. Medium view.", "Her hands rest on the knot of the red cord and draw it tight; the cord keeps its place. Exactly one woman.")
P('B21b', "Morning light on a very high mud-brick city wall; high up in one small, square window hangs one scarlet cord, the only red thing in the picture. {NOPEOPLE}. Wide view from below.")
P('B23a', "{SPY1}, and {SPY2}, seen from the side, come down a stony path out of {HILLS}, toward a green river plain. {TWO}. Clear daylight. Wide view.")
M('B24a', "Before a brown wool tent {SPY1}, and {SPY2}, dusty and glad, stand on the left and report to {JOSHUA}, who stands on the right with folded arms and listens. {THREE}. {CAMPBG}. Medium view.", "The taller young man speaks and points behind him with one hand; the older man listens. Exactly three men." + LP)

# ===== D: Joshua 3
M('D05a', "{JOSHUA}, stands on a low rock and speaks to a crowd of {HEBREWS}, seen from behind, one hand lifted. {CAMPBG}. {NOHALO}. Evening light. Wide view.", "He speaks, his lifted hand still; the crowd stands still with its back to us.")
M('D06a', "Seen from the side: exactly four {PRIESTS}, two in front and two behind, carry {ARK}, on its two long poles on their shoulders across a green plain from left to right. {FOUR}. {NOHALO}. Clear morning light. Medium-wide view.", "The four men stand in mid-step under the poles; the golden chest stays level and still. Exactly four men.")
P('D14a', "Seen from behind and above: far ahead, small, white-robed men carry a golden chest toward a wide river; at a great distance behind them comes {HOST}, all with their backs to us. Morning light. Very wide view.")
P('D15a', "{JORDANF}, seen from the bank: swift, heavy brown water up to the roots of the willows, beside it a field of ripe golden barley. {NOPEOPLE}. Wide view.")
P('D15b', "Close view, low over the ground: the bare feet of two men and the hems of white linen tunics at the very edge of brown water; the first foot has just touched the water. Only feet and hems, no faces.")
P('D16a', "Far up a river valley the whole river stands still in one high, sheer, smooth wall of dark brown-green water from bank to bank, upright like a cliff of glass, not a wave, no foam, no crest, no falling water; before it lies {BED}. {NOPEOPLE}. No dam, no stones in the wall. Very wide view.")
P('D16b', "{BED}. A last thin thread of water runs away between the stones into the distance. {NOPEOPLE}. Wide view along the bed.")
P('D17a', "In the middle of {BED}: exactly four {PRIESTS}, stand firm with {ARK}, on their shoulders. {FOUR}. {NOHALO}. Medium-wide view.")
M('D17b', "Seen from above: across {BED}, streams {HOST}, from the right bank to the left bank in a broad column; at a wide distance in the middle, small, four men in white stand with a golden chest. Very wide view.", "The tiny people walk slowly on from right to left in the direction they already face; the four men in white stand still.")
M('D17c', "On {BED}: an Israelite mother with a child on her arm, a boy leading a goat and an old man with a stick walk toward us over the pale stones and look about them in wonder. {FOUR}. Medium view.", "The four people stand and look about them in wonder; only their heads move a little. Exactly four people.", 'I')

# ===== E: Joshua 4
M('E01a', "On a green river bank {JOSHUA}, stands and listens with bowed head; behind him, far off, the last people climb out of a dry river bed. {NOHALO}. Medium view.", "He stands still and listens. The people far behind are a still painting.")
P('E02a', "Twelve Israelite men, bearded, in tunics of cream, brown, grey, green and ochre, stand side by side in one single straight row, six on the left and six on the right with a gap in the middle, none hidden behind another. Exactly twelve men. A dry river bed behind. {GRAVE}. Wide view.")
M('E03a', "On {BED}: a strong bearded man in a brown tunic bends down and lifts a big, rounded grey stone from the ground with both arms. {ONE}. Medium view.", "He holds the big stone in both arms against his chest and breathes. Exactly one man.")
M('E08a', "Seen from the side: six bearded Israelite men in cream, brown and grey tunics walk one behind another up a green bank from left to right, each with one big, rounded stone on his shoulder. Exactly six men. Clear light. Wide view.", "The six men walk one slow step on, seen from the side the whole time; every stone stays on its shoulder. Exactly six men.")
P('E18a', "Seen from the bank: {JORDANF}, runs again, brown and full over its banks, where the dry bed was; on the near side, small, four men in white with a golden chest have just come up onto the grass. Wide view.")
P('E20a', "On a green plain at evening twelve big, rounded grey stones stand set up on the ground in one ring, each separate from the next, exactly twelve stones; low wool tents far behind. {NOPEOPLE}. Seen a little from above. Wide view.")
M('E21a', "{JOSHUA}, stands beside a heap of big rounded river stones, one hand on the topmost, and speaks to {HEBREWS}, who sit on the grass before him, seen from behind. {NOHALO}. Evening light. Medium-wide view.", "He speaks, his hand resting on the stone; the people sit still with their backs to us." + LP)
M('E22a', "Many years later: an old white-bearded Israelite grandfather and a small boy stand hand in hand before big, moss-grown, rounded stones; the boy points at them and looks up at the old man. {TWO}. A river plain behind. Medium view.", "The boy keeps his arm stretched out; the old man looks down at him and speaks quietly. Exactly two people.", 'I')

# ===== F: Joshua 5
M('F13a', "At dusk {JOSHUA}, stands alone on a path before the plain of Jericho and looks up, startled, his hand at the grip of his sheathed sword; far behind him a long, high mud-brick wall. {ONE}. {NOHALO}. Medium-wide view.", "He stands still and stares ahead; his hand stays on the grip. The sword stays in its sheath. Exactly one man.")
M('F13b', "{COMMANDER}, stands on the left on open ground; facing him on the right, some steps away, stands {JOSHUA}, looking at him. {TWO}. {NOHALO}. Dusk, a pale evening sky. Medium-wide view.", "The two men stand still; the sword stays upright. The robe hangs still. Neither takes a step. Exactly two men.")
P('F14a', "Close view: one strong hand from a pale linen sleeve holds a long, straight, plain bronze sword upright against a dusky evening sky. {HANDS}: exactly one hand. No glow, no fire on the blade.")
M('F14b', "{JOSHUA}, lies face down on the ground on the right, his forehead on the earth and his arms stretched out before him; on the left only the hem of a long pale linen robe and the point of a lowered sword are seen. {NOHALO}. Dusk. Medium view, from low down.", "The man on the ground lies completely still; only his back rises and falls with his breath.")
P('F15a', "Close view: a man's weathered hands loosen the strap of a worn leather sandal from his bare foot on dusty ground, a fold of rust-red cloak beside it. {HANDS}: exactly two hands and one foot.")
M('F15b', "{JOSHUA}, kneels barefoot on the bare earth, his head bowed, his empty sandals beside him. {ONE}. {NOHALO}. Deep blue dusk. Medium view.", "He kneels still with bowed head and breathes. Exactly one man.")

# ===== G: Joshua 6
P('G01a', "{JERICHO}. Its one gate is shut fast with heavy wooden leaves; the fields and roads round it lie empty. {NOPEOPLE}. Hard midday light. Wide view.")
M('G01b', "Three {GUARDSJ}, stand on top of a high mud-brick wall behind a low parapet and stare out, afraid, over the plain. {THREE}. Medium view.", "The three men stand still and stare out; one grips the parapet. Exactly three men.")
M('G02a', "{JOSHUA}, stands on a low hill and looks across the plain at {JERICHO}, far off. {ONE}. {NOHALO}. Morning light. Seen from behind at a slant. Wide view.", "He stands still and looks at the far city. Exactly one man.")
P('G03a', "Seen from high above like a map: {JERICHO}, in the middle, and round it, at some distance from the wall, one long, thin line of tiny people that runs all the way round the city in a ring. Clear daylight. Very wide view.")
P('G04a', "Seen from the side: seven {PRIESTS}, walk one behind another from left to right, each holding {HORN}, at his lips: three in front, one in the middle, three behind, exactly seven men, with clear gaps between them. {WALLBG}. Wide view.")
P('G05a', "Close view of {HORN}, held at the lips of a bearded priest with a white linen headband, his cheeks full of breath, his eyes closed. {ONE}. Pale sky behind.")
M('G10a', "{JOSHUA}, faces a dense crowd of {TROOPS}, seen from behind, and holds one finger before his closed lips. {NOHALO}. Early light. Medium view.", "He keeps the finger before his closed lips; nobody moves.")
M('G11a', "Seen from the side: exactly four {PRIESTS}, carry {ARK}, on its poles on their shoulders along the foot of a very high mud-brick wall from left to right. {FOUR}. {NOHALO}. Medium-wide view.", "The four men stand in mid-step under the poles; the golden chest stays level and still. Exactly four men.")
M('G14a', "Seen from the top of a city wall, over the shoulder of one dark-haired soldier in a tan tunic: far below, a long, silent column of tiny men walks along the wall, in its middle a small golden chest carried by men in white. Wide view.", "The soldier in front stands still; the tiny men far below walk slowly on in the direction they already face.")
P('G14b', "Night over {CAMP}; far behind on the plain the black outline of a walled city with a few small lights. {NOPEOPLE}. Very wide view.")
P('G15a', "At daybreak, in rose and grey light, a long column of {TROOPS}, and men in white linen sets out over the plain toward {JERICHO}, seen from behind. No sun disc. Very wide view.")
P('G15b', "Close view, low over the ground: many feet in leather sandals walk through pale dust along a wall, all in the same direction. Only feet and legs, no faces.")
M('G16a', "{JOSHUA}, stands with his arm flung high above his head and cries out, his face fierce and joyful. {ONE}. {WALLBG}. {NOHALO}. Bright light. Medium view.", "He keeps his arm high and cries out once. Exactly one man.")
P('G17a', "High up in a mud-brick city wall one small, square window with a scarlet cord hanging from it; behind it in the shadow the face of a woman with a yellow head shawl. {ONE}. Medium view from below.")
P('G20a', "A great crowd of {TROOPS}, seen from the front, all with open mouths, shout together with lifted heads and lifted spears. Bright daylight, pale dust. Wide view.")
P('G20b', "A very high wall of yellow-brown mud brick breaks and falls down flat along its whole length: huge pieces of wall lean outward and drop in one great cloud of pale dust; in the middle one single narrow piece of wall with one small window still stands upright. {NOPEOPLE}. {NOGORE}. No fire, no explosion. Very wide view.")
P('G20c', "{TROOPS}, seen from behind, run up over a long, low bank of fallen mud bricks into a city full of dust. {NOGORE}. Wide view.")
P('G21a', "An empty street in a fallen mud-brick city, doors open, an overturned jar on the ground, everything covered with pale dust, dark smoke behind the roofs. {NOPEOPLE}. {NOGORE}. Medium-wide view.")
P('G21b', "Close view of {JOSHUA}, standing before drifting dust and smoke, his face grave and heavy, his lips closed. {ONE}. {NOHALO}. {NOGORE}.", 'I')
M('G22a', "In thick pale dust {JOSHUA}, points with his stretched-out arm to the right and gives an order to {SPY1}, and {SPY2}. {THREE}. Medium view.", "The older man keeps his arm stretched out; the two young men listen. Exactly three men." + LP)
M('G23a', "Out of a mud-brick doorway in a piece of standing wall {SPY1}, leads {RAHAB}, by the hand; behind her come an old father with a white beard and an old mother in a brown shawl. {FOUR}. Dust in the air. {NOGORE}. Medium view.", "The four people stand on the threshold and look out; the man keeps holding the woman's hand. Exactly four people.")
P('G23b', "On open grass, some way from low wool tents, a Canaanite family of seven sits close together among bundles and jars, among them {RAHAB}; {SPY2}, brings them a clay jug. Late light. Medium-wide view.")
M('G25a', "{RAHAB}, sits before a low brown wool tent among Israelite women and kneads dough in a wooden bowl; a small girl leans against her. Peaceful morning light. Medium view.", "She rests her hands in the dough and looks up quietly; the others sit still.", 'I')
P('G25b', "Close view: a scarlet cord lies wound round the wrist of a woman's brown hand that rests on a brick-red dress. {HANDS}: exactly one hand. Soft light.", 'I')
P('G27a', "{JOSHUA}, stands on a hill at sunset, his cloak hanging still, and looks out over a wide land of hills and valleys; far behind him one thin column of smoke. {ONE}. {NOHALO}. No sun disc. Wide view.")

NOTES = [
 f"Text: selected whole verses of Joshua 1-6 ({W} words), one beat per verse, cut from the BSB by program. Spoken: 1:1-3, 5-6, 9; 2:1-6, 8-15, 17-18, 21, 23-24; 3:5-6, 14-17; 4:1-3, 8, 18, 20-22; 5:13-15; 6:1-5, 10-11, 14-17, 20-23, 25, 27. Left out: the borders and the law (1:4, 7-8), the orders to the officers and the eastern tribes (1:10-18), 2:7, 16, 19-20, 22, the instructions before the crossing, the second twelve stones (4:9) and the count of troops, 4:23-24, chapter 5:1-12 (circumcision, Passover, the end of the manna), 6:6-9, 12-13, 18-19, 24, 26.",
 "Speakers: N narrator, G the LORD, JO Joshua, RP the report to the king, KJ the king of Jericho, RA Rahab, SP the two men (one voice), CM the Commander of the LORD's army.",
 "Still ids: A = Joshua 1, B = 2, D = 3, E = 4, F = 5, G = 6, then verse and letter. Tags: T from the text, I inferred. LITE unit: clips from the Lite model at 720p; pictures with water, large crowds and objects have no clip.",
 "New sheets: RAHAB, SPY1, SPY2 (faces and ages are I; 6:23 calls the spies young). Joshua is JOSHUA_70 of s03e05g, the ark REF-ARK of s05e01b, painted uncovered when carried (Numbers 4:5-6 orders a covering; Joshua does not mention one).",
 "2:1 'prostitute' is spoken as written; Rahab is painted as a mature, fully dressed woman in an ordinary house. Her answer in 2:4-5 is shown without judging it.",
 "3:16 the waters stand in a heap far upstream: painted as an upright wall. 5:13-15 who the Commander is, is not decided: he is seen only from behind, without wings or glow. 6:20 the wall falls flat, one piece with Rahab's house stands (I, from 2:15 and 6:22). 6:21 is spoken in full and pictured only by an empty street, dust and Joshua's grave face: no killing and no dead are shown, and the hard question the verse raises is not answered by the film.",
]
STYLE = "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. The land of Canaan in the time of Joshua, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time, fully dressed in simple garments of linen or wool; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects."
finish(ID, "The Walls of Jericho", "Joshua 1-6", C, B, VO, NOTES, ["Every spoken word is Scripture: from Joshua 1 to 6.", "Verses are selected.", "The imagery is artistic interpretation."], STYLE, takes=2)
