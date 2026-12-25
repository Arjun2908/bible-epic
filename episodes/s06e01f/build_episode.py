#!/usr/bin/env python3
"""Builds episodes/s06e01f/episode.json (1 Kings 22 with 2 Chronicles 18-20: Micaiah, the death of Ahab, Jehoshaphat's battle of praise). Run from the repo root. Lite unit (art_mode).
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e01f'; k1 = L('s06e01c'); j = L('s04e02b'); job = L('s02e06a')
C = {'AHAB': k1['characters']['AHAB'], 'TEMPLE_P': L('s05e06c')['characters']['TEMPLE_P'], 'BENHADAD': L('s06e01e')['characters']['BENHADAD'], 'JEHOSH': L('s06e01d')['characters']['JEHOSH']}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('MICAIAH', 'Micaiah son of Imlah', 'REF-MICAIAH', 'bm_daniel', "Micaiah the prophet, a spare, upright Israelite man of about fifty-five with sun-browned olive skin, a lean, bony face with a high forehead and calm, deep-set grey-brown eyes, short-cropped iron-grey hair and a short, square iron-grey beard, wearing an ankle-length tunic of coarse, plain dark-brown cloth with a rope belt and worn leather sandals")
CH('ZEDEKIAH', 'Zedekiah son of Chenaanah', 'REF-ZEDEKIAH-PROPHET', 'am_fenrir', "Zedekiah the court prophet, a heavy, broad-shouldered Israelite man of about forty-five with olive skin, a fleshy, proud face with a thick nose and bulging dark eyes, long, oiled black hair and a long black beard in ringlets, wearing an ankle-length cream wool robe with a broad red sash and a dark-red mantle over one shoulder")
CH('AHAB_D', 'Ahab in disguise', 'REF-AHAB-DISGUISED', 'am_adam -1', "Ahab in the battle dress of a common soldier, a heavy, thickset man of about fifty with olive skin, a broad, fleshy face with a double chin, a thick bulbous nose, small, restless, dark eyes with heavy bags under them and sulky lips, short black-grey hair in tight ringlets under a plain round bronze cap, and a thick, square-cut, curled black-grey beard to the top of his chest, wearing a knee-length brown wool tunic, over it a plain corselet of small, dull, overlapping bronze scales, and a coarse grey cloak; no crown, no gold")
B = {n: j['blocks'][n] for n in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'ISR', 'GRAVE']}
B.update({n: k1['blocks'][n] for n in ['PALACE', 'PALBG']}); B.update({n: job['blocks'][n] for n in ['HEAVEN', 'SONS']})
B.update({
 "FOUR": "Exactly four people in the picture, no one else",
 "TFLOORS": "a wide, flat, round threshing floor of beaten earth under the open sky, just outside the city wall of Samaria, a high wall of pale dressed stone with one plain, square, open gateway; no arches, no towers, no columns",
 "WALLBG": "Behind there is only a plain city wall of pale dressed stone in daylight, out of focus",
 "SAMARIA": "the city of Samaria on top of a round green hill: a strong wall of pale stone with low flat roofs behind it",
 "THRONES": "two high-backed thrones of dark wood inlaid with ivory, standing side by side",
 "COURTP": "court prophets, bearded Israelite men of all ages in ankle-length cream wool robes with broad red sashes",
 "OFFICER": "a young officer of the king, a slim Israelite man of about twenty-five with a short black beard, in a knee-length tunic of dark-yellow wool with a leather belt",
 "ISOLD": "Israelite soldiers, bearded men with olive-brown skin in knee-length tunics of brown and cream wool with plain round bronze caps, round leather shields and spears; no plumes, no crests",
 "ARAMS": "Aramean soldiers, bearded men with olive skin in knee-length tunics of dark-green wool with plain, pointed bronze helmets, bows and small round shields; no plumes, no crests",
 "CHARI": "a light, open, two-wheeled wooden chariot with thin six-spoked wheels, drawn by two brown horses",
 "DRIVER": "his charioteer, a lean young Israelite man with a short black beard in a plain bronze cap and a knee-length brown tunic",
 "RAMOTH": "the walled town of Ramoth-gilead, low walls and flat roofs of grey-brown stone on a broad hill in a wide, high, open land of golden grass and scattered oaks",
 "FIELDBG": "Behind there is only a dusty golden plain in haze, out of focus",
 "CELL": "a small, dark prison room of rough stone with a low wooden door and straw on the floor; no windows",
 "JERU": "Jerusalem in the days of the kings, a walled city of pale golden limestone on its hill, flat roofs, and above them the tall, plain, flat-roofed temple; no domes, no arches, no towers",
 "TCOURT": "a wide, paved court of pale limestone under the open sky, enclosed by a plain, high stone wall; no arches, no columns",
 "COURTBG": "Behind there is only a plain wall of pale golden limestone in daylight, out of focus",
 "JUDAH": "people of Judah, men with warm olive-brown skin and dark beards in knee-length wool tunics of cream, brown and grey-green, women in ankle-length long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves, and their children",
 "SINGERS": "Levite singers, bearded men in ankle-length robes of plain white linen with white linen head cloths, some with small wooden lyres",
 "JEHUS": "Jehu the seer, a white-haired, thin Judean man of about seventy with a long white beard and stern, clear eyes, in an ankle-length robe of plain grey wool and a dark-grey mantle, leaning on a staff",
 "JAHAZIEL": "Jahaziel the Levite, a slender man of about thirty-five with olive-brown skin, a narrow, gentle face, large dark eyes and a short black beard, in an ankle-length robe of plain white linen and a white linen head cloth",
 "DESERT": "the wilderness of Judah: bare, tawny, folded hills and deep, dry valleys, and far below a pale blue strip of the Salt Sea",
 "DESBG": "Behind there are only bare, tawny desert hills under the morning sky, out of focus",
})
VO = {'AH': 'am_adam -1', 'JE': C['JEHOSH']['voice'], 'MI': 'bm_daniel', 'ZE': 'am_fenrir', 'PR': 'am_eric', 'MS': 'am_puck', 'AK': C['BENHADAD']['voice'], 'CC': 'am_liam', 'SH': 'bm_lewis -2', 'JS': 'bm_fable', 'RP': 'am_puck -1', 'JZ': 'bm_lewis', 'PE': 'am_eric'}
K = lambda b, c, d: {(b, c, v): s for v, s in d.items()}
SP = {**K('1KI', 22, {3: 'AH', 4: ['AH', 'JE'], 5: 'JE', 6: ['AH', 'PR'], 7: 'JE', 9: 'AH', 11: 'ZE', 12: 'PR', 13: 'MS', 14: 'MI', 15: ['AH', 'MI'], 16: 'AH', 17: 'MI', 18: 'AH', 19: 'MI', 20: 'MI', 21: 'MI', 22: 'MI', 23: 'MI', 24: 'ZE', 25: 'MI', 26: 'AH', 27: 'AH', 28: 'MI', 30: 'AH', 31: 'AK', 34: 'AH', 36: 'SH'}),
      **K('2CH', 18, {7: ['AH', 'JE'], 31: 'CC'}), **K('2CH', 19, {2: 'JS', 3: 'JS'}),
      **K('2CH', 20, {2: 'RP', 6: 'JE', 12: 'JE', 15: 'JZ', 16: 'JZ', 17: 'JZ', 20: 'JE', 21: 'PE'})}
beats([('1KI', 22, 1, 7), ('2CH', 18, 7, 7), ('1KI', 22, 9, 31), ('2CH', 18, 31, 31), ('1KI', 22, 33, 38), ('1KI', 22, 40, 40), ('2CH', 19, 1, 3), ('2CH', 20, 1, 6), ('2CH', 20, 12, 18), ('2CH', 20, 20, 24), ('2CH', 20, 26, 30)], SP)
END = " Everything else in the picture is a still painting and stays exactly as it is painted."
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people'}
def V(i, prompt, motion, n=0, tag='T'):       # n = exact number of people, 0 = a crowd or none
    S(i, prompt, motion + (f" Exactly {NUM[n]} from beginning to end; nobody enters the picture." if n else " Nobody enters the picture.") + END, tag, 5)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
SHUT = " Lips stay closed; the face stays as serious as it is painted."
SAY = " The lips barely part: the mouth never opens wide and no teeth show."
FACE = "{ONE}, only one head and one pair of shoulders"
SH = "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times, the whole head with some space above it in both. The hands are empty, the lips are closed. {SHEETBG}."
for k in ('MICAIAH', 'ZEDEKIAH'): REF(C[k]['ref'][5:-4], SH % k)
REF('REF-AHAB-DISGUISED', SH % 'AHAB_D', ('AHAB',))

# ===== 1 Kings 22:1-9 two kings
P('A01a', "{EMPTY}. {RAMOTH}, at sunrise, quiet and peaceful. Very wide view.")
V('A02a', "Before {SAMARIA}: a small royal train arrives on the road: {JEHOSH}, stands in {CHARI}, and behind him ride a few men of Judah on donkeys. Evening light. Side view, wide.", "The horses and donkeys walk slowly away from us up the road, always seen from behind; the king stands upright and still.")
V('A03a', "In {PALACE}: {AHAB}, sits forward on the throne and speaks angrily to three court officials in plain long robes who stand before him. {FOUR}. Medium-wide view.", "Ahab speaks and strikes the arm of the throne once with his flat hand; the three men stand still." + SAY, 4)
P('A03b', "Close view: a strong hand with golden rings lies flat on a leather map without writing, over a painted hill with a small walled town. {HANDS}: exactly one hand. {NOWRITE}. Lamplight.", 'D')
V('A04a', "At a richly laid table by lamplight {AHAB}, on the left leans over to {JEHOSH}, on the right, and lays a hand on his forearm, asking. {TWO}. {PALBG}. Medium view.", "Ahab speaks, his hand still on the other's arm; Jehoshaphat looks at him and nods once." + SAY, 2)
V('A05a', "Portrait of the face of {JEHOSH}, grown serious, speaking calmly. " + FACE + ". {PALBG}.", "He speaks a few calm words." + SAY, 1)
V('A06a', "On {TFLOORS}: a huge crowd of hundreds of {COURTP}, stand closely packed before one heavy man in an emerald-green robe and a tall, dark-blue felt cap, who is seen from behind in front, small. High wide view.", "The crowd stands and sways a very little; the king in front stands still.")
V('A06b', "Close view of five {COURTP}, side by side, smiling with zeal, their open hands stretched forward, all calling out the same words. Exactly five people. {WALLBG}.", "All five call out together with their hands stretched forward, each in his place." + SAY, 5)
V('A07a', "{JEHOSH}, turns away from a cheering crowd of {COURTP}, blurred behind him, and looks doubtfully at {AHAB}, close beside him. {WALLBG}. Medium view.", "Jehoshaphat speaks quietly; Ahab presses his lips together." + SAY)
V('B07a', "Portrait of the face of {AHAB}, speaking with hate, his eyes narrowed, looking away to the side. " + FACE + ". {WALLBG}.", "He speaks through half-closed lips and looks aside." + SAY, 1)
V('B07b', "{JEHOSH}, on the right lifts one open hand in protest toward {AHAB}, on the left. {TWO}. {WALLBG}. Medium view.", "Jehoshaphat speaks with his open hand lifted; Ahab looks aside, displeased." + SAY, 2)
V('A09a', "{AHAB}, sitting, points with an outstretched arm to the side and gives an order to {OFFICER}, who bows before him. {TWO}. {WALLBG}. Medium view.", "The king keeps his arm stretched out; the young officer bows a little lower." + SAY, 2)
# ===== 10-14
V('A10a', "On {TFLOORS}: on {THRONES}, sit {AHAB}, on the left and {JEHOSH}, on the right, both in full royal robes, and in a wide half circle before them stand very many {COURTP}, with lifted arms. Wide view.", "The prophets sway with lifted arms, each in his place; the two kings sit still.")
P('A10b', "Seen between the backs of a crowd of {COURTP}, whose raised hands frame the picture: far off and small two kings on two thrones, the left one in an emerald-green robe and a tall dark-blue cap, the right one in a deep green robe with a cream sash and a golden headband, before a pale city wall. Wide view.")
V('A11a', "{ZEDEKIAH}, holds up two long, dark, curved iron horns, like the horns of a bull, one in each fist, and shouts in triumph. {ONE}. {WALLBG}. Medium view.", "He holds the two horns up high and shouts; the horns stay the same." + SAY, 1)
P('A11b', "Close view: two fists thrust two long, pointed, dark iron horns forward toward the lower left. {HANDS}: exactly two fists, exactly two horns. A cream sleeve on each arm. Dramatic side light.")
V('A12a', "A dense crowd of {COURTP}, seen in side view, all faces turned to the right, all right arms stretched out toward the right, calling with one voice. {WALLBG}. Medium-wide view.", "They all call out with lifted hands, each in his place; the man in front stays bowed down.")
V('A13a', "In a narrow lane of plain stone houses {OFFICER}, walks beside {MICAIAH}, and speaks to him urgently, with a worried smile and one open hand. {TWO}. Medium view.", "They walk slowly toward us side by side; the young man speaks with his open hand, Micaiah looks straight ahead." + SAY, 2)
V('A14a', "Portrait of the face of {MICAIAH}, calm and immovable, speaking. " + FACE + ". A plain stone wall behind, out of focus. {NOHALO}.", "He speaks a few firm words." + SAY, 1)
P('A14b', "{MICAIAH}, seen from behind, walks alone through the dark, square gateway of a city wall toward a bright threshing floor crowded with people. Strong backlight. {NOHALO}. Wide view.")
# ===== 15-18
V('A15a', "On {TFLOORS}: {MICAIAH}, small and plain, stands alone in the middle of the open floor before two kings on {THRONES}: {AHAB}, and {JEHOSH}; round them, at a distance, a ring of {COURTP}. {NOHALO}. Wide view.", "Ahab speaks from his throne; everyone stands still." + SAY)
V('A15b', "{MICAIAH}, with a dry, mocking look, one hand turned up carelessly, answers. {ONE}. {WALLBG}. {NOHALO}. Medium close view.", "He speaks with one raised eyebrow and turns his open hand a little." + SAY, 1)
V('A16a', "{AHAB}, half risen from his throne, both hands on its arms, leans forward and demands an answer, his face flushed. {ONE}. {WALLBG}. Medium view.", "He speaks harshly, leaning forward, his hands stay on the arms of the throne." + SAY, 1)
P('A17a', "Many sheep are scattered far apart, lost, over wide, bare hills under a heavy evening sky, going in all directions. {NOPEOPLE}. No shepherd, no dog. Very wide view.")
P('A17b', "Seen from behind and high above: soldiers without weapons walk home, each alone, on many different paths over dusky hills. No banner, no leader. {GRAVE}. Very wide view.")
V('A17c', "Portrait of the face of {MICAIAH}, now deeply earnest and sad, his eyes fixed on something far away, speaking. " + FACE + ". {WALLBG}. {NOHALO}.", "He speaks slowly and sadly." + SAY + EYES, 1)
V('A18a', "On {THRONES}, {AHAB}, on the left turns to {JEHOSH}, on the right, with a bitter smile and an open hand; Jehoshaphat looks straight ahead, troubled. {TWO}. {WALLBG}. Medium view.", "Ahab speaks with his open hand; Jehoshaphat keeps looking ahead." + SAY, 2)
# ===== 19-23 the vision
P('A19a', "In {HEAVEN}: in the middle, very high, stands one great, simple throne of clear, white-golden light, on which there is only blinding, empty brightness: no person, no face, no hands, no body. On its right and on its left stand {SONS}. Very wide view.")
P('A19b', "Seen from low among them: {SONS}, close now, in two long rows like still pale flames, to the right and to the left of an empty, blinding white-golden light. {FORMLESS}. In {HEAVEN}. Wide view.")
P('A20a', "In {HEAVEN}: many tall, still, upright figures of plain pale light, without faces, lean a little toward one another as if in council, before a great white-golden brightness. {FORMLESS}. Wide view.")
P('A20b', "{EMPTY}. {RAMOTH}, under a black storm sky with one dark red strip of light on the horizon. An empty road climbs toward it. Very wide view.")
P('A21a', "In {HEAVEN}: one single, tall, upright figure of dim, grey light, without a face, has stepped forward out of the wide half circle of pale lights and stands alone before a great, empty, white-golden brightness. {FORMLESS}. Wide view, seen from behind.")
P('A22a', "Over a crowd of {COURTP}, who call out with open mouths and lifted arms at dusk, a cold, grey mist drifts low between their heads. No figure and no face in the mist. {GRAVE}. {WALLBG}. Medium-wide view.")
V('A23a', "{MICAIAH}, stretches one arm toward the crowd of {COURTP}, on the left and looks straight at {AHAB}, on the right, who has sunk back in his throne, pale. {WALLBG}. {NOHALO}. Medium-wide view.", "Micaiah speaks, his arm still; Ahab sits frozen." + SAY)
P('A23b', "Close portrait of {AHAB}, his face half in shadow, fear in his eyes, his lips pressed together, his fingers on his beard. {ONE}. Dark background.")
# ===== 24-28
V('A24a', "{ZEDEKIAH}, on the left stands close in front of {MICAIAH}, on the right, his open right hand still lifted after a slap, and shouts at him; Micaiah's face is turned aside, one hand on his own cheek. {TWO}. {NOBLOOD}. {WALLBG}. {NOHALO}. Medium view.", "Zedekiah speaks furiously, his hand stays where it is; Micaiah keeps his hand on his cheek and looks at him steadily." + SAY, 2)
V('A25a', "Close view of {MICAIAH}, one cheek reddened, looking quietly at someone on the left outside the picture and answering. " + FACE + ". {NOBLOOD}. {WALLBG}. {NOHALO}.", "He speaks quietly and does not look away." + SAY, 1)
P('A25b', "In a dark, windowless inner storeroom {ZEDEKIAH}, crouches in terror behind big clay jars, his hands over his head, a thin line of light under the shut wooden door. {ONE}. Medium view.", 'I')
V('A26a', "{AHAB}, stands before his throne, his arm stretched out, and gives an order; two {ISOLD}, have seized {MICAIAH}, by the arms. {FOUR}. {WALLBG}. {NOHALO}. Medium-wide view.", "The king speaks, his arm still; the two soldiers hold the prophet, who stands upright." + SAY, 4)
P('A27a', "In {CELL}: {MICAIAH}, sits upright on the straw against the wall, beside him one small round bread and one clay cup of water. {ONE}. A single beam of light from the open door. {NOHALO}. Medium-wide view.")
P('A27b', "Close view: one small, round, dry bread and one plain clay cup of water on a rough stone floor in a narrow beam of light. {NOPEOPLE}.")
V('A28a', "{MICAIAH}, held by the arms by two {ISOLD}, turns back and calls out over the crowd of {ISR}, with a clear face. {WALLBG}. {NOHALO}. Medium view.", "He calls out a few words; the two soldiers stand still and hold him." + SAY)
P('A28b', "Close view of a silent crowd of {ISR}, who look at something on the right with shocked, thoughtful faces. {GRAVE}. {WALLBG}.")
# ===== 29-38 the battle
V('A29a', "A long army of {ISOLD}, and chariots, seen from behind, marches on a road through golden grassland toward {RAMOTH}, far ahead. Very wide view.", "The column moves slowly away from us, always seen from behind." + AIR)
V('A30a', "In a dim war tent {AHAB_D}, on the left fastens a coarse grey cloak at his shoulder and speaks to {JEHOSH}, on the right, in full royal robes. {TWO}. Medium view.", "He speaks and holds the cloak at his shoulder; Jehoshaphat looks at him uneasily." + SAY, 2)
P('A30b', "Close view: a thick hand with a heavy golden bracelet lays a tall, dark-blue felt cap with a golden band on a folded emerald-green robe with a golden fringe; beside it lies a plain round bronze helmet. {HANDS}: exactly one hand. Lamplight.")
V('A31a', "On a hill in the first light {BENHADAD}, stands before a half circle of {ARAMS}, and gives them an order with a raised hand; behind them many chariots. Medium-wide view.", "He speaks with his raised hand; the officers stand still and listen." + SAY)
P('A31b', "A long line of chariots, each a light, open, two-wheeled wooden cart with two horses and two {ARAMS}, waits on a ridge against a pale dawn sky. Very wide view.")
P('B31a', "On a dusty battlefield {JEHOSH}, stands tall in {CHARI}, his deep green robe and golden headband shining in the sun; from the right many chariots with {ARAMS}, race toward him. Wide view.")
V('B31b', "Close view of {JEHOSH}, in a chariot, dust in his hair, crying out to heaven with lifted face, both hands on the chariot rail. {ONE}. {FIELDBG}. {NOHALO}.", "He cries out with lifted face; his hands stay on the rail." + SAY, 1)
P('A33a', "Seen from behind a king in a deep green robe with a plain golden headband who stands in a chariot in front: chariots with {ARAMS}, turn round in a wide curve and drive away from him into the dust. Wide view.")
V('A34a', "One nameless soldier among {ARAMS}, a plain young man with a short beard, draws a wooden bow and aims high into the hazy sky, not looking at anyone. In front one man, blurred others behind. {FIELDBG}. Medium view.", "He holds the bow drawn and does not let go; only his chest breathes.", 0)
P('A34b', "{EMPTY}. One single arrow flies in a high arc through a dusty golden sky above a wide, hazy battlefield. No other arrow. Wide view.")
V('A34c', "In {CHARI}, {AHAB_D}, bends forward in sudden pain, one hand pressed against his side at the lower edge of the scale armour, the other gripping the rail; beside him {DRIVER}, looks at him in shock, the reins in his hands. {TWO}. {NOBLOOD}, no arrow is seen. {FIELDBG}. Medium view.", "Ahab breathes hard and grips the rail; the charioteer stares at him." + SAY, 2)
P('A35a', "In the red evening light {AHAB_D}, is propped upright against the side of a standing chariot, wrapped in his grey cloak, his face grey and sunken, his eyes fixed on the far enemy lines; {DRIVER}, holds him up from behind. {TWO}. {NOBLOOD}. Medium view.")
P('A35b', "Far across a wide plain two armies fight in clouds of golden dust, small as ants, under a low sun. {NOBLOOD}. Very wide view from above.")
P('A35c', "Dusk: a chariot stands still, its two brown horses with lowered heads; in it the dark outline of a man sunk down under a grey cloak, and beside him a standing charioteer with bowed head. {TWO}. Strong backlight of the last sun. {NOBLOOD}. Wide view.")
V('A36a', "At sunset a soldier of {ISOLD}, stands on a rock, his hands at his mouth, and calls out over a wide plain; far below, small, men turn and stream away homeward. Backlight. Wide view.", "He calls with his hands at his mouth; the far men move slowly away.")
P('A37a', "In evening light {ISOLD}, carry a covered bier with a crimson cloth on their shoulders up the road into the gate of {SAMARIA}, people stand with bowed heads. {GRAVE}. Wide view.")
P('A38a', "At dusk, beside a square stone pool below a city wall, two servants pour water from clay jars over the floor of an empty, unhitched wooden chariot; the water runs over the paving. {TWO}. {NOBLOOD}. Medium-wide view.")
V('A38b', "Three thin, brown street dogs with lowered heads lap at a dark puddle on the paving beside a wooden chariot wheel, in the last light. {NOPEOPLE}. {NOBLOOD}. Low, near view.", "The three dogs lap at the puddle. Exactly three dogs from beginning to end.")
P('A40a', "In {PALACE}: a pale, sullen young king of about twenty with thin dark hair and hardly any beard, in a crimson robe that is too wide for him, sits alone on the big ivory throne. {ONE}. Evening gloom. Wide view.", 'I')
# ===== 2 Chronicles 19 Jehu the seer
V('C01a', "{JEHOSH}, tired and dusty, drives home alone in {CHARI}, up the road toward {JERU}. Seen from behind. Morning. Wide view.", "The horses walk slowly up the road, away from us, always seen from behind.")
V('C02a', "Before a city gate of pale limestone {JEHUS}, stands in the way and speaks sternly to {JEHOSH}, who has stopped and stands before him with lowered eyes. {TWO}. {COURTBG}. Medium view.", "The old seer speaks, his hand stays on his staff; the king listens with lowered eyes." + SAY, 2)
V('C03a', "Close portrait of {JEHOSH}, listening, ashamed and yet comforted, his eyes lifted a little. {ONE}. {COURTBG}.", "He breathes out and lifts his eyes slowly." + SHUT, 1)
# ===== 2 Chronicles 20
P('D01a', "{EMPTY} close by, only far away: over {DESERT}, a dark, endless column of an army, small as ants, winds up from the shore of the Salt Sea in a haze of dust. Very wide view from above.")
V('D02a', "In a plain royal hall three dusty, breathless messengers kneel before {JEHOSH}, who has risen from his chair; the first one points back toward the door. {FOUR}. {COURTBG}. Medium view.", "The messenger on the left speaks and keeps his arm pointed; the king listens, alarmed, his arm still." + SAY, 4)
V('D03a', "At night {JEHOSH}, his golden headband laid beside him on the floor, kneels alone by one small clay lamp and prays with open hands. {ONE}. {COURTBG}. {NOHALO}. Medium view.", "He kneels still, his lips move a very little; the small flame burns quietly.", 1)
P('D04a', "From all sides long lines of {JUDAH}, walk up dusty roads through the hills toward {JERU}. Morning. Very wide view.")
P('D05a', "{TEMPLE_P}, in morning light; in the wide paved court before it stands a great crowd of {JUDAH}, seen from behind, and before them on the steps, small, one man in a deep green robe. Very wide view.")
V('D06a', "In {TCOURT}: {JEHOSH}, stands before the people and prays aloud with lifted face and both hands spread out; behind him, out of focus, a silent crowd of {JUDAH}. {NOHALO}. Medium view.", "He prays with spread hands, his hands hardly move." + SAY)
P('D06b', "{EMPTY}. A boundless starry sky over a dark, wide land of mountains, valleys and seas, the first light on the horizon. Very wide view.")
V('D12a', "Portrait of the face of {JEHOSH}, looking up, helpless and full of trust, tears in his eyes, speaking. " + FACE + ". {COURTBG}. {NOHALO}.", "He speaks upward in a low voice." + SAY + EYES, 1)
V('D13a', "In {TCOURT}: families of {JUDAH}, stand close together in silence: a father with a small boy on his arm, a mother with a baby, an old woman holding a girl's hand, all looking up in the same direction. {GRAVE}. Medium view.", "They stand still and look up; the mother holds her baby closer." + SHUT)
V('D14a', "Out of a crowd of {JUDAH}, in {TCOURT}, one man has stepped forward: {JAHAZIEL}, his face lifted, one hand on his heart, in a clear, soft daylight. {NOHALO}. Medium-wide view.", "He stands still with his hand on his heart and breathes in deeply; the people behind him stand still." + SHUT)
V('D15a', "{JAHAZIEL}, speaks with a shining, fearless face, both hands stretched out over the people. {ONE}. {COURTBG}. {NOHALO}. Medium close view.", "He speaks with both hands stretched out." + SAY, 1)
P('D16a', "{EMPTY}. A steep, winding path climbs out of a deep, dry valley between bare, tawny cliffs, the Salt Sea far below in blue haze. Early light. Very wide view.")
V('D17a', "Close view of five faces in a crowd of {JUDAH}, two men, two women and one child: fear gives way to hope as they listen. Exactly five people. {COURTBG}.", "They listen; one woman breathes out and lifts her head." + SHUT, 5)
P('D17b', "Seen from behind: a long, quiet row of men of Judah stands side by side on a desert ridge, without weapons in their hands, and looks out over an empty valley in golden morning light. Wide view.")
V('D18a', "In {TCOURT}: {JEHOSH}, lies bowed on his knees with his forehead on the paving stones, and behind him a whole great crowd of {JUDAH}, is bowed down in the same way, faces to the ground. {NOHALO}. Wide view.", "They all stay bowed, faces to the ground; nobody gets up.")
P('D20a', "At daybreak a long column of men of Judah, seen from behind, leaves {JERU}, on the road down toward {DESERT}. Very wide view.")
V('D20b', "{JEHOSH}, stands on a rock at the roadside and calls to the men of Judah who have stopped before him, one arm lifted. {DESBG}. {NOHALO}. Medium view.", "He calls to them with his arm lifted; the men stand still and look at him." + SAY)
V('D21a', "On a desert road at sunrise a choir of {SINGERS}, walks in front, singing with lifted faces, and far behind them follows the army of Judah. {DESBG}. Medium-wide view.", "The singers walk slowly toward us, singing; the army far behind stays small.")
P('D21b', "Close view of three {SINGERS}, singing with closed eyes and full joy, one with his fingers on the strings of a small wooden lyre. {THREE}. {DESBG}. Golden morning light.")
P('D22a', "Far below in a deep, dusty desert valley a huge army falls into confusion, small, dark figures run in all directions, spears fall; on the ridge above, small in the sun, stand the white singers. {NOBLOOD}. Very wide view.")
P('D23a', "In thick, yellow dust the dark outlines of warriors with raised shields fight against one another, seen only as silhouettes. {NOBLOOD}, nobody lies on the ground. Medium-wide view.")
V('D24a', "Seen from behind: {JEHOSH}, and a few men of Judah stand at the edge of a high cliff and look down, stunned, into a wide valley full of still dust and shadow; nothing moves there. {NOBLOOD}. No bodies are seen. Wide view.", "They stand still and look down; one man slowly lowers his spear.")
P('D24b', "{NOPEOPLE}. On the bare desert ground lie only thrown-away round shields, broken spears and bronze helmets, half covered with sand, in silent evening light. {NOBLOOD}. Low view.")
V('D26a', "In a green valley {JEHOSH}, and a great crowd of the men of Judah stand with lifted hands and lifted faces and bless God, in warm evening light. {NOHALO}. Medium-wide view.", "The men stand with lifted hands; the king in the middle stands still and breathes calmly.")
V('D27a', "{JEHOSH}, on foot, laughing with joy, walks at the head of the men of Judah along a road toward us, hands lifted, the green hills behind. Medium-wide view.", "They walk slowly toward us with joyful faces, the king in front.")
P('D28a', "Before {TEMPLE_P}, a joyful crowd of {JUDAH}, and {SINGERS}, with small lyres, harps and long, straight silver trumpets comes into the wide paved court in golden light. Wide view.")
P('D29a', "In a foreign palace hall three kings of the nations in different, rich robes listen pale and silent to a kneeling messenger. {FOUR}. {NOWRITE}. {GRAVE}. Lamplight. Medium-wide view.", 'I')
V('D30a', "In the evening {JEHOSH}, sits at peace under a fig tree on a palace terrace and looks out over {JERU}. {ONE}. Seen half from behind. Wide view.", "He sits still and breathes quietly; a few leaves stir." + SHUT, 1)
P('D30b', "{EMPTY}. The green hills and terraced fields of Judah lie in deep peace in the last golden light, thin smoke over far flat roofs, the first star. Very wide view.")

NOTES = ["Text: 1 Kings 22:1-7, 9-31, 33-38 and 40; 2 Chronicles 18:7 and 18:31 (the parallel verses) stand for 1 Kings 22:8 and 22:32, because the BSB snapshot misprints 22:8 ('through whoe') and 18:31 adds that the LORD helped Jehoshaphat; then 2 Chronicles 19:1-3 and 20:1-6, 12-18, 20-24, 26-30. Whole verses, one beat per verse, cut from the BSB by program.",
 "Left out: 1 Kings 22:39 and 22:41-53 (closing formulas, the wrecked ships, Ahaziah's reign, which 2 Kings 1 takes up), 2 Chronicles 17, 18:1-3, 19:4-11 (the judges), 20:7-11 (the middle of the prayer), 20:19, 20:25 (the plunder), 20:31-37.",
 "Speakers: N narrator, AH Ahab, JE Jehoshaphat, MI Micaiah (he also speaks the words he reports from the vision, 22:17-23), ZE Zedekiah, PR the four hundred prophets, MS the messenger, AK the king of Aram, CC the chariot commanders, SH the cry in the army, JS Jehu the seer, RP the men who report, JZ Jahaziel, PE the singers.",
 "AHAB is the sheet of s06e01c, BENHADAD of s06e01e, JEHOSH (Jehoshaphat) of s06e01d, TEMPLE_P of s05e06c, word for word. New sheets: REF-MICAIAH, REF-ZEDEKIAH-PROPHET, REF-AHAB-DISGUISED (derived from REF-AHAB). The text gives no looks (I). 1 Kings 22 does not name the king of Aram; he is shown as the Ben-hadad of 1 Kings 20 (I).",
 "22:19-22 the LORD is shown only as empty light on a throne, the host as faceless pale lights, the spirit of 22:21 as one dimmer light; the picture does not explain the passage. 22:15 Micaiah's first answer is painted as irony, because the king himself does not believe it in 22:16 (I). 22:25 the hiding of Zedekiah is only foretold (I).",
 "22:34-38 no arrow wound, no blood in any picture; it is spoken. The women who bathed at the pool (22:38) are spoken, not pictured. 2 Chronicles 20:24 the dead are spoken; the picture is a silent valley and thrown-away weapons.",
 "Still ids: A = 1 Kings 22, B = 2 Chronicles 18, C = 19, D = 20, then verse and letter; clips V-<still id>, 5 s, Lite model."]
finish(ID, "The Death of Ahab; Jehoshaphat's Song", "1 Kings 22; 2 Chronicles 18-20", C, B, VO, NOTES, ["Every spoken word is Scripture: from 1 Kings 22 and 2 Chronicles 18 to 20, in whole verses.", "The imagery is artistic interpretation."], k1['style'].replace('in the time of Elijah', 'in the time of King Ahab'), takes=2)
