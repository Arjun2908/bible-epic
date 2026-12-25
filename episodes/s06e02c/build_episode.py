#!/usr/bin/env python3
"""Builds episodes/s06e02c/episode.json (2 Kings 6-8, condensed; a lite unit: 720p clips). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e02c'; a = L('s06e02a'); f = L('s06e01f')
C = {k: a['characters'][k] for k in ['ELISHA_P', 'JORAM']}; C['BENHADAD'] = f['characters']['BENHADAD']
C['HAZAEL'] = {"name": "Hazael", "ref": "refs/REF-HAZAEL.jpg", "voice": "am_fenrir -2",
 "desc": "Hazael, a high officer of the king of Aram, a tall, sinewy, smooth-mannered man of about forty with olive-brown skin, a long, bony, cold face with a high, bald forehead, sharp cheekbones, a hooked nose, thin lips and unblinking light-grey eyes, very short, close-cropped, grey-flecked black hair and a narrow, black beard only at the chin, with shaven cheeks, wearing an ankle-length robe of dark plum-coloured wool with a cream fringe and a wide bronze-studded leather belt, bareheaded; no long hair"}
C['OFFICER'] = {"name": "the officer of the king", "ref": "refs/REF-OFFICER-SAMARIA.jpg", "voice": "bm_daniel -1",
 "desc": "the officer on whose arm the king leans, a big, handsome, scornful Israelite man of about forty-five with olive-brown skin, a heavy jaw, a broad nose, arched, mocking black brows and a thick, short black beard with a white streak at the chin, wearing a knee-length tunic of dark-blue wool, a corselet of brown leather scales, a wide belt and a plain round bronze cap"}
B = {k: a['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'ISR', 'GRAVE', 'PALACE', 'PALBG', 'HILLBG', 'SOLDI', 'SONSP', 'JORDR']}
B.update({k: f['blocks'][k] for k in ['SAMARIA', 'ARAMS', 'WALLBG']})
B.update({
 "SERVANT": "Elisha's servant, a slim young Israelite man of about twenty with olive-brown skin, a thin face, big dark eyes, tousled black hair and hardly any beard, in a knee-length tunic of undyed cream wool with a rope belt",
 "CHARA": "light, open, two-wheeled wooden chariots with thin six-spoked wheels, each drawn by two brown horses",
 "DOTHAN": "Dothan, a small walled town of rough grey stone with flat roofs on a round green hill; no arches, no domes, no towers",
 "FIREHOST": "a countless host of horses and chariots made wholly of golden-red fire, without drivers",
 "WALLTOP": "the broad top of a city wall of pale stone under a grey winter sky",
 "STARV": "starving Israelites, men and women with hollow cheeks and thin arms in worn, grey-brown wool clothes",
 "WOMANW": "a gaunt, exhausted Israelite woman of about thirty-five with hollow cheeks and burning dark eyes, wrapped in a torn, dark-brown wool shawl",
 "EROOM": "a plain, low room with bare mud-plastered walls and woven mats on the floor in grey daylight; no lamp",
 "ELDERS": "elders of the city, white- and grey-bearded Israelite men, very thin, in worn, ankle-length brown and grey robes",
 "LEPERS": "four outcast Israelite men with leprosy, thin, bearded men wrapped from head to foot in ragged grey and brown cloths, with linen strips round their hands and a cloth over the lower part of the face, so that no sores are seen",
 "ACAMP": "the abandoned camp of the Arameans on a dark plain: long rows of dark-green and brown tents with open flaps, small fires still burning, tethered horses and donkeys; not one human being",
 "GATES": "the city gate of Samaria: one deep, square gateway in a high wall of pale stone under a straight stone beam; no arches, no towers",
 "DAMASC": "Damascus, a large walled city of low, flat-roofed, pale mud-brick houses in a green oasis of poplars and fruit trees beside a clear river, bare, tawny mountains behind it; no domes, no arches, no towers",
 "AHALL": "a dim hall with plain walls of dark-red plaster and square wooden pillars; no arches, no windows, no round columns",
 "AROAD": "a dusty road outside the walls under tall poplars, out of focus behind",
 "KJUDAH": "a king of Judah, a proud, dark man of about thirty-five with a short black beard and a plain gold circlet, in an ankle-length robe of dark-green wool with a cream fringe",
})
W = C['ELISHA_P']['voice']
VO = {"ES": W, "JO": C['JORAM']['voice'], "BH": C['BENHADAD']['voice'], "HA": C['HAZAEL']['voice'], "OF": C['OFFICER']['voice'], "SP": "bm_lewis", "SV": "am_liam", "YS": "am_puck 2", "WO": "af_sarah", "LE": "am_echo -1", "AR": "am_eric", "GE": "bm_fable"}
def d(ch, m): return {('2KI', ch, v): w for v, w in m.items()}
sp = {**d(6, {1: 'SP', 2: ['SP', 'ES'], 3: ['SP', 'ES'], 5: 'SP', 6: 'ES', 7: 'ES', 8: 'BH', 9: 'ES', 11: 'BH', 12: 'SV', 13: ['BH', 'SV'], 15: 'YS', 16: 'ES', 17: 'ES', 18: 'ES', 19: 'ES', 20: 'ES', 21: 'JO', 22: 'ES', 26: 'WO', 27: 'JO', 28: ['JO', 'WO'], 29: 'WO', 31: 'JO', 32: 'ES', 33: 'JO'}),
      **d(7, {1: 'ES', 2: ['OF', 'ES'], 3: 'LE', 4: 'LE', 6: 'AR', 9: 'LE', 12: 'JO', 13: 'SV', 14: 'JO'}),
      **d(8, {1: 'ES', 4: 'JO', 5: 'GE', 6: 'JO', 7: 'SV', 8: 'BH', 9: 'HA', 10: 'ES', 12: ['HA', 'ES', 'ES'], 13: ['HA', 'ES'], 14: ['BH', 'HA']})}
beats([('2KI', 6, 1, 33)], sp); beats([('2KI', 7, 1, 20)], sp, skip={('2KI', 7, v) for v in (8, 10, 11, 17, 18, 19)})
beats([('2KI', 8, 1, 29)], sp, skip={('2KI', 8, v) for v in (17, 20, 21, 22, 23, 24, 26, 27)})
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people', 6: 'six people'}
def M(i, prompt, motion='', n=None, tag='T'):
    S(i, prompt, motion and motion + (f" Exactly {NUM[n]} from beginning to end; nobody enters the picture." if n else " Nobody enters the picture.") + FROZEN, tag)
SHUT = " Lips stay closed; no teeth show."
SPK = " The lips part only a little; no teeth show."
sheet = " On the left the whole figure from the hair of the head down to the feet stands completely inside the picture, on the right a head-and-shoulders portrait of the same person. {SHEETBG}."
REF('REF-HAZAEL', "Character reference sheet of {HAZAEL}, standing, his lips closed." + sheet)
REF('REF-OFFICER-SAMARIA', "Character reference sheet of {OFFICER}, standing, his lips closed." + sheet)
# ===== 6:1-7 the axe head
M('A01a', "In a small, overcrowded mud-brick room about twelve {SONSP}, sit shoulder to shoulder on the floor round {ELISHA_P}, and one of them speaks to him with a lifted hand. Medium view.", "Only one man speaks quietly, his hand lifted; the others listen." + SPK)
M('A02a', "{ELISHA_P}, stands in the doorway of a mud-brick house and points with an open hand down toward a green river valley; three {SONSP}, take up their axes. {FOUR}. Morning light. Medium view.", "He points quietly; the three men stand ready." + SHUT, 4)
M('A03a', "{ELISHA_P}, walks in the middle of a group of {SONSP}, down a path toward {JORDR}, axes and ropes on their shoulders. Seen from the side. Wide view.", "They walk slowly on in side view.")
M('A04a', "On the bank of {JORDR}, among tall poplars and tamarisks, {SONSP}, swing plain axes with wooden handles at tree trunks; one tree already lies on the ground. Medium-wide view.")
M('A05a', "A young bearded man in a grey tunic stands on the river bank and stares in horror at the empty wooden handle in his hands; before him rings spread on the dark water. {ONE}. {JORDR}. Medium view.", "He stares at the handle in his hands and does not move; the water lies still." + SHUT, 1)
M('A06a', "On the river bank {ELISHA_P}, on the left, asks with an open hand, and a young bearded man in a grey tunic, on the right, points at a place in the water. {TWO}. {JORDR}. Medium view.", "The man in grey points at the water and does not move; the other looks there." + SHUT, 2)
M('A06b', "Very close view: a dark, heavy iron axe head without a handle floats on the calm, green surface of a river, and beside it a freshly cut stick. {NOPEOPLE}.")
M('A07a', "Close view: a man's wet hand lifts a dark iron axe head out of the river by its back. {HANDS}: exactly one hand.")
M('A07b', "The young bearded man in the grey tunic kneels on the bank with the iron axe head in both hands, laughing with relief, and looks up at {ELISHA_P}, who stands beside him. {TWO}. {JORDR}. Medium view.", "Both look at each other; the kneeling man holds the axe head still.", 2)
# ===== 6:8-14 the king of Aram
M('A08a', "At night in a big dark-green tent {BENHADAD}, sits on a folding stool and draws with a stick in the sand of the floor, and four {ARAMS}, bend over it. {NOWRITE}. Lit by a small fire bowl. Medium view.", "The king moves the stick slowly in the sand; the others look down." + SHUT)
M('A09a', "{ELISHA_P}, stands on a hill at dawn and speaks to a young messenger in a short brown tunic, who already turns to run. {TWO}. {HILLBG}. Medium view.", "He speaks earnestly; the messenger listens." + SPK, 2)
M('A10a', "From a rocky height {SOLDI}, hidden behind boulders, look down into an empty mountain pass; {JORAM}, lies among them and looks, astonished. {GRAVE}. Medium-wide view.", "They crouch still and look down over the rock; nobody moves his feet." + SHUT)
M('A10b', "In a narrow, rocky valley a troop of {ARAMS}, waits in ambush behind rocks, bored and angry; the road before them is empty. Seen from above. Wide view.")
M('A11a', "{BENHADAD}, has sprung up in his dark-green tent, his fist in the air, his face red with rage; before him {ARAMS}, shrink back. Medium view.", "The king shakes his lifted fist once; the soldiers stand still before him.")
M('A12a', "Close view of an old Aramean servant with a short white beard and a dark-green tunic, bowing a little, one hand on his heart, speaking carefully. {ONE}. Dark tent cloth behind him.", "He speaks quietly with lowered eyes." + SPK, 1)
M('A12b', "Split by light and shadow: {ELISHA_P}, sits alone in a quiet, bare room, his head lifted, listening to something nobody else hears. {ONE}. {FORMLESS}. {NOHALO}. Medium view.", "He sits still and listens, his eyes open." + SHUT, 1, 'I')
M('A13a', "{BENHADAD}, stretches out his arm and gives an order to two {ARAMS}, who stand to attention. {THREE}. Dark tent cloth behind them. Medium view.", "He keeps his arm stretched out and speaks; the soldiers do not move." + SPK, 3)
M('A14a', "Deep night: an endless dark column of {ARAMS}, with {CHARA}, moves silently over moonlit hills. Seen from the side. Wide view.", "The column moves slowly on.")
M('A14b', "Deep night seen from high above: round the foot of {DOTHAN}, closes a complete ring of small torches and tents. Very wide view.")
# ===== 6:15-23 the eyes of the servant
M('A15a', "Grey dawn: {SERVANT}, stands on a flat roof with a water jug in his hand, turned to stone with fright, and stares down at the hills, black with soldiers and chariots. {ONE}. {NOHALO}. Medium-wide view.", "He stands stiff with fright, breathing fast; the far soldiers do not move." + SHUT, 1)
M('A15b', "On the flat roof {SERVANT}, clutches the arm of {ELISHA_P}, and points over the parapet, terrified. {TWO}. {GRAVE}. Grey morning sky. Medium view.", "The young man holds his arm stretched out, his mouth closed; the other stands calm." + SHUT, 2)
M('A16a', "Close view of {ELISHA_P}, perfectly calm, his hand on the shoulder of {SERVANT}, looking him in the eyes. {TWO}. Grey morning sky behind them. {NOHALO}.", "Only the older man speaks quietly; the young one looks at him." + SPK, 2)
M('A17a', "{ELISHA_P}, stands on the flat roof with lifted face and open hands and prays; beside him kneels {SERVANT}, his hands before his eyes. {TWO}. {NOHALO}. Grey morning sky. Medium view.", "He prays quietly; the young man kneels still." + SPK, 2)
M('A17b', "Close view of {SERVANT}, his eyes wide open in wonder, a warm, golden-red light on his whole face from outside the picture. {ONE}. {NOHALO}. His eyes are quite natural, without glow.", "He gazes, breathing deeply; his eyes stay natural and do not glow." + SHUT, 1)
M('A17c', "All the hills round a small town are full, slope behind slope up to the sky, of {FIREHOST}, that stand still and burn without smoke; in front, small and dark, seen from behind on a flat roof, two men look at them. Dark blue dawn sky. Very wide view.")
M('A17d', "Low close view: a row of great horses made wholly of living golden-red fire, their manes of flame, before chariots of fire on a dark ridge. {NOPEOPLE}.")
M('A18a', "On the slope below the town {ELISHA_P}, stands alone, one hand lifted in prayer, and before him the first rows of {ARAMS}, come up the path. {NOBLOOD}. Seen from the side. Wide view.", "He stands with lifted hand; the soldiers stand still." + SHUT)
M('A18b', "{ARAMS}, grope about in bright daylight with stretched-out hands, their eyes open and seeing nothing, one feels the face of another. {NOBLOOD}. {GRAVE}. Medium view.", "They feel their way with slow hands, each on his place." + SHUT)
M('A19a', "{ELISHA_P}, walks ahead with his staff along a hill road, and behind him comes an endless line of {ARAMS}, each with a hand on the shoulder of the man before him. Seen from the side. Wide view.", "They walk slowly on in side view, hand on shoulder.")
M('A20a', "In the middle of a walled square {ARAMS}, stand crowded together, blink and see with horror where they are; on the walls all round them stand {SOLDI}, with bows. {NOBLOOD}. Wide view.", "The men in the middle turn their heads slowly; the bowmen stand still.")
M('A21a', "{JORAM}, bends eagerly toward {ELISHA_P}, his hand on the hilt of a sheathed sword, asking. {TWO}. {WALLBG}. Medium view.", "Only the king speaks, excited; his sword stays in its sheath." + SPK, 2)
M('A22a', "{ELISHA_P}, lays his hand on the king's arm and shakes his head; {JORAM}, looks at him in surprise. {TWO}. {WALLBG}. Medium view.", "Only the man in green speaks quietly; the king listens." + SPK, 2)
M('A23a', "In the walled square long mats are spread with bread, roasted meat, figs and jugs of water, and {ARAMS}, without weapons, sit and eat, while {ISR}, serve them. Wide view.", "They eat quietly; a woman sets down a basket of bread.")
M('A23b', "Seen from behind: {ARAMS}, without weapons, walk home through the open gate over green hills in the evening light; one turns and looks back. Wide view.")
# ===== 6:24-33 the siege
M('A24a', "{SAMARIA}, under a heavy winter sky, and round its foot from edge to edge the huge army camp of {ARAMS}. Very wide view.")
M('A25a', "In an empty market street {STARV}, stand round a man who weighs a few lumps of silver against a small, miserable heap of roots. {NOWRITE}. No coins. Medium-wide view.", "The man holds the balance; the others watch in silence." + SHUT)
M('A25b', "Close view: a clay oven gone cold, one empty clay bowl and a child's thin hand on its rim. {HANDS}: exactly one hand.")
M('A26a', "On {WALLTOP}, {JORAM}, walks past, wrapped in his robe, and below him in the street {WOMANW}, stretches out her arms toward him. {TWO}. {GRAVE}. Medium-wide view.", "The woman stretches out her arms; the king stops and looks down." + SHUT, 2)
M('A27a', "Close view of {JORAM}, bitter and helpless, looking down over the edge of the wall. {ONE}. Grey sky behind him.", "He speaks bitterly, looking down." + SPK, 1)
M('A28a', "Close view of {WOMANW}, accusing, her thin arm pointing to the side at someone outside the picture. {ONE}. {WALLBG}.", "She speaks with a broken voice, her arm stays stretched out." + SPK, 1)
M('A29a', "{WOMANW}, stands with an empty face, both arms round herself, and a few steps away a second woman in a grey shawl turns her face to the wall. {TWO}. {WALLBG}. Medium view.", "Both women stand still; one breathes heavily." + SHUT, 2)
M('A29b', "A dark, bare room: an empty cradle of wood stands beside a cold hearth in grey light. {NOPEOPLE}. {NOBLOOD}.", tag='D')
M('A30a', "On {WALLTOP}, {JORAM}, tears his dark-red robe open over his chest with both hands, and under it is seen coarse, dark sackcloth. {ONE}. {GRAVE}. Medium view, from below.", "He holds the open robe with both hands and breathes hard; the clothes stay as they are painted." + SHUT, 1)
M('A31a', "Close view of {JORAM}, his face twisted with anger, one hand lifted in an oath. {ONE}. Dark, stormy sky behind him.", "He speaks through almost closed lips, his hand lifted." + SPK, 1)
M('A32a', "In {EROOM}: {ELISHA_P}, sits on the floor among five {ELDERS}, and looks calmly toward the closed wooden door. Medium-wide view.", "He speaks quietly, looking at the door; the old men listen." + SPK)
M('A32b', "Two old men in worn robes press their shoulders against a closed plank door from inside; light falls through the cracks. {TWO}. Medium view.", "They lean against the door and hold it." + SHUT, 2)
M('A33a', "In the doorway of {EROOM}, stands {JORAM}, his robe torn, and leans on the arm of {OFFICER}; both look at {ELISHA_P}, who sits on the floor before them. {THREE}. {GRAVE}. Medium view.", "Only the king speaks, tired and bitter." + SPK, 3)
# ===== 7 the four lepers
M('B01a', "Close view of {ELISHA_P}, lifting his head, sure of every word, one hand raised. {ONE}. {NOHALO}. Bare mud-plastered wall behind him.", "He speaks firmly, his hand raised." + SPK, 1)
M('B01b', "Painted as a picture of what is to come, in warm morning light: before {GATES}, sacks of fine white flour and golden barley stand open on mats, and thin people crowd round them. {NOWRITE}. Medium-wide view.")
M('B02a', "Close view of {OFFICER}, mocking, one brow raised, his arms folded. {ONE}. Bare mud-plastered wall behind him.", "He speaks scornfully, his arms stay folded." + SPK, 1)
M('B02b', "{ELISHA_P}, looks straight and sadly at {OFFICER}, who stands before him with folded arms. {TWO}. {EROOM}. {GRAVE}. Medium view.", "Only the man in green speaks quietly." + SPK, 2)
M('B03a', "{LEPERS}, sit in the dust outside {GATES}, which is shut, in cold evening light. Exactly four people. Medium-wide view.", "They sit huddled and still; one lifts his head and speaks." , 4)
M('B04a', "Close view of two of the outcasts, wrapped in ragged cloths, looking at one another over the cloths before their mouths; one points with a bandaged hand into the dark. {TWO}. A pale stone wall behind them.", "One points with his bandaged hand; the other nods slowly.", 2)
M('B05a', "Twilight: seen from behind, {LEPERS}, walk close together over an empty plain toward the far, small fires of a great camp. Exactly four people. Wide view.", "They walk slowly on, seen from behind the whole time.", 4)
M('B05b', "{LEPERS}, stand at the edge of {ACAMP}. Exactly four people, nobody else. Wide view.", "They stand and look; the small fires flicker.", 4)
M('B06a', "Night in the camp: {ARAMS}, start up from their fires and stare in terror at the dark hills, hands at their ears. {NOBLOOD}. Medium-wide view.", "They stare into the dark and breathe fast, each on his place.")
M('B06b', "A black night sky over bare hills, torn by wind and dust, as if an unseen army rushed over them; only clouds and dust, no figures and no shapes. {EMPTY}. Very wide view.", tag='I')
M('B07a', "Seen from behind, {ARAMS}, run away in wild panic over a dark plain, throwing off cloaks and shields. {NOBLOOD}. Wide view.", "They run on, away from us.")
M('B07b', "{ACAMP}: in front an overturned stool, a pot still steaming, and a loaf of bread just broken. {NOPEOPLE}. Medium-wide view.")
M('B09a', "Inside a dark-green tent by firelight {LEPERS}, their face cloths pulled down, sit among silver cups and heaps of fine clothes, bread in their hands, and suddenly look at each other, ashamed. Exactly four people. {GRAVE}. Medium view.", "They stop eating and look at one another." + SHUT, 4)
M('B12a', "At night in {PALACE}: {JORAM}, a cloak over his shoulders, stands among three sleepy servants and warns them with a lifted finger. {FOUR}. A few small, flat, open clay lamps on the floor. Medium view.", "Only the king speaks, suspicious, his finger lifted." + SPK, 4)
M('B13a', "Close view of a servant of about fifty with a grey beard and hollow cheeks, in a brown tunic, giving advice with an open hand. {ONE}. {PALBG}.", "He speaks calmly, his open hand before him." + SPK, 1)
M('B14a', "Two {CHARA}, with thin horses, each with one driver, roll out through {GATES}, in the grey dawn. Exactly two chariots. Wide view.")
M('B15a', "A long road down to a river valley, strewn from end to end with cloaks, shields, bronze helmets and bundles; far away two small chariots follow it. Morning light. Very wide view.")
M('B16a', "In bright morning light a huge crowd of {STARV}, pours out of {GATES}, and runs laughing and weeping toward us over the plain, baskets and sacks in their hands. Wide view.", "The crowd hurries on toward us.")
M('B16b', "Close view: a hungry child of about seven bites into a flat loaf of bread, eyes shut with happiness, crumbs on the cheeks. {ONE}. Blurred crowd colours behind.", "The child chews slowly with closed eyes.", 1, 'D')
M('B16c', "Close view: two thin hands plunge into an open sack of fine white flour. {HANDS}: exactly two hands.")
M('B20a', "In the dark, square gateway {OFFICER}, stands with outstretched arms and tries to hold back an endless crowd of {STARV}, that surges toward him, sacks lifted. {NOBLOOD}. Medium view.", "He holds his arms out against the crowd, which presses close.")
M('B20b', "Close view of the dusty ground of a gateway after the crowd has passed: one dented, plain round bronze cap lies there among spilt grains of barley. {NOPEOPLE}. {NOBLOOD}.")
# ===== 8:1-6 the woman from Shunem
M('C01a', "{ELISHA_P}, stands before {SHUNAM}, and her grown son of about ten, and points into the distance, warning them. {THREE}. {HILLBG}. Medium view.", "Only the man speaks, his arm stretched out; the others listen." + SPK, 3)
M('C02a', "{SHUNAM}, her son and two servants with a loaded donkey walk along a dusty road toward a flat, green plain by the sea. {FOUR}. Seen from behind. Wide view.")
M('C02b', "Cracked, dry earth, a dead fig tree and an empty village on a brown hill under a white sky. {EMPTY}. Very wide view.")
M('C03a', "{SHUNAM}, older now, with some grey hair, stands before a stone farmhouse where strangers sit at the door, her own house, and looks at it. {HILLBG}. {GRAVE}. Medium-wide view.", "She stands still and looks at the house." + SHUT)
M('C04a', "In {PALACE}: {JORAM}, leans forward on his throne, curious, and listens to {GEHAZI}, who stands at a distance before him and tells a story with lifted hands. {TWO}. Medium view.", "Only the standing man speaks; the king listens." + SPK, 2)
M('C05a', "In {PALACE}: {SHUNAM}, enters with her son, a youth of about sixteen, and {GEHAZI}, in the foreground, swings round and points at them with both hands. {THREE}. Medium view.", "He points at them; the woman and the youth stand still." + SHUT, 3)
M('C06a', "In {PALACE}: {JORAM}, on his throne gives an order with a stretched-out hand to an officer in a dark-yellow tunic; {SHUNAM}, before him folds her hands in thanks. {THREE}. Medium view.", "Only the king speaks; the woman stands with folded hands." + SPK, 3)
M('C06b', "Golden evening: {SHUNAM}, and her son, a youth of about sixteen, walk through ripe barley toward their own stone farmhouse. Seen from behind. {TWO}. Wide view.", "They walk slowly on through the barley, seen from behind.", 2)
# ===== 8:7-15 Hazael
M('C07a', "{ELISHA_P}, seen from behind, stands alone with his staff on a rise and looks at {DAMASC}. {ONE}. Wide view.", "He stands and looks; his mantle hangs still.", 1)
M('C08a', "{BENHADAD}, lies sick in a wide bed with dark-red covers, sweating, propped on cushions, and speaks to {HAZAEL}, who stands beside the bed with bowed head. {TWO}. {AHALL}. Medium view.", "Only the sick king speaks, weakly; the other listens." + SPK, 2)
M('C09a', "A caravan of very many camels, all heavily loaded with bundles, chests and jars, comes one behind the other out of the gate of {DAMASC}. {NOWRITE}. Seen from the side. Very wide view.", "The camels walk slowly on in side view.")
M('C09b', "{HAZAEL}, stands before {ELISHA_P}, his hand on his heart, smooth and polite; behind him, out of focus, kneeling camels. {TWO}. {AROAD}. Medium view.", "Only the man in the plum-coloured robe speaks." + SPK, 2)
M('C10a', "Close view of {ELISHA_P}, answering slowly, as if every word were heavy. {ONE}. {NOHALO}. {AROAD}.", "He speaks slowly." + SPK, 1)
M('C11a', "Close view from the side: {ELISHA_P}, on the left, and {HAZAEL}, on the right, face to face; the older looks at the other without blinking, and the other's eyes begin to turn away. {TWO}. {GRAVE}. {AROAD}.", "Both stand motionless; the man on the right lowers his eyes." + SHUT, 2)
M('C11b', "Close view of {ELISHA_P}, his face wet with silent tears, his mouth closed. {ONE}. {NOHALO}. {AROAD}.", "He stands still and breathes heavily; his face stays exactly as it is painted." + SHUT, 1)
M('C12a', "Far across a dark plain, under a red sky, the fortress towns of Israel burn on their hills, one behind the other. {EMPTY}. {NOBLOOD}. Very wide view.")
M('C12b', "An open, empty doorway of a stone house at dusk, on the threshold a child's small wooden cart, smoke in the sky. {NOPEOPLE}. {NOBLOOD}.", tag='D')
M('C13a', "Close view of {HAZAEL}, pretending humility, his head bowed, but his light-grey eyes suddenly awake. {ONE}. {AROAD}.", "He speaks softly; his eyes lift slowly." + SPK, 1)
M('C14a', "{HAZAEL}, bends over {BENHADAD}, who lies in his bed, and tells him something with a smooth face. {TWO}. {AHALL}. Medium view.", "Only the man in the plum-coloured robe speaks; the sick man listens." + SPK, 2)
M('C15a', "Close view: two hands with plum-coloured sleeves press a thick, grey cloth down into a wide clay basin of water. {HANDS}: exactly two hands.")
M('C15b', "Dim night: {HAZAEL}, seen from behind, stands at the foot of a dark bed with a dripping, thick cloth in his hands. {ONE} is seen; the bed lies in shadow and nobody can be made out in it. {AHALL}. Medium view.")
M('C15c', "{HAZAEL}, sits on the throne of Aram in {AHALL}, the tall, plain, cone-shaped red felt cap of the king on his head, his hands on the arms of the seat, his face cold. {ONE}. {NOWRITE}. Medium view.", "He sits still and looks straight ahead." + SHUT, 1)
# ===== 8:16-29 Judah
M('C16a', "{KJUDAH}, sits on a low throne of dark wood against a plain wall of golden limestone, seen from the side, a gold cup in his hand. {ONE}. {NOWRITE}. Medium view.", "He sits still, the cup in his hand." + SHUT, 1)
M('C18a', "{KJUDAH}, stands beside a proud, grown queen of about thirty-five in an ankle-length dark-purple robe with a gold band in her black hair before a shrine with smoking incense bowls. {TWO}. {NOWRITE}. {GRAVE}. Medium view.", "Both stand still; thin smoke rises from the bowls.", 2)
M('C19a', "Deep night over a sleeping walled city on a hill, and in one single small, square window high up burns the quiet light of one small clay lamp. No people are seen. {NOWRITE}. Very wide view.")
M('C25a', "A very young, grown king of about twenty-two with a thin black beard and a plain gold circlet, in a dark-green robe that is too heavy for him, walks up the steps to a dark wooden throne, seen from behind. {ONE}. Plain wall of golden limestone. Medium view.")
M('C28a', "A dusty battlefield before a walled town on a broad hill: far off {ARAMS}, and {SOLDI}, in long lines against each other under a dark sky. {NOBLOOD}. Very wide view.")
M('C28b', "Two {SOLDI}, support {JORAM}, who presses one hand to his bandaged shoulder, beside a wooden chariot. {THREE}. {NOBLOOD}. {GRAVE}. Dusty plain behind them. Medium view.", "The two men hold the king upright; he breathes heavily." + SHUT, 3)
M('C29a', "{JORAM}, lies on a low bed, his shoulder bandaged with clean linen, and a very young, grown king with a thin black beard, a plain gold circlet and a dark-green robe sits beside him. {TWO}. {PALBG}. {NOBLOOD}. Medium view.", "Both are silent; the young king looks at the wounded one." + SHUT, 2)
notes = ["Text: 2 Kings 6:1-33; 7:1-7, 9, 12-16, 20; 8:1-16, 18-19, 25, 28-29; one beat per verse, every verse whole, cut from the BSB by program. A lite unit (tier 2, 720p clips).",
 "LEFT OUT: 7:8 (the four eat and hide silver and clothing, seen in the picture of 7:9), 7:10-11 (their report at the gate and in the palace), 7:17-19 (the officer's death and the prophecy told a second time; 7:20 says it), 8:17 (the age and years of Jehoram of Judah), 8:20-24 (the revolt of Edom and Libnah, Jehoram's death), 8:26-27 (Ahaziah's age, his mother Athaliah and his ways). 2 Chronicles 21-22 runs parallel and is not told here.",
 "Speakers: N narrator, ES Elisha, JO the king of Israel, BH Ben-hadad, HA Hazael, OF the officer, SP the sons of the prophets, SV servants of the kings, YS Elisha's servant, WO the woman on the wall, LE the four lepers, AR the Arameans, GE Gehazi.",
 "The king of Israel is not named in chapters 6 and 7; he is painted as Jehoram son of Ahab, in whose reign the book tells these events (3:1; 8:16) (I). Ben-hadad is painted as the same man as in 1 Kings 20 (the text does not say whether it is the same king). Elisha's servant in 6:15 is not named and is not painted as Gehazi (5:27).",
 "Still ids: A = chapter 6, B = 7, C = 8, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Sheets: REF-HAZAEL and REF-OFFICER-SAMARIA are new; Elisha and Jehoram of s06e02a, Ben-hadad of s06e01e, the woman of Shunem and Gehazi of s06e02b.",
 "6:28-29 is spoken in full and pictured only by the two mothers' faces and an empty cradle; nothing of the deed is shown. 7:20: the trampling is spoken; a crowd before him, then his cap on the ground. 8:12 is spoken in full; burning towns far off and an empty doorway stand for it, no victims. 8:15: the wet cloth in a basin and Hazael from behind; the act is not shown.",
 "6:17: the horses and chariots of fire have no drivers, because none are named. 7:3: the disease is covered with cloths and not shown. The silver is weighed, no coins."]
g = L('s06e02b') if os.path.exists('episodes/s06e02b/episode.json') else None
if g:
    for k in ('SHUNAM', 'GEHAZI'):
        src = {'SHUNAM': 'SHUNEM', 'GEHAZI': 'GEHAZI'}[k]; C[k] = g['characters'][src]
else: B['SHUNAM'] = "the woman of Shunem (waits for s06e02b)"; B['GEHAZI'] = "Gehazi (waits for s06e02b)"
finish(ID, "Chariots of Fire", "2 Kings 6-8 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from 2 Kings 6–8.", "The imagery is artistic interpretation."], a['style'], takes=2)
have = {f"b2ki{ {'A': 6, 'B': 7, 'C': 8}[s['id'][0]] }_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'}; ids = {b['id'] for b in author._beats}; print('beats without picture', sorted(ids - have), 'pictures without beat', sorted(have - ids))
