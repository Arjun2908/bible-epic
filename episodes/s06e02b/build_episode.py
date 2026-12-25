#!/usr/bin/env python3
"""Builds episodes/s06e02b/episode.json and layout.json (2 Kings 4-5, nearly complete; a LITE unit: 720p clips). Run from the repo root.
The motions of the clips are in motions.json (still id -> motion), written after the takes were chosen, for the pose that is painted."""
import sys, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e02b'; p = L('s06e02a')
C = {k: p['characters'][k] for k in ['ELISHA_P', 'JORAM']}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('GEHAZI', "Gehazi the servant of Elisha", 'REF-GEHAZI', 'am_eric', "Gehazi, a thin, quick Israelite man of about thirty with olive-brown skin, a long, narrow face with a pointed nose, a wide, thin-lipped mouth and restless, light-brown eyes, straight black hair cut short over the forehead and a sparse, short black beard, wearing a knee-length tunic of ochre-brown wool with a rope belt, a short grey cloak and leather sandals")
CH('SHUNEM', "the woman of Shunem", 'REF-SHUNAMMITE', 'bf_emma', "the woman of Shunem, a dignified, well-to-do Israelite woman of about thirty-eight with olive-brown skin, a long, fine face with a straight nose, dark, level eyebrows and calm, dark eyes, dark-brown hair pinned up under a cream-white linen head shawl with a narrow blue border, wearing an ankle-length, long-sleeved, high-necked dress of deep blue-green wool with a woven cream belt, and leather sandals")
CH('NAAMAN', "Naaman, commander of the army of Aram", 'REF-NAAMAN', 'am_onyx', "Naaman, the commander of the army of Aram, a tall, powerful, broad-shouldered Aramean man of about fifty with light-brown skin, a strong, proud face with a high-bridged nose, a deep crease between thick black eyebrows and dark eyes, shoulder-length, tightly waved black hair with grey at the temples bound with a plain bronze band and a full, square-cut, black beard with grey streaks, wearing an ankle-length, fringed robe of dark crimson wool with long sleeves, a wide leather belt with bronze plates and a dark-blue mantle over one shoulder, and high leather sandals")
B = {k: p['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'ISR', 'PALACE', 'PALBG', 'HILLBG', 'JORDR', 'SONSP']}
B.update({
 "WIDOW": "a poor Israelite widow of about thirty-five with a thin, tired face and dark hair under a black-brown head shawl, in a worn, patched, ankle-length dress of dark-grey wool",
 "SONS2": "her two sons, thin Israelite boys of about thirteen and ten with short black hair, in patched, knee-length tunics of undyed wool",
 "WROOM": "the only room of a poor house with bare walls of cracked mud plaster, an earth floor and one plank door",
 "JARS": "plain clay jars of many different shapes and sizes",
 "HUSB": "her husband, an old Israelite man of about seventy with a kind, sunburnt face, white hair and a short white beard, in an ankle-length tunic of brown wool",
 "BOY": "a boy of about six with short, dark, curly hair in a knee-length cream wool tunic",
 "SHOUSE": "a large, well-built farmhouse of pale fieldstone with a flat roof, an outside stair of stone and one small, new room on the roof",
 "UPROOM": "a small, plain, whitewashed upper room with a low wooden bed with a brown wool cover, a small table, one wooden chair and a small clay oil lamp; one small, square window",
 "SPOTS": "large, pale-white, dry patches of diseased skin lie on his forearms, hands and one cheek",
 "ARAMS": "Aramean soldiers and servants, men with curled black beards in knee-length, fringed tunics of blue and white wool with leather caps",
 "ARAMKG": "the king of Aram, a heavy man of about sixty with a long, curled, grey-black beard, a high cap of white felt with a gold band and an ankle-length, fringed robe of purple and white wool",
 "GIRL": "a young captive Israelite girl of about twelve with a gentle, serious face and dark hair in one long braid, in an ankle-length, long-sleeved, plain grey-brown servant's dress",
 "WIFE": "the wife of Naaman, an elegant Aramean woman of about forty-five with black hair pinned up and gold earrings, in an ankle-length, long-sleeved dress of dark-yellow wool with a fringed shawl",
 "EHOUSE": "a small, plain, flat-roofed house of rough fieldstone with one low plank door on a hillside",
 "SAMBG": "Behind there are only the terraced hills of Samaria with olive trees, out of focus: no other buildings",
 "CHAR": "two light, two-wheeled wooden chariots with bronze fittings, each drawn by two dark-brown horses",
 "SETS": "folded, costly garments in crimson, blue and white with fringes",
})
B["UPR2"] = B["UPROOM"]
VO = {"WI": "af_nicole", "ES": C['ELISHA_P']['voice'], "SN": "af_sky", "SH": "bf_emma", "GE": "am_eric", "BO": "af_sky", "HU": "bm_lewis -1", "SV": "am_liam", "GI": "af_heart", "AR": "am_fenrir -2", "JO": C['JORAM']['voice'], "MS": "am_liam", "NA": "am_onyx", "NS": "am_echo"}
K = lambda c, d: {('2KI', c, v): s for v, s in d.items()}
SP = {**K(4, {1: 'WI', 2: ['ES', 'ES', 'WI'], 3: 'ES', 4: 'ES', 6: ['WI', 'SN'], 7: 'ES', 9: 'SH', 10: 'SH', 12: 'ES', 13: ['ES', 'SH'], 14: ['ES', 'GE', 'GE'], 15: 'ES', 16: ['ES', 'SH', 'SH'], 19: ['BO', 'HU'], 22: 'SH', 23: ['HU', 'HU', 'SH'], 24: 'SH', 25: 'ES', 26: ['ES', 'SH'], 27: 'ES', 28: 'SH', 29: 'ES', 30: 'SH', 31: 'GE', 36: 'ES', 42: 'ES', 43: ['SV', 'ES', 'ES']}),
      **K(5, {3: 'GI', 5: 'AR', 6: 'AR', 7: 'JO', 8: 'ES', 10: 'MS', 11: 'NA', 12: 'NA', 13: 'NS', 15: 'NA', 16: 'ES', 17: 'NA', 18: 'NA', 19: 'ES', 20: 'GE', 21: 'NA', 22: 'GE', 23: 'NA', 25: ['ES', 'GE'], 26: 'ES', 27: 'ES'})}
beats([('2KI', 4, 1, 37), ('2KI', 4, 42, 44), ('2KI', 5, 1, 27)], SP)
MO = json.load(open(f'episodes/{ID}/motions.json')) if os.path.exists(f'episodes/{ID}/motions.json') else {}
HOLD = " Everything else in the picture is a still painting and stays exactly as it is painted. Nobody enters the picture and nobody leaves it."
def P(i, prompt, tag='T'): S(i, prompt, MO[i] + HOLD if i in MO else '', tag, dur=5)

REF('REF-GEHAZI', "Character reference sheet of {GEHAZI}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His whole head and his feet are in the picture. His hands are empty, his lips are closed. {SHEETBG}.")
REF('REF-SHUNAMMITE', "Character reference sheet of {SHUNEM}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. Her whole head and her feet are in the picture. Her hands are empty, her lips are closed. {SHEETBG}.")
REF('REF-NAAMAN', "Character reference sheet of {NAAMAN}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His whole head and his feet are in the picture. His skin is healthy, his hands are empty, his lips are closed, no weapon. {SHEETBG}.")

# ===== A: 4:1-7 the widow's oil
P('A01a', "{WIDOW}, has fallen on her knees on a stony road before {ELISHA_P}, on the right, and stretches both hands out to him in tears. {TWO}. {HILLBG}. Medium view.")
P('A01b', "In the doorway of a poor house a stout, cold-faced man in a rich brown robe points at {SONS2}; {WIDOW}, stands before them with spread arms and shields them. {FOUR}. Medium view.")
P('A02a', "{ELISHA_P}, on the left bends down to {WIDOW}, on the right, who has stood up and shows him her two empty hands. {TWO}. {HILLBG}. Medium-close view.")
P('A02b', "One single small, plain clay oil jar stands on an otherwise empty wooden shelf in {WROOM}. {NOPEOPLE}. Close view, one ray of daylight.")
P('A03a', "{SONS2}, run through a village lane with their arms full of {JARS}, and a neighbour woman in a dull-red dress holds out one more to them from her doorway. {THREE}. Medium-wide view.")
P('A04a', "{WROOM}: {WIDOW}, pushes the plank door shut from inside; the floor is covered with empty {JARS}. {ONE}. Medium-wide view.")
P('A05a', "{WROOM}: {WIDOW}, kneels and pours golden oil in a steady stream from one small clay jar into a much bigger one; {SONS2}, bring more jars, their eyes wide with wonder. {THREE}. Medium view.")
P('A05b', "Close view: a smooth stream of golden, shining olive oil runs from the lip of a small clay jar into a big, brimming jar; full jars stand close together all round. {HANDS}: exactly two hands.")
P('A06a', "{WROOM}, now crowded from wall to wall with full {JARS}, golden oil gleaming in every mouth; {WIDOW}, looks up at her elder son, who shows her his empty hands. {TWO}. Medium view.")
P('A07a', "{WIDOW}, her face shining with relief, lays a small leather purse into the hand of a stout man in a rich brown robe, while {SONS2}, hold on to her dress. {FOUR}. Village lane. Medium view.")

# ===== B: 4:8-17 the room on the roof
P('B08a', "{SHUNEM}, stands in the open door of {SHOUSE}, and invites {ELISHA_P}, who comes along the road with a staff, to come in with one open hand. {TWO}. Warm evening light. Medium-wide view.")
P('B08b', "At a low table with bread, olives and a bowl of stew {ELISHA_P}, sits and eats; {SHUNEM}, sets down a jug, and {HUSB}, sits across from him. {THREE}. Lamplight. Medium view.")
P('B09a', "{SHUNEM}, speaks quietly and earnestly to {HUSB}, side by side on a stone bench before their house at evening. {TWO}. Medium-close view.")
P('B10a', "On the flat roof of a farmhouse {HUSB}, and two workmen in brown tunics lay the last courses of a small, square room of fieldstone, and {SHUNEM}, carries a small clay lamp up the stair. {FOUR}. Bright day. Medium-wide view.")
P('B10b', "{UPROOM}. {NOPEOPLE}. Clear morning light falls on the made bed. Medium view.")
P('B11a', "{UPROOM}: {ELISHA_P}, tired and dusty, sits on the edge of the bed, his mantle laid aside on the chair, and looks round the little room, moved. {ONE}. Medium view.")
P('B12a', "{UPROOM}: {ELISHA_P}, sits on the chair on the left; {GEHAZI}, stands beside him; {SHUNEM}, stands before them at the open door on the right. {THREE}. Medium view.")
P('B13a', "Close view of {SHUNEM}, answering calmly, with quiet pride. {ONE}. {NOHALO}. Behind her only a plain whitewashed wall.")
P('B14a', "{GEHAZI}, bends to {ELISHA_P}, who sits on a wooden chair, and tells him something behind his raised hand. {TWO}. Behind them only a plain whitewashed wall. Medium-close view.")
P('B15a', "{SHUNEM}, stands in the bright open doorway of a small whitewashed room, seen from inside, the light behind her. {ONE}. Medium view.")
P('B16a', "Close view of {SHUNEM}, shaken, her hand at her throat, old hope and fear in her wet eyes. {ONE}. {NOHALO}. Behind her only a plain whitewashed wall.")
P('B17a', "Spring: {SHUNEM}, sits in a sunny courtyard and holds a newborn baby wrapped in cream wool in her arms, bent over it in speechless happiness; {HUSB}, leans over her shoulder. {TWO} adults and one baby. Medium-close view.")

# ===== C: 4:18-37 the child
P('C18a', "{BOY}, runs laughing with open arms along the edge of a golden wheat field toward {HUSB}, who stands among a few reapers with sickles. Hot, white noon light. Wide view.")
P('C19a', "In the wheat field {BOY}, stands bent over and holds his head with both hands, his face in pain; {HUSB}, has dropped to one knee before him, alarmed. {TWO}. Medium view.")
P('C19b', "A young, bearded servant in a brown tunic carries {BOY}, whose head lies on his shoulder, in his arms quickly along a field path toward a stone house. {TWO}. Medium-wide view.")
P('C20a', "In a dim, cool room {SHUNEM}, sits on the floor and holds {BOY}, on her lap, his head against her breast, his eyes closed; her cheek lies on his hair. {TWO}. A strip of noon light on the floor. Medium view.")
P('C21a', "{UPROOM}: {BOY}, lies still on the bed on his back with closed eyes, his hands on the brown cover; {SHUNEM}, stands beside him and straightens the cover, her face like stone. {TWO}. Medium view.")
P('C21b', "{SHUNEM}, stands outside on a flat roof before a closed plank door, her forehead and one flat hand against the wood. {ONE}. White, hot light. Medium view.")
P('C22a', "At the edge of the field {SHUNEM}, composed, speaks to {HUSB}, who leans on a staff and looks at her, puzzled. {TWO}. Wheat field behind. Medium view.")
P('C24a', "{SHUNEM}, sits on a trotting grey donkey, her shawl flying, her eyes fixed on the distance; a young servant in a brown tunic runs beside it with a stick. {TWO} and one donkey. Dusty plain. Medium-wide view.")
P('C25a', "From a high, green, rocky ridge above a wide plain {ELISHA_P}, shades his eyes with one hand and points down with the other; {GEHAZI}, stands beside him; far below on the road, tiny, a rider on a donkey raises dust. Wide view.")
P('C26a', "On a mountain path {GEHAZI}, breathless, has stopped before {SHUNEM}, on her donkey, and asks her something; she looks past him up the hill. {TWO} and one donkey. Medium view.")
P('C27a', "{SHUNEM}, has thrown herself on the ground and clasps the feet of {ELISHA_P}, with both arms; {GEHAZI}, reaches out to pull her away, and Elisha stops him with a raised hand. {THREE}. Rocky mountain ground. Medium view.")
P('C28a', "Close view of {SHUNEM}, on her knees, her face lifted, tears running down, accusing and pleading at once. {ONE}. {NOHALO}. Behind her only green mountain rock.")
P('C29a', "{ELISHA_P}, puts his plain wooden staff into the hand of {GEHAZI}, who has already tied up his tunic for running. {TWO}. Mountain path. Medium view.")
P('C30a', "Seen from behind on a long, straight road over the plain: {ELISHA_P}, strides forward, and {SHUNEM}, walks close behind him. {TWO}. Low, late sun. Wide view.")
P('C31a', "{UPROOM}: {GEHAZI}, bends over the bed and lays a plain wooden staff along the still face and breast of {BOY}. {TWO}. Dim light. Medium view.")
P('C31b', "On the road {GEHAZI}, comes back with hanging shoulders toward {ELISHA_P}, and {SHUNEM}, and shakes his head. {THREE}. Evening plain. Medium view.")
P('C32a', "{ELISHA_P}, stands on the threshold of a small, dim whitewashed room and sees the still shape of {BOY}, on the bed. {TWO}. Medium-wide view from inside.")
P('C33a', "{ELISHA_P}, kneels on the floor of the small room beside the bed, his folded hands on its edge, his bald head bowed, praying with all his strength. {ONE}. Only the edge of the bed is seen. {NOHALO}. Medium-close view.")
P('C34a', "Close view: the big, sun-browned hand of a man lies spread over the small, pale hand of a child on a brown wool cover, palm on hand. {HANDS}: exactly two hands. Warm light begins to touch them.")
P('C34b', "Close view of the sleeping face of {BOY}, on a pillow, a first soft, rosy warmth in his pale cheeks. {ONE}. The eyes are closed.")
P('C35a', "{ELISHA_P}, walks up and down in the small room by lamplight, his hands pressed together, deep in struggle. {ONE}. {UPR2}. Medium-wide view.")
P('C35b', "Close view of {BOY}, sitting up in bed, his eyes wide open and clear, his nose wrinkled, one hand at his mouth: he has just sneezed. {ONE}. Warm lamplight.")
P('C36a', "{ELISHA_P}, stands beside the bed, smiling for the first time, one hand on the shoulder of {BOY}, who sits upright on it, and looks toward the open door, out of the picture. {TWO}. Warm light. Medium view.")
P('C37a', "{SHUNEM}, has fallen to the ground at the feet of {ELISHA_P}, her face on the floor. {TWO}. The small whitewashed room, morning light. Medium view.")
P('C37b', "{SHUNEM}, holds {BOY}, tightly in her arms, his arms round her neck, laughing and weeping at once, in the bright doorway. {TWO}. Medium-close view.")

# ===== D: 4:42-44 twenty loaves
P('D42a', "A sturdy farmer in a dusty brown tunic sets down a big, open sack full of small, round, brown barley loaves before {ELISHA_P}, and wipes his forehead. {TWO}. {HILLBG}. Medium view.")
P('D43a', "{GEHAZI}, holds a flat basket with about twenty small barley loaves and looks helplessly from it to a great crowd of hungry {SONSP}, who sit in rows on the grass. Medium-wide view.")
P('D44a', "A hundred {SONSP}, sit on the grass in groups, eat bread and laugh together; in the foreground stands a flat basket in which many whole barley loaves are left over. Wide view.")

# ===== E: 5:1-14 Naaman
P('E01a', "{NAAMAN}, in a standing two-wheeled war chariot drawn by two dark horses, is hailed by {ARAMS}, lined up on both sides of a road. {NOWRITE}. Medium-wide view.")
P('E01b', "Alone in a dim, rich room {NAAMAN}, has pushed back his crimson sleeve and stares at his forearm by a lamp: {SPOTS}. {ONE}. Medium-close view.")
P('E02a', "{GIRL}, kneels in a rich room and combs the long black hair of {WIFE}, who sits on a low chair before her with a bronze mirror. {TWO}. Soft light. Medium view.")
P('E03a', "Close view of {GIRL}, looking up and speaking shyly and earnestly, full of pity. {ONE}. {NOHALO}. Behind her only a dark curtain.")
P('E04a', "{NAAMAN}, bows his head before {ARAMKG}, who sits on a high-backed wooden chair and listens, leaning forward. {TWO}. Plain wall of dark stone behind. Medium view.")
P('E05a', "Before a wall of dark stone {ARAMS}, load a pack mule and a chariot with small leather bags, broken bars of silver and {SETS}; a rolled, sealed letter lies on top. {NOWRITE}. Medium view.")
P('E05b', "{CHAR}, and riders travel in a long train down a road from snowy Mount Hermon in the north toward green hills. Very wide view.")
P('E06a', "{PALACE}: {NAAMAN}, stands on the left, his hands covered by his mantle, before {JORAM}, on the throne, who has opened a rolled letter; we see only its blank back. {TWO}. {NOWRITE}. Medium view.")
P('E07a', "{JORAM}, has sprung up and tears the neck of his wine-red robe with both hands, his face white with fear; an opened letter lies on the floor. {ONE}. {PALBG}. {NOWRITE}. Medium view.")
P('E08a', "{ELISHA_P}, sits before {EHOUSE}, and speaks calmly to a young messenger in a short brown tunic, who stands ready to run. {TWO}. Medium view.")
P('E09a', "{CHAR}, with {NAAMAN}, standing in the first one, and a few {ARAMS}, on foot halt, splendid and out of place, before {EHOUSE}, whose door is shut. Medium-wide view.")
P('E10a', "In the low, half-open door of {EHOUSE}, a simple young servant in a brown tunic speaks with one hand stretched out to the east; {NAAMAN}, stands before him, amazed. {TWO}. Medium view.")
P('E11a', "Close view of {NAAMAN}, red with anger, his brows drawn together, speaking sharply to someone at the side; {SPOTS}. {ONE}. {SAMBG}.")
P('E12a', "{EMPTY}. A clear, fast, blue-green mountain river rushes between poplars and gardens at the foot of bare mountains, sparkling in the sun. Wide view.")
P('E12b', "{NAAMAN}, has turned his back on {EHOUSE}, and strides toward his chariot with clenched fists, his blue mantle flying. {ONE}. Medium-wide view.")
P('E13a', "Three {ARAMS}, servants, one of them old and grey, stand before {NAAMAN}, who has stopped beside the wheel of his chariot, and speak to him gently with open hands. {FOUR}. {SAMBG}. Medium view.")
P('E14a', "{NAAMAN}, without robe and mantle, in a plain, ankle-length linen under-tunic, walks slowly down through the reeds into {JORDR}, the water at his knees; {SPOTS}. {ONE}. Medium-wide view.")
P('E14b', "{NAAMAN}, in a wet linen under-tunic, comes up out of the brown-green water to his chest, water streaming from his hair and beard, his eyes shut. {ONE}. Medium view, ring waves on the water.")
P('E14c', "Close view: two strong forearms with quite smooth, clear, healthy, fresh skin like a child's, wet and shining in the sun, are held up over the river and turned. {HANDS}: exactly two hands. No patches, no wounds.")
P('E14d', "{NAAMAN}, in a wet linen under-tunic, stands waist-deep in the river, his skin clear and healthy, looks at his hands and laughs and weeps like a boy. {ONE}. {NOHALO}. Golden light. Medium view.")

# ===== F: 5:15-27 the gift and Gehazi
P('F15a', "{NAAMAN}, his skin clear and healthy, stands humbly with bowed head before {ELISHA_P}, before {EHOUSE}; behind him a few {ARAMS}, hold out open chests and folded garments. Medium view.")
P('F16a', "{ELISHA_P}, shakes his head kindly and holds up one flat hand against a chest of silver that a servant holds out to him. {TWO}. {SAMBG}. Medium view.")
P('F17a', "Two mules stand before {EHOUSE}, while two {ARAMS}, fill the big saddle baskets on their backs with dark-red earth; {NAAMAN}, kneels and lets a handful of the earth run through his fingers. {THREE} and two mules. Medium view.")
P('F18a', "Close view of {NAAMAN}, his skin clear and healthy, asking humbly, his eyes lowered. {ONE}. {SAMBG}.")
P('F19a', "{ELISHA_P}, stands before {EHOUSE}, one hand lifted in farewell, and in the distance {CHAR}, drive away along the hill road. {ONE} in the foreground. Wide view.")
P('F20a', "{GEHAZI}, half hidden behind the corner of a fieldstone house, looks after the departing chariots with narrow, greedy eyes and bites his lip. {ONE}. Medium-close view.")
P('F21a', "{GEHAZI}, runs along a dusty hill road, waving one arm; ahead of him {NAAMAN}, has stepped down from his chariot and comes toward him, concerned. {TWO}. Medium-wide view.")
P('F22a', "Close view of {GEHAZI}, telling his lie with a smooth, false smile, his eyes sliding to one side, one hand laid on his chest. {ONE}. {SAMBG}.")
P('F23a', "{NAAMAN}, presses two heavy, tied leather bags on {GEHAZI}, who lifts his hands as if to refuse and looks at them greedily; {SETS}, lie on the chariot's edge. {TWO}. Medium view.")
P('F23b', "Two {ARAMS}, servants, each with a heavy leather bag on his shoulder and a folded garment over his arm, walk ahead along a hill path; {GEHAZI}, follows them and looks back over his shoulder. {THREE}. Medium-wide view.")
P('F24a', "In a dark storeroom {GEHAZI}, crouches and pushes two leather bags and {SETS}, under a heap of straw, a small lamp beside him. {ONE}. Medium view.")
P('F25a', "In a plain room with stone walls {ELISHA_P}, sits on a stool on the left and looks up with quiet, deep sadness at {GEHAZI}, who has come in on the right with an innocent face, his hands behind his back. {TWO}. Lamplight. Medium view.")
P('F26a', "Close view of {ELISHA_P}, speaking gravely, his eyes seeing everything, more sorrow than anger in them. {ONE}. {NOHALO}. Dark stone wall behind.")
P('F26b', "Close view of {GEHAZI}, the blood gone from his face, his mouth half open, found out. {ONE}. Dark stone wall behind.")
P('F27a', "{GEHAZI}, stands in a doorway in cold, white daylight and stares in horror at his own two hands and forearms, whose skin has become white as snow. {ONE}. {NOBLOOD}. Medium view.")
P('F27b', "{GEHAZI}, his face and hands white as snow, walks away alone along an empty road at dusk, his cloak drawn over his head, seen from the side. {ONE}. Wide view.")

NOTES = [
 "LITE unit: clips from the Lite model at 720p (5 s), only for pictures in which someone moves; motions are in motions.json.",
 "Text: 2 Kings 4:1-37, 42-44 and 5:1-27, every verse whole, one beat per verse, cut from the BSB by program. Left out: 4:38-41 (the stew at Gilgal). 2 Chronicles 21-25, named for the whole episode in the spine, tells of the kings of Judah and belongs beside 2 Kings 8-14: it is left to s06e02c to s06e02f.",
 "Speakers: N narrator, ES Elisha (voice of s06e02a), WI the widow, SN her son, SH the woman of Shunem, GE Gehazi, HU her husband, BO the child, SV Elisha's servant (4:43), GI the captive girl, AR the king of Aram, JO the king of Israel, MS Elisha's messenger, NA Naaman, NS his servants.",
 "New sheets: REF-GEHAZI (also 2 Kings 8:4), REF-SHUNAMMITE (also 2 Kings 8:1-6), REF-NAAMAN (also Luke 4:27). ELISHA_P and JORAM come from s06e02a; the text does not name the king of Israel in chapter 5 (I: Jehoram). The king of Aram is not named either and is not given the sheet of Ben-hadad.",
 "4:34-35 is spoken as written; the picture shows only the prophet's hand on the child's hand, the warm face and the prophet pacing. The dead child is painted as asleep.",
 "5:27 and 5:1: the skin disease is painted as white, dry patches without wounds. 5:14 Naaman washes in a linen under-tunic (I).",
 "4:43 the servant is painted as Gehazi (I); the text says only 'his servant'.",
 "Still ids: A = 4:1-7, B = 4:8-17, C = 4:18-37, D = 4:42-44, E = 5:1-14, F = 5:15-27, then verse and letter; clips V-<still id>.",
]
finish(ID, "The Prophet in Israel", "2 Kings 4-5", C, B, VO, NOTES, ["Every spoken word is Scripture: 2 Kings 4 and 5, all but four verses.", "The imagery is artistic interpretation."], p['style'], takes=2)
G = {'A': 4, 'B': 4, 'C': 4, 'D': 4, 'E': 5, 'F': 5}; beat_of = {s['id']: f"b2ki{G[s['id'][0]]}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'}
have = {b['id'] for b in author._beats}; assert set(beat_of.values()) <= have, set(beat_of.values()) - have; print('beats without a picture:', sorted(have - set(beat_of.values())))
LX = json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {}
json.dump({"letters": {}, "beat_of": beat_of, "cues": {"tension": ["C19a", "C35a"], "swell": ["C35b", "C37b"], "strike": None, "resolve": "E14d"}, **LX}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
