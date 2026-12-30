#!/usr/bin/env python3
"""Builds episodes/s09e05c/episode.json (1 Timothy; Titus; 2 Timothy; Hebrews 1-2, selected verses). Run from the repo root. New pictures by the free painter; some are borrowed from Genesis, the Gospels and Acts."""
import sys; sys.path.insert(0, 'pipeline')
from author import *; from people import P as B, STYLE
ID = 's09e05c'; C = {}; B = dict(B)
B["PAULL"] = "Paul, a short, compact, very worn Jewish man of about sixty-five with a deeply lined, narrow face, a high, bald forehead, thin white-grey hair at the sides, joined thick grey brows, a long, hooked nose and a full, pointed, grey-white beard, in a threadbare dark-grey tunic"
B["DUNG"] = "a dark, damp dungeon of big, rough grey stones with one small round opening in the ceiling through which cold light falls"
B["LUKE"] = "Luke, a lean, gentle Greek man of about fifty-five with short brown-grey hair and a short beard, in a fawn-coloured mantle"
B["TITUSC"] = "Titus, a strong, open-faced, clean-shaven Greek man of about forty with short, curly black hair, in a cream tunic and a blue-grey mantle"
B["EPHC"] = "Christians of Ephesus, clean-shaven Greek men, bearded Jews, women with pinned-up hair, slaves and children, in simple tunics and mantles of cream, ochre, green, blue and rose"
VO = {"PL": "bm_george 1"}
Q = {('HEB', c, v): 'N' for c in range(1, 14) for v in range(1, 41)}
beats([('1TI', 1, 1, 2), ('1TI', 1, 12, 17), ('1TI', 2, 1, 6), ('1TI', 4, 12, 12), ('1TI', 6, 6, 8), ('1TI', 6, 10, 12), ('TIT', 1, 4, 5), ('TIT', 2, 11, 13), ('TIT', 3, 4, 7), ('2TI', 1, 3, 7), ('2TI', 2, 1, 1), ('2TI', 2, 3, 6), ('2TI', 2, 8, 9), ('2TI', 3, 14, 17), ('2TI', 4, 2, 2), ('2TI', 4, 6, 9), ('2TI', 4, 11, 11), ('2TI', 4, 13, 13), ('2TI', 4, 16, 18), ('2TI', 4, 21, 22), ('HEB', 1, 1, 4), ('HEB', 2, 9, 9), ('HEB', 2, 14, 15), ('HEB', 2, 17, 18)], Q, main={'1TI': 'PL', 'TIT': 'PL', '2TI': 'PL', 'HEB': 'N'})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

