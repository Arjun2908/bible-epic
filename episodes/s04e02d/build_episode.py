#!/usr/bin/env python3
"""Builds episodes/s04e02d/episode.json (Judges 8-9, selected). Run from the repo root. LITE unit: clips from the cheaper model, so every motion counts the people."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e02d'; a = L('s04e02a')
GID = {"name": "Gideon", "ref": "refs/REF-GIDEON.jpg", "voice": "am_puck -1", "desc": "WAITING for s04e02c"}
if os.path.exists('episodes/s04e02c/episode.json'): GID = L('s04e02c')['characters'].get('GIDEON', GID)      # Gideon is designed in Judges 6-7
C = {'GIDEON': GID}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('ZEBAH', 'Zebah king of Midian', 'REF-ZEBAH', 'am_onyx -1', "Zebah, a king of Midian, a tall, haughty man of about fifty-five with sun-darkened brown skin, a long, hard face with a big hooked nose and heavy-lidded black eyes, a long, pointed black beard streaked with white and long black braids, gold earrings, wearing an ankle-length robe of deep purple wool, a striped black-and-cream desert cloak and a purple head cloth held by a gold cord")
CH('ZALMUNNA', 'Zalmunna king of Midian', 'REF-ZALMUNNA', 'am_fenrir -2', "Zalmunna, a king of Midian, a short, thickset man of about forty-five with sun-darkened brown skin, a broad, scarred face with a flat nose and small, fierce brown eyes, a short, dense, square black beard and a shaved upper lip, gold earrings, wearing an ankle-length robe of purple-red wool with a yellow fringe, a brown desert cloak and a cream head cloth held by a gold cord")
CH('ABIM', 'Abimelech son of Gideon', 'REF-ABIMELECH-SHECHEM', 'am_eric -1', "Abimelech son of Gideon, a handsome, big, broad-shouldered man of about thirty-five with olive-brown skin, a square, cold face with a cleft chin, a short straight nose and hard, light-brown eyes under low brows, thick, sleek dark-brown hair to his neck and a short, carefully trimmed dark-brown beard, wearing a knee-length tunic of black wool with a red border, a wide studded leather belt, a crimson cloak and leather sandals")
CH('JOTHAM', 'Jotham son of Gideon', 'REF-JOTHAM', 'am_liam 1', "Jotham, the youngest son of Gideon, a slim Israelite man of about twenty-one with olive-brown skin, a narrow, honest face with large, dark, burning eyes, a long nose and a wide mouth, a mop of curly black hair and only a first, thin black beard, wearing a knee-length tunic of light-grey wool with a rope belt, a torn, short brown cloak and leather sandals")
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL', 'SHEETBG', 'CTOWN', 'ISRM', 'HILLS', 'NOWRITE', 'EMPTY', 'GOODLAND', 'FORMLESS', 'BAAL', 'FORD', 'PEOPLEJ', 'CANAAN']}
B.update({
 "WEARY": "exhausted, dusty Israelite fighting men, bearded, with warm olive-brown skin and sweat-soaked dark hair, in torn, knee-length wool tunics of cream, brown and grey, leaning on bronze-headed spears; no helmets, no armour",
 "SUCMEN": "the leaders of Succoth, well-fed, bearded men of about fifty in ankle-length robes of brown, ochre and dull green wool with thick mantles",
 "MIDC": "a huge desert camp of low black goat-hair tents with hundreds of camels lying beside them",
 "LEADS": "the leaders of Shechem, black-bearded men of about forty to sixty in ankle-length wrapped robes of dark red, ochre and blue-striped wool with cloth headbands",
 "SHECHEM": "Shechem, a walled city of tan stone and mud brick with crowded flat roofs in a green valley between two steep, bare mountains; no domes, no arches, no columns, no pointed towers",
 "RUFF": "a dozen rough, shabby, scarred men with unkempt beards in dirty brown and black tunics with clubs and knives in their belts",
 "BTEMPLE": "a dim, square hall with thick, bare stone walls and heavy wooden roof beams, on a stone block a small, crude bronze figure of a striding man with a tall cap and one raised arm",
 "TREES": "It is only a landscape with real trees, without any face, eye, arm or human shape in them; {NOPEOPLE}".replace('{NOPEOPLE}', a['blocks']['NOPEOPLE']),
 "TOWERT": "one strong, plain, square, flat-roofed tower of big grey fieldstones with a small wooden door, as high as four men, in the middle of a small walled town; no arches, no windows, no spire",
 "FABLE": "Painted like an old tale in soft, clear morning light",
})
VO = {"GI": GID.get('voice') or "am_puck -1", "SU": "bm_lewis", "ZZ": "am_onyx -1", "PE": "am_echo", "AB": "am_eric -1", "BR": "am_echo -1", "JO": "am_liam 1", "T1": "bf_emma", "T2": "af_heart", "T3": "bf_isabella", "T4": "am_fenrir -3"}
J = 'JDG'; P_ = [(J, 8, 4, 12), (J, 8, 15, 28), (J, 8, 30, 35), (J, 9, 1, 24), (J, 9, 45, 57)]
SP = {(J, 8, 5): 'GI', (J, 8, 6): 'SU', (J, 8, 7): ['GI', 'GI'], (J, 8, 9): 'GI', (J, 8, 15): 'GI', (J, 8, 18): ['GI', 'ZZ', 'ZZ'], (J, 8, 19): 'GI', (J, 8, 20): 'GI', (J, 8, 21): 'ZZ', (J, 8, 22): 'PE', (J, 8, 23): 'GI', (J, 8, 24): 'GI', (J, 8, 25): 'PE',
      (J, 9, 2): 'AB', (J, 9, 3): 'BR', **{(J, 9, v): 'JO' for v in range(7, 21)}, (J, 9, 48): 'AB', (J, 9, 54): 'AB'}
for p in P_: author.beats([p], SP)
E_ = " Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted."
def N(n): return f" Exactly {n} from beginning to end; nobody enters the picture."
SHUT = " Lips stay closed."; NIN = " Nobody enters the picture and nobody leaves it."
def M(i, prompt, motion, tag='T'): S(i, prompt, motion + E_, tag)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
def SHEET(k, ref): REF(ref, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. His hands are empty, no weapon is seen, his lips are closed. {SHEETBG}.")
for k, r in (('ZEBAH', 'REF-ZEBAH'), ('ZALMUNNA', 'REF-ZALMUNNA'), ('ABIM', 'REF-ABIMELECH-SHECHEM'), ('JOTHAM', 'REF-JOTHAM')): SHEET(k, r)

# ===== A: 8:4-12 the pursuit
M('A04a', "{GIDEON}, wades at the head of a long line of {WEARY}, through {FORD}, the water up to his knees. {NOGORE}. Early morning. Wide view.",
  "The men stand in the shallow river, tired, and breathe heavily; the river surface is smooth and flat, no wave and no splash." + NIN)
P('A04b', "Close view of three {WEARY}, faces grey with dust, lips cracked, eyes fixed ahead. {THREE}. {HILLBG}. {NOGORE}.")
M('A05a', "Before the gate of a small walled town {GIDEON}, on the left, dusty and worn, holds out his open hands and asks for bread; three of {SUCMEN}, stand on the right with folded arms. {FOUR}. {GRAVE}. Medium view.",
  "The man on the left speaks and holds his open hands out; the three on the right stand still with closed lips." + N('four men'))
M('A06a', "Close view of one of {SUCMEN}, round-faced, with a mocking half smile, a flat loaf of bread in his hand that he holds back against his chest. {ONE}. Behind him only a plain stone wall.",
  "He speaks scornfully and keeps the loaf at his chest." + N('one man') + LIPS)
M('A07a', "Close view of {GIDEON}, his eyes narrow with cold anger, one hand pointing down to a thorn bush beside the road. {ONE}. {HILLBG}.",
  "He speaks low and hard and keeps pointing." + N('one man') + LIPS)
P('A08a', "{GIDEON}, and a line of {WEARY}, climb a stony road toward a small town with one tall, plain, square stone tower; on its wall stand small men and shake their heads. {NOWRITE}. Wide view.")
M('A09a', "{GIDEON}, seen from behind, stands below the tall, plain, square stone tower of Penuel and points up at it with a stretched-out arm. {ONE}. Low view.",
  "He stands with his arm stretched up at the tower and holds it still." + N('one man'))
M('A10a', "Evening in a wide desert valley: {MIDC}, small fires, men in striped cloaks lying at ease. {NOGORE}. Very wide view from a height.",
  "The far fires flicker and thin smoke rises; the camels lie still. Dry land, no water." + NIN)
M('A11a', "Night: {GIDEON}, lies flat on a rocky ridge beside two {ISRM}, and looks down on the fires of a great camp far below. {THREE}. Medium-wide view.",
  "The three lie still and look down; only their breath moves." + N('three men') + SHUT)
P('A11b', "Night: {ISRM}, run shouting down a slope with torches into {MIDC}; startled camels rise up, men in striped cloaks stumble out of the tents. {NOGORE}. Wide view.")
M('A12a', "{ZEBAH}, and {ZALMUNNA}, stand side by side with bound hands between {GIDEON}, on the left and two {ISRM}, on the right, dust and fallen tents behind them. Exactly five men. {GRAVE}. {NOGORE}. Medium view.",
  "The five stand still; the two bound kings stare straight ahead." + N('five men') + SHUT)
# ===== B: 8:15-21
M('B15a', "Before the gate of the same small walled town {GIDEON}, stands with his arm stretched toward {ZEBAH}, and {ZALMUNNA}, who stand bound behind him; opposite three of {SUCMEN}, have turned pale. Exactly six men. {GRAVE}. Medium-wide view.",
  "The man with the stretched-out arm speaks; the others stand still with closed lips." + N('six men'))
P('B16a', "Close view: a heap of long, sharp thorn branches and dry briers lies on the ground before a row of men's trembling bare feet. {NOGORE}. Low view.")
M('B17a', "The tall, plain, square stone tower of Penuel breaks down: its upper half leans and falls in a cloud of dust, ropes hanging from it, men small below running back. {NOGORE}. Very wide view.",
  "The dust hangs and drifts slowly; the stones stay where they are painted." + NIN)
M('B18a', "{GIDEON}, stands on the left before {ZEBAH}, and {ZALMUNNA}, who sit bound on a rock on the right, and asks them something, pale and tense. {THREE}. {HILLBG}. Medium view.",
  "The standing man speaks quietly; the two seated kings look up at him with closed lips." + N('three men') + LIPS)
M('B18b', "Close view of {ZEBAH}, answering without fear, proud and almost admiring. {ONE}. {HILLBG}.",
  "He answers calmly, his head still." + N('one man') + LIPS + EYES)
M('B19a', "Close view of {GIDEON}, struck to the heart, his eyes full of tears and fury. {ONE}. {HILLBG}.",
  "He breathes heavily; his eyes stay fixed ahead." + N('one man') + SHUT + EYES)
P('B19b', "Painted as a memory in soft, warm light: three young Israelite brothers, tall and noble, laugh together on a green mountain slope. {THREE}. Medium view.", 'I')
M('B20a', "{GIDEON}, on the left, points; before him stands Jether, his firstborn, a slender boy of about fifteen with curly dark hair in a knee-length cream tunic, both hands at the hilt of a short sword that stays in its sheath, his eyes wide with fear. {TWO}. {NOGORE}. {HILLBG}. Medium view.",
  "The boy stands with his hands at the sheathed sword and does not draw it; he slowly lowers his eyes." + N('two people') + SHUT)
M('B21a', "{ZEBAH}, and {ZALMUNNA}, have risen side by side, bound, upright and defiant, and look straight ahead. {TWO}. {NOGORE}. {HILLBG}. Medium-close view.",
  "The two stand upright and still; the taller one speaks one short sentence." + N('two men') + LIPS)
P('B21b', "Close view: a man's hand lifts a chain of golden, crescent-shaped ornaments from the woolly neck of a camel. {HANDS}: exactly one hand. {NOGORE}. Evening light.")
# ===== C: 8:22-28, 30-35
M('C22a', "On a hilltop {PEOPLEJ}, press round {GIDEON}, who stands on a rock, and hold out to him with lifted hands a purple robe and a plain gold band. {NOHALO}. Medium-wide view.",
  "The people hold out the robe and the gold band and wait; the man on the rock stands still with closed lips." + NIN)
M('C23a', "Close view of {GIDEON}, refusing with one lifted palm, his other hand pointing up to heaven, grave and clear. {ONE}. Behind him only the sky. {NOHALO}.",
  "He speaks gravely; his palm and his pointing hand stay where they are." + N('one man') + LIPS)
M('C24a', "{GIDEON}, sits on a stone and holds up one golden earring between two fingers, looking at it a moment too long; {ISRM}, stand round him, out of focus. {NOGORE}. Medium-close view.",
  "He turns the earring a little between his fingers and looks at it; the others stand still." + NIN + SHUT)
M('C25a', "Many bearded Israelite men stand in a ring round a big, dark-red cloak spread on the ground, heaped with golden earrings, and throw more on it. {NOGORE}. Medium view from above.",
  "One man lets a golden earring fall on the heap; the others look on and stand still." + NIN)
P('C26a', "Close view: a glittering heap of golden earrings, crescents, pendants and chains on a dark-red cloth, a purple robe beside it. {NOPEOPLE}. {NOWRITE}.")
M('C27a', "In {VILL}, in an open yard, a sleeveless, heavy, golden priestly garment, an ephod, hangs over a wooden stand in glowing light; {HEBREWS}, kneel before it on all sides with folded hands. {NOHALO}. {NOWRITE}. Medium-wide view.",
  "The kneeling people bow a very little deeper; the golden garment hangs quite still." + NIN)
M('C27b', "Close view of {GIDEON}, older now, in a doorway at dusk, looking out with a troubled face at a golden gleam that falls on him from the left. {ONE}.",
  "He stands still and looks; his brow is troubled." + N('one man') + SHUT + EYES, 'I')
M('C28a', "{GOODLAND}, in the peace of evening, a shepherd with his flock, smoke over a small village. {ONE}. Very wide view.",
  "The sheep graze quietly; the thin smoke over the village rises." + NIN)
M('C30a', "Before a big farmhouse of fieldstone sits {GIDEON}, white-haired now and very old, and round him stand and play dozens of his sons, grown men, youths and little boys. {NOHALO}. Wide view.",
  "The old man looks round at his sons; a small boy leans on his knee. The others stand still." + NIN)
M('C31a', "Inside a house in a Canaanite town a proud, dark-haired mother of about thirty in a striped red dress stands behind a handsome, sullen boy of ten in a black tunic, her hands on his shoulders. {TWO}. Medium view.",
  "She keeps her hands on the boy's shoulders; he looks straight ahead with a hard face." + N('two people') + SHUT)
P('C32a', "A quiet burial at evening: men carry a body wholly wrapped in linen on a bier toward a cave grave under an oak, many sons walking behind. {NOHALO}. Wide view.")
M('C33a', "Night in {SHECHEM}, before {BTEMPLE}: {HEBREWS}, dance in torchlight and lift their hands. Everyone is fully dressed. {NOHALO}. Wide view.",
  "The torches flicker; the people stand with lifted hands and stay in their places." + NIN)
P('C34a', "{EMPTY}. An old altar of rough field stones, overgrown with grass and thorns, stands forgotten on a hill in grey evening light. Wide view.", 'I')
P('C35a', "The big farmhouse of fieldstone in the rain, its door shut, a single lamp in the window opening; people hurry past on the road without turning their heads. {NOWRITE}. Medium-wide view.", 'I')
# ===== D: 9:1-6 Abimelech
M('D01a', "In a dim room {ABIM}, leans over a table and talks to three black-bearded men of {CANAAN}. {FOUR}. One clay oil lamp. Medium view.",
  "The man in black speaks low; the three listen with closed lips." + N('four men') + LIPS)
M('D02a', "Close view of {ABIM}, speaking with a warm, winning smile that does not reach his eyes, one hand on his heart. {ONE}. {NOHALO}. Behind him only a plain, dim wall.",
  "He speaks smoothly, his hand on his heart." + N('one man') + LIPS + EYES)
M('D03a', "In a square of {SHECHEM}: {LEADS}, stand together in a group, nod and whisper to one another, some looking to the left with approval. {NOWRITE}. Medium view.",
  "Two of them whisper; one nods slowly. The others stand still." + NIN)
M('D04a', "In {BTEMPLE}: an old priest in a white and red robe lets pieces of raw, uneven silver run out of a leather bag into the hands of {ABIM}. {TWO}. No coins. Medium view.",
  "The old man holds the bag; the other holds the silver in his hands and looks at it." + N('two men') + SHUT)
M('D04b', "At night {ABIM}, walks ahead down a dark road, close behind him {RUFF}. {NOGORE}. Medium-wide view.",
  "They stand and look ahead, a torch flickers among them." + NIN + SHUT)
P('D05a', "{EMPTY}. One single huge, flat, grey stone lies alone in the grass before a dark farmhouse in the first grey light; round it many empty sandals and a dropped brown cloak. {NOGORE}. Wide, silent view.")
M('D05b', "{JOTHAM}, crouches hidden in a dark, narrow space behind big clay storage jars, one hand pressed over his own mouth, tears on his cheeks. {ONE}. A thin line of light falls on his face. {NOGORE}. Medium-close view.",
  "He crouches quite still, breathes fast and presses his hand over his mouth." + N('one man') + EYES)
M('D06a', "Beside a great oak and one tall, upright, rough standing stone {LEADS}, set a plain gold band on the head of {ABIM}, who kneels on one knee; a crowd lifts its arms. {NOHALO}. {NOWRITE}. Medium-wide view.",
  "The gold band rests on his head, held by two hands; the crowd stands with lifted arms." + NIN + SHUT)
# ===== F: 9:7-21 Jotham's fable
M('F07a', "{JOTHAM}, stands alone on a jutting rock high on a steep, bare mountainside, his arms spread, and calls down to {SHECHEM}, small and far below him. {ONE}. {NOHALO}. Very wide view.",
  "He calls down with his arms spread; his short cloak stirs a little." + N('one man') + LIPS)
M('F07b', "Close view of {JOTHAM}, crying out with all his strength, his eyes burning. {ONE}. Behind him only sky and bare rock. {NOHALO}.",
  "He calls out, his head still." + N('one man') + LIPS + EYES)
M('F08a', "{FABLE}: on a wide green hill many different trees, cedars, oaks, palms and pines, stand in a great half circle round one old, silver-green olive tree. {TREES}. Wide view.",
  "The leaves of the trees stir very lightly in the wind; no tree moves from its place.")
P('F09a', "{FABLE}: close view of an old olive tree heavy with dark olives, and below it golden oil running from a stone press into a clay jar. {TREES}.")
M('F10a', "{FABLE}: the same half circle of many different trees round one broad, green fig tree. {TREES}. Wide view.",
  "The big leaves stir very lightly; no tree moves from its place.")
P('F11a', "{FABLE}: close view of a branch with broad fig leaves and ripe, split, purple figs in the sun, a bee on one of them. {TREES}.")
M('F12a', "{FABLE}: the same half circle of many different trees round one old grapevine that climbs over a rock. {TREES}. Wide view.",
  "The vine leaves stir very lightly; no tree moves from its place.")
P('F13a', "{FABLE}: close view of heavy, dark-blue bunches of grapes, and below them dark wine in a plain clay cup. {TREES}.")
M('F14a', "The light has turned yellow and stormy: the great cedars, oaks and palms stand in a half circle round one low, grey, dry, leafless thornbush on bare ground. {TREES}. Wide view.",
  "The tall trees sway very lightly; the thornbush stands stiff and still.")
P('F15a', "Close view of the dry, grey thornbush: long, sharp thorns, and hardly any shade on the cracked ground under it. {TREES}.")
M('F15b', "Night: fire leaps out of a thornbush and runs up a hill toward dark, mighty cedars, whose lowest branches begin to burn. {TREES}. Wide view.",
  "The flames flicker where they are painted and sparks rise.")
M('F16a', "Seen from behind and above over the shoulder of {JOTHAM}, on the mountain rock: far below in the square of {SHECHEM}, stands a small crowd and looks up at him. {NOHALO}. Wide view.",
  "He stands with one arm stretched out toward the city; the tiny crowd below stands still." + NIN)
P('F17a', "Painted as a memory: {GIDEON}, in the prime of life, leads a handful of {ISRM}, with torches against a sea of enemy tents by night. {NOGORE}. Wide view.")
M('F18a', "Close view of {JOTHAM}, his voice breaking, tears running, one hand stretched out in accusation. {ONE}. Bare rock behind. {NOHALO}.",
  "He speaks through his tears; his hand stays stretched out." + N('one man') + LIPS + EYES)
P('F19a', "Far below in the square three of {LEADS}, look up at the mountain and then at one another, uneasy. {THREE}. {GRAVE}. Medium-close view.", 'I')
M('F20a', "{JOTHAM}, stands black against a red evening sky on the mountain, both fists lifted, and calls down the curse. {ONE}. {NOHALO}. Wide view from below.",
  "He stands with lifted fists and calls down; the red sky does not change." + N('one man'))
M('F21a', "{JOTHAM}, runs away down the far side of the mountain between thorns and rocks, looking back over his shoulder. {ONE}. Dusk. Wide view.",
  "He stands for a moment, out of breath, looking back over his shoulder." + N('one man') + SHUT)
# ===== G: 9:22-24, 45-57 the end
M('G22a', "In a dark hall {ABIM}, with a plain gold band on his head and in his crimson cloak, sits on a high wooden chair, alone, his chin on his fist, suspicious. {ONE}. Medium view.",
  "He sits still; only his eyes move slowly to the side." + N('one man') + SHUT + EYES)
M('G23a', "At a long table by torchlight {ABIM}, sits at one end and four of {LEADS}, at the other; they lift cups to him with false smiles, and one hides a knife behind his back. Exactly five men. {NOGORE}. Medium-wide view.",
  "They hold up their cups; no one drinks. The man at the end watches them without moving." + N('four men') + SHUT)
P('G24a', "{EMPTY}. The huge, flat, grey stone in the grass under a black storm sky, one cold ray of light on it. {NOGORE}. Wide view.")
M('G45a', "{SHECHEM}, burns in the evening: black smoke stands over the broken gate, small fighting men before it. {NOGORE}. Very wide view.",
  "The smoke rises slowly and the far fires flicker." + NIN)
M('G45b', "{ABIM}, walks alone over grey rubble and scatters white salt from a sack with a wide swing of his arm. {ONE}. {NOGORE}. Medium-wide view.",
  "He stands and lets white salt run out of his hand onto the rubble." + N('one man') + SHUT)
P('G46a', "Frightened men and women in striped Canaanite robes crowd together in {BTEMPLE}, and bar the heavy door with a beam. {NOGORE}. Medium-wide view.")
M('G48a', "On a wooded mountain slope {ABIM}, has a big green branch on his shoulder and an axe in his hand and turns to a line of {RUFF}. {NOGORE}. Medium view.",
  "He speaks one short order; the branch rests on his shoulder. The men behind him stand still." + NIN + LIPS)
M('G49a', "A long line of men with green branches on their shoulders goes down a dark hill road like a walking wood, toward a stronghold in the valley. {NOGORE}. Very wide view at dusk.",
  "The line moves slowly on in the same direction." + NIN)
P('G49b', "{EMPTY}. Night: a square stone stronghold on a hill stands in one huge blaze, the glow on the clouds. {NOGORE}. Very wide view from far away.")
P('G50a', "{ABIM}, on a black horse at the head of {RUFF}, and many spearmen, looks at {TOWERT}. {NOGORE}. Wide view.")
M('G51a', "On the flat roof of {TOWERT}, crowd frightened men, women and children and look down over the edge. {NOGORE}. Wide view from below.",
  "The people on the roof press together and look down; the tower stands still." + NIN)
M('G52a', "{ABIM}, with a burning torch in his hand and his round shield over his head, comes close to the small wooden door at the foot of a high, plain stone tower wall. {ONE}. {NOGORE}. Medium-wide view.",
  "He stands before the door with the burning torch; the flame flickers." + N('one man') + SHUT)
M('G53a', "Seen from below against the sky: a strong, grey-haired woman in a dull-red dress leans over the edge of a tower roof and holds a heavy, round upper millstone in both arms out over the edge. {ONE}. {NOGORE}.",
  "She holds the heavy stone at the edge and looks straight down; the stone does not fall yet." + N('one woman') + SHUT)
P('G53b', "Close view on bare earth at the foot of a stone wall: a broken, round millstone, beside it a plain gold band and a torch going out. {NOPEOPLE}. {NOGORE}.")
M('G54a', "{ABIM}, lies propped against the foot of a stone wall, his face in shadow, and clutches the arm of a very young armor-bearer in a brown tunic, who kneels beside him, horrified, a sheathed sword at his side. {TWO}. {NOGORE}. Medium view.",
  "He holds the young man's arm and speaks with his last strength; the young man does not move." + N('two men') + LIPS)
M('G55a', "{ISRM}, seen from behind, go home one by one over the hills at evening, their spears on their shoulders. {NOGORE}. Very wide view.",
  "The men walk slowly on, always seen from behind." + NIN)
P('G56a', "{EMPTY}. A dry, black, burnt thornbush smokes in the last light before a burnt-out city far behind. {NOGORE}. Wide view.", 'I')
M('G57a', "{JOTHAM}, stands alone at evening at the single huge, flat, grey stone in the grass and lays one hand on it, his head bowed. {ONE}. {NOHALO}. Wide view.",
  "He stands with his hand on the stone and bowed head." + N('one man') + SHUT, 'I')

NOTES = [
 "Text: selected, connected passages of Judges 8-9, every verse whole, cut from the BSB by program (pipeline/author.py): 8:4-12, 15-28, 30-35; 9:1-24, 45-57.",
 "Left out: 8:1-3 (the quarrel of Ephraim), 8:13-14 (the young man of Succoth), 8:29 (Gideon goes home) and 9:25-44 (the ambushes, the revolt of Gaal and the fighting before Shechem). 9:45 'fought against the city' follows on 9:24.",
 "Speakers: N narrator, GI Gideon, SU Succoth, ZZ Zebah and Zalmunna (one voice for both answers), PE the Israelites, AB Abimelech, BR the leaders of Shechem, JO Jotham (the trees of the fable speak inside his words and keep his voice).",
 "LITE unit. Still ids: A, B, C = chapter 8; D, F, G = chapter 9; then verse and letter; clips V-<still id>. Tags: T from the text, I inferred.",
 "Gideon is the sheet of s04e02c (Judges 6-7). New sheets: REF-ZEBAH, REF-ZALMUNNA, REF-ABIMELECH-SHECHEM (key ABIM; not the Abimelech of Genesis), REF-JOTHAM. Gideon in old age and dying has no sheet of his own.",
 "Violence: 8:16 is a heap of thorns before trembling feet; 8:21 the kings standing and then the ornaments of the camels; 9:5 one empty stone with empty sandals and Jotham in hiding; 9:49 a far fire; 9:53 the stone still in the woman's arms, then a broken millstone and a fallen gold band; 9:54 the wound is not seen and the sword is sheathed.",
 "8:27 the ephod is painted as a golden garment on a stand; the text does not say what it looked like (I). 8:27 and 8:33 'prostituted themselves' is spoken and means idol worship. 9:8-15 the trees are painted as real trees without faces.",
 "9:23 'God sent a spirit of animosity' is spoken as written; the picture is only men who no longer trust one another.",
]
finish(ID, "The Thornbush King", "Judges 8-9, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Judges 8 and 9.", "The imagery is artistic interpretation."], a['style'], takes=2)
J_ = json.load(open(f'episodes/{ID}/episode.json')); have = {(8 if s['id'][0] in 'ABC' else 9, int(s['id'][1:3])) for s in J_['stills'] if s['tag'] != 'REF'}
print('no picture of its own:', [b['id'] for b in J_['beats'] if (b['ref']['ch'], b['ref']['v'][0]) not in have], sum(len(s['text'].split()) for b in J_['beats'] for s in b['segs']), 'words')
