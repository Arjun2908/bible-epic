#!/usr/bin/env python3
"""Builds episodes/s03e04a/episode.json (Exodus 25-31, the pattern of the tabernacle). Run from the repo root. Paintings unit: no clips of its own."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e04a'; e3 = L('s03e03e'); c3 = L('s03e03c'); k = L('s05e01b')
C = {'MOSES': e3['characters']['MOSES'], 'AARON': e3['characters']['AARON'], 'ARK': k['characters']['ARK']}
def OBJ(key, name, ref, desc): C[key] = {"name": name, "ref": f"refs/{ref}.jpg", "desc": desc}
OBJ('TABT', 'the tabernacle in its court', 'REF-TABERNACLE', "the tabernacle in its court, seen from the front and from above: a long, rectangular court, twice as long as it is wide, fenced all round by one straight wall of plain white linen hangings a little higher than a man on evenly spaced slender bronze-footed posts with silver tops, and in the middle of the front wall one wide gate curtain woven in blue, purple and scarlet; far back inside the court stands one long, box-shaped, flat-roofed tent with straight sides, twice as high as the court wall, wholly covered with plain brown leather hides, its front closed by one curtain of blue, purple and scarlet; in the open court before the tent stand first a square bronze altar and behind it a small round bronze basin")
OBJ('LAMP', 'the golden lampstand', 'REF-LAMPSTAND', "the golden lampstand, about as tall as a boy, all of one piece of hammered pure gold: one upright central shaft on a broad foot, and six curved branches, three on the left side and three on the right side, rising in pairs from the shaft to one level; small almond blossoms with buds and petals are worked into the shaft and the branches; on the top of the shaft and of each branch sits one small open oil lamp with one small flame, exactly seven lamps in one straight row")
OBJ('TABLEB', 'the golden table', 'REF-TABLE-BREAD', "the golden table, a small, low, rectangular table of wood covered all over with plain gold, with four straight legs, a narrow gold rim round its top, a gold ring at each leg and two gold-covered carrying poles through the rings; on it lie twelve flat, round loaves of bread in two neat stacks of six, beside a golden pitcher and a golden bowl")
OBJ('INC', 'the golden altar of incense', 'REF-ALTAR-INCENSE', "the golden altar of incense, a slender, upright, square pillar-like altar exactly twice as high as it is wide, waist high, covered all over with plain gold, with one short, upright horn at each of its four top corners, a gold moulding round the top, a gold ring on each side and two gold-covered carrying poles")
OBJ('BRA', 'the bronze altar', 'REF-ALTAR-BRONZE', "the bronze altar, a large, low, square, box-shaped altar covered with plain dull bronze, chest high and wider than a man is tall, with one short, upright horn at each of its four top corners, a ledge halfway up its sides with a grate of bronze mesh under it, bronze rings and two bronze-covered carrying poles")
OBJ('BREAST', 'the breastpiece of judgment', 'REF-BREASTPIECE', "the square breastpiece with exactly twelve different gemstones set in gold in four rows of three, one row above the other")
FACE = C['AARON']['desc'].split(', wearing')[0]
C['AARON_P'] = {"name": "Aaron the high priest", "ref": "refs/REF-AARON-PRIEST.jpg", "voice": "bm_lewis", "desc": FACE + ", in the holy garments of the high priest: an ankle-length tunic of white linen whose long, wide sleeves cover both arms down to the wrists; over it a plain sleeveless robe entirely of blue cloth that reaches below his knees, and only at the lower hem of this blue robe hangs a row of small woven pomegranates and small golden bells in turn; over that an ephod, a short, sleeveless, closed, apron-like garment from the shoulders to the upper thighs, woven of gold, blue, purple, scarlet and white threads, with a straight plain lower edge without bells, held by a woven waistband of the same work, with one dark onyx stone set in gold on each shoulder; on his chest one square breastpiece with exactly twelve different gemstones in four rows of three, hung on two golden chains; on his head a wound turban of white linen with one narrow plate of plain gold tied to its front by a blue cord; barefoot"}
C['BEZALEL'] = {"name": "Bezalel", "ref": "refs/REF-BEZALEL.jpg", "desc": "Bezalel, an Israelite master craftsman of about forty-five, broad-shouldered, with deep olive-brown, sun-darkened skin, a wide, thoughtful Near Eastern face with a broad nose, dark-brown eyes and laughter lines, thick, wavy, black-brown hair held by a narrow leather band round his forehead and a full, short, black beard with a first grey streak at the chin, wearing a knee-length tunic of dark-green wool with the sleeves pushed up, a scorched leather apron and leather sandals"}
C['OHOLIAB'] = {"name": "Oholiab", "ref": "refs/REF-OHOLIAB.jpg", "desc": "Oholiab, an Israelite craftsman of about thirty-five, slight and quick, with olive-brown skin, a narrow, lively face with a long nose, bright dark eyes and prominent ears, close-cropped curly black hair and a thin black beard along his jaw, wearing a knee-length tunic of ochre-yellow wool with a wide dark-blue woven belt and leather sandals"}
B = {n: e3['blocks'][n] for n in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'HEBREWS', 'IMAGINED', 'FORMLESS', 'SUMMIT', 'GLOW', 'NOPEOPLE', 'NOWRITE', 'CAMPBG', 'TABLETS', 'CLOUDBG', 'NOBLOOD', 'CLOUDMT']}
B.update({n: c3['blocks'][n] for n in ['SHEETBG', 'HCAMP', 'WILDER']})
B.update({
 "DREAM": "Painted as a vision of something not yet made, in soft, pale golden light, with the edges of the picture fading into luminous grey cloud",
 "HOLY": "inside the front room of the tabernacle: a long, dim, closed golden room; its two side walls are smooth, solid, unbroken walls of tall gold-covered boards standing edge to edge without any gap, on a low row of silver bases; above lies a flat, low ceiling of cloth in plain broad stripes of blue, purple, scarlet and white; no columns, no free-standing posts at the sides, no windows, no doors, no arches, no figures on the ceiling",
 "VEIL": "one great curtain from wall to wall, from ceiling to floor, woven of blue, purple and scarlet yarn and fine white linen, with a few tall, stylised winged cherubim in long robes, grave adult figures woven flat into the cloth in dark-blue and gold thread like an ancient eastern textile, no children, no babies, no bare bodies",
 "MOSTHOLY": "the innermost room of the tabernacle, a perfectly square, dark, quiet, golden chamber with walls of gold-covered frames, behind it a woven curtain of blue, purple and scarlet; no lamp, no window, no other furniture",
 "SONS": "the four sons of Aaron, grown Israelite men between twenty-five and forty with dark hair and full dark beards, in plain ankle-length tunics of white linen with woven sashes and plain white linen headbands, barefoot",
 "SMITHBG": "Behind there are only the shade of a plain goat-hair awning and a small charcoal fire, out of focus: no walls, no buildings",
 "CRAFT": "Israelite craftsmen, men with warm olive-brown skin and dark beards in knee-length wool tunics of brown, grey and cream",
 "CRAFTW": "Israelite women with warm olive-brown skin in ankle-length long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves",
 "YARN": "skeins of deep blue, purple and scarlet wool yarn and white linen thread",
 "MARKS": "covered with tiny, shallow engraved marks far too small to read",
 "COURTBG": "Behind there is only the plain white linen wall of the court under a clear sky",
})
VO = {'G': e3['voices']['G']}
V = {25: [1, 2, 8, 9, 10, 11, 16, 17, 18, 20, 22, 23, 30, 31, 32, 37, 40], 26: [1, 14, 30, 31, 33], 27: [1, 2, 9, 16, 21], 28: [1, 2, 12, 15, 21, 29, 31, 33, 34, 36], 29: [4, 7, 42, 43, 44, 45, 46], 30: [1, 7, 8, 18, 19, 30], 31: [1, 2, 3, 6, 12, 13, 17, 18]}
NARR = {(25, 1), (31, 1), (31, 12), (31, 18)}
rows = [('EXO', c, v, v) for c, vs in V.items() for v in vs]
beats(rows, {('EXO', c, v): 'G' for c, vs in V.items() for v in vs})
for b in author._beats:      # every verse here is either wholly narration or wholly the LORD speaking; the opening quotation marks of 25:2 and later stand in verses that may be left out
    who = 'N' if (b['ref']['ch'], b['ref']['v'][0]) in NARR else 'G'
    for s in b['segs']: s['sp'] = who
_reuse = []
def R(ch, v, unit, still, tag='T'):
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['id'].startswith(f"R{ch}{v:02d}")); _reuse.append({"id": f"R{ch}{v:02d}{'abc'[n]}", "v": f"{ch}:{v}", "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='I'): S(i, prompt, '', tag)
OS = "Reference picture of an object, {%s}. The one object only, %s, plain warm-grey background. No people, no hands. {NOWRITE}. {SHEETBG}."
REF('REF-TABERNACLE', "Reference picture of a place, {TABT}. The whole court with its four straight sides is in the picture, on a flat, stony desert plain of pale gravel under a clear sky. Exactly one tent. No people, no animals, no other tents, no mountains near. {NOWRITE}.")
REF('REF-LAMPSTAND', OS % ('LAMP', 'shown once, straight from the front') + " Count: three branches on the left, the shaft in the middle, three branches on the right, seven small flames in all.")
REF('REF-TABLE-BREAD', OS % ('TABLEB', 'shown once, from the front and a little from the side'))
REF('REF-ALTAR-INCENSE', OS % ('INC', 'shown once, from the front and a little from the side') + " A little fragrant white smoke rises from a small heap of glowing coals on its top.")
REF('REF-ALTAR-BRONZE', OS % ('BRA', 'shown once, from the front and a little from the side') + " No fire on it.")
SH = "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-AARON-PRIEST', SH % 'AARON_P' + " The gold plate is plain, with no letters that can be read. The breastpiece on his chest is exactly the one in the second reference picture: four rows of three stones, twelve stones, wholly in the picture both times; the portrait shows him down to the waist.", refs=['AARON', 'BREAST'])
REF('REF-BEZALEL', SH % 'BEZALEL'); REF('REF-OHOLIAB', SH % 'OHOLIAB')

# ===== 25: the offering, the ark, the table, the lampstand
R(25, 1, 's03e03c', 'B18a'); R(25, 1, 's03e03c', 'B18c')
P('A02a', "In the camp a line of {HEBREWS}, men and women, old and young, walks toward us, each carrying something in the hands: a gold bracelet, a roll of blue cloth, a jar of oil, a bundle of ram skins dyed red. Glad, willing faces, lips closed. {CAMPBG}. {DREAM}. Medium-wide view.")
P('A02b', "Close view of an old Israelite woman's wrinkled hands holding out a pair of plain gold earrings on her open palms, with sleeves of dull red wool. {HANDS}. {CAMPBG}.")
P('A02c', "Laid out on a plain brown cloth: rough gold and silver rings, lumps of bronze, {YARN}, folded white linen, dark goat hair, ram skins dyed red, planks of orange-brown acacia wood, a clay jar of olive oil, small heaps of spices and a handful of uncut gemstones. {NOPEOPLE}. {NOWRITE}. View from above.", 'T')
P('A08a', "{TABT}. It stands in the middle of {HCAMP}, with a wide empty space all round it. {DREAM}. Very wide view from above.")
P('A09a', "{SUMMIT}: {MOSES}, stands on the left, seen from the side, and gazes with wonder at a pale, luminous vision that hangs in the cloud before him: {TABT}, small and far. {ONE}. {NOHALO}. Wide view.")
P('A10a', "{BEZALEL}, kneels and joins two smooth planks of orange-brown acacia wood into a long, open chest, about as long as a man's leg and arm together, with a bronze chisel and a wooden mallet. {ONE}. {SMITHBG}. {DREAM}. Medium view.")
P('A10b', "Close view: a craftsman's brown hands lay a measuring cord marked with knots along the edge of a plain wooden chest of acacia wood. {HANDS}. {NOWRITE}. {SMITHBG}.")
P('A11a', "Close view: a craftsman's hands press a thin, shining sheet of pure gold over the corner of a wooden chest, half of the wood already covered. {HANDS}. {SMITHBG}. Warm light on the gold.")
P('A16a', "Close view: two old, sinewy hands coming from long sleeves of undyed tan wool lower {TABLETS} into an open chest that is covered with shining gold on the outside as well as on the inside, with no bare wood anywhere. {HANDS}: exactly two hands. No lid is seen. Dim golden light.", 'T')
P('A17a', "Two {CRAFT}, carry one flat, heavy slab of pure gold, as long as a chest and as thick as a hand, between them on their arms, straining. {TWO}. {SMITHBG}. {DREAM}. Medium view.")
P('A18a', "Close view: a craftsman's hand with a small bronze hammer works the feathers of a golden wing; beside it the bowed head of a cherub of hammered gold. {HANDS}. {SMITHBG}.")
P('A18b', "{ARK}. {NOPEOPLE}. {DREAM}. It stands alone, seen from the front, filling the picture. Low, near view.", 'T')
P('A20a', "Very close view of {ARK}, only its lid: the two golden cherubim facing each other with bowed heads, the tips of their upward-spread wings nearly touching above the lid. {NOPEOPLE}. Deep brown shadow behind.", 'T')
P('A22a', "{MOSTHOLY}. In its middle {ARK}. In the empty space above the lid, between the two cherubim, hangs {GLOW}. {FORMLESS}. {NOPEOPLE}. Wide view, still and awesome.", 'T')
P('A22b', "{SUMMIT}: close portrait of {MOSES}, listening, his eyes wide with awe, soft golden light from the right on his face. {ONE}. {CLOUDBG}. {NOHALO}.")
P('A23a', "{OHOLIAB}, sits on his heels and rubs the leg of a small, low wooden table smooth with a piece of stone, long curls of wood on the ground round him. {ONE}. {SMITHBG}. {DREAM}. Medium view.")
P('A30a', "{TABLEB}. {NOPEOPLE}. {HOLY}. Medium view, the warm light of lamps from the left.", 'T')
P('A31a', "{BEZALEL}, sweating by the fire, beats a thick bar of glowing yellow gold on a flat stone with a bronze hammer; a few red sparks. {ONE}. {SMITHBG}. {DREAM}. Medium view.")
P('A31b', "Very close view: a golden branch with small almond blossoms, buds and petals of hammered gold, and beside it, out of focus, a real twig of white-pink almond blossom that serves as the pattern. {NOPEOPLE}.")
P('A32a', "{LAMP}. {NOPEOPLE}. Straight from the front, whole, against deep brown darkness. Count: three branches on the left, the shaft in the middle, three branches on the right, seven small flames in all.", 'T')
P('A37a', "{HOLY}. On the left side stands {LAMP}, burning; its light falls across the floor to the right on {TABLEB}. {NOPEOPLE}. Wide view.", 'T')
P('A40a', "{SUMMIT}: {MOSES}, seen from behind, stands with lifted open hands before a wide, pale vision in the cloud in which a golden chest, a golden table and a golden lampstand shine faintly side by side. {ONE}. {NOHALO}. {FORMLESS}. Wide view.")

# ===== 26: the tent
P('B01a', "Under a goat-hair awning five {CRAFTW}, sit side by side at a wide, low wooden loom and weave one long curtain of white linen with blue, purple and scarlet; a winged cherub is half finished in the cloth. Exactly five women. {DREAM}. Medium-wide view.")
P('B01b', "Close view: a woman's brown fingers draw a scarlet thread through a white linen cloth on which the wing of a cherub in blue and purple yarn is being worked. {HANDS}. {YARN} beside her.")
P('B14a', "Eight {CRAFT}, pull a huge covering of ram skins dyed red with ropes over the flat top of a long, box-shaped tent of dark goat hair on a stony plain. {DREAM}. Wide view.")
P('B14b', "Two {CRAFT}, sew brown leather hides together with bone needles, a great fold of the leather over their knees. {TWO}. {SMITHBG}. Medium view.")
P('B30a', "{CRAFT}, about ten of them, raise one tall, gold-covered wooden frame beside a long row of others already standing upright in silver bases on the desert ground, open to the sky. {DREAM}. Wide view.")
P('B31a', "{VEIL}. It fills the whole picture, gently lit from the left by lamplight. {NOPEOPLE}. {NOWRITE}. Straight view.", 'T')
P('B33a', "{HOLY}. At its far end hangs {VEIL}, on four gold-covered posts. In front of the curtain stands {INC}. {NOPEOPLE}. Wide view down the length of the room.", 'T')
P('B33b', "{MOSTHOLY}. {ARK}, stands alone in deep shadow; one thin line of lamplight falls past the edge of the curtain and touches its gold. {NOPEOPLE}. Medium-wide view.", 'T')

# ===== 27: the altar and the court
P('C01a', "{BEZALEL}, and {OHOLIAB}, fit the last board of a large, square, hollow wooden box, chest high, and look along its edge. {TWO}. {SMITHBG}. {DREAM}. Medium view.")
P('C02a', "{BRA}. {NOPEOPLE}. {COURTBG}. {DREAM}. Seen from a little above, whole.", 'T')
P('C09a', "Along a straight line on the stony plain {CRAFTW}, and {CRAFT}, hang long, plain white linen curtains, higher than a man, on slender posts with bronze feet and silver tops; the row runs far into the distance. {DREAM}. Wide view.")
P('C16a', "The gate of the court from outside: one wide curtain woven in blue, purple and scarlet on four posts, between plain white linen walls to the left and to the right; a man, a woman and a child of Israel stand small before it, seen from behind. {THREE}. {DREAM}. Wide view.")
P('C21a', "{HOLY}. {AARON_P}, stands before {LAMP}, and pours oil from a small golden jug into one of the lamps. {ONE}. {NOHALO}. Medium view.")
P('C21b', "Night: {TABT}. A faint warm light shines through the front curtain of the tent; all round only dark plain and countless stars. {EMPTY}. Wide view.")

# ===== 28: the garments
P('D01a', "Before the camp in daylight {MOSES}, holds {AARON}, by the shoulder and leads him forward; behind them come four grown men with dark beards in plain cream and brown wool tunics, his sons. Exactly six men. {CAMPBG}. {DREAM}. Medium-wide view.")
P('D02a', "Three {CRAFTW}, spread out one long, plain robe of deep blue cloth between them and look at it with delight, lips closed. {THREE}. {SMITHBG}. {DREAM}. Medium view.")
P('D02b', "{AARON_P}, stands upright and solemn, facing us, his hands open at his sides, in his full holy garments. {ONE}. {COURTBG}. {NOHALO}. Full length.", 'T')
P('D12a', "Very close view: a gem cutter's fingers hold one dark onyx stone, set in fine twisted gold wire and {MARKS}, and a thin bronze graver. {HANDS}. {SMITHBG}.")
P('D12b', "Close view from behind and the side of {AARON_P}: on each of his shoulders one dark onyx stone in gold sits on the woven ephod. {ONE}. {COURTBG}. Head and shoulders.", 'T')
P('D15a', "Close view: a woman's hands weave a small, square, folded cloth of gold thread with blue, purple, scarlet and white; a coil of thin gold thread lies beside it. {HANDS}. {SMITHBG}.")
P('D21a', "Very close view of one square, woven breastpiece with exactly twelve different gemstones set in gold in four rows of three: in the top row red, yellow and green, in the second blue-green, blue and clear white, in the third orange, banded and violet, in the lowest sea-green, black and dark red. Three stones in each row, four rows. {NOPEOPLE}. {NOWRITE}.", 'T')
P('D29a', "Close view of {AARON_P}, his eyes closed in prayer, one hand laid under the breastpiece over his heart. {ONE}. {NOHALO}. Dim golden light of lamps.")
P('D29b', "Seen from behind, {AARON_P}, walks alone toward the high curtain of blue, purple and scarlet at the end of {HOLY}. {ONE}. {NOHALO}. Wide view.")
P('D31a', "{OHOLIAB}, holds up a plain robe of deep blue cloth before him with both arms and examines its woven collar. {ONE}. {SMITHBG}. {DREAM}. Medium view.")
P('D33a', "Very close view of the hem of a blue robe: small, round, woven pomegranates of blue, purple and scarlet yarn hang in turn with small golden bells, above the white linen of a tunic. No feet, no face.", 'T')
P('D34a', "Low, near view of the bare feet and the hem of a man walking over sandy ground, a robe of plain blue cloth reaches halfway down his shins, and along its lower edge hangs one straight, even row of small golden bells and small woven pomegranates in turn; below it a plain white linen hem without any ornament. No face. {COURTBG}.")
P('D36a', "Very close view: one narrow plate of pure gold, {MARKS}, tied with a blue cord across the front of the white linen turban of {AARON_P}, above his white brows; only his forehead, his eyes and the turban are in the picture. {ONE}. Dark behind.", 'T')

# ===== 29: consecration; I will dwell among them
P('E04a', "In front of one wide, straight, hanging curtain of blue, purple and scarlet, that fills the whole background from side to side, {MOSES}, pours clear water from a plain clay jar over the open hands of {AARON}. {TWO}. {NOHALO}. {DREAM}. Medium view.")
P('E04b', "{SONS}, stand side by side in one row, solemn, water drops on their beards. Exactly four men. {COURTBG}. {DREAM}. Medium view.")
P('E07a', "{MOSES}, lifts a small horn and pours golden oil on the bare white hair of {AARON_P}, who kneels before him with bowed head, his turban laid aside. {TWO}. {COURTBG}. {NOHALO}. Medium view.")
P('E42a', "Morning in the court: {BRA}, on which a clear, steady fire burns, a thin column of smoke rising straight up; far behind it, small and out of focus, the straight, box-shaped, closed tent of brown leather with its flat front curtain of blue, purple and scarlet, and on both sides the white linen wall of the court. No other tent, no open flaps, no ropes, no tools, no pots. {NOPEOPLE}. {NOBLOOD}. Wide view.", 'T')
P('E43a', "A great crowd of {HEBREWS}, seen from behind, stands with lifted open hands before the white linen wall of the court, above which {GLOW}, fills the sky over the tent. {FORMLESS}. {DREAM}. Very wide view.")
P('E44a', "{AARON_P}, stands in the middle before {BRA}, two of his grown sons in white linen on each side of him, all with bowed heads. Exactly five men. {NOHALO}. {DREAM}. Medium-wide view.")
P('E45a', "Evening over {HCAMP}: in its very middle {TABT}, over which one tall, soft, white cloud stands, faintly golden from inside. {FORMLESS}. Families sit before their shelters, small and at peace. Very wide view from above.", 'T')
P('E45b', "An Israelite father with a dark beard in a brown tunic lifts his small daughter on his arm and shows her something far off, warm light on their faces; the mother in a grey-blue dress leans on his shoulder. {THREE}. {CAMPBG}. Medium view.")
R(29, 46, 's03e02b', 'M29a')
P('E46a', "Close view of an old Israelite man with a scarred shoulder and a white beard, once a slave, looking toward a soft light, his eyes wet, at peace. {ONE}. {CAMPBG}. {NOHALO}.")

# ===== 30: incense, basin, oil
P('F01a', "{INC}. {NOPEOPLE}. Behind it only {VEIL}. A thin, straight thread of white smoke. Medium view.", 'T')
P('F07a', "Early light: {AARON_P}, strews fragrant grains from his open hand on the glowing coals of {INC}. {ONE}. {HOLY}. {NOHALO}. Medium view.")
P('F08a', "Evening: soft white smoke drifts slowly up along {VEIL}, lit from the left by seven small lamp flames out of the picture. {NOPEOPLE}. Close, quiet view.")
P('F18a', "A round basin of plain polished bronze on a bronze stand, waist high, filled to the brim with still, clear water that mirrors the sky. Behind it on the left a square bronze altar, on the right the curtain of the tent, out of focus. {NOPEOPLE}. {COURTBG}. Medium view.", 'T')
P('F19a', "Close view: an old man's hands with wet sleeves of white linen are held into clear water in a bronze basin, rings spreading on the water. {HANDS}: exactly two hands.")
P('F30a', "Close view: thick, golden, fragrant oil runs from a small horn; round it on a cloth lie sticks of cinnamon, pale resin tears of myrrh and dried cane. An old man's hand holds the horn. {HANDS}.")
P('F30b', "{MOSES}, stands on the left and lays his hand on the bowed head of the first of four kneeling men; to the right of him these four, {SONS}, kneel in one single row from left to right, one, two, three, four, and no more. Nobody kneels on the other side of Moses. Exactly five men in all. {COURTBG}. {NOHALO}. {DREAM}. Medium view.")

# ===== 31: Bezalel, the Sabbath, the tablets
R(31, 1, 's03e03c', 'A13a')
P('H02a', "Close portrait of {BEZALEL}, looking up from his work as if someone had called him by name, his face struck and glad, lips closed. {ONE}. {SMITHBG}. {NOHALO}.")
P('H03a', "{BEZALEL}, bends over a flat stone and draws the shape of a wing with a piece of charcoal; round him lie bronze tools, gold wire, cut gems and pieces of carved wood. {ONE}. {SMITHBG}. {NOWRITE}. Medium view from above.")
P('H06a', "{BEZALEL}, on the left and {OHOLIAB}, on the right hold one end each of a woven curtain of blue, purple and scarlet and look at one another as friends. {TWO}. {SMITHBG}. {DREAM}. Medium view.")
P('H06b', "Under long goat-hair awnings about thirty {CRAFT}, and {CRAFTW}, work side by side, carving, hammering, weaving and sewing, in warm morning light. {NOWRITE}. {DREAM}. Wide view.")
R(31, 12, 's03e03d', 'A07a')
P('H13a', "Evening before the Sabbath: tools of bronze and wood lie neatly side by side on a folded cloth beside an unfinished wooden frame, the last sunlight on them. {NOPEOPLE}. Low, quiet view.")
P('H13b', "An Israelite family of three generations rests before its cloth shelter, the grandfather with a child on his knee, the mother with folded hands, no one at work, a small donkey lying beside them. Exactly five people. {CAMPBG}. Medium view.")
R(31, 17, 's01e01a', 'E8'); R(31, 17, 's01e01a', 'I9')
P('H17a', "{EMPTY}. A wide, still, green land with a calm river and resting herds in soft morning light, not a breath of wind. Very wide view.", 'T')
P('H18a', "{SUMMIT}: exactly {TABLETS}, stand side by side upright against the rock, {GLOW} falling on them from the right. {FORMLESS}. {NOPEOPLE}. No hand and no tool. Medium view.", 'T')
P('H18b', "{SUMMIT}: {MOSES}, on both knees, receives {TABLETS} on his outstretched forearms, his head bowed over them. {ONE}. {GLOW}. {FORMLESS}. {NOHALO}. Medium view.", 'T')
R(31, 18, 's03e03e', 'A28d', 'I')

def gaps(c, n):      # the verses left out, as ranges
    o = [v for v in range(1, n + 1) if v not in V[c]]; r = []
    for v in o:
        if r and r[-1][1] == v - 1: r[-1][1] = v
        else: r.append([v, v])
    return ', '.join(str(a) if a == b else f'{a}-{b}' for a, b in r)
left = {c: gaps(c, n) for c, n in {25: 40, 26: 37, 27: 21, 28: 43, 29: 46, 30: 38, 31: 18}.items()}
NOTES = ["Text: Exodus 25-31, condensed to whole verses, one beat per verse, cut from the BSB by program. Left out: " + '; '.join(f'chapter {c}: {v}' for c, v in left.items()) + ". Left out are mostly measures, fittings and repeated lists, the sacrifices of the ordination and the daily lambs (29:10-41), the census money, the formulas of oil and incense, and the penalties of 31:14-15. Speakers: N narrator, G the LORD (every verse but 25:1, 31:1, 31:12 and 31:18 is spoken by Him).",
 "The chapters are commands on the mountain, nothing is built yet (the building is Exodus 35-40, unit s03e04b). So the pictures are of two kinds: Moses in the cloud, and what he is shown, painted as a vision (block DREAM). The craftsmen at work in them are part of the vision (I).",
 "God is never pictured: formless light in the cloud and above the mercy seat. 25:22 the place of meeting is empty space between the cherubim.",
 "New object sheets for this unit, s03e04b, Leviticus, Numbers and later: REF-TABERNACLE (TABT), REF-LAMPSTAND (LAMP), REF-TABLE-BREAD (TABLEB), REF-ALTAR-INCENSE (INC), REF-ALTAR-BRONZE (BRA), REF-BREASTPIECE (BREAST); REF-ARK is that of s05e01b. New person sheets: REF-AARON-PRIEST (AARON_P, derived from REF-AARON), REF-BEZALEL, REF-OHOLIAB. The text gives no looks for Bezalel and Oholiab (I).",
 "T: gold, linen, colours, seven lamps, three branches on each side, twelve stones in four rows, bells and pomegranates, two onyx stones, four horns, court of linen with one gate to the east. I: the shape of the cherubim, twelve round loaves (the number is from Leviticus 24:5), bare feet of the priests, the flat roof, the brown colour of the leather covering, the look of Urim and Thummim (not shown).",
 "28:36 'HOLY TO THE LORD' is spoken; the plate in the pictures carries only marks too small to read. 31:18 the finger of God is not pictured.",
 "Pictures borrowed from banked units are listed in 'reuse'. Paintings unit: no clips; the camera moves at assembly. Ids: A = 25, B = 26, C = 27, D = 28, E = 29, F = 30, H = 31, then verse and letter."]
finish(ID, "The Pattern on the Mountain", "Exodus 25-31", C, B, VO, NOTES, ["Every spoken word is Scripture: from Exodus 25 to 31, condensed to whole verses.", "The imagery is artistic interpretation."], e3['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
LT = dict(A=25, B=26, C=27, D=28, E=29, F=30, H=31); have = {(LT[s['id'][0]], int(s['id'][1:3])) for s in J['stills'] if s['tag'] != 'REF'} | {tuple(map(int, r['v'].split(':'))) for r in _reuse}
assert have == {(c, v) for c, vs in V.items() for v in vs}, have ^ {(c, v) for c, vs in V.items() for v in vs}
print(len(_reuse), 'borrowed')