P('A01a', "{PAULL}, free, walks with a staff along a green coast road in Macedonia, a young scribe beside him. Two men. Wide view.")
P('A02a', "In Ephesus {TIM}, opens a letter at a window and smiles at the first line. One man. Medium view.")
R('A12a', 's09e03a', 'F23a')
P('A13a', "Memory: a young, fierce Jewish man with a pointed black beard strides at the head of armed men through a frightened street. Medium-wide view.", 'I')
P('A14a', "A warm summer rain pours down on a dry, cracked field, and the water stands and overflows in every furrow. No people. Wide view.")
P('A15a', "Close view of {PAULL}, one hand on his own breast, his eyes wet and bright. One man.")
R('A15b', 's08e07e', 'L46a')
R('A16a', 's09e02a', 'E18b')
P('A17a', "Over mountains and sea stands an endless, clear, golden morning sky without a single cloud, and the whole earth shines. No people. Very wide view.")
P('B01a', "{EPHC}, stand in a courtyard with lifted, open hands and pray. Wide view.")
P('B02a', "Far off on a balcony stands a Roman emperor in purple above a city, and in a poor room below an old woman prays for him. Wide view.")
P('B03a', "People of every nation walk in a long, bright procession over the hills toward one open door of light. Very wide view.", 'I')
R('B05a', 's08e08b', 'A39a'); R('B06a', 's08e07e', 'J27a')
P('C12a', "{TIM}, stands before much older men with grey beards and teaches, a little shy, but clear and friendly; they listen. Medium-wide view.")
P('D06a', "An old fisherman's couple share a bowl of soup before their hut in the evening sun, content. Two people. Medium view.")
P('D07a', "Close view: a newborn child's empty little hand beside the empty, folded hand of a very old man.")
P('D08a', "A simple brown cloak, a loaf of bread and a cup lie on a wooden stool in soft light. No people. Close view.")
P('D10a', "A rich merchant counts gold at night with a tormented face, while thin black shadows like thorns climb up the wall round him. One man. Medium view.")
P('D11a', "{TIM}, turns his back on a table with gold and walks out into the morning. One man. Medium-wide view.")
P('D12a', "Two wrestlers in short tunics strain against each other on the sand with all their might. Two men. Medium view.")
P('E04a', "{TITUSC}, stands on the rocky shore of Crete before white mountains and holds {ROLL}, in his hand. One man. Wide view.")
P('E05a', "In a village on Crete {TITUSC}, lays his hands on the head of a kneeling, grey-haired farmer, families standing round. Medium-wide view.")
P('F11a', "The sun rises over an island, and its light runs at the same moment over harbour, vineyards, mountain huts and ships. No people. Very wide view.")
P('F13a', "{TITUSC}, and a few shepherds stand on a high ridge at dawn and look out over the sea, waiting. Seen from behind. Wide view.")
P('G04a', "A mother washes her dirty, laughing child in a stone basin, sunlight in the drops. Two people. Medium view.")
R('G05a', 's08e02c', 'E26b')
P('G06a', "A clear waterfall pours down from a high rock into a green pool, where people stand with open arms. Wide view.")
P('G07a', "An orphan boy is led into a great, bright house, and a ring is put on his finger. Three people. Medium view.", 'I')

P('H03a', "In {DUNG}, {PAULL}, sits on straw with a heavy chain on his ankle and prays, his face lifted into the thin beam of light. One man. Medium-wide view.")
P('H04a', "Memory: {TIM}, weeps on the shoulder of {PAULL}, at a harbour in farewell. Two men. Medium view.", 'I')
P('H05a', "In a farmhouse a Jewish grandmother and a mother bend over a small boy with light-brown hair and show him an open scroll. Three people. Warm light. Medium view.", 'I')
P('H06a', "Close view: an old hand fans grey ashes with a wing feather, and a red flame springs up out of the embers.")
P('H07a', "A young man with a trembling but determined face steps out through a door before a waiting crowd. One man, seen from behind. Medium view.")
P('J01a', "{LUKE}, sits beside {PAULL}, in {DUNG}, and writes for him on his knees by the light of one tiny oil lamp. Two men. Medium view.")
P('J03a', "A Roman soldier marches bent forward through sleet and wind with his pack on his shoulder. One man. Wide view.")
P('J05a', "A tired, sweating runner bends to the starting line, his eyes on the track. One man. Medium view.")
P('J06a', "A sunburnt farmer bites into the first ripe fig of his own harvest. One man. Medium view.")
R('J08a', 's08e08a', 'B15a')
P('J09a', "Close view: a heavy iron chain lies on the stone floor, and over it a small white bird flies up through the round opening into the light.")
P('K14a', "{TIM}, sits at night over open scrolls by a small lamp, his chin on his hand. One man. Medium view.")
P('K15a', "A small boy with light-brown hair falls asleep with his head on a rolled scroll in his grandmother's lap. Two people. Medium view.", 'I')
P('K16a', "Close view: an old open scroll lies in the first sunlight, and its light throws a golden glow on the face of a young woman who bends over it.")
P('K17a', "A master craftsman gives his grown apprentice his own tools, one after another. Two men. Medium view.")
P('L02a', "{TIM}, preaches in pouring rain in a market place to a handful of people under a cloth roof. Medium-wide view.")
P('L06a', "Close view: a stream of dark red wine is poured from a cup on a rough stone altar.")
P('L07a', "{PAULL}, stands up in {DUNG}, one hand on the wall, tired and victorious like a runner who has arrived. One man. Medium view.")
P('L08a', "A simple wreath of golden leaves lies on a white stone in overwhelming light. No people. Close view.", 'I')
P('L09a', "Close view of {PAULL}, who looks up to the opening in the ceiling with longing. One man.")
P('L11a', "{LUKE}, lays his arm round the shoulders of the shivering {PAULL}. Two men in {DUNG}. Medium view.")
P('L13a', "In a house in Troas an old, plum-brown cloak hangs on a wooden peg, and beneath it on a chest lie rolled scrolls and parchments. No people. Medium view.")
P('L16a', "{PAULL}, stands quite alone and in chains in the middle of an enormous, dark pillared hall before high seats. One man, small. Wide view.")
P('L17a', "Close view of {PAULL}, in the dark hall; a soft, formless light lies on him as if someone stood beside him. One man.")
R('L17b', 's07e02c', 'A07c')
P('L18a', "Through the round opening in the dungeon ceiling one sees a bright piece of sky full of gold. No people. Seen from below.")
P('L21a', "Wind drives snow over the roofs of Rome; far away on the sea a single ship fights its way toward land. No people near. Very wide view.")
P('L22a', "A soldier leads {PAULL}, at dawn out through a city gate onto a straight road between tall umbrella pines; Paul walks upright, his face toward the rising sun. Two men, seen from behind. Very wide view.")

