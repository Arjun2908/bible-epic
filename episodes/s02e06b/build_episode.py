#!/usr/bin/env python3
"""Builds episodes/s02e06b/episode.json (Job 13-22, selected verses). Run from the repo root. Paintings unit: no clips."""
import sys, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's02e06b'; q = L('s09e01b')
J = next(L(u) for u in ('s02e06c', 's02e06a') if os.path.exists(f'episodes/{u}/episode.json'))      # the one set of sheets for Job is designed in s02e06c
C = {k: J['characters'][k] for k in ['JOB', 'JOB_A', 'ELIPHAZ', 'BILDAD', 'ZOPHAR']}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'EMPTY', 'NOSMILE']}
B.update({k: J['blocks'][k] for k in ['ASHES', 'ASHBG', 'DULL', 'UZ', 'ESTATE', 'WALLBG', 'GRAVE'] if k in J['blocks']})
for k, v in {"ASHES": "a wide, low heap of pale-grey ash outside the house, on the bare, dusty plain", "ASHBG": "Behind there is only the pale-grey ash heap and the empty, dusty plain under a dull sky; no buildings", "DULL": "The light is flat and grey; the sky is dull",
             "UZ": "the wide, dry, golden grassland of the land of Uz at the edge of the eastern desert, with low, bare, brown hills far away", "WALLBG": "Behind there is only one plain, rough wall of pale mud brick from the left edge to the right edge, with nothing hanging on it", "GRAVE": "Every face is grave, the lips closed; nobody smiles"}.items(): B.setdefault(k, v)
B.update({
 "NIGHTASH": "Night on the pale-grey ash heap; only cool moonlight from the left, no lamp, no fire",
 "RICH": "a stout, richly dressed man of about fifty with a smooth, full face, a trimmed dark beard oiled in neat waves, a robe of deep crimson wool with a gold border and heavy gold rings",
 "RHOUSE": "the splendid courtyard of a rich man's house with plastered walls painted plain red, carpets and clay lamps",
})
VO = {"J": "am_onyx -1", "EL": "bm_lewis -2", "BI": "am_fenrir", "ZO": "bm_daniel"}
n = 0
def say(ch, x, y, who):      # selected verses of a speech; the narrator speaks the first verse of the chapters that open with 'Then ... replied'
    global n
    for v in range(x, y + 1):
        t = bsb.verse('JOB', ch, v).replace('“', '').replace('”', '').strip(); n += len(t.split())
        author._beats.append({"id": f"bjob{ch}_{v:02d}", "ref": {"book": 'JOB', "ch": ch, "v": [v, v]}, "segs": [{"sp": 'N' if v == 1 and ch not in (13, 14, 17) else who, "text": t}]})
for a in [(13, 1, 5, 'J'), (13, 13, 18, 'J'), (13, 23, 25, 'J'), (14, 1, 2, 'J'), (14, 7, 10, 'J'), (14, 13, 15, 'J'), (15, 1, 6, 'EL'), (15, 20, 22, 'EL'), (16, 1, 5, 'J'), (16, 15, 21, 'J'), (17, 1, 1, 'J'), (17, 11, 11, 'J'), (17, 15, 15, 'J'),
          (18, 1, 2, 'BI'), (18, 5, 10, 'BI'), (19, 1, 3, 'J'), (19, 7, 10, 'J'), (19, 13, 27, 'J'), (20, 1, 5, 'ZO'), (20, 12, 15, 'ZO'), (21, 1, 3, 'J'), (21, 7, 13, 'J'), (21, 22, 26, 'J'), (21, 34, 34, 'J'), (22, 1, 5, 'EL'), (22, 21, 28, 'EL')]: say(*a)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

