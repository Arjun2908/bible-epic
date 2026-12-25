#!/usr/bin/env python3
"""Builds episodes/s03e05a/episode.json (Numbers 1-4, condensed to whole verses). Run from the repo root. Paintings unit: no clips."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e05a'; a = L('s03e04a'); p4 = L('s03e04c')
C = {k: a['characters'][k] for k in ['MOSES', 'AARON', 'AARON_P', 'TABT', 'LAMP', 'TABLEB', 'INC', 'BRA', 'ARK']}
C.update({k: p4['characters'][k] for k in ['NADAB_P', 'ABIHU_P', 'ELEAZAR', 'ITHAMAR']})
C['NAHSHON'] = {"name": "Nahshon son of Amminadab, leader of Judah", "ref": "refs/REF-NAHSHON.jpg", "desc": "Nahshon, the leader of the tribe of Judah, an upright, powerful Israelite man of about fifty with warm olive-brown skin, a long, noble face with a high-bridged nose, a strong chin and keen dark brown eyes under straight black brows, thick, wavy black hair with grey at the temples to his neck and a full, broad black beard with one grey streak down its middle, wearing an ankle-length long-sleeved robe of deep crimson wool with a wide dark-brown leather belt, a dark-brown wool mantle over his shoulders and leather sandals"}
B = {n: a['blocks'][n] for n in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'HEBREWS', 'FORMLESS', 'GLOW', 'NOPEOPLE', 'NOWRITE', 'CAMPBG', 'NOBLOOD', 'HCAMP', 'WILDER', 'SHEETBG', 'HOLY', 'VEIL', 'MOSTHOLY', 'COURTBG']}
B.update({n: p4['blocks'][n] for n in ['FOUR', 'NOSMILE', 'TENTM', 'CENSER', 'TENTBG']})
B.update({
 "LEV": "Levites, Israelite men with warm olive-brown skin, curly dark hair and full dark beards, in plain knee-length tunics of undyed cream wool with broad dark-grey woven belts",
 "LEADERS": "leaders of the tribes, dignified Israelite men between forty and sixty with warm olive-brown skin and full dark or greying beards, in ankle-length robes of plain rust-brown, ochre, olive-green and dark-blue wool, each with one tall, plain wooden staff",
 "MEN": "Israelite men between twenty and fifty with warm olive-brown skin, curly dark hair and dark beards, in knee-length wool tunics of cream, brown and grey",
 "BANNER": "one long, plain cloth banner of a single colour on a tall wooden pole, with no picture, no sign and no letters on it",
 "PLAINBG": "Behind there is only the empty, pale gravel desert plain and bare red-brown mountains, out of focus",
 "SPEARS": "with simple bronze-headed spears; no helmets, no armour, no shields of metal",
 "PEBBLES": "small, smooth pebbles",
 "ARKB": "a long, chest-shaped load wholly covered with one solid blue cloth that hangs down on all sides, so that nothing of what is under it can be seen, on two long gold-covered carrying poles",
 "LEATHERB": "a load wholly covered with plain fine brown leather, tied down, so that nothing of what is under it can be seen, on two long carrying poles",
})
V = {1: [1, 2, 3, 4, 17, 18, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 46, 47, 48, 50, 52, 53, 54], 2: [1, 2, 3, 10, 17, 18, 25, 34], 3: [2, 4, 5, 6, 11, 12, 13, 14, 15, 17, 23, 29, 35, 39, 40, 43, 44, 45, 46, 47, 51], 4: [1, 4, 5, 6, 7, 8, 9, 11, 13, 15, 20, 21, 24, 25, 29, 31, 46, 47, 48, 49]}
LAST = {1: 54, 2: 34, 3: 51, 4: 49}
beats([('NUM', c, 1, n) for c, n in LAST.items()], {('NUM', c, v): 'G' for c, n in LAST.items() for v in range(1, n + 1)})      # the whole chapters first, so that every quotation is opened and closed where the BSB does it; every quoted word is the LORD's
author._beats[:] = [b for b in author._beats if b['ref']['v'][0] in V[b['ref']['ch']]]
print(len(author._beats), 'beats kept,', sum(len(s['text'].split()) for b in author._beats for s in b['segs']), 'words')
def P(i, prompt, tag='I'): S(i, prompt, '', tag)
REF('REF-NAHSHON', "Character reference sheet of {NAHSHON}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: Numbers 1, the census
P('A01a', "{HCAMP}, spread out at the foot of a bare, jagged red-brown mountain in clear spring morning light. {WILDER}. Very wide view from above.", 'T')
P('A01b', "{HOLY}. {MOSES}, seen from the side, stands barefoot and alone in the dim room before {VEIL}, and listens with bowed head; soft golden light falls on him from above the curtain. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.", 'T')
P('A02a', "A great gathering of {HEBREWS}, old and young, families close together, fills the desert plain and looks toward us, waiting. {CAMPBG}. Wide view.", 'T')
P('A02b', "Close view of one Israelite man of about thirty with a dark beard in a brown wool tunic, looking straight ahead as his name is called; other men beside him, out of focus. {CAMPBG}.")
P('A03a', "Two long, straight rows of {MEN}, {SPEARS}, stand on the plain, a young beardless man of twenty at the front between older men. {PLAINBG}. Wide view.")
P('A04a', "{MOSES}, and {AARON}, stand side by side on a low rock on the left; before them on the right stand a row of {LEADERS}. {NOHALO}. {CAMPBG}. Medium-wide view.", 'T')
P('A17a', "{NAHSHON}, steps forward out of a row of {LEADERS}, and lays his right hand on his breast. {NOHALO}. {CAMPBG}. Medium view.")
P('A18a', "Very wide view from above: long lines of {HEBREWS}, stream from every side between low cloth shelters to one open place in the middle of the camp, where a few men stand on a low rock. {WILDER}.", 'T')
P('A18b', "An old Israelite grandfather with a white beard, his bearded son of about forty-five and his grandson of about twenty stand side by side, hands on one another's shoulders, and say from whom they come. {THREE}. {CAMPBG}. Medium view.")
P('A19a', "{MOSES}, sits on a flat stone in the shade of a cloth awning; a line of {MEN}, passes before him one by one, and he looks each in the face. {NOHALO}. {PLAINBG}. Medium-wide view.", 'T')
P('A21a', "Close view: a man's brown hand drops one of many {PEBBLES} into a big clay bowl that is already almost full. {HANDS}. {NOWRITE}. Warm side light.")
P('A21b', "A long line of {MEN}, seen from the side, walks past from left to right, one behind the other, close to us, each touching the shoulder of the man before him. {PLAINBG}. Medium view.")
P('A23a', "Close view of the serious faces of four Israelite men in a row, seen from the side, one young, one grey-bearded, one scarred on the brow, one laughing with closed lips. Exactly four men. {PLAINBG}.")
P('A25a', "Israelite shepherds, seven {MEN}, with staffs, leave their flock of sheep and goats and come toward us across the gravel to be counted. {PLAINBG}. Wide view.")
P('A27a', "{NAHSHON}, stands with a tall plain staff before a huge crowd of {MEN}, that fills the whole plain behind him to the horizon. {NOHALO}. Wide view from slightly above.", 'T')
P('A29a', "Close view: rows of {PEBBLES}, laid out in straight lines of ten on a plain brown cloth, a man's finger pushing one more into its place. {HANDS}: exactly one hand. {NOWRITE}. View from above.")
P('A31a', "A mother in a grey-blue wool dress with a linen head scarf ties the leather belt of her tall son of twenty, who looks away over her head toward the waiting men. {TWO}. {CAMPBG}. Medium view.")
P('A33a', "{MEN}, about thirty of them, sit in rows on the ground in front of their low cloth shelters, and one after another rises to his feet; three in the middle are standing. {CAMPBG}. Wide view.")
P('A35a', "Two brothers, Israelite men of about twenty-five, clasp forearms and stand up together from beside a small cooking fire. {TWO}. {CAMPBG}. Medium view.")
P('A37a', "Close view of the sandalled feet of many men walking in a line over pale gravel, light dust at their heels, long morning shadows. No faces.")
P('A39a', "Seen from high above: a mass of many thousand men stands in square blocks on a pale desert plain, tiny, with narrow lanes between the blocks. {WILDER}. Very wide view.")
P('A41a', "An Israelite blacksmith of about forty with bare brown forearms lays his bronze hammer on a stone and turns to go to the counting, a leather apron over his grey tunic. {ONE}. {CAMPBG}. Medium view.")
P('A43a', "Evening light: the last man of a long line, a lame, grey-bearded Israelite leaning on a stick, steps up before {AARON}, who greets him kindly with an open hand. {TWO}. {NOHALO}. {PLAINBG}. Medium view.")
P('A46a', "Twelve big clay bowls stand in one long row on a brown cloth on the ground, every one heaped full of {PEBBLES}. {NOPEOPLE}. {NOWRITE}. Low sunlight. View along the row.")
P('A46b', "{MOSES}, seen from behind, stands on a rock at sunset and looks over an endless multitude of {HEBREWS}, that covers the whole desert plain to the foot of the mountains. {NOHALO}. Very wide view.")
P('A47a', "A group of ten {LEV}, stands quietly to one side in the shade and watches the long line of the counted men pass far off. {PLAINBG}. Medium-wide view.", 'T')
P('A48a', "Close view of {MOSES}, listening with closed lips and lifted eyes, soft golden light from the right on his face. {ONE}. {NOHALO}. Dark woven curtain behind, out of focus.")
P('A50a', "{TABT}. Four {LEV}, stand at the four corners of the court, small. Low, clear light. Wide view from above.", 'T')
P('A50b', "Eight {LEV}, lift a long, folded, heavy roll of brown leather hides onto their shoulders together and walk with it to the right. Exactly eight men. {PLAINBG}. Medium-wide view.", 'T')
P('A52a', "Four different long, plain cloth banners, one deep crimson, one ochre-yellow, one olive-green and one dark blue, each on its own tall wooden pole, stand far apart above a sea of low cream and brown cloth shelters. No pictures, no signs and no letters on the banners. {WILDER}. Wide view.", 'T')
P('A53a', "Evening: {LEV}, sit and stand on guard before their low shelters along a straight wall of plain white linen hangings; one of them holds up his open hand to stop a stranger in a grey cloak. {NOWRITE}. Medium-wide view.", 'T')
P('A53b', "Night: {TABT}. A tall, soft, white cloud stands over the tent, faintly golden from inside. All round the court burn the small fires of guards. {FORMLESS}. Wide view from above.")
P('A54a', "An Israelite family, father, mother, a girl and a small boy, carries poles and a rolled brown cloth across the plain to its new place in the camp. {FOUR}. {CAMPBG}. Medium view.")

# ===== B: Numbers 2, the order of the camp
P('B01a', "{MOSES}, on the left and {AARON}, on the right stand side by side before the front curtain of a tent, woven in blue, purple and scarlet, and listen with bowed heads. {TWO}. {NOHALO}. {FORMLESS}. Medium view.", 'T')
P('B02a', "Seen from very high above, like from a cloud: in the middle of a pale desert plain {TABT}, small, with a wide, empty ring of ground round it, and beyond the empty ring on all four sides four great, separate fields of hundreds of low cloth shelters. {WILDER}. Very wide view.", 'T')
P('B02b', "Close view of a strong man's two hands ramming the foot of a tall wooden banner pole into a heap of stones; the hem of a plain crimson cloth hangs into the picture. {HANDS}. {NOWRITE}.")
P('B03a', "Sunrise: {NAHSHON}, stands beside {BANNER}, deep crimson, and looks toward the first sunlight on the horizon; behind him lie hundreds of low cloth shelters. {ONE}. {NOHALO}. Wide view.", 'T')
P('B03b', "Low, golden sunrise light falls through the lanes of {HCAMP}, long shadows toward us, families coming out of their shelters. Wide view.")
P('B10a', "Midday on the south side of the camp: an Israelite leader of about fifty-five with a square grey beard, in an ochre-yellow robe, stands with folded arms beside {BANNER}, ochre-yellow; low shelters behind him. {ONE}. Medium-wide view.", 'T')
P('B17a', "On a march through the desert, seen from the side: a long column of {LEV}, carrying rolled curtains, bundled poles and covered loads on their shoulders, walks in good order from left to right, with a crowd of armed tribesmen far ahead and another far behind. {WILDER}. Very wide view.", 'T')
P('B17b', "The middle of a great camp being taken down at dawn: {LEV}, lift rolled curtains, bundled poles and leather-covered loads onto their shoulders around the bare ground where the tent stood. {WILDER}. Wide view.", 'T')
P('B18a', "Late afternoon on the west side of the camp: a slender Israelite leader of about forty-five with a short black beard, in an olive-green robe, holds {BANNER}, olive-green, in the wind, the low sun behind him. {ONE}. {NOHALO}. Medium-wide view.", 'T')
P('B25a', "Cold evening on the north side of the camp, dark mountains behind: a heavy, broad Israelite leader of about sixty with a long grey beard, in a dark-blue robe, stands watch beside {BANNER}, dark blue. {ONE}. Medium-wide view.", 'T')
P('B34a', "{HCAMP}. In the middle, far off, a long white linen wall and one brown, flat-roofed tent with a soft white cloud standing over it. People at peace before their shelters. Golden evening light. {FORMLESS}. Very wide view from a hill.", 'T')
P('B34b', "A great multitude of {HEBREWS}, on the march comes toward us across the plain in broad, orderly groups, plain banners of crimson, ochre-yellow, olive-green and dark blue above them. No signs on the banners. {WILDER}. Very wide view.", 'T')

# ===== C: Numbers 3, the Levites
P('C02a', "{AARON_P}, stands in the middle; at his left side {NADAB_P}, and {ABIHU_P}, at his right side {ELEAZAR}, and {ITHAMAR}. Exactly five men in one row. {NOHALO}. {NOSMILE}. {COURTBG}. Medium-wide view.", 'T')
P('C04a', "{NADAB_P}, and {ABIHU_P}, walk side by side toward us in the dim court, each holding {CENSER}, their faces proud and careless. {TWO}. {NOSMILE}. {TENTBG}. Medium view.", 'T')
P('C04b', "Two shallow bronze fire pans lie overturned on trodden earth before a curtain of blue, purple and scarlet, scattered coals dying beside them, a last thread of grey smoke. {NOPEOPLE}. {NOBLOOD}. Close view.")
P('C04c', "{AARON_P}, stands in the middle, silent and grave; on the left beside him {ELEAZAR}, on the right beside him {ITHAMAR}. {THREE}. {NOHALO}. {NOSMILE}. {COURTBG}. Medium view.", 'T')
P('C05a', "Seen from behind, {MOSES}, stands small before a high curtain of blue, purple and scarlet, soft golden light coming through its upper edge. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('C06a', "{MOSES}, on the left leads a long file of {LEV}, toward {AARON_P}, who stands waiting on the right with open hands. {NOHALO}. {COURTBG}. Medium-wide view.", 'T')
P('C06b', "Close view of a young Levite of about twenty-five with warm olive-brown skin and a short dark beard, in a cream wool tunic, bowing his head, moved, as an old man's hand is laid on his shoulder. {COURTBG}.")
P('C11a', "{MOSES}, kneels with his face lowered and both hands open on his knees in soft golden light that falls from above. {ONE}. {FORMLESS}. {NOHALO}. Dark woven curtain behind. Medium view.")
P('C12a', "A Levite of about thirty with a dark beard in a cream wool tunic on the left and an Israelite father on the right, who holds his newborn first son, wrapped in plain cloth, on his arm, face one another; the father looks at the Levite with thanks. {TWO}, and the one baby. {CAMPBG}. Medium view.")
P('C13a', "Night in ancient Egypt long ago: a dark street of flat-roofed mud-brick houses, in every doorway a trembling light, one pale, formless shadow of cloud passing over the roofs under the stars. {NOPEOPLE}. {FORMLESS}. Wide view.", 'T')
P('C13b', "Night, inside a poor mud-brick house in Egypt: an Israelite mother in a dull-red wool dress holds her sleeping, living little son tight against her; lamplight on both faces. {TWO}. Close view.")
P('C13c', "Close view: a newborn white lamb stands on shaky legs beside its mother in dry grass, early light. {NOPEOPLE}.")
P('C14a', "The bare, jagged red-brown mountains of the Wilderness of Sinai in hard noon light, one lonely acacia tree on the gravel plain before them. {EMPTY}. Very wide view.", 'T')
P('C15a', "Before a low cloth shelter a Levite father in a cream wool tunic lifts up his baby son of a few months for {MOSES}, to see; the young mother in a brown dress stands beside them. Exactly three grown people and one baby. {NOHALO}. {CAMPBG}. Medium view.", 'T')
P('C17a', "Seen as an old memory, with dim, soft edges: three Israelite brothers of long ago, bearded men in plain wool robes of brown, grey and cream, stand side by side before one low, wide tent of dark goat hair. {THREE}. Medium view.", 'T')
P('C23a', "Low evening sun: {LEV}, and their families put up low brown shelters behind the long, plain back wall of a brown leather-covered tent and its white linen court wall. Wide view.", 'T')
P('C29a', "Bright noon: {LEV}, about twenty of them, sit resting before a row of low cloth shelters beside a long, straight wall of plain white linen hangings. Medium-wide view.", 'T')
P('C35a', "Cold morning: {LEV}, stack tall wooden posts, bronze bases and coils of rope neatly beside their shelters under a dark mountain. {NOWRITE}. Medium-wide view.", 'T')
P('C39a', "A great company of {LEV}, with their little sons on their arms and at their hands stands before {MOSES}, and {AARON_P}, who are seen from behind in the foreground. {NOHALO}. {PLAINBG}. Wide view.", 'T')
P('C39b', "Close view: an old Levite grandfather with a white beard in a cream wool tunic holds his baby grandson against his shoulder, and beside him stands the bearded father, a hand on the child's back. Exactly two men and one baby. {PLAINBG}.")
P('C40a', "Five Israelite firstborn sons of very different ages stand in a row: a baby on his mother's arm at the left, then a boy of five, a boy of ten, a youth of sixteen and a bearded man of thirty. {CAMPBG}. Medium-wide view.", 'T')
P('C43a', "Close view: on a brown cloth lie two long, straight rows of {PEBBLES}, one of white and one of dark stones, side by side; the dark row reaches a little further than the white one. {NOPEOPLE}. {NOWRITE}. View from above.")
P('C44a', "Close view of {MOSES}, from the side, his eyes closed, listening, soft golden light on his forehead. {ONE}. {NOHALO}. Dark background.")
P('C45a', "{LEV}, drive a herd of brown cattle, sheep and goats past the white linen wall of the court in dusty golden light. Wide view.", 'T')
P('C46a', "A group of anxious Israelite fathers with their small sons stands apart on the gravel, left over from the count, while the other families go away behind them. {CAMPBG}. Medium-wide view.")
P('C47a', "Close view: five small, rough, irregular lumps of raw silver lie in one pan of a simple bronze hand balance, a smooth dark stone weight in the other pan; a man's hand holds the balance by its cord. No coins. {HANDS}: exactly one hand. {NOWRITE}.", 'T')
P('C47b', "An Israelite father in a brown tunic lays a small piece of rough silver into the open palm of {MOSES}, his little son of six holding on to his belt. {THREE}. No coins. {NOHALO}. {CAMPBG}. Medium view.")
P('C51a', "{MOSES}, on the left hands a heavy, tied brown leather bag to {AARON_P}, on the right; {ELEAZAR}, and {ITHAMAR}, stand behind their father. {FOUR}. {NOHALO}. {COURTBG}. Medium view.", 'T')

# ===== D: Numbers 4, how the holy things are carried
P('D01a', "{MOSES}, and {AARON_P}, stand side by side in the court in the first light and look up at a tall, soft white cloud that has begun to rise from the roof of the tent behind them. {TWO}. {FORMLESS}. {NOHALO}. Wide view.")
P('D04a', "{HOLY}. {LAMP}, burning, on the left, {TABLEB}, on the right, and {INC}, in the middle before the curtain at the far end. {NOPEOPLE}. Wide view.", 'T')
P('D05a', "{HOLY}. {AARON_P}, {ELEAZAR}, and {ITHAMAR}, seen from behind, reach up together and take down the great curtain of blue, purple and scarlet from four gold-covered posts; behind it only deep darkness. {THREE}. {NOHALO}. Wide view.", 'T')
P('D05b', "{MOSTHOLY}. A great woven curtain of blue, purple and scarlet sinks down over a chest-shaped object and already hides it wholly; {AARON_P}, and {ELEAZAR}, hold the curtain high before their faces from left and right, their eyes lowered. {TWO}. {NOHALO}. Medium-wide view.", 'T')
P('D06a', "{ELEAZAR}, and {ITHAMAR}, spread one solid, plain blue cloth over a long, chest-shaped, leather-covered load that stands on the ground between them. {TWO}. Dim golden light, golden wall behind. Medium view.", 'T')
P('D06b', "Close view: two hands from white linen sleeves push a long, gold-covered wooden pole through a gold ring at the lower edge of a chest-shaped load under a blue cloth. {HANDS}: exactly two hands.", 'T')
P('D07a', "Close view of a small golden table spread with a plain blue cloth; on the cloth stand golden plates, cups, bowls and a pitcher, and two neat stacks of flat, round loaves of bread. A priest's hand sets down the last cup. {HANDS}: exactly one hand. {NOWRITE}.", 'T')
P('D07b', "Very close view of flat, round, golden-brown loaves of bread in two neat stacks on a plain blue cloth, dim golden light from the left. {NOPEOPLE}. {NOWRITE}.", 'T')
P('D08a', "{ITHAMAR}, throws a wide scarlet cloth over a small table laden with golden vessels, the cloth still billowing in the air. {ONE}. Dim golden wall behind. Medium view.", 'T')
P('D09a', "Close view of {LAMP}, its lamps all dark now, the last thin smoke rising; a plain blue cloth is being drawn up round its foot by two hands from white linen sleeves. Dim light.", 'T')
P('D09b', "Close view: on a plain wooden carrying frame with two poles lies {LEATHERB}; two hands from white linen sleeves tie the last cord round the leather. {HANDS}: exactly two hands. Dim light.", 'T')
P('D11a', "{ELEAZAR}, bends over {INC}, no fire on it, and draws a plain blue cloth over its top. {ONE}. Dim golden wall behind. Medium view.", 'T')
P('D13a', "In the open court {ITHAMAR}, scrapes cold grey ashes out of {BRA}, with a bronze shovel into a bronze pan. {ONE}. {COURTBG}. Medium view.", 'T')
P('D13b', "{ELEAZAR}, and {ITHAMAR}, spread one great purple cloth over a large, square, chest-high altar in the open court; only its lower edge of dull bronze is still to be seen. {TWO}. {COURTBG}. Medium-wide view.", 'T')
P('D15a', "{LEV}, exactly four men, two in front and two behind, carry {ARKB}, on their shoulders across the open court; their eyes are lowered, no hand touches the cloth. Medium-wide view.", 'T')
P('D15b', "Close view of a young Levite's shoulder under a gold-covered pole, sweat on his temple, his eyes turned away from the blue cloth beside him with fear and awe. {ONE}. {COURTBG}.")
P('D15c', "{AARON_P}, stands before the closed front curtain of the tent, blue, purple and scarlet, and with an open hand gives a sign to four {LEV}, who wait with bowed heads on the right to come and carry. Exactly five men. {NOHALO}. {COURTBG}. Medium-wide view.", 'T')
P('D20a', "A line of {LEV}, stands with their backs turned to the closed front curtain of the tent, blue, purple and scarlet, their heads bowed, and waits outside. {NOSMILE}. Medium-wide view.", 'T')
P('D20b', "A closed curtain of blue, purple and scarlet, with one thin line of golden light under its lower edge on the dark ground. {NOPEOPLE}. {NOWRITE}. Close view.")
P('D21a', "{MOSES}, stands in the court and turns his head to listen toward a soft golden light from the upper right. {ONE}. {FORMLESS}. {NOHALO}. {COURTBG}. Medium view.")
P('D24a', "Eight {LEV}, let down a long wall of plain white linen hangings from its posts and gather the falling cloth in their arms. {PLAINBG}. Wide view.", 'T')
P('D25a', "{ITHAMAR}, on the left points the way with his open hand while six {LEV}, roll up a huge, thick covering of brown leather hides on the ground. {PLAINBG}. Medium-wide view.", 'T')
P('D25b', "Close view: men's brown hands fold a heavy curtain woven of blue, purple and scarlet yarn and white linen, fold upon fold. {HANDS}. {NOWRITE}.", 'T')
P('D29a', "Four strong {LEV}, a grey-bearded man of fifty and three men of thirty, stand in a row and are looked over by {MOSES}. Exactly five men. {NOHALO}. {PLAINBG}. Medium view.", 'T')
P('D31a', "Two strong {LEV}, carry one tall, gold-covered wooden frame between them on their shoulders, bent under its weight; behind them others carry posts and heavy silver bases. {PLAINBG}. Medium-wide view.", 'T')
P('D31b', "Close view: a man's hands pull a long bronze tent peg out of the stony ground; a coil of rope and a wooden mallet lie beside it. {HANDS}: exactly two hands.", 'T')
P('D46a', "{MOSES}, {AARON_P}, and {NAHSHON}, stand together under an awning on the left; a long line of {LEV}, comes toward them from the right. {NOHALO}. {PLAINBG}. Medium-wide view.", 'T')
P('D47a', "Seen from behind, a file of {LEV}, with bundles, posts and rolled curtains on their shoulders goes away from us across the plain. {WILDER}. Wide view.", 'T')
P('D48a', "Thousands of {LEV}, stand in straight ranks on the desert plain in the early sun, seen from a height, a dismantled camp of poles and rolled cloth beside them. Very wide view.", 'T')
P('D49a', "Close view: an old man's hand lays the end of a wooden carrying pole on the shoulder of a kneeling Levite of about thirty, who takes hold of it with both hands. {COURTBG}.")
P('D49b', "The whole camp of Israel on the move at sunrise: in the middle of the broad column four men carry {ARKB}, before and behind them walk {HEBREWS}, in great, orderly groups under plain banners, and a tall white cloud goes before them all. {FORMLESS}. {WILDER}. Very wide view.")

def gaps(c):
    r = []
    for v in range(1, LAST[c] + 1):
        if v in V[c]: continue
        if r and r[-1][1] == v - 1: r[-1][1] = v
        else: r.append([v, v])
    return ', '.join(str(x) if x == y else f'{x}-{y}' for x, y in r)
NOTES = ["Text: Numbers 1-4, condensed to whole verses, one beat per verse, cut from the BSB by program. Left out: " + '; '.join(f'chapter {c}: {gaps(c)}' for c in V) + ". Left out are the names of the tribal leaders in 1:5-16, the repeated census formula before every tribe's number (the numbers of all twelve tribes are spoken), most sums of the four camps, the Levite clans with their single numbers, and repeated duties. Speakers: N narrator, G the LORD.",
 "The numbers are spoken as written; the debate about the size of the census is not raised. The counting is shown as men passing and pebbles laid in bowls (I): the text says 'names, one by one' and names no tool. No writing is shown.",
 "Banners: Numbers 2:2 names standards and banners but not their colours or signs. Here they are plain cloth of one colour without signs: Judah crimson, Reuben ochre-yellow, Ephraim olive-green, Dan dark blue (I). Later units please keep these.",
 "Camp: the tent with its court in the middle, an empty ring round it (2:2 'at a distance'), a field of shelters on each of the four sides; Judah toward the sunrise.",
 "4:5-14: only the priests handle and cover the holy things; the Levites are seen only with covered loads. The ark is outermost blue (4:6), the other holy things outermost leather. Nobody touches the loads.",
 "God is never pictured: formless light and cloud. 3:4 the death of Nadab and Abihu is shown only by two fallen fire pans. 3:13 the night in Egypt without any dead.",
 "New sheet: REF-NAHSHON (NAHSHON, for Numbers 7 and 10; the text gives no looks: I). Sheets of others: TABT, LAMP, TABLEB, INC, BRA, AARON_P (s03e04a), NADAB_P, ABIHU_P, ELEAZAR, ITHAMAR (s03e04c), ARK is not seen uncovered.",
 "Silver is shown as weighed raw pieces, not coins (3:47 shekel is a weight). Paintings unit: no clips. Ids: A = chapter 1, B = 2, C = 3, D = 4, then verse and letter."]
C.pop('ARK')
finish(ID, "Numbered in the Wilderness", "Numbers 1-4", C, B, {'G': a['voices']['G']}, NOTES, ["Every spoken word is Scripture: from Numbers 1 to 4, condensed to whole verses.", "The imagery is artistic interpretation."], a['style'], takes=2)
LT = dict(A=1, B=2, C=3, D=4); have = {(LT[s['id'][0]], int(s['id'][1:3])) for s in author._stills if s['tag'] != 'REF'}
want = {(c, v) for c, vs in V.items() for v in vs}; assert have == want, have ^ want