R('M01a', 's03e03a', 'B11a')
P('M01b', "An old prophet in a rough mantle stands on a rock above the desert at dawn and calls out, his arms lifted. One man. Wide view.")
R('M02a', 's08e03a', 'B13a'); R('M02b', 's01e01b', 'C3')
R('M03a', 's08e08b', 'B29a'); R('M03b', 's08e05b', 'A10c')
R('M04a', 's10e01b', 'D02a')
R('N09a', 's08e01c', 'A07d'); R('N09b', 's08e07e', 'M46b')
R('N14a', 's08e01d', 'M15b'); P('N14b', "A black gate of iron bars in a cave lies broken on the ground, and daylight falls in over it. No people. Wide view.", 'I')
P('N15a', "People with broken fetters on their wrists walk out of a dark cave into the sunrise. Wide view.", 'I')
R('N17a', 's08e03b', 'L12b')
P('N18a', "Close view: a strong hand with an old scar in the palm holds the hand of a trembling, sick man.")

P('B04a', "Close view of many different faces, a fisherman, a queen, a slave, a child, all lifted into the same mild light.")
P('F12a', "A young man pushes away a cup of wine at a wild party, stands up and goes out into the clear, starry night. One man. Medium view.")
P('J04a', "A soldier passes by a market stall full of bright wares without turning his head, his eyes on his captain in front. Two men. Medium view.")
R('N17b', 's08e07e', 'J27a')
P('A16b', "A wide road runs from a dark, stormy land into a bright one, and countless people walk on it in the footsteps of one single man in front. Seen from behind. Very wide view.")

P('D10b', "Close view: a hand has closed so tightly round gold coins that thorns seem to grow out between the fingers.")
P('L08b', "Seen from behind: many people, old and young, stand on a hill with their faces to a rising, blinding white light. Wide view.", 'I')

NOTES = ["Text: selected whole verses of 1 Timothy, Titus, 2 Timothy and Hebrews 1-2, cut from the BSB by program; what is left out is left out whole, verse by verse.",
 "PL Paul speaks his letters; N the narrator speaks Hebrews, whose writer is not named in Scripture.",
 "Dramatized: Paul's last prison, Luke as his scribe (2 Tim 4:11 says only that Luke is with him), Titus in Crete, everyday scenes. Paul's death is not told in the New Testament; the picture L22a only shows him led out."]
finish(ID, "I Have Finished the Race", "1 Timothy; Titus; 2 Timothy; Hebrews 1-2", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of the letters named.", "Paul's last prison is dramatized; his death is not told in the New Testament."], STYLE, takes=1)
json.dump({"letters": {"A": "b1ti1_", "B": "b1ti2_", "C": "b1ti4_", "D": "b1ti6_", "E": "btit1_", "F": "btit2_", "G": "btit3_", "H": "b2ti1_", "J": "b2ti2_", "K": "b2ti3_", "L": "b2ti4_", "M": "bheb1_", "N": "bheb2_"}, "sort": True,
 "cues": {"tension": ["D10a", "L16a"], "swell": ["A17a", "L22a"], "strike": "N14b", "resolve": "N18a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
