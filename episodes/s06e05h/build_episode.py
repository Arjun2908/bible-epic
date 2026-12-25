#!/usr/bin/env python3
"""Builds episodes/s06e05h/episode.json (Lamentations, selected verses). Run from the repo root. Paintings unit: no clips."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e05h'; w = L('s06e05c'); g = L('s06e05d')
C = {
 'ZION': {"name": "the city as a widow", "ref": "refs/REF-ZION-WIDOW.jpg", "voice": "af_sarah -1",
  "desc": "the city of Jerusalem pictured as a widow, a tall, once queenly Judean woman of about fifty-five with olive-brown skin, a broad, noble, tear-worn face with a strong straight nose, dark circles round large grey-brown eyes and loose, tangled, grey-streaked black hair under a torn black shawl, wearing an ankle-length, long-sleeved, high-necked, dusty black wool dress with a frayed remnant of old gold embroidery at the hem, no jewellery"},
 'MAN': {"name": "the man who has seen affliction", "ref": "refs/REF-LAMENTATIONS-MAN.jpg", "voice": "am_echo -2",
  "desc": "the man who has seen affliction, a gaunt, big-boned Judean man of about fifty-five with weathered olive-brown skin, a square, furrowed face with a heavy brow, a broad, flat nose and tired, light-brown eyes, a high bald forehead with short, matted, ash-grey hair at the sides and a rough, short, wide grey beard, wearing a torn, knee-length tunic of coarse dark-brown sackcloth with a rope belt, barefoot, dusty with ash"}}
B = {k: w['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JUDAH', 'BABSOL', 'EXILESJ', 'JERU']}
B.update({
 "RUIN": "the burnt ruins of Jerusalem: broken walls of pale limestone black with soot, fallen roof beams, heaps of rubble and drifting ash on a hill; no arches, no columns, no domes",
 "RUINBG": "Behind there is only a broken, soot-blackened limestone wall, out of focus",
 "STREET": "a deserted street between burnt, roofless limestone houses, full of rubble and ash",
 "TRUIN": "the burnt temple hill: a wide, broken stone pavement with blackened blocks and ash, grass growing between the stones",
 "THIN": "thin, exhausted people of Judah in torn, dusty wool clothes of brown, grey and dull red, fully dressed",
})
VO = {"ZI": "af_sarah -1", "MA": "am_echo -2", "PB": "am_onyx -1", "PE": "am_eric"}
n = 0
def say(ch, x, y, who):      # the poems have hardly any quotation marks: the voice is given for each passage; words inside double quotation marks may go to another voice
    global n
    for v in range(x, y + 1):
        segs = []; inq = False
        for part in re.split('([“”])', bsb.verse('LAM', ch, v)):
            if part in '“”' and part: inq = part == '“'
            elif part.strip(): segs.append({"sp": 'PB' if inq and (ch, v) == (2, 15) else who, "text": part.strip()}); n += len(part.split())
        author._beats.append({"id": f"blam{ch}_{v:02d}", "ref": {"book": 'LAM', "ch": ch, "v": [v, v]}, "segs": segs})
for a in [(1, 1, 5, 'N'), (1, 12, 12, 'ZI'), (1, 16, 16, 'ZI'), (1, 18, 18, 'ZI'), (1, 20, 20, 'ZI'), (2, 5, 5, 'N'), (2, 10, 10, 'N'), (2, 11, 11, 'MA'), (2, 13, 13, 'MA'), (2, 15, 15, 'N'), (2, 18, 19, 'N'), (3, 1, 9, 'MA'), (3, 17, 26, 'MA'), (3, 31, 33, 'MA'), (3, 40, 42, 'MA'), (3, 55, 58, 'MA'),
          (4, 1, 5, 'N'), (4, 11, 12, 'N'), (5, 1, 5, 'PE'), (5, 14, 22, 'PE')]: say(*a)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
for k, r in [('ZION', 'REF-ZION-WIDOW'), ('MAN', 'REF-LAMENTATIONS-MAN')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: chapter 1, how lonely lies the city
P('A01a', "{EMPTY}. {RUIN}, under a grey, silent sky, thin smoke from a few last embers. Very wide view.")
P('A01b', "{ZION}, sits alone on the ground on a broken threshold before a burnt wall, her hands open in her lap. {ONE}. {NOHALO}. Medium-wide view.")
P('A02a', "Night, moonlight: close view of {ZION}, weeping without a sound, tears on her cheeks, her torn shawl drawn round her. {ONE}. {NOHALO}. Dark ruins behind, out of focus.")
P('A02b', "Night: {ZION}, seen from behind, stretches out one hand after three well-dressed figures who walk away from her down a dark road without looking back. {FOUR}. Wide view.")
P('A03a', "A long line of {EXILESJ}, walks along an endless, dusty road through a flat, foreign land, led by {BABSOL}, on both sides. {NOBLOOD}. Wide view.")
P('A03b', "By a wide, brown river under strange palm trees sits a tired family of {EXILESJ}, a father, a mother and two children, on their bundles, and looks at the ground. {FOUR}. {GRAVE}. Evening. Medium view.")
P('A04a', "{EMPTY}. A broad old road leads up to a burnt city gate; grass grows between its stones and the wooden gate hangs broken. No one on the road. Wide view.")
P('A04b', "Before a broken wall an old priest in a torn white linen robe sits on a stone with his head bowed and two young women in grey dresses lean on each other in grief. {THREE}. {GRAVE}. Medium view.")
P('A05a', "In a looted room {BABSOL}, three of them, sit at their ease on mats and drink from fine silver cups; through the broken door behind them captives are led past. Medium-wide view.")
P('A05b', "Close view of a little girl and her brother in dusty clothes, holding each other's hands tightly among the legs of grown people on a road, looking back over their shoulders. {TWO} faces are seen. {GRAVE}.")
P('A12a', "{ZION}, sits at the edge of a road and lifts her face and one hand to travellers in clean cloaks who ride past on donkeys without stopping. {NOHALO}. Medium-wide view.")
P('A12b', "Close view of {ZION}, looking straight at us, her eyes full of tears, a question on her lips. {ONE}. {NOHALO}. {RUINBG}.")
P('A16a', "{ZION}, kneels in the ash and bends over two empty, small sandals of a child that lie in her hands. {ONE}. {RUINBG}. Medium-close view.")
P('A16b', "A mother of about thirty in a torn brown dress stands at a broken gate and stretches out both arms after her two children, who are led away far down the road by {BABSOL}. {NOBLOOD}. Wide view.")
P('A18a', "{ZION}, stands upright before a broken wall, one hand flat on her breast, and speaks with lowered eyes, honest and ashamed. {ONE}. {NOHALO}. Medium view.")
P('A18b', "Seen from the ruined wall: far away, small, a long line of young men and women of Judah is led off into a red evening. Wide view.")
P('A20a', "Night: {ZION}, crouches bent over, both arms pressed round herself, on a stone floor; cold moonlight through a broken roof. {ONE}. Medium view from above.")

# ===== B: chapter 2
P('B05a', "{EMPTY}. Night inside the ancient hill city: a plain, square, flat-roofed palace of big limestone blocks with cedar beams stands in huge, dark-red flames, its flat roof falling in; low, flat-roofed stone houses round it. No towers, no battlements, no arches, no castle. No people. Medium-wide view.")
P('B05b', "Close view: a heavy, broken roof beam still glows in the ash beside a charred cedar panel and a fallen stone. {NOPEOPLE}. {NOWRITE}.")
P('B10a', "Six old, white-bearded elders in rough, dark sackcloth sit side by side on the ground before a broken wall, ash on their heads, in utter silence. Exactly six men. {GRAVE}. Wide view.")
P('B10b', "Three young women in torn grey and dull-red dresses kneel in the ash, their foreheads bowed to the ground, their loose dark hair over their faces. {THREE}. Medium view.")
P('B11a', "{MAN}, leans with one hand against a sooty wall and weeps, the other hand over his eyes. {ONE}. {NOHALO}. Medium view.")
P('B11b', "In {STREET}, a thin mother sits against a wall and holds a weak little child with closed eyes in her lap; an older boy lies with his head against her knee. {THREE}. {GRAVE}. {NOBLOOD}. Medium view.")
P('B13a', "{MAN}, on the left, kneels before {ZION}, on the right, who sits in the ash, and looks up to her helplessly with open, empty hands. {TWO}. {NOHALO}. {RUINBG}. Medium view.")
P('B13b', "{EMPTY}. A dark, bottomless, heaving sea under black clouds from edge to edge. No ship. Very wide view.")
P('B15a', "On a road before the burnt city five travellers in good cloaks have stopped, clap their hands, laugh and point at the ruins. Exactly five people. Medium-wide view.")
P('B15b', "Painted as a memory in golden evening light: {JERU}, whole and splendid on its hill among green gardens. {NOPEOPLE}. Wide view.")
P('B18a', "Close view: rainwater runs like tears down over the soot-black stones of a broken city wall. {NOPEOPLE}. {NOWRITE}.")
P('B18b', "{THIN}, about twelve of them, stand close together before a huge broken wall and cry out with lifted faces to a dark sky. {NOHALO}. Wide view.")
P('B19a', "Deep night, first watch: a woman of about thirty in a dull-red dress kneels alone among ruins under a sky full of small stars and lifts both empty hands. {ONE}. {NOHALO}. Wide view.")
P('B19b', "Close view: clear water is poured out of a plain clay bowl onto dry, black ash. {HANDS}: exactly two hands. {NOWRITE}.")
P('B19c', "At the corner of {STREET}, three thin children sit close together, one asleep with its head on another's shoulder. {THREE}. {GRAVE}. {NOBLOOD}. Medium view.")

# ===== C: chapter 3, the man who has seen affliction
P('C01a', "{MAN}, sits on a fallen block in the middle of {TRUIN}, bent, and lifts his head to us. {ONE}. {NOHALO}. Grey light. Medium-wide view.")
P('C02a', "{MAN}, seen from behind, small, gropes his way with one outstretched hand into deep darkness. {ONE}. Wide view.")
P('C03a', "{MAN}, bent under a sudden storm of dust, shields his face with one arm; it is the same grey place, the same road as before. {ONE}. Medium view.")
P('C04a', "Close view of the worn, bony hands and forearms of {MAN}, the skin dry and cracked, lying on coarse dark-brown sackcloth. {HANDS}: exactly two hands. {NOBLOOD}.")
P('C05a', "{MAN}, stands in a narrow ring of high, dark rock walls that lean in on him from all sides. {ONE}. Seen from above. Wide view.")
P('C06a', "{MAN}, sits in the corner of a pitch-dark stone chamber; only his face is lit by one thin, grey strip of light. {ONE}. Medium view.")
P('C07a', "Close view: a heavy, dull iron chain lies round the ankle and the bare foot of a man on a stone floor. {NOBLOOD}. No face is seen.")
P('C08a', "{MAN}, cries out with his head thrown back and both fists against a high, blind stone wall. {ONE}. {NOHALO}. Medium view.")
P('C09a', "{EMPTY}. A narrow, winding path among cliffs ends at a wall of big, smoothly cut stone blocks. Dusk. Wide view.")
P('C17a', "{MAN}, sits by a cold, burnt-out hearth in a roofless house and turns an old, empty clay cup in his hands. {ONE}. {RUINBG}. Medium view.")
P('C18a', "Close view of {MAN}, his eyes dull and without hope, ash in his beard. {ONE}. {NOHALO}. {RUINBG}.")
P('C19a', "Close view: a sprig of grey-green wormwood lies beside a small clay bowl of dark, bitter liquid on a stone. {NOPEOPLE}. {NOWRITE}.")
P('C20a', "{MAN}, lies on his side on the bare ground at night, his arm under his head, his eyes open. {ONE}. Moonlight. Medium view.")
P('C21a', "Close view of {MAN}, as he slowly lifts his head from his hands: a first, small light comes into his eyes. {ONE}. {NOHALO}. The very first grey of morning behind him.")
P('C22a', "{EMPTY}. A tiny, pale-green plant with one white flower has grown up out of black ash between two burnt stones, dew on its leaves, in the first light. Very close view.")
P('C23a', "{EMPTY}. A great, clear, golden dawn breaks over the dark ruins of the city and the hills; the whole eastern sky is full of light. {FORMLESS}. No sun disc. Very wide view.")
P('C23b', "{MAN}, stands on a broken wall, seen from the side, his face in the golden morning light, breathing deeply. {ONE}. {NOHALO}. Medium-wide view.")
P('C24a', "Close view of {MAN}, his eyes closed, one hand on his breast, a deep peace on his tired face, golden light on it. {ONE}. {NOHALO}.")
P('C25a', "{MAN}, kneels in {STREET}, and gives a thin little boy water to drink from a clay cup, supporting his head. {TWO}. Morning light. Medium view.", 'I')
P('C26a', "{MAN}, sits quietly on a stone among the ruins with folded hands and looks toward the bright east, waiting. {ONE}. {NOHALO}. Seen from behind and the side. Wide view.")
P('C31a', "A father of Judah in a brown tunic lifts his weeping small son from the ash up into his arms and holds him close. {TWO}. Warm light. {RUINBG}. Medium-close view.", 'I')
P('C32a', "{EMPTY}. After a thunderstorm warm sunlight breaks through dark clouds over wet, green hills; the last rain falls far away. Wide view.")
P('C33a', "Close view: the wrinkled hand of an old man rests gently on the hair of a sleeping child wrapped in a brown wool cloth. Only the hand and the child are seen. Soft morning light.", 'I')
P('C40a', "{MAN}, and about ten {THIN}, sit in a circle on the ground among ruins and look at one another honestly, one old man with his hand on his breast. {GRAVE}. {NOHALO}. Medium-wide view.")
P('C41a', "Nine {THIN}, stand close together in {TRUIN}, seen from the front, both hands of each held low before the chest, palms open upward like empty bowls, their eyes lifted to a high, pale sky. No arm is stretched out. {NOHALO}. Medium-wide view.")
P('C42a', "Close view of the bowed heads of four {THIN}, praying with closed eyes, tears on one cheek. {FOUR}. {GRAVE}.")
P('C55a', "Seen from the bottom of a deep, dark, round pit: far above a small circle of pale sky; {MAN}, stands at the bottom, seen from behind, and calls upward. {ONE}. {NOHALO}.")
P('C56a', "Close view of the lifted face of {MAN}, in the dark pit, mud on his cheeks, listening with held breath; soft light falls on him from far above. {ONE}. {FORMLESS}. {NOHALO}.")
P('C57a', "Close view of {MAN}, in the dark pit, his eyes closed, all fear gone from his face, his shoulders sunk in relief; soft light from far above. {ONE}. {FORMLESS}. {NOHALO}.")
P('C58a', "A strong hand from above holds the wrist of {MAN}, and draws him up over the stone edge of a dark pit into bright daylight. Only the hand and forearm of the helper are seen, in a plain brown sleeve. Medium view.")

# ===== D: chapter 4
P('D01a', "Close view: big, finely cut stones and a dull, tarnished piece of beaten gold lie in the ash at a street corner. {NOPEOPLE}. {NOWRITE}.")
P('D02a', "Close view: a row of plain, cracked clay jars stands in rubble; one lies broken. {NOPEOPLE}. {NOWRITE}. Grey light.")
P('D03a', "Dusk: a lean grey jackal lies in the ruins of a house and suckles her two small pups. {NOPEOPLE}. Medium view.")
P('D04a', "A thin little girl of about six holds an empty clay bowl out with both hands, looking up at someone who is not there. {ONE}. {STREET}. Medium view.")
P('D05a', "A once rich woman of about forty in a filthy, torn crimson robe crouches on an ash heap and warms her hands at a few embers. {ONE}. {RUINBG}. Medium view.")
P('D11a', "{EMPTY}. Night: the whole city hill of Jerusalem is one single huge fire, its glow on the clouds, seen from a far hill. Very wide view.")
P('D12a', "In distant lands: three kings of different peoples, a dark-skinned king in a yellow robe, a bearded king in a blue robe and an old king in a green robe, listen in disbelief to a dusty messenger. {FOUR}. {GRAVE}. A plain wall behind. Medium view.")

# ===== E: chapter 5, remember, O LORD
P('E01a', "{THIN}, about fifteen of them, old and young, kneel close together in {TRUIN}, in evening light. {NOHALO}. Wide view.")
P('E02a', "A family of Judah with a small bundle stands outside its own house, in whose doorway a strange man in a foreign, fringed robe leans with folded arms. {GRAVE}. Medium-wide view.")
P('E03a', "A widow of about thirty-five in a black shawl walks along {STREET}, three children holding on to her dress. {FOUR}. {GRAVE}. Medium view.")
P('E04a', "Close view: a thin hand lays a small piece of silver into the hand of a soldier in a dull-red sleeve beside a clay jar of water and a bundle of firewood. {HANDS}: exactly two hands. {NOWRITE}.")
P('E05a', "Exhausted men of Judah with heavy loads of wood on their necks are driven along a dusty road by {BABSOL}. {NOBLOOD}. {GRAVE}. Wide view.")
P('E14a', "{EMPTY}. A square, roofless gateway of an old city with one straight stone beam over it; the two long stone benches along its walls, where the elders used to sit, are empty; dry leaves blow over them, a broken wooden lyre leans against the wall. No arch. Medium-wide view.")
P('E15a', "Close view: a small round tambourine lies torn in the dust among ash. {NOPEOPLE}. {NOWRITE}.")
P('E16a', "Close view: a plain golden circlet lies in the ash between broken stones. {NOPEOPLE}. {NOWRITE}.")
P('E17a', "Close view of the dim, tired eyes of an old woman of Judah with a wrinkled face under a grey linen scarf. {ONE}. {GRAVE}.")
P('E18a', "{TRUIN}, at dusk; two small red foxes run across the broken stones. {NOPEOPLE}. Wide view.")
P('E19a', "{EMPTY}. An immense, clear night sky with countless small stars over the tiny, dark ruins of the city, a soft, high, golden brightness above all the stars. {FORMLESS}. Very wide view.")
P('E20a', "{MAN}, and {ZION}, kneel side by side in the ash, seen from behind, and look up into the great night sky. {TWO}. {NOHALO}. Wide view.")
P('E21a', "{THIN}, seen from behind, stand hand in hand on the broken wall and look toward a narrow, golden strip of light at the horizon. {NOHALO}. Wide view.")
P('E22a', "Close view of {ZION}, her face lifted, tears on it, silent and waiting for an answer; faint golden light on her brow. {ONE}. {NOHALO}. Dark behind.")

NOTES = [
 "Text: selected whole verses of Lamentations, one beat per verse, cut from the BSB by program: 1:1-5, 1:12, 1:16, 1:18, 1:20, 2:5, 2:10-11, 2:13, 2:15, 2:18-19, 3:1-9, 3:17-26, 3:31-33, 3:40-42, 3:55-58, 4:1-5, 4:11-12, 5:1-5, 5:14-22. All other verses are left out. The local BSB snapshot has no Lamentations 2:1: it could not be used.",
 "Speakers: N narrator (the poet); ZI the city, where she speaks herself (1:12-20); MA the man of chapter 3, and the 'I' of 2:11-13; PB those who pass by (2:15); PE the people (chapter 5).",
 "The book names no author. Jewish and Christian tradition give it to Jeremiah; the film does not decide this: the man of 3:1 is an unnamed survivor who does not look like the JEREMIAH of s06e05d. The city is painted as a widow because 1:1 calls her so.",
 "Verses about God as an enemy (2:5, 3:1-9) are spoken as written; God is never pictured. 2:20 and 4:10 (mothers and their children) are not among the verses chosen. No body is shown. The film ends with 5:22 as the book does, without softening it; the last picture is a waiting face.",
 "Still ids: A = chapter 1, B = 2, C = 3, D = 4, E = 5, then verse and letter. Paintings unit: no clips. Tags: T from the text, I inferred, D dramatized.",
]
finish(ID, "Great Is Your Faithfulness", "Lamentations 1-5", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Lamentations.", "The imagery is artistic interpretation."], g['style'].replace('in the days of King Josiah and his sons', 'after the fall of Jerusalem'), takes=2)
