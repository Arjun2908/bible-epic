#!/usr/bin/env python3
"""Builds episodes/s03e02e/episode.json (Exodus 18). Run from the repo root."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
L = lambda u: json.load(open(f'episodes/{u}/episode.json'))
a1, b1, b2 = L('s03e01a'), L('s03e01b'), L('s03e02b')
P = 'episodes/s03e02e/episode.json'
old = json.load(open(P)) if os.path.exists(P) else {}

C = {'MOSES': b1['characters']['MOSES'], 'JETHRO': b1['characters']['JETHRO'], 'ZIPPORAH_M': b1['characters']['ZIPPORAH_M'],
     'AARON': b2['characters']['AARON'], 'MOSES_E': a1['characters']['MOSES_E']}
B = {k: b1['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREEP', 'NOHALO', 'HEBREWS', 'SLAVES', 'MIDIAN', 'MIDCAMP', 'HOREB', 'MOUNTBG', 'STAFF', 'ELDERS', 'OPENBG', 'BOY1', 'BOY2', 'DONKEY', 'IMAGINED', 'NOWRITE', 'NOBLOOD']}
B.update({k: b2['blocks'][k] for k in ['HOST', 'WILD', 'WALLS', 'SEABED', 'PILLARC', 'NOROME', 'NODEAD']})
B.update({
 'HCAMP': "a great camp of the Israelites on a stony desert plain: hundreds of small, low shelters of plain cream and brown cloth on short poles, with people, sheep and goats among them",
 'CAMPBG': "Behind there are only low cream and brown cloth shelters, far off and out of focus, and the bare red-brown mountain: no walls, no buildings",
 'ROCKBG': "Behind there are only bare desert ground, the red-brown mountain far off and the sky, out of focus: no tents, no walls, no buildings, no animals",
 'MTENT': "a wide tent of thick black goat-hair cloth hanging in soft folds from its wooden poles, one side open, with a striped rug on the sand",
 'TENTIN': "inside a wide tent of black goat-hair cloth on wooden poles, one side open to the daylight, with a striped rug on the sand and two plain clay cups; no lamps hanging, no furniture, no animals",
 'TENTBG': "Behind there is only dark, black goat-hair tent cloth, out of focus: no lamps, no furniture, no animals",
 'MEMORY': "Painted as a memory, in soft, muted light with the edges of the picture fading into haze",
 'SEAT': "a low, flat, rough natural boulder that serves him as a seat",
 'CROWD': "a dense crowd of Israelites on their feet, men with warm olive-brown skin, curly dark hair and full dark beards in knee-length wool tunics of cream, brown and grey, and women in ankle-length dresses of dull red, brown and grey-blue with plain linen head scarves, their hands empty",
 'ONLYM': "Moses is the only man with a grey mantle striped with crimson",
 'ONLYJ': "Jethro is the only man with an ochre-yellow head cloth",
 'CAPABLE': "capable men of Israel, strong, sober men of about forty-five to sixty with warm olive-brown skin, calm, honest, weathered faces, short curly dark hair with grey in it and full, trimmed dark beards touched with grey, in ankle-length robes of plain brown, grey and cream wool with wide dark-blue cloth belts, bareheaded, their hands empty",
 'LEADER': "one of the chosen leaders, a strong, sober man of about fifty with warm olive-brown skin, a calm, honest, weathered face, short curly dark hair with grey in it and a full, trimmed dark beard touched with grey, in an ankle-length robe of plain brown wool with a wide dark-blue cloth belt, bareheaded",
 'TWOMEN': "two Israelite men of about thirty-five with warm olive-brown skin and dark beards, one stocky in a knee-length brown wool tunic, the other thin in a knee-length cream wool tunic",
 'ALTAR': "a low, square altar of rough, unhewn field stones, waist high, with a stack of split wood burning on it in a clear, steady golden fire",
 'FORMLESS': "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 'HANDSM': "an old man's sinewy brown hands coming from long sleeves of undyed tan wool, with a fold of charcoal-grey mantle edged with crimson behind them",
 'HANDSJ': "a very old man's wrinkled, deep-brown hands coming from wide sleeves of cream wool with narrow brown stripes",
 'BREAD': "round, flat, brown loaves of bread",
})

T = " Keep the oil-painting look and the same faces. No new people or objects appear."
ST = " Camera holds perfectly steady: no zoom, no push-in, no pull-back."
stills, clips = [], []
def S(i, v, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "verses": '18:' + v, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})
MA = " His grey mantle hangs still against his body; it does not blow, lift, spread or open like a cape."
LIPS = " The speaker's lips barely part: the mouth never opens wide and no teeth show."
SHUT = " All mouths stay closed."
AIR = " The air stays clear: no dust, no smoke, no mist."
SAME = " Everything else stays exactly as it is painted."
LIGHT = " The light stays exactly as it is painted: no sun disc, no rays, no beams, and no shape forms in it."
EYES = " The eyes stay natural dark brown and do not glow."

# ---- 18:1-4 news in Midian
S('R01a', '1', 'I', ['JETHRO'], "In front of a black goat-hair tent in {MIDCAMP}: {JETHRO}, sits on a striped rug on the left and leans forward, listening closely to a dusty Midianite traveller of about forty with deep brown skin, a short black beard, a grey cloth head wrap and a brown wool robe, who sits facing him on the right and tells news with one open hand held out toward the desert. {TWO}: two men. {ONLYJ}. Medium view.",
  "The traveller tells his news quietly and moves his open hand a little; the old man sits still and listens, his mouth closed." + LIPS + SAME)
S('R01b', '1', 'T', [], "Seen from behind and from a height, {HOST}, streams away from the green fields and palm trees of the Nile valley into {WILD}, and far ahead of them stands {PILLARC}. Only one pillar. No pyramids, no temples, no palace. Very wide view in clear morning light.",
  "The far crowd walks slowly on in the direction it already faces and stays small. The pillar of cloud stands still." + AIR + SAME)
S('R01c', '1', 'I', ['JETHRO'], "Close view, head and shoulders, of {JETHRO}, out of doors in evening light, his eyes wide and shining with wonder at what he has heard, his lips closed. {ONE}. {NOHALO}. {ROCKBG}.",
  "He breathes in slowly, his brow lifts a little, and he gazes past us in wonder. His mouth stays closed." + EYES + SAME)
S('R02a', '2', 'I', ['MOSES', 'ZIPPORAH_M'], "A parting on open desert gravel at dawn: on the left {MOSES}, stands with empty hands and looks at his wife; on the right {ZIPPORAH_M}, stands beside {DONKEY}, on whose back sit {BOY1}, and in front of him {BOY2}. Exactly four people: one old man, one woman and two boys, and exactly one donkey. {MEMORY}. {OPENBG}. Medium view.",
  "The old man and the woman look at each other and breathe slowly; the boys sit still on the donkey, which flicks an ear." + SHUT + MA + SAME)
S('R02b', '2', 'T', ['JETHRO', 'ZIPPORAH_M'], "In front of a black goat-hair tent in {MIDCAMP}: {JETHRO}, on the left, stands with both arms held out in welcome to his daughter, {ZIPPORAH_M}, who comes to him from the right, holding by the hand {BOY1}. Beside her stands {BOY2}. Exactly four people. Warm light. Medium view.",
  "The old man holds out his arms and nods in welcome; the woman takes one small step toward him; the boys stand beside her." + SHUT + SAME)
S('R03a', '3', 'T', ['ZIPPORAH_M'], "In the shade of a black goat-hair tent: {ZIPPORAH_M}, sits on a striped rug between her two sons, one arm round each: on her left {BOY1}, on her right {BOY2}. All three look toward us calmly. Exactly one woman and two boys. Medium view.",
  "The mother holds her two sons close and breathes calmly; the smaller boy leans his head against her arm." + SHUT + SAME)
S('R03b', '3', 'T', [], "Close view, head and shoulders, of {BOY1}, standing out of doors in clear morning light, with a serious, open face, looking into the distance. {ONE}: one boy. {NOHALO}. {ROCKBG}.",
  "The boy looks into the distance, blinks and breathes; a curl of his hair stirs." + SHUT + EYES + SAME)
S('R03c', '3', 'I', ['MOSES_E'], "In {MIDIAN}, at sunset: {MOSES_E}, seen from behind, small, stands alone on a rise and looks out over endless bare mountains and desert, a foreigner in a foreign land. He has a plain brown wool cloak round his shoulders. {ONE}. {MEMORY}. {OPENBG}. Very wide view.",
  "He stands quite still and looks out; only the edge of his tunic stirs a little. He never turns round." + AIR + LIGHT)
S('R04a', '4', 'T', [], "Close view, head and shoulders, of {BOY2}, sitting on a striped rug in the shade of black tent cloth, looking up at someone outside the picture with bright, trusting eyes. {ONE}: one little boy. {NOHALO}. {TENTBG}.",
  "The little boy looks up, blinks and breathes softly." + SHUT + EYES + SAME)
S('R04b', '4', 'I', ['MOSES_E'], "Night at the edge of the desert: {MOSES_E}, hurries away from us over the sand toward dark bare mountains, looking back over his shoulder; far behind him on the horizon, very small, a few torches burn on the dark strip of palm trees by the river. {ONE}: no pursuers can be seen. {MEMORY}. No pyramids, no buildings. Wide view.",
  "He looks back over his shoulder and breathes hard, standing in the same place. The far torches stay tiny and few." + SHUT + AIR + SAME)
S('R04c', '4', 'I', ['MOSES'], "In {MIDIAN}, at first light: {MOSES}, kneels on the gravel and lifts up in both hands toward the open sky a newborn baby wrapped tightly in plain undyed cream wool cloth so that only the small face shows. His face is full of thanks. Exactly one old man and one baby. {MEMORY}. {OPENBG}. Medium view.",
  "He holds the wrapped baby quite still and looks up; only his breath moves his shoulders. The baby stays wrapped and the same size." + SHUT + MA + LIGHT)
# ---- 18:5-7 the journey and the meeting
S('R05a', '5', 'T', ['JETHRO', 'ZIPPORAH_M'], "Across a dry, stony desert: {JETHRO}, walks in front, leaning on a plain straight wooden staff, and leads by its rope {DONKEY}, on which rides {ZIPPORAH_M}, with {BOY2}, in her lap; beside the donkey walks {BOY1}. Exactly four people and one donkey. {OPENBG}. Side view, wide.",
  "They walk slowly forward in the direction they already face. Exactly four people and one donkey from beginning to end." + SHUT + AIR + SAME)
S('R05b', '5', 'T', [], "A very wide view from a height in golden late light: {HOREB}, and spread out at its foot {HCAMP}. In front of the camp stands {PILLARC}. Only one pillar.",
  "Almost nothing moves: the tiny people among the shelters move a little. The mountain, the pillar of cloud and the sky stay exactly as they are painted." + AIR + LIGHT)
S('R06a', '6', 'I', ['MOSES'], "At the edge of {HCAMP}: a lean young Midianite messenger with deep brown skin, a short black beard, a grey cloth head wrap and a knee-length brown wool tunic stands on the right with empty hands, breathless, and speaks to {MOSES}, who stands on the left and listens with growing joy. {TWO}. {ONLYM}. {CAMPBG}. Medium view.",
  "The young man speaks quietly with one open hand held toward the desert; the old man listens, and his face softens with joy, his mouth closed." + LIPS + MA + SAME)
S('R06b', '6', 'T', ['JETHRO', 'ZIPPORAH_M'], "On the open desert gravel, in a small group facing us: from left to right stand {ZIPPORAH_M}, with {BOY2}, in her arms, then {JETHRO}, in the middle, speaking earnestly toward us with one hand on his chest, then {BOY1}. Exactly four people. {ROCKBG}. Medium view.",
  "The old man in the middle speaks a few quiet words, his hand on his chest; the woman and the boys stand still, mouths closed." + LIPS + SAME)
S('R07a', '7', 'T', ['MOSES'], "At the edge of the camp: {MOSES}, hurries out of {HCAMP}, toward us over open gravel, with empty hands, his face bright with joy. The people of the camp stay far behind him, small and out of focus. {ONLYM}. Medium-wide view.",
  "He walks toward us with quick short steps and stays fully in the picture from head to feet, at almost the same distance." + SHUT + MA + AIR)
S('R07b', '7', 'T', ['MOSES', 'JETHRO'], "On open desert gravel, seen from the side: on the left {MOSES}, bows down very low from the waist, his back level with the ground and his face toward the earth, before {JETHRO}, who stands upright on the right and stretches out both hands to raise him. It is Moses, with the iron-grey hair and grey mantle, who bows; Jethro, with the yellow head cloth, stands straight. {TWO}. {ROCKBG}. Medium-wide view.",
  "The man in the grey mantle stays bowed low; the old man with the yellow head cloth stands upright and lays his hands on the bowed man's shoulders." + SHUT + MA + SAME)
S('R07c', '7', 'T', ['MOSES', 'JETHRO'], "Close view from the side of two old men greeting each other: {MOSES}, on the left, holds {JETHRO}, on the right, by the shoulders and kisses him on the cheek, both with closed eyes, full of affection, like a son with his father. {TWO}. {ROCKBG}.",
  "The two old men stay cheek to cheek in their greeting, eyes closed, and breathe quietly; hands rest on shoulders." + SHUT + MA + SAME)
S('R07d', '7', 'I', ['MOSES', 'JETHRO'], "Seen from behind, {MOSES}, on the left, with his arm round the shoulders of {JETHRO}, on the right, walks with him into {MTENT}. {TWO}, both with their backs to us. {CAMPBG}. Medium-wide view.",
  "The two men take a slow step toward the open tent, their backs to us; nobody turns round. The tent stays as it is painted." + MA + SAME)
S('R07e', '7', 'I', ['ZIPPORAH_M', 'MOSES'], "At the edge of the camp: {MOSES}, kneels on one knee on the left, with his arms round {BOY1}, and {BOY2}, his two sons; behind the boys on the right stands their mother, {ZIPPORAH_M}, and looks down at them with a quiet, warm face. Exactly one old man, one woman and two boys. {CAMPBG}. Medium view.",
  "The father holds his two sons close and bows his head to theirs; the mother stands still and looks at them." + SHUT + MA + SAME)
# ---- 18:8-11
S('R08a', '8', 'T', ['MOSES', 'JETHRO'], "Scene {TENTIN}: {MOSES}, sits cross-legged on the left and tells his story with both hands lifted before him; {JETHRO}, sits cross-legged on the right, facing him, leaning forward and listening. {TWO}. Medium view.",
  "The man in the grey mantle tells his story quietly, moving his hands a little; the old man with the yellow head cloth sits still and listens, his mouth closed." + LIPS + MA + SAME)
S('R08b', '8', 'T', [], "A great hailstorm over Egypt: huge white hailstones pound flattened green barley fields and splintered palm trees under a black sky split by one fork of lightning. {EMPTY}. No buildings, no pyramids, no animals. {MEMORY}. Wide view.",
  "White hailstones fall fast and straight down over the fields; the broken palm trees shake a little. The sky stays dark as painted. No water rises and no new lightning is drawn.")
S('R08c', '8', 'T', [], "Under a white, burning sky, a long line of tired, thirsty Israelites plods toward the right through deep sand: {HEBREWS}. In front a father holds up an empty, limp leather water bag, and a mother leads a child by the hand. {MEMORY}. {OPENBG}. {NODEAD}. Medium-wide view from the side.",
  "The tired people walk slowly on in the direction they already face. The empty water bag hangs limp and nothing drips from it. The same number of people from beginning to end." + SHUT + AIR)
S('R08d', '8', 'T', [], "Seen from behind, {HOST}, walks away from us between {WALLS}, over {SEABED}, toward a pale morning light at the far end. {MEMORY}. {FORMLESS}. Very wide view.",
  "The people walk slowly away from us; nobody turns round. The two walls of water stand still like glass: no waves, no foam, no spray." + LIGHT)
S('R09a', '9', 'T', ['JETHRO'], "Close view, head and shoulders, of {JETHRO}, sitting inside the tent, his whole wrinkled face alight with joy, eyes narrowed with gladness, lips closed in a wide warm smile. {ONE}. {NOHALO}. {TENTBG}.",
  "His face is full of gladness; he nods slowly twice. His lips stay closed and no teeth show." + EYES + SAME)
S('R09b', '9', 'T', ['JETHRO', 'MOSES'], "Scene {TENTIN}: {JETHRO}, on the right, clasps both hands of {MOSES}, on the left, in his own and laughs softly for joy; the two old men sit facing each other on the rug, knee to knee. {TWO}. Medium-close view.",
  "The two old men hold hands and nod to each other with joy. Their hands stay clasped from start to finish. Lips stay closed, no teeth." + MA + SAME)
S('R10a', '10', 'T', ['JETHRO', 'MOSES'], "In front of {MTENT}, in clear daylight: {JETHRO}, stands on the right with both hands raised and open toward the sky, his face lifted, praising God aloud; {MOSES}, stands a step behind him on the left with bowed head and folded hands. {TWO}. {NOHALO}. {CAMPBG}. Medium-wide view.",
  "The old man with the yellow head cloth speaks upward quietly, his open hands raised and empty; the man in the grey mantle stands with bowed head." + LIPS + MA + LIGHT)
S('R10b', '10', 'T', [], "An Israelite family walks free out of an abandoned brickyard at daybreak: a father, a mother, a grandmother and a boy, {HEBREWS}, seen from the side, walking to the right with bundles on their backs, their faces lifted. Behind them lie empty wooden brick moulds and long rows of tan mud bricks, and no overseers. Exactly four people. {MEMORY}. {NOWRITE}. Medium-wide view.",
  "The four people walk slowly to the right in the direction they already face, close together, and stay in the picture. Exactly four people from beginning to end." + SHUT + AIR)
S('R11a', '11', 'T', ['JETHRO'], "Close view, head and shoulders, of {JETHRO}, out of doors, looking straight ahead with calm, deep certainty, one hand laid flat on his chest. {ONE}. {NOHALO}. {ROCKBG}.",
  "He speaks slowly and with certainty, his hand resting still on his chest." + LIPS + EYES + SAME)
S('R11b', '11', 'I', [], "Three old, worn, shapeless standing figures of rough stone, idols with no clear faces, stand small and half sunk in the sand under an immense, bright, towering sky of clouds that fills almost the whole picture. {EMPTY}. {NOWRITE}. {IMAGINED}. {FORMLESS}. Very wide view.",
  "Almost nothing moves: the vast clouds drift very slowly. The three stones stay exactly as they are painted and never move." + LIGHT)
S('R11c', '11', 'T', [], "In a brickyard in Egypt: two Egyptian overseers, clean-shaven men with reddish-brown skin and short black hair, in white linen tunics with short sleeves, stand tall with folded arms and scornful faces over {SLAVES}, who bend under heavy loads of mud bricks on their backs. The overseers' hands are empty. {MEMORY}. {NOBLOOD}. {NOWRITE}. No pyramids, no temples. Medium view.",
  "The overseers stand still with folded arms; the bent workmen shuffle one slow step on under their loads. No bricks fall. Nobody strikes anyone." + SHUT + AIR + SAME)
# ---- 18:12
S('R12a', '12', 'T', ['JETHRO'], "On open ground before {HOREB}: {JETHRO}, stands on the left with his open hands raised beside {ALTAR}. {ONE}: the old man is alone beside the altar. No animal is to be seen. {NOBLOOD}. {NOHALO}. Wide view in late afternoon light.",
  "The old man stands still with raised open hands; the fire on the altar burns quietly and stays the same size. No sparks fly and no white smoke billows." + SHUT + LIGHT)
S('R12c', '12', 'T', ['AARON'], "Between the shelters of the camp: {AARON}, walks in front toward us, and behind him come {ELDERS}, about ten of them, each carrying nothing. {ONLYA}. {CAMPBG}. Medium-wide view in evening light.",
  "The white-haired man in front and the elders behind him walk slowly toward us and stay at almost the same distance, fully in the picture." + SHUT + AIR + SAME)
S('R12d', '12', 'T', ['JETHRO', 'MOSES', 'AARON'], "A shared meal at evening on open ground: in a wide half circle on striped rugs sit, from left to right, {AARON}, then {JETHRO}, in the middle, then {MOSES}, and on both sides of them {ELDERS}, with {BREAD} and plain clay bowls on the rug before them. A soft, warm golden light lies over them all from above. {FORMLESS}. {NOHALO}. {CAMPBG}. Wide view.",
  "The men sit and share the bread calmly; one or two hands move slowly toward the loaves. Nobody stands up." + SHUT + MA + LIGHT)
S('R12e', '12', 'T', [], "Close view: {HANDSJ}, on the left and {HANDSM}, on the right, hold the two halves of one round, flat, brown loaf of bread that has just been broken, above a striped rug. {HANDS}. Exactly four hands.",
  "The hands hold the two halves of the loaf almost still and move them very slowly a little apart. The bread stays bread. Exactly four hands.")
# ---- 18:13-16
S('R13a', '13', 'T', ['MOSES'], "Early morning on the open plain before {HOREB}: {MOSES}, sits down on {SEAT}, while from the camp behind a long stream of people already comes toward him: {HEBREWS}. {ONLYM}. Wide view in cool first light.",
  "The old man sits on the boulder with his hands on his knees; the people behind come slowly nearer and stay small." + SHUT + MA + AIR + LIGHT)
S('R13b', '13', 'T', ['MOSES'], "Under a high, hot midday sky: {MOSES}, sits on {SEAT}, in the middle of the picture, and on every side of him stands {CROWD}. Only Moses sits; everyone else stands. {ONLYM}. {NOWRITE}. Wide view from slightly above.",
  "The seated old man listens with his head inclined; the crowd stands and waits, a few heads turning a little. Only he sits." + SHUT + MA + AIR + SAME)
S('R13c', '13', 'T', ['MOSES'], "At dusk, under a deep red evening sky: {MOSES}, still sits on {SEAT}, bent with tiredness, and {CROWD}, still stands around him, long shadows on the ground. Only Moses sits. {ONLYM}. Medium-wide view.",
  "The tired old man on the boulder breathes heavily and lifts his head a little; the crowd stands and waits. The evening light does not change." + SHUT + MA + SAME)
S('R14a', '14', 'T', ['JETHRO', 'MOSES'], "Close to the viewer on the right stands {JETHRO}, leaning on a plain straight wooden staff, and watches with a troubled frown. Far behind him on the left, small and a little out of focus, {MOSES}, sits on a boulder, bareheaded, and around him stands a dense crowd of Israelites with dark hair and linen head scarves. {ONLYJ}: no one in the far group wears anything yellow. {ONLYM}. No tents and no buildings. Medium view.",
  "The old man leans on his staff, watches, and slowly shakes his head once. The far crowd stays small and still." + SHUT + SAME)
S('R14b', '14', 'T', ['JETHRO', 'MOSES'], "In front of {MTENT}, at evening: {JETHRO}, stands on the right and questions {MOSES}, with one open hand held out; Moses sits on the left on {SEAT}, and looks up at him, worn out. {TWO}. {CAMPBG}. Medium view.",
  "The old man with the yellow head cloth asks his question quietly, his open hand held out and empty; the seated man looks up at him and listens, his mouth closed." + LIPS + MA + SAME)
S('R14c', '14', 'T', [], "Seen from high above, straight down: one single man in a charcoal-grey mantle sits alone on a boulder in a small empty circle of sand, and all round him stands a vast crowd of hundreds of people in simple wool clothes of cream, brown, grey and dull red, pressing close from every side. Only bare ground and people: no tents, no sky.",
  "The seated man in the middle sits quite still; in the great crowd round him only a few people shift a little. The circle stays the same size." + AIR + SAME)
S('R15a', '15', 'T', ['MOSES'], "Close view, head and shoulders, of {MOSES}, at evening, tired but earnest, explaining. {ONE}. {NOHALO}. {ROCKBG}.",
  "He speaks a few quiet, earnest words and lifts his brows a little." + LIPS + EYES + MA + SAME)
S('R15b', '15', 'T', ['MOSES'], "On the open plain: {MOSES}, sits on the left on {SEAT}, and leans forward to an old Israelite woman with a deeply lined face, in a grey-blue wool dress and a cream linen head scarf, who stands before him on the right with clasped hands and asks him something. {TWO}. {ROCKBG}. Medium view.",
  "The old woman speaks quietly with clasped hands; the seated old man listens and nods once, his mouth closed." + LIPS + MA + SAME)
S('R16a', '16', 'T', [], "A dispute on the open plain: {TWOMEN}, stand face to face with angry looks, and between them stands one brown goat on a rope that both men hold. Exactly two men and one goat. {ROCKBG}. Medium view.",
  "The two men glare at each other and each keeps his grip on the rope; the goat stands still between them." + SHUT + SAME)
S('R16b', '16', 'T', ['MOSES'], "On the open plain: in the middle {MOSES}, sits on {SEAT}, and holds out both open hands, one toward each of {TWOMEN}: the stocky man stands on his left and the thin man on his right, and both look at him. {THREEP}: three men. {ROCKBG}. Medium view.",
  "The seated old man speaks calmly and looks from one man to the other; the two men stand still and listen, mouths closed." + LIPS + MA + SAME)
S('R16c', '16', 'T', ['MOSES'], "Seen over the shoulders and heads of listening people: {MOSES}, stands on a low rock, one hand raised, and teaches; {HEBREWS}, sit on the ground before him and listen with lifted faces. {ONLYM}. {NOWRITE}. {ROCKBG}. Medium-wide view.",
  "The old man on the rock speaks quietly with one hand raised; the people sit still and listen, their backs to us." + LIPS + MA + SAME)
# ---- 18:17-23 the advice
S('R17a', '17', 'T', ['JETHRO', 'MOSES'], "In front of {MTENT}, by soft evening light: {JETHRO}, on the right, and {MOSES}, on the left, sit facing each other on a striped rug; Jethro lifts one flat hand, like someone who says stop, with a kind, grave face. {TWO}. Medium view.",
  "The old man with the yellow head cloth speaks gravely, his hand lifted, and shakes his head once; the other listens, his mouth closed." + LIPS + MA + SAME)
S('R18a', '18', 'T', ['MOSES'], "Close view of {MOSES}, sitting bent forward at dusk, his forehead resting in one hand, his eyes closed, worn out. {ONE}. {NOHALO}. {ROCKBG}.",
  "He sits bent with his forehead in his hand and breathes slowly and heavily. His hand stays where it is." + SHUT + MA + SAME)
S('R18b', '18', 'T', [], "Late in the day on the open plain: a long line of worn-out Israelites still waits: {HEBREWS}. An old man leans on a stick, a young mother with a baby asleep in a cloth on her shoulder sits on the ground, a man wipes his brow. Seven people, no more. {ROCKBG}. Medium-wide view.",
  "The tired people wait: one shifts his weight, one lowers her head. The baby sleeps. The same people from beginning to end." + SHUT + AIR + SAME)
S('R18c', '18', 'T', ['JETHRO', 'MOSES'], "Close view of two old men side by side at evening: {JETHRO}, on the right, lays his hand on the shoulder of {MOSES}, on the left, and speaks to him earnestly; Moses looks down, listening. {TWO}. {NOHALO}. {TENTBG}.",
  "The old man with the yellow head cloth speaks quietly, his hand resting still on the other's shoulder; the grey-haired man listens with lowered eyes, his mouth closed." + LIPS + MA + SAME)
S('R19a', '19', 'I', ['JETHRO', 'MOSES'], "At dusk, on open gravel before {HOREB}: {JETHRO}, on the right, leaning on a plain straight wooden staff, and {MOSES}, on the left, with empty hands, walk slowly side by side toward us, deep in talk. {TWO}. {ONLYM}. {OPENBG}. Medium-wide view.",
  "The two old men walk slowly side by side, staying at the same distance and the same size; the one with the yellow head cloth speaks quietly." + LIPS + MA + AIR + SAME)
S('R19b', '19', 'T', ['MOSES'], "High on the bare red-brown rock of the mountain: {MOSES}, seen from the side, kneels alone with lifted, open hands before a great soft golden-white light that fills the sky above him; far below on the plain lies the camp, tiny. {ONE}. {FORMLESS}. {NOHALO}. {IMAGINED}. Wide view.",
  "He kneels quite still with lifted open hands and breathes slowly." + SHUT + MA + LIGHT)
S('R20a', '20', 'T', ['MOSES'], "On the open plain in clear morning light: {MOSES}, stands on a low rock on the left and teaches, one open hand held out; before him on the ground sit families of Israelites, fathers, mothers and children, looking up at him: {HEBREWS}. {ONLYM}. {IMAGINED}. {NOWRITE}. {ROCKBG}. Wide view from the side.",
  "The old man speaks calmly with his open hand held out; the families sit and listen." + LIPS + MA + SAME)
S('R20b', '20', 'I', [], "The way to live: on a desert track a strong young Israelite man in a brown wool tunic gives his arm to a bent old man in a grey wool robe and carries the old man's bundle on his own shoulder; they walk side by side toward the right. {TWO}. {IMAGINED}. {OPENBG}. Medium-wide view from the side.",
  "The young man and the old man walk slowly side by side to the right, arm in arm, and stay in the picture." + SHUT + AIR + SAME)
S('R21a', '21', 'T', [], "A row of {CAPABLE}. Exactly five men stand side by side facing us, chest up, looking ahead with steady eyes. {NOHALO}. {ROCKBG}.",
  "The five men stand still and look ahead with steady eyes, breathing calmly. Exactly five men from beginning to end." + SHUT + EYES + SAME)
S('R21b', '21', 'T', [], "Medium-close view: {LEADER}, on the right, holds up his flat, empty hand and turns away from a small open cloth with rough lumps of silver on it that a richly dressed man in a dark-red robe on the left offers him on his palm. The man on the right refuses the silver. {TWO}. {NOWRITE}. No coins. {ROCKBG}.",
  "The man on the right keeps his flat hand raised in refusal and slowly shakes his head; the man on the left holds out the silver and it stays in his hand, the same few lumps." + SHUT + SAME)
S('R21c', '21', 'T', [], "Seen from a height, a vast plain covered with the people of Israel, gathered in many separate, orderly groups with bare paths of sand between them: a few very large groups near us and smaller and smaller groups beyond, with one man standing alone in front of each group. {IMAGINED}. No tents, no buildings, no flags, no weapons. Very wide view.",
  "The far groups stand quietly in their places; only a few tiny people shift a little. The paths between the groups stay empty." + AIR + SAME)
S('R21d', '21', 'T', [], "At evening beside a small campfire: {LEADER}, sits on a stone and talks with a small ring of Israelites, men and women, who sit on the ground around the fire: {HEBREWS}. About ten people in all. {CAMPBG}. {IMAGINED}. Medium-wide view.",
  "The man on the stone speaks quietly; the others sit still and listen. The small fire stays the same size: no sparks, no smoke." + LIPS + SAME)
S('R22a', '22', 'T', [], "In the shade of a cloth shelter in the camp: {LEADER}, sits on a low stone in the middle and listens to {TWOMEN}, who stand on either side of him. {THREEP}: three men. {IMAGINED}. {CAMPBG}. Medium view.",
  "The seated man listens and turns his head from one man to the other; the two men stand still." + SHUT + SAME)
S('R22b', '22', 'T', ['MOSES'], "In front of {MTENT}: {LEADER}, stands on the right with empty hands and brings a question to {MOSES}, who sits at ease on the left on {SEAT}, and gives him his full attention. {TWO}. {ONLYM}. {IMAGINED}. Medium view.",
  "The standing man speaks quietly; the seated old man listens and nods once, his mouth closed." + LIPS + MA + SAME)
S('R23a', '23', 'T', ['JETHRO', 'MOSES'], "By soft evening light in front of {MTENT}: {JETHRO}, on the right, points upward with one open hand toward the evening sky as he speaks; {MOSES}, on the left, sits beside him and looks up in the same direction. {TWO}. {NOHALO}. Medium view.",
  "The old man with the yellow head cloth speaks quietly, his open hand lifted and empty; the other looks up and listens, his mouth closed." + LIPS + MA + LIGHT)
S('R23c', '23', 'T', [], "At sunset, an Israelite father in a brown wool tunic, a mother in a dull red dress and linen head scarf and a small girl walking hand in hand between them, seen from behind, go home in peace toward their low cloth shelter in {HCAMP}. Exactly three people near us, all with their backs to us. {IMAGINED}. Medium-wide view.",
  "The three walk slowly away from us hand in hand; nobody turns round. The camp stays as it is painted." + AIR + LIGHT)
# ---- 18:24-27
S('R24a', '24', 'T', ['MOSES', 'JETHRO'], "Close view of two old men at evening: {MOSES}, on the left, looks at {JETHRO}, on the right, with a thoughtful, thankful face, his hand on his own chest, and inclines his head in agreement. {TWO}. {NOHALO}. {TENTBG}.",
  "The man in the grey mantle slowly nods once in agreement; the other looks at him kindly." + SHUT + EYES + MA + SAME)
S('R25a', '25', 'T', ['MOSES'], "On the open plain in morning light: {MOSES}, stands on the left and lays his hand on the shoulder of {LEADER}, who stands before him; behind that man wait more {CAPABLE}. {ONLYM}. About eight men in all. {ROCKBG}. Medium view.",
  "The old man's hand rests still on the man's shoulder and he nods to him; the men behind stand and wait." + SHUT + MA + SAME)
S('R25c', '25', 'T', [], "Before {HOREB}, in clear daylight: many Israelites, men, women and children, stand gathered in separate groups of different sizes, a very large one, a middle-sized one and a small one, and in front of each group, facing it, stands {LEADER}. {HEBREWS}. No flags, no weapons, no tents. Wide view from slightly above.",
  "The groups stand quietly in their places; the men in front of them stand and lift a hand a little." + SHUT + AIR + SAME)
S('R26a', '26', 'T', [], "Seen from a height in daylight: {HCAMP}, and here and there between the shelters, at many places at once, a man sits on a stone with a small group of people standing round him. Very wide view, the mountain behind.",
  "Tiny people move a little among the shelters; the small groups stay in their places." + AIR + SAME)
S('R26b', '26', 'T', ['MOSES'], "In the open front of {MTENT}: {MOSES}, sits on the left on {SEAT}, and listens closely to {LEADER}, who stands before him on the right with a worried Israelite man in a cream wool tunic at his side. {THREEP}: three men. {ONLYM}. Medium view.",
  "The leader speaks quietly; the seated old man listens with his head inclined, his mouth closed; the third man stands still." + LIPS + MA + SAME)
S('R26c', '26', 'T', [], "On the open plain: {TWOMEN}, clasp each other's forearms in peace, their faces relieved; between and behind them stands {LEADER}, looking on with quiet satisfaction. {THREEP}: three men. {ROCKBG}. Medium view.",
  "The two men hold each other's forearms still and nod; the man behind them looks on. Their arms stay clasped from start to finish." + SHUT + SAME)
S('R27a', '27', 'T', ['MOSES', 'JETHRO'], "At the edge of the camp in early morning light: {MOSES}, on the left, and {JETHRO}, on the right, take leave of each other, holding each other by the arms; behind Jethro waits {DONKEY}. {TWO}, and exactly one donkey. {ROCKBG}. Medium view.",
  "The two old men hold each other by the arms and look at each other; the donkey stands and flicks an ear." + SHUT + EYES + MA + SAME)
S('R27b', '27', 'T', ['JETHRO'], "Across the wide, empty desert toward far red-brown and violet mountains: {JETHRO}, seen from behind, small, rides away from us on {DONKEY}. {ONE}, and one donkey. {OPENBG}. Very wide view in morning light.",
  "The donkey carries the old man slowly away from us; he stays small and never turns round." + AIR + LIGHT)
S('R27c', '27', 'I', ['MOSES'], "At the edge of the plain: {MOSES}, stands with {STAFF}, in his hand, seen from behind, and lifts his head toward {HOREB}, which rises immense and dark over the whole picture, its summit in heavy grey cloud. {ONE}. {OPENBG}. {NOHALO}. Wide view from low down.",
  "He stands still with his back to us and looks up at the mountain; the grey cloud at the summit drifts very slowly. He never turns round." + MA + LIGHT)

B['ONLYA'] = "Aaron is the only man with an olive-green mantle and a dark-blue sash, and he carries nothing"

# ---- beats cut from the BSB text: narrator outside the double quotation marks, speaker inside
SP = {3: 'MO', 4: 'MO', 6: 'JE', 10: 'JE', 11: 'JE', 14: 'JE', 15: 'MO', 16: 'MO', **{v: 'JE' for v in range(17, 24)}}
beats, inq, nw = [], False, 0
for v in range(1, 28):
    txt = bsb.verse('EXO', 18, v); segs = []
    if v in (10, 14, 15, 16, 17, 3, 4, 6): inq = False
    for part in re.split('([“”])', txt):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip(): segs.append({'sp': SP[v] if inq else 'N', 'text': part.strip()})
    assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', txt).split(), v
    nw += len(txt.split()); beats.append({'id': f'b18_{v:02d}', 'ref': {'book': 'EXO', 'ch': 18, 'v': [v, v]}, 'segs': segs})
assert not inq

NOTES = [
 "Text: Exodus 18:1-27 in full, no verse skipped or abridged (one beat per verse). Beats are cut from the BSB text by program (build_episode.py); the build checks that every word is spoken. Speakers: N narrator; JE Jethro; MO Moses. Read verse by verse; no slips found.",
 "Still ids: R + verse number + letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized.",
 "No new sheets. MOSES, JETHRO, ZIPPORAH_M (s03e01b), AARON (s03e02b) and MOSES_E (s03e01a, memory pictures only) with their texts word for word. The sons are the blocks BOY1 (Gershom) and BOY2 (Eliezer) of s03e01b; their ages are not given in the text (I).",
 "18:2 says Moses had sent Zipporah back but not when or why: R02a is a quiet parting on open ground with no reason suggested. 18:3 and 18:4 give the words of Moses at the naming as memory pictures: Moses alone in Midian, his flight from Pharaoh (2:15), a father giving thanks.",
 "18:5 the mountain of God is the bare granite mountain of Exodus 3 (block HOREB); no location is claimed. The camp stands at its foot as the verse says; how this fits the arrival in 19:1-2 is not resolved. The pillar of cloud stands before the camp (13:22).",
 "18:7 Moses bows down and kisses Jethro; Jethro never bows. The reunion with Zipporah and the boys (R07e) is inferred from 18:5-6. Whether they stay after 18:27 is not said; Jethro is shown leaving alone (the verse names only him).",
 "18:11 'all other gods' are three worn, faceless stones under a great sky: no known god or idol is pictured. God is never shown: only plain light.",
 "18:12 the burnt offering is wood and fire on an altar of rough stones; no animal and no slaughter are shown. The elders carry nothing.",
 "18:16, 18:20 no scroll, tablet or writing is shown: the statutes are spoken.",
 "18:19-23 pictures of Jethro's advice are painted as things not yet done (IMAGINED); 18:25-26 shows them done in plain light. The numbers (thousands, hundreds, fifties, tens) are groups of different sizes, not pictured as counts.",
 "The refused silver in R21b (18:21 'averse to dishonest gain') is weighed lumps, no coins (I).",
 "18:27 ends on Moses before the clouded mountain (I): the turn toward Exodus 19."]
ep = {"id": "s03e02e", "title": "The Advice of Jethro", "passage": "Exodus 18", "translation": "BSB", "takes": 3, "style": b1['style'], "characters": C, "blocks": B,
      "voices": {"JE": "am_onyx -1", "MO": "bm_daniel -1"}, "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": old.get('selects', {}), "cues": {},
      "card_title": "The Advice of Jethro", "card_notes": ["Every spoken word is Scripture: Exodus 18:1–18:27, complete.", "The imagery is artistic interpretation."], "notes": NOTES}
ep['translation'] = b1['translation']
if 'N' in b1['voices']: ep['voices']['N'] = b1['voices']['N']
for s in stills:
    left = [k for k in re.findall(r'\{(\w+)\}', s['prompt']) if k not in C and k not in B]; assert not left, (s['id'], left)
    inl = {k for k in re.findall(r'\{(\w+)\}', s['prompt']) if k in C}; assert inl == set(s['refs']), (s['id'], inl, s['refs'])
extra = os.path.join(os.path.dirname(P), 'retakes.json')      # clip retakes: {"old clip id": {"id": new, "prompt": ...}} written during review
if os.path.exists(extra):
    R = json.load(open(extra))
    for c in clips:
        if c['id'] in R: c.update(R[c['id']])
json.dump(ep, open(P, 'w'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', nw, 'words', len(beats), 'beats')
