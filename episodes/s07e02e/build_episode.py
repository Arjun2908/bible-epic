#!/usr/bin/env python3
"""Builds episodes/s07e02e/episode.json (Daniel 11-12, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e02e'; o = L('s07e02c'); d = L('s07e02d')
C = {'DANIEL_O': o['characters']['DANIEL_O'], 'LINENMAN': d['characters']['LINENMAN'],
 'NORTHK': {"name": "the despised king of the North", "ref": "refs/REF-KING-OF-THE-NORTH.jpg", "voice": "",
  "desc": "a king of the North in Greek dress, a lean man of about thirty-five with fair, pale skin, a narrow, clean-shaven face with hollow cheeks, a long, straight nose, thin lips and cold, light-grey eyes, short, dark-blond curls held by one narrow white cloth band, wearing a knee-length tunic of dark grey-blue wool, a plain, smooth bronze breastplate and a long cloak of deep violet fastened at the right shoulder with one round golden clasp"}}
B = {x: d['blocks'][x] for x in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JERU', 'TIGRIS', 'SPOKEN']}
B.update({
 "FUT": "Painted as something that is still to come, in dark, smoky, copper-coloured light",
 "OLDN": "an older king of the North, a heavy, broad, clean-shaven man of about fifty-five in Greek dress with short grey curls held by a narrow white cloth band, in a plain bronze breastplate and a long, dark-blue cloak",
 "SOUTHK": "a king of the South, a round-faced, clean-shaven man of about forty with olive skin and short black curls held by a narrow white cloth band, in an ankle-length white linen robe and a golden-yellow cloak",
 "SPEARS": "soldiers in Greek dress, clean-shaven or short-bearded men in knee-length, dull brown and grey-blue tunics with plain bronze helmets, round shields and very long spears held upright",
 "FAITH": "faithful people of Judah, men with olive skin and dark beards and women with plain head cloths, in simple wool clothes of cream, brown and grey-blue",
 "WISEJ": "a teacher of Judah of about fifty with a grey-black beard, in a plain brown wool robe with a cream shawl",
 "TENTR": "a huge, splendid royal tent of deep violet cloth with golden cords",
 "ALTARJ": "a large, square altar of plain, uncut grey stones in a wide, paved court with a plain, high wall of pale golden stone",
 "TWOW": "two tall, still men in plain, ankle-length white robes, bareheaded, without wings",
 "WAKE": "men and women of every age and of many nations in plain, pale, clean linen clothes",
})
VO = {"DA": "am_michael -1", "LM": "bm_lewis 1", "H1": "am_echo"}
def say(ch, v, who):      # a verse inside the long speech 11:1 to 12:4
    x = bsb.verse('DAN', ch, v).replace('“', '').replace('”', '').strip(); author._beats.append({"id": f"bdan{ch}_{v:02d}", "ref": {"book": 'DAN', "ch": ch, "v": [v, v]}, "segs": [{"sp": who, "text": x}]})
for v in (2, 3, 4, 5, 6, 15, 16, 19, 20, 21, 23, 27, 28, 30, 31, 32, 33, 34, 35, 36, 40, 41, 42, 44, 45): say(11, v, 'LM')
for v in (1, 2, 3, 4): say(12, v, 'LM')
beats([('DAN', 12, 5, 9)], {('DAN', 12, 6): 'H1', ('DAN', 12, 7): 'LM', ('DAN', 12, 8): 'DA', ('DAN', 12, 9): 'LM'})
for v in (10, 11, 12, 13): say(12, v, 'LM')
for b in author._beats:      # Daniel tells the vision himself
    for s in b['segs']: s['sp'] = 'DA' if s['sp'] == 'N' else s['sp']
    if b['id'] in ('bdan11_45', 'bdan12_04'): b['pause'] = 2.2
print(sum(len(s['text'].split()) for b in author._beats for s in b['segs']), 'words,', len(author._beats), 'beats')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-KING-OF-THE-NORTH', "Character reference sheet of {NORTHK}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.", refs=[])

# ===== A: chapter 11
P('A02a', "On {TIGRIS}, {LINENMAN}, on the right speaks to {DANIEL_O}, who stands before him on the left with folded hands and listens. {TWO}. {NOHALO}. Medium-wide view.")
P('A02b', "{FUT}. Four Persian kings stand one behind another on the steps of a brown brick terrace, bearded men in long-sleeved, ankle-length robes of dark red, blue and green with high, plain felt caps; the fourth and nearest one wears a golden robe and heavy golden chains. {FOUR}: four men. {GRAVE}. {NOWRITE}. Medium-wide view.")
P('A02c', "{FUT}. The hands of a rich king plunge into an open wooden chest full of plain golden bars and cups, and behind it, small and out of focus, an endless army marches with spears toward the sea. {NOWRITE}. Close, low view.")
P('A03a', "{FUT}. A young, clean-shaven Greek king with wavy, light-brown hair, in a plain bronze breastplate and a red cloak, stands alone on a high rock and looks out over a boundless land with rivers and cities. {ONE}. {NOHALO}. Seen half from behind. Wide view.")
P('A04a', "Close view: a golden royal crown breaks apart on a stone floor into four pieces. Exactly four pieces. {NOPEOPLE}. {NOWRITE}. Dark background.")
P('A04b', "{FUT}. Under a wild sky four roads run from one ruined, empty throne on a hilltop away in four directions, and storm wind drives dust and torn cloth along each of them. {NOPEOPLE}. Very wide view, from above.")
P('A04c', "{FUT}. A great, old oak lies torn out with all its roots on a bare hill; four riders, very small, gallop away from it in different directions, each with a broken branch. Very wide view.", 'I')
P('A05a', "{FUT}. {SOUTHK}, sits on a broad chair of dark wood in a hall with plain, painted yellow walls; next to him, taller and stronger, stands his commander, a dark-bearded man in a bronze breastplate, one hand on the back of the king's chair. {TWO}. {NOWRITE}. Medium view.")
P('A05b', "Close view of a commander of about forty with a short, dark beard in a bronze breastplate, lifting a narrow white cloth band toward his own forehead with both hands, his eyes burning. {ONE}. Dark background.", 'I')
P('A06a', "{FUT}. A king's daughter of the South, a serious young woman of about twenty-five with black, pinned-up hair in an ankle-length, high-necked white and golden-yellow robe and a thin veil, rides in a travelling chair on a camel northward through green hills, with attendants and laden donkeys. {GRAVE}. Wide view.")
P('A06b', "{FUT}. In a stone hall {OLDN}, on the right and the king's daughter of the South, a serious, veiled woman of about twenty-five in an ankle-length, high-necked white and golden-yellow robe, on the left stand far apart from each other, and a sealed, rolled treaty lies on the table between them. {TWO}. {GRAVE}. {NOWRITE}. Medium-wide view.")
P('A06c', "The same grave woman of about twenty-five in an ankle-length, high-necked white and golden-yellow robe with a thin veil stands alone in an empty, dark stone hall, small, seen from behind, before a closed door. {ONE}. Wide view.", 'I')
P('A06d', "Four empty travelling cloaks and one golden-yellow veil lie on the stone floor of a dark, abandoned hall; one lamp has gone out. {NOPEOPLE}. {NOBLOOD}. Medium view.", 'I')
P('A15a', "{FUT}. An endless line of {SPEARS}, drags baskets of earth and tree trunks up a steep siege ramp toward the wall of a fortified hill city. {NOBLOOD}. Very wide view.")
P('A15b', "{FUT}. The gate of a stone city breaks open in dust and splinters, and defenders in yellow and white tunics drop their shields and run away. {NOBLOOD}. Medium-wide view.")
P('A16a', "{OLDN}, on a dark horse at the edge of a hill looks down on a wide, green and golden land with vineyards, olive trees and a small walled city in evening light. {ONE}. Seen half from behind. Very wide view.")
P('A16b', "{FUT}. The shadow of an army with long spears falls across a green vineyard and a ripe field of barley. {NOBLOOD}. No faces. Close, low view.", 'I')
P('A19a', "{FUT}. {OLDN}, alone, stumbles on the dark steps below a mountain fortress and reaches for the wall. {ONE}. {NOBLOOD}. Medium view.")
P('A19b', "An empty blue cloak and a bronze helmet lie on dark stone steps in the wind. {NOPEOPLE}. {NOBLOOD}. Close view.", 'I')
P('A20a', "{FUT}. A tax collector in a dark-green Greek cloak with two guards points at a row of clay jars full of silver pieces, and frightened villagers of Judah set down their last ones before him. {GRAVE}. {NOWRITE}. Medium-wide view.")
P('A20b', "Close view: a hand lets a few plain, rough pieces of silver run through its fingers onto a wooden balance. {HANDS}: exactly one hand. {NOWRITE}. Dark background.", 'I')
P('A21a', "{NORTHK}, steps out of deep shadow between two dark curtains into a throne hall, smiling thinly, a finger on his lips. {ONE}. {NOWRITE}. Medium view.")
P('A21b', "{NORTHK}, sits down on a high royal chair in a half-dark hall, his hands closing on its arms, while two courtiers in long cloaks whisper with each other in the background. {THREE}. {NOWRITE}. Medium-wide view.")
P('A23a', "At a small table {NORTHK}, shakes the hand of an elder in a brown robe, and behind his own back he holds a rolled, torn agreement in the other hand. {TWO}. {NOWRITE}. Medium view, from the side.", 'I')
P('A27a', "At one long table in lamplight {NORTHK}, on the left and {SOUTHK}, on the right sit opposite each other, cups in their hands, and smile with cold, watchful eyes. {TWO}. {NOWRITE}. Medium view, from the side.")
P('A27b', "Close view: two hands with rings clasp each other above a table, and under the table edge, in shadow, another hand grips a dagger. {HANDS}: exactly three hands. {NOBLOOD}.", 'I')
P('A28a', "{FUT}. A long baggage train with chests, golden vessels and laden camels moves north along a coast, {SPEARS}, on both sides. {NOWRITE}. Very wide view.")
P('A28b', "Close view of {NORTHK}, on horseback, his face turned toward a small, golden city on a far hill, full of hatred. {ONE} in the foreground.")
P('A30a', "{FUT}. Many dark warships with one big, square, plain sail each and rows of oars come over a stormy, grey sea toward a flat coast. {NOPEOPLE}. {NOWRITE}. Very wide view.")
P('A30b', "{NORTHK}, stands on a flat beach before the sea and lowers his eyes, humiliated, his fists clenched; dark sails stand on the horizon. {ONE}. Medium-wide view.")
P('A30c', "Close view of {NORTHK}, shouting with rage, his cloak torn sideways by the wind. {ONE}. Dark, stormy sky behind.")
P('A31a', "{FUT}. {SPEARS}, push through a high gate into the wide, paved court of the temple of Jerusalem, and priests in white linen step back before them. {NOBLOOD}. {NOWRITE}. Wide view.")
P('A31b', "{ALTARJ}, cold and without fire; the bronze bowls lie overturned before it, thin rain falls. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}. Wide view.")
P('A31c', "Night. On {ALTARJ}, stands one tall, dark thing wholly hidden under a black cloth, and a cold, grey light lies round it. {NOPEOPLE}. {NOWRITE}. No statue can be seen. Wide view.", 'I')
P('A32a', "{NORTHK}, holds out a golden cup with a flattering smile to three elders of Judah in fine robes, and one of them already stretches out his hand for it. {FOUR}. {NOWRITE}. Medium view.")
P('A32b', "{FAITH}, stand close together in a narrow street with linked arms and firm, calm faces and do not give way. {GRAVE}. {NOHALO}. Medium view.")
P('A33a', "By night in a rock cave {WISEJ}, sits by one small lamp with an open leather scroll, its writing turned away from us, and teaches men, women and children who sit round him. {NOWRITE}. {NOHALO}. Medium-wide view.")
P('A33b', "{FAITH}, with bound hands are led away along a dusty road by {SPEARS}; a village smokes far behind them. {NOBLOOD}. {GRAVE}. Wide view.")
P('A34a', "In a dark ravine one man lifts another, exhausted man from the ground and gives him water from a clay bowl. {TWO}. {NOBLOOD}. {NOHALO}. Medium view.")
P('A35a', "Close view: a small clay crucible stands in glowing coals, and in it molten silver shines clear and pure like a mirror. {NOPEOPLE}. {NOWRITE}. Dark background.")
P('A35b', "Close view of {WISEJ}, with a bruised, tired, but peaceful face, looking up. {ONE}. {NOBLOOD}. {NOHALO}. Dark rock wall behind him.")
P('A36a', "{NORTHK}, enthroned on a huge, bare stone chair high above a kneeling crowd, seen from far below, looks down on them. {NOWRITE}. {NOHALO}. Wide view.")
P('A36b', "Close view of {NORTHK}, with lifted chin and scornfully opened mouth, shouting up toward the sky. {ONE}. Black clouds behind him.")
P('A36c', "A small, dark figure of a man in a long cloak stands on the top of a tower and lifts a fist against an immense, quiet, star-filled night sky. {ONE}. {FORMLESS}. Very wide view.", 'I')
P('A40a', "{FUT}. Two huge armies with long spears roll toward each other over a dusty plain, one with yellow and white standards of plain cloth, one with violet ones. {NOBLOOD}. {NOWRITE}. Very wide view, from above.")
P('A40b', "{FUT}. A storm of light, open war chariots with exactly two spoked wheels and two horses each and of riders breaks out of a cloud of dust toward us; {NORTHK}, stands in the first chariot. {NOBLOOD}. Wide view.")
P('A40c', "{FUT}. An army like a dark flood of water pours down a valley and closes round small towns and fields. {NOBLOOD}. Very wide view, from above.")
P('A41a', "{FUT}. In the green hill country people of Judah flee with bundles, children and goats before a dark cloud of dust on the horizon. {NOBLOOD}. {GRAVE}. Wide view.")
P('A41b', "The red cliffs of Edom and the high, bare tableland of Moab rise in quiet evening light above a dark valley full of dust. {EMPTY}. Very wide view.")
P('A42a', "{FUT}. {NORTHK}, on a dark horse stands on the bank of the Nile and looks across at a huge, plain temple wall with slanting sides and palms. {ONE}. {NOWRITE}, no statues. Wide view.")
P('A44a', "Night. In {TENTR}, {NORTHK}, springs up from his chair before a kneeling, dusty messenger, his face alarmed. {TWO}. {NOWRITE}. Medium view.")
P('A44b', "{FUT}. Torches by the thousand move at night in a long line over dark hills. No faces, only points of light. Very wide view.")
P('A45a', "{TENTR}, with many smaller tents around it, stands alone on a plain in evening light; on the left lies the sea, far on the right a golden city on its hill. {NOPEOPLE}. {NOWRITE}. Very wide view.")
P('A45b', "Close view of {NORTHK}, sitting alone in the dark of a tent, grey-faced, his eyes wide with fear, his crown band in his hand. {ONE}. {NOBLOOD}.")
P('A45c', "{TENTR}, has collapsed; its cloth flaps torn in the grey dawn wind, and no one is there. {NOPEOPLE}. {NOBLOOD}. Wide view.", 'I')

# ===== B: chapter 12
P('B01a', "High above the dark earth rises one mighty, tall angelic figure in white and pale-golden armour of light, seen from behind, a sheathed sword at his side, his arms spread out protectingly over a small, dark, hilly land with a city. {ONE}. No wings. {NOHALO}. Very wide view.")
P('B01b', "{FUT}. Black storm clouds and red firelight lie over mountains, cities and sea; people small as grains of sand seek shelter under a rock. {NOBLOOD}. Very wide view.")
P('B01c', "Close view: a huge, open book of plain parchment lies in soft golden light, its pages seen so flat from the side that nothing can be read on them. {NOWRITE}. {NOPEOPLE}. {FORMLESS}. Dark background.")
P('B01d', "{FAITH}, step out of a dark ravine into clear morning light, shade their eyes with their hands and hold each other fast. {NOHALO}. Medium-wide view.")
P('B02a', "Painted as a vision, in the first light of a new day: on a wide field of brown dust {WAKE}, sit up and rise from the earth, dust running from their shoulders, and turn their faces to the light in wonder. {NOHALO}. No bones, no bodies, no coffins. Wide view.")
P('B02b', "On the shadow side of the same dusty field a few people in dark clothes turn away from the light and cover their faces with their arms in shame. {NOHALO}. {NOBLOOD}. Medium view.")
P('B03a', "A clear, immense night sky full of shining stars above a quiet, dark land, and a first, soft blue brightness along the whole horizon. {EMPTY}. Very wide view.")
P('B03b', "{WISEJ}, walks at night up a hill under countless stars and leads a long row of men, women and children by the hand; starlight lies on their faces. {NOHALO}. Wide view.")
P('B04a', "Close view: the old hands of a man roll up a leather scroll and tie a cord round it, on which hangs a small, plain, unmarked lump of clay. {HANDS}: exactly two hands. {NOWRITE}. Warm evening light.")
P('B04b', "{FUT}. On many winding roads small groups of people walk in all directions over a wide land, searching, under a hazy sky. Very wide view, from above.")
P('B05a', "Seen from behind, {DANIEL_O}, stands on {TIGRIS}; on the near bank at some distance stands one tall, still man in a plain white robe, and on the far opposite bank, tiny, stands another one like him. {THREE}. {NOHALO}. No wings. Very wide view.")
P('B05b', "Two tall, still, white-robed men stand far apart, facing each other across the whole width of a dark, calm river, both mirrored in the water, small in the wide, dusky land. {TWO}. {NOHALO}. No wings. Very wide view, from the side.")
P('B06a', "{LINENMAN}, stands calmly in the air high above the middle of the wide, dark river, bright against a deep blue evening sky, his bare feet above the water. {ONE}. {NOHALO}. No wings. Wide view, from below.")
P('B06b', "Close view of a tall, still man in a plain white robe with short dark hair, seen from the side on a river bank, looking up and asking with parted lips. {ONE}. {NOHALO}. No wings. Evening sky.")
P('B07a', "{LINENMAN}, high above the river, lifts both arms straight up toward the sky, both hands open. {ONE}. {NOHALO}. No wings. Seen from below, medium-wide view.")
P('B07b', "Two hands that gleam like polished bronze, from sleeves of radiant white linen, are lifted open toward a deep blue evening sky with the first stars. Exactly two hands. No face. {NOWRITE}. Close view.")
P('B07c', "Portrait of the face of {LINENMAN}, turned upward, grave and full of awe, his lips just parted. {ONE}. {SPOKEN}. {NOHALO}. Deep blue evening sky behind.")
P('B07d', "A clay jar of plain brown pottery lies shattered on bare stones, and through the pieces the first light of the sun falls. {NOPEOPLE}. {NOWRITE}. Close view.", 'I')
P('B08a', "Close view of {DANIEL_O}, looking up with a wrinkled brow, helpless and questioning, one hand on his chest. {ONE}. {NOHALO}. River and evening sky, out of focus behind him.")
P('B08b', "Seen from behind, {DANIEL_O}, on his knees in the sand of the bank, lifts both hands, asking, toward the wide, dark river. {ONE}. {NOHALO}. Medium-wide view.")
P('B09a', "{LINENMAN}, on the river bank on the right points gently with one open hand along a quiet path, and {DANIEL_O}, on the left listens, the sealed scroll in his arms. {TWO}. {NOHALO}. No wings. {NOWRITE}. Medium view.")
P('B09b', "Close view: a rolled leather scroll, bound with a cord and closed with one plain, unmarked lump of clay, lies in a dark niche of a brick wall. {NOPEOPLE}. {NOWRITE}. Last light.")
P('B10a', "Close view: a stream of clear water runs over a piece of white linen and carries the dirt away; two hands wring it. {HANDS}: exactly two hands. Morning light.")
P('B10b', "On a dark path by night one man holds up a small clay lamp and walks on upright, and beside the path others laugh round a wine jar and turn their backs to him. {NOHALO}. {NOWRITE}. Medium-wide view.", 'I')
P('B11a', "{ALTARJ}, empty and cold under a night sky, in which the pale paths of many moons stand side by side from one horizon to the other. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')
P('B12a', "An old woman and an old man of Judah sit on a stone before their house, wrapped in one cloak, and look patiently toward the horizon, where the sun just rises. {TWO}. {NOHALO}. Seen half from behind. Medium-wide view.", 'I')
P('B13a', "{DANIEL_O}, walks slowly away from the river along a quiet path between reeds and palms, leaning on a plain staff, toward the evening light. {ONE}. {NOHALO}. Seen from behind. Wide view.")
P('B13b', "Portrait of the face of {DANIEL_O}, his eyes closed in peace, a faint, quiet smile, warm last sunlight on his wrinkles. {ONE}. {SPOKEN}. {NOHALO}. Dark background.")
P('B13c', "A wide, green, silent land with a river lies in the first, pure, golden light of a morning without clouds. {EMPTY}. {FORMLESS}. Very wide view.", 'I')

NOTES = [
 "Text: Daniel 11:2-6, 15-16, 19-21, 23, 27-28, 30-36, 40-42, 44-45 and 12:1-13, one beat per verse, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 11:1 (first year of Darius), 7-14, 17-18, 22, 24-26, 29, 37-39, 43 (more campaigns of the kings of the North and the South). Nothing is summed up.",
 "Speakers: LM the man dressed in linen, who speaks in s07e02d from 10:11 on (11:2 to 12:4, 12:7, 9-13); H1 one of the two others (12:6); DA Daniel, who tells the vision himself.",
 "Still ids: A = chapter 11, B = 12, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "DANIEL_O is the sheet of s07e02c, LINENMAN that of s07e02d. New sheet: REF-KING-OF-THE-NORTH.",
 "Interpretation: the text names no king, so the film names none. Many readers see Alexander, the Ptolemies and Seleucids and Antiochus IV in 11:3-35, and from 11:36 or 11:40 on partly a last enemy at the end of days. The film shows ONE man from 11:21 to 11:45, because the text itself goes on with 'the king'; it does not say who he is.",
 "11:31 the abomination of desolation stays covered under a cloth: the text does not describe it. 11:6 the king's daughter: shown as a grown woman of about twenty-five; her end is only an empty veil.",
 "12:1 Michael is seen from behind, without wings. 12:2 the dead rise clothed. 12:7 the oath 'by Him who lives forever': God is not shown. 12:11-12: the numbers are not explained.",
]
finish(ID, "Go On Your Way, Daniel", "Daniel 11-12 (selected verses)", C, B, VO, NOTES, ["Every spoken word is Scripture: verses from Daniel 11 and 12.", "The imagery is artistic interpretation."], d['style'], takes=2)
from collections import Counter
k = Counter(f"bdan{11 + 'AB'.index(s['id'][0])}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(k) == {b['id'] for b in author._beats}, set(k) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / k[b['id']] <= 18: print('  words per picture', b['id'], w, k[b['id']])