# ===== A: chapter 13, Job answers his friends
P('A01a', "{JOB_A}, sits upright on {ASHES}, on the left and speaks, one hand lifted, to three men who sit before him on the ground on the right: {ELIPHAZ}, {BILDAD}, and {ZOPHAR}. {FOUR}: four men. {DULL}. Wide view.")
P('A02a', "Close view of {JOB_A}, his head lifted, his eyes awake and clear, speaking with worn-out strength to someone on the right. {ONE}. {ASHBG}.")
P('A03a', "{JOB_A}, stands up from the ashes with difficulty and lifts his face and both open hands to a heavy, grey sky. {ONE}. {NOHALO}. {ASHBG}. Medium-wide view, from slightly below.")
P('A04a', "Close view of the faces of three men side by side, offended, cold and sure of themselves: {ELIPHAZ}, {BILDAD}, and {ZOPHAR}. {THREE}: three men. {NOSMILE}. {ASHBG}.")
P('A05a', "{JOB_A}, sits in the ashes and holds up one flat, open hand to bid silence; {ZOPHAR}, sitting before him on the right, shuts his mouth, indignant. {TWO}. {ASHBG}. Medium view.")
P('A14a', "Close view: the two worn, empty, open hands of an old man, coming from coarse dark-brown sackcloth sleeves, held out side by side as if they carried his own life. {HANDS}: exactly two hands. {ASHBG}.")
P('A15a', "Close view of {JOB_A}, looking up into a pale break in the dark clouds, his eyes wet, broken and yet full of stubborn hope. {ONE}. {NOHALO}. {ASHBG}.")
P('A15b', "Very wide view: {JOB_A}, tiny and alone, kneels upright on the grey ash heap in the middle of a vast, empty plain under an immense storm sky, in which one single pale gap is open. {ONE}. {NOHALO}. {FORMLESS}.")
P('A18a', "{JOB_A}, stands in the ashes, turned to the front like a man before a judge, his hands at his sides, upright and calm. {ONE}. {NOHALO}. {ASHBG}. Medium view.")
P('A23a', "{NIGHTASH}. {JOB_A}, sits bent forward, his hands pressed to his temples, and searches his memory. {ONE}. Medium view.")
P('A24a', "{EMPTY}. A whole sky closed by dark, heavy, unbroken cloud over a bare plain; not one star, not one ray of light. Very wide view.")
P('A25a', "One single dry, brown leaf is driven by a storm wind over cracked, bare earth, close to the ground. {NOPEOPLE}. Very close view.")

# ===== B: chapter 14, short of days
P('B01a', "Close view: a newborn child, wrapped in plain linen, sleeps in the wrinkled, brown hands of a very old man in a grey wool sleeve. The faces of others are not seen. Soft light from the left.")
P('B02a', "A red anemone in the first light, half of its petals already withered and falling, on a dry hillside; the long shadow of a passing cloud behind. {NOPEOPLE}. Close view.")
P('B07a', "The stump of a great oak that has been cut down, and out of its bark spring fresh, bright green shoots, in clear morning light after rain. {NOPEOPLE}. Close view.")
P('B08a', "An old, grey, dead-looking tree stump with cracked roots in dry, split earth. {NOPEOPLE}. Harsh light. Close view from low down.")
P('B09a', "Rain falls on dark earth, water runs round the roots of an old stump, and from it rise young twigs with wet, green leaves. {NOPEOPLE}. Close view.")
P('B10a', "Evening before the open, dark mouth of a rock tomb: four bearded men in dark mantles carry a body wrapped wholly in white linen on a plain wooden bier into it. No face of the dead is seen. {NOSMILE}. Wide view.")
P('B13a', "{JOB_A}, crouches, small, in a deep, dark, sheltered cleft of rock with his arms round his knees, while above him a storm goes over the land. {ONE}. No tomb. Wide view.")
P('B14a', "{JOB_A}, sits on the ash heap at the end of the night and looks toward the horizon, where the first, narrow, pale strip of dawn stands over the plain, waiting like a watchman. {ONE}. {NOHALO}. No sun disc. Wide view, from behind and the side.")
P('B15a', "Close view of {JOB_A}, his face turned to a soft, warm light from the upper left, outside the picture, listening like one who hears his name called; longing and tenderness in his eyes. {ONE}. {FORMLESS}. {NOHALO}. {ASHBG}.")

