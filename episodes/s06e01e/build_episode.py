#!/usr/bin/env python3
"""Builds episodes/s06e01e/episode.json (1 Kings 20-21). Run from the repo root. LITE unit: one small movement per clip, the people counted."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e01e'; a = L('s06e01b')
C = {}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('AHAB', 'Ahab king of Israel', 'REF-AHAB', 'am_michael -1', "WAITING for s06e01c")
CH('JEZEBEL', 'Jezebel', 'REF-JEZEBEL', 'bf_isabella -1', "WAITING for s06e01c")
if os.path.exists('episodes/s06e01c/episode.json'):      # both are designed in 1 Kings 16-18
    k_ = L('s06e01c')['characters']
    for k in ('AHAB', 'JEZEBEL'):
        if k in k_: C[k] = k_[k]
C['ELIJAH'] = L('s08e05a')['characters']['ELIJAH']
CH('BENHADAD', 'Ben-hadad king of Aram', 'REF-BEN-HADAD', 'am_onyx 1', "Ben-hadad, king of Aram, a big-bellied, coarse, loud man of about forty-five with olive-brown skin, a broad, flushed face with a bulbous nose, thick lips and bulging dark eyes, a long, tightly curled black beard and shoulder-length curled black hair under a tall, plain, cone-shaped red felt cap, wearing an ankle-length fringed robe of dark-blue wool with a broad red sash and heavy bronze bracelets")
CH('NABOTH', 'Naboth the Jezreelite', 'REF-NABOTH', 'bm_lewis 1', "Naboth the Jezreelite, an upright Israelite vinedresser of about sixty with sun-tanned olive-brown skin, a round, wrinkled, friendly face with a small nose, clear light-brown eyes and big ears, a bald crown with a ring of short white hair and a short, white, full beard, wearing a knee-length tunic of undyed cream wool with a dark-brown leather belt, a green-brown mantle over one shoulder and leather sandals")
CH('PROPHET', 'the prophet', 'REF-PROPHET-SAMARIA', 'am_liam -1', "the prophet, a gaunt, wiry Israelite man of about fifty-five with sun-browned olive skin, a square, bony face with a big hooked nose, deep furrows and burning black eyes under bushy grey brows, very short, cropped iron-grey hair, a bald crown and a short, stubbly grey beard, wearing an ankle-length tunic of coarse grey wool with a rope belt and leather sandals")
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'HILLBG', 'SHEETBG', 'HILLS', 'NOWRITE', 'EMPTY', 'FORMLESS', 'PROOM']}
B.update({
 "SAMARIA": "Samaria, a royal city of pale stone with flat roofs and a high wall with square towers on a broad, round hill among other hills; no arches, no domes, no spires",
 "ARAMH": "Aramean warriors, men with curled black beards and pointed leather caps in knee-length blue and red wool tunics, with bronze spears and round shields",
 "KINGS32": "allied kings with curled dark beards, in fringed robes of red, yellow and green and tall felt caps",
 "TENTR": "a big, open royal tent of red and dark-blue striped wool with cushions, rugs and wine jars",
 "ISRH": "soldiers of Israel, bearded men with warm olive-brown skin, in knee-length tunics of cream and brown wool with leather corselets, plain round bronze caps, spears and rectangular hide shields",
 "YOUNGO": "young officers of Israel of about twenty-five with short dark beards, in knee-length tunics of dark-green wool with leather corselets, bareheaded, with short swords in plain sheaths and round shields",
 "ELDERSK": "elders of Israel, six old men with long grey or white beards in ankle-length robes of brown, grey and dull red with mantles",
 "CHAR": "a light, two-wheeled chariot of dark wood drawn by two brown horses",
 "VINEY": "a sunny vineyard with old vines heavy with dark-blue grapes on low stone terraces",
 "PALACE": "a palace of smooth, pale stone with a flat roof and small square windows; no columns, no arches",
 "BEDR": "a dim, rich bedchamber with cedar-panelled walls, purple hangings and one wide, low bed inlaid with plain ivory",
 "GATESQ": "an open square of beaten earth inside a plain town gate of pale stone; no arches, no columns",
 "SCOUN": "two shifty men, one thin with a scar on his cheek in a dirty ochre tunic, one fat with small eyes in a brown striped tunic",
})
VO = {"BH": "am_onyx 1", "AB": C['AHAB'].get('voice') or "am_michael -1", "JZ": C['JEZEBEL'].get('voice') or "bf_isabella -1", "EJ": "bm_fable -2", "NA": "bm_lewis 1", "PR": "am_liam -1", "PE": "am_echo", "SV": "am_eric", "G": "bm_george -2", "SC": "am_fenrir 1"}
K = '1KI'; P_ = [(K, 20, 1, 16), (K, 20, 19, 21), (K, 20, 23, 23), (K, 20, 26, 43), (K, 21, 1, 29)]
SP = {(K, 20, 3): 'BH', (K, 20, 4): 'AB', (K, 20, 5): 'BH', (K, 20, 6): 'BH', (K, 20, 7): 'AB', (K, 20, 8): 'PE', (K, 20, 9): 'AB', (K, 20, 10): 'BH', (K, 20, 11): 'AB', (K, 20, 12): 'BH', (K, 20, 13): 'PR',
      (K, 20, 14): ['AB', 'PR', 'AB', 'PR'], (K, 20, 23): 'SV', (K, 20, 28): 'PR', (K, 20, 31): 'SV', (K, 20, 32): ['SV', 'AB'], (K, 20, 33): ['SV', 'AB'], (K, 20, 34): ['BH', 'AB'], (K, 20, 35): 'PR', (K, 20, 36): 'PR', (K, 20, 37): 'PR',
      (K, 20, 39): 'PR', (K, 20, 40): ['PR', 'AB'], (K, 20, 42): 'PR',
      (K, 21, 2): 'AB', (K, 21, 3): 'NA', (K, 21, 4): 'NA', (K, 21, 5): 'JZ', (K, 21, 6): 'AB', (K, 21, 7): 'JZ', (K, 21, 9): 'JZ', (K, 21, 10): 'JZ', (K, 21, 13): 'SC', (K, 21, 14): 'SV', (K, 21, 15): 'JZ', (K, 21, 18): 'G', (K, 21, 19): 'G',
      (K, 21, 20): ['AB', 'EJ'], (K, 21, 21): 'EJ', (K, 21, 22): 'EJ', (K, 21, 23): 'EJ', (K, 21, 24): 'EJ', (K, 21, 29): 'G'}
for p in P_: author.beats([p], SP)
E_ = " Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted."
def N(n): return f" Exactly {n} from beginning to end; nobody enters the picture."
SHUT = " Lips stay closed."; NIN = " Nobody enters the picture and nobody leaves it."
def M(i, prompt, motion, tag='T'): S(i, prompt, motion + E_, tag)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
def SHEET(k, ref): REF(ref, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. His hands are empty, no weapon is seen, his lips are closed. {SHEETBG}.")
SHEET('BENHADAD', 'REF-BEN-HADAD'); SHEET('NABOTH', 'REF-NABOTH'); SHEET('PROPHET', 'REF-PROPHET-SAMARIA')

# ===== A: 20:1-12 the threat
M('A01a', "Round the hill of {SAMARIA}, lies an endless army camp with thousands of tents, chariots and horses. Early morning. {NOGORE}. Very wide view from a height; dry land, no sea, no lake.",
  "Thin smoke rises from the camp fires; the tents and the far horses stand still." + NIN)
M('A01b', "{BENHADAD}, stands in {CHAR}, before a long row of {KINGS32}, in their chariots, one fist on his hip, looking up at the city on its hill. {NOWRITE}. Medium-wide view.",
  "He stands still in the chariot and looks up; the horses stand quietly." + NIN + SHUT)
M('A03a', "In {PROOM}: an Aramean messenger with a curled black beard in a blue and red robe stands with his chin up before {AHAB}, who sits on a chair and grips its arms. {TWO}. {GRAVE}. Medium view.",
  "The messenger speaks haughtily; the king sits still with closed lips." + N('two men') + LIPS)
M('A04a', "Close view of {AHAB}, pale, his eyes lowered, giving in. {ONE}. Behind him only a plain, pale stone wall.",
  "He speaks low, his eyes lowered." + N('one man') + LIPS)
P('A06a', "Painted as a dark threat: {ARAMH}, drag chests, cloths and golden vessels down the steps of a rich house, while women and children press themselves against a wall. {NOGORE}. Medium-wide view.", 'I')
M('A07a', "In {PROOM}: {AHAB}, has risen and spreads his hands before {ELDERSK}, who stand in a half circle round him. {GRAVE}. Medium-wide view.",
  "The king speaks with spread hands; the old men stand still and listen with closed lips." + NIN)
M('A08a', "Close view of three of the {ELDERSK}, shaking their heads firmly, one with his staff planted hard on the floor. {THREE}. {GRAVE}.",
  "The three shake their heads slightly, only a little." + N('three men') + SHUT)
M('A09a', "Medium-close view: {AHAB}, upright now, one hand held out flat in refusal toward a messenger with a curled black beard, seen from behind on the left. {TWO}. Pale stone wall.",
  "The king speaks firmly, his flat hand held out and still." + N('two men') + LIPS)
M('A10a', "In {TENTR}: {BENHADAD}, red with rage, crushes a handful of dry dust in his lifted fist so that it runs out between his fingers. {ONE}. Medium-close view.",
  "He speaks in rage; dust runs out of his fist." + N('one man') + LIPS)
P('A11a', "Close view: a leather corselet, a plain bronze cap and a sheathed sword lie ready on a wooden bench in cold morning light. {NOPEOPLE}. {NOWRITE}.")
M('A12a', "At noon in {TENTR}: {BENHADAD}, sits with a big cup in his hand among about ten {KINGS32}, who lie on cushions, drunk and laughing, and points out of the tent with his other hand. {NOGORE}. Medium-wide view.",
  "He keeps pointing out of the tent and speaks one short order; the others stay on their cushions." + NIN)
# ===== B: 20:13-21 the first battle
M('B13a', "On the city wall in bright daylight {PROPHET}, on the left, points with a stretched-out arm down at the endless enemy camp and speaks to {AHAB}, on the right. {TWO}. Medium view.",
  "The man on the left speaks, his arm stretched out and still; the king looks down at the camp." + N('two men') + LIPS)
M('B14a', "Close view of {AHAB}, in doubt, and {PROPHET}, who looks him straight in the eyes. {TWO}. Only sky behind. {NOHALO}.",
  "The prophet speaks quietly; the king listens with closed lips." + N('two men') + LIPS)
M('B15a', "Inside the city gate stand {YOUNGO}, in close, straight rows, their shields on their arms; behind them, out of focus, {ISRH}. {GRAVE}. Medium-wide view.",
  "The young men stand still and breathe; one tightens his grip on his shield." + NIN + SHUT)
M('B16a', "In glaring noon light the plain wooden gate of {SAMARIA}, stands open and a small, close column of {YOUNGO}, marches out and down the road. {NOGORE}. Wide view from the side.",
  "The column marches slowly on in the direction it already faces." + SKY)
P('B19a', "{YOUNGO}, run in a line with lifted shields down the slope against the camp; before them {ARAMH}, start back, surprised. {NOGORE}. Wide view.")
M('B20a', "{BENHADAD}, without his cap, bends low over the neck of a galloping brown horse and looks back in panic, a few riders round him in the dust. {NOGORE}. Medium-wide view.",
  "The horses gallop on in place through the dust; the king looks back." + NIN)
P('B20b', "Seen from the hill: thousands of tiny fleeing men, horses and loose chariots pour away over a brown plain in clouds of dust, small rows of {ISRH}, behind them. {NOGORE}. Very wide view.")
M('B21a', "{AHAB}, in a bronze corselet, stands in {CHAR}, at the head of {ISRH}, among captured, empty enemy chariots at evening, one fist lifted in triumph. {NOGORE}. Medium-wide view.",
  "He holds up his fist; the soldiers stand still. The horses stand quietly." + NIN + SHUT)
# ===== C: 20:23, 26-34 Aphek
M('C23a', "In {TENTR}: two bald, bearded court officials in long yellow robes talk eagerly to {BENHADAD}, who sits sullen on a chair; one points with a flat hand as over a plain. {THREE}. Medium view.",
  "One official speaks and moves his flat hand slowly; the others listen with closed lips." + N('three men'))
P('C23b', "{EMPTY}. On the left steep, green hills in sunlight, on the right a wide, flat, yellow plain under a grey sky, side by side. Dry land, no sea, no lake. Very wide view.", 'I')
M('C26a', "In spring, with red anemones in the grass, an endless army of {ARAMH}, with horses and chariots marches over a wide plain toward a walled town at the foot of the hills. {NOGORE}. Very wide view.",
  "The far army moves very slowly on in the same direction; the flowers in front stir a little." + SKY)
M('C27a', "Seen from above on a huge, flat, brown plain: two very small, close groups of tents and men on the left, and opposite them on the right the whole land to the horizon dark with countless tents and men. Dry land, no sea, no lake. {NOGORE}. Very wide view.",
  "Thin smoke rises from the many far fires." + NIN)
M('C28a', "{PROPHET}, stands before {AHAB}, in his tent door in the first light and stretches out both arms, one toward the hills, one toward the plain. {TWO}. {NOHALO}. Medium view.",
  "The prophet speaks, his arms stretched out and still; the king listens with closed lips." + N('two men') + LIPS)
P('C29a', "On a brown plain in a storm of dust {ISRH}, press forward in close rows against a wavering, dark mass of spears and shields. {NOGORE}. Wide view.")
P('C30a', "The high, brown stone wall of a town leans outward and breaks along its whole length in a huge cloud of dust. {NOPEOPLE}. {NOGORE}. Very wide view.")
M('C30b', "{BENHADAD}, his robe torn and dusty, crouches in the corner of a tiny, dark, inner room behind grain sacks and listens, his eyes wide. {ONE}. {NOGORE}. Medium-close view.",
  "He crouches still and breathes fast; only his eyes move." + N('one man') + SHUT)
M('C31a', "By the light of one small clay oil lamp two bald, bearded officials hold out to {BENHADAD}, a rough grey sackcloth and a rope. {THREE}. {GRAVE}. Medium view.",
  "One official speaks in a whisper; the king looks at the rope in his hands." + N('three men'))
M('C32a', "Three bearded Arameans, sackcloth tied round their waists over long tunics and ropes round their heads, kneel in the dust before {AHAB}, who looks down at them from {CHAR}. {FOUR}. Medium-wide view.",
  "The three kneel still with bowed heads; the king looks down at them." + N('four men') + SHUT)
M('C32b', "Close view of {AHAB}, taken by surprise, flattered, one eyebrow lifted, almost smiling. {ONE}. Only sky behind.",
  "He speaks with a slight smile." + N('one man') + LIPS)
M('C33a', "{AHAB}, stands in {CHAR}, and gives his hand to {BENHADAD}, in his torn robe, to help him up beside him; bearded soldiers look on in silence. {NOGORE}. Medium view.",
  "The two hold each other's hand and look at one another; the soldiers stand still." + NIN + SHUT)
M('C34a', "{AHAB}, and {BENHADAD}, side by side at a wooden table in a tent, clasp each other's forearms over it like brothers. {TWO}. {NOWRITE}: nothing lies on the table. Medium view.",
  "The two hold each other's forearms and nod once." + N('two men') + SHUT)
# ===== D: 20:35-43 the prophet in disguise
M('D35a', "On a stony path {PROPHET}, holds his bare forearm out to a companion, a round-faced, brown-bearded man in a brown tunic, who shrinks back and shakes his head. {TWO}. {NOGORE}. Medium view.",
  "The man on the path holds his arm out; the companion shakes his head slightly." + N('two men') + SHUT)
P('D36a', "Dusk: on a lonely road between rocks stands one great, tawny lion with lifted head, and far behind it, small, one man in a brown tunic stands still. Exactly one lion and one man. {NOGORE}. Wide view.")
P('D37a', "On the same stony path a strong, black-bearded man lowers a wooden stick and looks, dismayed, at {PROPHET}, who holds his forehead with one hand and nods to him in thanks. {TWO}. {NOGORE}. Medium view.")
M('D38a', "At the roadside {PROPHET}, sits on a stone, a broad, dirty linen bandage wound over his forehead and eyes, and waits, while far off a chariot comes along the road. {ONE} near us. {NOGORE}. Medium-wide view.",
  "He sits quite still, his head lowered; only his chest rises and falls." + NIN + SHUT)
M('D39a', "{PROPHET}, with a broad linen bandage over his forehead and eyes, stands in the road and holds up both hands before {AHAB}, who looks down at him from {CHAR}. {TWO}. {NOGORE}. Medium view.",
  "The bandaged man speaks with lifted hands; the king listens with closed lips." + N('two men') + LIPS)
P('D39b', "Painted as something told: in the dust of a battle a soldier with a spear stands guard over a bound prisoner in a blue tunic, who sits on the ground. {TWO}. {NOGORE}. Medium view.")
M('D40a', "Close view of {AHAB}, cold and quick to judge, one hand cutting through the air. {ONE}. Only sky behind.",
  "He speaks one short, hard sentence; his hand stays still." + N('one man') + LIPS)
M('D41a', "Close view of {PROPHET}, who has just pulled the linen bandage from his face and holds it in his hand, his burning eyes on us. {ONE}. {NOGORE}. {NOHALO}. {HILLBG}.",
  "He looks straight at us; the bandage hangs still in his hand." + N('one man') + SHUT + EYES)
M('D42a', "{PROPHET}, stands in the road, the bandage in one hand, and points with the other straight at {AHAB}, who sits rigid in {CHAR}, struck. {TWO}. {GRAVE}. Medium view.",
  "The prophet speaks, his arm pointing and still; the king stares at him with closed lips." + N('two men') + LIPS)
P('D43a', "Evening rain: {AHAB}, sullen, his mantle drawn over his shoulders, drives in {CHAR}, toward {SAMARIA}, his soldiers silent behind him. {NOGORE}. Wide view.")
# ===== E: 21:1-7 Naboth's vineyard
M('E01a', "{VINEY}, right beside the high garden wall of {PALACE}; between the vines, small, works {NABOTH}. {ONE}. Morning sun. Wide view.",
  "The old man stands among the vines and touches a bunch of grapes; the leaves stir very lightly." + N('one man'))
M('E01b', "Close view of {NABOTH}, holding a heavy bunch of dark-blue grapes in both hands with a tender smile, his lips closed. {ONE}. Vine leaves behind him.",
  "He looks at the grapes and breathes quietly." + N('one man') + SHUT)
M('E02a', "In {VINEY}: {AHAB}, in his fine robe, with an open, inviting hand, stands before {NABOTH}, who has straightened up from his work with a pruning knife in his belt. {TWO}. Medium view.",
  "The king speaks and holds his open hand still; the old man listens with closed lips." + N('two men') + LIPS)
M('E03a', "Close view of {NABOTH}, calm and firm, one hand flat on the thick, twisted trunk of an old vine. {ONE}. Vine leaves behind him.",
  "He speaks calmly and keeps his hand on the vine." + N('one man') + LIPS)
P('E03b', "Painted as a memory in soft, golden light: an old Israelite farmer, his son and his small grandson plant a young vine together on a stone terrace. {THREE}. Medium view.", 'I')
M('E04a', "In {BEDR}: {AHAB}, lies on the bed with his face to the wall, his arms crossed; a tray with roast meat, bread and fruit stands untouched beside him. {ONE}. Medium view.",
  "He lies still with his face to the wall and breathes." + N('one man') + SHUT)
M('E05a', "In {BEDR}: {JEZEBEL}, has come in and stands at the foot of the bed, one hand on her hip, looking down at {AHAB}, who lies turned away. {TWO}. Medium view.",
  "She speaks and looks down at him; he does not move." + N('two people'))
M('E06a', "Close view of {AHAB}, half risen on one elbow on the bed, complaining like a child. {ONE}. Purple hangings behind.",
  "He speaks peevishly." + N('one man') + LIPS)
M('E07a', "Close view of {JEZEBEL}, with a cool, sure smile, her chin lifted. {ONE}. Dark cedar wall behind.",
  "She speaks softly, her head still." + N('one woman') + " Her lips barely part.")
# ===== F: 21:8-16 the murder
M('F08a', "By lamplight at a table {JEZEBEL}, sits before several rolled, blank papyrus letters and presses a plain signet ring into a lump of soft, dark clay on one of them. {ONE}. {NOWRITE}. Medium view.",
  "She presses the ring into the clay and holds it there." + N('one woman') + " Her lips stay closed.")
P('F08b', "Close view: a row of small rolled papyrus letters, tied with string, each closed with one round lump of dark clay, in lamplight. {NOPEOPLE}. {NOWRITE}.")
P('F09a', "Close view of the dark, beautiful, pitiless eyes of {JEZEBEL}, lit from below by one small flame. {ONE}. Dark background.", 'I')
M('F11a', "In a town house room three elders of Jezreel, grey-bearded men in brown robes, stand round an opened, blank papyrus letter, one of them pale, one looking at the floor. {THREE}. {GRAVE}. {NOWRITE}. Medium view.",
  "They stand still; one slowly lowers the letter." + N('three men') + SHUT)
M('F12a', "In {GATESQ}: a crowd in dark, plain clothes sits on the ground with bowed heads; on a raised stone seat in front sits {NABOTH}, puzzled. {GRAVE}. Wide view.",
  "The people sit still with bowed heads; the old man looks round at them." + NIN + SHUT)
M('F13a', "In {GATESQ}: {SCOUN}, stand opposite {NABOTH}, and point at him with stretched-out arms; he has risen, thunderstruck, his open hands before him. {THREE} in front. {NOGORE}. Medium view.",
  "The two men point and shout; the old man stands still with open hands." + N('three men in front'))
P('F13b', "Seen from behind, a dark crowd drives one old man with white hair out through a plain town gate toward open, stony ground. {NOGORE}. Every hand is empty: no stones. Wide view.")
P('F13c', "{EMPTY}. Dusk on a stony field outside a town: a heap of rough field stones, and beside it a green-brown mantle and one sandal. {NOGORE}. Wide, silent view.")
P('F14a', "Close view: a trampled, crushed bunch of dark-blue grapes lies in the dust of a road. {NOPEOPLE}. {NOWRITE}.", 'I')
M('F15a', "In {BEDR}, in bright morning light: {JEZEBEL}, has drawn back the hanging and holds out her hand to {AHAB}, who sits up in bed and stares at her. {TWO}. Medium view.",
  "She speaks lightly and holds out her hand; he stares at her with closed lips." + N('two people'))
M('F16a', "{AHAB}, walks alone between the vines of {VINEY}, one hand trailing over the grapes, his face half pleased, half afraid. {ONE}. Medium-wide view.",
  "He stands among the vines and lets his hand rest on the grapes." + N('one man') + SHUT)
# ===== G: 21:17-29 Elijah
M('G17a', "On a bare hill {ELIJAH}, stands with lifted face and listens; clear, golden light falls on him from the left. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.",
  "He stands quite still and listens; the light does not change." + N('one man') + SHUT + EYES)
P('G18a', "{ELIJAH}, seen from behind, strides down a hill road toward a green valley with {PALACE}, and a vineyard. {ONE}. Wide view.")
P('G19a', "Dusk outside a town wall: two lean, grey-yellow dogs stand with lowered heads by a heap of rough stones. Exactly two dogs. {NOPEOPLE}. {NOGORE}. Wide view.")
M('G20a', "In {VINEY}: {ELIJAH}, stands suddenly between the vines on the left before {AHAB}, on the right, who starts back. {TWO}. {NOHALO}. Medium view.",
  "The two stand face to face and look at one another without moving." + N('two men') + SHUT)
M('G20b', "Close view of {AHAB}, caught, his lips twisted, hate and fear in his eyes. {ONE}. Vine leaves behind him.",
  "He speaks through his teeth." + N('one man') + LIPS)
M('G21a', "Close view of {ELIJAH}, terrible in his calm, his grey eyes fixed on someone outside the picture on the right. {ONE}. {NOHALO}. Dark storm sky behind.",
  "He speaks slowly, his head still." + N('one man') + LIPS + EYES)
P('G22a', "{EMPTY}. A great house of pale stone lies in ruins under a grey sky, grass growing between fallen walls and burnt beams. No columns. Wide view.", 'I')
P('G23a', "Close view: {JEZEBEL}, stands high above at a small square window of a stone wall and looks down, proud and beautiful, evening shadow creeping up the wall. {ONE}. View from below.")
P('G24a', "{EMPTY}. Dark birds circle, small and high, over a bare, stony field in a yellow evening light. {NOGORE}. Very wide view.")
M('G26a', "By night {AHAB}, kneels with lifted hands before a small, crude bronze figure of a striding man with a tall cap on a stone block; behind him stands {JEZEBEL}, her hand on his shoulder. {TWO}. Two small fires. Medium view.",
  "The fires flicker; the two do not move." + N('two people') + SHUT)
M('G27a', "On the bare stone floor of a dark room {AHAB}, in rough grey sackcloth, his hair in disorder, without his gold band, lies stretched out with his forehead on his arms. {ONE}. {NOGORE}. Medium view.",
  "He lies still; his shoulders rise and fall." + N('one man'))
M('G27b', "In grey morning light {AHAB}, in rough grey sackcloth and barefoot, goes with bowed head slowly past his own astonished servants along a plain stone wall. {GRAVE}. Medium-wide view.",
  "He stands with bowed head; the servants look at him and do not move." + NIN + SHUT)
M('G29a', "{ELIJAH}, sits on a rock at evening, his mantle drawn round him, his hard face softened by wonder, clear golden light on it. {ONE}. {FORMLESS}. {NOHALO}. Medium view.",
  "He listens and slowly lowers his eyes; the light does not change." + N('one man') + SHUT + EYES)
P('G29b', "{EMPTY}. Night over a vineyard and a dark palace: one last small light burns in a window, and behind the hills stands a black wall of storm that does not come nearer yet. Wide view.", 'I')

NOTES = [
 "Text: 1 Kings 20:1-16, 19-21, 23, 26-43 and 21:1-29, every verse whole, cut from the BSB by program (pipeline/author.py).",
 "Left out: 20:17-18 (the scouts and Ben-hadad's order to take them alive), 20:22 (the prophet's warning of the next spring), 20:24-25 (the reorganised army). The 'also' passages 2 Chronicles 10-20 are told in s06e01a, b and f.",
 "Speakers: BH Ben-hadad (20:3-12), AB Ahab, PE the elders and the people, PR the prophet (the text does not say whether 20:13, 20:28 and 20:35-42 are the same man; one figure and voice are used: I), SV servants and messengers, NA Naboth, JZ Jezebel, SC the two scoundrels, G the LORD, EJ Elijah. 21:25-26 stay with the narrator.",
 "LITE unit. Still ids: A = 20:1-12, B = 20:13-21, C = 20:23-34, D = 20:35-43, E = 21:1-7, F = 21:8-16, G = 21:17-29, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred.",
 "Ahab and Jezebel are the sheets of s06e01c, Elijah the sheet of s08e05a. New sheets: REF-BEN-HADAD (also 1 Kings 22 and 2 Kings 6-8), REF-NABOTH, REF-PROPHET-SAMARIA.",
 "The dead are spoken of and not shown: 20:29-30 dust and a falling wall; 20:36 a lion on a road; 21:13 the crowd with empty hands, then a heap of stones with a mantle and a sandal; 21:19 two dogs by stones, no blood. 20:37 the blow has already fallen and no wound is seen.",
 "20:29-30 the numbers are spoken as written.",
]
finish(ID, "Naboth's Vineyard", "1 Kings 20-21", C, B, VO, NOTES, ["Every spoken word is Scripture: 1 Kings 20 and 21, a few verses left out.", "The imagery is artistic interpretation."], a['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); have = {(20 if s['id'][0] in 'ABCD' else 21, int(s['id'][1:3])) for s in J['stills'] if s['tag'] != 'REF'}
print('no picture of its own:', [b['id'] for b in J['beats'] if (b['ref']['ch'], b['ref']['v'][0]) not in have], sum(len(s['text'].split()) for b in J['beats'] for s in b['segs']), 'words')
