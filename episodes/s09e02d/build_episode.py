#!/usr/bin/env python3
"""Builds episodes/s09e02d/episode.json (Acts 12). Run from the repo root.
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e02d'; a = L('s08e01a'); c = L('s09e01c'); b = L('s09e01b'); e1 = L('s09e01e'); d = L('s09e01d')
C = {'PETER': c['characters']['PETER'], 'JAMES_Z': c['characters']['JAMES_Z'], 'BARNABAS': b['characters']['BARNABAS'], 'SAUL_T': e1['characters']['SAUL_T']}
C['HEROD_G'] = {"name": "King Herod Agrippa", "ref": "refs/REF-HEROD-AGRIPPA.jpg", "voice": "",
  "desc": "King Herod of Acts 12, a handsome, heavy man of about fifty-three with light olive skin, a broad, smooth, vain face with full cheeks, heavy-lidded brown eyes and a fleshy, straight nose, thick, waved dark-brown hair with grey at the temples and a short, carefully trimmed dark-brown beard, a thin, plain gold band round his head, wearing an ankle-length tunic of dark-red wool with a gold-coloured border and a long mantle of deep violet wool fastened on the right shoulder"}
C['RHODA'] = {"name": "Rhoda", "ref": "refs/REF-RHODA.jpg", "voice": "bf_emma 1",
  "desc": "Rhoda, a servant woman of about twenty-five, small and quick, with light olive skin, a round, lively face with freckles, a snub nose and wide-open grey-brown eyes, reddish-brown hair pinned up under a plain cream linen head cloth, wearing an ankle-length long-sleeved dress of plain rust-brown wool with a cream linen apron and bare feet in sandals"}
C['MARK'] = {"name": "John called Mark", "ref": "refs/REF-JOHN-MARK.jpg", "voice": "am_liam",
  "desc": "John called Mark, a Jewish man of about twenty-two from Jerusalem, slim and long-limbed, with olive-brown skin, a narrow, sensitive face with thin arched brows, a fine, slightly crooked nose and large brown eyes, straight, dark-brown hair that falls over his forehead and a first, thin dark-brown beard, wearing an ankle-length tunic of light-brown linen with a dark-green woven belt, a dull-green wool mantle and leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'NOWRITE']}
B.update({k: c['blocks'][k] for k in ['ANGELM', 'JAIL', 'JERUS']}); B.update({k: b['blocks'][k] for k in ['ROOM', 'RBG', 'BELIEVERS']}); B.update({k: d['blocks'][k] for k in ['EMPTY', 'FOUR']})
B.update({
 "GRAVE": "Nobody smiles and nobody looks at the viewer",
 "SOLD": "soldiers of King Herod, bearded men of about thirty in plain knee-length brown tunics, dark leather corselets, plain round iron caps without crest or plume, and leather sandals, each with a short sword in a plain sheath at his side",
 "DCELL": "a dark prison cell with walls of huge, rough stone blocks and a floor with straw, without any window",
 "DCBG": "Behind there is only a dark wall of huge, rough stone blocks",
 "TWOCH": "one plain iron chain on each of his wrists, exactly two chains",
 "ALANE": "a narrow, silent stone lane in Jerusalem at night between high, plain, flat-roofed limestone houses, pale moonlight on the paving; no arches, no towers, no signs, no lamps",
 "IRONG": "a huge, square, two-leaved gate of dark, riveted iron plates under one straight stone lintel; no arch, no pattern, no cross on it",
 "OGATE": "the outer gate of a house: a plain, solid, single wooden door of upright planks in a high courtyard wall of limestone, at night; no cross-pieces on it, no arch",
 "MARYM": "Mary the mother of Mark, a well-kept Jewish woman of about fifty with olive-brown skin, a narrow, kind face with thin arched brows and greying dark hair under a dark-green head shawl, in an ankle-length long-sleeved dress of cream wool",
 "CAES": "Caesarea, a white city of flat-roofed limestone houses on the shore of a wide blue sea with a long stone harbour mole; no domes, no towers with pointed roofs, no modern ships",
 "THRONEP": "a high stone platform with a plain, tall-backed throne of pale stone on it, in the open air under a clear morning sky, a blue sea far behind; no statues, no arches, no banners",
 "SILVERROBE": "a dazzling ankle-length robe woven all of silver threads that throws back the morning sun",
 "TYRIANS": "envoys of Tyre and Sidon, five bearded men of about fifty in ankle-length coloured robes of purple-red, saffron, sea-blue, green and white with fringed mantles and small, round felt caps",
 "PCROWD": "a great crowd of men and women of a harbour city in tunics, dresses and mantles of white, brown, blue and dull red",
})
VO = {"AG": "bm_lewis 1", "PE": "am_onyx 1", "RH": "bf_emma 1", "BE": "bf_isabella", "CR": "am_eric"}
A = 'ACT'; SP = {(A, 12, 7): 'AG', (A, 12, 8): 'AG', (A, 12, 11): 'PE', (A, 12, 14): 'RH', (A, 12, 15): 'BE', (A, 12, 17): 'PE', (A, 12, 22): 'CR'}
beats([(A, 12, 1, 25)], SP)
def P(i, prompt, tag='I'): S(i, prompt, '', tag)                             # a picture without a clip
SHUT = " Lips stay closed; the face stays as serious as it is painted."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."
E1 = " Exactly one person from beginning to end."; E2 = " Exactly two people from beginning to end."; E3 = " Exactly three people from beginning to end."
HOLD = " No one takes a step, no one new enters from any side."
ROBE = " Only the robe of the man in white shines, always equally softly; no light spreads, no rays, no wings."

REF('REF-HEROD-AGRIPPA', "Character reference sheet of {HEROD_G}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty. A cool, self-satisfied look. {SHEETBG}.")
REF('REF-RHODA', "Character reference sheet of {RHODA}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times, unmistakably a grown woman. Her hands are empty. {SHEETBG}.")
REF('REF-JOHN-MARK', "Character reference sheet of {MARK}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty. {SHEETBG}.")

# ===== 12:1-5 Herod, James, Peter arrested
S('A01a', "In a cool palace room with plain, dark-red plastered walls: {HEROD_G}, sits on a carved chair on the right and stretches out one hand in command; two of his {SOLD}, stand before him on the left with bowed heads. {THREE}. {NOWRITE}. No statues, no pictures. Medium view.",
  "The king speaks a short order and keeps his hand stretched out; the two soldiers bow their heads a little deeper." + E3 + THEIR + FROZEN)
S('A02a', "At grey dawn in a bare stone yard: {JAMES_Z}, his hands tied in front of him, stands upright and calm and lifts his eyes to the sky; behind him, out of focus, stands one soldier in a leather corselet with bowed head. {TWO}. No blood, no raised weapon. {NOHALO}. Medium view.",
  "He looks up and breathes in slowly, without fear; the soldier behind him does not move." + E2 + SHUT + EYES + FROZEN)
P('A02b', "The same bare stone yard, empty now, in cold grey morning light: a cut rope and a brown wool mantle lie on the paving stones. {NOPEOPLE}. No blood, no weapon. Wide view.")
S('A03a', "In {JERUS}, in a crowded lane by daylight: {PETER}, is held by both arms by two {SOLD}, and led away; he looks back over his shoulder; frightened {BELIEVERS}, stand against the wall and watch. {NOHALO}. Medium-wide view.",
  "The soldiers hold him by the arms; he looks back once. The people at the wall stay where they are." + SHUT + HOLD + FROZEN)
P('A03b', "Close view of a low wooden table by lamplight with a stack of thin, flat, round, unleavened loaves, a clay cup, a bowl of green herbs and one small, open clay oil lamp. {NOPEOPLE}. {NOWRITE}.")
S('A04a', "At evening before {JAIL}, whose door stands open: sixteen {SOLD}, stand on guard in four separate groups of four men, one group behind the other; no spears. {GRAVE}. {NOWRITE}. Wide view from a little above.",
  "The soldiers stand on guard; only one in front turns his head a little." + SHUT + HOLD + FROZEN, 'T')
S('A05a', "At night in {ROOM}, by the light of a few small clay oil lamps: about fourteen {BELIEVERS}, kneel close together on the mats and pray, some with bowed heads, some with open, lifted hands; among them {MARYM}. {GRAVE}. {NOHALO}. Wide view.",
  "They pray quietly; each keeps the posture he is painted in, only one old man's lips move." + HOLD + FROZEN, 'T')
S('A05b', "Close view by lamplight of an old woman and a young man of about twenty side by side, their eyes closed and their foreheads resting on their folded hands, praying with all their strength. {TWO}. {RBG}.",
  "They pray without moving; their shoulders rise and fall with their breath." + E2 + SHUT + FROZEN, 'T')
# ===== 12:6-11 the angel
S('B06a', "Night in {DCELL}, one small flame of a clay lamp on the floor: {PETER}, lies asleep on the straw on his back in his tunic, barefoot, with {TWOCH}; close on his left and close on his right sits one of the {SOLD}, asleep against the wall, each with the other end of one chain on his own wrist. {THREE}. Medium-wide view from a little above.",
  "The three men sleep and breathe slowly; nothing else moves." + E3 + FROZEN, 'T')
S('B06b', "Night outside a heavy, iron-bound prison door in a dark stone passage: two {SOLD}, stand on guard, one on each side of the door, awake, staring ahead. {TWO}. One small lamp on the wall ledge. Medium view.",
  "They stand and stare ahead; one slowly shifts his eyes." + E2 + SHUT + FROZEN, 'T')
S('B07a', "In {DCELL}, that is suddenly filled with clear, soft light: {ANGELM}, stands in the middle and bends down and touches with one hand the side of {PETER}, who lies asleep on the straw with {TWOCH}; the two soldiers beside him sleep on. {FOUR}. {NOHALO}. Medium-wide view.",
  "The man in white touches the sleeper's side with his hand; the sleeper begins to open his eyes. The soldiers sleep on. Exactly four people from beginning to end." + ROBE + FROZEN, 'T')
S('B07b', "Very close view on straw: two strong, sun-browned wrists held apart, palms up, just set free; the two open iron cuffs with their chains have fallen and lie on the straw below them. {HANDS}. Exactly two hands. Clear, soft light from the left.",
  "The hands turn slowly and the fingers open. The chains lie still on the straw. Exactly two hands." + FROZEN, 'T')
S('B08a', "In {DCELL}, in clear, soft light: {PETER}, sits on the straw and ties the strap of his leather sandal, looking up half awake at {ANGELM}, who stands over him on the left with one hand lifted. {TWO}. {NOHALO}. {DCBG}. Medium view.",
  "He pulls the sandal strap tight and looks up; the man in white stands still." + E2 + SHUT + ROBE + FROZEN, 'T')
S('B08b', "In {DCELL}, in clear, soft light: {PETER}, standing, wraps his dark-grey cloak round his shoulders, dazed; the angel is seen only as the edge of a softly shining white robe at the left edge of the picture. {NOHALO}. {DCBG}. Medium view.",
  "He draws the cloak close round himself and blinks as if he were still asleep." + SHUT + EYES + FROZEN, 'T')
S('B09a', "In a long, dark stone passage: {ANGELM}, walks ahead, far in front and small, his robe the only light; {PETER}, follows him, seen from behind, nearer to us. {TWO}. {NOHALO}. Medium-wide view.",
  "The two walk slowly on the spot, both always seen from behind; the distance between them stays the same." + E2 + ROBE + FROZEN, 'T')
S('B09b', "Close view of {PETER}, walking in a dark stone passage, soft light from the front on his face, his eyes wide and dreamy, as if he did not believe what he sees. {ONE}. {NOHALO}. {DCBG}.",
  "He looks ahead in wonder and slowly shakes his head a little." + E1 + SHUT + EYES + FROZEN, 'T')
S('B10a', "In a dark stone passage two {SOLD}, stand on guard on the right and stare straight ahead without noticing anything, while past them on the left goes {PETER}, behind {ANGELM}. {FOUR}. {NOHALO}. Medium view.",
  "The two guards stare ahead and do not move; the two others walk slowly on the spot, always seen from behind, and do not turn round. Exactly four people from beginning to end." + SHUT + ROBE + FROZEN, 'T')
S('B10b', "Night: {IRONG}, seen from inside a dark yard, stands wide open by itself, both leaves swung outward, nobody touching it, and beyond it lies the moonlit city street. In front of it, small and seen from behind, stand {ANGELM}, and {PETER}. {TWO}. {NOHALO}. Wide view.",
  "The two stand with their backs to us before the open gate; nothing else moves." + E2 + ROBE + FROZEN, 'T')
S('B10c', "In {ALANE}: {PETER}, stands all alone in the middle of the lane in his dark-grey cloak and looks round him, astonished. {ONE}. {NOHALO}. Wide view.",
  "He turns his head slowly from one side to the other." + E1 + SHUT + FROZEN, 'T')
S('B11a', "Close view of {PETER}, in the moonlight, wide awake now, his face lit up with certainty and thankfulness, one hand on his chest. {ONE}. Behind him only a plain moonlit limestone wall. {NOHALO}.",
  "He speaks quietly to himself, sure and thankful." + E1 + LIPS + EYES + FROZEN, 'T')
P('B11b', "Far view over {JERUS}, by night, silent in pale moonlight, one dark, massive prison building of large stone blocks in the foreground, its door standing open. {NOPEOPLE}. Very wide view.")
# ===== 12:12-17 at Mary's house
S('C12a', "In {ALANE}: {PETER}, seen from behind, goes along the wall in his dark-grey cloak toward {OGATE}, over which a little warm light shines from the yard behind. {ONE}. Wide view.",
  "He stands close to the wall and looks toward the gate, seen from behind." + E1 + FROZEN, 'T')
S('C12b', "At deep night in {ROOM}, dark except for the glow of a few small clay oil lamps on the floor, no daylight and no window: many {BELIEVERS}, sit and kneel close together in prayer; in the middle {MARYM}, with closed eyes, and beside her {MARK}, his head bowed. {GRAVE}. {NOHALO}. Medium-wide view.",
  "They pray in silence; each keeps the posture he is painted in." + SHUT + HOLD + FROZEN, 'T')
S('C13a', "At {OGATE}: {PETER}, seen from the side, knocks with his knuckles and looks back over his shoulder down the empty lane. {ONE}. Medium view.",
  "He knocks softly twice; the gate stays shut." + E1 + SHUT + FROZEN, 'T')
S('C13b', "In a small, dark courtyard at night: {RHODA}, with a small open clay oil lamp in her hand, stands close before the inner side of a shut, plain plank gate and listens with her head tilted. {ONE}. Medium view.",
  "She listens closely; the lamp stays level. The gate stays shut." + E1 + " Her lips stay closed." + FROZEN, 'T')
S('C14a', "Close view of {RHODA}, by lamplight, both her eyes wide with sudden joy, one hand flown to her mouth. {ONE}. Behind her only a dark plank gate, shut.",
  "Her eyes widen with joy and she presses her hand to her mouth." + E1 + EYES + FROZEN, 'T')
S('C14b', "At deep night in {ROOM}, dark except for the glow of a few small clay oil lamps on the floor, no daylight and no window: {RHODA}, has run in on the left, out of breath, and points back behind her with a stretched arm; several kneeling {BELIEVERS}, on the right look up at her, startled. {GRAVE}. Medium view.",
  "She comes to a stop, speaks breathlessly and keeps pointing behind her; the others only look at her, their lips stay closed." + THEIR + HOLD + FROZEN, 'T')
S('C15a', "At deep night in {ROOM}, dark except for the glow of a few small clay oil lamps on the floor, no daylight and no window: {MARK}, and a grey-bearded man in brown shake their heads at {RHODA}, who stands before them with both fists pressed to her breast and insists. {THREE}. Medium view.",
  "The grey-bearded man speaks and shakes his head slightly; the woman nods firmly, again and again." + E3 + THEIR + FROZEN, 'T')
S('C16a', "Close view: a strong, sun-browned fist, coming out of a dark-grey wool sleeve, knocks against the plain upright planks of a shut wooden gate by moonlight. {HANDS}. Exactly one hand.",
  "The hand knocks softly again and again. The gate stays shut. Exactly one hand." + FROZEN, 'T')
S('C16b', "The outer gate of a house stands open at night: outside in the moonlight on the right stands {PETER}, smiling a little with closed lips; inside on the left, by the light of a small lamp, {MARYM}, {MARK}, and {RHODA}, stare at him, thunderstruck. {FOUR}. {NOHALO}. Medium view.",
  "The three inside stare at him without moving; he looks at them warmly. Exactly four people from beginning to end." + SHUT + HOLD + FROZEN, 'T')
S('C17a', "At deep night in {ROOM}, dark except for the glow of a few small clay oil lamps on the floor, no daylight and no window: {PETER}, stands on the right with one hand held up, palm outward, asking for silence; close round him on the left many {BELIEVERS}, with joyful, astonished faces, some with a hand over their mouths. {NOHALO}. Medium view.",
  "He keeps his hand held up, his lips closed; the others look at him and grow still." + HOLD + FROZEN, 'T')
S('C17b', "At deep night in {ROOM}, dark except for the glow of a few small clay oil lamps on the floor, no daylight and no window: {PETER}, sits on the mat and tells his story, holding his two bare wrists out before him; {MARK}, and {MARYM}, bend forward and look at his wrists in wonder. {THREE}. {NOHALO}. Medium-close view.",
  "He speaks quietly and holds his wrists still; the other two look at them, their lips stay closed." + E3 + LIPS + FROZEN, 'T')
S('C17c', "In {ALANE}, just before dawn: {PETER}, in his dark-grey cloak with a small bundle, seen from behind, walks away from us down the empty lane toward a pale strip of sky. {ONE}. Wide view.",
  "He walks slowly on the spot, always seen from behind." + E1 + FROZEN, 'T')
# ===== 12:18-23 Herod
S('D18a', "Daybreak in {DCELL}: three {SOLD}, stand bewildered round an empty place on the straw where two open iron chains lie; one of them holds his head with both hands. {THREE}. Medium view.",
  "They stare at the empty place; one looks up at the others in fear." + E3 + SHUT + FROZEN, 'T')
S('D19a', "In a cool palace room with plain, dark-red plastered walls: {HEROD_G}, stands on the right, cold with anger, and points to the door; four {SOLD}, without their caps and swords, stand before him on the left with bowed heads, pale. {GRAVE}. {NOWRITE}. Medium-wide view.",
  "The king keeps pointing to the door; the soldiers' heads sink lower." + SHUT + HOLD + FROZEN, 'T')
P('D19b', "{EMPTY}. In clear daylight lies {CAES}. {NOWRITE}. Very wide view from a hill.", 'T')
S('D20a', "In a bright hall with plain white walls: exactly five {TYRIANS}, stand on the left and bow with pleading, open hands before {HEROD_G}, who sits on a carved chair on the right and turns his angry face away from them. {NOWRITE}. No statues. Medium-wide view.",
  "The five men stay bowed with open hands; the king keeps his face turned away." + SHUT + HOLD + FROZEN, 'T')
S('D20b', "In a side passage with plain white walls one of the envoys, a bearded man in a saffron robe and a small round felt cap, whispers to the king's chamberlain, a sleek, clean-shaven man of about forty in a long white tunic with a blue sash. {TWO}. Medium-close view.",
  "The envoy whispers; the chamberlain listens and nods once, his lips closed." + E2 + THEIR + FROZEN)
P('D20c', "Close view of a row of big, bulging, open sacks of golden wheat on a stone harbour quay, a plain wooden sailing boat tied up behind them, deep-blue water. {NOPEOPLE}. {NOWRITE}.")
S('D21a', "On {THRONEP}: {HEROD_G}, now in {SILVERROBE}, sits high above {PCROWD}, seen from behind in the foreground, one arm raised as he speaks to them. The robe shines, his face does not. {NOHALO}. Wide view.",
  "He speaks with his arm raised; the robe glitters a little in the sun. The people stay as they are painted." + THEIR + HOLD + FROZEN, 'I')
S('D22a', "{PCROWD}, seen from the front in bright morning sun, shouts and stretches adoring, empty hands upward toward someone above and outside the picture. {NOWRITE}. Medium-wide view.",
  "The people shout and hold up their hands; each keeps the posture he is painted in." + HOLD + FROZEN, 'T')
S('D22b', "Close view of {HEROD_G}, in {SILVERROBE}, on his throne, listening to the shouting with a slow, pleased smile, his lips closed, his chin high. {ONE}. Behind him only a clear, pale-blue sky. {NOHALO}.",
  "He listens and lifts his chin a little; the pleased smile stays, his lips closed. He does not shake his head." + E1 + EYES + FROZEN)
S('D23a', "On {THRONEP}: {HEROD_G}, in {SILVERROBE}, has suddenly doubled over on the throne, both arms pressed to his belly, his face grey with pain; two servants in white tunics start toward him in alarm. {THREE}. A dark cloud shadow has fallen over the platform. No blood, no wounds. Medium-wide view.",
  "He stays doubled over and gasps; the two servants hold out their hands." + E3 + HOLD + FROZEN, 'T')
P('D23b', "The high stone platform, empty at dusk: the tall throne of pale stone stands deserted, and over its step hangs a dull silver robe that nobody wears. {NOPEOPLE}. Grey sky, dark sea far behind. Wide view.")
# ===== 12:24-25 the word spreads
S('E24a', "On a sunny village square a bearded man in a plain brown tunic speaks to a circle of about twelve {BELIEVERS}, who sit on the ground and listen gladly; more people come up the road behind them, small. {NOHALO}. {NOWRITE}. Wide view.",
  "The man speaks warmly; the people look at him from start to finish." + THEIR + HOLD + FROZEN, 'T')
P('E24b', "{EMPTY}. Wide fields of young green wheat reach over hill after hill to a bright morning horizon. No buildings, no sun disc. Very wide view.")
S('E25a', "On a stony road going down from the hills, with {JERUS}, small and far behind them, three travellers come side by side toward us with small bundles: on the left {BARNABAS}, in the middle {MARK}, on the right {SAUL_T}. {THREE}. Clear morning light. {NOHALO}. Medium-wide view.",
  "The three stand on the road for a moment; the one on the left lays his hand on the young man's shoulder." + E3 + SHUT + " Their mantles hang still." + FROZEN, 'T')

NOTES = ["Text: Acts 12 complete, 25 verses, every word spoken, one beat per verse, cut from the BSB by program (pipeline/author.py). Speakers: N narrator, AG the angel, PE Peter, RH Rhoda, BE the believers, CR the crowd at Caesarea.",
 "Still ids: A = 12:1-5, B = 12:6-11, C = 12:12-17, D = 12:18-23, E = 12:24-25, then verse and letter; clips are V-<still id>. Pictures without a clip are held with a slow move at assembly. Tags: T from the text, I inferred.",
 "New sheets: REF-HEROD-AGRIPPA (key HEROD_G; the text says only 'King Herod', the name Agrippa is from history, I; not Antipas of the Gospels and not Agrippa of Acts 25-26), REF-RHODA (a grown woman) and REF-JOHN-MARK (key MARK; Acts 13 and 15 must reuse him). REF-SAUL-TARSUS comes from s09e01e, REF-BARNABAS from s09e01b, Peter and James from s08e02b.",
 "12:2 the death of James is spoken as written and shown only before (James bound and calm) and after (an empty yard). 12:19 the guards are shown before the king and nothing more. 12:23 no angel, no worms and no body are shown: a man doubled over, then an empty throne.",
 "12:3 and 12:11 'the Jews' and 'the Jewish people': James, Peter, Mary, Mark and the whole church in Jerusalem are Jews too; no picture sets one people against another, and the one who kills is the king.",
 "12:4 sixteen soldiers in four groups (check the count in the takes). 12:6 two soldiers, two chains, sentries at the door. The soldiers are Herod's, not Romans: no crests, no red cloaks.",
 "The angel is the ANGELM of Acts 5: seen from behind, no wings. 12:10 the gate stands open with nobody touching it. 12:17 'another place' is only a road before dawn. 12:21 the silver robe is from Josephus (I).",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "The Gate Opened by Itself", "Acts 12", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 12, complete.", "The imagery is artistic interpretation."], d['style'])