# ===== C: chapter 15, Eliphaz
P('C01a', "{ELIPHAZ}, has stood up before {JOB_A}, who sits in the ashes on the left, and looks down at him, his hands folded in his sleeves, stern and cold. No staff. {TWO}. {ASHBG}. Medium-wide view.")
P('C02a', "Close view of {ELIPHAZ}, speaking with raised brows and cool scorn, a hot wind in his white hair. {ONE}. {ASHBG}.")
P('C02b', "{EMPTY}. A burning, yellow-brown desert wind sweeps over bare ridges and carries veils of sand through an empty, colourless sky. Very wide view.")
P('C04a', "{ELIPHAZ}, on the right, points with an outstretched arm down at {JOB_A}, who sits in the ashes on the left and shakes his head slowly. {TWO}. {ASHBG}. Medium view.")
P('C06a', "Close view of the mouth, the beard and the hand of {ELIPHAZ}, one long, bony finger lifted in accusation; his eyes under the white brows are hard. {ONE}. {ASHBG}.")
P('C20a', "{RICH}, tosses sleepless on a rich bed with crimson covers at night, sweat on his forehead, his hand clutching the cloth. {ONE}. One small clay lamp. Medium view.")
P('C21a', "{RICH}, has started up from a table full of silver bowls and food and stares with terror into the dark doorway, his chair fallen behind him. {ONE}. Medium-wide view.")
P('C22a', "{RICH}, seen from behind, stands at the end of a long, dark, narrow passage, in which the last light goes out before him. {ONE}. Wide view.")

# ===== D: chapters 16 and 17, 'miserable comforters'
P('D01a', "{JOB_A}, sits in the ashes and turns his face, tired and bitter, to the three men who sit round him, seen from behind in the foreground: a white-haired man in indigo, a heavy man in mustard yellow and a thin man in olive green. {FOUR}: four men. {DULL}. Wide view.")
P('D02a', "Close view of {JOB_A}, a bitter, weary smile without joy on his closed lips, looking from under his brows at someone on the right. {ONE}. {ASHBG}.")
P('D04a', "The places are changed: {ELIPHAZ}, sits in grey ash with bowed head and torn robe, and over him stands {JOB}, healthy and well dressed, and shakes his head at him. {TWO}. {ASHBG}. Medium view.")
P('D05a', "{JOB}, healthy and well dressed, kneels beside a weeping stranger, a young man in a poor grey cloak, has laid an arm round his shoulders and speaks to him quietly. {TWO}. {WALLBG}. Warm light. Medium view.")
P('D15a', "Close view: the old hands of a man sew a piece of coarse, dark-brown sackcloth with a thick bone needle, ash on the fingers. {HANDS}: exactly two hands.")
P('D16a', "Very close view of the eyes of {JOB_A}, red with weeping, deep, dark shadows round them, tears in the wrinkles. {ONE}. The face fills the whole picture.")
P('D17a', "{JOB_A}, kneels in the ashes, holds up his two empty, open hands and prays with closed eyes. {ONE}. {NOHALO}. {ASHBG}. Medium view.")
P('D18a', "Seen straight from above: {JOB_A}, lies face down on the bare, cracked earth beside the grey ash, his arms spread, one ear to the ground, crying out into it. {ONE}. No blood. Wide view.")
P('D19a', "An immense, clear, deep-blue night sky with countless small, white stars fills three quarters of the picture; below, small, on a dark plain, {JOB_A}, seen from behind, stands and looks up to the highest place, where a soft, pale, formless brightness lies above the stars. {ONE}. {FORMLESS}. {NOHALO}. Very wide view.")
P('D20a', "{BILDAD}, and {ZOPHAR}, put their heads together in the foreground and whisper with mocking mouths; behind them on the right {JOB_A}, sits small in the ashes and weeps, his face lifted to the sky. {THREE}: three men. {ASHBG}. Medium view.")
P('D21a', "Two neighbours, bearded farmers in brown and blue tunics, stand at a low stone wall between their fields; one pleads with open hands and the other listens, a hand on the wall. {TWO}. Evening light. Medium view.")
P('E01a', "An open, dark grave shaft in stony ground at dusk, a heap of earth beside it, a small clay lamp that has just gone out on the edge, a last thread of smoke. {NOPEOPLE}. {NOWRITE}. Close view.")
P('E11a', "A big clay jar lies broken in many pieces on an earthen floor, grain spilled between the shards, in cold morning light. {NOPEOPLE}. {NOWRITE}. Close view.")
P('E15a', "{NIGHTASH}. {JOB_A}, sits with his head on his knees, his arms hanging down, small under a black sky. {ONE}. Wide view.")

