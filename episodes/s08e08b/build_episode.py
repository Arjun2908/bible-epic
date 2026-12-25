#!/usr/bin/env python3
"""Builds episodes/s08e08b/episode.json (Luke 24:25-43; John 20:21-31; John 21:1-14). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's08e08b'; a = L('s08e01a'); b = L('s08e02b'); s7 = L('s08e07a'); s2 = L('s08e02d'); t = L('s08e03b'); r = L('s08e08a')
C = {'JESUS': a['characters']['JESUS'], 'THOMAS': dict(t['characters']['THOMAS'], voice='am_echo'), 'CLEO': r['characters']['CLEO'], 'COMP': r['characters']['COMP']}
C.update({k: b['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'NATHANAEL']})
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'NOPEOPLE', 'NOHALO', 'IMAGINED', 'MEMORY', 'NOWRITE', 'HILLTOWN', 'FORMLESS']}
B['THREE'] = r['blocks']['THREE']; B['ROADE'] = r['blocks']['ROADE']; B['ROADBG'] = r['blocks']['ROADBG']; B['TOMBX'] = r['blocks']['TOMBX']
B.update({k: b['blocks'][k] for k in ['EMPTY', 'FOUR']}); B.update({k: s7['blocks'][k] for k in ['UPPER', 'UBG', 'NIGHTST', 'BELOVED', 'FLATBREAD']}); B.update({k: s2['blocks'][k] for k in ['LAKE', 'LAKEBG', 'BOAT']})
B.update({
 "HOOD": "his mantle drawn over his head like a traveller",
 "WOUNDS": "In the middle of each of his open palms is one single small, round, dark, healed nail wound, plainly seen; no blood",
 "EROOM": "a small, plain room of a village house at dusk: bare walls of brown clay plaster, a floor of beaten earth with woven mats, one low wooden table no higher than a man's knee, one small open clay oil lamp on it; no chairs, no windows, no pictures",
 "EBG": "Behind there is only a bare wall of brown clay plaster in dim lamplight, out of focus: no windows, no pictures, no cross",
 "DISC": "bearded, grown Jewish men in plain wool tunics of brown, green, grey and dull red",
 "DAWNL": "in early morning light under a pale, even grey-gold sky; the sun is not seen",
 "SHOREBG": "Behind there are only a pebble beach and calm lake water in early morning light, out of focus: no buildings",
 "COALS": "a small, low charcoal fire of glowing embers between a few stones on the pebbles, with a few whole fish lying on it and flat, round loaves of bread on a flat stone beside it; no flames, no pan, no grill",
 "NETF": "a brown linen net bulging with large silver fish",
})
VO = {"JS": "am_adam 1", "CL": "bm_daniel", "DI": "am_eric", "TH": "am_echo", "PE": "am_onyx 1", "BD": "am_liam -1"}
SP = {('LUK', 24, 25): 'JS', ('LUK', 24, 26): 'JS', ('LUK', 24, 29): 'CL', ('LUK', 24, 32): 'CL', ('LUK', 24, 34): 'DI', **{('LUK', 24, v): 'JS' for v in (36, 38, 39, 41)},
      **{('JHN', 20, v): 'JS' for v in (21, 22, 23, 26, 27, 29)}, ('JHN', 20, 25): ['DI', 'TH'], ('JHN', 20, 28): 'TH',
      ('JHN', 21, 3): ['PE', 'DI'], ('JHN', 21, 5): ['JS', 'DI'], ('JHN', 21, 6): 'JS', ('JHN', 21, 7): 'BD', ('JHN', 21, 10): 'JS', ('JHN', 21, 12): ['JS', 'DI']}
beats([('LUK', 24, 25, 43), ('JHN', 20, 21, 31), ('JHN', 21, 1, 14)], SP)
KEEP = " Everything else in the picture is a still painting and stays exactly as it is painted, the sky too. No one new enters."
LAKES = " The lake is a flat, painted surface that does not move: no waves, no foam, no rings, no drops."
HSTILL = " His hands stay exactly where and as they are painted."

# ===== Luke 24:25-43
S('A25a', "Close view, from the chest up, of {JESUS}, {HOOD}, speaking earnestly and kindly, with a grave look. {ONE}. {ROADBG}. The sky behind his head is even and dull.",
  "He speaks a few grave words." + LIPS + EYES + MANT + KEEP)
S('A26a', "On the road {JESUS}, {HOOD}, in the middle, his hands hidden in the folds of his mantle, speaks, while {CLEO}, on the left and {COMP}, on the right walk beside him and listen with deep attention. {THREE}: three men. {ROADBG}. Medium view.",
  "Only the man in the middle speaks; the other two listen with closed lips. All three stay fully in the picture. Exactly three men." + LIPS + MANT + KEEP)
S('A27a', "{MEMORY}. An old man with a long white beard, in a tan tunic and a charcoal mantle, seen from behind, stands with a straight staff on a bare mountain and looks up at soft light in a dark cloud. {ONE}. {FORMLESS}. Wide view.", '', 'I')
S('A27b', "{MEMORY}. Close view of a pair of old hands holding a half-open leather scroll in dim lamplight; the open part is turned away from us, so that only its plain back is seen. {HANDS}: exactly two hands. {NOWRITE}.", '', 'I')
S('A27c', "{ROADE}: three men, small in the wide land, seen from behind, walk away from us side by side: the one in the middle has a cream mantle drawn over his head, the one on the left is tall, in a dark-brown mantle, the one on the right is short, in a dark-green mantle. {THREE}. Very wide view.",
  "The three men walk slowly on, away from us, seen from behind the whole time, and stay small. Exactly three men." + AIR + KEEP)
S('A28a', "Late afternoon, long shadows: at a fork in a stony road {JESUS}, {HOOD}, on the right, has already gone a few steps ahead on the road that leads on; {CLEO}, and {COMP}, on the left, have stopped at the path that leads to {HILLTOWN}, far behind them. {THREE}: three men. Wide view.",
  "The man on the right stands with one foot forward, ready to go on; the two others look at him. Nobody leaves the picture. Exactly three men." + MANT + KEEP)
S('A29a', "{CLEO}, on the left, and {COMP}, beside him, plead with {JESUS}, on the right, {HOOD}, his hands hidden in its folds. The old man holds out both open hands toward the village behind him. {THREE}: three men. A plain evening sky in dull orange and grey, no sun. Medium view.",
  "The old man speaks pleading words, his hands staying as they are painted; the man on the right listens with closed lips. Exactly three men." + LIPS + MANT + KEEP)
S('A29b', "Dusk: seen from behind, {JESUS}, {HOOD}, goes in through the low, plain doorway of a small field-stone house, and {CLEO}, beside the doorway invites him in with one open hand. {TWO}: two men. Medium-wide view.", '')
S('A30a', "{EROOM}: at the low table {JESUS}, his head now bare, reclines in the middle and holds up one flat round loaf in both hands, his eyes raised in prayer; {CLEO}, on the left and {COMP}, on the right recline and watch him. {THREE}: three men. Medium view.",
  "He holds the bread still and speaks a quiet blessing; the two others watch. Exactly three men." + LIPS + MANT + KEEP)
S('A30b', "Very close view: two hands of a man with cream wool sleeves break {FLATBREAD}, in two over a plain wooden table; on the back of each hand is one single small, round, dark, healed scar, no blood. {HANDS}: exactly two hands. {EBG}.",
  "The two hands hold the two halves of the bread and draw them a finger's breadth apart. Exactly two hands. No crumbs fly. Everything else is a still painting.", 'I')
S('A31a', "Close view of the faces of {CLEO}, on the left and {COMP}, on the right, side by side at the table, each holding a piece of flat bread, their eyes wide open in sudden recognition. {TWO}: two men. {EBG}. {NOHALO}.",
  "Their eyes widen and they draw in their breath; their lips stay closed and they do not smile. Exactly two men." + EYES + KEEP)
S('A31b', "{EROOM}: {CLEO}, on the left and {COMP}, on the right stare across the low table at the empty mat and cushion between them, where nobody is; on the table before the empty place lie two halves of a broken flat loaf. {TWO}: two men. Medium view.",
  "The two men stare at the empty place without moving. The place stays empty from the first moment to the last. Exactly two men." + KEEP)
S('A32a', "{EBG}. {CLEO}, on the left and {COMP}, on the right have sprung to their feet and look at each other, shaken with joy; the younger man presses one hand to his heart. {TWO}: two men. Medium view, from the waist up. {NOHALO}.",
  "The older man speaks a few moved words; the younger keeps his hand on his heart. Exactly two men." + LIPS + EYES + KEEP)
S('A33a', "Night, faint moonlight: {CLEO}, and {COMP}, hurry toward us along a stony road through dark hills, their mantles gathered up, eager and glad. {TWO}: two men. Medium-wide view.",
  "The two men hurry forward two steps and stay fully in the picture. Lips stay closed. Exactly two men." + AIR + KEEP)
S('A33b', "{NIGHTST}: seen from behind, two men, a tall one in a dark-brown mantle and a short one in a dark-green mantle, knock at a heavy, shut, plain plank door. {TWO}. Medium-wide view.", '')
S('A34a', "{UPPER}: {PETER}, {JOHN_Z}, {JAMES_Z}, and {ANDREW}, stand upright close together and look toward us, as at friends who have just come in, their faces moved and full of solemn wonder; the man in dull green holds out one open hand in welcome. Lips closed, no one smiles broadly. {FOUR}: four men. {NOHALO}. Medium view.",
  "The man in dull green speaks a few glad words, his hand staying where it is painted; the others look toward us without moving. Exactly four men." + LIPS + KEEP)
S('A35a', "{UPPER}: {CLEO}, and {COMP}, stand on the left and tell their story; the old man shows with his two hands how bread is broken; {DISC}, sit and stand on the right and listen, amazed. {NOHALO}. Medium-wide view.",
  "The old man speaks, his two hands staying before his breast; the others listen without moving, their lips closed." + LIPS + KEEP)
S('A36a', "{UPPER}: {JESUS}, stands quietly in the middle of the room, his arms at his sides; on both sides {DISC}, start back from him. The heavy door behind him is shut. He is lit only by the same warm lamplight as everyone else. Medium-wide view.",
  "He stands still and speaks a few quiet words; the men on both sides stare at him and do not move. The door stays shut." + LIPS + MANT + KEEP)
S('A37a', "Close view of the frightened faces of {PETER}, on the left, {JAMES_Z}, in the middle and {ANDREW}, on the right, pressed together against a bare wall, eyes wide with fear. {THREE}: three men. {UBG}.",
  "The three men stare in fear and breathe quickly; their lips stay closed. Exactly three men." + EYES + KEEP)
S('A38a', "Close view, from the chest up, of {JESUS}, looking at someone out of the picture with calm kindness and asking a question. {ONE}. {UBG}.",
  "He asks a few quiet words." + LIPS + EYES + MANT + KEEP)
S('A39a', "Close view, from the waist up, of {JESUS}, holding out both open hands toward us, palms up. {WOUNDS}. He looks at us calmly. {ONE}. {UBG}.",
  "He stands still and speaks quietly; the marks in his palms stay the same." + HSTILL + LIPS + EYES + MANT + KEEP)
S('A40a', "Close view, from above, of the two feet of a man in simple sandals below the hem of a cream wool tunic, standing on a woven mat; on the top of each foot is one single small, round, dark, healed nail wound, no blood. Only the feet and the hem are seen, no face. Exactly two feet.", '')
S('A41a', "{UPPER}: {PETER}, {JOHN_Z}, and {ANDREW}, stand close together, half laughing and half unbelieving, hands at their cheeks and hearts, and look at someone out of the picture. {THREE}: three men. Medium view. {NOHALO}.",
  "The three men look on in amazement; one slowly shakes his head. Exactly three men. No teeth show." + EYES + KEEP)
S('A42a', "Close view: a rough hand with a rust-brown sleeve on the left holds out a plain clay plate with one piece of broiled fish; on the right the open hand of a man with a cream wool sleeve is held out to take it; in its palm is one single small, round, dark, healed nail wound, no blood. {HANDS}: exactly two hands. {UBG}.", '')
S('A43a', "{UPPER}: {JESUS}, sits on a mat at a low table with a clay plate before him and eats a small piece of fish which he holds in one hand; round him {DISC}, sit and kneel and watch with growing joy. Medium view.",
  "He chews slowly and quietly with closed lips; the others watch him without moving. His hand stays before his breast." + MANT + KEEP)

# ===== John 20:21-31
S('B21a', "{UPPER}: {JESUS}, stands on the left with one open hand held out over them in blessing; on the right {PETER}, {JOHN_Z}, {JAMES_Z}, and {ANDREW}, stand before him and look at him with quiet joy. There is a clear gap between his hand and them. Exactly five men. Medium view.",
  "He speaks quietly, his hand staying where it is painted; the four others listen with closed lips. Exactly five men." + LIPS + MANT + KEEP)
S('B21b', "{IMAGINED}. {EMPTY}. A wide land seen from a high hill, with many plain paths going out from one place in every direction over hills and plains toward a far sea. Very wide view.", '', 'I')
S('B22a', "Close view, from the chest up, of {JESUS}, in three-quarter profile, his lips a little parted, breathing out softly toward someone out of the picture, his eyes kind. No vapour, no light and nothing at all is seen in the air. {ONE}. {UBG}.",
  "He breathes out quietly through his parted lips. The air before him stays clear and empty: nothing is seen in it." + EYES + MANT + KEEP)
S('B22b', "{UPPER}: {PETER}, {JOHN_Z}, {JAMES_Z}, and {ANDREW}, stand side by side with closed eyes and lifted, still faces, as if a gentle wind passed over them; their hair and the edges of their mantles stir. {FOUR}: four men. Medium view. {NOHALO}.",
  "The four men stand with closed eyes and breathe in deeply. Exactly four men. Nothing is seen in the air." + KEEP)
S('B23a', "{IMAGINED}. Two bearded men in plain brown and grey wool tunics, once enemies, stand before a plain house and hold each other by the forearms, making peace, one with a bowed head. {TWO}: two men. Medium view.", '', 'I')
S('B24a', "Evening in {STREETJ2}: {THOMAS}, walks alone toward us with bowed head and closed face, wrapped in his mantle. {ONE}. Medium-wide view.",
  "He walks slowly forward two steps and stays fully in the picture. His lips stay closed. Exactly one man." + AIR + KEEP)
S('B25a', "{UPPER}: {PETER}, {JOHN_Z}, and {ANDREW}, on the left, speak eagerly to {THOMAS}, who stands on the right with folded arms and a doubtful, wounded face. {FOUR}: four men. Medium view. {NOHALO}.",
  "Only the man in rust-brown speaks; the one in moss-green on the right listens with folded arms and closed lips. Exactly four men." + LIPS + KEEP)
S('B25b', "Close view, from the waist up, of {THOMAS}, speaking hard words in grief, looking down at the forefinger of his own right hand, which he holds before him. {ONE}. {UBG}. {NOHALO}.",
  "He speaks slowly and bitterly, looking at his finger; his hand stays where it is." + LIPS + EYES + KEEP)
S('B26a', "Very close view of a heavy, plain plank door from inside, shut and barred with one thick wooden beam that lies level in two wooden brackets, in dim lamplight. {NOPEOPLE}. {NOWRITE}, no cross.", '')
S('B26b', "{UPPER}: {JESUS}, stands in the middle, calm, his arms at his sides; on the left, a step away, {THOMAS}, stares at him, thunderstruck; on the right stand {PETER}, and {JOHN_Z}. {FOUR}: four men. The heavy door behind is shut and barred. Medium-wide view.",
  "He stands still and speaks a few quiet words; the others look at him without moving. The door stays shut. Exactly four men." + LIPS + MANT + KEEP)
S('B27a', "{JESUS}, on the right, holds out one open hand, palm up, toward {THOMAS}, on the left, and with his other hand points to his own side, over the tunic. In his open palm is one single small, round, dark, healed nail wound, no blood. Thomas looks down at the hand, trembling. {TWO}: two men. {UBG}. Medium view.",
  "The man on the right speaks quietly, his hands staying where they are painted; the other looks at the open hand. They do not touch. Exactly two men." + LIPS + MANT + KEEP)
S('B27b', "Very close view: the open hand of a man with a cream wool sleeve, palm up, with one single small, round, dark, healed nail wound in the middle of the palm, no blood; opposite it the forefinger of another man's hand with a moss-green sleeve has stopped a hand's breadth away. {HANDS}: exactly two hands. {UBG}.",
  "The finger trembles a little and does not come nearer; the open hand is quite still. The gap stays. Exactly two hands. Everything else is a still painting.", 'I')
S('B28a', "{THOMAS}, on the left, has fallen on both knees and looks up at {JESUS}, who stands on the right and looks down at him with love, his arms at his sides. {TWO}: two men. {UBG}. Medium view.",
  "The kneeling man speaks a few words, looking up; the other looks down at him with closed lips. Exactly two men. No one stands up." + LIPS + MANT + KEEP)
S('B28b', "Close view of the face of {THOMAS}, looking up, all doubt gone, overwhelmed, speaking. His face is dry. {ONE}. {UBG}. {NOHALO}.",
  "He speaks a few deeply moved words and looks up steadily; his face stays exactly as it is painted." + LIPS + EYES + KEEP)
S('B29a', "Close view, from the chest up, of {JESUS}, looking directly at us with great kindness, speaking. {ONE}. {UBG}.",
  "He looks at us and speaks a few quiet words." + LIPS + EYES + MANT + KEEP)
S('B29b', "{IMAGINED}. A crowd of ordinary men, women and children of many ages in plain wool and linen clothes of many ancient lands stands on an open hillside and looks up toward soft, even light, with quiet, trusting faces. {FORMLESS}. {NOHALO}. Wide view.",
  "The people stand still and look up, their lips closed; one child leans against its mother. The light stays exactly as it is painted: no rays, no sun, no shape in it." + KEEP, 'I')
S('B30a', "{MEMORY}. {JESUS}, bends down on a dusty village street to a lame man on a mat and takes him by the hand; bearded men and veiled women in plain wool stand behind and watch. Medium-wide view.", '', 'I')
S('B31a', "Close view of an old man's hand with a plain brown sleeve, holding a reed pen just above a sheet of papyrus that lies on a wooden table and is still quite empty, beside a small clay ink pot, in lamplight. Exactly one hand and no face. {NOWRITE}.", '', 'I')
S('B31b', "{NOPEOPLE}. {TOMBX}, {DAWNL}: the stone stands rolled aside and soft daylight falls into the empty, open doorway. Medium-wide view.", '')

# ===== John 21:1-14
S('C01a', "{EMPTY}. {LAKE}. Evening, a dull violet and gold sky without a sun, the water smooth as metal. Very wide view.", '')
S('C02a', "On a pebble beach at evening: {PETER}, stands and looks out over the lake; near him sit on stones {THOMAS}, {NATHANAEL}, {JAMES_Z}, and {JOHN_Z}, and behind them two other grown, bearded men in grey and brown wool tunics. Exactly seven men in all. {LAKEBG}. Medium-wide view. {NOHALO}.",
  "The seven men stay where they are and look out over the lake; one breathes deeply. Exactly seven men." + LAKES + KEEP)
S('C03a', "On a pebble beach at dusk {PETER}, on the left, speaks over his shoulder and lays one hand on the side of {BOAT}; {THOMAS}, and {JAMES_Z}, on the right, step toward him, ready to go with him. {THREE}: three men. {LAKEBG}. Medium view.",
  "The man at the boat speaks a few words, his hand staying on the boat; the two others look at him. Exactly three men." + LIPS + LAKES + KEEP)
S('C03b', "Night under a dark, starry sky: far out on a wide black lake one plain, heavy, open wooden rowing boat without any mast, pole or sail and with exactly seven small dark figures of men in it, all bareheaded, some hauling an empty, limp net over the side. No lamp, no moon. Wide view.",
  "The small figures stay where they are painted; only the two men at the net pull at it a very little. The number of men stays the same. Every star stays exactly where it is." + LAKES + KEEP)
S('C04a', "Early morning, a pale grey-gold haze over a calm lake: on the pebble shore, small and alone, stands a man in a cream mantle, seen from far away over the water from behind the dark side of a fishing boat, in which the backs of two men are seen. His face is too far away to be made out. Exactly three men in all. The sun is not seen. Wide view.",
  "The far man on the shore stands quite still and stays small; the two men in front, seen from behind, look across. Exactly three men." + LAKES + KEEP)
S('C05a', "On the pebble shore {DAWNL}: {JESUS}, seen from the side, calls across the water with one hand at his mouth. {ONE}. {LAKEBG}. Medium-wide view.",
  "He calls out a few words, his hand staying at his mouth." + MANT + LAKES + KEEP)
S('C05b', "In {BOAT}, on the calm lake {DAWNL}: {PETER}, {JAMES_Z}, and {NATHANAEL}, tired after the night, look toward the shore out of the picture; one holds up empty hands; an empty, limp brown net lies over the side. {THREE}: three men. {LAKEBG}. Medium view. {NOHALO}.",
  "One man calls back a single word and shakes his head slightly; the others look on. Exactly three men." + LIPS + LAKES + KEEP)
S('C06a', "In {BOAT}, {DAWNL}: {JAMES_Z}, and {THOMAS}, stand and throw a brown linen net over the side into the lake. {TWO}: two men. {LAKEBG}. Medium view. {NOHALO}.", '')
S('C06b', "In {BOAT}, {DAWNL}: {PETER}, {JAMES_Z}, {JOHN_Z}, and {THOMAS}, lean over the side and pull with all their strength at {NETF}, that lies heavy in the water and does not come up. {FOUR}: four men. {LAKEBG}. Medium view. {NOHALO}.",
  "The four men strain at the net and it does not move. No fish jumps. Exactly four men. Their heads stay as painted." + LAKES + KEEP)
S('C07a', "In {BOAT}, {DAWNL}: {BELOVED}, on the left, points with one outstretched arm to the shore out of the picture; {PETER}, on the right, looks where he points, his face lit up with sudden understanding. {TWO}: two men. {LAKEBG}. Medium view.",
  "The young man, his face turned away the whole time, keeps his arm outstretched; the other's eyes widen, his lips closed. Exactly two men." + LAKES + KEEP)
S('C07b', "{DAWNL}: {PETER}, fully dressed, his grey mantle tied round him with his belt, leaps feet first from the side of a wooden fishing boat toward the shallow lake, both arms spread, eager. {ONE}. {LAKEBG}. Medium-wide view.", '')
S('C08a', "{DAWNL}: {BOAT}, with six men in it comes toward the pebble shore in the foreground, some at the oars; behind the boat {NETF}, drags in the shallow water. Exactly six men. {LAKEBG}. Wide view.",
  "The boat stays at the same distance and the same size; the men at the oars lean slowly back. Exactly six men." + LAKES + KEEP)
S('C09a', "{NOPEOPLE}. On a pebble beach {DAWNL}: {COALS}. {LAKEBG}. Close view.",
  "The embers glow softly and evenly. No flame rises, no smoke. Everything else is a still painting.")
S('C10a', "On the pebble beach {DAWNL}: {JESUS}, stands beside {COALS}, and speaks to {PETER}, {JOHN_Z}, and {THOMAS}, who have stopped a few steps away on the right, wet and out of breath. {FOUR}: four men. {SHOREBG}. Medium-wide view.",
  "The man in the cream mantle speaks a few kind words; the three others stand still and look at him, their lips closed. Exactly four men." + LIPS + MANT + LAKES + KEEP)
S('C11a', "At the edge of the lake {DAWNL}: {PETER}, dripping wet, drags {NETF}, up onto the pebbles with both hands, leaning back with all his strength; behind him lies the empty boat. {ONE}: one man. Medium-wide view.",
  "He strains and leans back a little more; the net moves a hand's breadth and stays whole. No water pours. Exactly one man." + LAKES + KEEP)
S('C11b', "{NOPEOPLE}. Close view from above: a great heap of large, whole, silver fish in the brown mesh of a net on wet pebbles; every cord of the net is whole and unbroken.", '')
S('C12a', "{JESUS}, sits on his heels beside {COALS}, looks up and invites them with one open hand; in front of him {JAMES_Z}, {NATHANAEL}, and {PETER}, stand close together, shy and silent. {FOUR}: four men. {SHOREBG}. Medium view.",
  "The man in the cream mantle speaks a few kind words, his hand staying where it is painted; the three others look at him with closed lips. Exactly four men." + LIPS + MANT + KEEP)
S('C12b', "Close view of the faces of {THOMAS}, on the left and {JOHN_Z}, on the right, side by side, who glance at each other in silent, awed certainty. {TWO}: two men. {SHOREBG}. {NOHALO}.",
  "The two men glance at each other and say nothing; their lips stay closed and they do not smile. Exactly two men." + EYES + KEEP)
S('C13a', "On the pebble beach {DAWNL}: {JESUS}, holds out a flat round loaf to {PETER}, who sits on a stone on the right and receives it with both hands; {JOHN_Z}, and {NATHANAEL}, sit beside him and already hold bread. {FOUR}: four men. {SHOREBG}. Medium view.",
  "The bread stays between the two men's hands; the one in the cream mantle looks at the other with kindness. Exactly four men. Lips stay closed." + MANT + KEEP)
S('C13b', "Close view: the hand of a man with a cream wool sleeve holds out a small broiled fish on a piece of flat bread; on the back of the hand is one single small, round, dark, healed scar, no blood; a rough, wet hand with a rust-brown sleeve reaches to take it. {HANDS}: exactly two hands. {SHOREBG}.", '', 'I')
S('C14a', "Wide view of a pebble beach {DAWNL}: exactly seven bearded men in plain wool tunics of brown, green, grey, blue and dull red sit in one single curved row on the pebbles, none hidden behind another: three on the left of a small fire of glowing embers and four on the right of it; between the three and the four, behind the embers, stands {JESUS}. Nobody sits in front of the fire. The empty boat and the full net lie at the edge of the calm lake. Eight men in all. {LAKE}.",
  "The men sit quietly and eat; nobody stands up. Exactly eight men. The people stay small." + MANT + LAKES + KEEP)

B['STREETJ2'] = "a narrow, stepped street in Jerusalem between plain, flat-roofed houses of pale limestone, in blue-grey evening shadow; no arches, no domes, no signs, no lamps"
NOTES = [
 "Text: Luke 24:25-43, John 20:21-31 and John 21:1-14, every listed verse complete, one beat per verse, cut from the BSB by program (pipeline/author.py). John 20:19-20 is not in the unit's list and is not spoken (Luke 24:36-40 tells the same evening). The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology.",
 "Speakers: N narrator, JS Jesus, CL Cleopas (also for both in 24:29 and 24:32), DI the disciples together, TH Thomas, PE Peter, BD the disciple whom Jesus loved.",
 "Still ids: A = Luke 24, B = John 20, C = John 21, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. A lean unit (budget): objects, landscapes and some hand pictures have no clip.",
 "The wounds: healed, without blood, in the palms (the text says 'hands') and on the feet (Luke 24:40). The wound in the side is only pointed at through the tunic. That scars are seen at the breaking of the bread (A30b) and in C13b is I: Luke says only that he was known in the breaking of the bread.",
 "24:16 and 24:31: how their eyes were kept from recognising him is not explained; the mantle drawn over his head is I. 'Disappeared' is a cut from A31a to the empty place in A31b.",
 "Luke 24:33 says 'the Eleven', John 20:24 that Thomas was absent: both are spoken as written; the pictures of that evening never count eleven and never show Thomas.",
 "John 20:22 the breath is not made visible. 20:23 is pictured only as two men making peace; what the authority means is not decided. 20:27-28 the text does not say whether Thomas touched him: the finger stops before the hand.",
 "The disciple whom Jesus loved is seen only with his face turned away and is not identified (block BELOVED). In 21:2 the two sons of Zebedee are shown with their own sheets; the other two disciples are unnamed men.",
 "BUDGET STOP: A34a and C03b use take 1 of an earlier prompt (six men; a boat with mast and yard) and have no clip; their prompts here are the improved ones for a redo. C14a shows eight disciples instead of the seven of 21:2 in every take and must NOT be used until it is redone: layout.json skips it, and verse 14 ('the third time') shows the three appearances again (A36a, B26b, C13a). V-B27b: the finger touches the hand after one second, so only the painting is used.",
 "21:7 Peter had removed his outer garment: he is painted already dressed as he leaps, so no stripped figure is shown. 21:11 the 153 fish are a heap, not a count. 21:12 nobody asks.",
]
finish(ID, "He Is Risen", "Luke 24:25-43; John 20:21-31; John 21:1-14", C, B, VO, NOTES, ["Every spoken word is Scripture: Luke 24:25-43; John 20:21-31; John 21:1-14, complete.", "The imagery is artistic interpretation."], a['style'])
