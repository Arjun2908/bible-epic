#!/usr/bin/env python3
"""Builds episodes/s02e06c/episode.json (Job 23-33, a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's02e06c'; q = L('s09e01b')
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
  "desc": "Zophar the Naamathite, a wiry man of about forty-five with a sharp, bony, impatient face, a thin, pointed nose, narrow black eyes, cropped black hair and a short, pointed black beard, wearing an ankle-length robe of dull olive-green wool with a red cord round the waist"},
 'ELIHU': {"name": "Elihu son of Barachel the Buzite", "ref": "refs/REF-ELIHU.jpg", "voice": "am_puck",
  "desc": "Elihu son of Barachel the Buzite, a grown young man of about twenty-seven, tall and strong-shouldered, with a square, eager face, a firm jaw, burning light-brown eyes under straight black eyebrows, short, thick, wavy black hair and a short, dense, black beard, wearing a knee-length tunic of faded terracotta-red wool, a wide black leather belt and laced leather sandals"}}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE']}
B.update({
 "ASHES": "a wide, low heap of pale-grey ash outside the house, on the bare, dusty plain",
 "ASHBG": "Behind there is only the pale-grey ash heap and the empty, dusty plain under a dull sky; no buildings",
 "WALLBG": "Behind there is only one plain, rough wall of pale mud brick from the left edge to the right edge, with nothing hanging on it",
 "DULL": "The light is flat and grey; the sky is dull",
 "GRAVE": "Every face is grave, the lips closed; nobody smiles",
 "TOWNGATE": "the open square inside the gate of an ancient town of pale mud brick: a square gateway under one straight wooden beam, low flat-roofed houses, stone benches along the walls; no arches, no towers",
 "MINERS": "ancient miners, lean, sinewy men in short, dust-grey tunics with cloths wound round their heads",
 "SHAFT": "a narrow, rough mine shaft cut by hand through dark rock",
 "MEMO": "Painted as a warm, bright memory in rich golden light",
})
VO = {"J": "am_onyx -1", "BI": "am_fenrir", "EH": "am_puck"}
n = 0
def say(ch, x, y, who):      # one beat per verse; `who` speaks everything in it
    global n
    for v in range(x, y + 1):
        t = bsb.verse('JOB', ch, v).replace('“', '').replace('”', '').strip(' ()—' if (ch, v) == (31, 35) else ' '); n += len(t.split())
        add(ch, v, [{"sp": who, "text": t}])
def add(ch, v, segs): author._beats.append({"id": f"bjob{ch}_{v:02d}", "ref": {"book": 'JOB', "ch": ch, "v": [v, v]}, "segs": segs})
for a in [(23, 1, 1, 'N'), (23, 3, 3, 'J'), (23, 8, 10, 'J'), (25, 1, 1, 'N'), (25, 2, 4, 'BI'), (26, 1, 1, 'N'), (26, 7, 8, 'J'), (26, 14, 14, 'J'), (27, 1, 1, 'N'), (27, 2, 6, 'J'),
          (28, 1, 1, 'J'), (28, 3, 4, 'J'), (28, 6, 7, 'J'), (28, 9, 10, 'J'), (28, 12, 15, 'J'), (28, 20, 21, 'J'), (28, 23, 28, 'J'), (29, 1, 1, 'N'), (29, 2, 3, 'J'), (29, 5, 5, 'J'), (29, 7, 8, 'J'), (29, 12, 13, 'J'), (29, 15, 16, 'J'),
          (30, 1, 1, 'J'), (30, 9, 10, 'J'), (30, 19, 20, 'J'), (30, 26, 26, 'J'), (30, 31, 31, 'J'), (31, 5, 6, 'J'), (31, 13, 15, 'J'), (31, 35, 35, 'J')]: say(*a)
add(31, 40, [{"sp": "N", "text": "Thus conclude the words of Job."}]); n += 6
say(32, 1, 5, 'N')
t = bsb.verse('JOB', 32, 6); k = t.index('“'); add(32, 6, [{"sp": "N", "text": t[:k].strip()}, {"sp": "EH", "text": t[k + 1:].strip()}]); n += len(t.split())
say(32, 7, 9, 'EH'); say(33, 1, 1, 'EH'); say(33, 12, 18, 'EH'); say(33, 23, 25, 'EH'); say(33, 29, 30, 'EH')
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

for k, r in [('JOB', 'REF-JOB'), ('JOBWIFE', 'REF-JOBS-WIFE'), ('ELIPHAZ', 'REF-ELIPHAZ-TEMANITE'), ('BILDAD', 'REF-BILDAD'), ('ZOPHAR', 'REF-ZOPHAR'), ('ELIHU', 'REF-ELIHU')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")
REF('REF-JOB-AFFLICTED', "Character reference sheet of " + C['JOB_A']['desc'] + ": full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. The same man some days later: his head is shaved, he has grown thin, all his fine clothes are gone. No blood. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", ['JOB'])

# ===== A: 23 Job seeks God
P('A01a', "{JOB_A}, sits in the ashes on the left with one lifted hand and answers {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, who sit on the ground on the right. {FOUR}: four men. {ASHBG}. {GRAVE}. Medium-wide view.")
P('A03a', "Close view of {JOB_A}, looking up with longing, his eyes searching the sky. {ONE}. {ASHBG}. {NOHALO}.")
P('A08a', "{JOB_A}, tiny and alone with a plain wooden staff, walks toward a pale dawn over an endless, bare plain; his long tracks lie behind him in the dust. {ONE}. Very wide view.", 'I')
P('A08b', "{JOB_A}, seen from behind, stands on a cliff at evening and shades his eyes with one hand, looking out over an empty, copper-coloured sea. {ONE}. No ship. Wide view.", 'I')
P('A09a', "In a snowstorm between black northern rocks {JOB_A}, bends against the wind, one arm before his face. {ONE}. Medium-wide view.", 'I')
P('A10a', "Close view of a small, rough clay melting bowl in a glowing charcoal fire, full of liquid shining gold, and dark dross drifting to its edge. {NOPEOPLE}. Dark background.")
P('A10b', "Close view of {JOB_A}, by the warm glow of a fire outside the picture on the left, his worn face firm and full of trust. {ONE}. Dark background. {NOHALO}.")

# ===== B: 25 Bildad
P('B01a', "{BILDAD}, stands with folded arms over the seated men and speaks, his heavy brows drawn together; {ELIPHAZ}, and {ZOPHAR}, sit beside him and nod. {THREE}: three men. {ASHBG}. Medium view.")
P('B02a', "A boundless night sky full of countless small, quiet stars in order, rank above rank, over a dark, sleeping plain. {EMPTY}. Very wide view.")
P('B03a', "The light of early morning reaches everything at once: a mountain ridge, a river, a village of mud-brick houses, a flock with its shepherd and a woman at a well, seen from high above. Very wide view.")
P('B04a', "Close view of the face of {JOB_A}, bowed deeply, his eyes closed, one blotched hand over his brow. {ONE}. {DULL}, dark behind him.")

# ===== C: 26 Job
P('C01a', "{JOB_A}, sits up straight in the ashes and answers with a spark in his tired eyes, one open hand held out. {ONE}. {ASHBG}. Medium view.")
P('C07a', "The round earth, blue, brown and white with cloud, hangs free in deep, black, empty space, lit softly from the left; nothing holds it. No other planets, no sun in the picture. Very wide view.")
P('C08a', "Immense, towering dark clouds, heavy with rain like full sacks, hang over a wide, thirsty land; not one drop falls. {EMPTY}. Very wide view.")
P('C14a', "On an endless, dark plain one single small man in a dark-brown tunic, seen from behind, listens with a lifted head, while far away on the horizon a mighty thunderstorm stands with silent lightning. {ONE}. Very wide view.")
P('C14b', "The outermost edge of an enormous, soft, white-golden brightness glides over the tops of dark mountains like the hem of a garment of light; most of it lies outside the picture above. {EMPTY}. {FORMLESS}. Very wide view.")

# ===== D: 27
P('D01a', "{JOB_A}, stands in the ashes, one hand raised to heaven as for an oath, the other on his breast. {ONE}. {DULL}. {NOHALO}. Medium view, seen from slightly below.")
P('D03a', "Very close view of the lips, the grey beard and the strong nose of {JOB_A}, in cold morning air, seen from the side. {ONE}. Dark background.")
P('D04a', "Seen over the shoulder of {JOB_A}, whose shaved head and shoulder are dark in the foreground: {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, look at him in anger and disbelief. {FOUR}: four men. {ASHBG}. Medium view.")
P('D05a', "Close view of {JOB_A}, slowly shaking his head, his jaw set, his eyes clear. {ONE}. {ASHBG}.")
P('D06a', "Close view of two blotched old hands clenched firmly together before a chest in dark-brown sackcloth, the knuckles pale. {HANDS}: exactly two hands.")

# ===== E: 28 the mine and wisdom
P('E01a', "{MINERS}, break silver ore from a glittering vein in a dark rock wall by the light of small clay oil lamps on the ground. Exactly three men. Medium-wide view.")
P('E01b', "A goldsmith, an old bearded man in a leather apron, blows through a long reed pipe into a small charcoal fire where gold melts in a clay bowl; the glow lights his wrinkled face from below. {ONE}. Dark workshop. Medium view.")
P('E03a', "In {SHAFT}, one of the {MINERS}, crawls forward on hands and knees, a tiny clay oil lamp held before him; round him the deepest black. {ONE}. Medium view.")
P('E04a', "Seen from far across a wild, dizzy ravine: one tiny miner hangs on a long rope before a huge, bare cliff wall, swaying over the depth, far from every house. {ONE}. Very wide view.")
P('E04b', "Looking straight down a deep, square mine shaft: far below hangs a man in a dust-grey tunic on a rope, his face lifted, a tiny lamp in his hand. {ONE}.")
P('E06a', "Close view: a miner's dusty hand lifts a broken piece of rock in which deep-blue sapphire stone with flecks of gold shines in lamplight. {HANDS}: exactly one hand.")
P('E07a', "A great falcon with spread wings glides high over a wild, bare mountain land and looks down; in the rock below no path and no opening is seen. {EMPTY}. Wide view.")
P('E09a', "{MINERS}, swing heavy stone hammers and wooden levers against a huge boulder at the foot of a mountain, and the boulder begins to tilt. Exactly four men. {DULL}. Medium-wide view.")
P('E10a', "In a tunnel hewn through reddish rock a narrow channel of dark water runs along the floor; a miner kneels beside it and looks with bright eyes at a gleaming vein of ore in the wall. {ONE}. One small clay oil lamp. Medium view.")
P('E12a', "{JOB_A}, seen from the side, asks with both open hands before him, looking into the distance; the evening wind lies on the plain. {ONE}. {ASHBG}. {NOHALO}. Medium view.")
P('E12b', "A young man in a grey cloak stands small at a crossing of many empty roads in a wide land and does not know where to go. {ONE}. Very wide view from above.", 'I')
P('E13a', "A crowded market street of an ancient town: merchants with cloth, grain and copper bowls, buyers who bargain, a camel; in the middle a thoughtful man in a grey cloak stands still and looks round in vain. {NOWRITE}. Medium-wide view.", 'I')
P('E14a', "Deep under the sea: dark blue-green water over black rocks, with faint daylight far above, silent and empty. {NOPEOPLE}. No ships. Very wide view.")
P('E14b', "A dark, heaving sea under grey clouds, wave behind wave to the horizon. {EMPTY}. Very wide view.")
P('E15a', "Close view of a plain wooden balance: a wooden beam hangs from a cord; on one pan lies a heap of gold rings and rough silver pieces, the other pan is empty and yet hangs lower. No people, no hands, no metal stand. Dark background.")
P('E20a', "The same young man in a grey cloak sits at night on a stone under countless stars, his chin on his hand, and thinks. {ONE}. Wide view.", 'I')
P('E21a', "A wide marsh at dusk: herons, a stag and a fox at the edge of the reeds, storks in the sky; all of them look in different directions. {NOPEOPLE}. Wide view.")
P('E23a', "Above a dark mountain land with a hundred valleys full of mist one long, soft, white-golden brightness opens in the clouds and shines down to the deepest valley. {EMPTY}. {FORMLESS}. No sun disc, no rays. Very wide view.")
P('E24a', "The whole wide earth seen from a great height: rivers, deserts, forests, snow mountains and the curved shore of a sea under drifting clouds, in soft light. {EMPTY}. Very wide view.")
P('E25a', "Wind bends a wide field of tall, golden grass in great waves, and a single thorn tree leans. {EMPTY}. Wide view.")
P('E25b', "Clear green water fills a great, round bowl of rock exactly to its rim, high in the mountains, smooth and still. {EMPTY}. Wide view.")
P('E26a', "A grey curtain of rain ends in a sharp line in the middle of a plain; over it one forked lightning goes down along the dark cloud. {EMPTY}. Very wide view.")
P('E27a', "First light, soft and white-golden, lies over a new, untouched land of water, hills and young green trees. {EMPTY}. {FORMLESS}. No sun disc. Very wide view.")
P('E28a', "A father, a mother and two small children, seen from the side, kneel together on the earth before their house in the evening, their heads bowed in reverence. {FOUR}: four people. {NOHALO}. Medium view.", 'I')
P('E28b', "At a fork of a path in the evening a man in a brown cloak turns his back on the left, dark way, where armed men wave to him from the shadow of trees, and walks to the right, where the land lies in light. Medium-wide view.", 'I')

# ===== F: 29 the days gone by
P('F01a', "Close view of {JOB_A}, sitting in the ashes with half-closed eyes, remembering; for the first time a faint tenderness lies on his worn face. {ONE}. {ASHBG}. {NOHALO}.")
P('F02a', "{MEMO}: {JOB}, walks through his ripe barley field in the early morning and lets his hand glide over the ears. {ONE}. {NOHALO}. Medium-wide view.", 'I')
P('F03a', "Night: {JOB}, walks calmly along a dark, rocky path; a soft, warm light from above the picture falls on the path before his feet. {ONE}. No lamp, no torch in his hands. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('F05a', "{MEMO}: {JOB}, sits on the ground in his courtyard, laughing, with two small boys on his back and shoulders and a little girl with braids on his lap. {FOUR}: one man and three small children. {WALLBG}. Medium view.")
P('F07a', "{MEMO}: {JOB}, comes through the gateway into {TOWNGATE}; everyone turns to him with respect. Wide view.")
P('F08a', "{MEMO}: in {TOWNGATE}, old white-bearded men rise from a stone bench and lay their hands on their breasts, and two young men step back into the shadow, before {JOB}, who stands on the left. Medium view.")
P('F12a', "{MEMO}: {JOB}, stands between a rich, angry man in a purple-brown robe and a thin, frightened, barefoot boy in a torn tunic, whom he shields with his arm. {THREE}. {WALLBG}. Medium view.")
P('F13a', "{JOB}, kneels beside the mat of a dying old man and holds his hand; the old man lifts his other hand to bless him. {TWO}. A plain, dim mud-brick room. {NOHALO}. Medium view.")
P('F13b', "{MEMO}: an elderly widow in a black shawl clasps a full sack of grain and sings for joy with lifted face; beside her stands {JOB}, and looks at her kindly. {TWO}. {WALLBG}. Medium view.")
P('F15a', "{MEMO}: {JOB}, leads an old blind man with closed eyelids by the arm along a road, and carries a lame boy on his back. {THREE}. Medium view.")
P('F16a', "{MEMO}: at evening {JOB}, stands in the open door of his house and welcomes a dusty, ragged stranger with a wide gesture of his arms. {TWO}. {WALLBG}. Medium view.")

# ===== G: 30 but now
P('G01a', "Three ragged young men with coarse, mocking faces stand on the dusty road, laugh and point at someone who is outside the picture on the right. {THREE}: three men. {DULL}. Medium view.")
P('G09a', "The same three ragged young men dance and beat on a small hide drum behind the bent back of {JOB_A}, who sits in the ashes in front and looks down. {FOUR}: four men. {DULL}. Medium view.")
P('G10a', "People on the road, a merchant, a woman with a jar and two farmers, make a wide circle round the ash heap where {JOB_A}, sits, and cover their mouths with their cloaks. {DULL}. Wide view.")
P('G19a', "{JOB_A}, lies on his side in wet, brown mud in the rain, propped on one elbow, his tunic soaked. {ONE}. {DULL}. Medium view.")
P('G20a', "{JOB_A}, on his knees in the rain, cries out with a lifted face and both empty hands stretched up to a closed, iron-grey sky. {ONE}. {NOHALO}. Wide view.")
P('G26a', "The last narrow strip of light on the horizon dies under a rolling black cloud over a bare plain with one leafless tree. {EMPTY}. Very wide view.")
P('G31a', "A small wooden harp with two broken strings and a reed flute lie in the grey ashes, beside a blotched old hand. {HANDS}: exactly one hand. Close view.")

# ===== H: 31 the oath
P('H05a', "{JOB_A}, stands upright in the ashes and swears, looking us straight in the eyes, both open hands held out so that they can be seen. {ONE}. {ASHBG}. {NOHALO}. Medium view.")
P('H06a', "A plain wooden balance hangs quite level against a dark, stormy sky, both pans empty; nobody holds it. {NOPEOPLE}. No metal stand. Close view.")
P('H13a', "{MEMO}: {JOB}, sits on a low stool in his courtyard and listens attentively to a servant woman and a servant man in plain brown clothes, who stand before him and speak freely. {THREE}. {WALLBG}. Medium view.")
P('H14a', "{JOB_A}, seen from behind, kneels, very small, before an immense, soft, white-golden brightness that opens in dark clouds. {ONE}. {FORMLESS}. {NOHALO}. Very wide view.", 'I')
P('H15a', "Two newborn babies lie side by side on one brown wool blanket, one wrapped in fine white linen, the other in coarse grey cloth; both have the same small, sleeping face. Close view.")
P('H35a', "Close view of {JOB_A}, crying out with all the strength he has left, his eyes wide and full of hope and defiance. {ONE}. Dark sky behind him. {NOHALO}.")
P('H35b', "An old, blotched hand presses a small round clay seal on a blank sheet of pale leather. {HANDS}: exactly one hand. {NOWRITE}. Close view.")
P('H40a', "{JOB_A}, has sat down again in the ashes, his back to us, his head bowed, silent. {ONE}. Evening over the plain. Wide view.")

# ===== I: 32 Elihu
P('I01a', "{ELIPHAZ}, {BILDAD}, and {ZOPHAR}, sit on the ground and are silent; the first has closed his eyes, the second looks away, the third stares at the earth. {THREE}: three men. {ASHBG}. Medium view.")
P('I02a', "{ELIHU}, who has sat behind the others until now, springs to his feet, his fists clenched, his eyes burning with anger. {ONE}. {ASHBG}. Medium view.")
P('I02b', "{ELIHU}, on the right, looks with anger at {JOB_A}, who sits in the ashes on the left with raised head. {TWO}. {ASHBG}. Medium view.")
P('I03a', "{ELIHU}, on the left, turns with a sweeping hand to {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, on the right, who lower their eyes, ashamed. {FOUR}: four men. {ASHBG}. Medium view.")
P('I04a', "Some time before: {ELIHU}, sits a little apart on the ground, his arms round his knees, biting his lip, and listens to the old men, who are seen from behind in the foreground. {DULL}. Medium-wide view.")
P('I05a', "Close view of {ELIHU}, his nostrils tight, his brows drawn together, about to speak. {ONE}. Dull sky behind him.")
P('I06a', "{ELIHU}, stands with one hand on his breast and bows a little before {ELIPHAZ}, who sits on the ground and looks up at him. {TWO}: two men. {ASHBG}. Medium view.")
P('I07a', "Close view of the deeply lined, old hands of {ELIPHAZ}, resting on the top of a plain wooden staff, and his long white beard above them. {HANDS}: exactly two hands.")
P('I08a', "Close view of {ELIHU}, speaking with fire, his face lit by soft daylight from above, the wind in his hair. {ONE}. Dull sky behind him. {NOHALO}.")
P('I09a', "Seen from the side: {ELIHU}, stands and speaks to {BILDAD}, and {ZOPHAR}, who sit and look up at him, taken by surprise. {THREE}: three men. {ASHBG}. Medium view.")

# ===== J: 33
P('J01a', "{ELIHU}, has knelt down on one knee before {JOB_A}, so that their faces are at one height, and speaks to him earnestly. {TWO}: two men. {ASHBG}. Medium view.")
P('J12a', "{ELIHU}, points upward with one arm to the immense, clouded sky, tiny beneath it, and {JOB_A}, sits before him and looks up. {TWO}: two men. Very wide view.")
P('J13a', "Close view of {JOB_A}, listening in silence, his eyes on the speaker outside the picture on the right. {ONE}. {ASHBG}.")
P('J14a', "A dense crowd hurries through a street of mud-brick houses with sacks and baskets, everyone looking down; only one small child stands still and looks up to a soft brightness in the sky. {FORMLESS}. Medium-wide view.", 'I')
P('J15a', "A bearded man lies asleep on a mat in a dark, plain room; a soft, pale light falls on his face through a small, square opening high in the wall. {ONE}. {FORMLESS}. Medium view.")
P('J16a', "The same bearded man sits upright on his mat in the dark, wide awake with fear, his hand on his heart. {ONE}. No lamp. Medium view.")
P('J17a', "At night a man in a dark cloak stops at the edge of a doorway, lets go of the door and turns back, one hand over his eyes. {ONE}. Moonlight on mud-brick walls. Medium view.", 'I')
P('J18a', "A man in a brown tunic steps back in terror from the crumbling edge of a deep, black pit, that opens in the ground right before his feet. {ONE}. Dusk. Wide view.")
P('J23a', "A tall figure in a plain, pale robe, seen only from behind, stands at the edge of a dark pit and stretches out one hand down to a man who reaches up from the depth. {TWO}. {NOHALO}. Medium-wide view.", 'I')
P('J24a', "Close view: a strong hand holds the wrist of a thin, dusty hand that comes up out of darkness. {HANDS}: exactly two hands.", 'I')
P('J25a', "A man of about forty, just healed, stands in a clear, shallow stream in the morning and washes his face, amazed and glad, his tunic wet. {ONE}. Green banks. Medium view.", 'I')
P('J29a', "{ELIHU}, and {JOB_A}, seen from the side against a wide evening sky, the young man standing, the old man sitting; both are silent for a moment. {TWO}: two men. Wide view.")
P('J30a', "{JOB_A}, seen from behind, looks to the horizon, where a high, dark storm cloud rises, whose edge begins to shine with a soft light. {ONE}. No sun disc, no rays. Very wide view.", 'I')

NOTES = [
 "Text: selected, whole verses of Job 23 and 25-33 (chapter 24 is left out): 23:1, 3, 8-10; 25:1-4; 26:1, 7-8, 14; 27:1-6; 28:1, 3-4, 6-7, 9-10, 12-15, 20-21, 23-28; 29:1-3, 5, 7-8, 12-13, 15-16; 30:1, 9-10, 19-20, 26, 31; 31:5-6, 13-15, 35, 40 (last sentence); 32:1-9; 33:1, 12-18, 23-25, 29-30.",
 "Left out: 23:2, 4-7, 11-17; 24; 25:5-6; 26:2-6, 9-13; 27:7-23; 28:2, 5, 8, 11, 16-19, 22; 29:4, 6, 9-11, 14, 17-25; 30:2-8, 11-18, 21-25, 27-30; 31:1-4, 7-12, 16-34, 36-39 and the oath of verse 40; 32:10-22; 33:2-11, 19-22, 26-28, 31-33. No verse is cut inside a sentence so that its meaning changes; 33:24 is the end of the sentence that 33:25 completes.",
 "A paintings unit (tier 2): no clips; the camera moves carry the picture.",
 "Speakers: N narrator; J Job; BI Bildad; EH Elihu. Chapter 28 is spoken by Job, because 27:1 to 31:40 stands under his name; some readers take it as an interlude of the narrator. Not decided here, only voiced.",
 "Still ids: A = chapter 23, B 25, C 26, D 27, E 28, F 29, G 30, H 31, I 32, J 33, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "God is only a formless brightness or an empty sky. The 'messenger, one mediator in a thousand' of 33:23 is seen only from behind and is not identified. Sheol and the Pit are a dark opening in the ground.",
 "Job's poverty, sackcloth and ashes: 2:8, 16:15, 30:19. Elihu is young (32:4, 6); his looks are I. Elihu speaks as he understands it; the film does not judge his speech.",
 "26:7 'hangs the earth upon nothing' is painted as the round earth in empty space (I).",
]
for s in author._stills:      # pure landscapes and objects: one take is enough (budget)
    if s['tag'] != 'REF' and ('{EMPTY}' in s['prompt'] or '{NOPEOPLE}' in s['prompt']): s['takes'] = 1
finish(ID, "Where Can Wisdom Be Found?", "Job 23-33, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Job 23-33.", "The imagery is artistic interpretation."],
 "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. The land of Uz at the edge of the eastern desert in the age of the patriarchs, almost four thousand years ago: where people are described they are fully dressed in simple garments of wool or linen; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects.", takes=2)
