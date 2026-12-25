#!/usr/bin/env python3
"""Builds episodes/s03e05b/episode.json (Numbers 5-9, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e05b'; a = L('s03e04a'); p = L('s03e04c'); n = L('s03e05a')
C = {k: a['characters'][k] for k in ['MOSES', 'AARON_P', 'TABT', 'BRA', 'LAMP', 'ARK']}
C.update({k: p['characters'][k] for k in ['ITHAMAR', 'ELEAZAR']}); C['NAHSHON'] = n['characters']['NAHSHON']
B = {k: n['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'HEBREWS', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'CAMPBG', 'NOBLOOD', 'HCAMP', 'WILDER', 'HOLY', 'VEIL', 'MOSTHOLY', 'COURTBG', 'TENTM', 'TENTBG', 'LEV', 'LEADERS', 'PLAINBG', 'ARKB']}
B['VEIL'] = a['blocks']['VEIL']
B.update({
 "HOLY": "inside the front room of the tabernacle: a long, dim, golden room with straight walls of upright, gold-covered wooden frames standing in silver bases and a low, flat ceiling of plain dark-blue and purple woven cloth without any figures; no windows, no doors, no arches, no columns in the room",
 "SENT": "Israelite men and women with warm olive-brown skin in worn, plain wool tunics and dresses of grey and brown, some with a cloth wrapped over the lower part of the face, sad and dignified, their skin not shown closely",
 "NAZM": "a young Israelite man of about twenty-five with warm olive-brown skin, a strong, thoughtful face, a full, untrimmed dark beard and very long, thick, dark, wavy hair that hangs down his back to his belt, in a plain ankle-length tunic of cream wool with a rope belt",
 "NAZW": "an Israelite woman of about thirty with warm olive-brown skin and a calm, resolute face, very long dark hair in one heavy plait that hangs to her waist, in a plain ankle-length long-sleeved dress of cream wool, without a head scarf",
 "UNC": "three Israelite men between thirty and fifty with warm olive-brown skin and dark beards, one in a grey, one in a brown and one in a dull green knee-length tunic, each with a torn neckline and ash on his hair as a sign of mourning",
 "FOREIGN": "a foreign man living among them, a clean-shaven, dark-skinned Nubian of about forty with short black hair, in a knee-length tunic of white linen with a blue-striped mantle",
 "CARTS": "low, heavy ox carts with solid wooden plank wheels, each covered with an arched roof of plain cream cloth",
 "BREADH": "a flat, round, thin sheet of unleavened bread no thicker than a finger",
 "CLOUDT": "one single, dense, tall, pillar-like white cloud stands close above the long brown tent and touches its roof, while the rest of the sky is empty and clear",
 "FIRET": "one single, dense, tall cloud stands close above the long brown tent and glows from within like fire, deep orange and gold; there are no flames on the tent and nothing burns",
 "LIFTED": "the tall white cloud has risen high above the tent and moves away over the desert",
 "LISTEN": "soft golden light falls on his face from outside the frame; {FORMLESS}",
})
B['LISTEN'] = B['LISTEN'].replace('{FORMLESS}', B['FORMLESS'])
VO = {"G": "bm_george -2", "MO": C['MOSES']['voice'], "UM": "am_eric"}
def part(ch, x, y, who='G', sp=None):       # each passage starts with a closed quotation
    d = {('NUM', ch, v): who for v in range(x, y + 1)}; d.update(sp or {}); beats([('NUM', ch, x, y)], d)
part(5, 1, 7); part(6, 1, 8); part(6, 22, 27); part(7, 1, 12); part(7, 84, 84); part(7, 89, 89); part(8, 1, 7); part(8, 20, 22)
part(9, 1, 14, sp={('NUM', 9, 7): 'UM', ('NUM', 9, 8): 'MO'}); part(9, 15, 18); part(9, 22, 23)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
# ===== 5:1-7 a clean camp
P('A01a', "Close view of {MOSES}, listening with lifted eyes and closed lips; {LISTEN}. {ONE}. {NOHALO}. Dark woven curtain behind, out of focus.")
P('A02a', "{HCAMP}, seen from a hill, in the middle of it, in a wide empty space, {TABT}. {WILDER}. Very wide view.")
P('A02b', "{MOSES}, stands on a flat rock and speaks earnestly to a circle of listening {HEBREWS}. {NOHALO}. {CAMPBG}. Medium-wide view.")
P('A03a', "A father among {SENT}, at the edge of the camp, kneels and holds out his open hand from a distance toward his small daughter, who is held back by her mother a few steps away. {THREE}. {CAMPBG}. Medium view.", 'D')
P('A04a', "Seen from behind: about ten {SENT}, walk slowly out of the camp over the gravel plain toward a few low shelters that stand far apart from the others. Nobody looks back. Wide view.")
P('A05a', "{MOSES}, seen from behind and from the side, stands small before the closed blue, purple and scarlet curtain of {TENTM}, his head bowed. {ONE}. {NOHALO}. Early light. Medium-wide view.")
P('A06a', "Night between low cloth shelters: a young Israelite man in a brown tunic slips a small silver bowl under his mantle and looks back over his shoulder with a guilty face. {ONE}. Dim moonlight. Medium-close view.", 'I')
P('A07a', "A young Israelite man in a brown tunic kneels with bowed head and one hand on his heart before an older man in a grey tunic, who looks down at him, surprised. {TWO}. {CAMPBG}. Medium view.")
P('A07b', "Close view: one man's hands lay a small silver bowl and five extra pieces of silver into the open hands of another man. {HANDS}: exactly four hands. {NOWRITE}.")
P('A07c', "The older man in the grey tunic and the young man in the brown tunic hold each other by the shoulders, reconciled, both with tears in their eyes and closed lips. {TWO}. {CAMPBG}. Medium-close view.", 'D')
# ===== 6:1-8 the Nazirite
P('B01a', "{MOSES}, sits on a stone in the shade of an awning and speaks to a group of young {HEBREWS}, who sit on the ground before him. {NOHALO}. {CAMPBG}. Medium-wide view.")
P('B02a', "{NAZM}, stands with closed eyes and both open hands lifted before the white linen wall of the court. {ONE}. {NOHALO}. {COURTBG}. Medium view.")
P('B02b', "{NAZW}, kneels on the ground at dawn, her hands open on her knees, her face lifted in quiet resolve. {ONE}. {NOHALO}. {PLAINBG}. Medium-close view.")
P('B03a', "At an evening meal on the ground, a friendly older man holds out a clay cup of dark wine to {NAZM}, who refuses it kindly with one lifted flat hand. {TWO}. {CAMPBG}. Medium view.")
P('B03b', "Close view of a heavy bunch of ripe, dark-blue grapes beside a small heap of raisins and a clay jar on a rough wooden board, untouched, in warm side light. {NOPEOPLE}. {NOWRITE}.")
P('B04a', "{NAZW}, sits among three other women who eat grapes from a basket; she drinks clear water from a plain clay bowl instead. {FOUR}. {CAMPBG}. Medium view.")
P('B05a', "Close view from behind and from the side: very long, thick, dark, wavy hair hangs down the back of {NAZM}, to his belt, moving in the desert wind. {ONE}. {PLAINBG}.")
P('B06a', "Seen from far away: {NAZM}, stands alone on a rise and looks from a distance at a small funeral procession that passes below, men who carry a bier wholly covered with a cloth. {NOHALO}. Wide view.")
P('B07a', "Close view of {NAZM}, weeping silently, one hand on his own long hair, standing apart. {ONE}. {PLAINBG}. {NOHALO}.")
P('B08a', "{NAZM}, and {NAZW}, walk a few steps apart among the people of the camp, upright and calm; others look at them with respect. {NOHALO}. {CAMPBG}. Medium-wide view.", 'I')
# ===== 6:22-27 the blessing
P('B22a', "Close view of {MOSES}, listening, his eyes half closed; {LISTEN}. {ONE}. {NOHALO}. {TENTBG}.")
P('B23a', "{MOSES}, on the left, speaks with one open hand to {AARON_P}, {ELEAZAR}, and {ITHAMAR}, who stand on the right and listen. {FOUR}. {NOHALO}. {COURTBG}. Medium-wide view.")
P('B24a', "{AARON_P}, stands before the bronze altar, faces us and lifts both hands, palms open toward us, in blessing. {ONE}. {NOHALO}. {COURTBG}. Medium view from slightly below.")
P('B24b', "Evening in the camp: a mother lays her sleeping child down on a mat under a low cloth shelter, and the father draws a blanket over it. {THREE}. Warm, low firelight. Medium view.", 'I')
P('B25a', "Many faces of {HEBREWS}, old and young, turned up to the right, all lit by the same warm, soft, golden morning light. {FORMLESS}. {NOHALO}. Medium-close view.", 'I')
P('B26a', "Close view of {AARON_P}, his kind old face full of peace, speaking the blessing. {ONE}. {NOHALO}. {COURTBG}. Head and chest.")
P('B26b', "At sunrise a very old Israelite woman sits before her low cloth shelter with folded hands and closed eyes, perfectly at peace, a small kid goat asleep at her feet. {ONE}. {CAMPBG}. Medium view.", 'I')
P('B27a', "Seen from behind {AARON_P}, who stands small with lifted hands before an immense crowd of {HEBREWS}, that kneels to the horizon in golden light. {NOHALO}. {WILDER}. Very wide view.")
# ===== 7:1-12, 84, 89 the leaders' gifts
P('C01a', "In the open court {MOSES}, pours a few drops of oil from a small clay flask onto one corner of {BRA}. {ONE}. {NOHALO}. {NOBLOOD}. {COURTBG}. Medium view.")
P('C02a', "{NAHSHON}, in front, and behind him eleven {LEADERS}, come side by side toward us across the open ground of the camp, grave and festive. {NOHALO}. {CAMPBG}. Medium-wide view.")
P('C03a', "Six {CARTS}, stand in one row, seen from the side, each drawn by two brown oxen, twelve oxen in all. {PLAINBG}. {NOWRITE}. Wide view.")
P('C03b', "Close view of two big brown oxen side by side under one wooden yoke, a leader's hand on the neck of the nearer one. Dust and morning light. {PLAINBG}.")
P('C05a', "{MOSES}, stands before the closed curtain of {TENTM}, with lifted face and listens. {ONE}. {NOHALO}. Medium view from the side.")
P('C06a', "{MOSES}, on the left, lays the lead rope of an ox team into the hands of a man in front of a group of {LEV}. {NOHALO}. {PLAINBG}. Medium view.")
P('C07a', "Four {LEV}, load heavy rolls of blue, purple and white cloth and brown leather hides onto one of two {CARTS}. {PLAINBG}. {NOWRITE}. Medium-wide view.")
P('C08a', "A grown, bearded priest of about thirty-two in an ankle-length white linen tunic with a blue, purple and scarlet sash and a white linen cap, as tall as the men beside him, stands on the left and points the way with one arm to six {LEV}, who lift long gold-covered wooden frames onto {CARTS}. Every person is a grown, bearded man. {NOHALO}. {PLAINBG}. {NOWRITE}. Medium-wide view.")
P('C09a', "Seen from the side: four {LEV}, two in front and two behind, carry {ARKB}, on their shoulders by the two long poles across the desert. Exactly four men. {PLAINBG}. Medium-wide view.")
P('C10a', "Before {BRA}, stands a long row of {LEADERS}, waiting, each with a silver bowl held in both hands before his chest. {COURTBG}. {NOWRITE}. Medium-wide view.")
P('C11a', "{MOSES}, stands before the assembled {LEADERS}, and lifts one single finger, ordering them. {NOHALO}. {COURTBG}. Medium view.")
P('C12a', "{NAHSHON}, steps forward alone with a large silver platter heaped with fine flour in both hands. {ONE}. {NOHALO}. {COURTBG}. {NOWRITE}. Medium view.")
P('C12b', "Through the gate of blue, purple and scarlet cloth in the white linen wall {NAHSHON}, leads a young bull by a rope, and two boys follow with a ram and a lamb. {THREE}. {NOHALO}. {NOBLOOD}. Medium-wide view.")
P('C84a', "Close view along three long rows of vessels on a white linen cloth that run out of the picture on both sides: behind, wide silver platters; in the middle, silver bowls; in front, small golden dishes full of pale incense, shining in the sun. The vessels fill the whole picture from edge to edge. {NOPEOPLE}. {NOWRITE}. No landscape, no sky.")
P('C89a', "Seen from behind: {MOSES}, walks alone through {HOLY}, toward one great, heavy curtain at its far end, woven of blue, purple and scarlet bands without any figures; {LAMP}, stands on the left. {ONE}. {NOHALO}. Wide view.")
P('C89b', "In {MOSTHOLY}: {ARK}, stands alone in the middle, and a soft, golden-white light lies above its lid between the two small golden cherubim. {FORMLESS}. {NOPEOPLE}. Medium view.")
P('C89c', "Close view of {MOSES}, standing quite still before a heavy, dark curtain woven of blue, purple and scarlet bands without any figures, listening, his eyes wide with awe, soft golden light from the side on his face. {ONE}. {NOHALO}. Head and shoulders.")
# ===== 8:1-7, 20-22 the lampstand and the Levites
P('D01a', "{MOSES}, comes out through the curtain of {TENTM}, into the daylight, thoughtful, one hand still on the cloth. {ONE}. {NOHALO}. Medium view.")
P('D02a', "In {HOLY}: {LAMP}, burns alone in the dark, its seven small flames throwing their light forward onto the floor before it. {NOPEOPLE}. Medium-wide view.")
P('D03a', "In {HOLY}: {AARON_P}, stands on the right and lights the lamps of {LAMP}, with a small burning wick in his hand. {ONE}. {NOHALO}. Medium view.")
P('D04a', "Very close view of the upper part of {LAMP}: golden branches with hammered almond blossoms, buds and petals and the small flames above them fill the whole picture from edge to edge, warm light on the hammer marks. Behind only plain darkness: no ground, no table, no tools, no jars, no cloth. {NOPEOPLE}.")
P('D05a', "{MOSES}, stands in front of the assembled {LEV}, who fill the open ground before the white linen wall, and speaks to them. {NOHALO}. {COURTBG}. Wide view.")
P('D07a', "{MOSES}, sprinkles clear water from a small bunch of green twigs over about ten {LEV}, who stand before him with bowed heads. {NOHALO}. {COURTBG}. Medium-wide view.")
P('D07b', "At a desert stream among stones {LEV}, kneel and wash their cream wool tunics in the clear water, while others hang wet tunics over thorny bushes. All are fully dressed. {PLAINBG}. Medium-wide view.")
P('D07c', "Close view of a young Levite with a freshly shaven, smooth chin and a bald, clean-shaven head, in a clean cream wool tunic, water drops on his face, his eyes clear and serious. {ONE}. {PLAINBG}.")
P('D20a', "Before {TENTM}, a huge crowd of {HEBREWS}, stretches out its hands and lays them on the shoulders of a long row of men in clean cream wool tunics with shaven heads. {NOBLOOD}. Wide view.")
P('D21a', "{AARON_P}, stands with both hands lifted toward the tent, and before him in rows stand many men in clean cream wool tunics with shaven heads. {NOHALO}. {COURTBG}. Medium-wide view.")
P('D22a', "In an open court of bare earth whose only wall is one straight wall of white linen hangings on slender wooden posts: men in clean cream wool tunics with shaven heads at their work, two carry water jugs, two carry firewood on their shoulders, one sweeps the ground. Exactly five men. {BRA}, stands behind them. No houses, no doors, no stone walls. {NOBLOOD}. Medium-wide view.")
# ===== 9:1-14 the Passover in the desert
P('E01a', "{EMPTY}. {WILDER}, in cool first spring light, small yellow flowers between the stones in the foreground. Very wide view.")
P('E02a', "{MOSES}, stands on a rock at the edge of the camp and calls the news to a gathering crowd of {HEBREWS}. {NOHALO}. {CAMPBG}. Medium-wide view.")
P('E03a', "Twilight over {HCAMP}: hundreds of small fires begin to burn between the shelters, and a full moon stands low over the dark mountains. Very wide view.")
P('E04a', "A father kneels with his three children around a white, unblemished lamb that stands quietly between them, and strokes its head. Exactly four people. {NOBLOOD}. {CAMPBG}. Medium view.")
P('E05a', "Night under a low cloth shelter: an Israelite family of six sits on the ground round a fire and eats roasted lamb, {BREADH}, and green bitter herbs; the grandfather tells a story with lifted hand. Exactly six people. {NOBLOOD}. Medium view.")
P('E06a', "{UNC}, stand outside in the dusk and look from a distance at a family that sits happily at its fire. {CAMPBG}. Medium-wide view.")
P('E06b', "{UNC}, stand on the left before {MOSES}, and {AARON_P}, on the right, with respectfully bowed heads. Exactly five people. {NOHALO}. They stand on gravel at dusk; {CAMPBG}. Medium-wide view.")
P('E07a', "Close view of one of the men, about forty, in a grey tunic with a torn neckline and ash on his dark hair, asking with pain and longing in his eyes, one open hand lifted. {ONE}. {COURTBG}.")
P('E08a', "{MOSES}, lifts one calming open hand to {UNC}. Exactly four people. {NOHALO}. {COURTBG}. Medium view.")
P('E09a', "At night {MOSES}, kneels alone before the great woven curtain at the entrance of {TENTM}; {LISTEN}. {ONE}. {NOHALO}. Medium-wide view.")
P('E10a', "Far away on a lonely desert track under a wide evening sky two Israelite travellers with bundles and staffs stop and look back toward the distant fires of the camp. {TWO}. Wide view.")
P('E11a', "Twilight a month later: {UNC}, now washed and in clean clothes, sit together round their own small fire with roasted lamb, {BREADH}, and bitter herbs, with glad, grateful faces. {THREE}. {NOBLOOD}. {CAMPBG}. Medium view.")
P('E12a', "Early morning beside a cold fire place: a woman burns the last remains of a meal in a small, bright fire and looks into the flames; the bowls beside her are empty. {ONE}. {NOBLOOD}. {CAMPBG}. Medium view.")
P('E13a', "At night an Israelite man of about forty sits alone with his back turned to the fires of the feast, his arms folded, his face in shadow, stubborn. {ONE}. Behind him, blurred, the warm lights of the camp. Medium view.", 'I')
P('E14a', "{FOREIGN}, is welcomed at the fire of an Israelite family: the father moves aside and offers him {BREADH}, with both hands. {FOUR}. {NOBLOOD}. {CAMPBG}. Warm firelight. Medium view.")
# ===== 9:15-18, 22-23 the cloud
P('F15a', "{TABT}. One broad, dense, soft white cloud lies directly on the long brown tent like a thick blanket, wider than the tent, covers its whole roof and hides it from view, and rises above it; it is a cloud and not smoke, it does not rise in a column. Nobody is in the court. Late afternoon light. Wide view from above.")
P('F15b', "Night over {HCAMP}. In its middle {TENTM}, and above it {FIRET}. The warm light lies on the nearest shelters. Very wide view.")
P('F16a', "At night a small Israelite girl on her father's arm points up at a great orange glow above the dark tent far off, both faces lit warmly. {TWO}. Medium-close view.", 'D')
P('F17a', "At sunrise {LIFTED}; in the foreground {HEBREWS}, look up, take down their shelters and roll up the cloth. Wide view.")
P('F17b', "Seen from behind and from a low hill: an endless train of {HEBREWS}, with donkeys, sheep and goats walks away from us through a wide desert valley, all with their backs to us, toward one tall, white, pillar-like cloud that stands far ahead of them on the horizon. No face is seen. Very wide view.")
P('F18a', "Under one tall white cloud that stands quite still over the plain {HEBREWS}, set up their low cloth shelters again, drive in wooden pegs and draw ropes tight. Medium-wide view.")
P('F22a', "Months in one place: a woman weaves on a simple ground loom before her shelter, an old man mends a sandal, two children play with pebbles; far behind them {CLOUDT}. Exactly four people near us. Medium-wide view.", 'I')
P('F23a', "Seen from the front and from a little above: {MOSES}, with a tall staff, walks first and alone, nobody in front of him, and far behind him follows the endless crowd of his people through a wide golden desert valley. His face is lifted and he looks up at something high before him, out of the picture. {NOHALO}. Wide view.")
P('F23b', "{EMPTY}. Dusk: an abandoned camping place on the gravel plain, cold ashes, a few footprints and the marks of tent pegs, and on the far horizon one tall cloud glowing softly from within. Very wide view.", 'D')
notes = ["Text: Numbers 5:1-7; 6:1-8 and 6:22-27; 7:1-12, 7:84 and 7:89; 8:1-7 and 8:20-22; 9:1-18 and 9:22-23, one beat per verse, every verse whole, cut from the BSB by program. This is a condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 5:8-10 (restitution where there is no relative), 5:11-31 (the law of jealousy: it cannot be shortened without changing its meaning), 6:9-21 (a broken vow and the offerings at its end), 7:13-83 and 7:85-88 (the twelve identical offerings and their totals), 8:8-19 and 8:23-26 (the Levites' offerings, the reason for their calling, their age), 9:19-21 (repeats of 9:17-18 and 22).",
 "Speakers: N narrator, G the LORD, MO Moses, UM the men who were unclean.",
 "Still ids: A = chapter 5, B = 6, C = 7, D = 8, E = 9:1-14, F = 9:15-23, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Sheets are those of s03e04a (Moses, Aaron in the holy garments, tabernacle, altar, lampstand, ark), s03e04c (Eleazar, Ithamar) and s03e05a (Nahshon), word for word; no new sheets. The Nazirites, the mourners and the foreigner are description blocks; the text names none of them.",
 "The curtain and ceiling of the tent are painted without the woven cherubim of Exodus 26 (they came out as winged babies). The LORD is voice and formless light only. 7:89: the voice comes from between the cherubim; the light there is I, no figure. 5:2-4: the people sent out are shown with dignity, no disease is seen closely. 5:6-7: the silver bowl is an example (D). 8:7: the shaving is shown only by one clean-shaven face. 9:15-16: the cloud 'like fire' glows, nothing burns. No slaughter and no blood is shown.",
 "Shots are laid with autoshots.py (paintings mode: no view over 6 seconds)."]
finish(ID, "The Cloud Above the Tent", "Numbers 5-9 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from Numbers 5–9.", "The imagery is artistic interpretation."], n['style'], takes=2)
