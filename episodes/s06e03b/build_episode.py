#!/usr/bin/env python3
"""Builds episodes/s06e03b/episode.json (2 Kings 18 with 2 Chronicles 29-32, condensed). Run from the repo root. Lite unit: 720p clips."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e03b'; w = L('s06e02f')
C = {'TEMPLE_P': w['characters']['TEMPLE_P']}
C['HEZEKIAH'] = {"name": "Hezekiah king of Judah", "ref": "refs/REF-HEZEKIAH.jpg", "voice": "am_michael 1",
  "desc": "Hezekiah, the king of Judah, a well-built, upright Judean man of about thirty with deep olive-brown skin, a round, open, sensitive face with full cheeks, a broad, straight nose, thick black eyebrows and large, serious dark-brown eyes, very short, tightly curled black hair and a short, dense, evenly trimmed black beard, wearing an ankle-length long-sleeved robe of dark wine-red wool with a broad ochre border and a wide woven ochre belt, a plain, narrow golden band round his head and leather sandals; no mantle"}
C['RABSH'] = {"name": "the Rabshakeh", "ref": "refs/REF-RABSHAKEH.jpg", "voice": "am_onyx -2",
  "desc": "the Rabshakeh, a high officer of the king of Assyria, a big, imposing man of about fifty with olive-brown skin, a broad, fleshy, scornful face with a strong hooked nose, thick black eyebrows and heavy-lidded dark eyes, long, black hair in rows of tight curls to his shoulders and a long, black, square-cut beard in even rows of tight curls, wearing an ankle-length tunic of deep red wool with a long fringe wound slantwise round his body, a plain red headband tied behind, a wide leather belt and heavy bronze bracelets; no helmet and no armour"}
C['SENN'] = {"name": "Sennacherib king of Assyria", "ref": "refs/REF-SENNACHERIB.jpg", "voice": "bm_fable -2",
  "desc": "Sennacherib, the king of Assyria, a powerful, haughty man of about forty-five with olive-brown skin, a long, hard face with a big hooked nose, full lips and cold, dark eyes, long, dark-brown hair in rows of tight curls and a very long, square-cut dark-brown beard in even rows of tight curls, wearing an ankle-length robe of cream wool with rich purple fringes wound round his body, a tall, cream felt cap shaped like a cut-off cone with a small point on top, held by a purple band, gold earrings and gold bracelets"}
C['ELIAKIM'] = {"name": "Eliakim son of Hilkiah", "ref": "refs/REF-ELIAKIM.jpg", "voice": "bm_lewis",
  "desc": "Eliakim son of Hilkiah, the palace administrator of Judah, a tall, calm, dignified Judean man of about fifty-five with olive-brown skin, a long, deeply lined face with a straight nose, a neatly trimmed, silver-grey beard and short silver-grey hair, wearing an ankle-length robe of dark-green wool with a wide cream sash and a plain dark-green cap"}
B = {k: w['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'EMPTY', 'FORMLESS', 'JERU', 'TCOURT', 'SHEETBG', 'JSOLD', 'THRONEJ', 'HALLBG', 'NOBLOOD', 'GRAVE']}
B.update({
 "JUDP": "people of Judah, men with warm olive-brown skin and dark beards in knee-length wool tunics of cream, brown and grey, women in ankle-length long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves, and their children",
 "PRIESTS": "priests of Judah, bearded men in ankle-length long-sleeved tunics of plain white linen with a woven sash and close-wound, plain white linen caps",
 "LEVM": "Levites, bearded men in plain ankle-length tunics of undyed cream linen",
 "ASSYR": "Assyrian soldiers, men with olive-brown skin and long, black, curled beards, in tall, pointed, cone-shaped bronze helmets, knee-length tunics of dark-red wool under shirts of small bronze scales, with long spears and big round bronze-faced shields; no plumes, no crests",
 "OFFIC": "two other high Assyrian officers in ankle-length fringed tunics of dark blue and ochre wool with long, curled, black hair and beards",
 "SHEB": "Shebnah the scribe, a short, stout, clean-dressed Judean man of about forty-five with a round face and a short black beard, in an ankle-length ochre robe with a small wooden writing case at his belt",
 "JOAH": "Joah the keeper of the royal records, a thin, stooping Judean man of about sixty with a sparse white beard, in an ankle-length grey robe",
 "WALLJ": "the high, thick city wall of Jerusalem of rough, pale golden limestone blocks with a walkway on top; no round towers, no arches",
 "WALLBG": "Behind there is only the rough, pale limestone of a city wall, out of focus",
 "AQUED": "a long, shallow stone water channel beside a road of trodden earth, in a dry valley under the high city wall of Jerusalem",
 "INNERT": "a dim, high, empty hall with walls of dark cedar wood covered with dull, dusty gold; no figures, no pictures",
 "LACHISH": "Lachish, a strong hill city of Judah with a double wall of pale brown mud brick on stone, on a steep green hill",
 "ACAMP": "a huge Assyrian war camp of round and square leather tents in straight rows on a brown plain",
 "HIGHP": "a crude hilltop shrine: a low stone platform with rough standing stones and one tall, plain, dead wooden pole",
})
VO = {"HE": "am_michael 1", "RA": "am_onyx -2", "EL": "bm_lewis", "PE": "am_echo"}
SP = {('2CH', 29, 5): 'HE', ('2CH', 29, 10): 'HE', ('2CH', 32, 4): 'PE', ('2CH', 32, 7): 'HE', ('2CH', 32, 8): 'HE', ('2KI', 18, 14): 'HE', ('2KI', 18, 26): 'EL', ('2KI', 18, 27): 'RA', ('2KI', 18, 36): 'HE'}
SP.update({('2KI', 18, v): 'RA' for v in [*range(19, 26), *range(28, 36)]})
n = 0
def say(book, ch, x, y, inq=False):      # whole verses; inq=True: the passage begins inside a speech whose opening quotation mark stands in a verse that is left out
    global n
    for v in range(x, y + 1):
        segs = []
        for part in re.split('([“”])', bsb.verse(book, ch, v)):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif part.strip(): segs.append({"sp": SP[(book, ch, v)] if inq else 'N', "text": part.strip()}); n += len(part.split())
        author._beats.append({"id": f"b{book.lower()}{ch}_{v:02d}", "ref": {"book": book, "ch": ch, "v": [v, v]}, "segs": segs})
for a in [('2KI', 18, 1, 4), ('2KI', 18, 6, 6), ('2CH', 29, 3, 5), ('2CH', 29, 10, 10, True), ('2CH', 29, 16, 16), ('2CH', 29, 28, 28), ('2CH', 30, 1, 1), ('2CH', 30, 10, 11), ('2CH', 30, 13, 13), ('2CH', 30, 26, 27), ('2KI', 18, 13, 16), ('2CH', 32, 2, 8), ('2KI', 18, 17, 37)]: say(*a)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people', 6: 'six people', 7: 'seven people'}
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model from beginning to end
    end = '' if motion == '' else (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + FROZEN
    S(i, prompt, motion + end if motion else '', tag)
FACE = " Nobody smiles and no teeth show."

for k, r in [('HEZEKIAH', 'REF-HEZEKIAH'), ('RABSH', 'REF-RABSHAKEH'), ('SENN', 'REF-SENNACHERIB'), ('ELIAKIM', 'REF-ELIAKIM')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: 2 Kings 18:1-6
M('A01a', "Early morning over {JERU}. {NOPEOPLE} near us. Very wide view.", "", 0)
M('A02a', "In {THRONEJ}: {HEZEKIAH}, sits for the first time on the simple cedar seat, very upright and serious; {JUDP}, about ten of them, bow before him. {NOHALO}. Medium-wide view.", "The young king sits still and breathes in deeply; the others stay bowed.")
M('A02b', "An old Judean queen mother of about fifty in a dark-blue dress and a cream head shawl lays both hands gently on the head of {HEZEKIAH}, who kneels before her. {TWO}. {HALLBG}. Medium view.", "Her hands rest on his head and stay there; he kneels still. Their lips stay closed.", 2, 'I')
M('A03a', "Close view of {HEZEKIAH}, praying with closed eyes by the light of dawn. {ONE}. {NOHALO}. {HALLBG}.", "He prays without a sound and breathes slowly; his eyes stay closed.", 1)
M('A04a', "On a green hill, men of Judah in brown and cream tunics pull down with ropes the tall wooden pole of {HIGHP}; two standing stones already lie on the ground. Medium-wide view.", "The men lean back on their ropes and pull; the pole leans a little further. It does not fall on anyone.")
M('A04b', "{HEZEKIAH}, stands on the left with an outstretched hand before a tall wooden pole without a crossbeam, on which one snake of old, green-stained bronze is coiled; smoke of incense from a small stone altar before it; an old priest in white linen beside him has lifted his hands in alarm. {TWO}. {HALLBG}. Medium view.", "The king holds his hand out and speaks calmly; the priest listens, shaken.", 2)
M('A04c', "Close view: broken pieces of an old, green-stained bronze snake and a stone hammer lie on a stone floor in hard daylight. {NOPEOPLE}. {NOWRITE}.", "", 0)
M('A06a', "{HEZEKIAH}, sits by the light of one small clay oil lamp bent over an open scroll on his knees, whose writing we do not see, and follows the lines with one finger. {ONE}. Night. {HALLBG}. Medium view.", "He reads quietly, his finger moving slowly along; the small flame stays small.", 1, 'I')

# ===== B: 2 Chronicles 29-30
M('B03a', "{HEZEKIAH}, pushes open with both hands one half of a huge, tall double door overlaid with dull gold, thick with dust and cobwebs; a strip of morning light falls into the dark behind it. {ONE}. Seen from the side. Medium-wide view.", "He leans against the heavy door, which opens a hand's breadth further; dust sinks in the light.", 1)
M('B03b', "{TEMPLE_P}, seen from the front, silent, weeds between the stones of the court before it, its great doors shut. {NOPEOPLE}. {NOWRITE}. Grey light. Wide view.", "", 0)
M('B04a', "In {TCOURT}: {HEZEKIAH}, stands on a step before a half circle of about twenty {PRIESTS}, and {LEVM}. Morning light. Wide view.", "The king speaks with one open hand; the others stand still and listen.")
M('B05a', "Close view of {HEZEKIAH}, speaking with great earnestness, one hand on his heart. {ONE}. {NOHALO}. Behind him only a plain pale stone wall, out of focus.", "He speaks quietly and earnestly, his lips barely parted.", 1)
M('B05b', "Close view: dust and cobwebs lie thick on a tall golden lampstand with seven branches, whose lamps are all dark. {NOPEOPLE}. {NOWRITE}. Dim light from the side.", "", 0)
M('B10a', "Close view of the faces of four listening {LEVM}, old and young, ashamed and moved. {FOUR}: four men. {GRAVE}.", "They stand still; one lowers his eyes. Their lips stay closed.", 4)
M('B16a', "In {INNERT}, {PRIESTS}, five of them, sweep dust from the floor and carry out broken idols of dark wood and heaps of rubbish in baskets; dusty light falls through the open door. Medium-wide view.", "Two sweep slowly; the others stand with their full baskets.")
M('B16b', "{LEVM}, in a long line carry baskets of rubble and broken idols down a steep path into a deep, dry, stony valley under the city wall. Wide view.", "They walk slowly on down the path in the direction they already face.")
M('B28a', "Before {TEMPLE_P}, a great crowd of {JUDP}, lies on its knees with bowed heads; on the steps stand {PRIESTS}, blowing long, straight silver trumpets, and {LEVM}, with small lyres. Smoke of a burnt offering rises from a high bronze altar. Golden light. Wide view.", "The trumpeters blow, the crowd stays on its knees; the smoke rises quietly.")
M('B28b', "Close view of three {LEVM}, singing with lifted faces, one plucking a small wooden lyre, one with two small bronze cymbals. {THREE}: three men. {NOHALO}.", "They sing, their mouths opening only a little; the fingers pluck the strings.", 3)
M('C01a', "{HEZEKIAH}, in {THRONEJ}, hands a sealed, rolled letter to a young courier in a short brown tunic, who kneels; a scribe at a low table is rolling up more. {THREE}: three men. {NOWRITE}. Medium view.", "The courier has taken the letter and keeps it in both hands; the king looks at him earnestly.", 3)
M('C01b', "Three young couriers in short tunics run out of the city gate on three different roads into the hills in morning light. {THREE}. Seen from above. Wide view.", "The three run on, each on his own road, getting smaller.", 3)
M('C10a', "In a village street of the north a young courier in a short brown tunic stands with an open letter, whose writing is not seen, before a crowd of {JUDP}, who laugh at him and point their fingers. {NOWRITE}. Medium-wide view.", "The people laugh; the courier stands still and lowers the letter.")
M('C10b', "Close view of three laughing, scornful faces of village men of the north, one spreading his hands mockingly. {THREE}: three men. A stone house wall behind, out of focus.", "They laugh; one shakes his head slowly.", 3)
M('C11a', "Close view: in the laughing crowd one old farmer and his wife stand quite still, moved, he with his cap in his hand. Exactly two faces are sharp, the others are out of focus.", "The two old people stand still and look ahead; her hand finds his.")
M('C11b', "On a hill road an old farmer, his wife, their grown son and a girl of eight with small bundles walk toward {JERU}, far ahead in evening light, seen from behind. {FOUR}. Wide view.", "They walk slowly on toward the city, away from us.", 4)
M('C13a', "An immense crowd of {JUDP}, with lambs on their shoulders and in their arms fills the road and the open city gate of {JERU}. Bright light. Very wide view.", "The crowd walks slowly on toward the gate.")
M('C26a', "Evening in the streets of Jerusalem: {JUDP}, sit at long mats with flat bread and roasted meat, laugh, embrace, and children dance in a ring; small oil lamps. Medium-wide view.", "The children dance slowly in their ring; the people on the mats talk together. Everyone keeps his place.")
M('C26b', "Close view of {HEZEKIAH}, among his people, a little girl on his arm, smiling quietly. {TWO}. Warm lamplight.", "He holds the child still and smiles with closed lips.", 2, 'I')
M('C27a', "On the steps before {TEMPLE_P}, a row of {PRIESTS}, lift both open hands over a great crowd that kneels with bowed heads; soft golden light over the roof. {FORMLESS}. {NOHALO}. Wide view.", "The priests stand with lifted hands, quite still; the crowd kneels.")

# ===== D: 2 Kings 18:13-16
M('D13a', "{ASSYR}, march in endless, dense rows out of the north over a brown plain toward the hills of Judah, under a sky dark with dust. {NOWRITE}, no banners. Very wide view.", "The rows march slowly on in the direction they already face, spears upright.")
M('D13b', "{EMPTY}. Night over the hills of Judah: on one hill after another burns a walled town, red in the dark. Very wide view.", "", 0)
M('D13c', "{SENN}, stands in a two-wheeled war chariot with a driver and looks up coldly at {LACHISH}, before which a long earth ramp has been heaped up. Two horses. Medium-wide view.", "The king stands still in the chariot and looks up; the horses toss their heads a little.")
M('D14a', "{HEZEKIAH}, sits at night with his head in his hand, bowed down with worry; before him kneels a dusty, exhausted messenger in a torn cream tunic, his face full of fear and grief, his mouth closed. No smile on any face. One small lamp. {TWO}. {GRAVE}. {HALLBG}. Medium view.", "The king lifts his head slowly and speaks a few low words; the messenger kneels still.", 2)
M('D14b', "{SENN}, sits on a high chair in an open tent and holds up one hand with a cold smile before two kneeling envoys of Judah in plain robes. {THREE}: three men. Medium view.", "The king of Assyria speaks one short sentence; the envoys keep their heads bowed.", 3)
M('D15a', "Close view: hands empty a big wooden chest of silver bars, cups and rings into leather sacks by lamplight. {HANDS}: exactly four hands. {NOWRITE}.", "The hands lay silver into the sack slowly, piece by piece.", 0)
M('D16a', "Two craftsmen in brown tunics on a wooden scaffold pry thin gold plates with bronze chisels from a huge, tall double door; bare dark wood shows beneath. {HEZEKIAH}, stands below with bowed head, his hand on the doorpost. {THREE}: three men. {NOWRITE}. Medium-wide view.", "The craftsmen work slowly; the king below stands still with bowed head.", 3)
M('D16b', "A long train of loaded donkeys with leather sacks, led by men of Judah with bowed heads, goes away from {JERU}, down a road toward the southwest, guarded by {ASSYR}. {NOWRITE}. Wide view.", "The donkeys walk slowly on in the direction they already face.")

# ===== E: 2 Chronicles 32:2-8
M('E02a', "{HEZEKIAH}, stands on {WALLJ}, and looks out toward the southwest, where far away smoke rises behind the hills. {ONE}. Wind. Medium-wide view.", "He stands still and looks into the distance; his robe stirs a little.", 1)
M('E03a', "Round a low table with a clay model of a city wall, {HEZEKIAH}, {ELIAKIM}, and two commanders in leather corselets bend together, and the king points at one place. {FOUR}: four men. {HALLBG}. Medium view.", "The king speaks and keeps his finger on the place; the three others look at it.", 4)
M('E04a', "In a green valley under the city wall hundreds of {JUDP}, heap stones and earth over a flowing spring, passing baskets from hand to hand. Wide view.", "The people pass the baskets slowly from hand to hand; the water grows quiet.")
M('E04b', "Deep under the ground two half-dark workmen with small oil lamps and pickaxes hew a narrow tunnel through the rock, clear water round their ankles. {TWO}. {NOWRITE}. Medium view.", "One swings his pickaxe slowly once; the small lamp flames stay small.", 2, 'I')
M('E05a', "{JUDP}, men and women, rebuild a broken stretch of {WALLJ}, with wooden scaffolds, ropes and big stone blocks. Wide view.", "The people on the ropes pull a stone slowly up. Everyone keeps his place.")
M('E05b', "In a smithy glow heaps of new bronze spearheads and a row of finished hide shields; a smith's strong arms hammer on an anvil stone. {HANDS}. {NOWRITE}. Close view.", "The hammer comes down once, slowly; small sparks.", 0)
M('E06a', "In an open square before the city gate {HEZEKIAH}, stands on a cart and speaks with a lifted open hand to a dense crowd of {JUDP}, and {JSOLD}. Morning light. Wide view.", "The king speaks, his hand lifted; the people stand still and look up to him.")
M('E07a', "Close view of {HEZEKIAH}, speaking with strong, warm courage, the wind in his hair. {ONE}. {NOHALO}. {WALLBG}.", "He speaks firmly, his eyes bright; his lips part only a little.", 1)
M('E08a', "Close view of five faces in the crowd, an old man, a young soldier in a plain bronze cap, a mother with a child, and a boy, from whom fear is falling away; they look up to the left. Exactly five people.", "They breathe out; the mother draws her child closer.", 5)
M('E08b', "{EMPTY}. A wide, high, clear sky with great white clouds, over the small, pale walls of Jerusalem deep below. {FORMLESS}. Very wide view.", "", 0)

# ===== F: 2 Kings 18:17-25 before the wall
M('F17a', "A vast army of {ASSYR}, comes over the ridge of the hills and fills the valley before {JERU}. {NOWRITE}, no banners. Very wide view.", "The dark rows move slowly down the slope.")
M('F17b', "At {AQUED}, {RABSH}, stands with folded arms in front, and behind him {OFFIC}. {THREE}: three men in front; behind them, out of focus, a dense row of spears. Medium view.", "The three stand still and look up to the wall; nobody speaks.", 3)
M('F18a', "Out of a small gate in the city wall come {ELIAKIM}, in the middle, on the left {SHEB}, and on the right {JOAH}. {THREE}: three men, all with empty hands. No musical instrument. {GRAVE}: all three are pale and tense. Medium-wide view.", "The three walk two slow steps toward us and stand still.", 3)
M('F19a', "At {AQUED}: {RABSH}, on the left, speaks down with outstretched arm to {ELIAKIM}, {SHEB}, and {JOAH}, on the right, who listen motionless. {FOUR}: four men. Medium-wide view.", "Only the man in red speaks; the three others stand still with closed lips.", 4)
M('F20a', "Close view of {RABSH}, speaking with cold scorn, one thick eyebrow raised. {ONE}. {WALLBG}.", "He speaks slowly and scornfully; his head stays as it is painted.", 1)
M('F21a', "Close view: a man's hand leans on a staff of split, splintered reed; the reed has broken and its sharp ends stand against the palm. {HANDS}: exactly one hand. {NOBLOOD}. Dry ground behind.", "The reed bends a little further; the hand lets go of it.", 0)
M('F21b', "An Egyptian king with a smooth, bored, clean-shaven face, a plain blue-and-white striped head cloth and a white linen robe sits far away in a dim hall and looks aside. {ONE}. {NOWRITE}. Medium view.", "He sits still and slowly turns his eyes away.", 1, 'I')
M('F22a', "On a green hilltop lies a destroyed shrine: a low stone platform torn apart, all its standing stones overthrown and broken in pieces on the grass, and a long, dead wooden pole lying flat on the ground, sawn in two. Nothing stands upright any more. Behind, small and far away, the pale temple of Jerusalem on its hill. {NOPEOPLE}. Wide view.", "", 0)
M('F22b', "In {TCOURT}, a great crowd of {JUDP}, bows down before one single, large, square bronze altar with a quiet fire. {NOWRITE}. Wide view.", "The crowd stays bowed; the smoke rises quietly.")
M('F23a', "Hundreds of riderless, dark horses stand tethered in long rows before the tents of {ACAMP}. {NOPEOPLE}. Wide view.", "The horses stamp a little and toss their heads, each on its place.", 0)
M('F24a', "Close view of {ELIAKIM}, listening with a stony face, a vein at his temple. {ONE}. {WALLBG}.", "He listens, quite still; only his jaw tightens. His lips stay closed.", 1)
M('F25a', "{RABSH}, turned to the front, has laid one hand on his breast and lifts the other to the sky with false solemnity. {ONE}. Behind him, out of focus, a dense row of spears. Medium view.", "He speaks with false solemnity, his hand lifted and still.", 1)

# ===== G: 18:26-37
M('G26a', "{ELIAKIM}, in front, with {SHEB}, and {JOAH}, close behind him, speaks low and urgently, with a glance back up at the wall, to {RABSH}, on the left. {FOUR}: four men. Medium view.", "Eliakim speaks low, one hand held low before him; the man in red listens with a thin smile and closed lips.", 4)
M('G26b', "Seen from below: on top of {WALLJ}, sits and stands a long row of {JSOLD}, and men of Judah, looking down in silence. {GRAVE}. Medium-wide view.", "The men on the wall do not move; they look down.")
M('G27a', "Close view of {RABSH}, throwing back his head in a scornful laugh. {ONE}. {WALLBG}.", "", 1)
M('G27b', "Close view of hungry, frightened faces of {JUDP}, looking down over the edge of a stone wall: an old woman, a thin man and a girl of ten. {THREE}. {GRAVE}. Open sky behind.", "They look down and do not move; the woman draws the girl closer.", 3)
M('G28a', "At {AQUED}, {RABSH}, has stepped forward alone, both hands at his mouth, and shouts up to the wall. {ONE}. Seen from the side. Wide view.", "He shouts up to the wall, both hands at his mouth, his feet firm on the ground.", 1)
M('G29a', "Close view of three {JSOLD}, on the wall, listening with dry lips, one gripping the edge of the stone. {THREE}: three men. {GRAVE}. Open sky behind.", "They look down and stand still; one swallows. Their lips stay closed.", 3)
M('G30a', "Seen from high on the wall: far below, small, the man in the red fringed robe with lifted arms, and behind him the army of {ASSYR}, rank behind rank to the hills. Very wide view.", "The small man in red gestures; the army stands motionless.")
M('G31a', "In warm evening light a man of Judah sits with his wife and two small children under his own vine beside a fig tree and a stone well, and eats grapes. {FOUR}. Medium-wide view.", "The children eat grapes; the father leans back. Everyone keeps his place.", 4)
M('G31b', "Close view: clear water is drawn up in a leather bucket out of a stone cistern in evening light, figs and grapes on its edge. {HANDS}: exactly two hands.", "The hands lift the full bucket a little higher; the water stays in it.", 0)
M('G32a', "Under a grey sky a long line of captives, {JUDP}, with bundles walks away from their land along an endless road, guarded by {ASSYR}. {NOBLOOD}. Wide view.", "The line walks slowly on in the direction it already faces.")
M('G32b', "{EMPTY}. A strange, wide, flat land with broad rivers, endless fields of ripe grain, vineyards and olive trees in golden light. Very wide view.", "The ripe grain moves slowly in the wind.", 0)
M('G33a', "In a dark storehouse stand and lie carried-off idols of many lands, of stone, bronze and wood, stiff, with blank eyes, tied with ropes and covered with dust. {NOPEOPLE}. {NOWRITE}. Medium view.", "", 0)
M('G34a', "{EMPTY}. The burnt, broken walls of a great city on a green hill, empty, crows over them. Grey light. Wide view.", "", 0)
M('G35a', "Close view of {RABSH}, his face red with shouting, one fist lifted toward the wall. {ONE}. Dark sky behind.", "He shouts one last sentence, his fist lifted and still.", 1)
M('G36a', "The whole length of {WALLJ}, close-packed with silent men, women and soldiers of Judah, no mouth open, no hand moving. {GRAVE}. Evening light. Wide view, from below.", "Nobody moves and nobody speaks. The evening light stays as it is.")
M('G36b', "Close view of a boy of about twelve on the wall who presses his lips together, his grandfather's hand on his shoulder. {TWO}. {GRAVE}. Open sky behind.", "The boy looks down, his lips pressed together; the hand on his shoulder stays.", 2, 'I')
M('G37a', "In {THRONEJ}: {ELIAKIM}, {SHEB}, and {JOAH}, stand with their robes torn at the breast before {HEZEKIAH}, who has risen from his seat. {FOUR}: four men. {GRAVE}. Medium-wide view.", "Eliakim speaks low; the king stands still, one hand on the arm of his seat.", 4)
M('G37b', "Close view of {HEZEKIAH}, his brown face grave and shaken, his eyes lowered and full of pain, his lips closed, his hand gripping the collar of his robe. {ONE}. {HALLBG}.", "He listens, quite still, and closes his eyes slowly.", 1)

NOTES = [
 "Text: selected whole verses, one beat per verse, cut from the BSB by program: 2 Kings 18:1-4, 18:6; 2 Chronicles 29:3-5, 29:10, 29:16, 29:28, 30:1, 30:10-11, 30:13, 30:26-27; 2 Kings 18:13-16; 2 Chronicles 32:2-8; 2 Kings 18:17-37 complete. The two books are told in the order of the events as 2 Chronicles gives them; both accounts are not harmonised beyond that. 2 Kings 18:9-12 (the fall of Samaria) is told in s06e03a.",
 "Speakers: N narrator; HE Hezekiah; RA the Rabshakeh; EL Eliakim; PE the people. His words quote others (the LORD, Hezekiah): he stays the speaker.",
 "Still ids: A = 2 Kings 18:1-6, B = 2 Chronicles 29, C = 30, D = 2 Kings 18:13-16, E = 2 Chronicles 32, F and G = 2 Kings 18:17-37, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized.",
 "18:4 the bronze snake of Moses is broken; its pole has no crossbeam. The Assyrian dress (pointed helmets, scale shirts, fringed robes, curled beards) follows the kind of clothing known from Assyrian palace reliefs (I). Whether the tribute of 18:14-16 and the threat of 18:17 belong to one campaign is not decided. The LORD is not pictured. 18:27 is spoken as written and pictured only by the speaker's scorn. E04b, the tunnel, is inferred from 2 Kings 20:20 and 2 Chronicles 32:30.",
]
finish(ID, "In Whom Are You Trusting?", "2 Kings 18; 2 Chronicles 29-32", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of 2 Kings 18 and 2 Chronicles 29, 30 and 32.", "The imagery is artistic interpretation."], w['style'], takes=2)