# ===== F: chapter 18, Bildad
P('F01a', "{BILDAD}, on the right, has jumped up and speaks angrily with a clenched fist to {JOB_A}, who sits in the ashes on the left and looks at the ground. {TWO}. {ASHBG}. Medium-wide view.")
P('F02a', "Close view of {BILDAD}, his face red with anger, speaking loudly, his thick brows drawn together. {ONE}. {ASHBG}.")
P('F05a', "Very close view of a small clay oil lamp in the dark, whose flame has just gone out; only the wick still glows red, and a thin thread of smoke rises. {NOPEOPLE}.")
P('F06a', "Inside a rich tent at night: {RICH}, seen from behind, gropes with outstretched hands through the darkness past an extinguished lamp. {ONE}. Dim blue light. Medium view.")
P('F07a', "{RICH}, stumbles on a stony path and catches at the air, his crimson robe under his own foot. {ONE}. Dusk. Medium-wide view.")
P('F08a', "Seen from above: a wide, knotted hunter's net lies spread over a pit on a forest path, half hidden under leaves, and a man's foot in a fine sandal is about to step on it. Only the foot and the hem of a crimson robe are seen. Close view.")
P('F09a', "Close view: a rope snare has closed round the heel of a man in a fine sandal, the rope taut to a bent branch; the hem of a crimson robe above. No blood. Close view, from low down.")
P('F10a', "Close view of a rope noose laid in a ring on a dusty path, loose sand and dry leaves strewn over it, the evening shadow of a man falling across it. No person is seen, only the shadow.")

# ===== G: chapter 19, 'I know that my Redeemer lives'
P('G01a', "{JOB_A}, sits in the ashes in the middle, his hands over his ears, while {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, stand round him and all talk down at him at once. {FOUR}: four men. {DULL}. Medium-wide view.")
P('G03a', "Close view of {JOB_A}, tormented, looking up from below at someone who stands over him; the shadow of a man lies across his face. {ONE}. {ASHBG}.")
P('G07a', "{NIGHTASH}. {JOB_A}, cries out with both hands at his mouth over an empty plain; nobody is there. {ONE}. Very wide view.")
P('G08a', "{JOB_A}, seen from behind, stands before a high, dark wall of rough stone that closes his road from edge to edge. {ONE}. Dusk. Wide view.")
P('G09a', "Close view: a plain golden circlet lies on its side in grey ash. {NOPEOPLE}. {NOWRITE}. {DULL}.")
P('G10a', "A great tree has been torn out by the roots and lies on its side in a bare field, the torn roots in the air, dark storm clouds behind. {NOPEOPLE}. Wide view.")
P('G13a', "Four bearded brothers in good travelling cloaks walk away along a road with their backs to us; far behind them, in the foreground on the left, {JOB_A}, stretches out one hand after them. Exactly five men. Wide view.")
P('G15a', "At the gate of a homestead two maidservants with water jars stop and stare at {JOB_A}, as at a stranger, and draw their shawls together. {THREE}. {WALLBG}. {NOSMILE}. Medium view.")
P('G16a', "{JOB_A}, sitting on the ground on the left, calls and beckons with his hand; a young manservant in a brown tunic on the right turns his back on him and goes away. {TWO}. {WALLBG}. Medium-wide view.")
P('G18a', "Five boys of about eight to twelve in short tunics stand at a distance on the edge of the ash heap, laugh and point at {JOB_A}, who sits with bowed head and does not look up. Exactly six people. {DULL}. Wide view.")
P('G19a', "Close view of {JOB_A}, very thin, the cheekbones sharp under the dry skin, his arms wrapped round himself, looking after those he loved. {ONE}. {ASHBG}. No blood.")
P('G21a', "{JOB_A}, on his knees in the ashes on the left, stretches out both hands to {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, who sit on the right and turn their faces away. {FOUR}: four men. {DULL}. Medium-wide view.")
P('G23a', "Close view: an iron stylus in a thin old hand is about to touch a blank, dull-grey sheet of lead on a stone, dark filings beside it. {HANDS}: exactly one hand. {NOWRITE}: the sheet is quite blank.")
P('G24a', "A mason with an iron chisel and a mallet stands before a high, smooth, quite blank rock face in low evening light, seen from behind. {ONE}. {NOWRITE}: the rock is blank. Wide view.")
P('G25a', "Close view of {JOB_A}, as he suddenly lifts his head: his eyes are clear and shining, his whole face is seized by a great certainty. {ONE}. {NOHALO}. Dark clouds behind, with one warm, golden edge.")
P('G25b', "{EMPTY}. Over the dark, wide, dusty earth a great, clear, golden dawn breaks along the whole horizon and drives the night clouds upward. {FORMLESS}. No sun disc, no figure. Very wide view.")
P('G26a', "{JOB_A}, stands upright on the ash heap, his arms a little spread, his face lifted, in a warm, golden light that falls on him from the right. {ONE}. {FORMLESS}. {NOHALO}. Wide view from below.")
P('G27a', "Very close view of the eyes of {JOB_A}, open, wet and full of longing and joy, looking far into the distance past us; warm, golden light on his face. The eyes are quite natural and dark brown, without any glow, glint or shape in them. {ONE}. The face fills the whole picture.")
P('G27b', "Close view: the thin hand of an old man pressed flat on his breast over coarse dark-brown sackcloth, in warm light from the right. {HANDS}: exactly one hand.")

