#!/usr/bin/env python3
"""Builds episodes/s02e06a/episode.json (Job 1-12). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's02e06a'; q = L('s09e01b')
C = {
 'JOB': {"name": "Job", "ref": "refs/REF-JOB.jpg", "voice": "am_onyx -1",
  "desc": "Job, a great landowner of the East of about sixty, tall, broad and upright, with sun-browned olive skin, a wide, calm, kind face with a strong hooked nose, deep-set dark-brown eyes and bushy eyebrows, thick, curly iron-grey hair to the ears and a full, square, iron-grey beard, wearing an ankle-length robe of fine cream wool, a long sleeveless over-robe of deep russet wool with a woven ochre border, a wide leather belt and sandals"},
 'JOB_A': {"name": "Job in his affliction", "ref": "refs/REF-JOB-AFFLICTED.jpg", "voice": "am_onyx -1",
  "desc": "Job in his affliction, the same man of about sixty, now thin and worn, with a shaved head covered only by a shadow of grey stubble, a rough, untrimmed iron-grey beard, a strong hooked nose, deep-set dark-brown eyes with dark rings, his skin dull and blotched with reddish, dry, sore patches on his forehead, arms and shins, barefoot, wearing one coarse, shapeless, dark-brown sackcloth tunic to below the knees with short sleeves, grey with ash"},
 'JOBWIFE': {"name": "Job's wife", "ref": "refs/REF-JOBS-WIFE.jpg", "voice": "af_sarah",
  "desc": "Job's wife, a mature woman of about fifty-five with a long, proud, worn face, high cheekbones, lines of grief round her mouth, grey-brown eyes and dark hair streaked with grey pinned up under a dark plum-coloured head shawl, wearing an ankle-length, long-sleeved dress of dull plum wool"},
 'ELIPHAZ': {"name": "Eliphaz the Temanite", "ref": "refs/REF-ELIPHAZ-TEMANITE.jpg", "voice": "bm_lewis -2",
  "desc": "Eliphaz the Temanite, a dignified old man of about seventy-five, lean and straight, with a long, narrow, deeply lined face, a high forehead, pale brown eyes, long snow-white hair tied at the nape and a long, straight white beard, wearing an ankle-length robe of cream linen and a mantle of dark indigo wool"},
 'BILDAD': {"name": "Bildad the Shuhite", "ref": "refs/REF-BILDAD.jpg", "voice": "am_fenrir",
  "desc": "Bildad the Shuhite, a heavy-set man of about fifty-five with a round, stern, weather-browned face, a flat nose, thick black eyebrows, short black hair with grey temples and a short, thick, black-and-grey beard, wearing an ankle-length robe of mustard-yellow wool with a broad dark-brown sash"},
 'ZOPHAR': {"name": "Zophar the Naamathite", "ref": "refs/REF-ZOPHAR.jpg", "voice": "bm_daniel",
  "desc": "Zophar the Naamathite, a wiry man of about forty-five with a sharp, bony, impatient face, a thin, pointed nose, narrow black eyes, cropped black hair and a short, pointed black beard, wearing an ankle-length robe of dull olive-green wool with a red cord round the waist"}}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE']}
B.update({
 "SATAN": L('s08e02a')['blocks']['TEMPTER'].replace('the tempter, seen only as', 'Satan, seen only as'),
 "UZ": "the wide, dry, golden grassland of the land of Uz at the edge of the eastern desert, with low, bare, brown hills far away",
 "ESTATE": "Job's homestead: a large, low, flat-roofed house of pale mud brick and rough stone round a wide earthen courtyard, with stone sheepfolds beside it, alone in a wide golden plain",
 "WALLBG": "Behind there is only one plain, rough wall of pale mud brick from the left edge to the right edge, with nothing hanging on it",
 "HEAVEN": "a boundless height above all clouds, dark violet-blue and empty, filled from above with one immense, soft, white-golden brightness without centre, disc or rays",
 "SONS": "the sons of God, a wide, silent half circle of very many tall, still, upright figures, all of plain pale light like soft white flames of a lamp, far away and small, without faces",
 "ASHES": "a wide, low heap of pale-grey ash outside the house, on the bare, dusty plain",
 "ASHBG": "Behind there is only the pale-grey ash heap and the empty, dusty plain under a dull sky; no buildings",
 "DULL": "The light is flat and grey; the sky is dull",
 "RAIDERS": "wild desert raiders in dark-brown and black wool cloaks, their heads and faces wrapped in cloth",
 "SERVANT": "a young, short-bearded servant in a torn, dusty, knee-length brown tunic",
 "GRAVE": "Every face is grave and sorrowful, the lips closed; nobody smiles",
})
VO = {"J": "am_onyx -1", "G": "bm_george -2", "SA": "bm_fable -3", "M1": "am_puck", "M2": "am_liam", "M3": "am_eric", "M4": "am_echo", "W": "af_sarah", "EL": "bm_lewis -2", "BI": "am_fenrir", "ZO": "bm_daniel"}
SP = {('JOB', 1, 5): 'J', ('JOB', 1, 7): ['G', 'SA', 'SA'], ('JOB', 1, 8): 'G', ('JOB', 1, 9): 'SA', ('JOB', 1, 10): 'SA', ('JOB', 1, 11): 'SA', ('JOB', 1, 12): 'G', ('JOB', 1, 14): 'M1', ('JOB', 1, 15): 'M1', ('JOB', 1, 16): 'M2', ('JOB', 1, 17): 'M3', ('JOB', 1, 18): 'M4', ('JOB', 1, 19): 'M4', ('JOB', 1, 21): 'J',
      ('JOB', 2, 2): ['G', 'SA', 'SA'], ('JOB', 2, 3): 'G', ('JOB', 2, 4): 'SA', ('JOB', 2, 5): 'SA', ('JOB', 2, 6): 'G', ('JOB', 2, 9): 'W', ('JOB', 2, 10): 'J'}
n = beats([('JOB', 1, 1, 22), ('JOB', 2, 1, 13)], SP)
def say(ch, x, y, who):      # selected verses of a speech: the opening quotation mark may stand in a verse that is left out
    global n
    for v in range(x, y + 1):
        t = bsb.verse('JOB', ch, v).replace('“', '').replace('”', '').strip(); n += len(t.split())
        author._beats.append({"id": f"bjob{ch}_{v:02d}", "ref": {"book": 'JOB', "ch": ch, "v": [v, v]}, "segs": [{"sp": who, "text": t}]})
for a in [(3, 1, 2, 'N'), (3, 3, 3, 'J'), (3, 23, 23, 'J'), (3, 25, 26, 'J'), (4, 1, 1, 'N'), (4, 7, 8, 'EL'), (5, 17, 18, 'EL'), (6, 1, 1, 'N'), (6, 2, 3, 'J'), (6, 14, 15, 'J'), (6, 24, 24, 'J'),
          (8, 1, 1, 'N'), (8, 3, 6, 'BI'), (9, 1, 1, 'N'), (9, 2, 2, 'J'), (9, 8, 10, 'J'), (9, 32, 33, 'J'), (11, 1, 1, 'N'), (11, 13, 15, 'ZO'), (12, 1, 1, 'N'), (12, 3, 3, 'J'), (12, 7, 10, 'J')]: say(*a)
print(n, 'words in all')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people', 6: 'six people', 8: 'eight people', 10: 'ten people'}
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model from beginning to end
    end = '' if motion == '' else (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + FROZEN
    S(i, prompt, motion + end if motion else '', tag)
FACE = " Nobody smiles and no teeth show."

for k, r in [('JOB', 'REF-JOB'), ('JOBWIFE', 'REF-JOBS-WIFE'), ('ELIPHAZ', 'REF-ELIPHAZ-TEMANITE'), ('BILDAD', 'REF-BILDAD'), ('ZOPHAR', 'REF-ZOPHAR')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")
REF('REF-JOB-AFFLICTED', "Character reference sheet of " + C['JOB_A']['desc'] + ": full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. The same man some days later: his head is shaved, he has grown thin, all his fine clothes are gone. No blood. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", ['JOB'])

# ===== A: chapter 1
M('A01a', "{JOB}, stands on a low rise at sunrise and looks out over {UZ}. {ONE}. {NOHALO}. Medium-wide view.", "He stands upright and breathes calmly, looking out over the plain; the dry grass at his feet stirs a little. His mantle hangs still.", 1)
M('A01b', "{JOB}, bends down in his courtyard and gives a round loaf of bread into the two hands of a poor, bent old woman in a patched grey shawl. {TWO}. {WALLBG}. Morning light. Medium view.", "Both stay as they are painted; she holds the loaf in her two hands and bows her head a very little." + FACE, 2, 'I')
M('A02a', "A family portrait in the courtyard of a pale mud-brick house: {JOB}, and {JOBWIFE}, sit on a bench in the middle; behind them stand their grown children side by side in one row: on the left four bearded young men in brown, ochre, green and grey tunics, on the right three bearded young men in cream, rust and tan tunics; on mats in front of the bench sit three grown daughters in yellow, blue-grey and rose dresses. Exactly twelve people. Medium-wide view.", "")
M('A03a', "Morning over {UZ}: an immense flock of cream and brown sheep, close enough to see their horns and wool, streams past stone sheepfolds, with a few shepherds in brown wool among them. Wide view from slightly above.", "The sheep in front graze and lift their heads a little, each on its place. The air stays clear: no dust.")
M('A03b', "A long line of one-humped camels with loads stands in a golden plain in early light, led by herdsmen in ochre cloaks; the line goes on into the distance. Wide view.", "The camels stand; the nearest one slowly turns its head. The herdsmen stand still.")
M('A03c', "Ploughing season: many pairs of brown oxen under wooden yokes draw simple wooden ploughs through dark earth, one pair behind the other across a wide field, a ploughman in a brown tunic behind each. Wide view.", "The nearest pair of oxen takes a few slow, heavy steps forward in the direction they already face; the ploughman follows. The other pairs stay small and far away.")
M('A04a', "In a bright, plain room with mud-brick walls seven bearded young brothers and three grown sisters recline on mats round a low table with bread, grapes, olives and clay bowls, and talk together in friendship. No chairs. Medium-wide view.", "They talk quietly; one young man passes a bowl to his neighbour. Everyone stays on his place.")
M('A05a', "Before sunrise {JOB}, stands before an altar, a low heap of rough field stones, on which a wood fire burns, and lifts both open hands in prayer; thin grey dawn over the plain behind. {ONE}. {NOHALO}. Medium-wide view.", "He stands praying with lifted hands, his lips barely moving. The fire on the stones burns quietly and stays the same size. No sun appears.", 1)
M('A05b', "Close view of {JOB}, by the light of a fire that is outside the picture, his brow drawn with a father's care, his eyes lowered. {ONE}. Dark early dawn behind him. {NOHALO}.", "He looks down and breathes slowly; his lips barely part. His head stays as it is painted. Eyes stay natural and do not glow.", 1)
M('A06a', "{HEAVEN}. Before the brightness stand {SONS}. {FORMLESS}. Very wide view.", "", 0)
M('A06b', "{HEAVEN}. In the foreground, dark against the light and seen from behind, {SATAN}, has come and stands apart, alone. {FORMLESS}. Wide view.", "The dark, cloaked figure stands quite still, seen from behind. The brightness stays exactly as it is painted.", 1)
M('A07a', "{SATAN}, stands before a wide, soft, white-golden brightness that falls on him from the upper left, outside the picture; the light does not enter the hood. {ONE}. Dark violet-blue emptiness round him. {FORMLESS}. Medium view.", "He stands still; only the edge of the hood sinks a very little. Under the hood there is only black shadow. The brightness stays as it is.", 1)
M('A07b', "Seen from high above: {SATAN}, tiny and alone, walks across a vast, bare, brown land of ridges and dry valleys at dusk, casting one long shadow. {ONE}. Very wide view.", "The tiny figure walks slowly on in the direction he already faces. Nothing else moves.", 1, 'I')
M('A07c', "{SATAN}, seen from behind, stands at night on a dark hill and looks down on a sleeping town of flat-roofed mud-brick houses, in which a few small lamps burn. {ONE}. Wide view.", "He stands motionless, seen from behind. The few small lights stay small and still.", 1, 'I')
M('A08a', "Seen from high above through a gap in soft clouds, in one gentle patch of golden daylight: far below, small, {JOB}, kneels in prayer in his courtyard, his face to the ground. {ONE}. {NOHALO}. Wide view from above.", "The small man kneels still. The clouds are a still painting; the light stays the same.", 1)
M('A08b', "{JOB}, on his knees in his courtyard at evening, washes the dusty feet of an old traveller in a grey cloak, who sits on a stool. {TWO}. {WALLBG}. Medium view.", "Job holds the old man's foot over the basin and looks at it kindly; the water is still. The old man sits still." + FACE, 2, 'I')
M('A09a', "Close view of {SATAN}, turned half toward us, the long folds of the grey hood round a black, empty shadow; one thin, grey-sleeved arm is lifted a little in a scornful question, its hand hidden in the sleeve. {ONE}. Dark violet-blue emptiness behind him.", "He slowly lifts the sleeve a very little. Under the hood there is only black shadow.", 1)
M('A10a', "{ESTATE}, in rich evening light, surrounded on every side by a thick, high, green hedge of living bushes like a wall, quite closed. {NOPEOPLE}. Wide view from above.", "The leaves of the hedge stir very slightly in the evening air.", 0, 'I')
M('A10b', "Two of {JOB}'s farmhands in brown tunics pour golden grain from baskets into a tall clay storage jar in a storeroom full of such jars, while {JOB}, looks on. {THREE}: three men. Medium view.", "", 3)
M('A11a', "{SATAN}, seen from the side, stretches out one long, grey-sleeved arm toward the left, the hand hidden in the sleeve; far below under a dark sky lies, tiny, a lonely homestead in a plain. {ONE}. Wide view.", "The arm stays stretched out, still and heavy; the edge of the sleeve stirs a little.", 1)
M('A12a', "The immense, soft, white-golden brightness, seen above a dark sea of clouds; far below it, small, the lonely homestead of Job lies in a last patch of daylight. {EMPTY}. {FORMLESS}. Very wide view.", "")
M('A12b', "{SATAN}, seen from behind, goes away from the light down into darkness over a slope of dark cloud. {ONE}. Wide view.", "The cloaked figure goes slowly down and away from us, always seen from behind, getting a little smaller.", 1)
M('A13a', "Seen through a wide doorway: ten grown brothers and sisters recline round a low table by daylight, eating bread and drinking wine from clay cups, laughing together; the yard before the door lies empty. Medium-wide view.", "They eat and talk; one lifts a clay cup a little. Everyone stays on his place.")
M('A14a', "{SERVANT}, comes running into the courtyard toward {JOB}, who stands up from a bench, alarmed. {TWO}. {WALLBG}. Medium-wide view.", "The servant has stopped and breathes hard, one hand on his chest; Job stands and looks at him." + FACE, 2)
M('A15a', "{RAIDERS}, on foot and running, drive a herd of brown oxen and grey donkeys away over a ploughed field; a wooden plough lies overturned in the furrow in the foreground. No dead, no blood. Wide view.", "The raiders and the animals hurry away to the right, small; the overturned plough in front lies still. No dust cloud.")
M('A15b', "Close view of {SERVANT}, speaking, his eyes wide with horror, sweat and dirt on his face. {ONE}. {WALLBG}.", "He speaks hurriedly, his lips barely parted; no teeth show. His skin stays exactly as it is painted.", 1)
M('A16a', "Fire falls from a black sky: a broad curtain of orange fire comes down on a far-off brown pasture hill, where tiny sheep flee in all directions. Dark smoke. {NOPEOPLE}. Very wide view.", "The far fire burns on the hill and stays the same size. The tiny sheep in front run a little to the left. No explosion.", 0)
M('A16b', "A blackened, burnt pasture after a fire: scorched ground, thin grey smoke, a shepherd's wooden staff lying alone on the black earth. {NOPEOPLE}. No bones, no bodies. {DULL}. Medium view.", "")
M('A17a', "Three bands of {RAIDERS}, riding fast camels, come over a yellow ridge from the left, the middle and the right, toward a great herd of camels in the valley. Wide view.", "The riders come slowly down the ridge, each band on its own path. No dust cloud, no weapon is raised.")
M('A17b', "{JOB}, stands in his courtyard, one hand against the wall, before three exhausted young servants in torn brown tunics who have come one after another. {FOUR}: four men. {GRAVE}. Medium-wide view.", "The four men stand on their places; Job's hand rests on the wall; the servants breathe hard." + FACE, 4)
M('A18a', "A fourth young servant with a torn grey tunic has fallen on his knees before {JOB}, and stretches out both hands to him in despair, his face wet with sweat. {TWO}. {GRAVE}. {WALLBG}. Medium view.", "The kneeling man holds out his hands and speaks, his lips barely parted; Job stands and looks down at him." + FACE, 2)
M('A19a', "A mighty desert wind: a towering brown wall of dust and sand rolls over the plain toward one single flat-roofed mud-brick house, whose door hangs open; the grass lies flat. {NOPEOPLE}. Very wide view.", "The far wall of brown dust rolls slowly nearer; the house stands still. The grass in front bends in the wind.", 0)
M('A19b', "After the storm: the same house has collapsed into one great heap of mud bricks, broken roof beams and reeds under a yellow-grey sky; a clay cup lies in the dust in front. {NOPEOPLE}. No bodies. Wide view.", "")
M('A19c', "Close view of {JOB}, as he hears the last message: his face goes grey and empty, his eyes stare before him, his lips part without a word. {ONE}. {WALLBG}. {NOHALO}.", "He stands quite still like a portrait and breathes slowly. His face stays dry. His head does not move.", 1)
M('A20a', "{JOB}, standing, tears his deep-russet over-robe from the neck downward with both hands, his head bowed in agony. {ONE}. {WALLBG}. {DULL}. Medium view.", "His two fists hold the torn edges of the robe and tremble; his head stays bowed.", 1)
M('A20b', "The same man, Job, with a completely shaved head and a full, square, iron-grey beard, in a torn cream robe, lies on his knees with his forehead and both open hands on the bare earth of the courtyard, worshiping; beside him on the ground lie locks of cut grey hair. {ONE}. {WALLBG}. {NOHALO}. {DULL}. Medium view.", "He stays with his forehead on the ground; his back slowly rises and sinks with his breath.", 1)
M('A21a', "Close view of a man of about sixty with a completely shaved head, a strong hooked nose and a full, square, iron-grey beard, in a torn cream robe, kneeling upright, his empty open hands before him, his wet eyes lifted, broken and yet full of trust. {ONE}. {WALLBG}. {NOHALO}. {DULL}.", "He speaks quietly, his lips barely parted, his open hands still. Eyes stay natural and do not glow. His face stays exactly as wet as it is painted.", 1)
M('A21b', "Evening: the empty courtyard of the homestead; the empty stone sheepfolds stand open; far away, small, a man with a shaved head in a torn robe kneels alone. {ONE}. {ESTATE}. Very wide view.", "", 1, 'I')
M('A22a', "A man with a completely shaved head and an iron-grey beard, in a torn cream robe, sits on the earth against a mud-brick wall at night, his eyes closed, his hands folded, at peace in his grief, in cool moonlight. {ONE}. No lamp. {NOHALO}. Medium view.", "He sits still with closed eyes and breathes slowly.", 1, 'I')

# ===== B: chapter 2
M('B01a', "{HEAVEN}. {SONS}, stand before the brightness; and among them on the right, dark and small, {SATAN}. {FORMLESS}. Very wide view.", "")
M('B02a', "Seen from behind and below, {SATAN}, stands before the immense, soft, white-golden brightness, that fills the upper half of the picture. {ONE}. {FORMLESS}. Medium-wide view.", "He stands motionless, seen from behind; the brightness stays exactly as it is painted.", 1)
M('B02b', "{SATAN}, tiny, walks along the crest of a vast, moonlit sand dune, his long shadow before him. {ONE}. Very wide view.", "The tiny figure walks slowly on along the crest. Nothing else moves.", 1, 'I')
M('B03a', "{JOB_A}, seen in his torn robe, kneels in the empty, moonlit courtyard with lifted open hands and prays. {ONE}. {NOHALO}. Wide view from above.", "He kneels still with lifted hands and breathes.", 1, 'I')
M('B03b', "Close view of two old, sun-browned hands folded in prayer on the knees of a torn cream robe, in soft daylight from above. {HANDS}: exactly two hands.", "")
M('B04a', "{SATAN}, half turned to us, leans forward out of the darkness; the hood hangs over a black shadow. {ONE}. {FORMLESS}. Close view.", "He leans still, and the folds of the hood sink a very little. Under the hood there is only black shadow.", 1)
M('B05a', "{SATAN}, holds one long grey sleeve over a tiny, distant, moonlit homestead far below in a dark plain, so that its shadow lies over the house. {ONE}. Wide view.", "", 1)
M('B06a', "The immense, soft, white-golden brightness over a dark, still sea of clouds, and in the clouds one small, clear gap through which a homestead is seen far below. {EMPTY}. {FORMLESS}. Very wide view.", "")
M('B07a', "Night in a bare room: {JOB_A}, crouches bent double on a mat on the floor, his arms wrapped round himself in pain; a dark, cloaked shadow is seen on the wall behind him. {ONE}. No blood. Moonlight. Medium view.", "")
M('B07b', "Close view of an old man's forearms and hands, blotched all over with sore, dull-red, dry patches, held out trembling in grey daylight, coming from coarse dark-brown sackcloth sleeves. {HANDS}: exactly two hands. No blood, no open wounds.", "")
M('B08a', "{JOB_A}, sits on {ASHES}, and scrapes his forearm with a small, curved piece of broken brown pottery. {ONE}. {DULL}. Medium-wide view.", "He slowly draws the potsherd a little way along his forearm, his head bowed. No dust and no smoke rise from the ash.", 1)
M('B09a', "{JOBWIFE}, stands over {JOB_A}, who sits in the ashes on the left and looks up at her; her hands are clenched, her face is bitter with grief. {TWO}. {ASHBG}. Medium view.", "She speaks bitterly, her lips barely parted, her fists still at her sides; he sits still and looks up at her with closed lips." + FACE, 2)
M('B09b', "Close view of {JOBWIFE}, her face full of anger and despair, her eyes red with weeping. {ONE}. {DULL}, only dull sky behind her.", "She stands quite still like a portrait and breathes hard. Her face stays exactly as wet as it is painted.", 1)
M('B10a', "{JOB_A}, sitting in the ashes, lifts his face and one open hand to {JOBWIFE}, who has turned half away on the right and covers her mouth with her shawl. {TWO}. {ASHBG}. Medium view.", "He speaks gently and firmly, his lips barely parted, his hand still; she stands half turned away and does not move.", 2)
M('B10b', "Close view of {JOB_A}, tired and steadfast, looking straight before him. {ONE}. {ASHBG}. {NOHALO}.", "He sits still like a portrait; his chest rises and sinks with his breath. His skin stays exactly as it is painted.", 1)
M('B11a', "{ELIPHAZ}, {BILDAD}, and {ZOPHAR}, travellers with bundles, meet at a lonely well in a brown plain, each coming from a different side, and greet one another gravely. {THREE}: three men. {GRAVE}. Medium-wide view.", "The three men stand on their places and look at one another; the old man nods once, slowly." + FACE, 3)
M('B12a', "{ELIPHAZ}, {BILDAD}, and {ZOPHAR}, seen half from the side, have stopped on a dusty road and stare, shocked, into the distance on the right, where on a pale ash heap a small, dark figure sits. Exactly four people: three men in front, one far away. Wide view.", "The three men stand still, shocked; the far figure sits still.", 4)
M('B12b', "{ELIPHAZ}, on the left, {BILDAD}, in the middle, and {ZOPHAR}, on the right, weep aloud: the first tears his mantle with both hands, the second presses both fists to his brow, the third holds a handful of grey dust above his own bowed head. {THREE}: three men. Bare plain behind. {DULL}. Medium view.", "Each of the three stays in the posture he is painted in and trembles with weeping. Their faces do not change, no tears run.", 3)
M('B13a', "{JOB_A}, sits on the ground in the middle of {ASHES}, and round him on the bare ground, silent and at a little distance, sit {ELIPHAZ}, {BILDAD}, and {ZOPHAR}. {FOUR}: four men. {GRAVE}. {DULL}. Wide view.", "The four men sit silent and motionless, only breathing.", 4)
M('B13b', "Night: the same four men, dark shapes in blue moonlight, sit silent on the ground round a pale ash heap under a wide sky of small stars. {FOUR}: four men. No fire, no lamp. Very wide view.", "")

# ===== C: 3
M('C01a', "{JOB_A}, sitting in the ashes, has raised his head at last and opens his mouth to speak, his face full of anguish. {ONE}. {ASHBG}. {NOHALO}. Medium view.", "He begins to speak, his lips barely parted; his hands lie on his knees.", 1)
M('C02a', "{ELIPHAZ}, {BILDAD}, and {ZOPHAR}, sit side by side on the ground and look up, startled, toward someone outside the picture on the left. {THREE}: three men. {GRAVE}. Dull empty plain behind. Medium view.", "The three men sit still and listen with closed lips.", 3)
M('C03a', "A heavy black cloud sinks over the low, flat roof of a lonely mud-brick house on a plain and swallows the last light of the evening. {EMPTY}. Wide view.", "", 0, 'I')
M('C23a', "Seen from high above: a small, lone man in a dark-brown tunic stands on a path that ends in front of him in a thick, grey, trackless mist on all sides. {ONE}. Very wide view.", "The small man stands still. The grey mist drifts very slowly.", 1, 'I')
M('C25a', "Close view of {JOB_A}, his face in his two hands, his shoulders bent. {ONE}. {ASHBG}.", "He holds his face in his hands; his shoulders rise and sink with heavy breath.", 1)
M('C26a', "Night: {JOB_A}, lies awake on the ash heap, wrapped in his sackcloth, his eyes open, staring into the dark, in thin moonlight. {ONE}. No lamp, no fire. Medium view.", "He lies still with open eyes and breathes. Nothing else moves.", 1, 'I')

# ===== D, E: 4-5 Eliphaz
M('D01a', "{ELIPHAZ}, on the right, seated on the ground, bends toward {JOB_A}, on the left, and begins to speak with a lifted, careful hand. {TWO}. {ASHBG}. Medium view.", "The old man in the indigo mantle speaks calmly, his hand still; Job sits with lowered eyes and closed lips.", 2)
M('D07a', "Close view of {ELIPHAZ}, speaking gently but sure of himself. {ONE}. Dull sky behind him. {NOHALO}.", "He speaks calmly, his lips barely parted. His head stays upright as it is painted.", 1)
M('D08a', "A farmer with a hard face in a dark tunic ploughs a stony field under a stormy sky, and in the furrows behind him grow only thorns and thistles. {ONE}. No oxen: he drags the small wooden plough himself. Wide view.", "", 1, 'I')
M('E17a', "A father in a brown tunic holds the wrist of his grown young son firmly and looks at him with earnest love; the son lowers his eyes. {TWO}: two men. {WALLBG}. Medium view.", "Both stand still; the father looks at his son and slowly nods once. Lips stay closed.", 2, 'I')
M('E18a', "Close view of two careful old hands winding a clean strip of linen round the wounded forearm of another person. {HANDS}: exactly three hands. No blood.", "", 0, 'I')

# ===== F: 6 Job
M('F01a', "{JOB_A}, on the left, answers with one hand pressed to his breast; {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, sit on the right and listen, unmoved. {FOUR}: four men. {ASHBG}. Medium-wide view.", "Job speaks, his hand on his breast; the three others sit still with closed lips.", 4)
M('F02a', "A wooden balance scale, a plain beam hanging from a cord in a man's hand: the left pan, with one small, dark, heavy stone, hangs deep down; the right pan, heaped with yellow sand, is lifted high. Only one hand in the picture. No stand, no metal. Dark background. Close view.", "", 0, 'I')
M('F03a', "An endless seashore of pale sand under a grey sky, with the calm grey sea beside it. {EMPTY}. Very wide view.", "", 0, 'I')
M('F14a', "Close view of {JOB_A}, who stretches out one open hand, pleading, toward someone outside the picture on the right. {ONE}. {ASHBG}.", "He holds out his open hand and speaks, his lips barely parted. The hand stays still.", 1)
M('F15a', "A dry stream bed in a brown desert valley: cracked mud, white stones and dead reeds where water once ran; a small caravan of three thirsty men with two camels stands before it, disappointed. Wide view.", "The men stand still with hanging arms and look at the dry bed; one camel slowly lowers its head.", 3)
M('F24a', "{JOB_A}, seen from the side on the left, looks up at {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, on the right with open, honest hands. {FOUR}: four men. {ASHBG}. Medium view.", "Job holds his open hands before him; the three others look away with closed lips.", 4)

# ===== H: 8 Bildad
M('H01a', "{BILDAD}, on the right, has risen to his feet and speaks down to {JOB_A}, who sits on the left in the ashes; his heavy hand is stretched out flat. {TWO}. {ASHBG}. Medium view.", "The standing man speaks sternly, his hand still; Job sits with bowed head and closed lips.", 2)
M('H03a', "Close view of {BILDAD}, frowning, speaking severely. {ONE}. Dull sky behind him.", "He speaks severely, his lips barely parted; his head stays as it is painted.", 1)
M('H04a', "Close view of {JOB_A}, struck to the heart by these words, his eyes closed in pain. {ONE}. {ASHBG}.", "He sits quite still with closed eyes; his jaw is tense. His face does not change.", 1)
M('H05a', "Painted as a pale, hopeful picture in soft gold light: a man in a cream robe, seen from behind, kneels in the open doorway of a house with lifted hands before a bright morning plain. {ONE}. {NOHALO}. Medium-wide view.", "He kneels still, seen from behind. The light stays the same.", 1, 'I')
M('H06a', "{ESTATE}, whole and rich in bright morning light, the folds full of white sheep. Wide view from above.", "", None, 'I')

# ===== I: 9 Job
M('I01a', "{JOB_A}, sitting in the ashes, looks up at the darkening evening sky. {ONE}. {ASHBG}. Medium view.", "He looks up and breathes slowly; his head stays as it is painted.", 1)
M('I02a', "Seen from far away and from behind: {JOB_A}, tiny, stands at the edge of the plain under one enormous evening sky of towering clouds. {ONE}. Very wide view.", "The tiny man stands still. The clouds are a still painting.", 1, 'I')
M('I08a', "The heavens are stretched out like a vast, dark-blue tent cloth over a wild, dark, stormy sea with high waves; a soft brightness lies like a path over the tops of the waves. {EMPTY}. {FORMLESS}. Very wide view.", "")
M('I09a', "A deep, clear night sky over a black ridge: the seven small stars of the Pleiades close together, the three stars of the belt of Orion in one row and many others, painted as small, quiet points of light. No lines between the stars, no figures. {EMPTY}. Very wide view.", "")
M('I10a', "A range of huge, snow-covered mountains at first light above a dark valley with a roaring white waterfall, wild and beautiful beyond measure. {EMPTY}. Very wide view.", "")
M('I32a', "{JOB_A}, stands at the foot of the ash heap at dusk with both empty hands stretched upward to the wide, silent sky. {ONE}. {NOHALO}. Wide view.", "He stands with lifted hands and breathes; the sky stays exactly as it is painted.", 1)
M('I33a', "Close view of {JOB_A}, looking to the left and then nowhere, lonely, one hand laid flat on the empty air beside him. {ONE}. Dusk, bare plain behind.", "He sits still and his open hand slowly sinks a little.", 1)
M('I33b', "A bare plain at dusk, divided by a deep, dark ravine: on this side stands one small man in a dark-brown tunic; on the far side there is only a soft, golden brightness in the sky, and no bridge between. {ONE}. {FORMLESS}. Very wide view.", "", 1, 'I')

# ===== K: 11 Zophar
M('K01a', "{ZOPHAR}, on the right, leans forward and points his finger at {JOB_A}, on the left, who sits upright in the ashes and looks at him. {TWO}. {ASHBG}. Medium view.", "The man in olive green speaks sharply, his pointing hand still; Job looks at him with closed lips. No one touches anyone.", 2)
M('K13a', "Close view of {ZOPHAR}, speaking quickly and sharply, his brows drawn together. {ONE}. Dull sky behind him.", "He speaks sharply, his lips barely parted; his head stays as it is painted.", 1)
M('K14a', "Painted as an imagined picture with soft edges: a man, seen from behind, throws a handful of dark stones out of the door of a black, low, wide goat-hair tent into the night. {ONE}. Medium view.", "", 1, 'I')
M('K15a', "Close view of {JOB_A}, who lifts his blotched face and looks straight before him, unafraid and very tired. {ONE}. {ASHBG}. {NOHALO}.", "He looks straight ahead and breathes slowly; his skin stays exactly as it is painted.", 1)

# ===== M: 12 Job
M('M01a', "{JOB_A}, has risen to his feet in the ashes and faces {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, who sit on the ground on the right and look up at him. {FOUR}: four men. {DULL}. Medium-wide view.", "Job stands and speaks, one hand on his breast; the three seated men look up with closed lips.", 4)
M('M03a', "Close view of {JOB_A}, speaking with dignity, a spark of strength in his tired eyes. {ONE}. Dull sky behind him. {NOHALO}.", "He speaks firmly, his lips barely parted. Eyes stay natural and do not glow.", 1)
M('M07a', "A wild ox, a grey wild donkey with her foal and two gazelles stand together at a small water hole in a brown valley at dawn and look toward us. {NOPEOPLE}. Medium-wide view.", "The animals stand still; the gazelles' ears turn a little. The water is a flat painted surface.", 0)
M('M07b', "A flight of storks with wide white and black wings glides high over a brown river valley in morning light. {EMPTY}. Wide view.", "The storks glide slowly on with spread wings. The land below is a still painting.", 0)
M('M08a', "Under clear green water a shoal of silver-brown fish swims over smooth stones, with shafts of soft daylight from above. {NOPEOPLE}. Wide view.", "The fish swim slowly on, all in the same direction.", 0)
M('M08b', "Close view of dark, open earth in which a small green shoot has just come up, in low morning light. {NOPEOPLE}.", "", 0)
M('M09a', "{JOB_A}, stands and points with one open hand to the wide plain, the hills and the clouded sky. {ONE}. Seen half from behind. Wide view.", "He stands with his arm held out, still; the grass stirs a very little.", 1)
M('M10a', "Close view: an old, blotched hand holds the tiny hand of a newborn child that lies wrapped in linen. {HANDS}: exactly two hands.", "", 0, 'I')
M('M10b', "{JOB_A}, seen small from behind, sits again on the pale ash heap and looks to the horizon, where between dark clouds one long, narrow band of soft light has opened. {ONE}. No sun disc, no rays. Very wide view.", "He sits still, seen from behind. The sky stays exactly as it is painted.", 1, 'I')

NOTES = [
 "Text: Job 1 and 2 complete; from the speeches only whole, connected verses: 3:1-3, 23, 25-26; 4:1, 7-8; 5:17-18; 6:1-3, 14-15, 24; 8:1, 3-6; 9:1-2, 8-10, 32-33; 11:1, 13-15; 12:1, 3, 7-10. Left out: 3:4-22, 24; 4:2-6, 9-21; 5:1-16, 19-27; 6:4-13, 16-23, 25-30; 7; 8:2, 7-22; 9:3-7, 11-31, 34-35; 10; 11:2-12, 16-20; 12:2, 4-6, 11-25. Job 13-42 follows in s02e06b to d. The passages in which Job wishes he had died are kept to 3:3 and never pictured.",
 "Placement in the age of the patriarchs is tradition; the text gives no date and where Uz lay is not decided (I: a dry grassland at the edge of the eastern desert).",
 "Speakers: N narrator; G the LORD; SA Satan; J Job; M1-M4 the four messengers; W Job's wife; EL Eliphaz; BI Bildad; ZO Zophar. The same voices belong to s02e06b to d.",
 "Still ids: letter = chapter (A 1, B 2, C 3, D 4, E 5, F 6, H 8, I 9, K 11, M 12), then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "God is only a formless brightness. The sons of God are distant figures of pale light without faces or wings; who they are is not decided. Satan is the faceless, hooded figure of s08e02a, so that the film shows him in one way.",
 "1:15-19: no killing and no dead are shown; the ruined house is empty. 2:7: the boils are dull, dry patches, no gore. Shaved head from 1:20 (T), sackcloth from 16:15 (T, told later). The friends' looks are I; Eliphaz is the oldest (15:10 speaks of the grey-haired and aged).",
 "8:4 is Bildad's claim, not the narrator's; Job's face answers it. 42:7 later says the friends have not spoken rightly of God.",
]
finish(ID, "The Trial of Job", "Job 1-12, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture. Job 1-2 is complete; the speeches are selected verses.", "The imagery is artistic interpretation."],
 "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. The land of Uz at the edge of the eastern desert in the age of the patriarchs, almost four thousand years ago: where people are described they are fully dressed in simple garments of wool or linen; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects.", takes=2)
