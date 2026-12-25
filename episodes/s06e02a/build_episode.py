#!/usr/bin/env python3
"""Builds episodes/s06e02a/episode.json (2 Kings 1-3, selected verses; a lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e02a'; p = L('s06e01d'); c = L('s06e01c'); a = L('s06e01b')
C = {k: p['characters'][k] for k in ['ELIJAH', 'ELISHA', 'JEHOSH']}
C['ELISHA_P'] = {"name": "Elisha the prophet", "ref": "refs/REF-ELISHA-PROPHET.jpg", "voice": "am_puck -2",
  "desc": "Elisha the prophet, a strong, stocky Israelite man of about forty with sun-browned olive skin, a round, open, serious face with a short, broad nose, warm brown eyes and thick dark eyebrows, a bald crown with only short dark hair at the sides and back of his head, and a full, dark-brown beard, wearing a calf-length long-sleeved tunic of dull olive-green wool with a wide leather belt, over his shoulders a heavy, shaggy, blackish-brown mantle of goat's hair, and worn leather sandals"}
C['JORAM'] = {"name": "Jehoram king of Israel", "ref": "refs/REF-JORAM-ISRAEL.jpg", "voice": "am_liam -2",
  "desc": "Jehoram son of Ahab, king of Israel, a slim, nervous man of about thirty-five with light olive skin, a narrow, sharp face with hollow cheeks, a long, thin nose and quick, suspicious dark-brown eyes, wavy dark-brown hair to his neck and a thin, pointed dark-brown beard, wearing a narrow, plain gold circlet, an ankle-length robe of dark wine-red wool with a grey fringe and a black leather belt with bronze plates"}
B = {k: p['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'ISR', 'GRAVE', 'PALACE', 'PALBG', 'JUDAH', 'HILLBG', 'ANGELB', 'MOUNTBG']}
B.update({
 "AHAZ": "Ahaziah king of Israel, a pale, heavy, fleshy man of about thirty with light olive skin, a broad, puffy, sick face with a double chin, close-cropped, sweaty black hair and a short, wide black beard trimmed square",
 "BEDR": "an upper chamber of the palace with plain cream-coloured stone walls and a low wooden bed with dark-red wool covers",
 "MESS": "three messengers, bearded Israelite men in short, dusty brown and grey tunics",
 "SOLDI": "soldiers of Israel, bearded men with olive-brown skin in knee-length tunics of dark-red and brown wool with leather corselets, plain round bronze caps and spears",
 "CAPT": "a captain, a hard, broad-faced, bearded man of about forty in a leather corselet over a dark-red tunic with a plain round bronze cap",
 "HILLT": "a bare, rounded, grassy hilltop with one flat rock",
 "JORDR": "the river Jordan, a wide, fast, grey-green river between reeds, willows and tamarisks",
 "SONSP": "sons of the prophets, bearded Israelite men between twenty-five and fifty in plain, ankle-length tunics of grey, brown and cream wool with simple cloaks",
 "DRYBED": "two smooth, upright, low walls of clear grey-green river water, and between them a straight way of dry, pale river stones",
 "FIRECH": "a chariot made wholly of golden-red fire, drawn by horses made wholly of golden-red fire, without a driver",
 "JERIC": "a small town of flat-roofed mud-brick houses among date palms at the foot of bare, brown hills",
 "MESHA": "Mesha king of Moab, a big, thick-set man of about fifty-five with dark olive skin, a square, black-and-grey beard and long black hair bound with a gold band, in a long, wrapped robe of dark blue and ochre stripes",
 "EDOMK": "the king of Edom, a lean, red-brown-skinned man of about fifty with a short, reddish beard, in a long robe of rust-red wool with a plain bronze band round his head",
 "ARMY3": "a very long column of soldiers with spears, pack donkeys and cattle",
 "DESERT": "a hot, dry, waterless desert valley of cracked, red-yellow ground between bare, red cliffs",
 "MOABS": "soldiers of Moab, black-bearded men with dark olive skin in knee-length tunics of dark blue and ochre with round hide shields and spears, their heads bound with cloth bands, without helmets",
})
VO = {"AZ": "am_echo 1", "AN": "am_michael -1", "G": "bm_george -2", "SM": "am_eric", "CA": "am_fenrir -1", "EL": C['ELIJAH']['voice'], "ES": C['ELISHA']['voice'], "SP": "bm_lewis", "CI": "bm_daniel", "BO": "am_puck 3", "JO": C['JORAM']['voice'], "JH": C['JEHOSH']['voice'], "SV": "am_liam", "MO": "am_onyx -1"}
n = 0
def say(ch, v, who=None, open_=False):      # words inside the double quotation marks go to who (a list: one speaker per quotation); open_ = the quotation was opened in an earlier verse
    global n
    segs = []; inq = open_; q = 0
    for part in re.split('([“”])', bsb.verse('2KI', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert who or not inq, (ch, v); w = who if not isinstance(who, list) else who[min(q, len(who) - 1)]
            segs.append({"sp": w if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"b2ki{ch}_{v:02d}", "ref": {"book": '2KI', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(1, 2, 'AZ'), (1, 3, 'AN'), (1, 4, 'AN', 1), (1, 7, 'AZ'), (1, 8, ['SM', 'SM', 'AZ']), (1, 9, 'CA'), (1, 10, 'EL'), (1, 13, 'CA'), (1, 14, 'CA', 1), (1, 15, 'AN'), (1, 17),
          (2, 1), (2, 2, ['EL', 'ES']), (2, 6, ['EL', 'ES']), (2, 7), (2, 8), (2, 9, ['EL', 'ES']), (2, 10, 'EL'), (2, 11), (2, 12, 'ES'), (2, 13), (2, 14, 'ES'), (2, 15, 'SP'), (2, 19, 'CI'), (2, 20, 'ES'), (2, 21, 'ES'), (2, 22), (2, 23, 'BO'), (2, 24),
          (3, 1), (3, 4), (3, 5), (3, 7, ['JO', 'JH']), (3, 9), (3, 10, 'JO'), (3, 11, ['JH', 'SV']), (3, 12, 'JH'), (3, 14, 'ES'), (3, 15, 'ES', 1), (3, 16, 'ES'), (3, 17, 'ES', 1), (3, 18, 'ES', 1), (3, 20), (3, 22), (3, 23, 'MO'), (3, 24), (3, 26), (3, 27)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people'}
SHUT = " All lips stay closed; nobody smiles."
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from the first frame to the last; nobody enters and nobody leaves the picture." if k else " Nobody enters and nobody leaves the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
SH = "full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-JORAM-ISRAEL', "Character reference sheet of {JORAM}: " + SH)
REF('REF-ELISHA-PROPHET', "Character reference sheet of the same man ten years later in other clothes, {ELISHA_P}: " + SH, ['ELISHA'])

# ===== A: 2 Kings 1, Ahaziah and the fire
M('A02a', "Night. From a broken wooden lattice high up in a palace wall splinters of wood fall down into a dark courtyard. {NOPEOPLE}. Wide view, from below.", "")
M('A02b', "{AHAZ}, lies injured in {BEDR}, bandaged with plain linen, and gives an order with a weak hand to {MESS}, who stand at the bed. {FOUR}. {NOBLOOD}. Medium-wide view.", "Only the man in the bed speaks, weakly; the three stand still.", 4)
M('A03a', "On a hill road {ELIJAH}, turns his head toward {ANGELB}, who stands beside him in the evening light and speaks. {TWO}. {NOHALO}. {HILLBG}. Medium-wide view.", "Only the man in white speaks, calmly; the old man listens." + LIPS, 2)
M('A03b', "{ELIJAH}, stands in the middle of a road with raised hand and stops {MESS}, who shrink back. {FOUR}. {HILLBG}. Medium-wide view, from the side.", "The old man stands with raised hand; the three stand still." + SHUT, 4)
M('A04a', "Close view of {ELIJAH}, speaking a hard word, his grey eyes fixed on someone. {ONE}. {HILLBG}. {NOHALO}.", "He speaks slowly and sternly, his head still." + LIPS, 1)
M('A04b', "{ELIJAH}, walks away along a hill road in the dusk, seen from behind, his shaggy mantle on his shoulders. {ONE}. Wide view.", "He walks slowly on, away from us.", 1)
M('A07a', "{MESS}, stand with lowered heads before the bed of {AHAZ}, who has raised himself on one elbow and questions them, alarmed. {FOUR}. {BEDR}. Medium view.", "Only the man in the bed speaks; the three stand still." + LIPS, 4)
M('A08a', "Close view of {AHAZ}, who understands, fear and anger in his feverish face. {ONE}. {PALBG}.", "He breathes fast; his head stays still." + SHUT, 1)
M('A08b', "Close view: a wide, plain leather belt round the waist of a man in a shaggy, blackish-brown goat-hair mantle over a brown tunic. No face. {ONE}. {HILLBG}.", "")
M('A09a', "{ELIJAH}, sits alone and calm on {HILLT}. Far below, on a path, {CAPT}, comes up with a long row of {SOLDI}. Seen from the side. Wide view.", "The old man sits still; the soldiers far below climb slowly.")
M('A09b', "{CAPT}, stands below the hilltop and calls up a harsh command, one arm stretched out; behind him {SOLDI}. {HILLBG}. Medium view.", "Only the captain calls out, his arm still; the soldiers stand still." + LIPS)
M('A10a', "Close view of {ELIJAH}, sitting, who lifts his face and one hand to a darkening sky. {ONE}. {NOHALO}. Low view.", "He speaks, his hand lifted, his head still." + LIPS, 1)
M('A10b', "A broad, blinding sheet of fire falls from a dark sky on the slope of a hill and covers it with light. {NOPEOPLE}. No bodies. Very wide view.", "The fire burns bright and stays the same size.", 0)
M('A10c', "Thin smoke drifts over a scorched, black slope; a round bronze cap lies in the ash. {NOPEOPLE}. No bodies. {NOBLOOD}. Wide view.", "")
M('A13a', "{CAPT}, leads a third row of {SOLDI}, slowly up a path beside a black, scorched slope; all look anxiously at the sky. {GRAVE}. No bodies. Wide view.", "")
M('A13b', "On {HILLT}, {CAPT}, has laid down his cap and spear and kneels with folded hands before {ELIJAH}, who sits on the rock and looks down at him. {TWO}. {HILLBG}. Medium view, from the side.", "Only the kneeling man speaks, pleading; the old man looks at him." + LIPS, 2)
M('A14a', "Close view of {CAPT}, bareheaded, short black hair, his eyes wet, pleading for his life and his men. {ONE}. {HILLBG}.", "He pleads quietly, his head still." + LIPS, 1)
M('A14b', "Behind a kneeling captain, seen from behind, wait frightened {SOLDI}, on the slope beside a black, scorched strip of ground. {GRAVE}. No bodies. Wide view.", "")
M('A15a', "{ELIJAH}, has risen and walks down the hill beside {CAPT}, the soldiers following at a respectful distance. {GRAVE}. Wide view, from the side.", "The two men in front walk slowly on; the others follow.")
M('A17a', "The empty, unmade bed in {BEDR}, a narrow gold circlet lying on the dark-red cover in cold morning light. {NOPEOPLE}. Medium view.", "")
M('A17b', "In {PALACE}, {JORAM}, sits down on the throne, his hands on the armrests, his eyes watchful. {ONE}. {GRAVE}. Medium-wide view.", "He sits still; only his eyes move slowly to the side." + SHUT, 1)

# ===== B: 2 Kings 2, the chariot of fire
M('B01a', "{ELIJAH}, and {ELISHA}, walk side by side along a high road, seen from behind, and before them on the horizon stands a huge, slowly turning, dark cloud. {TWO}. {NOHALO}. Very wide view.", "The two walk slowly on, away from us; the cloud stays as it is painted.", 2)
M('B02a', "At a fork in the road {ELIJAH}, holds up one hand to make {ELISHA}, stay behind. {TWO}. {HILLBG}. Medium view, from the side.", "Only the old man speaks; the bald man listens." + LIPS, 2)
M('B02b', "Close view of {ELISHA}, shaking his head, faithful and determined. {ONE}. {HILLBG}.", "He speaks firmly, his head almost still." + LIPS, 1)
M('B06a', "{ELIJAH}, stands before a small town among palms and points toward a far, green river line, while {ELISHA}, takes hold of his mantle and does not let go. {TWO}. {MOUNTBG}. Medium-wide view.", "The two stand still; the bald man keeps hold of the mantle.", 2)
M('B06b', "The two, {ELIJAH}, and {ELISHA}, walk down a dusty path toward the green valley of the Jordan. {TWO}. Seen from the side. Wide view.", "The two walk slowly on side by side.", 2)
M('B07a', "On a rise stand many {SONSP}, in a long row, seen from behind, and look down at two tiny men on the bank of {JORDR}, far away. Very wide view.", "The men stand still and watch.")
M('B08a', "{ELIJAH}, stands on the bank of {JORDR}, and strikes the water with his mantle, rolled up like a thick rope; {ELISHA}, stands behind him. {TWO}. Medium-wide view, from the side.", "The rolled mantle lies on the water; the two stand still.", 2)
M('B08b', "{ELIJAH}, and {ELISHA}, small, walk between {DRYBED}. {TWO}. {NOHALO}. Seen from behind. Wide view.", "The two walk slowly on, away from us; the walls of water stand still like glass.", 2)
M('B09a', "On a dry plain {ELIJAH}, has stopped and turns to {ELISHA}, one hand on his shoulder. {TWO}. {MOUNTBG}. Medium view, from the side.", "Only the old man speaks, kindly; the other looks at him." + LIPS, 2)
M('B09b', "Close view of {ELISHA}, asking, humble and earnest, his eyes wet. {ONE}. {MOUNTBG}.", "He speaks quietly, his head still." + LIPS, 1)
M('B10a', "Close view of {ELIJAH}, thoughtful, his look going past us into the distance, the wind in his hair. {ONE}. {NOHALO}. {MOUNTBG}.", "He speaks slowly, his head still." + LIPS, 1)
M('B10b', "{ELIJAH}, and {ELISHA}, walk side by side over a dry plain, deep in talk, a bank of dark cloud gathering behind them. {TWO}. {NOHALO}. Seen from the front. Medium-wide view.", "The two walk slowly on, talking quietly." + LIPS, 2)
M('B11a', "Out of a dark sky {FIRECH}, storms down between two men on a bare plain, tiny in the foreground, who are thrown apart to the left and the right. Exactly two people. Very wide view.", "The horses and the chariot of fire blaze; the two small men stand apart, their arms before their faces.", 2)
M('B11b', "{FIRECH}. It rushes past close to us through a dark sky full of sparks and wind and fills the whole picture, seen from the side; exactly two horses. No ground, no people, no onlookers anywhere. Dynamic, wide view.", "The fire flickers over the horses and wheels; they gallop on.", 0)
M('B11c', "A mighty whirlwind of dark cloud and golden light reaches from the plain up into the sky, and high in it, tiny, seen from behind, a man with a shaggy, dark mantle is carried up. {ONE}. {NOHALO}. Very wide view, from below.", "The cloud turns very slowly; the tiny man rises and stays tiny.", 1)
M('B12a', "{ELISHA}, stands on the plain with arms stretched up and cries out to the sky, golden light on his face. {ONE}. {NOHALO}. Medium-wide view.", "He cries out, his arms lifted; his feet stay where they are.", 1)
M('B12b', "Close view of {ELISHA}, on his knees, weeping, as he tears the front of his olive-green tunic at the neck with both hands. {ONE}. {MOUNTBG}. Fully dressed.", "", 1)
M('B13a', "Close view from above: a heavy, empty, dark-brown cloak of rough, shaggy cloth lies flat and crumpled on bare, dusty ground, its folds and its neck opening clearly seen; beside it lie the shadow and the sandalled feet of a man. It is only a garment: no animal, no head, no legs of an animal.", "", 1)
M('B13b', "{ELISHA}, stands alone on the bank of {JORDR}, the shaggy, dark goat-hair mantle in both hands, and looks at the water. {ONE}. {NOHALO}. Medium-wide view.", "He stands still and looks at the water." + SHUT, 1)
M('B14a', "{ELISHA}, strikes the water of {JORDR}, with the rolled-up, dark, shaggy mantle and calls out. {ONE}. Medium view, from the side.", "He calls out; the rolled mantle lies on the water.", 1)
M('B14b', "{ELISHA_P}, walks alone toward us between {DRYBED}. {ONE}. {NOHALO}. Wide view.", "He walks slowly toward us; the water on both sides lies still like glass.", 1)
M('B15a', "On the river bank many {SONSP}, bow down to the ground before {ELISHA_P}, who stands before them, moved. {NOHALO}. Medium-wide view, from the side.", "The men stay bowed; the man in the dark mantle stands still." + SHUT)
M('B15b', "Close view of three {SONSP}, side by side, looking in awe at someone on the right. {THREE}. {GRAVE}. {HILLBG}.", "", 3)
M('B19a', "Before {JERIC}, three elders of the city in long brown robes show {ELISHA_P}, a dried-up field with withered plants. {FOUR}. {GRAVE}. Medium-wide view.", "One elder speaks and points at the field; the others stand still.", 4)
M('B19b', "Close view: a woman's hand lets cloudy, brownish water run back out of a clay cup beside a withered little fig tree. {HANDS}: exactly one hand.", "")
M('B20a', "Close view: a man's hands pour coarse white salt into a new, clean, reddish clay bowl. {HANDS}: exactly two hands. {MOUNTBG}.", "")
M('B21a', "{ELISHA_P}, stands at a spring under palms and casts white salt from a clay bowl into the water. {ONE}. {NOHALO}. Medium view.", "He holds the bowl over the water; a little white salt falls.", 1)
M('B21b', "Very close view: coarse white salt sinks into a dark spring pool, and round it the water grows clear down to the pebbles. {NOPEOPLE}.", "")
M('B22a', "Clear, fresh water runs from a spring through green gardens with palms, vegetables and flowers; women fill jars, children drink. Bright light. {NOHALO}. Wide view.", "The water runs quietly; the people hold still.")
M('B23a', "{ELISHA_P}, walks alone up a stony hill road beside a dark oak wood; far behind him, before a town gate, a crowd of half-grown youths waves and jeers. {GRAVE} in the foreground. Wide view.", "The man walks slowly on; the far youths wave.")
M('B23b', "A noisy crowd of half-grown youths of about sixteen in short tunics, mocking, one of them with his hand on his own head. {HILLBG}. Medium view.", "One youth calls out; the others stand still.")
M('B24a', "{ELISHA_P}, has turned round on the road and looks back, his face dark and grave, one hand lifted. {ONE}. {NOHALO}. Dark oak wood behind him. Medium view.", "He stands still with lifted hand." + SHUT, 1)
M('B24b', "Exactly two big, full-grown brown bears of the same size stand side by side at the edge of a dark oak wood on an empty, stony road, their jaws open, growling. No cub. {NOPEOPLE}. {NOBLOOD}. Wide view.", "The two bears stand at the edge of the wood and growl; exactly two bears.", 0)
M('B24c', "The empty, stony road before a town in dull light, a few sandals and a stick lost in the dust. {NOPEOPLE}. {NOBLOOD}. Wide view.", "", tag='I')

# ===== C: 2 Kings 3, the valley full of water
M('C01a', "{JORAM}, stands on the battlements of a hill city of cream-coloured stone and looks over his land. {ONE}. {GRAVE}. Medium-wide view.", "He stands still; the wind moves the fringe of his robe a very little." + SHUT, 1)
M('C04a', "{MESHA}, stands on a hill among countless white sheep and rams that cover the hills of Moab as far as the eye can see. {ONE}. Wide view.", "The sheep graze quietly; the man stands still.", 1)
M('C04b', "Close view: great, full sacks of white wool are loaded on kneeling donkeys and camels by servants in striped tunics. Medium view.", "")
M('C05a', "{MESHA}, sits on a plain stone seat and with a hard face breaks a clay tablet over his knee. {ONE}. {NOWRITE}. Medium view.", "", 1, 'I')
M('C07a', "{JORAM}, and {JEHOSH}, stand facing each other in a stone hall and clasp each other by the forearms. {TWO}. {PALBG}. {GRAVE}. Medium view, from the side.", "The two stand still and look at each other; the man in green speaks quietly." + LIPS, 2)
M('C07b', "In a wide valley long rows of {SOLDI}, on the left and {JUDAH}, on the right march together toward the south, horses among them. Dust. Very wide view, from above.", "")
M('C09a', "{ARMY3}, winds through {DESERT}. At its head ride three kings on brown horses, tiny, one in wine-red, one in green, one in rust-red. A white, empty, hot sky: no fire, no smoke. Very wide view.", "The column moves very slowly on.")
M('C09b', "Close view: a soldier turns an empty leather water bag upside down over his open hand; not one drop falls. {ONE}. {DESERT}.", "He holds the empty bag; nothing falls out of it.", 1)
M('C09c', "Exhausted cattle and donkeys lie on cracked, dry ground with hanging heads; soldiers sit beside them in the thin shade of a cliff. {NOBLOOD}. Wide view.", "")
M('C10a', "{JORAM}, throws up both hands in despair before {JEHOSH}, and {EDOMK}. {THREE}. {DESERT}. Medium-wide view.", "Only the man in wine-red speaks, his hands lifted; the two others stand still." + LIPS, 3)
M('C11a', "Close view of {JEHOSH}, dusty, calm, asking, one finger raised. {ONE}. {DESERT}.", "He speaks calmly, his head still." + LIPS, 1)
M('C11b', "A young servant with uncovered, tousled hair, in a short, dusty grey tunic, stands in the middle and points with his outstretched arm to the far edge of the camp; {JORAM}, on the left and {JEHOSH}, on the right listen to him, both their arms hanging down. {THREE}. Only the servant points. {DESERT}. Medium view.", "Only the young servant speaks and points; the kings listen.", 3)
M('C12a', "The three kings, {JORAM}, {JEHOSH}, and {EDOMK}, come on foot to a plain, brown tent in the desert, before which {ELISHA_P}, stands and waits. {FOUR}. {GRAVE}. Wide view.", "The four stand still and look at one another." + SHUT, 4)
M('C14a', "Close view of {ELISHA_P}, looking sternly at someone on the left. {ONE}. {NOHALO}. {DESERT}.", "He speaks sternly, his head still." + LIPS, 1)
M('C14b', "{JORAM}, on the left, has lowered his eyes, stung; {JEHOSH}, beside him, looks up quietly. {TWO}. {GRAVE}. {DESERT}. Medium view.", "", 2)
M('C15a', "At dusk before a brown tent a white-bearded musician sits on a stone and plays a small wooden harp, and {ELISHA_P}, sits near him with closed eyes, his head lifted, listening. {TWO}. {NOHALO}. Medium view.", "The musician's fingers move softly on the strings; the other sits still.", 2)
M('C16a', "By torchlight many soldiers dig long ditches with wooden spades and hoes in the dry bottom of a valley. {DESERT}. Wide view.", "")
M('C17a', "Night. A dry valley full of long, empty, dark ditches lies under a clear, still, starry sky; no wind, no cloud. {NOPEOPLE}. Very wide view.", "")
M('C18a', "Close view of {ELISHA_P}, speaking with quiet certainty, starlight and the glow of a fire on his face. {ONE}. {NOHALO}. Dark background.", "He speaks quietly, his head still." + LIPS, 1)
M('C20a', "First light in a dry, bare desert valley between red cliffs: broad, shining water comes flowing silently over the cracked, red-yellow ground from the far end of the valley and fills one long, straight, hand-dug ditch after another. No grass, no trees. {NOPEOPLE}. Very wide view, from above.", "The water glides slowly forward along the ditches, flat and calm.", 0)
M('C20b', "Soldiers, cattle and donkeys kneel and stand side by side at a ditch full of clear water and drink, overjoyed. Morning light. {NOHALO}. Medium-wide view.", "The animals and men drink.")
M('C22a', "Sunrise over a desert valley: the still water in all the ditches shines blood-red in the red morning sun. {NOPEOPLE}. Very wide view.", "")
M('C22b', "{MOABS}, seen from behind and the side, stand on a ridge at sunrise, shade their eyes with their hands and stare down into a bare valley, where still water in many long ditches mirrors the red morning sky and looks like blood. No fire, no smoke. Medium-wide view.", "The men stand still and stare.")
M('C23a', "{MOABS}, run shouting down a slope, without order, some throwing away their shields to have their hands free. {NOBLOOD}. Wide view.", "The men run on down the slope.")
M('C24a', "From behind a low rise before a camp of tents rows of {SOLDI}, stand up all at once with levelled spears; before them {MOABS}, stop in terror. {NOBLOOD}. No fighting. Wide view.", "The rows stand with levelled spears; the men before them stand still.")
M('C24b', "Seen from far away: a scattered crowd of small figures flees through clouds of dust over the hills of Moab. {NOBLOOD}. No bodies. Very wide view.", "The small figures hurry on, away from us.")
M('C26a', "{MESHA}, on the wall of a hill fortress of rough stone, looks down, beset, at the campfires of a great army all round. {ONE}. Dusk. Medium-wide view.", "He stands still; only his chest heaves.", 1)
M('C26b', "A close troop of {MOABS}, seen from behind, stands in a dark gateway, pushed back, their swords lowered. {NOBLOOD}. Medium view.", "")
M('C27a', "Seen from very far away at nightfall: a lonely hill fortress of dark stone against a red sky, and on its wall one single great fire with a high column of black smoke. No people can be made out. Very wide view.", "")
M('C27b', "Close view of the faces of three {SOLDI}, looking up at something out of the picture, horrified and silent, a red glow on them. {THREE}. Night.", "The three stare, motionless." + SHUT, 3)
M('C27c', "A long, silent column of soldiers goes home through a grey, empty valley in the rain, seen from behind. {GRAVE}. Very wide view.", "The column moves slowly on, away from us.")

NOTES = [
 "Text: selected, whole verses of 2 Kings 1 to 3; every word verbatim BSB, one beat per verse. Spoken: 1:2-4, 7-10, 13-15, 17; 2:1-2, 6-15, 19-24; 3:1, 4-5, 7, 9-12, 14-18, 20, 22-24, 26-27. Left out: 1:1, 5-6, 11-12 (the second captain, named in 1:14), 16 (repeats verse 4), 18; 2:3-5, 16-18, 25; 3:2-3, 6, 8, 13, 19, 21, 25. Nothing is summed up. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, AZ Ahaziah, AN the angel, SM the messengers, CA the captains, EL Elijah, ES Elisha, SP the sons of the prophets, CI the men of the city, BO the boys, JO Jehoram (Joram) of Israel, JH Jehoshaphat, SV a servant, MO the Moabites. Elisha's words of the LORD (3:16-18) are in his own voice.",
 "Still ids: A = chapter 1, B = 2, C = 3, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Sheets: Elijah s08e05a, Elisha and Jehoshaphat s06e01d. New: REF-ELISHA-PROPHET (derived from REF-ELISHA, with Elijah's mantle, from 2:13 on) and REF-JORAM-ISRAEL (2 Kings 3-9); his looks are I.",
 "1:10 the fire is light on a hillside; afterwards only a cap in the ash. 2:11 the chariot of fire parts the two; Elijah goes up in the whirlwind, as the text says, not in the chariot.",
 "2:23-24 is spoken as written. The BSB says 'boys'; they are painted as half-grown youths (I). The bears are shown at the edge of the wood only; no harmed child is shown.",
 "3:27 is spoken as written. Shown are only a fire far away on a wall, the faces of soldiers and the march home; no child is painted. What the 'great fury' was is not decided.",
]
finish(ID, "The Chariot of Fire", "2 Kings 1-3, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of 2 Kings 1 to 3.", "The imagery is artistic interpretation."], a['style'], takes=2)
from collections import Counter
k = Counter(f"b2ki{'ABC'.index(s['id'][0]) + 1}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(k) == {b['id'] for b in author._beats}, set(k) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / k[b['id']] <= 28: print('  words per picture', b['id'], w, k[b['id']])