# ===== H: chapter 20, Zophar
P('H01a', "{ZOPHAR}, springs up from the ground, his hand on his breast, too agitated to stay seated; {JOB_A}, on the left sinks back into the shadow. {TWO}. {ASHBG}. Medium view.")
P('H02a', "Close view of {ZOPHAR}, speaking fast and sharply, leaning forward, his narrow eyes burning. {ONE}. {ASHBG}.")
P('H04a', "The ruins of an old palace of mud brick on a bare hill, worn down by wind and sand, a lizard on a fallen threshold. {NOPEOPLE}. {NOWRITE}. Late light. Wide view.")
P('H05a', "{RICH}, stands on the steps of {RHOUSE}, and lifts a golden cup in triumph before a crowd of guests, while behind him the evening light is already going. Wide view.")
P('H12a', "Close view of {RICH}, his eyes half closed with pleasure, his lips pressed together over a sweet morsel, a bowl of honey in his hand. {ONE}. Dark background.")
P('H14a', "{RICH}, has dropped the bowl of honey, which lies broken on the floor, and holds his stomach with both hands, his face pale with fear. {ONE}. Dark background. Medium view.")
P('H15a', "Close view: heaped silver pieces, rings and cups slide out of a torn leather sack over a dark stone floor. {NOPEOPLE}. {NOWRITE}.")

# ===== I: chapter 21, why do the wicked live on?
P('I01a', "{JOB_A}, sits upright in the ashes on the left and speaks calmly and earnestly with one lifted hand; {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, on the right listen unwillingly. {FOUR}: four men. {ASHBG}. Medium-wide view.")
P('I07a', "{RICH}, now old and white-bearded, sits like a prince on a cushioned seat in {RHOUSE}, and servants bow before him. Wide view.")
P('I08a', "{RICH}, now old and white-bearded, holds a laughing grandchild on his knee, his sons and daughters-in-law with many children round him, in {RHOUSE}. Medium-wide view.")
P('I10a', "A strong, dark-brown bull and many cows with healthy calves stand in deep, green grass by a stream in evening light. {NOPEOPLE}. Wide view.")
P('I11a', "A crowd of children in bright tunics skip and run hand in hand down a green slope like a flock of lambs, laughing. Wide view.")
P('I12a', "A feast in {RHOUSE}: a woman beats a round tambourine, a man plays a small lyre and another a wooden flute, and guests in rich colours dance in a ring. Everyone is fully dressed. Medium-wide view.")
P('I13a', "A very old, rich man with a white beard lies asleep for ever in a soft bed, peaceful, his hands folded on a crimson cover, his family round him with bowed heads. Soft lamplight. Medium-wide view.")
P('I22a', "Close view of {JOB_A}, looking up in awe and bewilderment at a wide sky. {ONE}. {NOHALO}. {ASHBG}.")
P('I23a', "A strong, well-fed man of about forty with a brown beard in a fine blue robe leans back at a full table, laughing, a cup in his hand, in the best of health. {ONE}. Warm light. Medium view.")
P('I25a', "A poor, thin man of about forty with a brown beard in rags sits alone at the foot of a wall in the cold, an empty bowl beside him, his face bitter. {ONE}. Grey light. Medium view.")
P('I26a', "Two equal, plain graves of heaped earth and stones lie side by side in one wide, dusty field in the last light; dry grass moves over them. {NOPEOPLE}. {NOWRITE}, no crosses, no headstones. Wide view.")
P('I34a', "{JOB_A}, has turned his back to {ELIPHAZ}, {BILDAD}, and {ZOPHAR}, who sit in silence behind him, and looks past us into the distance. {FOUR}: four men. {ASHBG}. Medium view.")

