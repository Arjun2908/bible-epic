#!/usr/bin/env python3
"""Builds episodes/s06e01c/episode.json (1 Kings 16:29-33, 17-18: Ahab, Elijah, the widow of Zarephath, Mount Carmel). Run from the repo root. Lite unit (art_mode).
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e01c'; j = L('s04e02b'); e8 = L('s08e05a')
C = {'ELIJAH': e8['characters']['ELIJAH']}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('AHAB', 'Ahab king of Israel', 'REF-AHAB', 'am_adam -1', "Ahab king of Israel, a heavy, thickset man of about fifty with olive skin, a broad, fleshy face with a double chin, a thick bulbous nose, small, restless, dark eyes with heavy bags under them and sulky lips, short black-grey hair in tight, oiled ringlets that end at his ears, and a thick, square-cut, artificially curled black-grey beard in stiff rows to the top of his chest, wearing a tall, rounded, dark-blue felt cap with a golden band round it, an ankle-length robe of deep emerald-green wool with a wide golden fringe wound across it and heavy golden bracelets")
CH('JEZEBEL', 'Jezebel', 'REF-JEZEBEL', 'bf_isabella -1', "Jezebel the queen, a Phoenician woman of about thirty-five with fair olive skin, a cold, beautiful, narrow face with high arched black brows, long green eyes lined with black paint, a thin, straight nose and thin red lips, black hair braided high on the head under a narrow golden diadem, long golden earrings, wearing an ankle-length, long-sleeved, high-necked dress of deep purple with a broad golden collar")
CH('OBADIAH', 'Obadiah', 'REF-OBADIAH-STEWARD', 'am_liam', "Obadiah, the steward of the palace, a slim Israelite man of about forty-five with olive-brown skin, a thin, kind, worried face with a long nose, hollow cheeks and gentle hazel eyes, short, straight, greying brown hair and a short, straight, greying brown beard, wearing an ankle-length robe of plain slate-blue wool with a black woven belt and leather sandals")
CH('WIDOWZ', 'the widow of Zarephath', 'REF-WIDOW-ZAREPHATH', 'af_bella', "the widow of Zarephath, a gaunt Phoenician woman of about thirty with pale olive skin, a thin, tired, gentle face with large grey-brown eyes, hollow cheeks and cracked lips, dark-blond hair under a faded brown linen head scarf, wearing a worn, patched, ankle-length long-sleeved dress of undyed grey wool")
CH('SONZ', "the widow's son", 'REF-SON-ZAREPHATH', '', "the widow's son, a thin boy of about six with pale olive skin, large grey-brown eyes and tousled dark-blond hair, wearing a knee-length, long-sleeved, patched tunic of undyed cream wool")
B = {n: j['blocks'][n] for n in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'ISR', 'GRAVE']}
B.update({
 "PALACE": "a hall in the palace of Samaria with plain walls of smooth, dressed cream-coloured stone, small panels of carved ivory, square wooden pillars and a low throne of dark wood inlaid with ivory; no arches, no windows, no round columns",
 "PALBG": "Behind there is only a plain wall of cream-coloured stone, out of focus",
 "DRY": "a parched land: cracked, grey-brown earth, dead bushes and leafless trees under a hard, white, cloudless sky",
 "DRYBG": "Behind there are only bare, dry, brown hills under a hazy, dusty, pale-ochre sky, painted with visible brushstrokes, out of focus",
 "CHERITH": "a narrow, deep, rocky ravine of brown and ochre stone, with a small clear brook running over stones between a few green bushes",
 "GATEZ": "the plain, square gateway of a small walled Phoenician coast town of pale stone; no towers, no arches, no domes",
 "KITCHEN": "a small, poor, dim room with plastered mud-brick walls, a clay oven on the floor, one large clay flour jar and one small clay oil jug; no windows, no pictures",
 "KITBG": "Behind there is only a dim, plain, plastered wall, out of focus",
 "UPPER": "a small, plain, whitewashed upper room on a roof with one low wooden bed, a stool and a clay lamp; no pictures",
 "CARMEL": "the broad, rocky, green-brown top of Mount Carmel, high above a wide plain on one side and the blue sea on the other",
 "CARBG": "Behind there are only rocks, low bushes and the open sky, out of focus",
 "BAALP": "prophets of Baal, shaven-headed, clean-shaven men in long, fringed robes of dark red and black",
 "BALTAR": "a high, square altar of smooth, dark dressed stone with cut wood stacked on it and no fire",
 "ALTAR12": "a low, rough, waist-high altar built of only twelve very large, unhewn boulders in two layers, six below and six on top of them, so that from in front only three huge boulders are seen side by side in the lower layer and three in the upper layer; no small stones, no bricks, no steps",
 "TRENCH": "a shallow trench dug all round it in the bare earth",
 "SERVANT": "his servant, a wiry young man of about twenty with curly black hair and a thin black beard, in a knee-length tunic of plain ochre wool",
 "PROPHS": "bearded Israelite men of all ages in plain tunics and rough hair mantles",
})
VO = {k: v for k, v in {'EL': C['ELIJAH']['voice'], 'AH': C['AHAB']['voice'], 'OB': C['OBADIAH']['voice'], 'WI': C['WIDOWZ']['voice'], 'G': 'bm_george -2', 'PE': 'am_eric', 'BP': 'am_fenrir', 'SE': 'am_puck'}.items()}
K = lambda c, d: {('1KI', c, v): s for v, s in d.items()}
SP = {**K(17, {1: 'EL', 3: 'G', 4: 'G', 9: 'G', 10: 'EL', 11: 'EL', 12: 'WI', 13: 'EL', 14: 'EL', 18: 'WI', 19: 'EL', 20: 'EL', 21: 'EL', 23: 'EL', 24: 'WI'}),
      **K(18, {1: 'G', 5: 'AH', 7: 'OB', 8: 'EL', 9: 'OB', 13: 'OB', 14: 'OB', 15: 'EL', 17: 'AH', 18: 'EL', 19: 'EL', 21: 'EL', 22: 'EL', 23: 'EL', 24: ['EL', 'PE'], 25: 'EL', 26: 'BP', 27: 'EL', 30: 'EL', 31: 'G', 34: 'EL', 36: 'EL', 37: 'EL', 39: 'PE', 40: 'EL', 41: 'EL', 43: ['EL', 'SE', 'EL'], 44: ['SE', 'EL']})}
SKIP = {('1KI', 18, 10), ('1KI', 18, 11), ('1KI', 18, 12)}
beats([('1KI', 16, 29, 33), ('1KI', 17, 1, 24), ('1KI', 18, 1, 46)], SP, SKIP)
END = " Everything else in the picture is a still painting and stays exactly as it is painted."
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people'}
def V(i, prompt, motion, n=0, tag='T'):       # n = exact number of people, 0 = a crowd or none
    S(i, prompt, motion + (f" Exactly {NUM[n]} from beginning to end; nobody enters the picture." if n else " Nobody enters the picture.") + END, tag)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
SHUT = " Lips stay closed; the face stays as serious as it is painted."
SAY = " The lips barely part: the mouth never opens wide and no teeth show."
SH = "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times, the whole head with some space above it in both. The hands are empty, the lips are closed. {SHEETBG}."
for k in ('AHAB', 'JEZEBEL', 'OBADIAH', 'WIDOWZ', 'SONZ'): REF(C[k]['ref'][5:-4], SH % k)

# ===== 1 Kings 16:29-33
V('A29a', "In {PALACE}: {AHAB}, sits on the low throne, one hand on its arm, and looks at us, proud and uneasy. {ONE}. Medium view.", "He sits still and slowly lifts his chin." + SHUT, 1)
P('A30a', "{EMPTY}. The new city of Samaria on top of a round green hill: a strong wall of pale stone with low flat roofs behind it, evening light, a dark cloud above. Very wide view.")
V('A31a', "In {PALACE}: {JEZEBEL}, stands beside the throne on which {AHAB}, sits, one hand laid on his shoulder, and looks down on him with a thin smile, lips closed. {TWO}. Medium view.", "She keeps her hand on his shoulder and slowly turns her eyes to us; he looks up at her." + SHUT, 2)
P('A32a', "{NOPEOPLE}. In a dark stone temple hall stands a bronze statue of a striding man with a tall pointed cap and one raised empty fist, on a high block; before it a smoking altar of dark stone. {NOWRITE}. Wide view.")
V('A33a', "At dusk before the plain, windowless wall of a stone building without any columns {AHAB}, kneels at a smoking altar with lifted hands, and behind him a crowd of {ISR}, kneels too, seen from behind; beside the altar stands one tall, plain wooden pole. {GRAVE}. Wide view.", "They kneel still; the thin smoke rises straight up.")
# ===== 17 the drought, the brook
V('B01a', "In {PALACE}: {ELIJAH}, stands upright in his shaggy mantle before the throne, one arm raised with a pointing hand, and speaks to {AHAB}, who has started up from his seat. {TWO}. Medium-wide view.", "Elijah speaks with his arm raised; Ahab stands frozen." + SAY, 2)
V('B01b', "Portrait of the face of {ELIJAH}, his fierce, clear eyes fixed on someone outside the picture, speaking. {ONE}, only one head and one pair of shoulders. {PALBG}.", "He speaks a few hard words; his eyes do not move." + SAY, 1)
P('B01c', "{EMPTY}. {DRY}. A dead tree in front. Very wide view.")
V('B02a', "On a hill road at night {ELIJAH}, stops and lifts his head, listening, under countless stars. {ONE}. {NOHALO}. Medium view.", "He stands still and listens with lifted head." + SHUT, 1)
P('B03a', "{EMPTY}. {CHERITH}. Morning light. Wide view.")
V('B04a', "In the ravine {ELIJAH}, kneels at a small clear brook and drinks from his cupped hands. {ONE}. Medium view.", "He lifts his cupped hands to his mouth and drinks; the brook runs quietly over the stones.", 1)
V('B05a', "Seen from high above: {ELIJAH}, small, climbs down with a plain staff into {CHERITH}. {ONE}. Very wide view.", "He takes slow steps down the path.", 1)
V('B06a', "On a rock beside the brook two big black ravens have just landed, one with a piece of flat bread and one with a piece of dark cooked meat in its beak, in front of {ELIJAH}, who sits and holds out his open hand. {ONE}. Dawn light. Medium view.", "The two ravens stand on the rock and lower their heads; the man holds out his hand and does not move. Exactly two birds from beginning to end.", 1)
V('B06b', "Close view: a black raven holds a piece of flat bread in its beak; behind it, out of focus, brown rock and evening light. {NOPEOPLE}.", "The bird turns its head a little and stands still.")
V('B07a', "{ELIJAH}, stands in the dry bed of a brook between hot stones and cracked mud and looks up at an empty, hot, pale-yellow sky, painted with visible brushstrokes. {ONE}. Medium-wide view.", "He looks up at the sky and slowly lowers his head." + SHUT, 1)
# ===== the widow
V('B08a', "Portrait of the face of {ELIJAH}, listening with closed eyes, his hair and beard dusty. {ONE}, only one head and one pair of shoulders. {DRYBG}. {NOHALO}.", "He opens his eyes slowly and looks ahead." + SHUT, 1)
V('B09a', "Seen from behind, {ELIJAH}, walks with a plain staff along a dry coast road toward a small walled town by the sea. {ONE}. Very wide view.", "He walks slowly on, away from us, seen from behind the whole time." + AIR, 1)
V('B10a', "Before {GATEZ}, {WIDOWZ}, bends down and gathers a few dry sticks; on the left {ELIJAH}, dusty and tired, leans on his staff and calls to her. {TWO}. Medium-wide view.", "He speaks and holds out one hand; she straightens up with the sticks in her arm and looks at him." + SAY, 2)
V('B11a', "{WIDOWZ}, half turned to go, stops and looks back over her shoulder, a few dry sticks in her arm. {ONE}. A plain pale stone wall behind her, out of focus. Medium close view.", "She stands still and looks back." + SHUT, 1)
V('B12a', "Portrait of the face of {WIDOWZ}, speaking quietly without hope, her eyes wet but no tears falling. {ONE}, only one head and one pair of shoulders. A plain pale stone wall behind.", "She speaks quietly and lowers her eyes." + SAY, 1)
P('B12b', "Close view from above into a large clay jar: only one handful of pale flour lies on its dark bottom. {NOPEOPLE}.")
P('B12c', "In {KITCHEN}: {SONZ}, sits alone on a mat, thin and quiet, his arms round his knees, and looks toward the door. {ONE}. Medium view.")
V('B13a', "Before a plain pale stone wall {ELIJAH}, on the left speaks gently to {WIDOWZ}, on the right, one hand held out to her, palm down. {TWO}. {NOHALO}. Medium view.", "He speaks gently, his hand still; she listens and lifts her eyes to him." + SAY, 2)
V('B15a', "In {KITCHEN}: {WIDOWZ}, kneels and lays a small round cake of bread on the hot clay oven, the firelight on her face. {ONE}. Medium view.", "She presses the small cake flat with her hand; the low fire glows." + SHUT, 1)
V('B15b', "In {KITCHEN}: {ELIJAH}, {WIDOWZ}, and {SONZ}, sit round a mat with flat bread and eat together by lamplight. {THREE}. Medium view.", "The boy bites into his bread; the two others look at him." + EYES, 3)
V('B16a', "Close view: a woman's thin hands scoop white flour with a small wooden bowl out of a large clay jar that is full to the rim. {HANDS}: exactly two hands.", "The hands lift the bowl of flour slowly out of the jar; the jar stays full.")
P('B16b', "Close view: a thin golden thread of oil runs from a small, plain clay jug into a wooden bowl, in warm lamplight. {NOPEOPLE}.")
V('B17a', "In {KITCHEN}, dim: {WIDOWZ}, sits on the floor and holds {SONZ}, who lies limp in her arms with closed eyes, her cheek against his forehead. {TWO}. Medium view.", "She rocks him very slowly; he lies quite still." + SHUT, 2)
V('B18a', "Portrait of the face of {WIDOWZ}, looking up in anguish and speaking. {ONE}, only one head and one pair of shoulders. {KITBG}.", "She speaks with a breaking voice." + SAY, 1)
V('B19a', "{ELIJAH}, seen from behind, goes up a narrow outer stairway of mud brick, away from us, toward a small room on the roof, and carries {SONZ}, whose head with closed eyes lies on his shoulder, turned to us. {TWO}. Evening light. Medium-wide view.", "Seen from behind the whole time, he takes one slow step up and holds the boy close." + SHUT, 2)
V('B20a', "In {UPPER}: {ELIJAH}, kneels beside the bed on which {SONZ}, lies still under a blanket up to his chest, and cries out in prayer with lifted face and hands. {TWO}. {NOHALO}. Medium view.", "He prays with lifted hands; the boy lies quite still." + SAY, 2)
P('B21a', "In {UPPER}, by the light of one lamp: {ELIJAH}, fully dressed, leans over the low bed, his arms on both sides of {SONZ}, who lies fully dressed under a blanket, and bows his head low over him in prayer. {TWO}. {NOHALO}. Wide view from the door.")
V('B22a', "Close view of {SONZ}, on a pillow in lamplight, his eyes just opened, a first colour in his cheeks, looking up in wonder. {ONE}.", "He blinks slowly and breathes in." + SHUT, 1)
V('B23a', "In {KITCHEN}: {ELIJAH}, sets {SONZ}, down before {WIDOWZ}, who has fallen to her knees and holds out both arms to the boy. {THREE}. Warm light. Medium view.", "The boy steps into his mother's arms and she closes them round him; Elijah stands still.", 3)
V('B24a', "Close view of {WIDOWZ}, the head of the boy against her neck, looking up with shining, certain eyes and speaking. {TWO}. {KITBG}.", "She holds the boy and speaks a few quiet words." + SAY, 2)
# ===== 18:1-19 Obadiah
V('C01a', "On a dry hill at sunrise {ELIJAH}, stands and listens with lifted head, his mantle over one shoulder. {ONE}. {DRYBG}. {NOHALO}. Medium view.", "He listens and nods once." + SHUT, 1)
P('C02a', "A street in Samaria in famine: thin people in {ISR}, clothes sit along a wall beside empty jars, a starved dog lies in the dust. {GRAVE}. Wide view.")
V('C03a', "In {PALACE}: {OBADIAH}, stands with bowed head before {AHAB}, who sits on the throne. {TWO}. Medium view.", "Ahab speaks with a wave of his hand; Obadiah bows a little lower." + SAY, 2)
V('C04a', "In a dark cave by the light of one lamp {OBADIAH}, hands flat bread and a water skin to many {PROPHS}, who sit crowded on the ground. Medium-wide view.", "Obadiah gives a bread into a stretched-out hand; the others sit still and look at him.")
V('C05a', "{AHAB}, stands beside two thin horses at a dried-up spring and pokes the cracked mud with his foot, displeased. {ONE}. {DRYBG}. Medium view.", "He looks down at the dry mud; the horses hang their heads." + SHUT, 1)
P('C06a', "{DRY}. From a fork in the road one heavy man in an emerald-green robe and a dark-blue cap goes to the left and one man in a slate-blue robe goes to the right, both small, seen from behind, far apart. {TWO}. Very wide view from above.")
V('C07a', "On a dry road {OBADIAH}, has fallen on his face in the dust before {ELIJAH}, who stands leaning on his staff. {TWO}. Medium-wide view.", "Obadiah lifts his head a little from the ground; Elijah looks down at him." + SHUT, 2)
V('C08a', "{ELIJAH}, looks down and speaks, one hand pointing back along the road. {ONE}. {DRYBG}. {NOHALO}. Medium close view.", "He speaks briefly, his arm still." + SAY, 1)
V('C09a', "{OBADIAH}, on his knees, holds up both empty hands and pleads, his face full of fear. {ONE}. {DRYBG}. Medium close view.", "He pleads with lifted hands." + SAY, 1)
P('C13a', "At night a line of {PROPHS}, seen from behind, slips into the black mouth of a cave in a rocky hillside; a man in a slate-blue robe holds a small lamp for them. Wide view.")
V('C15a', "{ELIJAH}, lays one hand on the shoulder of {OBADIAH}, who has stood up, and speaks firmly. {TWO}. {DRYBG}. {NOHALO}. Medium view.", "He keeps his hand on the shoulder and speaks; Obadiah breathes out and nods." + SAY, 2)
V('C17a', "On a dry plain {AHAB}, on the left stands before his chariot and points a finger at {ELIJAH}, who stands on the right like a rock, both hands on his staff. {TWO}. Medium-wide view.", "Ahab speaks and keeps his finger pointed; Elijah does not move." + SAY, 2)
V('C18a', "Portrait of the face of {ELIJAH}, answering the king without fear. {ONE}, only one head and one pair of shoulders. {DRYBG}. {NOHALO}.", "He speaks hard, slow words." + SAY, 1)
P('C19a', "At a long table in a rich hall {JEZEBEL}, sits at the head, and along both sides sit {BAALP}, eating from golden dishes. {NOWRITE}. Lamplight. Wide view.")
# ===== Carmel
V('D20a', "From all sides long lines of {ISR}, small and many, climb up to {CARMEL}. Morning. Very wide view.", "The long, far lines move slowly upward.")
V('D21a', "On {CARMEL}: {ELIJAH}, stands alone on a rock in front of a huge, silent crowd of {ISR}, and calls to them with one hand stretched out. {NOHALO}. Wide view.", "He calls to them; the crowd stands silent and does not move." + SAY)
V('D21b', "Close view of five Israelites in a crowd, men and women, who look down or away in silence. Exactly five people. {CARBG}. {GRAVE}.", "Nobody speaks; one woman lowers her eyes." + SHUT, 5)
V('D22a', "{ELIJAH}, stands alone on the left; on the right, in a long, dark row, stand very many {BAALP}, all facing him. {CARMEL}. Wide view.", "Elijah speaks with one open hand; the men in the row stand still." + SAY)
V('D23a', "Two brown bulls stand side by side on ropes, each held by one Israelite herdsman, on a rocky mountain top; behind them stacks of cut wood. {TWO}. {CARBG}. Medium view.", "The two bulls stand still; one flicks its ear.", 2)
V('D24a', "A crowd of {ISR}, call out their consent with lifted hands toward someone on the left outside the picture. {CARBG}. Medium view.", "They call out, each in his place, and lower their hands.")
V('D25a', "{ELIJAH}, with a short, open gesture of one hand offers {BAALP}, three of them near him, the first turn; a brown bull on a rope stands between them. {CARBG}. {GRAVE}. Medium view.", "Elijah speaks; the three men look at one another." + SAY)
V('D26a', "Round {BALTAR}, dance and leap about twenty {BAALP}, their arms thrown up, in hot morning light. {NOBLOOD}. {CARBG}. Wide view.", "They leap and sway round the altar with raised arms. No fire and no smoke appears.")
V('D26b', "Close view of three {BAALP}, shouting up at an empty, burning blue sky with hoarse, desperate faces. {THREE}.", "They shout up at the sky; the sky stays empty.", 3)
V('D27a', "{ELIJAH}, sits on a rock at noon, one hand behind his ear as if listening, and calls out in bitter mockery. {ONE}. {CARBG}. {NOHALO}. Medium view.", "He holds his hand behind his ear and calls out a few words." + SAY, 1)
P('D28a', "{BAALP}, exhausted, stagger round {BALTAR}, short knives and lances held high in their hands, their robes torn, dark against a low red sun. {NOBLOOD}, no one is hurt in the picture. Wide view.")
P('D29a', "Late afternoon: {BAALP}, lie and kneel worn out on the ground round {BALTAR}, on which the wood lies cold; no smoke. Silent sky. {NOBLOOD}. Wide view.")
V('D30a', "{ELIJAH}, waves a crowd of {ISR}, nearer with both arms; before him lies a small, ruined altar of rough stones, scattered in the grass. {NOHALO}. Medium-wide view.", "He beckons with both arms; the people in front come one step nearer.")
P('D31a', "Exactly twelve rough, unhewn field stones lie on bare earth in two straight rows, six in the back row and six in the front row, a clear gap between each. {NOPEOPLE}. Evening light. View from above.")
V('D31b', "{ELIJAH}, lifts one very large, rough, unhewn boulder in both arms onto a row of three other huge, rough boulders that stand close together on the bare ground: the beginning of an altar. No bricks, no cut stones, no wall. {ONE}. {CARBG}. Medium view.", "He leans against the big upper boulder and holds it steady with both hands; no stone moves." + SHUT, 1)
P('D32a', "{ALTAR12}, with {TRENCH}. {NOPEOPLE}. On a bare mountain top in evening light. Medium view.")
V('D33a', "{ELIJAH}, lays split wood on {ALTAR12}. {ONE}. {CARBG}. Medium view.", "He lays one piece of wood on the others." + SHUT, 1)
V('D34a', "Four Israelite men pour water from four big clay waterpots over {ALTAR12}, stacked with wood and covered pieces of an offering. {NOBLOOD}. Exactly four men. {CARBG}. Medium view.", "The water pours steadily from the four pots and runs down over the stones.", 4)
P('D35a', "Low, near view of the foot of {ALTAR12}: water streams down over the huge wet boulders into a narrow, shallow trench, only as wide as a man's forearm is long, that is dug close round the altar in bare earth and is now full of water to the brim. No pond, no river, no hillside. {NOPEOPLE}. {NOBLOOD}.")
V('D36a', "In the low evening light {ELIJAH}, stands alone on the left, at his full height from head to feet, and prays with lifted face and open hands; on the right beside him stands {ALTAR12}, only as high as his waist, dark with water, with a small pile of dripping wood on it; far behind, small, the silent crowd. {NOHALO}. No fire. Wide view.", "He prays, his hands still. No fire and no light appears." + SAY)
V('D37a', "Portrait of the face of {ELIJAH}, looking up and praying with burning longing. {ONE}, only one head and one pair of shoulders. Only evening sky behind. {NOHALO}.", "He speaks upward; his eyes stay natural." + SAY + EYES, 1)
V('D38a', "One immense, straight pillar of white-gold fire falls from the open sky onto the low stone altar, which vanishes in it; stones burst in the heat, steam rises from the trench. {FORMLESS}. The crowd far off falls back. {ELIJAH}, small, stands before it with lifted arms. Wide view.", "The pillar of fire stands and burns, streaming downward from the sky; steam rises. The small man stands still.")
P('D38b', "{NOPEOPLE}. Where the altar stood there is only a black, scorched, empty square of glowing earth and a dry, cracked trench round it; a last thin smoke. Dusk. Medium view.")
V('D39a', "A great crowd of {ISR}, all fallen on their faces on a mountain top, foreheads to the ground, in golden firelight from the left. {NOHALO}. Wide view.", "They lie with their faces to the ground; the golden light stays steady.")
P('D40a', "At dusk a long line of {BAALP}, their hands bound, is led down a dark mountainside by many {ISR}, toward a narrow river valley in deep shadow; all seen from behind, small. {NOBLOOD}. No weapons drawn. Very wide view.")
# ===== the rain
V('E41a', "At nightfall {ELIJAH}, points up the mountain and speaks to {AHAB}, who stands pale and shaken before him. {TWO}. {CARBG}. {NOHALO}. Medium view.", "Elijah speaks and keeps his arm still; Ahab listens." + SAY, 2)
V('E42a', "On the bare summit of a mountain high above the sea {ELIJAH}, sits crouched on the ground with both knees drawn up high, his arms round his shins and his head sunk down deep between his two knees, so that his face is hidden and only his wild grey-black hair is seen between the knees. {ONE}. Calm sea far below. {NOHALO}. Wide view.", "He crouches quite still; only his mantle stirs a very little.", 1)
V('E43a', "On a rocky edge high above a wide, calm, empty sea stands {SERVANT}, a hand over his eyes, and looks out. {ONE}. No cloud in the sky. Wide view.", "He looks out over the sea and slowly shakes his head.", 1, 'T')
P('E44a', "{EMPTY}. Over a vast, dark-blue evening sea under a clear sky rises one single tiny white cloud, no bigger than a man's hand, far away on the horizon. Very wide view.")
V('E44b', "{SERVANT}, out of breath, points back over his shoulder to the sea, and {ELIJAH}, has risen to his feet, his eyes alight. {TWO}. {NOHALO}. Medium view.", "The young man speaks and keeps his arm pointed; Elijah lifts his head." + SAY, 2)
P('E45a', "{EMPTY}. A wall of black storm clouds rolls in from the sea over a mountain and a dry plain, first heavy curtains of rain below it. Very wide view.")
V('E45b', "In pouring rain {AHAB}, drives a light two-wheeled wooden chariot with two brown horses across a dark plain, bent forward, his robe soaked. {ONE}. Side view. Medium-wide view.", "The horses gallop steadily on in side view; rain streaks across the picture.", 1)
V('E46a', "In storm and rain {ELIJAH}, runs barefoot along a muddy road, his mantle tucked into his leather belt, his hair flying, far ahead of a small chariot behind him. {NOHALO}. Wide view.", "He runs steadily on toward us; the small chariot stays far behind.")
P('E46b', "{EMPTY}. Rain falls on a cracked field; in the cracks water glitters, and the first tiny green blades stand in it. Close, low view.", 'I')

NOTES = ["Text: 1 Kings 16:29-33 and chapters 17 and 18, whole verses, one beat per verse, cut from the BSB by program. Left out: 16:1-28 and 16:34 (the kings from Baasha to Omri, Jericho) and 18:10-12 (Obadiah: how Ahab has searched every kingdom). 2 Chronicles 10-20 (named under 'also') is not told here: Jehoshaphat belongs to later units.",
 "Speakers: N narrator, EL Elijah, AH Ahab, OB Obadiah, WI the widow, G the LORD (17:3-4, 17:9, 18:1, 18:31), PE the people, BP the prophets of Baal, SE Elijah's servant.",
 "ELIJAH is the sheet of s08e05a, word for word. New sheets: REF-AHAB, REF-JEZEBEL, REF-OBADIAH-STEWARD (not the prophet Obadiah), REF-WIDOW-ZAREPHATH, REF-SON-ZAREPHATH. The text gives no looks (I). Later units of Kings reuse Ahab and Jezebel.",
 "17:21 'stretched himself out over the child three times' is shown as a man bowed over the bed, both fully dressed. 18:28 the cutting is spoken; in the picture knives are lifted, no blood. 18:40 the killing at the Kishon is spoken; the picture is a far line of prisoners going down into shadow. 18:4 and 18:13 the killing of the prophets by Jezebel is not pictured, only the rescue.",
 "Baal is a small-bodied bronze statue in a dark hall (16:32); no worship is shown as beautiful. 18:26-29 no fire and no smoke on his altar in any picture. 18:31 twelve stones (T). 18:38 the fire falls as fire only, formless; altar, wood, stones and water are gone afterwards (D38b).",
 "17:6 ravens, bread and meat (T). 18:44 the cloud is shown small (T). 18:46 he runs ahead of the chariot (T).",
 "Still ids: A = chapter 16, B = 17, C and D = 18:1-19 and 18:20-40, E = 18:41-46, then verse and letter; clips V-<still id>. Lite unit: 720p clips."]
finish(ID, "The God Who Answers by Fire", "1 Kings 16-18", C, B, VO, NOTES, ["Every spoken word is Scripture: from 1 Kings 16 to 18, in whole verses.", "The imagery is artistic interpretation."], j['style'].replace('The land of Canaan in the time of the judges, more than three thousand years ago', 'The kingdom of Israel in the time of Elijah, almost three thousand years ago'), takes=2)
