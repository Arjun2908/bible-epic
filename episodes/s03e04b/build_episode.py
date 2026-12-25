#!/usr/bin/env python3
"""Builds episodes/s03e04b/episode.json (Exodus 35-40, selected; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's03e04b'; m = L('s03e03d'); c3 = L('s03e03c'); k = L('s05e01b')
C = {'MOSES': m['characters']['MOSES'], 'AARON': m['characters']['AARON'], 'ARK': k['characters']['ARK']}
_a = L('s03e04a')['characters']          # one set of sheets for the sanctuary, made by s03e04a
for new, old in (('BEZALEL', 'BEZALEL'), ('OHOLIAB', 'OHOLIAB'), ('LAMPSTAND', 'LAMP'), ('BREADTABLE', 'TABLEB'), ('INCENSEALTAR', 'INC'), ('BRONZEALTAR', 'BRA'), ('TABERNACLE', 'TABT')): C[new] = _a[old]
B = {x: m['blocks'][x] for x in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOHALO', 'HEBREWS', 'FORMLESS', 'HCAMP', 'WILDER', 'SINAI', 'HANDSM', 'NOSWORD']}
B.update({
 "SHEETBG": "The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other things and no people anywhere",
 "NOPEOPLE": "No people and no human figures anywhere, not even small or far away",
 "NOWRITE": "No letters, no signs and no writing anywhere",
 "FOUR": "Exactly four people in the picture, no one else",
 "WORKYARD": "an open working place on the stony desert ground in the camp of Israel, under a wide awning of plain cream cloth on wooden poles, in clear daylight; no buildings, no walls",
 "WORKBG": "Behind there is only the plain cream cloth of an awning in soft daylight, out of focus: no walls, no windows, no shelves",
 "WCLOTH": "The object stands on a plain, undyed linen cloth in soft daylight; behind it only dark, empty shadow, no sky, no landscape",
 "THREEC": "blue, purple and scarlet",
 "HOLY": "inside the tabernacle: on both sides straight, flat walls of tall, upright wooden boards overlaid with gold, on the ground the bare desert sand, overhead a ceiling of linen cloth woven in blue, purple and scarlet; no windows, no statues, no furniture that is not named",
 "VEIL": "the veil, one tall, heavy curtain woven in blue, purple and scarlet with a pattern of winged cherubim, hanging from gold hooks on four gold-covered posts",
 "WOMENW": "Israelite women, grown and mature, with warm olive-brown skin, in ankle-length long-sleeved wool dresses of dull red, brown and grey-blue with plain linen head scarves",
 "TOOLS": "Tools are only of wood, stone and dull bronze: no iron, no steel, no modern tools",
 "LAMPU": "the golden lampstand, about as tall as a boy, all of one piece of hammered pure gold: one upright central shaft on a broad foot, and six curved branches, three on the left side and three on the right side, rising in pairs from the shaft to one level; small almond blossoms with buds and petals are worked into the shaft and the branches; on the top of the shaft and of each branch sits one small, open, empty oil lamp, exactly seven lamps in one straight row, all dark: no flame, no light and no smoke on any of them",
 "TABLEU": "the golden table, a small, low, rectangular table of wood covered all over with plain gold, with four straight legs, a narrow gold rim round its top, a gold ring at each leg and two gold-covered carrying poles through the rings; its top is quite empty, no bread and no vessels on it",
 "CLOUD": "one great, dense, white cloud, soft and heavy, resting low; it is not smoke and not a storm",
})
VO = {"MO": "bm_daniel -1", "CR": "am_eric", "PC": "am_michael"}
W = 0
for p, sp in [(('EXO', 35, 4, 9), 'MO'), (('EXO', 35, 20, 22), None), (('EXO', 35, 25, 26), None), (('EXO', 35, 30, 31), 'MO'), (('EXO', 36, 3, 8), {5: 'CR', 6: 'PC'}), (('EXO', 36, 14, 14), None), (('EXO', 36, 19, 19), None), (('EXO', 36, 34, 35), None),
              (('EXO', 37, 1, 2), None), (('EXO', 37, 6, 10), None), (('EXO', 37, 17, 18), None), (('EXO', 37, 25, 25), None), (('EXO', 38, 1, 2), None), (('EXO', 38, 8, 8), None), (('EXO', 38, 16, 16), None),
              (('EXO', 39, 8, 8), None), (('EXO', 39, 14, 14), None), (('EXO', 39, 22, 22), None), (('EXO', 39, 24, 26), None), (('EXO', 39, 30, 30), None), (('EXO', 39, 32, 32), None), (('EXO', 39, 42, 43), None), (('EXO', 40, 17, 27), None), (('EXO', 40, 29, 31), None), (('EXO', 40, 33, 38), None)]:
    b, ch, x, y = p; W += beats([p], {(b, ch, v): (sp.get(v) if isinstance(sp, dict) else sp) for v in range(x, y + 1)})
print('spoken words', W)
def P(i, prompt, tag='T', refs=None): S(i, prompt, '', tag, refs=refs)          # paintings unit: no clips at all
# ===== A: Exodus 35, the offering
P('A04a', "{MOSES}, stands on a low rock and speaks with one lifted hand to a great gathering of {HEBREWS}, who fill the plain before him, seen from behind; behind him rises {SINAI}. {NOHALO}. {NOSWORD}. Clear morning light. Wide view.")
P('A05a', "Close view of {MOSES}, speaking to the people with warmth and authority, his open hand before him. {ONE}. Behind him only pale sky and the bare red-brown mountain, out of focus. {NOHALO}.")
P('A05b', "Close view of small lumps of gold, rings of silver and pieces of dull bronze lying side by side in three small heaps on a plain, undyed cloth on the ground, in warm side light. No coins, no crowns. {NOPEOPLE}.")
P('A06a', "Close view of thick skeins of wool yarn, one blue, one purple, one scarlet, beside folded white linen and a bundle of black goat hair on a woven mat. {NOPEOPLE}. Soft daylight.")
P('A07a', "Ram skins dyed deep red and hides of fine dark-brown leather lie folded over a stack of pale acacia boards in the sun. {NOPEOPLE}. Medium-close view.")
P('A08a', "Close view: golden olive oil in a wide clay bowl, beside it small heaps of brown, yellow and white spices and resin on a flat stone. {NOPEOPLE}. Soft light.")
P('A09a', "Close view of an open, cupped hand from a sleeve of undyed wool, holding a few smooth, rounded, uncut gemstones, dark red, green, blue and black. {HANDS}: exactly one hand. {WORKBG}.")
P('A20a', "Seen from behind and above: a great crowd of {HEBREWS}, walks away from us in small groups across the plain toward {HCAMP}, all with their backs to us. {NOSWORD}. Late morning light. Very wide view.")
P('A21a', "In the shade of a low tent of cream cloth an Israelite father, a mother and an old grandmother kneel round a small open wooden chest and look at one another, moved and decided. {THREE}. Soft light. Medium view.", 'I')
P('A21b', "A long line of {HEBREWS}, men and women, old and young, comes from the left with bundles, skins and boards on their arms and shoulders toward {MOSES}, who stands on the right beside a growing pile of gifts on spread cloths. {NOHALO}. Clear daylight. Wide view.")
P('A22a', "Close view: a mature Israelite woman in a linen head scarf takes a gold earring from her own ear, her face calm and glad, her lips closed. {ONE}. Plain cream cloth behind, out of focus.")
P('A22b', "Many hands of men and women, from sleeves of cream, brown and dull red wool, lay gold brooches, rings and necklaces on one big spread cloth on the ground, where a heap of gold jewelry shines. No coins, no crowns. No faces. Seen from above.")
P('A22c', "An old man and a young man, side by side, lift gold bracelets on their open palms toward the sky with solemn faces. {TWO}. {SINAI}, far behind in morning light. {NOHALO}. Medium view.")
P('A25a', "In the shade of an awning six {WOMENW}, sit in a half circle on mats and spin yarn with simple wooden hand spindles; baskets of blue, purple and scarlet wool stand between them. Exactly six women. No spinning wheels. Medium-wide view.")
P('A25b', "Close view of an old woman's brown, wrinkled hands twisting a scarlet thread on a wooden hand spindle. {HANDS}: exactly two hands. {WORKBG}.")
P('A26a', "Two {WOMENW}, sit on the ground before a low tent and spin long black goat hair into thick dark yarn, a goat lying beside them; one of them looks up with bright, eager eyes, lips closed. {TWO}. Medium view.")
P('A30a', "{MOSES}, on the left, lays his hand on the shoulder of {BEZALEL}, who stands before him on the right with bowed head and his hands at his sides; behind them a few {HEBREWS}, look on. {NOHALO}. Clear daylight. Medium view.")
P('A31a', "Close view of {BEZALEL}, looking up from his own open, empty hands with awe and quiet joy, his lips closed. {ONE}. {WORKBG}. {NOHALO}.")
P('A31b', "{BEZALEL}, kneels in the sand and with one finger draws a plain rectangle, the outline of a long tent, on the smooth ground, seen from above. {ONE}. {NOWRITE}. Low, warm light.", 'I')

# ===== B: Exodus 36
P('B03a', "In {WORKYARD}: {MOSES}, stands on the left and points with his open hand to heaps of yarn, skins, boards and metal; {BEZALEL}, and {OHOLIAB}, look them over. {THREE}. {NOHALO}. Medium-wide view.")
P('B03b', "At first light {HEBREWS}, a man with a board on his shoulder, a woman with a bundle of linen, a boy with a small basket, come up a stony path toward an awning already crowded with gifts. Medium-wide view.")
P('B04a', "In {WORKYARD}: five craftsmen in leather aprons, bearded Israelite men, lay down wooden mallets and bronze chisels on a bench and look at one another. Exactly five men. {TOOLS}. Medium view.")
P('B05a', "{BEZALEL}, and {OHOLIAB}, stand before {MOSES}, and speak to him, pointing back with open hands to a huge pile of bundles, skins and boards behind them that is higher than a man. {THREE}. {NOHALO}. Medium view.")
P('B06a', "A bearded Israelite man in a brown tunic stands on a rock in the middle of {HCAMP}, his hands at his mouth, and calls out to the people. Evening light. Wide view.")
P('B06b', "An Israelite woman and her husband stand still on a camp path with a folded cloth on their arms, which they were about to bring, and look at each other, surprised, almost glad. {TWO}. Low cream and brown tents behind, out of focus. Medium view.", 'I')
P('B07a', "A mountain of gifts under a wide awning: rolls of blue, purple and scarlet cloth, white linen, red skins, brown hides, pale boards, bowls of gold and bronze pieces. {NOPEOPLE}. Warm evening light. Wide view.")
P('B08a', "In {WORKYARD}: {OHOLIAB}, stands at a big, upright wooden loom and weaves a wide cloth of white linen with blue, purple and scarlet, on which the first wing of a cherub can be seen; two other weavers work beside him. {THREE}. {TOOLS}. Medium view.")
P('B08b', "Close view of a cloth of fine white linen woven with blue, purple and scarlet; in the weave a cherub, a solemn winged figure with spread wings, worked in coloured thread. {NOPEOPLE}. {NOWRITE}. It fills the whole picture from edge to edge.")
P('B14a', "Four {WOMENW}, spread out one very long, dark curtain of black goat hair over the stony ground and pull it straight. {FOUR}. Bright daylight. Seen from above at a slant.")
P('B19a', "Craftsmen spread a wide covering of ram skins dyed red, sewn together, over a long wooden trestle, and over it others draw a covering of fine dark-brown leather, so that both layers can be seen one above the other. About six bearded Israelite men. Clear daylight. Medium-wide view.")
P('B34a', "Close view: {BEZALEL}, presses a thin, shining sheet of beaten gold onto a tall, upright board of pale acacia wood with a smooth stone; half of the board is already gold, the other half still wood. {ONE}. {WORKBG}. {TOOLS}.")
P('B34b', "A row of tall, upright boards overlaid with gold stands in the sunlight like a wall, held together by long gold-covered crossbars that run through gold rings; at the foot plain silver bases. {NOPEOPLE}. Desert plain behind. Medium-wide view.")
P('B35a', "{VEIL}. It hangs in soft light and fills nearly the whole picture; three weavers, seen from behind and small, stand before it and look up. {THREE}. No windows.")

# ===== C: Exodus 37
P('C01a', "In {WORKYARD}: {BEZALEL}, bends over a plain, open, rectangular chest of pale acacia wood, about four feet long, and smooths its edge with a flat stone; the chest is still bare wood, without gold. {ONE}. {TOOLS}. Medium view.")
P('C02a', "Close view into an open rectangular wooden chest whose inside and outside are overlaid with shining plain gold; the brown, scarred hands of a craftsman press the last gold sheet over its edge. {HANDS}: exactly two hands. {WORKBG}.")
P('C06a', "In {WORKYARD}, by the glow of a small charcoal fire: {BEZALEL}, kneels and hammers with a rounded stone hammer on one big flat slab of gold. {ONE}. {TOOLS}. Medium view.")
P('C07a', "Close view of one small cherub of hammered gold, a kneeling winged figure with bowed head, no longer than a man's forearm, on the end of a flat slab of gold; two brown hands hold it steady. {HANDS}: exactly two hands. {WORKBG}.")
P('C08a', "Seen straight from the front, close: a flat slab of gold with exactly two small kneeling cherubim of the same gold, one at the left end and one at the right end, with a wide, empty space between them. {NOPEOPLE}. Dark, plain background.")
P('C09a', "{ARK}. It stands alone on a plain linen cloth in soft daylight; the wings of the two cherubim shadow the lid, and both look down toward it. {NOPEOPLE}. Behind it only dark, empty shadow, no sky, no landscape. Medium-close view.")
P('C10a', "{TABLEU}. {WCLOTH}. {NOPEOPLE}. Medium view.", refs=['BREADTABLE'])
P('C17a', "{BEZALEL}, sits on a low stool and works with a small wooden mallet on a curved branch of {LAMPU}, which stands before him. {ONE}. {WORKBG}. Medium view.", refs=['BEZALEL', 'LAMPSTAND'])
P('C18a', "{LAMPU}. Seen exactly from the front: one straight middle stem, three curved branches on the left and three on the right, seven dark lamps in one straight row. {WCLOTH}. {NOPEOPLE}.", refs=['LAMPSTAND'])
P('C18b', "Very close view of one curved golden branch with small cups shaped like almond blossoms, with buds and petals of hammered gold. {NOPEOPLE}. Dark, empty shadow behind.")
P('C25a', "{INCENSEALTAR}. {WCLOTH}. {NOPEOPLE}. Medium view.")

# ===== D: Exodus 38
P('D01a', "On open stony ground: {BEZALEL}, and four other bearded craftsmen in leather aprons fit together the big, square, hollow box of an altar of thick acacia boards, as high as their chests, still bare wood. Exactly five men. {TOOLS}. Clear daylight. Medium-wide view.")
P('D02a', "{BRONZEALTAR}. It stands alone on the stony desert ground in hard daylight, without fire and without ashes. {NOPEOPLE}. Medium view.")
P('D08a', "Three {WOMENW}, hold out small, round, polished bronze hand mirrors to {BEZALEL}, who receives the first of them with both hands. Exactly four people. Clear daylight. Medium view.")
P('D08b', "A big, plain, round basin of polished bronze on a bronze stand, as high as a man's waist, stands on the stony ground; the pale sky is mirrored in its curved side. {NOPEOPLE}. No water in it yet. Medium view.")
P('D16a', "A long, straight row of slender posts with bronze feet and silver tops across the desert plain, and between them plain white linen curtains, higher than a man, hanging still in the sun. {NOPEOPLE}. Wide view along the row.")

# ===== E: Exodus 39
P('E08a', "Close view: on a linen cloth lies the breastpiece, one small, square, folded pouch of cloth woven with gold, blue, purple and scarlet threads, no wider than a man's hand; the thin hands of an old weaver smooth its edge. No stones on it yet. {HANDS}: exactly two hands. {NOWRITE}.")
P('E14a', "Close view, straight from above: a small, square breastpiece of cloth woven with gold, blue, purple and scarlet, set with twelve different coloured gemstones in gold settings, in four rows of three: three in the first row, three in the second, three in the third, three in the fourth. {NOPEOPLE}. {NOWRITE}. Plain linen underneath.")
P('E14b', "Close view of {OHOLIAB}, bent low over a small red gemstone in a wooden clamp, a fine bronze point in his fingers, his eyes narrowed with care. {ONE}. {WORKBG}. {NOWRITE}. {TOOLS}.")
P('E22a', "Two {WOMENW}, hold up between them by the shoulders one long, plain robe of pure deep-blue wool, all of one colour, with a round collar, empty, with nobody in it. {TWO}. {WORKBG}. Medium view.")
P('E24a', "Close view of the hem of a deep-blue robe spread on linen: along it hang small round pomegranates of blue, purple and scarlet yarn; a woman's brown hands sew on one more. {HANDS}: exactly two hands. {NOWRITE}.")
P('E25a', "Close view of the hem of a deep-blue robe: small golden bells and small yarn pomegranates of blue, purple and scarlet hang side by side in turn, first a bell, then a pomegranate, then a bell, then a pomegranate. {NOPEOPLE}.")
P('E26a', "Late light in the workplace: the blue robe with bells and pomegranates along its hem hangs finished from a simple wooden pole, beside it a folded white linen tunic. {NOPEOPLE}. {WORKBG}.", 'I')
P('E30a', "Close view: a thin, narrow, plain plate of pure gold lies on a folded turban of white linen, a blue cord threaded through its ends; the light falls so brightly on the gold that nothing on it can be read. {NOPEOPLE}. {NOWRITE}.")
P('E30b', "Close view of {BEZALEL}, holding a small engraving point, looking down in reverence at the finished work outside the picture, his lips closed. {ONE}. {WORKBG}. {NOHALO}.", 'I')
P('E32a', "Seen from above: laid out in order on spread linen cloths on the desert ground lie gold-covered boards, rolled curtains, dyed skins, posts and silver bases; craftsmen in leather aprons and women in head scarves stand round them, resting. Evening light. Very wide view.")
P('E42a', "In {WORKYARD}: a long row of bearded craftsmen and {WOMENW}, stand waiting beside their finished work with quiet, tired, hopeful faces, their hands empty at their sides. Medium-wide view.")
P('E43a', "{MOSES}, walks slowly past gold-covered boards and folded curtains and looks at each with great care, his hand just above a board; {BEZALEL}, and {OHOLIAB}, follow two paces behind. {THREE}. {NOHALO}. Medium-wide view.")
P('E43b', "{MOSES}, seen from the side on the left, lifts both open hands in blessing over a crowd of craftsmen and women who stand before him on the right with bowed heads. {NOHALO}. No light from above, no rays. Evening. Wide view.")

# ===== F: Exodus 40
P('F17a', "First light of day over a wide, empty stretch of level gravel in the middle of {HCAMP}, below {SINAI}; in the middle of the empty ground wait only stacks of boards and rolled cloths. Very wide view.")
P('F18a', "Many bearded Israelite men, under the eyes of {MOSES}, who stands on the right, raise a tall gold-covered board upright into silver bases on the ground; a few boards already stand in a row. {NOHALO}. Clear morning light. Wide view.")
P('F18b', "Close view: the strong brown hands of two men push a long gold-covered bar through a row of gold rings on upright golden boards. {HANDS}: exactly four hands. Bright daylight.")
P('F19a', "Men on both sides pull with ropes a huge, dark covering of goat hair and leather up and over a long, rectangular frame of golden boards, already half covered. {MOSES}, stands in front, small, and directs them. {NOHALO}. Wide view.")
P('F20a', "Close view of {HANDSM}, laying two small, flat, square-cornered slabs of plain grey stone into an open golden chest. {HANDS}: exactly two hands. {NOWRITE}: the stone is worn smooth. Dark, empty background.")
P('F20b', "{MOSES}, alone, lowers a flat golden lid with two small kneeling cherubim, facing each other, onto a golden chest; his face is full of awe. {ONE}. {NOHALO}. Dark, plain background. Medium view.")
P('F21a', "Seen from behind, in {HOLY}: four bearded Israelite men in cream tunics carry {ARK}, by its two long poles on their shoulders away from us toward a dark space at the far end. {FOUR}. {NOHALO}. Medium-wide view.")
P('F21b', "In {HOLY}: {MOSES}, seen from behind, draws {VEIL}, closed with both hands; behind it, through the last narrow gap, there is only darkness. {ONE}. {NOHALO}. Medium-wide view.")
P('F22a', "In {HOLY}: {TABLEU}, stands against the golden wall on the right side; {MOSES}, stands beside it. {ONE}. {NOHALO}. At the far end hangs {VEIL}. Medium-wide view.", refs=['MOSES', 'BREADTABLE'])
P('F23a', "Close view of twelve flat, round loaves of bread in two equal stacks, six in each, on the golden top of a small table with a raised rim; {HANDSM}, lay the last loaf on the right stack. {HANDS}. Soft golden light.", 'I')
P('F24a', "In {HOLY}: on the left side, against the golden wall, stands {LAMPU}; {MOSES}, bends to it with a small flame on a clay lamp in his hand. {ONE}. {NOHALO}. Dim light. Medium view.", refs=['MOSES', 'LAMPSTAND'])
P('F25a', "In deep shadow {LAMPSTAND}, seen exactly from the front, all seven lamps lit, each with one small, steady flame; warm light on golden boards behind. {NOPEOPLE}. Exactly seven flames.")
P('F26a', "In {HOLY}: {INCENSEALTAR}, stands alone in the middle, close in front of {VEIL}. {NOPEOPLE}. Warm, dim light. Medium view.")
P('F27a', "{MOSES}, stands before {INCENSEALTAR}, his head bowed; one thin, straight thread of pale smoke rises from its top. {ONE}. {NOHALO}. {VEIL}, dim behind. Medium view.")
P('F29a', "In the open courtyard: {BRONZEALTAR}, with a clear, strong fire burning on its top; {MOSES}, stands before it, seen from behind, his hands open. {ONE}. {NOHALO}. No animals, no blood, no carcass. Behind it, farther off, the front of a long tent with a curtain of blue, purple and scarlet. Wide view.")
P('F30a', "A big, plain, round bronze basin on a bronze stand, full of clear, still water in which the sky is mirrored; behind it, out of focus, the front curtain of a tent in blue, purple and scarlet. {NOPEOPLE}. Medium-close view.")
P('F31a', "{MOSES}, and {AARON}, stand on the two sides of a big round bronze basin and wash their hands in it; behind Aaron wait four bearded men, his sons, in wine-red, ochre, brown and grey-green robes. Exactly six men. {NOHALO}. Clear daylight. Medium view.")
P('F33a', "Seen from above, in clear daylight: {TABERNACLE}. In the courtyard before the tent stand one bronze altar and one bronze basin. All round, at a distance, lies {HCAMP}. Very wide view.")
P('F33b', "{MOSES}, stands alone in the evening light outside the white linen fence and looks at the finished work, his arms hanging, his face at rest. {ONE}. {NOHALO}. Medium view.", 'I')
P('F34a', "{CLOUD}, comes down upon {TABERNACLE}, and wraps the tent; only the white fence of the courtyard and the lower edge of the tent are still seen. {FORMLESS}. {NOPEOPLE}. Wide view.")
P('F34b', "In {HOLY}, seen from the entrance: the whole space is filled from wall to wall with dense, bright cloud and golden-white light, so that nothing but the nearest golden boards can be seen. {FORMLESS}. {NOPEOPLE}.")
P('F35a', "{MOSES}, seen from behind, stands before the entrance of the tent, whose curtain shines with golden-white light from within, while dense cloud pours round it; he has stopped, one arm before his face, and cannot go on. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('F35b', "Hundreds of {HEBREWS}, seen from behind, stand and kneel far off before the white fence of a courtyard over which {CLOUD}, lies, full of light. {FORMLESS}. Wide view.", 'I')
P('F36a', "In bright morning light a tall cloud has risen high into the sky and stands ahead over the desert; below, a long column of {HEBREWS}, seen from behind, with donkeys and flocks and covered loads, sets out after it, away from us. {FORMLESS}. Very wide view.")
P('F37a', "The camp of Israel lies quiet under a noon sky, a mother with a child and an old man sit before a low tent and look toward {CLOUD}, which rests unmoving over a long, dark tent behind a white fence far off. Exactly three people near us. Medium-wide view.", 'I')
P('F38a', "By day: {TABERNACLE}, seen from far off in the middle of a wide camp, and over it, upright and still, one white pillar of cloud against the clear sky. {FORMLESS}. Very wide view.")
P('F38b', "By night: {TABERNACLE}, seen from far off in the middle of a wide camp of low tents under a dark sky with small stars, and over it one tall, upright cloud that glows from within with golden fire and lights the white fence and the nearest tents. {FORMLESS}. Not a tornado, not a volcano. Very wide view.")
P('F38c', "Close view of an Israelite family at night, a father, a mother and two children, in front of their low tent, looking up, their faces lit softly from the right by a golden glow outside the picture. {FOUR}. Quiet, trusting, lips closed. {NOHALO}.", 'I')

NOTES = [
 f"Text: selected whole verses of Exodus 35-40 ({W} words), one beat per verse, cut from the BSB by program. Spoken: 35:4-9, 20-22, 25-26, 30-31; 36:3-8, 14, 19, 34-35; 37:1-2, 6-10, 17-18, 25; 38:1-2, 8, 16; 39:8, 14, 22, 24-26, 30, 32, 42-43; 40:17-27, 29-31, 33-38. Left out: the Sabbath law (35:1-3, told at 20:8-11), the list of things to be made (35:10-19), the repeated gifts (35:23-24, 27-29), 35:32-36:2, the measures, loops, clasps, frames, rings and poles, the utensils, the inventory (38:21-31), the details of ephod, chains and tunics, 39:33-41, the LORD's instructions in 40:1-16 (carried out in 40:17-33) and 40:28, 32.",
 "Moses' speech in 35:4-19 is cut after verse 9 and his speech in 35:30-36:1 after 35:31; no sentence is changed.",
 "Speakers: N narrator, MO Moses, CR the craftsmen (36:5), PC the proclamation (36:6).",
 "Still ids: A = chapter 35, B = 36, C = 37, D = 38, E = 39, F = 40, then verse and letter. Tags: T from the text, I inferred. PAINTINGS unit: no clips.",
 "Bezalel, Oholiab, the lampstand, the table, both altars and the tent with its court are the sheets of s03e04a; the ark is REF-ARK of s05e01b.",
 "The look of the things follows the measures of the text (a cubit taken as about 45 cm). The cherubim are small kneeling winged figures (their posture is I). 'Fine leather' is painted as dark-brown leather; what animal it came from is not decided. The engraved words of 39:30 and the names of 39:14 are spoken or left unread, never painted. The priests' clothes are shown empty: Aaron puts them on in Leviticus 8.",
 "40:20 'the Testimony' is painted as the two stone tablets (I, from 31:18). 40:23 the twelve loaves follow Leviticus 24:5-6 (I). 40:29 the burnt offering is fire on the altar, no animal is shown. God is cloud, fire and formless light only.",
]
STYLE = "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. The Wilderness of Sinai in the time of Moses, more than three thousand years ago: where people are described they are Israelites of that time, fully dressed in simple garments of linen or wool; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No captions, no letters, no hieroglyphs, no borders, no watermark, no modern objects."
finish(ID, "The Glory Filled the Tabernacle", "Exodus 35-40", C, B, VO, NOTES, ["Every spoken word is Scripture: from Exodus 35 to 40.", "Verses are selected; the lists and measures are shortened.", "The imagery is artistic interpretation."], STYLE, takes=2)
