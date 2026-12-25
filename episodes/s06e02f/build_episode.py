#!/usr/bin/env python3
"""Builds episodes/s06e02f/episode.json and layout.json (2 Kings 13-14 with parts of 2 Chronicles 25). Run from the repo root. PAINTINGS unit: no clips."""
import sys, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e02f'; f1 = L('s06e01f'); a2 = L('s06e02a'); c2 = L('s06e02c'); p5 = L('s05e05a')
C = {'ELISHA': L('s06e01d')['characters']['ELISHA'], 'TEMPLE_P': f1['characters']['TEMPLE_P']}
C['ELISHA_O'] = {"name": "Elisha in his old age", "ref": "refs/REF-ELISHA-OLD.jpg", "voice": "am_puck -2", "desc": "Elisha the prophet in his last days, about eighty-five years old, once strong and stocky, now thin and frail, with pale, deeply wrinkled olive-brown skin, a round, open, serious face with a short, broad nose, sunken cheeks and still bright, warm brown eyes under white eyebrows, a bald crown with only short white hair at the sides and back of his head, and a full, white beard, wearing an ankle-length long-sleeved tunic of dull olive-green wool, barefoot"}
C['JEHOASH'] = {"name": "Jehoash king of Israel", "ref": "refs/REF-JEHOASH-ISRAEL.jpg", "voice": "am_liam -1", "desc": "Jehoash, the king of Israel, a tall, strong, impatient man of about thirty-five with olive-brown skin, a long, angular face with a jutting chin, a hooked nose, heavy black brows and light-brown eyes, thick black hair to his collar and a short, square black beard, wearing a knee-length tunic of dark-red wool with a gold-thread border, a wide leather belt with bronze studs, a long cloak of dark-brown wool fastened with a bronze pin on his right shoulder, leather sandals and a plain, narrow gold band round his head"}
C['AMAZIAH'] = {"name": "Amaziah king of Judah", "ref": "refs/REF-AMAZIAH.jpg", "voice": "am_echo", "desc": "Amaziah, the king of Judah, a slim, handsome, proud man of about thirty with warm olive-brown skin, a narrow, smooth face with high cheekbones, a straight nose, a small, haughty mouth and large dark eyes, short, tightly curled jet-black hair that leaves his ears and neck free, and a very short, sharply trimmed jet-black beard, wearing an ankle-length long-sleeved robe of deep blue wool with a broad ochre border, a woven gold-coloured sash, leather sandals and a gold circlet with small, low, rounded points"}
C['JEROBOAM2'] = {"name": "Jeroboam the second, king of Israel", "ref": "refs/REF-JEROBOAM-SECOND.jpg", "voice": "", "desc": "Jeroboam the second, king of Israel, a broad, heavy, self-assured man of about forty-five with olive-brown skin, a wide, fleshy face with a strong nose, a cleft chin and narrow light-brown eyes, short, curly black hair with grey at the temples and a full, curled, square black beard, wearing an ankle-length robe of rich purple-brown wool with a cream fringe, a wide belt of gold plates, a dark-green cloak, leather sandals and a high, plain gold band round his head"}
B = {k: p5['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'EMPTY', 'FORMLESS']}
B.update({k: f1['blocks'][k] for k in ['PALACE', 'PALBG', 'SAMARIA', 'ARAMS', 'JERU', 'ISOLD', 'TCOURT']})
B.update({
 "SHEETBG": "The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other people anywhere",
 "JSOLD": "soldiers of Judah, bearded men with olive-brown skin and dark hair, in knee-length tunics of blue-grey and cream wool with leather corselets, plain round bronze caps, spears and large rectangular hide shields; no plumes, no crests",
 "ISRAELP": "Israelite villagers, men with warm olive-brown skin and dark beards in knee-length wool tunics of cream, brown and grey, women in ankle-length long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves, and their children",
 "JEHOAHAZ": "Jehoahaz the king of Israel, a stooped, worn man of about fifty-five with grey-streaked black hair and beard, a long, lined face and a jutting chin, in a dark-red ankle-length robe and a plain gold band round his head",
 "HAZAELO": "Hazael the king of Aram, a tall, lean, cold-faced old man of about seventy with a hooked nose, thin lips, light-grey eyes, sleek iron-grey hair to his shoulders and a square-cut grey beard, in an ankle-length robe of dark plum-coloured wool with a cream fringe and a pointed bronze cap",
 "BENH": "Ben-hadad the son of Hazael, a lean man of about forty with a hooked nose, sleek black hair and a square-cut black beard, in a robe of dark plum-coloured wool with a cream fringe and a pointed bronze cap",
 "ROOM": "a small, plain room with rough mud-plastered walls, a low wooden bed with a straw mattress and a wool blanket, and one square window opening with a wooden shutter",
 "ROOMBG": "Behind there is only a rough mud-plastered wall in soft light",
 "RAIDERS": "Moabite raiders, wild riders and runners in brown and black wool cloaks with cloth wound round their heads, with spears and clubs",
 "MANGOD": "a man of God, a lean, plain man of about sixty with a short grey beard and close-cropped grey hair, in a rough, undyed brown wool robe with a leather belt",
 "PROPHET": "a prophet, a stern man of about forty-five with a high forehead, long dark hair and a long black beard, in a rough grey wool mantle",
 "THRONEJ": "a plain, bright hall in the palace of Jerusalem with smooth walls of pale golden limestone and cedar-wood panels, and a simple seat of cedar wood on one step; no columns, no arches",
 "HALLBG": "Behind there is only a plain wall of pale golden limestone, out of focus",
 "SEIRGODS": "a row of small, crude, squat idols of dark bronze and red clay, stiff human shapes with blank, round eyes",
 "NOBLOOD": "No blood, no wounds, no dead bodies",
 "GRAVE": "Every face is grave, the lips closed; nobody smiles",
})
VO = {"ES": "am_puck -2", "JH": "am_liam -1", "AM": "am_echo", "MG": "am_michael -1", "PR": "bm_fable -1", "G": "bm_george -2"}
SP = {('2KI', 13, 14): 'JH', **{('2KI', 13, v): 'ES' for v in (15, 16, 17, 18, 19)}, ('2KI', 14, 6): 'G', ('2KI', 14, 8): 'AM', ('2KI', 14, 9): 'JH', ('2KI', 14, 10): 'JH',
      ('2CH', 25, 7): 'MG', ('2CH', 25, 8): 'MG', ('2CH', 25, 9): ['AM', 'MG'], ('2CH', 25, 15): 'PR', ('2CH', 25, 16): ['AM', 'PR']}
n = beats([('2KI', 13, 1, 7), ('2KI', 13, 9, 9), ('2KI', 13, 14, 25), ('2KI', 14, 1, 1), ('2KI', 14, 3, 6), ('2CH', 25, 5, 11), ('2CH', 25, 14, 16), ('2KI', 14, 8, 10), ('2CH', 25, 20, 20), ('2KI', 14, 12, 14), ('2KI', 14, 19, 21), ('2KI', 14, 23, 27)], SP)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
SHEET = "full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-ELISHA-OLD', "Character reference sheet of {ELISHA_O}: " + SHEET, refs=['ELISHA'])
REF('REF-JEHOASH-ISRAEL', "Character reference sheet of {JEHOASH}: " + SHEET)
REF('REF-AMAZIAH', "Character reference sheet of {AMAZIAH}: " + SHEET)
REF('REF-JEROBOAM-SECOND', "Character reference sheet of {JEROBOAM2}: " + SHEET)

# ===== A: 2 Kings 13
P('A01a', "{SAMARIA}, under a dark, heavy sky, a wide valley with burnt, black fields at its foot. {NOPEOPLE}. Very wide view.")
P('A01b', "In {PALACE}: {JEHOAHAZ}, sits bent forward on the throne and rests his forehead on his hand. {ONE}. {NOHALO}. Medium-wide view.")
P('A02a', "On a hilltop shrine of Israel a golden statue of a young bull stands on a stone block; people of Israel, seen from behind, kneel before it in the smoke of incense. {NOWRITE}. Dusk. Wide view.")
P('A03a', "{HAZAELO}, stands in a two-wheeled war chariot on a hill and points with his arm to a valley in which {ARAMS}, small, march in long columns. {NOBLOOD}. Wide view.")
P('A03b', "An Israelite village of flat-roofed stone houses at night, its granary burning; {ISRAELP}, flee with bundles and children along a dark lane. {NOBLOOD}. Medium-wide view.", 'I')
P('A04a', "{JEHOAHAZ}, without his gold band, kneels alone at night on the bare stone floor of a dark hall, his face lowered, both hands open, faint golden light from above on him. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('A04b', "Close view of a hungry Israelite mother with sunken cheeks in a torn grey-blue dress, who holds her small, silent child and looks up. {TWO}. Dark ruined wall behind her.", 'I')
P('A05a', "Morning: {ISRAELP}, come out of caves and rock clefts on a hillside, blinking in the sun, and see that the valley below is empty and green. Wide view.", 'I')
P('A05b', "Peace: an Israelite family sits before its own small, repaired stone house under a fig tree and breaks bread; the father hangs a door leaf back into its place. Evening sun. Medium-wide view.")
P('A06a', "Beside a green hill outside the wall of a city stands one tall, plain, bare wooden pole, thick as a man's body, set upright in a ring of stones, with withered garlands at its foot, dark against a red evening sky. {NOPEOPLE}. {NOWRITE}. No carving. Low view.")
P('A07a', "Exactly ten light, two-wheeled war chariots with two horses each stand in one long, thin row on a wide, empty parade ground of trodden earth; {JEHOAHAZ}, small, seen from behind, stands before them. Wide view from above.")
P('A07b', "Close view: a threshing sledge's work: dry, trodden earth, chaff and grey dust, and an evening wind that blows the fine dust away. {NOPEOPLE}.")
P('A09a', "A royal burial at evening: a wrapped, covered bier is carried by six men into the square opening of a rock tomb in a hillside; {JEHOASH}, stands beside it with bowed head. {NOHALO}. {GRAVE}. Medium-wide view.")
P('A14a', "In {ROOM}: {ELISHA_O}, lies on the bed under the blanket, propped on a cushion; {JEHOASH}, kneels beside him, bent over him, and weeps, his hand on the old man's arm. {TWO}. {NOHALO}. Medium view.")
P('A14b', "Close view of {JEHOASH}, tears on his face, crying out in grief. {ONE}. {NOHALO}. {ROOMBG}.")
P('A14c', "A vision in a stormy golden evening sky: chariots and horses of pure fire, small and many, drive over the hills of Israel among glowing clouds. {EMPTY}. No faces. Very wide view.", 'I')
P('A15a', "{ELISHA_O}, half sitting on the bed, stretches out a thin, commanding arm toward a corner of the room, where a wooden bow and a leather quiver with arrows lean against the wall. {ONE}. {NOHALO}. Medium view.")
P('A15b', "{JEHOASH}, stands in the small room and holds a long wooden bow in his left hand and a handful of arrows in his right, looking down at someone outside the picture. {ONE}. {NOHALO}. {ROOMBG}. Medium view.")
P('A16a', "Close view: two old, thin, wrinkled hands lie on two strong, brown, younger hands that hold a drawn wooden bow. {HANDS}: exactly four hands.")
P('A16b', "{ELISHA_O}, stands behind {JEHOASH}, on trembling legs and lays both his hands over the king's hands on the bow; both look along the arrow to the left. {TWO}. {NOHALO}. {ROOMBG}. Medium view.")
P('A17a', "Seen from inside a dark, plain room: {JEHOASH}, pushes open the wooden shutter of a square window, and bright morning light and a wide land of hills in the east are seen outside. {ONE}. {NOHALO}. Medium view.")
P('A17b', "Seen from the side: {JEHOASH}, has just shot; the bow is empty in his hand, and through the square window the arrow flies out into the bright eastern sky. {ONE}. {NOHALO}. Medium view.")
P('A17c', "One single wooden arrow with grey feathers flies high over green hills and valleys toward the east in the morning sun. {EMPTY}. Wide view.")
P('A17d', "Close view of {ELISHA_O}, his arm stretched out after the arrow, his eyes shining, his face full of joy and power. {ONE}. {NOHALO}. {ROOMBG}.")
P('A18a', "{JEHOASH}, on one knee, strikes the earthen floor of the room with a bundle of arrows, held in his fist. {ONE}. {NOHALO}. {ROOMBG}. Medium view.")
P('A18b', "Close view from above: a bundle of arrows in a man's fist just above a trodden earth floor in which exactly three small, fresh dents are seen side by side. {HANDS}: exactly one hand.")
P('A19a', "{ELISHA_O}, sits upright on the edge of the bed and looks with burning, sorrowful anger at {JEHOASH}, who stands before him with the arrows in his lowered hand and an embarrassed face. {TWO}. {NOHALO}. {GRAVE}. Medium view.")
P('A19b', "Close view of {ELISHA_O}, one finger raised, stern and deeply disappointed, tears in his old eyes. {ONE}. {NOHALO}. {ROOMBG}.")
P('A20a', "The empty bed in the small room, the blanket smoothed, a wooden staff leaning against it, soft evening light through the square window. {NOPEOPLE}. Medium view.")
P('A20b', "Spring in green hills: {RAIDERS}, ride and run in a long line over a ridge toward us, dust behind them. Wide view.")
P('A21a', "On a stony hillside a small group of {ISRAELP}, carry a body wholly wrapped in linen on a wooden bier toward a tomb and look back in sudden fear at riders on the far ridge. {GRAVE}. Medium-wide view.")
P('A21b', "Four Israelite men hastily let a body wholly wrapped in white linen slide from a bier into the dark, square opening of a rock tomb whose stone has been rolled aside. {FOUR} living men. Medium view.")
P('A21c', "Inside a dark rock tomb: the shape wrapped in white linen lies on a stone shelf against old, dry bones that are covered with a shaggy dark goat-hair mantle; a soft golden light begins to glow between them. {NOPEOPLE} else. {FORMLESS}. Medium view.")
P('A21d', "A young bearded man, strips of white linen hanging from his shoulders over a cream tunic, stands upright on his own feet in the bright opening of a rock tomb and looks in wonder at his own hands; outside men throw up their arms in amazement. {NOHALO}. Medium-wide view.")
P('A22a', "Chained in one long line, Israelite farmers walk with bowed heads along a dusty road past {ARAMS}, on guard. {NOBLOOD}. Grey light. Medium-wide view.", 'I')
P('A23a', "Rain at last falls softly on brown, terraced hills, and between the clouds one wide, warm opening of light rests on a small Israelite village. {EMPTY}. {FORMLESS}. Very wide view.", 'I')
P('A23b', "{IMAG}: three old men of three generations stand side by side under one great starry sky, seen from behind: a white-haired one with a staff, a blind one with his hand on the shoulder of the next, and a bent one with a limp. {THREE}. Wide view.")
P('A24a', "{BENH}, sits down on a throne of dark wood in a dim hall in Damascus, while men in dark-green robes bow; beside him on a cushion lies the old king's pointed bronze cap. {NOWRITE}. {GRAVE}. Medium-wide view.")
P('A25a', "{JEHOASH}, on horseback, leads {ISOLD}, in a storm of dust against a wavering line of {ARAMS}, who turn to flee. {NOBLOOD}. No one lies on the ground. Wide view.")
P('A25b', "The gate of an Israelite town: {ISOLD}, march in through a square stone gateway, {ISRAELP}, run to meet them with open arms and green branches. No arch. Medium-wide view.", 'I')

# ===== B: 2 Kings 14 and C: 2 Chronicles 25
P('B01a', "{JERU}, in clear morning light. {NOPEOPLE}. Very wide view.")
P('B01b', "In {THRONEJ}: {AMAZIAH}, sits on the seat in all his splendour, very upright; two rows of officials in long robes bow to him. {NOHALO}. Medium-wide view.")
P('B03a', "{AMAZIAH}, stands in {TCOURT}, before {TEMPLE_P}, and bows his head a little; but his eyes look sideways, to see who is watching. {NOHALO}. Medium-wide view.", 'I')
P('B04a', "On a green hilltop under old oaks people of Judah stand round a small altar of rough stones, from which thick smoke of incense rises; far off below lies {JERU}. Wide view.")
P('B05a', "At night in a stone corridor {JSOLD}, lead away two men in rich servants' robes with bound hands; {AMAZIAH}, looks on from the steps. {NOBLOOD}. {NOHALO}. {GRAVE}. Medium-wide view.")
P('B06a', "A frightened mother and her three half-grown sons in plain robes stand before {AMAZIAH}, who lets the raised sword of a guard be lowered with a movement of his hand. {NOBLOOD}. {NOHALO}. {HALLBG}. Medium view.")
P('B06b', "Close view: an old priest's brown finger rests on an open leather scroll that lies on a table, lit by a clay lamp; the writing is hidden under his hand and in shadow. {HANDS}: exactly one hand. {NOWRITE}.")
P('C05a', "Thousands of {JSOLD}, stand in square blocks on a wide plain below a walled hill city, officers walking between the rows. Very wide view from above.")
P('C05b', "At a wooden table in the open air an officer of Judah lays small stones into clay bowls to count, while young men with spears and shields step forward one by one before {AMAZIAH}. {NOHALO}. {NOWRITE}. Medium view.", 'I')
P('C06a', "A great heap of plain silver bars and broken silver pieces is weighed on a simple hanging balance beam; rough, armed {ISOLD}, reach for leather sacks. No coins. {NOWRITE}. Medium view.")
P('C07a', "{MANGOD}, steps in the way of {AMAZIAH}, in front of a waiting army and lifts his hand to stop him. {TWO} in the foreground. {NOHALO}. {GRAVE}. Medium view.")
P('C08a', "Close view of {MANGOD}, speaking with calm, great earnestness, one hand lifted. {ONE}. {NOHALO}. A blurred plain with spears behind him.")
P('C09a', "{AMAZIAH}, frowns and points with one hand to an open sack of silver bars on the ground, anxious about his money. {ONE}. {NOHALO}. Open plain behind him. Medium view.")
P('C09b', "{MANGOD}, opens his empty hands toward a wide, sunlit land with vineyards, wheat fields and flocks behind him. {ONE}. {NOHALO}. Medium-wide view.", 'I')
P('C10a', "{ISOLD}, march away along a road in a long line, furious, shaking their fists back at the walls of a city on a hill. {NOBLOOD}. Medium-wide view.")
P('C11a', "{AMAZIAH}, in a corselet of small bronze scales over his blue robe, leads {JSOLD}, down into a wide, glaring white valley of salt between red cliffs. {NOHALO}. {NOBLOOD}. Wide view.")
P('C11b', "The white salt valley at evening, empty, with dropped shields and spears of the beaten army scattered over the crust, red cliffs glowing behind. {EMPTY}. {NOBLOOD}. Very wide view.")
P('C14a', "A train of ox carts comes up the road to {JERU}; on the first cart, tied with ropes, stand {SEIRGODS}. Soldiers walk beside it. {NOWRITE}. Medium-wide view.")
P('C14b', "In a dim room {AMAZIAH}, bows down with his forehead to the floor before {SEIRGODS}, on a stone shelf; smoke rises from a clay bowl before them. {ONE}. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('C15a', "{PROPHET}, stands in the doorway of the dim room, daylight behind him, and points at {SEIRGODS}, on their stone shelf. {ONE}. {NOHALO}. {NOWRITE}. Medium view.")
P('C15b', "Close view of one squat idol of red clay with blank round eyes; a crack runs through its face, a spider has spun its web from its arm to the wall. {NOPEOPLE}. {NOWRITE}.", 'I')
P('C16a', "{AMAZIAH}, on the left, red with anger, cuts {PROPHET}, on the right, short with a sharp movement of his hand; a guard behind the king lays his hand on his sword. {THREE}. {NOHALO}. Medium view.")
P('C16b', "{PROPHET}, already turned to go, looks back once more over his shoulder with deep, sad certainty. {ONE}. {NOHALO}. {HALLBG}. Medium-close view.")
P('B08a', "{AMAZIAH}, stands with a proud smile before two messengers with travelling cloaks and sends them off with an outstretched arm. {THREE}. {NOHALO}. {HALLBG}. Medium view.")
P('B09a', "In {PALACE}: {JEHOASH}, leans back on the throne and laughs scornfully at two messengers from Judah, who stand before him with stiff faces. {THREE}. {NOHALO}. Medium-wide view.", 'I')
P('B09b', "On a high mountain slope of Lebanon stands one gigantic, dark, spreading cedar tree, and at its foot, tiny, one single prickly thistle with a purple flower. {NOPEOPLE}. Low, wide view.")
P('B09c', "Close view: the heavy paw of a big brown bear treads a purple thistle flat into the forest ground. {NOPEOPLE}.")
P('B10a', "Close view of {JEHOASH}, bent forward on his throne, no longer laughing, a hard warning in his eyes. {ONE}. {NOHALO}. {PALBG}.")
P('C20a', "{AMAZIAH}, on horseback at the head of {JSOLD}, rides out through a square city gateway and does not look at an old counsellor who holds up both hands to stop him. No arch. {NOHALO}. Medium-wide view.")
P('B12a', "In a wide valley two armies stand face to face in the morning haze: on the left {ISOLD}, on the right {JSOLD}. {NOBLOOD}. Very wide view from a hill.")
P('B12b', "{JSOLD}, in wild flight, throw away their shields and spears and scatter over the hills, each man toward his own home. {NOBLOOD}. No one lies on the ground. Wide view.")
P('B13a', "{AMAZIAH}, his gold circlet gone, his blue robe torn and dusty, stands with bound hands before {JEHOASH}, who looks down at him from his horse. {TWO}, and one horse. {NOHALO}. Medium view.")
P('B13b', "{ISOLD}, with crowbars and ropes break down a long piece of the high, pale limestone wall of a hill city; great blocks fall in a cloud of dust. Wide view.")
P('B14a', "{ISOLD}, carry golden bowls, lampstands and silver vessels in their arms out of the open, gold-covered doors of a great pale stone house; an old priest in white linen covers his face with his hands. {NOWRITE}. Medium view.")
P('B14b', "Young men and boys in fine robes, tied together by one rope, walk as hostages beside loaded ox carts away from a city with a broken wall. Evening. {GRAVE}. Medium-wide view.")
P('B19a', "Night: {AMAZIAH}, older now, with grey in his hair, wrapped in a dark cloak, gallops alone on a horse along a road between hills and looks back in fear. {ONE}. {NOHALO}. Medium-wide view.")
P('B19b', "The dark, square stone gateway of the town of Lachish at night, a few men with torches and drawn short swords slip in. {NOBLOOD}. No arch. Medium-wide view.")
P('B20a', "At dawn a covered bier, hung between two horses one behind the other, is led slowly up the road to {JERU}; a few men walk beside it with bowed heads. {GRAVE}. Wide view.")
P('B21a', "In {TCOURT}: a slender, earnest boy of sixteen with dark curls in a white tunic stands on a step while an old priest in white linen sets a gold circlet on his head; the crowd lifts its hands. {NOHALO}. Medium-wide view.")
P('B23a', "In {PALACE}: {JEROBOAM2}, sits broad and splendid on the throne, bowls of silver and carved ivory round him. {ONE}. {NOHALO}. Medium-wide view.")
P('B24a', "{JEROBOAM2}, stands before a golden statue of a young bull on a stone block in a hilltop shrine and lets incense fall on glowing coals; priests bow behind him. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('B25a', "Very high view over the whole land, from snowy mountains in the far north down a long green valley with one lake and one winding river to a dead, blue-grey salt sea in the south, in clear light. {EMPTY}. {NOWRITE}.")
P('B25b', "{JONAHB}, stands in a sunny village square before a few listening farmers and speaks with raised hand, a small stone village on a hill of Galilee behind him. {NOHALO}. Medium-wide view.")
P('B26a', "A freed Israelite farmer and an old slave with a scarred, shaved head sit side by side in the dust against a wall, equally thin and worn, and share one crust of bread. {TWO}. Medium view.")
P('B27a', "Seen from high above in warm evening light: villages, vineyards and flocks all over the green hills of Israel, smoke rising peacefully from many roofs. {EMPTY}. Very wide view.")
P('B27b', "{JONAHB}, stands alone on a hill at evening and looks with an uneasy face toward the far east, where dark clouds stand on the horizon. {ONE}. {NOHALO}. Wide view.", 'D')
B["IMAG"] = "Painted as an imagined picture with soft, hazy edges"
B["JONAHB"] = "Jonah the prophet, seen only from behind, a man in a plain wool robe and mantle with dark hair"
NOTES = [
 "Text: 2 Kings 13:1-7, 9, 14-25; 14:1, 3-6, 8-10, 12-14, 19-21, 23-27, and 2 Chronicles 25:5-11, 14-16, 20 where they tell more of the same story, each verse whole. Left out: the summaries 13:8, 10-13; 14:2, 15-18, 22, 28-29; 14:7 and 14:11 (told by 2 Chronicles 25:11 and 20); 2 Chronicles 25:12 (the captives thrown from the cliff) and 25:13 (the raid of the dismissed troops). 2 Chronicles 21-24 belongs beside 2 Kings 8 to 12.",
 "Speakers: N narrator; ES Elisha; JH Jehoash king of Israel; AM Amaziah; MG the man of God of 25:7-9; PR the prophet of 25:15-16; G the LORD (the Law in 14:6).",
 "Still ids: A = 2 Kings 13, B = 2 Kings 14, C = 2 Chronicles 25, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Elisha's age (about eighty-five) is I: he was called under Ahab, about fifty years earlier. 13:21: the dead man is wrapped in linen, the bones are only hinted at under the mantle (the mantle is D).",
 "13:5: the text does not name the deliverer, so none is shown. 13:6: the Asherah pole is a plain pole without carving, because its form is not known.",
 "Battles are shown without blows and without dead. The faces of the kings are I. Jonah (14:25) is seen only from behind: s06e02g designs him.",
]
finish(ID, "The Arrow of Victory", "2 Kings 13-14, 2 Chronicles 25 (selected verses)", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of 2 Kings 13-14 and 2 Chronicles 25.", "The imagery is artistic interpretation."], a2['style'], takes=2)
json.dump({"letters": {"A": "b2ki13_", "B": "b2ki14_", "C": "b2ch25_"}, "min_shot": 2.6, "cues": {"tension": ["C20a", "B13b"], "swell": ["A17b", "A17d"], "strike": None, "resolve": "B25a"},
           **(json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {})}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
import collections
pics = collections.Counter(s['id'][:3] for s in author._stills if s['tag'] != 'REF'); L2 = {('2KI', 13): 'A', ('2KI', 14): 'B', ('2CH', 25): 'C'}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs']); k = pics[f"{L2[(b['ref']['book'], b['ref']['ch'])]}{b['ref']['v'][0]:02d}"]
    if not k or not 7 <= w / k <= 30: print('  words per picture', b['id'], w, k)
