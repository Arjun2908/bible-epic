#!/usr/bin/env python3
"""Builds episodes/s04e02c/episode.json (Judges 6-7, Gideon; a lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's04e02c'; j = L('s04e02a')
C = {
 'GIDEON': {"name": "Gideon", "ref": "refs/REF-GIDEON.jpg", "voice": "am_puck -1",
  "desc": "Gideon son of Joash, a lean, sinewy Israelite farmer of about thirty-five with warm olive-brown skin, a narrow, sensitive face with a long nose, a worried brow and large, watchful dark-brown eyes, thick, tousled black-brown hair to the nape and a short, uneven, black-brown beard, wearing a knee-length tunic of faded blue-green wool with rolled-up sleeves, a rope belt and worn leather sandals"},
 'JOASH': {"name": "Joash the Abiezrite, the father of Gideon", "ref": "refs/REF-JOASH-ABIEZRITE.jpg", "voice": "bm_lewis -1",
  "desc": "Joash the Abiezrite, the father of Gideon, a big, heavy, broad-chested man of about sixty-five with weathered olive-brown skin, a wide, stubborn face with a long nose, bushy grey eyebrows and shrewd dark eyes, a bald head with a ring of grey hair and a wide, thick grey beard, wearing an ankle-length robe of dark rust-red wool with a broad brown sash"},
 'PURAH': {"name": "Purah, the servant of Gideon", "ref": "refs/REF-PURAH.jpg", "voice": "",
  "desc": "Purah, the servant of Gideon, a grown, wiry man of about twenty-five with warm olive-brown skin, a round, alert face with a snub nose, close-cropped black hair and a thin black moustache and chin beard, wearing a knee-length tunic of plain brown wool with a grey cord belt"},
 'STRANGER': {"name": "the stranger under the oak", "ref": "refs/REF-ANGEL-OPHRAH.jpg", "voice": "am_michael -1",
  "desc": "the stranger under the oak, a very tall, grave, clean-shaven man without age with short dark hair and calm, clear eyes, dressed like a traveller in one long, plain, cream-white woollen robe with long sleeves and a simple cord belt, without wings, without a halo and without any glow"}}
B = {k: j['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'ISRM', 'HILLS', 'HILLBG', 'VILL', 'NOWRITE', 'EMPTY', 'SHEETBG', 'FORMLESS']}
B.update({
 "MIDIAN": "Midianite nomad warriors, lean, dark-bearded desert men with sun-darkened skin in ankle-length robes striped in dark red and black, their heads wrapped in dark cloths, with curved bronze-bladed daggers in their belts",
 "MCAMP": "the camp of Midian, a sea of countless low, wide, dark-brown and black goat-hair tents that fills a whole broad valley between bare hills, with herds of kneeling camels among them",
 "PRESS": "a winepress cut into the rock: a square, waist-deep pit hewn in pale limestone, half hidden between bushes and boulders",
 "OAK": "one huge, old, spreading oak with a thick, gnarled trunk on a stony hillside",
 "ROCKT": "a low, flat, table-high grey rock under the oak",
 "BAALALT": "an altar of Baal: a square platform of cut stone blocks with a small bronze bull figure on it",
 "POLE": "one tall, plain, thick wooden pole without any carving that stands upright in the ground",
 "ALTARN": "a new altar of rough, unhewn field stones on a rocky hilltop",
 "TOWNM": "angry townsmen of Ophrah, bearded Israelite men between thirty and sixty in brown, ochre, grey and dull-red robes",
 "SPRING": "the spring of Harod: a wide, shallow, clear pool at the foot of a rocky cliff, with a stony bank",
 "MEN300": "Israelite farmers turned fighters, bearded men in knee-length tunics of brown, grey and cream wool, without helmets and without armour",
 "NIGHT": "It is deep night with a dark blue sky and faint starlight",
 "NOFIRE": "The dew is only tiny, clear drops",
})
VO = {"G": "bm_george -2", "AN": "am_michael -1", "GI": "am_puck -1", "JO": "bm_lewis -1", "M1": "am_eric", "M2": "am_onyx -1", "MA": "am_liam -1", "MB": "am_fenrir -1"}
n = 0
def b(ch, x, y, **sp):
    global n; n += beats([('JDG', ch, x, y)], {('JDG', ch, int(k[1:])): v for k, v in sp.items()})
b(6, 1, 3); b(6, 5, 6); b(6, 11, 16, v12='AN', v13='GI', v14='G', v15='GI', v16='G'); b(6, 17, 17, v17='GI'); b(6, 19, 25, v20='AN', v22='GI', v23='G', v25='G'); b(6, 27, 31, v29=['M1', 'M2'], v30='M1', v31='JO'); b(6, 33, 34)
b(6, 36, 40, v36='GI', v37='GI', v39='GI'); b(7, 1, 7, v2='G', v3='G', v4='G', v5='G', v7='G'); b(7, 9, 11, v9='G', v10='G', v11='G'); b(7, 13, 17, v13='MA', v14='MB', v15='GI', v17='GI'); b(7, 19, 22, v20='GI')
for x in author._beats:      # 7:4 ends after the second sentence (logged)
    if x['id'] == 'bjdg7_04': x['segs'][1]['text'] = x['segs'][1]['text'].split(' If I say')[0]; assert x['segs'][1]['text'].endswith('for you there.')
n = sum(len(s['text'].split()) for x in author._beats for s in x['segs']); print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people', 6: 'six people', 7: 'seven people'}
def M(i, prompt, motion, k=None, tag='T'):
    end = '' if motion == '' else (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + FROZEN
    S(i, prompt, motion + end if motion else '', tag)
F = " Nobody smiles and no teeth show."; LP = " The lips barely part."

for k, r in [('GIDEON', 'REF-GIDEON'), ('JOASH', 'REF-JOASH-ABIEZRITE'), ('PURAH', 'REF-PURAH'), ('STRANGER', 'REF-ANGEL-OPHRAH')]:
    REF(r, "Character reference sheet of {" + k + "}. On the left the whole figure from the hair of his head down to his sandals stands completely inside the picture, small enough that there is empty background above his head and below his feet; on the right the head-and-shoulders portrait of the same man. Plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: 6
M('A01a', "In a grove on a hill Israelite men and women in wool clothes kneel before {BAALALT}, and a man lays fruit on it, while behind them storm light lies over the land. {GRAVE}. Medium-wide view.", "The kneeling people bow their heads a little; the man's hands rest on the fruit.")
M('A01b', "Hundreds of {MIDIAN}, on fast one-humped camels pour over a ridge at sunrise and down into a green valley. Wide view.", "The front riders come slowly down the slope toward us, the others stay on the ridge. No dust cloud.")
M('A02a', "Israelite families, men, women with small children and old people with bundles, hide in the mouth of a dark cave high in a cliff and look down anxiously into the valley. Medium-wide view.", "They crouch close together and look down; a mother holds her child tighter. Every person stays on his place." + F)
M('A02b', "{ISRM}, pile up a rough wall of stones before a cave on a bare mountain. Exactly four men. {HILLS}. Wide view.", "Two of the men set a stone on the wall together; the others hold their stones.", 4)
M('A03a', "An Israelite farmer and his wife sow barley from a cloth bag into dark, ploughed earth in soft morning light; he keeps looking over his shoulder to the hills. {TWO}. {HILLBG}. Medium view.", "The man looks over his shoulder toward the hills; the woman's hand rests in the seed bag." + F, 2)
M('A05a', "{MCAMP}. Seen from a hill under a hazy sun. Very wide view.", "")
M('A05b', "Camels and herds trample a field of ripe, golden barley, and {MIDIAN}, load sheaves on their animals. Wide view.", "The nearest camel lowers its head into the barley and eats; the men hold the sheaves on the saddles.")
M('A06a', "A starved Israelite mother in a grey-blue dress sits before an empty clay storage jar with two thin children leaning on her, and lifts her eyes to heaven. {THREE}. A bare room of a mud-brick house. {NOHALO}. Medium view.", "She lifts her eyes slowly and holds the children; they breathe quietly and stay as they are." + F, 3)
M('A06b', "On a bare hill at dusk a crowd of {HEBREWS}, kneels with lifted hands and faces and cries to the dark sky. Wide view.", "The people kneel with lifted hands, each in the posture he is painted in, and cry out quietly.")
M('A11a', "{OAK}. In its shade, on a stone, sits {STRANGER}, a plain, straight wooden staff across his knees, and looks calmly to the right. {ONE}. {NOHALO}. Wide view.", "He sits still and looks to the right; a few oak leaves stir.", 1)
M('A11b', "{GIDEON}, stands down in {PRESS}, and beats a few ears of wheat with a short stick, sweating and listening, his head just above the rim. {ONE}. Medium view.", "He stops beating, the stick held low, and listens, his eyes moving to the side." + F, 1)
M('A11c', "Close view of a man's hands, coming from rolled-up blue-green sleeves, that rub wheat ears over a small heap of golden grain on pale rock. {HANDS}: exactly two hands.", "")
M('A12a', "{STRANGER}, on the left, his staff in his hand, stands at the rim of the winepress and speaks to {GIDEON}, who stands down in the pit on the right and looks up, startled. {TWO}: two men. {NOHALO}. Medium view.", "The standing man speaks calmly; the man in the pit looks up at him and does not move." + LP, 2)
M('A13a', "{GIDEON}, has climbed out of the pit and stands before {STRANGER}, and speaks bitterly, his arms spread, chaff on his tunic. {TWO}: two men. The oak behind. Medium view.", "The younger man speaks with open hands; the tall man listens with closed lips." + LP, 2)
M('A13b', "Painted as a memory in soft golden light: seen from behind, a great crowd of people walks on dry sand between two high, sheer walls of dark blue-green water. Wide view.", "", tag='T')
M('A13c', "Close view of {GIDEON}, his brow furrowed, bitter and sad. {ONE}. {HILLBG}.", "He stands still like a portrait and breathes heavily; his lips press together." + F, 1)
M('A14a', "Close view of {STRANGER}, looking straight at us with great calm and authority. {ONE}. Oak leaves behind him, out of focus. {NOHALO}.", "He speaks quietly, his head quite still. His eyes stay natural and do not glow." + LP, 1)
M('A15a', "{GIDEON}, seen from the side, looks down at his own empty, dirty farmer's hands. {ONE}. {HILLBG}. Medium view.", "He looks at his open hands and slowly shakes his head once." + F, 1)
M('A15b', "Painted as a small memory: a poor farmhouse of mud brick; at a low table sit an old bald father and three big, bearded older brothers, and the youngest stands behind them with the water jug. Exactly five men. Medium view.", "", 5, 'I')
M('A16a', "{STRANGER}, on the left has laid one hand on the shoulder of {GIDEON}, on the right, who looks at him with wide eyes. {TWO}: two men. The trunk of the great oak behind. {NOHALO}. Medium view.", "The hand rests on the shoulder; both men stand still and look at one another." + F, 2)
M('A17a', "{GIDEON}, on one knee before {STRANGER}, who stands over him, lifts one open hand in an urgent request. {TWO}: two men. {NOHALO}. Medium view.", "The kneeling man speaks, looking up; the standing man keeps his open hand held out and listens." + LP, 2)
M('A19a', "In a simple farm kitchen of mud brick {GIDEON}, kneads flat bread dough on a stone, and beside him a clay pot steams over a small fire. {ONE}. Medium view.", "His hands press the dough; the small fire stays the same size.", 1)
M('A19b', "{GIDEON}, walks toward us over a stony field in the late light, a woven basket with meat and flat bread in one arm, a clay pot in the other hand. {ONE}. {HILLBG}. Medium view.", "He takes two slow, careful steps toward us, the basket and the pot held level." + F, 1)
M('A20a', "{STRANGER}, on the left points with his open hand to {ROCKT}, and {GIDEON}, on the right lays pieces of meat and flat, round, unleavened bread on it from the basket. {TWO}: two men. {NOHALO}. Medium view.", "The hand points still at the rock; the other man's hands rest on the bread he has laid down.", 2)
M('A20b', "Close view: a clay pot is tipped over a flat grey rock on which lie pieces of cooked meat and flat bread, and brown broth runs over the stone. {HANDS}: exactly two hands.", "")
M('A21a', "{STRANGER}, stretches out his staff and touches with its tip the meat and flat bread on {ROCKT}; {GIDEON}, stands a step behind on the right. {TWO}: two men. {NOHALO}. Medium view.", "The tip of the staff rests on the bread; both men stand still.", 2)
M('A21b', "A high, bright flame leaps straight out of a flat grey rock and consumes meat and flat bread; {GIDEON}, on the right throws himself back, his arm before his face. {ONE}: no one else is there. {OAK}. Medium view.", "The flame on the rock burns bright and stays the same size; the man leans back, his arm before his face.", 1)
M('A21c', "The place under the great oak is empty: only a flat, blackened grey rock with a thin thread of smoke, and no one there. {NOPEOPLE}. Evening light. Wide view.", "")
M('A22a', "Close view of {GIDEON}, on his knees, his hands in his hair, struck with terror. {ONE}. Dusky oak branches behind him.", "He kneels and trembles, his hands in his hair, breathing fast." + F, 1)
M('A23a', "{GIDEON}, kneels alone under the oak at dusk and lifts his face, and the fear leaves him; a soft, warm evening light lies on him from above. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.", "He kneels still and breathes out slowly, his face calm. The light stays exactly the same.", 1)
M('A24a', "{GIDEON}, sets the last stone on {ALTARN.replace}. {ONE}.".replace("{ALTARN.replace}", "a new, low altar of rough field stones under the great oak") + " {NOWRITE}. Medium view.", "He lays both hands on the top stone and bows his head." + F, 1)
M('A25a', "Night: {GIDEON}, lies on a mat on the flat roof of a farmhouse and has raised himself on one elbow, listening to the dark sky. {ONE}. {NIGHT}. {NOHALO}. Medium view.", "He holds still on his elbow and listens; his eyes move slowly." + F, 1)
M('A25b', "On a rocky hilltop at night stand {BAALALT}, and beside it {POLE}. {NOPEOPLE}. {NIGHT}. Low view.", "")
M('A27a', "{NIGHT}. {GIDEON}, leads a big brown bull by a rope up a stony path, and a line of servants with ropes and wooden levers follows him, all bent low and looking round. Wide view.", "The men stand crouched on the path and look round; the bull lowers its head.")
M('A27b', "{NIGHT}. {GIDEON}, and four servants push with long wooden levers against a square altar of stone blocks, and the upper blocks begin to slide. Exactly five men. A tall plain wooden pole beside it. Medium-wide view.", "The five men push hard on the levers, each on his place; the stones stay where they are painted.", 5)
M('A27c', "{NIGHT}. {GIDEON}, chops with a bronze axe at the foot of {POLE}; the pole already leans. {ONE}. Medium view.", "He holds the axe against the wood and breathes hard; the pole stays leaning.", 1)
M('A28a', "Early morning on the hilltop: scattered stone blocks and a fallen small bronze bull figure in the grass, beside them the stump of a wooden pole; and higher up {ALTARN}, on which a wood fire burns down. {NOPEOPLE}. Wide view.", "The fire on the far altar glows quietly and stays the same size.", 0)
M('A28b', "{TOWNM}, stand before the scattered stones of the broken altar in the morning light, shocked, their hands at their heads. Exactly five men. Medium view.", "The men stand on their places, shocked, breathing hard." + F, 5)
M('A29a', "Two of the {TOWNM}, whisper together, one points with his thumb down the hill toward a farmhouse. {TWO}: two men. {HILLBG}. Medium view.", "One man speaks into the other's ear; the pointing hand stays still." + LP, 2)
M('A30a', "Before the closed wooden door of a mud-brick farmhouse {TOWNM}, crowd together with raised fists and sticks and shout. Seen from the side. Medium-wide view.", "The men shake their fists slowly, each on his place.")
M('A30b', "Close view of an angry townsman with a black beard and a dull-red robe, pointing with a stretched-out arm to the right. {ONE}. {WALL}.".replace('{WALL}', 'Behind him only a mud-brick wall'), "He speaks angrily, his pointing arm still." + LP, 1)
M('A31a', "{JOASH}, stands broad and alone in the open door of his house, his arms spread, and blocks the way; before him, seen from behind, the angry crowd. Medium view.", "The big old man speaks firmly, his arms spread; the backs of the crowd stand still." + LP)
M('A31b', "Close view of {JOASH}, scornful and fearless, one bushy eyebrow raised. {ONE}. A dark doorway behind him.", "He speaks with scorn, his head still." + LP, 1)
M('A31c', "A small bronze bull figure lies on its side in the dust among broken stones, and an ant crawls over it. {NOPEOPLE}. Close view, low.", "", 0, 'I')
M('A33a', "The camel host of Midian wades through a shallow river ford between reeds at evening, rider behind rider, endless. Wide view.", "The camels in front walk slowly on through the shallow water; the river is a still painting.")
M('A33b', "{MCAMP}. {NIGHT}, with many small camp fires. Seen from a high ridge. Very wide view.", "")
M('A34a', "{GIDEON}, on a rock against a stormy sky blows a long, curved ram's horn with all his strength, a strong wind in his hair. {ONE}. {NOHALO}. Medium view, from below.", "He blows the horn, his cheeks full; his hair moves in the wind.", 1)
M('A34b', "From all sides {MEN300}, with sickles, slings, clubs and wooden spears run up a green hill toward one man who stands on top. Wide view.", "The men climb slowly on; the man on top stands still.")
M('A36a', "{GIDEON}, alone at night on a round, flat threshing floor of beaten earth, spreads a white sheep's fleece on the ground and looks up to the sky, unsure. {ONE}. {NIGHT}. {NOHALO}. Medium-wide view.", "He kneels beside the fleece and looks up; his lips barely part.", 1)
M('A37a', "Close view of one thick, white, curly sheep's fleece that lies on dry, cracked, beaten earth in blue moonlight. {NOPEOPLE}.", "")
M('A37b', "{GIDEON}, sits at the edge of the threshing floor at night with his arms round his knees and watches the white fleece that lies small in the middle of the bare floor. {ONE}. {NIGHT}. Wide view.", "He sits still and watches; faint stars above, nothing moves.", 1)
M('A38a', "Dawn on the threshing floor: {GIDEON}, kneels and wrings the wet fleece with both hands over a clay bowl that is full of water; the ground around is dry and dusty. {ONE}. Medium view.", "He holds the twisted fleece tightly over the bowl; the water in the bowl lies still. No water splashes." + F, 1)
M('A38b', "Close view of a clay bowl, full to the brim with clear water, on dry, cracked ground, a wet fleece beside it. {NOPEOPLE}.", "")
M('A39a', "Close view of {GIDEON}, at dusk, ashamed and pleading, one hand on his breast, his eyes lifted. {ONE}. Dark blue sky behind him. {NOHALO}.", "He speaks quietly, his hand on his breast." + LP, 1)
M('A39b', "{NIGHT}. {GIDEON}, carefully spreads the fleece out on the bare threshing floor a second time and smooths it with both hands. {ONE}. Medium view.", "His hands rest on the fleece; he looks up once." + F, 1)
M('A40a', "First light on the threshing floor: the whole ground and every blade of grass glitters with thick dew, and in the middle lies the fleece, white, fluffy and dry; {GIDEON}, kneels before it, his hand in the dry wool, amazed. {ONE}. Medium view.", "He keeps his hand in the wool and slowly lifts his eyes." + F, 1)

# ===== B: 7
M('B01a', "{SPRING}. On the slopes above it a very great army of {MEN300}, camps with small fires in the early morning. Wide view.", "")
M('B01b', "{GIDEON}, seen from behind, stands on a cliff and looks down into the valley, where the dark tents of Midian lie without number. {ONE}. Very wide view.", "He stands still, seen from behind; his tunic stirs a little.", 1)
M('B02a', "{GIDEON}, stands alone on a rock above his great army and listens with lifted face; soft light breaks through the morning clouds. {ONE} in the foreground, the army far below. {FORMLESS}. {NOHALO}. Wide view.", "He stands and listens; the light stays exactly the same.", None)
M('B02b', "Painted as an imagined picture: a proud, bearded warrior beats his breast with his fist before cheering people. Medium view.", "", None, 'I')
M('B03a', "{GIDEON}, stands on a rock with both arms spread and calls out to a dense crowd of {MEN300}, who look at one another. Medium-wide view.", "He calls out, his arms spread and still; the men below look at one another." + LP)
M('B03b', "Seen from above: a broad stream of men, thousands, with bundles on their shoulders, walks away down the mountain on many paths into the evening. Very wide view.", "The far men walk slowly on, away from us.")
M('B03c', "Close view of a pale young fighter with a thin beard, whose hands tremble on the shaft of his wooden spear. {ONE}. {HILLBG}.", "His hands tremble a little on the spear; he swallows and looks down." + F, 1, 'I')
M('B04a', "{GIDEON}, looks up, dismayed, with half-open lips; behind him, out of focus, the smaller army. {NOHALO}. Close view.", "He looks up, breathing slowly." + F)
M('B05a', "{GIDEON}, leads a long line of {MEN300}, down a rocky slope to {SPRING}. Seen from the side. Wide view.", "He stands at the edge of the water with one arm held out; the first men come slowly down behind him.")
M('B05b', "At the edge of a clear pool a row of men kneels on both knees with bent backs and faces down at the water, drinking. {SPRING}. Medium view, from the side.", "The kneeling men drink, their faces at the water; the water is a flat painted surface.")
M('B06a', "At the edge of a clear pool one bearded man in a brown tunic crouches on his feet, scoops water with one hand to his mouth and laps it, while his watchful eyes look over the hand into the distance; his other hand holds his spear. {ONE}. Medium view.", "He holds the hand with water at his mouth and laps; his eyes move watchfully to the side.", 1)
M('B06b', "A loose line of men crouches along a pool and laps water out of their hands, watchful, spears in the other hand; far behind them a great many others kneel with their faces in the water. Wide view.", "The men in front hold their hands at their mouths and look round; no one stands up.")
M('B07a', "{GIDEON}, stands before a small company of {MEN300}, in evening light, and behind them, far away, the great army walks off over the hills. Wide view.", "Gideon and his men stand still; the far men walk slowly away.")
M('B07b', "Close view of three determined fighters, a grey-bearded one, a young one and a broad one with a scar, who look at one another in the evening light, rams' horns hanging at their sides. {THREE}: three men. {HILLBG}.", "The three men look at one another and breathe calmly." + F, 3)
M('B09a', "{NIGHT}. {GIDEON}, sits awake against a rock, wrapped in a brown cloak, and lifts his head, listening. {ONE}. {NOHALO}. Medium view.", "He lifts his head a little and listens; nothing else moves." + F, 1)
M('B10a', "{NIGHT}. {GIDEON}, lays his hand on the shoulder of {PURAH}, who sits up from his sleep on the ground. {TWO}: two men. Medium view.", "Purah sits and looks at him; the hand rests on the shoulder. They look toward the valley." + F, 2)
M('B11a', "{NIGHT}. {GIDEON}, and {PURAH}, creep on hands and knees through dry grass down a slope; below them glow the camp fires of an endless camp of dark tents. {TWO}: two men. Wide view.", "The two men lie low in the grass and look down; the far fires stay small and still." + F, 2)
M('B11b', "Two {MIDIAN}, with spears stand guard at a small camp fire at the edge of a camp of black tents at night; one yawns. {TWO}: two men. Medium view.", "The guards stand by the fire; one leans on his spear. The small fire stays the same size.", 2)
M('B13a', "Inside a dark goat-hair tent, lit by a small clay oil lamp on the ground, a Midianite man in a striped dark-red robe sits upright on his blanket, his eyes wide, and tells his friend a dream; the friend, in a striped black robe, leans on his elbow. {TWO}: two men. Medium view.", "The sitting man speaks, his hands open; the other listens with closed lips. The lamp flame stays small." + LP, 2)
M('B13b', "Painted as a strange dream with misty edges: a huge, round, brown loaf of barley bread rolls down a dark hill toward a camp of black tents at night. {NOPEOPLE}. Wide view.", "The round loaf rolls slowly down the hill toward the tents.", 0)
M('B13c', "Painted as a strange dream with misty edges: a huge, round loaf of barley bread has struck a great black tent, which lies overturned with its poles in the air. {NOPEOPLE}. Medium-wide view.", "")
M('B14a', "Close view of the friend, a Midianite with a scarred cheek and a black beard, his eyes wide with fear, his face lit from below by a small lamp outside the picture. {ONE}. Dark tent cloth behind him.", "He speaks in a low voice, full of fear; his head stays still." + LP, 1)
M('B15a', "{NIGHT}. Outside, close to the dark cloth of the tent, {GIDEON}, has sunk to his knees and bows with his forehead to the ground; {PURAH}, crouches beside him. {TWO}: two men. Medium view.", "He stays bowed with his forehead on the ground; the other looks round." + F, 2)
M('B15b', "{NIGHT}. {GIDEON}, stands on a rock before his sleeping men, his arm flung up, his face changed, full of courage; the men start up from the ground. Medium-wide view.", "He calls out, his arm raised; the nearest men sit up." + LP)
M('B16a', "{NIGHT}. {GIDEON}, gives a curved ram's horn into the right hand of a bearded man in a brown tunic, who already holds a big clay jar in his left arm. {TWO}: two men. Medium view.", "Both hold the horn; the man in brown looks at it and takes it. At the end he holds the horn and the jar.", 2)
M('B16b', "Close view: a man's hand lowers a burning wooden torch into a big, round clay jar, whose inside glows deep orange. {HANDS}: exactly two hands. Dark night.", "")
M('B17a', "{NIGHT}. Close view of {GIDEON}, a ram's horn in his hand, speaking low and with intensity to men who stand close round him in the dark, only their eyes and shoulders lit by a faint orange glow. Medium view.", "He speaks in a low voice; the men stand still and look at him." + LP)
M('B19a', "{NIGHT}. A long, silent line of dark figures of men with clay jars in their arms creeps round the rim of a hill above an endless camp of black tents. Wide view.", "The dark figures stand crouched on the rim; the far camp fires stay small and still.")
M('B19b', "{NIGHT}. Close view: a big clay jar bursts into pieces between a man's hands, and the bright flame of a torch blazes out. {HANDS}: exactly two hands.", "")
M('B19c', "{NIGHT}. {GIDEON}, blows a curved ram's horn, his face lit bright by a torch that he holds high in his left hand, broken pieces of a clay jar at his feet. {ONE}. Medium view, from below.", "He blows the horn; the torch flame flickers and stays the same size.", 1)
M('B20a', "{NIGHT}. All round the rim of a dark valley full of black tents a ring of hundreds of bright torches blazes up at once. Very wide view from above.", "The many small torches glimmer on the hills; the valley lies dark.", None)
M('B20b', "{NIGHT}. A row of {MEN300}, stands on a rocky rim, each with a burning torch in his left hand and a curved ram's horn in his right hand, and shouts. Medium view.", "The three men stand on their places and shout, the torches held high; the flames stay the same size.", 3)
M('B21a', "{NIGHT}. {MIDIAN}, stumble out of black tents in wild terror, half blinded, and run in all directions among rearing camels, lit from above by torchlight. Medium-wide view.", "The men run past the tents, crying out; the camels toss their heads.")
M('B22a', "{NIGHT}. Between black tents dark figures of {MIDIAN}, fight one another with swords in the confusion, only black shapes against orange light. No blood, no dead. Medium-wide view.", "The dark figures struggle on their places; no one falls.")
M('B22b', "Grey dawn: a scattered army of men and camels flees in a long, broken stream through a wide valley toward a far river. Seen from high above. Very wide view.", "The far, tiny figures move slowly on, away from us.")
M('B22c', "Dawn over the empty valley: overturned black tents, dropped daggers and cold ashes; on the rim above stands {GIDEON}, with his men, small against the first light, his horn lowered. Wide view.", "The men on the rim stand still. The light stays the same.")

NOTES = [
 "Text: Judges 6:1-3, 5-6, 11-17, 19-25, 27-31, 33-34, 36-40; 7:1-7, 9-11, 13-17, 19-22, whole verses. 7:4 ends after its second sentence. Left out: 6:4, 7-10 (the prophet), 18, 26, 32, 35; 7:8, 12, 18, 23-25 (the pursuit, which the next unit takes up).",
 "A lite unit (tier 2): 720p clips from the Lite model, enlarged at assembly.",
 "Speakers: N narrator; AN the angel of the LORD (6:12, 20); G the LORD (6:14, 16, 23, 25 and chapter 7); GI Gideon; JO Joash; M1 and M2 townsmen; MA and MB the two Midianites.",
 "Still ids: A = chapter 6, B = chapter 7, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "The angel of the LORD sits under the oak like a traveller with a staff, because Gideon recognises him only at 6:22: an ordinary robe, no wings, no glow. The text lets him speak as the LORD (6:14, 16); the change of voice follows the text's own words. Whether he is a created angel or the LORD himself is not decided. After he vanishes the voice of the LORD comes from no figure.",
 "The Asherah pole is a plain pole without carving; the idol of Baal is one small bronze bull (I). The slaughter of the bull is not shown. 7:22 is shown as black shapes, without blood or dead.",
 "7:5-6: those who lapped, 'with their hands to their mouths', crouch and scoop; the others kneel. Three hundred are never pictured as a count.",
 "Gideon's age is not given; he has a boy of his own in 8:20, so about thirty-five (I).",
]
finish(ID, "Gideon", "Judges 6-7, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: Judges 6-7, shortened by whole verses.", "The imagery is artistic interpretation."], j['style'], takes=2)
import json
e = json.load(open(f'episodes/{ID}/episode.json'))
for s in e['stills']:
    if s['tag'] != 'REF' and ('{EMPTY}' in s['prompt'] or '{NOPEOPLE}' in s['prompt']): s['takes'] = 1
json.dump(e, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
