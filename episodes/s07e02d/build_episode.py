#!/usr/bin/env python3
"""Builds episodes/s07e02d/episode.json (Daniel 8-10, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e02d'; o = L('s07e02c'); k = L('s06e02e')
C = {'DANIEL_O': o['characters']['DANIEL_O'], 'GABRIEL': L('s08e01a')['characters']['GABRIEL'],
 'LINENMAN': {"name": "the man dressed in linen", "ref": "refs/REF-MAN-IN-LINEN.jpg", "voice": "bm_lewis 1",
  "desc": "the man dressed in linen whom Daniel saw at the Tigris: a tall, majestic man in an ankle-length, long-sleeved robe of radiant white linen with a wide belt of fine, bright gold round his waist; his skin glows warm and golden like a clear, sunlit, golden-yellow gemstone, his beardless face shines evenly with a bright golden-white light in which eyes, nose and mouth can clearly be seen, he has living human eyes with dark pupils and flame-coloured amber irises, short, white-shining hair, and his forearms, hands and bare feet gleam like polished bronze; no wings, no halo, no crown, no sparks, no weapon"},
 'RAM': {"name": "the ram with two horns", "ref": "refs/REF-RAM-DANIEL.jpg", "voice": "",
  "desc": "a gigantic, powerful ram with a thick, shaggy, dark-brown fleece, a broad, heavy head and exactly two long, strong, slightly curved, upright, ivory-coloured horns, one clearly longer than the other"},
 'GOAT': {"name": "the goat with one horn", "ref": "refs/REF-GOAT-DANIEL.jpg", "voice": "",
  "desc": "a gigantic, lean, very fast male goat with long, shaggy, black-grey hair, a pointed beard, burning yellow goat's eyes and only one single, huge, straight, dark horn, that stands exactly in the middle of the forehead between the eyes; no other horns"}}
B = {x: k['blocks'][x] for x in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JERU']}
B.update({
 "VISION": "Painted as a vision: a wide, strange, silent plain under a dark, copper-coloured sky, the edges of the picture lost in haze",
 "SUSA": "the citadel of Susa: a high, plain, flat-topped fortress of pale brown brick above a wide, straight, dark canal with reeds; no domes, no arches, no towers with points",
 "ROOMO": "a plain, quiet upper room in Babylon with walls of pale brown mud brick, a wooden table, a stool and one open window opening toward the evening sky",
 "TIGRIS": "the bank of a very broad, calm, brown-green river, the Tigris, with reeds, sand and a few date palms under a wide morning sky",
 "RUIN": "the ruins of Jerusalem: broken walls, fallen, fire-blackened, squared golden stones, weeds and thorns on a bare hill",
 "EXILES": "exiled Judeans, tired men, women and old people with olive skin in plain wool tunics and dresses of cream, brown and faded blue",
 "DSACK": "Daniel, a slender Judean man of about eighty with a long, oval, finely wrinkled face, a high forehead, short snow-white hair, a short, trimmed snow-white beard and a small mole on his left cheek, wearing only a coarse, dark-brown sackcloth robe, grey ash on his hair",
 "SPOKEN": "Only one head and one pair of shoulders in the picture; no full figure anywhere",
 "COMPAN": "four Judean and Babylonian men between twenty-five and forty in brown and grey tunics",
 "HOLY1": "a tall, still, long-robed figure of plain white light like a soft flame of a lamp, without a face and without wings",
})
VO = {"DA": "am_michael -1", "GB": "bm_george", "H1": "am_echo", "H2": "am_eric", "VU": "am_onyx -1", "LM": "bm_lewis 1"}
def part(ch, x, y, sp={}): beats([('DAN', ch, x, y)], {('DAN', ch, v): w for v, w in sp.items()})
part(8, 1, 10); part(8, 13, 17, {13: 'H1', 14: 'H2', 16: 'VU', 17: 'GB'})
part(8, 18, 22, {19: 'GB', 20: 'GB', 21: 'GB', 22: 'GB'})
def say(ch, v, who):      # a verse from the middle of a speech
    x = bsb.verse('DAN', ch, v).replace('“', '').replace('”', '').strip(); author._beats.append({"id": f"bdan{ch}_{v:02d}", "ref": {"book": 'DAN', "ch": ch, "v": [v, v]}, "segs": [{"sp": who, "text": x}]})
say(8, 26, 'GB'); part(8, 27, 27)
part(9, 1, 5, {4: 'DA', 5: 'DA'}); [say(9, v, 'DA') for v in (17, 18, 19)]
part(9, 20, 27, {v: 'GB' for v in range(22, 28)})
part(10, 1, 14, {v: 'LM' for v in range(11, 15)}); part(10, 18, 19, {19: ['LM', 'LM', 'DA']})
for b in author._beats:      # Daniel tells his visions himself; only 10:1 speaks of him in the third person
    if b['id'] != 'bdan10_01':
        for s in b['segs']: s['sp'] = 'DA' if s['sp'] == 'N' else s['sp']
print(sum(len(s['text'].split()) for b in author._beats for s in b['segs']), 'words,', len(author._beats), 'beats')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-MAN-IN-LINEN', "Character reference sheet of {LINENMAN}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", refs=[])
REF('REF-RAM-DANIEL', "Animal reference painting of {RAM}: the whole animal stands in side view, completely inside the picture, its head turned a little toward us, so that both horns can be seen clearly. Exactly one animal, exactly two horns. {SHEETBG}.", refs=[])
REF('REF-GOAT-DANIEL', "Animal reference painting of {GOAT}: the whole animal stands in side view, completely inside the picture, its head turned a little toward us, so that the one horn in the middle of its forehead can be seen clearly. Exactly one animal, exactly one horn. {SHEETBG}.", refs=[])

# ===== A: chapter 8
P('A01a', "Night in {ROOMO}: {DANIEL_O}, sits at the table before a small, open clay oil lamp and has lifted his head, startled, his eyes wide open, looking into the dark. {ONE}. {NOWRITE}. {NOHALO}. Medium view.")
P('A02a', "{SUSA}, in strange, golden-brown twilight, mirrored in the still, dark water. {NOPEOPLE}. {NOWRITE}. Very wide view.")
P('A02b', "Seen from behind, {DANIEL_O}, small and alone, stands on the bank of a wide, straight, dark canal and looks across to {SUSA}. {ONE}. {NOHALO}. Wide view.")
P('A03a', "{VISION}. Beside a dark, straight canal stands {RAM}, motionless, black against the light. {NOPEOPLE}. Exactly one animal. Wide view.")
P('A03b', "Close view of the head of {RAM}, seen from the front, its two horns of unequal length rising high against a copper-coloured sky. Exactly two horns. {NOPEOPLE}.")
P('A04a', "{VISION}. {RAM}, charges at full speed toward the left with lowered head, earth flying under its hooves, and small, scattered wild animals flee before it in all directions. {NOPEOPLE}. {NOBLOOD}. Wide view.")
P('A04b', "{RAM}, stands proud and alone on a hilltop above a wide, empty land, seen from below. Exactly one animal. {NOPEOPLE}. Dark, copper-coloured sky. Wide view.", 'I')
P('A05a', "{VISION}. Far on the horizon {GOAT}, comes racing at tremendous speed high over the plain, its four hooves do not touch the ground, its long hair streams in the wind; its shadow flies below it over the earth. Exactly one animal, one single horn. {NOPEOPLE}. Very wide view.")
P('A05b', "Close view of the head of {GOAT}, seen half from the front, the one huge horn in the middle of its forehead, its eyes burning. Exactly one horn. {NOPEOPLE}. Copper-coloured sky.")
P('A06a', "{VISION}. On the left beside a dark canal stands {RAM}, with lowered head; from the right {GOAT}, rushes toward it. Exactly two animals: one with two horns, one with a single horn. {NOPEOPLE}. Wide view.")
P('A07a', "The moment of the clash: {GOAT}, on the right, strikes with its single horn against the head of {RAM}, on the left; splinters of broken horn fly through the air. Exactly two animals. {NOBLOOD}. {NOPEOPLE}. Medium-wide view.")
P('A07b', "In churned-up dust on a dark plain lie two broken, ivory-coloured horns, one longer than the other. Nothing else. {NOPEOPLE}. {NOBLOOD}. Close view.", 'I')
P('A08a', "Close view: the head of a black-grey, shaggy goat whose one huge horn is broken off to a short stump in the middle of its forehead, its yellow eyes staring. No other horns. {NOBLOOD}. {NOPEOPLE}. Dark, stormy sky.")
P('A08b', "The head of a black-grey, shaggy goat, seen from the front, with exactly four strong, dark horns: two on the left side bending outward to the left, two on the right side bending outward to the right; four strips of storm cloud fly apart behind it. Exactly four horns. {NOPEOPLE}.")
P('A09a', "Very close view of the tip of one thick, dark goat's horn, out of which one small, new, thin, sharp horn grows upward. {NOPEOPLE}. Dark, copper-coloured sky.")
P('A09b', "One single, monstrous, dark horn rises like a mountain out of the earth, high over a small, green, hilly land with a tiny city on a hill; its long shadow falls over the land. {NOPEOPLE}. Very wide view.")
P('A10a', "The tip of one gigantic, dark horn reaches up into a night sky full of stars; round it several stars fall like quiet sparks down toward the dark earth. {NOPEOPLE}. Very wide view.")
P('A13a', "High above dark clouds stand two {HOLY1}, turned toward each other. Exactly two figures. {NOPEOPLE} but these. The whole picture is only light and cloud from edge to edge: no earth, no ground, no spectators. Wide view.")
P('A13b', "Before the ruin of a holy place: an altar of rough stones, cold and overturned, its embers scattered and grey, trampled by many feet; thin rain. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}. Medium view.")
P('A14a', "One and the same quiet, stony hill with a small stone altar on it, seen in half evening and half morning light: on the left the last red of the evening, on the right the first gold of the morning. {EMPTY}. {NOWRITE}. Very wide view.", 'I')
P('A15a', "On the bank of the canal: {DANIEL_O}, on the left, steps back in alarm; before him on the right stands, seen from behind, the tall figure of a man in a softly shining white robe with dark hair to his neck. {TWO}. {NOHALO}. No wings. Medium-wide view.")
P('A16a', "Between the two banks of a wide, dark canal, above the still water, there is one clear, calm brightness in the air, that is mirrored in the water. {FORMLESS}. {NOPEOPLE}. Wide view.")
P('A17a', "{DANIEL_O}, lies on his face on the sandy ground, his arms stretched out before him; before him stand only the bare feet and the hem of a softly shining white robe. No other person is seen. {NOHALO}. Medium view.")
P('A18a', "{GABRIEL}, bends down and helps {DANIEL_O}, up from the ground with both hands; the old man looks up at him, trembling. {TWO}. {NOHALO}. No wings. Dark canal behind. Medium view.")
P('A19a', "Portrait of the face of {GABRIEL}, speaking gravely, looking a little past us. {ONE}. {SPOKEN}. {NOHALO}. Dark, copper-coloured sky behind.")
P('A20a', "Two kings in the dress of the Medes and Persians, bearded men in long-sleeved, ankle-length, richly bordered robes of dark red and blue with high, plain felt caps, stand side by side on a terrace of brown brick, one a head taller than the other; behind them stand rows of archers. {NOWRITE}. {GRAVE}. Medium-wide view.")
P('A21a', "A young, beardless Greek king with short, wavy, fair-brown hair, in a plain bronze breastplate and a purple cloak, rides on a black horse at the head of a countless army with long spears toward the rising sun. {NOBLOOD}. {NOWRITE}. Wide view.")
P('A22a', "Four empty, heavy royal chairs of dark wood stand far apart from one another on a bare, windy plain under a stormy sky, each turned in another direction; between them on the ground lies one broken, golden crown. Exactly four chairs. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')
P('A26a', "Close view: the old hands of a man press a small, plain, unmarked lump of brown clay onto the cord round a rolled scroll. {HANDS}: exactly two hands. {NOWRITE}. Warm lamp light.")
P('A27a', "{DANIEL_O}, lies ill and exhausted on a low bed under a brown wool blanket in {ROOMO}, his face hollow, his eyes open. {ONE}. {NOHALO}. Grey morning light. Medium view.")
P('A27b', "{DANIEL_O}, walks slowly and lost in thought through a long passage of plain brown brick, a rolled scroll under his arm, past two bowing scribes. {THREE}: three men. {NOWRITE}. {NOHALO}. Medium-wide view.")

# ===== B: chapter 9
P('B01a', "Evening over Babylon: a vast city of brown brick with a wide river, long walls and date palms; soldiers in long-sleeved Persian tunics stand guard on the wall. {NOWRITE}. Very wide view.")
P('B02a', "In {ROOMO}: {DANIEL_O}, bends deeply moved over a long, unrolled leather scroll, whose surface is turned away from us; other rolled scrolls lie beside him. {ONE}. {NOWRITE}. {NOHALO}. Medium view.")
P('B02b', "{RUIN}. {EMPTY}. Late, red light. Very wide view.")
P('B03a', "{DSACK}, kneels on the brick floor of {ROOMO}, and bows deeply before the open window. {ONE}. {NOHALO}. Medium view.")
P('B03b', "Close view: two old hands let fine, grey ash run over a bowed, white-haired head. {HANDS}, and the crown of the head: exactly two hands. {NOWRITE}. Dark background.")
P('B04a', "Portrait of the face of {DSACK}, praying with closed eyes and wet cheeks. {ONE}. {SPOKEN}. {NOHALO}. Dark background.")
P('B05a', "Memory in dim, smoky light: Jerusalem's people of an earlier day dance and feast before a carved wooden post on a hill, while an old prophet in a brown cloak stands apart and weeps. {NOWRITE}. Wide view.", 'I')
P('B05b', "Seen from behind, a long column of {EXILES}, with bundles walks through a dusty, foreign plain toward a far brown city, guarded by riders with spears. {GRAVE}. {NOBLOOD}. Very wide view.")
P('B17a', "{RUIN}; on the bare rock platform of the destroyed temple stand only two broken stumps of bronze pillars, and one soft beam of morning light falls on it. {EMPTY}. {FORMLESS}. Wide view.")
P('B18a', "{DSACK}, kneels at the open window and stretches out both arms toward the far horizon in the west. {ONE}. {NOHALO}. Seen half from behind. Evening sky. Medium view.")
P('B18b', "Inside {RUIN}, one small, barefoot girl in a torn cream dress sits on a fallen stone before a burnt doorway. {ONE}. Grey light. Medium view.", 'I')
P('B19a', "Close view of the old, folded, trembling hands of a man in coarse brown sackcloth sleeves, pressed against the wooden sill of a window, last sunlight on them. {HANDS}: exactly two hands.")
P('B20a', "{DSACK}, lies on his knees with his forehead on the floor of a dim room. {ONE}. {NOHALO}. One narrow strip of evening light lies on the floor. Medium view.")
P('B21a', "High over a wide, dark-golden evening land with a brown river {GABRIEL}, flies swiftly down from bright clouds, upright, his white robe streaming behind him. {ONE}. No wings. {NOHALO}. Very wide view.")
P('B21b', "In {ROOMO}, now filled with clear, soft light, {GABRIEL}, stands before {DSACK}, who kneels and looks up at him. {TWO}. {NOHALO}. No wings. Medium view.")
P('B22a', "{GABRIEL}, sits on a stool opposite {DSACK}, and speaks to him gently, one open hand held out. {TWO}. {NOHALO}. {NOWRITE}. A plain brown brick wall behind. Medium view.")
P('B23a', "Close view: the smooth hand of a man from a white, shining sleeve rests lightly on the old, bent shoulder of a man in brown sackcloth. {HANDS}: exactly one hand. Soft light.", 'I')
P('B24a', "Close view: on a table stand many small, smooth, grey stones in rows, seven in the front row; the shadow of a hand lies over them. {NOPEOPLE}. {NOWRITE}. Low lamp light.", 'I')
P('B24b', "Close view: out of a plain, curved ram's horn a thin stream of clear, golden olive oil flows onto a smooth, square stone; soft morning light. {NOPEOPLE}. {NOWRITE}.", 'I')
P('B25a', "Men and women of Judah rebuild a city wall and a street of new, pale stone houses on a hill; some carry stones, others keep watch with spears and look anxiously into the distance. A deep ditch runs before the wall. {NOBLOOD}. Wide view.")
P('B26a', "A plain, curved ram's horn lies overturned on bare stone in the dark, the last oil has run out of it; beside it one small clay oil lamp has just gone out, a thin thread of smoke rises from it. {NOPEOPLE}. {NOWRITE}. Close view.", 'I')
P('B26b', "A dark, countless army pours over the hills like a flood of black water toward a small, golden walled city on its hill; lightning clouds stand above it. {NOBLOOD}. {NOWRITE}. Very wide view.")
P('B27a', "A large, square altar of field stones stands cold and empty under a black sky, without fire and without smoke; far on the horizon there is one narrow, bright strip of dawn. {EMPTY}. {NOWRITE}. Wide view.")

# ===== D: chapter 10
P('D01a', "In a palace room of brown brick {DANIEL_O}, very old, stands at a window, and two Persian officials in long-sleeved red robes and felt caps bow and speak to him. {THREE}: three men. {NOWRITE}. {NOHALO}. Medium view.")
P('D02a', "{DANIEL_O}, sits alone on the floor of {ROOMO}, his head leaning against the wall, his eyes full of grief. {ONE}. {NOHALO}. Dim light. Medium view.")
P('D03a', "On a table stand untouched: a dish of roasted meat, a cup of dark wine and a small flask of oil; an old man in a blue robe sits far behind it with his back to us and looks out of the window. {ONE}. {NOWRITE}. Close view of the table.")
P('D04a', "On {TIGRIS}, stands {DANIEL_O}, leaning on a plain staff, and a little behind him {COMPAN}. Exactly five men. {NOHALO}. Wide view.")
P('D05a', "Over the calm, wide river Tigris stands {LINENMAN}, high above the shimmering water, bright against a dark blue-grey morning sky. {ONE}. {NOHALO}. Wide view.")
P('D05b', "Close view of a wide belt of fine, bright, plain gold round a robe of radiant white linen, a hand of polished-bronze colour beside it. No face. {NOWRITE}.")
P('D06a', "Portrait of the face of {LINENMAN}, looking straight at us, awe-inspiring and calm. {ONE}. {SPOKEN}. {NOHALO}. Dark blue-grey sky behind.")
P('D06b', "The arms and feet of {LINENMAN}, seen from the chest down: hands and bare feet gleam like polished bronze below a robe of white linen, over dark, shining water. No face in the picture. {NOHALO}. Medium close view.")
P('D07a', "{COMPAN}, run away in blind terror through high reeds and hide behind a sandbank, holding their arms over their heads. {FOUR}: four men. {NOBLOOD}. Medium-wide view.")
P('D08a', "{DANIEL_O}, alone on the sandy bank, deathly pale, sinks to his knees and holds on to his staff; bright white light falls on him from outside the picture on the right. {ONE}. {NOHALO}. Medium view.")
P('D09a', "Seen from above: {DANIEL_O}, lies on his face in the sand beside dark water, unconscious, his staff beside him. {ONE}. {NOHALO}. Medium-wide view.")
P('D10a', "Close view: a hand that gleams like polished bronze, from a sleeve of radiant white linen, touches the back of an old, white-haired man in a dark-blue robe, who raises himself trembling on his hands and knees. No other face in the picture. {NOWRITE}.")
P('D11a', "{LINENMAN}, on the right, holds out one hand, and {DANIEL_O}, on the left, rises to his feet before him, trembling and bent. {TWO}. {NOHALO}. River and dark sky behind. Medium view.")
P('D12a', "Portrait of the face of {DANIEL_O}, who looks up with tears in his eyes, white light on his wrinkled face. {ONE}. {SPOKEN}. {NOHALO}. Dark sky behind.")
P('D12b', "Memory: {DSACK}, kneels at night at the open window of a dark room, and high above the roofs, very small, one clear light comes down through the clouds. {ONE}. {FORMLESS}. {NOHALO}. Wide view.", 'I')
P('D13a', "Above a dark, wide, foreign land at night two huge storm fronts stand against each other in the sky, one black and heavy, one lit from within by clear, golden light. {FORMLESS}. {EMPTY}. Very wide view.", 'I')
P('D13b', "The golden light breaks through the black storm front from one side in one broad, clear path; the dark clouds give way over a wide land with a river. {FORMLESS}. {EMPTY}. Very wide view.", 'I')
P('D14a', "A road runs from the river bank through hills and far, far away into a hazy distance, where the horizon grows light. {EMPTY}. Very wide view.", 'I')
P('D18a', "{LINENMAN}, lays one hand on the shoulder of {DANIEL_O}, who stands before him with bowed head. {TWO}. {NOHALO}. Dark river behind. Medium close view.")
P('D19a', "{DANIEL_O}, stands upright now, strengthened, his face lifted and calm, his staff in his hand, white light on him from the right. {ONE}. {NOHALO}. The wide river behind him in the first sun. Medium view.")

NOTES = [
 "Text: Daniel 8:1-10, 13-22, 26-27; 9:1-5, 17-27; 10:1-14, 18-19, one beat per verse, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 8:11-12 and 23-25 (more about the little horn), 9:6-16 (the middle of the prayer), 10:15-17, 20-21 (the second fainting; the prince of Greece). s07e02e goes on with chapter 11.",
 "Speakers: DA Daniel, who tells his visions himself in the first person (the narrator N speaks only 10:1, which names him in the third person); GB Gabriel; H1, H2 the two holy ones; VU the voice from the Ulai; LM the man dressed in linen.",
 "Still ids: A = chapter 8, B = 9, D = 10, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "DANIEL_O is the sheet of s07e02c (about eighty). GABRIEL is the sheet of s08e01a, so that he looks the same in Luke 1; 9:21 'in swift flight' is shown without wings, because the text calls him 'the man'. New sheets: REF-MAN-IN-LINEN, REF-RAM-DANIEL, REF-GOAT-DANIEL.",
 "Interpretation: only what the text itself explains is pictured (8:20-22: Media and Persia, Greece, four kingdoms). The little horn is not identified. The seventy weeks (9:24-27) are read by Christians and Jews in several ways: the pictures stay with things (stones, an anointing horn, a rebuilt wall, an army, a cold altar) and decide nothing. Whether the man of 10:5-6 is an angel or the Lord Himself, and whether he is the one who speaks from 10:10 on, is debated: the film shows one man and names nobody.",
 "8:3: the longer horn grew up later: the ram has it from the beginning of the picture. 8:7: no blood.",
]
finish(ID, "The Ram, the Goat and the Seventy Weeks", "Daniel 8-10 (selected verses)", C, B, VO, NOTES, ["Every spoken word is Scripture: verses from Daniel 8–10.", "The imagery is artistic interpretation."], o['style'], takes=2)
