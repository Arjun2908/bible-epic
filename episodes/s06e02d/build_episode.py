#!/usr/bin/env python3
"""Builds episodes/s06e02d/episode.json (2 Kings 9-10, Jehu, selected verses; a lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e02d'; p = L('s06e02a'); c = L('s06e01c'); a = L('s06e01b')
C = {k: p['characters'][k] for k in ['ELISHA_P', 'JORAM']}; C['JEZEBEL'] = c['characters']['JEZEBEL']
C['JEHU'] = {"name": "Jehu", "ref": "refs/REF-JEHU.jpg", "voice": "am_fenrir -1",
  "desc": "Jehu, a commander of Israel of about forty, broad, wiry and restless, with weather-tanned olive-brown skin, a hard, angular face with a jutting chin, a hooked nose, a deep frown line between thick black brows and piercing light-brown eyes, short, coarse black hair and a short, square black beard with a grey streak on the chin, wearing a knee-length tunic of dark-brown wool, a corselet of small overlapping bronze scales, a wide leather belt and leather sandals, bareheaded, with a short dark-red cloak"}
C['AHAZ_J'] = {"name": "Ahaziah king of Judah", "ref": "refs/REF-AHAZIAH-JUDAH.jpg", "voice": "",
  "desc": "Ahaziah king of Judah, a slender young man of about twenty-three with fair olive skin, a smooth, handsome, anxious face with full lips, wide dark eyes and soft, curly black hair, and only a short, thin black beard along the jaw, wearing a plain, wide gold circlet, a knee-length tunic of white linen and a mantle of deep-blue wool with a white fringe"}
C['JEZEBEL_O'] = {"name": "Jezebel in her last years", "ref": "refs/REF-JEZEBEL-OLD.jpg", "voice": "bf_isabella -1",
  "desc": "Jezebel the queen mother at about fifty-five, a Phoenician woman with fair olive, finely wrinkled skin, a cold, proud, narrow face with sunken cheeks, high arched black brows, long green eyes heavily lined with black paint, a thin, straight nose and thin red lips, black hair with broad grey strands braided high on the head under a rich golden diadem, long golden earrings, wearing an ankle-length, long-sleeved, high-necked dress of deep purple with a broad golden collar"}
B = {k: p['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'ISR', 'GRAVE', 'PALBG', 'HILLBG', 'SOLDI', 'SONSP']}
B['CALF'] = a['blocks']['CALF']
B.update({
 "YP": "a young prophet, a thin, quick Israelite man of about twenty with a first, soft beard and tousled dark-brown hair, in an ankle-length tunic of plain grey wool tucked up under his belt, with a brown cloak",
 "OFFJ": "army commanders of Israel, hard, bearded men between thirty and fifty in leather corselets over dark-red and brown tunics, bareheaded",
 "RAMOTH": "a fortress town of rough grey stone on a hill, with a plain courtyard and an outer stone staircase",
 "CHARJ": "a light, open war chariot with exactly two spoked wheels and a waist-high front rail, in which one stands, drawn by two dark-brown horses side by side; not a wagon, no four wheels",
 "JEZR": "Jezreel, a small fortified royal town of pale stone on a low ridge above a wide, green plain, with one square, flat-topped watchtower at its gate",
 "PLAINJ": "a wide, green plain with a long, straight, dusty road",
 "WATCH": "a watchman, a sinewy man of about forty-five with a brown beard in a grey tunic and a leather cap",
 "JEHON": "Jehonadab son of Rechab, a lean, austere old nomad of about sixty with a long, white-streaked beard and a weather-browned face, in a coarse robe of black-and-brown striped goat's wool with a rope belt",
 "BTEMP": "a large, dark temple hall of smooth, dark dressed stone with square pillars, many small bronze lamps and one tall, plain, upright, dark stone pillar at the far end; no writing, no pictures, no statue in human form",
 "BPRIE": "servants of Baal, clean-shaven men with shaven heads in long robes of dark red and black",
 "NOGORE": "No blood, no wounds and no dead bodies anywhere",
})
VO = {"ES": C['ELISHA_P']['voice'], "YP": "am_puck 1", "JU": C['JEHU']['voice'], "CO": "am_eric", "WA": "am_echo", "JO": C['JORAM']['voice'], "HO": "am_liam", "JZ": C['JEZEBEL_O']['voice'], "JN": "bm_lewis -1", "G": "bm_george -2"}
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
for x in [(9, 1, 'ES'), (9, 3, 'ES', 1), (9, 4), (9, 5, ['YP', 'JU', 'YP']), (9, 6, 'YP'), (9, 7, 'YP', 1), (9, 10, 'YP', 1), (9, 11, ['CO', 'JU']), (9, 12, ['CO', 'CO', 'JU']), (9, 13, 'CO'), (9, 16), (9, 17, ['WA', 'JO']), (9, 18, ['HO', 'JU', 'JU', 'WA']), (9, 20, 'WA'), (9, 21, 'JO'), (9, 22, ['JO', 'JU']), (9, 23, 'JO'), (9, 24), (9, 25, 'JU'), (9, 26, 'JU', 1), (9, 27, 'JU'),
          (9, 30), (9, 31, 'JZ'), (9, 32, 'JU'), (9, 33, 'JU'), (9, 35), (9, 36, 'JU'),
          (10, 11), (10, 15, ['JU', 'JN', 'JU', 'JU']), (10, 16, 'JU'), (10, 17), (10, 18, 'JU'), (10, 19, 'JU', 1), (10, 21), (10, 23, 'JU'), (10, 25, 'JU'), (10, 26), (10, 27), (10, 28), (10, 29), (10, 30, 'G'), (10, 31), (10, 35)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people'}
SHUT = " All lips stay closed; nobody smiles."
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from the first frame to the last; nobody enters and nobody leaves the picture." if k else " Nobody enters and nobody leaves the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
SH = "full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-JEHU', "Character reference sheet of {JEHU}: " + SH); REF('REF-AHAZIAH-JUDAH', "Character reference sheet of {AHAZ_J}: " + SH)
REF('REF-JEZEBEL-OLD', "Character reference sheet of the same woman twenty years later, {JEZEBEL_O}: " + SH, ['JEZEBEL'])

# ===== A: 2 Kings 9
M('A01a', "In a plain room {ELISHA_P}, hands a small, round clay flask to {YP}, who listens eagerly. {TWO}. {PALBG}. {NOHALO}. Medium view, from the side.", "Only the bald man speaks, quietly; both hands stay on the flask." + LIPS, 2)
M('A01b', "Close view of {YP}, tucking the hem of his grey tunic up under his belt, eager and nervous. {ONE}. {PALBG}.", "", 1)
M('A03a', "Close view of {ELISHA_P}, speaking low and urgently, one finger raised. {ONE}. {NOHALO}. {PALBG}.", "He speaks low, his finger raised, his head still." + LIPS, 1)
M('A03b', "Close view: the hand of a young man in a grey wool sleeve holds a small, round clay flask with a wooden stopper tightly against his chest. {HANDS}: exactly one hand.", "")
M('A04a', "{YP}, runs along a hill road in the evening toward {RAMOTH}. {ONE}. Seen from behind. Wide view.", "He runs on toward the fortress, seen from behind.", 1)
M('A05a', "In the courtyard of {RAMOTH}, several {OFFJ}, sit in a circle on benches, among them {JEHU}; before them stands {YP}, out of breath, and looks straight at Jehu. Medium-wide view.", "Only the young man speaks; the men look up at him.")
M('A06a', "In a dim inner room {JEHU}, kneels, his head bowed, and {YP}, stands beside him and holds a small clay flask upside down over his head; his black hair shines with oil. {TWO}. {PALBG}. {NOHALO}. Medium view.", "", 2)
M('A06b', "Close view of {JEHU}, kneeling, oil shining on his hair and forehead, his eyes wide open, struck. {ONE}. {PALBG}. {NOHALO}.", "He looks up slowly, breathing hard." + SHUT, 1)
M('A07a', "Close view of {YP}, pale, speaking a terrible word, his eyes wide. {ONE}. {PALBG}.", "He speaks quickly and gravely, his head still." + LIPS, 1)
M('A07b', "Painted as a memory in dull light: broken staffs and torn prophets' cloaks of brown wool lie scattered before a dark cave under a red evening sky. {NOPEOPLE}. {NOGORE}. Wide view.", "", tag='I')
M('A10a', "Painted as a warning: lean, wild dogs prowl at dusk under a palace wall of pale stone. {NOPEOPLE}. {NOGORE}. Wide view.", "The dogs stand still and sniff the air.", 0)
M('A10b', "{YP}, has torn open a wooden door and flees out into the night, his cloak flying. {ONE}. Seen from behind. Medium-wide view.", "He runs away from us into the dark.", 1)
M('A11a', "{JEHU}, his hair still wet with oil, comes out into the torchlit courtyard before {OFFJ}, who sit there and look at him, curious and mocking. {GRAVE} on Jehu's face. Medium-wide view.", "One sitting man speaks; the man in bronze scales shrugs.")
M('A12a', "Close view of two {OFFJ}, leaning forward, impatient, one with his hand demanding held out. {TWO}. Night, torchlight from the left. Dark stone wall behind.", "One of them speaks; his hand stays held out.", 2)
M('A12b', "Close view of {JEHU}, by torchlight, slowly telling what has happened. {ONE}. Dark stone wall behind him.", "He speaks slowly, his head still." + LIPS, 1)
M('A13a', "{OFFJ}, throw their cloaks of dark red, brown and grey over a bare outer stone staircase, on which {JEHU}, stands upright, the red cloak on his shoulders. Night, torchlight. Medium-wide view.", "The cloaks lie on the steps; the men lift their fists and call out; the man on the stairs stands still.")
M('A13b', "Close view: one man of the {OFFJ}, blows a long, curved ram's horn with full cheeks against a dark sky with sparks. {ONE}.", "He holds the horn at his mouth and blows.", 1)
M('A16a', "At dawn {JEHU}, stands in {CHARJ}, the reins in his hands, and drives off at a gallop, a troop of chariots behind him in the dust. Seen exactly from the side. Dynamic, wide view.", "The horses gallop on toward the right; dust flies up behind.")
M('A16b', "{JORAM}, sits wrapped in a blanket on a low couch, a linen bandage round his upper arm, and beside him stands {AHAZ_J}. {TWO}. {PALBG}. {NOBLOOD}. Medium view.", "The two look at each other, motionless." + SHUT, 2)
M('A17a', "{WATCH}, stands on the flat top of a stone tower and points into the distance, where on {PLAINJ}, a small cloud of dust rises. {ONE}. Wide view.", "He points and calls out; the cloud of dust stays far away.", 1)
M('A17b', "Close view of {JORAM}, uneasy, giving an order. {ONE}. {PALBG}.", "He speaks quickly, his eyes moving." + LIPS, 1)
M('A18a', "On {PLAINJ}, a single rider in a short grey tunic has stopped before {CHARJ}, in which {JEHU}, stands and with a hard face points behind him. Seen from the side. Wide view.", "The man in the chariot points behind him; the horses stand and toss their heads.")
M('A18b', "Seen from a high stone tower: far below on a straight road a tiny rider joins the end of a row of chariots that comes on in dust. Very wide view.", "")
M('A20a', "{JEHU}, in {CHARJ}, drives like a madman straight across the plain, leaning far forward, the reins in both fists, his cloak and the horses' manes flying, clods of earth in the air. {ONE}. Seen exactly from the side. Dynamic view.", "The horses gallop wildly; he leans forward and shakes the reins.", 1)
M('A21a', "Before the gate of {JEZR}, two chariots set out side by side: in one stands {JORAM}, in the other {AHAZ_J}. Seen from the side. Wide view.", "The horses pull forward slowly toward the left.")
M('A21b', "Close view of {AHAZ_J}, standing in a chariot, the reins in his hands, anxious, his curly hair in the wind. {ONE}. Green plain behind him.", "", 1)
M('A22a', "In a fallow field by broken vineyard walls two chariots have stopped, facing each other: on the left {JEHU}, on the right {JORAM}. Seen from the side. Threatening sky. Wide view.", "The two men stand facing each other, motionless; the horses toss their heads.")
M('A22b', "Close view of {JEHU}, answering with contempt, his jaw set. {ONE}. Dark, stormy sky behind him.", "He speaks hard and slowly, his head still." + LIPS, 1)
M('A23a', "{JORAM}, tears the reins of his chariot round with a cry, terror in his face, and looks over to {AHAZ_J}, in a second chariot. {TWO}. Dust. Medium-wide view.", "He pulls at the reins and calls out; the other turns his head.", 2)
M('A24a', "{JEHU}, stands in his chariot and draws a great bow with an arrow to the full, one eye narrowed. {ONE}. {NOGORE}. Stormy sky. Medium view, from the side.", "He holds the bow drawn, quite still.", 1)
M('A24b', "{CHARJ}, stands still, quite empty, in the middle of a wide, fallow field under a stormy sky, the reins trailing on the ground, the horses with lowered heads. {NOPEOPLE}. {NOGORE}. Seen from the side. Wide view.", "")
M('A25a', "{JEHU}, in his chariot, points down at a fallow field beside a broken vineyard wall and speaks to an officer in a leather corselet, who stands at the wheel. {TWO}. {GRAVE}. Medium view.", "Only the man in the chariot speaks; he points down at the field." + LIPS, 2)
M('A25b', "Painted as a memory, all seen from behind: in front, on a dusty road, a king in a crimson robe stands in a light war chariot with exactly two wheels, drawn by two brown horses; close behind him two younger men in leather ride side by side on brown horses. A dark, heavy sky. {THREE}. Wide view.", "", 3)
M('A26a', "Painted as a memory in cold light: an old vineyard, its walls torn down, its vines pulled out, lies deserted beside a royal palace of pale stone; one single, crushed bunch of grapes in the foreground. {NOPEOPLE}. {NOGORE}. Wide view.", "")
M('A26b', "Close view of {JEHU}, grave, remembering. {ONE}. Dull sky behind him.", "", 1)
M('A27a', "{AHAZ_J}, flees in {CHARJ}, up a steep road between trees, looking back over his shoulder, white with fear. {ONE}. Seen from the side. Wide view.", "The horses gallop up the road toward the right; he looks back.", 1)
M('A27b', "Evening before a hill town: {CHARJ}, stands empty by the road, a deep-blue mantle with a white fringe hanging over its rail; two servants in grey tunics stand by the horses with bowed heads. {TWO}. {NOGORE}. Seen from the side. Wide view.", "")
M('A30a', "Close view: {JEZEBEL_O}, seen in a round, dull bronze mirror, draws a black line under her eye with a small stick. {ONE}. Lamplight. Dark background.", "She draws the small stick slowly along under her eye.", 1)
M('A30b', "{JEZEBEL_O}, is seen to the waist in a plain, square window opening in the upper wall of a palace; she stands upright, richly adorned, and looks down to the left. The flat wall of smooth, pale stone blocks fills the whole picture around the window, seen straight on. No landscape, no city, no sky. {ONE}. Medium view.", "She stands still and looks down; her head does not move." + SHUT, 1)
M('A31a', "Close view of {JEZEBEL_O}, at the window, with a cold, scornful smile, her lips just parted. {ONE}. Dark room behind her.", "She speaks slowly and coldly, her head still." + LIPS, 1)
M('A32a', "{JEHU}, stands in his chariot in a palace courtyard, his face turned up, and calls to a window high above him outside the picture. {ONE}. Seen from above. Medium-wide view.", "He calls up; the horses stand still.", 1)
M('A32b', "Three beardless, pale palace servants in long, plain cream robes look down from a high, square window, frightened. {THREE}. Seen from below. Medium view.", "The three look down, motionless." + SHUT, 3)
M('A33a', "The high, square window of a pale palace wall is empty; one long, torn, purple veil floats slowly down in front of the wall. {NOPEOPLE}. {NOGORE}. Seen from below. Wide view.", "The purple veil floats slowly down.", 0)
M('A33b', "Close view: the hooves of horses stamp on the stones of a courtyard, dust, and a golden diadem lies bent between them. {NOPEOPLE}. {NOGORE}.", "")
M('A35a', "In evening light four servants with a bier stand, at a loss, at an empty place in a courtyard before a pale wall; only a golden earring and a scrap of purple cloth lie on the stones. {FOUR}. {NOGORE}. Wide view.", "The four stand still and look at the ground." + SHUT, 4)
M('A36a', "Close view of {JEHU}, at a table by lamplight, his cup put down, suddenly silent and serious. {ONE}. {PALBG}.", "He speaks low, looking before him." + LIPS, 1)
M('A36b', "Painted as a memory: {ELIJAH}, stands in a vineyard under a dark sky, one arm stretched out in judgment. {ONE}. {NOHALO}. Medium-wide view.", "", 1)

# ===== B: 2 Kings 10
M('B11a', "A deserted courtyard of plain, smooth, pale stone walls at dusk; a low, square doorway stands open into darkness, stools lie overturned, a torn, dark-red curtain trails over the threshold. No columns, no pillars, no arches, no ornaments. {NOPEOPLE}. {NOGORE}. Wide view.", "")
M('B11b', "{JEHU}, walks alone through a dark, empty palace hall, a drawn, short, dull bronze sword hanging in his hand. {ONE}. {NOGORE}. Dark, square wooden pillars and plain walls of smooth, pale stone; no round columns, no arches. Wide view.", "He walks slowly on; the sword stays lowered, short and dull.", 1)
M('B15a', "On a country road {CHARJ}, has stopped; {JEHU}, bends down from it and stretches out his hand to {JEHON}, who stands beside the wheel and grasps it. {TWO}. {HILLBG}. Medium view, from the side.", "The two hold each other's hand; only the man in the chariot speaks." + LIPS, 2)
M('B15b', "Close view of {JEHON}, upright and unbending, answering with a nod. {ONE}. {HILLBG}.", "He nods once, very slightly." + SHUT, 1)
M('B16a', "{JEHU}, and {JEHON}, stand side by side in {CHARJ}, that rolls along a hill road toward a far, walled city on a round green hill. {TWO}. Seen from behind and the side. Wide view.", "The chariot rolls on toward the city.", 2)
M('B17a', "{JEHU}, rides in through the dark gateway of a walled city, soldiers behind him; the street before him is empty, all doors are shut. {NOGORE}. Wide view.", "")
M('B17b', "An overturned royal throne of dark wood inlaid with ivory lies in a dark, deserted hall, dust in a beam of light. {NOPEOPLE}. {NOGORE}. Wide view.", "", tag='I')
M('B18a', "On a low stone platform before one plain, high wall of smooth, pale stone blocks {JEHU}, stands and speaks with spread arms to a great crowd of {ISR}, seen from behind. No columns, no temple, no city behind. Medium-wide view.", "Only the man on the steps speaks; the crowd stands still." + LIPS)
M('B19a', "Close view of {JEHU}, speaking smoothly, with a false friendliness, his eyes cold. {ONE}. Pale stone wall behind him.", "He speaks smoothly, his eyes stay cold, his head still." + LIPS, 1)
M('B19b', "Messengers in short tunics run out of a city gate in different directions along country roads. Seen from above. Wide view.", "The messengers run on, away from the gate.")
M('B21a', "From all sides long lines of {BPRIE}, stream up broad steps into the dark door of a big temple of dark stone. Seen from behind. Very wide view.", "The men walk slowly up into the dark door.")
M('B21b', "{BTEMP}. It is filled from end to end with {BPRIE}, close together, seen from behind. Wide view.", "")
M('B23a', "In {BTEMP}, {JEHU}, and {JEHON}, stand among many {BPRIE}, and look searchingly over the crowd. {GRAVE}. Medium-wide view.", "The two look slowly from side to side; the others stand still." + SHUT)
M('B23b', "Close view of {JEHON}, watchful, his eyes narrowed, among men in dark-red robes seen only from behind. Dark temple light.", "")
M('B25a', "Two rows of {SOLDI}, stand silent, waiting with lowered spears, before a high, shut temple door; {JEHU}, lifts his hand. {NOGORE}. No fighting. Medium-wide view.", "The man lifts his hand a little; the soldiers stand still.")
M('B25b', "The high door of a dark temple stands open into blackness; before it on the steps lie a few overturned bronze lamps and trampled dark-red robes. {NOPEOPLE}. {NOGORE}. No bodies. Wide view.", "")
M('B26a', "{SOLDI}, drag a tall, plain wooden pillar out of a dark temple door with ropes and heave it onto a great fire. Night. Wide view.", "The men pull at the ropes; the fire burns on, the same size.")
M('B27a', "Soldiers and people pull down the walls of a temple of dark stone with ropes and wooden beams; blocks crash down in dust; a tall stone pillar lies broken in pieces. Daylight. Wide view.", "Dust rises slowly; the men hold the ropes.")
M('B28a', "Where a temple stood lies a waste heap of dark rubble under a grey sky, a dog slinks over it. {NOPEOPLE}. Wide view.", "")
M('B29a', "{CALF}, stands gleaming in dim light on a stone base, thin smoke before it, and a few {ISR}, bow before it, seen from behind. Medium-wide view.", "The people stay bowed; the smoke rises thin and straight.")
M('B30a', "{JEHU}, stands alone in a high, dark palace hall and lifts his eyes to a soft light from above, outside the picture. {ONE}. {FORMLESS}. {NOHALO}. Dark, square wooden pillars and plain walls of smooth, pale stone; no round columns, no arches. Medium-wide view.", "He listens, motionless; the light stays exactly as it is painted." + SHUT, 1)
M('B30b', "{JEHU}, sits on a plain throne; beside him stand, in a row by size, a young man, a boy and a small child in rich robes. {FOUR}. {GRAVE}. {PALBG}. Medium view.", "", 4, 'I')
M('B31a', "Close view of {JEHU}, crowned with a narrow gold circlet, looking away from an open scroll that lies unread beside him, its blank back to us. {ONE}. {NOWRITE}. {PALBG}. Evening light.", "", 1, 'I')
M('B35a', "Evening over a walled city of pale stone on a round green hill; before it a silent funeral procession with torches goes toward a rock tomb. Very wide view.", "The small torches move slowly on.")

C['ELIJAH'] = p['characters']['ELIJAH']
NOTES = [
 "Text: selected, whole verses of 2 Kings 9 and 10; every word verbatim BSB, one beat per verse. Spoken: 9:1, 3-7, 10-13, 16-18, 20-27, 30-33, 35-36; 10:11, 15-19, 21, 23, 25-31, 35. Left out: 9:2, 8-9, 14-15, 19, 28-29, 34, 37; 10:1-10 (the letters and the killing of the seventy sons of Ahab), 12-14 (the forty-two relatives of Ahaziah), 20, 22, 24, 32-34, 36. Nothing is summed up; 10:11 and 10:17 name the end of Ahab's house. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, ES Elisha, YP the young prophet, JU Jehu, CO the commanders, WA the watchman, JO Joram, HO the horseman, JZ Jezebel, JN Jehonadab, G the LORD.",
 "Still ids: A = chapter 9, B = 10, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-JEHU, REF-AHAZIAH-JUDAH and REF-JEZEBEL-OLD (derived from REF-JEZEBEL of s06e01c); their looks are I. Joram and Elisha are those of s06e02a, Elijah of s08e05a.",
 "Violence is spoken as written and never shown: 9:24 a drawn bow and an empty chariot, 9:27 an empty chariot with a mantle, 9:33-35 an empty window, a falling veil, a diadem; 10:11, 17, 25 empty places. The deaths are not judged by the pictures; the text itself gives both praise (10:30) and blame (10:31).",
 "9:27 Megiddo and 2 Chronicles 22:9 tell Ahaziah's end differently; the film follows 2 Kings. 10:26-27 names two pillars, one burned and one demolished: a wooden and a stone one are painted (I). 10:27 'latrine' is spoken as written.",
]
finish(ID, "Jehu Drives Like a Madman", "2 Kings 9-10, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of 2 Kings 9 and 10.", "The imagery is artistic interpretation."], a['style'], takes=2)
from collections import Counter
k = Counter(f"b2ki{9 + 'AB'.index(s['id'][0])}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(k) == {b['id'] for b in author._beats}, set(k) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / k[b['id']] <= 30: print('  words per picture', b['id'], w, k[b['id']])
