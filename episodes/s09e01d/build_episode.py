#!/usr/bin/env python3
"""Builds episodes/s09e01d/episode.json (Acts 6). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e01d'; a = L('s08e01a'); q = L('s09e01b')
C = {k: q['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'CAIAPHAS', 'MOSES']}
C['STEPHEN'] = {"name": "Stephen", "ref": "refs/REF-STEPHEN.jpg", "voice": "am_puck -1",
  "desc": "Stephen, a Greek-speaking Jewish man of about thirty-two, of middle height and slim, with light olive-brown skin, a clear, open, heart-shaped face with wide-set grey-green eyes, a straight, narrow nose and a calm, friendly mouth, thick, tightly curled dark-blond-brown hair cut short and a short, close, curly beard of the same colour, wearing an ankle-length tunic of pale blue-grey wool with a narrow leather belt, a mantle of warm clay-red wool over the left shoulder and leather sandals"}
C['PHILIP_E'] = {"name": "Philip, one of the seven", "ref": "refs/REF-PHILIP-EVANGELIST.jpg", "voice": "am_fenrir 1",
  "desc": "Philip, one of the seven, a Greek-speaking Jewish man of about thirty-eight, wiry, long-legged and sun-browned, with a long, lively face, a high forehead, a prominent, slightly bent nose, deep smile lines and quick dark brown eyes, straight black hair receding at the temples and a neat black beard that is grey on both sides of the chin, wearing a knee-length tunic of saffron-brown wool with a dark leather belt, a short travelling cloak of dark olive wool and leather sandals"}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'CROWD', 'SHEETBG', 'EMPTY', 'COURTB', 'COURTBG', 'COUNCIL', 'CHALL', 'CHBG', 'GUARDS', 'ROOM', 'RBG', 'BELIEVERS', 'NOSMILE']}
B.update({
 "YARDJ": "a wide, plain inner courtyard in Jerusalem between flat-roofed houses of pale limestone, paved with worn stone, in clear daylight; no arches, no columns, no trees",
 "YARDBG": "Behind there is only a plain limestone house wall in soft daylight, out of focus: no windows, no pictures",
 "WIDOWS": "elderly Jewish widows of sixty to seventy-five with lined faces, in worn, ankle-length dark-grey and dark-brown wool dresses and plain dark head shawls",
 "GRECIAN": "Greek-speaking Jewish men with short, trimmed hair and short beards, in pale blue, sand-coloured and light-green tunics with neatly draped mantles",
 "HEBRAIC": "Hebraic Jewish men of Judea with long, full beards and wound head cloths, in brown and undyed cream tunics with tasselled mantles",
 "TWELVE": "the apostles, twelve bearded men in knee-length wool tunics of rust-brown, dull green, slate-blue, wine-red, ochre, moss-green and grey",
 "FIVE": "in this order from left to right: a stout man with a round face and a full brown beard in a dark-green tunic, a tall, thin man with a long black beard in a cream tunic, a young, broad man with a short red-brown beard in a dull-purple tunic, a grey-haired man with a square grey beard in an ochre tunic, and a dark-skinned Syrian man with a trimmed black beard in a white tunic with a striped mantle",
 "SYNG": "the plain, square main room of a synagogue in Jerusalem, with bare limestone walls, stone benches along three sides and square, plain pillars, in grey daylight; no pictures, no statues, no arches, no seven-branched lamp",
 "SYNBG": "Behind there is only a bare limestone wall in grey daylight, out of focus",
 "OPPON": "men of the Synagogue of the Freedmen, Jews from Cyrene, Alexandria, Cilicia and Asia between thirty and sixty: one dark-skinned North African in a striped mantle, one lean man in a white linen tunic, one heavy man in a dark-blue mantle, one grey-bearded man in a brown mantle, their beards trimmed short",
 "LANE": "a narrow street of plain pale limestone houses in Jerusalem under a grey, overcast sky; no arches, no signs",
 "WITN": "two bearded Jewish men, one thin with a narrow face in a dirty mustard-yellow tunic, one stocky with a pock-marked face in a dark-brown tunic",
})
VO = {"PE": "am_onyx 1", "WI": "am_echo -1"}
beats([('ACT', 6, 1, 15)], {**{('ACT', 6, v): 'PE' for v in (2, 3, 4)}, **{('ACT', 6, v): 'WI' for v in (11, 13, 14)}})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN + " No one new enters from any side."

REF('REF-STEPHEN', "Character reference sheet of {STEPHEN}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty, his lips are closed. {SHEETBG}.")
REF('REF-PHILIP-EVANGELIST', "Character reference sheet of {PHILIP_E}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty, his lips are closed. {SHEETBG}.")

# ===== A: 6:1-7 the seven
S('A01a', "In {YARDJ}: {BELIEVERS}, stand close together, so many that they fill the whole courtyard and the flat roofs round it. {NOWRITE}. Forenoon. Very wide view from above.",
  "The people stand together; here and there one turns his head a little to his neighbour. Everyone stays where he stands." + FR)
S('A01b', "In {YARDJ}: at a long, low wooden table two bearded men in brown tunics hand flat loaves of bread to a line of waiting women on the right; on the left, apart and forgotten, two {WIDOWS}, stand with empty wooden bowls and watch. Medium-wide view.",
  "A man lays one loaf in the hands of the first woman on the right, who keeps it; the two widows on the left stand quite still with their empty bowls. No one looks at them." + LIPS + FR)
S('A01c', "Close view of {WIDOWS}: one of them alone, her tired eyes lowered to the empty wooden bowl in her thin, wrinkled hands. {ONE}. {YARDBG}.",
  "She stands quite still like a portrait and only breathes; her eyes stay on the empty bowl. The bowl stays empty. Her mouth does not move." + FR)
S('A01d', "In {YARDJ}: on the left three {GRECIAN}, complain with worried, displeased faces, one of them pointing back out of the picture on the left; on the right three {HEBRAIC}, listen with frowns. Exactly six men, a clear gap between the two groups. Medium view.",
  "Only the foremost man on the left speaks, low and displeased; the three on the right listen with closed lips. The gap between the groups stays. Exactly six men." + LIPS + FR)
S('A02a', "In {YARDJ}: {PETER}, stands on a low stone step on the left with {ANDREW}, {JAMES_Z}, and {JOHN_Z}, close behind him, and speaks to a great crowd of {BELIEVERS}, seen from behind in the foreground. Wide view.",
  "Peter speaks earnestly, his arms hanging at his sides; the three beside him stand still with closed lips. The crowd is seen from behind the whole time and no one turns round." + FR)
S('A02b', "Close view of {PETER}, speaking seriously and kindly, one hand on his chest. {ONE}. {YARDBG}.",
  "He speaks seriously, his hand resting on his chest. His head stays as it is painted." + LIPS + EYES + FR)
S('A03a', "In {YARDJ}: {BELIEVERS}, talk together in small groups; in the middle an old white-bearded man lays his hand on the shoulder of {STEPHEN}, and looks round at the others for their agreement. Medium-wide view.",
  "The old man keeps his hand on the younger man's shoulder and speaks quietly; the younger man stands still with closed lips. The others stay where they stand." + LIPS + FR)
S('A04a', "In {ROOM}: {PETER}, {JOHN_Z}, {JAMES_Z}, and {ANDREW}, kneel side by side in prayer with open hands. {FOUR}: four men. {NOHALO}. Grey morning light. Medium view.",
  "The four men kneel still and pray, their lips moving a very little. No light grows. Exactly four men." + FR)
S('A05a', "Close view of {STEPHEN}, listening to someone outside the picture on the left, clear-eyed, calm and glad, his lips closed. {ONE}. {YARDBG}.",
  "He stands quite still like a portrait, breathes and keeps looking to the left. His lips stay closed." + EYES + FR)
S('A05b', "Close view of {PHILIP_E}, looking to the right, eager and thoughtful, his lips closed. {ONE}. {YARDBG}.",
  "He stands quite still like a portrait, breathes and keeps looking to the right. His lips stay closed." + EYES + FR)
S('A05c', "In {YARDJ}: exactly five men stand side by side in one single row and face us, none hidden behind another, {FIVE}. Their hands hang empty at their sides. {NOSMILE}. Exactly five people. Medium view.",
  "The five men stand still in one row and breathe quietly. No one takes a step. Exactly five men from beginning to end." + FR)
S('A06a', "In {ROOM}: seven men kneel in one row, seen from the side, with bowed heads, at the left end {STEPHEN}, next to him {PHILIP_E}; behind them stand {TWELVE}, and lay their hands on the heads and shoulders of the kneeling men. {NOHALO}. Wide view.",
  "The standing men keep their hands where they are painted and pray with closed eyes; the kneeling men stay quite still. No one stands up. No light grows." + FR)
S('A06b', "Close view: {PETER}, on the right, his eyes closed in prayer, lays both his strong hands on the curly head of {STEPHEN}, who kneels before him on the left with bowed head. {TWO}. {NOHALO}. {RBG}.",
  "The standing man prays quietly, both hands resting on the bowed head and staying there; the kneeling man does not move. No light comes from the hands. Exactly two men." + FR)
S('A07a', "At evening in a street of Jerusalem {ANDREW}, stands in an open doorway and speaks to a dozen {BELIEVERS}, who sit and stand close round the step and listen. {NOWRITE}. Medium-wide view.",
  "He speaks quietly with one open hand; the listeners look only at him and stay where they are." + LIPS + FR)
S('A07b', "In {COURTB}: a long line of priests, bearded Jewish men in plain white linen robes with wound white turbans, stands before {JOHN_Z}, on the right; the foremost priest, grey-bearded, bows his head and holds the apostle's hand in both of his. Medium-wide view.",
  "The old priest holds the hand of the man on the right in both of his from first to last; the priests behind him stand still." + LIPS + FR)

# ===== B: 6:8-10 Stephen and the Freedmen
S('B08a', "In {LANE}: {STEPHEN}, kneels beside the mat of a sick young man, who sits up with a clear, astonished face and grasps his arm; an old mother behind them holds both hands before her mouth. {THREE}: two men, one woman. Medium view.",
  "The young man sits upright and holds the other's arm, amazed; the old mother stands still. No light appears. Exactly three people." + FR, 'I')
S('B08b', "In {LANE}: {CROWD}, press round {STEPHEN}, in the middle, who helps an old lame man take his first upright steps, his crutch lying on the ground behind him. Medium-wide view.",
  "The old man stands upright on his own feet and holds Stephen's arm; neither takes a step; the crowd watches and stays where it stands. The crutch stays on the ground." + FR, 'I')
S('B09a', "In {SYNG}: {STEPHEN}, stands alone on the left; on the right four {OPPON}, have risen from the stone bench and argue against him with sharp gestures. Exactly five men. Wide view.",
  "Only the foremost of the four on the right speaks, sharply; Stephen listens with closed lips, his arms at his sides. The gap between them stays. Exactly five men." + LIPS + FR)
S('B10a', "{STEPHEN}, answers with quiet authority, one open hand held out before him, his eyes on someone outside the picture on the right. {ONE}. {SYNBG}. {NOHALO}. Medium-close view.",
  "He speaks calmly and clearly, his open hand still. His head stays as it is painted and the light does not change." + LIPS + EYES + FR)
S('B10b', "In {SYNG}: four {OPPON}, have sunk back on the stone bench, silent, one staring at the floor, one gripping his own beard, two exchanging a dark look. {FOUR}: four men. Medium view.",
  "The four sit in silence; two exchange a look. No one speaks and no one gets up. Exactly four men." + FR, 'I')

# ===== C: 6:11-15 accused
S('C11a', "In a dim corner of {LANE}, at dusk: the heavy man in the dark-blue mantle, seen from behind, whispers to {WITN}, who listen with greedy, uneasy eyes. {THREE}: three men. Medium-close view.",
  "The man seen from behind speaks low; the two others listen, their lips closed, and exchange one glance. Their hands stay empty and at their sides. Exactly three men." + FR)
S('C12a', "In {LANE}: an angry crowd of bearded men in brown, grey and blue mantles, among them two old elders with white beards and two scribes with wound white turbans, closes in from the right on {STEPHEN}, who stands alone on the left and does not step back. Every hand is empty: no stones, no sticks. Wide view.",
  "The crowd stands and murmurs angrily; Stephen stands upright and looks at them. No one takes a step and no one touches him. Every hand stays empty." + FR)
S('C12b', "Two {GUARDS}, hold {STEPHEN}, by both arms and lead him away to the right along a high limestone wall, his clay-red mantle half fallen from his shoulder, his face calm. {THREE}: three men. {NOSMILE}. Medium view.",
  "The two guards hold his arms fast; all three stand for a moment and he looks straight ahead. No one strikes. Exactly three men." + FR)
S('C12c', "In {CHALL}: {STEPHEN}, stands alone in the middle of the floor, seen from behind, before the half circle of about twenty seated {COUNCIL}, with {CAIAPHAS}, in the centre facing us. Wide view.",
  "He stands upright and still with his back to us; the seated men look at him. No one gets up. The small lamp flames stay as they are painted." + FR)
S('C13a', "In {CHALL}: {WITN}, stand on the right; the thin one points with a stretched-out arm to the left at {STEPHEN}, who stands on the left with his arms hanging at his sides and looks at them quietly. {THREE}: three men in front. Medium view.",
  "The thin man speaks loudly, his arm still; the stocky man beside him keeps his lips closed. Stephen stands quite still. A clear gap stays between them. Exactly three men in front." + LIPS + FR)
P('C13b', "{EMPTY}. The high, plain, square white and gold sanctuary of the temple in Jerusalem rises over its wide, empty court under a heavy grey evening sky. {NOWRITE}. No domes, no towers, no crosses, no statues. Wide view.")
P('C13c', "Close view: one large, closed old scroll of parchment on two plain wooden rollers, wrapped in a dark-red cloth, lies on a stone ledge in dim lamplight. {NOPEOPLE}. {NOWRITE}.")
P('C14b', "Remembered from long ago: {MOSES}, stands on a rocky height in the desert, seen from the side, and holds two plain, blank stone tablets with straight flat top edges and square corners before his chest. {ONE}. {NOWRITE}. Pale morning sky. Medium view.")
S('C15a', "Close view of five seated {COUNCIL}, with {CAIAPHAS}, in the middle, who all stare at the same place in front of them, struck silent, the anger gone from their faces. Exactly five men. {CHBG}.",
  "The five men sit quite still and stare straight ahead, their lips closed. No one turns to his neighbour. Exactly five men." + FR)
S('C15b', "Close view of {STEPHEN}, facing us, his face full of deep, untroubled peace. His forehead, cheeks and eyes are lit by a clear, soft brightness, by far the brightest thing in the picture; his hair, beard and clothes are not lit up. The wall behind his head is dark and plain. {ONE}. No halo, no rays, no wings.",
  "He stands quite still like a portrait and breathes; his face stays exactly as clear and bright the whole time, from the first moment to the last. No ray, no ring and no new light appears. His lips stay closed." + EYES + FR)
S('C15c', "In {CHALL}: {STEPHEN}, stands alone in the middle of the dim floor, small and upright, his calm face clear and bright, and round him in the half circle all the seated {COUNCIL}, look at him in silence. Seen from the side. {NOHALO}. Wide view.",
  "Nobody moves: all look at the one man in the middle, who stands quite still. The light stays exactly as it is painted." + FR)

NOTES = [
 "Text: Acts 6:1-15, complete, one beat per verse, cut from the BSB by program (pipeline/author.py). Read verse by verse; no slips found.",
 "Speakers: N narrator; PE Peter for the words of the Twelve (6:2-4; the text gives them to all twelve, so the choice of Peter is I); WI the false witnesses (6:11, 6:13-14).",
 "Still ids: A = 6:1-7, B = 6:8-10, C = 6:11-15, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. Lean unit (budget): pictures of things and places have no clip.",
 "New sheets: STEPHEN (Acts 7 must reuse him word for word; voice am_puck -1) and PHILIP_E (Philip, one of the seven; Acts 8 and 21:8 must reuse him; he is not PHILIP the apostle of s08e02b). The text describes neither man (I). The other five are the block FIVE in the order Prochorus, Nicanor, Timon, Parmenas, Nicolas.",
 "6:1 Grecian and Hebraic Jews are told apart only by dress and hair (I); neither group is shown as villains, the widows are overlooked and not driven off. 6:6 it is left open by the text who lays on hands; painted as the apostles (I). 6:7 the obedient priests are a line in the temple court. 6:8 the wonders are not named; two healings are painted (I).",
 "6:9 whether one synagogue or several is meant is not decided: one room, men from the four places named. Saul is not named before 7:58 and is not shown, although Cilicia was his home province. 6:11-14 the witnesses are ordinary men, and what they say is shown as the text calls it, false. 6:12-15 the council are painted as dignified men; the high priest is Caiaphas as in Acts 4:6 (7:1 does not name him: I).",
 "6:15 the face like the face of an angel: a clear, calm brightness on his face alone, no halo, no wings (I). C15b and C15c end this unit; Acts 7 opens in the same room.",
]
finish(ID, "The Seven", "Acts 6", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 6, complete.", "The imagery is artistic interpretation."], a['style'])