# ===== K: chapter 22, Eliphaz a third time
P('K01a', "Evening. {ELIPHAZ}, sits down close to {JOB_A}, on a stone at the edge of the ashes and speaks to him with cold patience, his staff across his knees. {TWO}. {ASHBG}. Medium view.")
P('K03a', "Close view of {ELIPHAZ}, his head tilted, speaking with a thin, doubtful look. {ONE}. {ASHBG}. Low evening light.")
P('K05a', "{ELIPHAZ}, has stood up and stretches out his arm in accusation over {JOB_A}, whose shadow and his own lie long on the ash; {JOB_A}, looks up at him, stunned. {TWO}. Low red evening light. Wide view.")
P('K21a', "A bearded man in a plain brown cloak kneels at a spring in clear morning light and folds his hands, a deep peace on his face. {ONE}. {NOHALO}. Medium view.")
P('K23a', "A man of about forty in a brown cloak comes home along a road at evening to a low, warm-lit tent, whose door stands open. {ONE}. {UZ}. Wide view.")
P('K24a', "Close view: a man's hand lets small nuggets of raw gold fall among the wet, round stones of a brook. {HANDS}: exactly one hand. Clear water, golden light.")
P('K26a', "A bearded man in a plain brown cloak stands on a hill, his face and both open hands lifted to a wide, bright morning sky, full of joy. {ONE}. {NOHALO}. {FORMLESS}. Medium-wide view.")
P('K28a', "A straight, stony path leads through a dark valley, and along it from the foreground to the far end lies clear, warm morning light. {NOPEOPLE}. Wide view.")
P('K28b', "Nightfall. {JOB_A}, sits alone in the ashes and keeps silent; far behind him three men sit with their backs to him round a small, low fire. {FOUR}: four men. {NOHALO}. Wide view.", 'I')

NOTES = [
 "Text: selected verses of Job 13-22, whole and connected passages, one beat per verse, cut from the BSB by program: 13:1-5, 13:13-18, 13:23-25, 14:1-2, 14:7-10, 14:13-15, 15:1-6, 15:20-22, 16:1-5, 16:15-21, 17:1, 17:11, 17:15, 18:1-2, 18:5-10, 19:1-3, 19:7-10, 19:13-27, 20:1-5, 20:12-15, 21:1-3, 21:7-13, 21:22-26, 21:34, 22:1-5, 22:21-28. All other verses of the ten chapters are left out.",
 "Speakers: N narrator (the verses 'Then ... replied'); J Job; EL Eliphaz; BI Bildad; ZO Zophar. The quotation marks round whole speeches are left out in the captions' source cut; every word is the BSB's.",
 "The friends speak for themselves: the LORD later says that they have not spoken the truth about Him (42:7), and their charges against Job (22:5) are contradicted by 1:8. The pictures of 'the wicked man' in chapters 15, 18 and 20 show their picture of him, never Job.",
 "Still ids: A = chapter 13, B = 14, C = 15, D = 16, E = 17, F = 18, G = 19, H = 20, I = 21, K = 22, then verse and letter. Paintings unit: no clips; the camera moves. Tags: T from the text, I inferred, D dramatized. Pictures without Job or the friends paint an image of the poem, not an event.",
 "Sheets JOB, JOB_A, ELIPHAZ, BILDAD and ZOPHAR are those of s02e06c. God is never a figure: only light or a closed sky. 19:25 'my Redeemer' is spoken as written and painted as Job's face and a dawn, so no reading is forced on it. 14:13 Sheol is painted as a sheltering cleft, 17:15 as night. No wounds are shown bleeding (16:18, 19:20).",
 "Placement of Job in the patriarchal age is a logged decision; the text gives no date.",
]
finish(ID, "My Redeemer Lives", "Job 13-22", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Job 13 to 22.", "The imagery is artistic interpretation."], J['style'], takes=2)
