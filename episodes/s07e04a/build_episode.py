#!/usr/bin/env python3
"""Builds episodes/s07e04a/episode.json (Nehemiah 1-6, selected verses). Run from the repo root. Paintings by the free painter: no clips, no character sheets; the texts say only what is to be seen."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e04a'; C = {}
B = {
 "NEH": "Nehemiah, a Judean man of about forty with olive-brown skin, a lean, resolute face, a straight nose, a short, dark, trimmed beard and short, wavy, dark hair, wearing an ankle-length, long-sleeved robe of deep moss-green wool with a wide, plain, cream sash and a dark-brown mantle",
 "ART": "Artaxerxes, the king of Persia, a man of about forty-five with light-brown skin, a long, square, tightly curled, dark-brown beard and curled hair to his shoulders, with a tall, plain, straight golden cylinder crown and a wide, pleated, purple robe with broad sleeves",
 "QUEEN": "the queen of Persia, a dark-haired woman in a pleated white and gold robe with a plain golden circlet",
 "HANANI": "Hanani, a Judean man of about thirty with a dark beard, a dusty ochre tunic, a brown travelling cloak and a cream head cloth",
 "SANB": "Sanballat, a heavy, broad-shouldered man of about fifty with a thick, grey-streaked black beard and a hard mouth, wearing a dark-red robe with a fringed hem and a round, wound, dark-red head cloth",
 "TOB": "Tobiah, a thin, sharp-faced man of about forty-five with a pointed, reddish-brown beard, wearing a striped ochre and brown robe and a wound yellow head cloth",
 "GESH": "Geshem the Arab, a tall, dark-skinned desert chief of about fifty with a short grey beard, wearing a long black cloak and a white head cloth with a cord",
 "PHALL": "a wide palace hall of ancient Persia with slender stone columns, a red floor and walls of glazed blue and tan brick",
 "SUSA": "the citadel of Susa, a long, flat-topped palace of pale brown brick with straight columns on a high terrace above a river",
 "RUINW": "the broken wall of ancient Jerusalem: great gaps, heaps of tumbled, fire-blackened blocks of pale golden limestone, thistles and dry grass between them",
 "WALLW": "the city wall of ancient Jerusalem in the middle of its rebuilding, fresh courses of pale golden limestone on old, blackened stones, wooden ladders and beams against it",
 "TOWNJ": "ancient Jerusalem, a small hill town of low, square, flat-roofed houses of rough golden stone inside one plain stone wall, with one plain, flat-roofed, rectangular stone temple on the highest place",
 "JUDS": "Judeans, bearded men in calf-length wool tunics of brown, cream, ochre and faded blue and women in ankle-length dresses with head scarves",
 "RICH": "rich nobles of Judah, well-fed, grey-bearded men in long, fringed robes of wine-red, dark blue and saffron",
}
VO = {"NE": "am_michael", "HA": "am_liam", "AX": "bm_george 1", "SA": "am_onyx -1", "TO": "bm_fable", "PE": "am_echo", "PW": "af_sarah", "NB": "bm_daniel -1"}
Q = {}
for r in [(1, 5), (1, 6), (1, 11), (2, 3), (2, 5), (2, 17), (2, 20), (4, 14), (4, 19), (4, 20), (5, 7), (5, 9), (5, 11), (6, 3)]: Q[('NEH', *r)] = 'NE'
Q.update({('NEH', 1, 3): 'HA', ('NEH', 2, 2): 'AX', ('NEH', 2, 4): 'AX', ('NEH', 2, 6): 'AX', ('NEH', 2, 18): 'PE', ('NEH', 2, 19): 'SA', ('NEH', 4, 2): 'SA', ('NEH', 4, 3): 'TO', ('NEH', 4, 10): 'PE',
          ('NEH', 5, 2): 'PW', ('NEH', 5, 3): 'PE', ('NEH', 5, 12): 'NB', ('NEH', 5, 13): ['NE', 'PE'], ('NEH', 6, 2): 'SA', ('NEH', 6, 9): 'SA'})
beats([('NEH', 1, 1, 6), ('NEH', 1, 11, 11), ('NEH', 2, 1, 6), ('NEH', 2, 11, 13), ('NEH', 2, 17, 20), ('NEH', 4, 1, 3), ('NEH', 4, 6, 6), ('NEH', 4, 9, 10), ('NEH', 4, 14, 14), ('NEH', 4, 17, 18), ('NEH', 4, 20, 21),
       ('NEH', 5, 1, 3), ('NEH', 5, 6, 7), ('NEH', 5, 9, 9), ('NEH', 5, 11, 13), ('NEH', 6, 2, 4), ('NEH', 6, 9, 9), ('NEH', 6, 15, 16)], Q)
for b in author._beats:
    for s in b['segs']:
        if s['sp'] == 'N': s['sp'] = 'NE'
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

# ===== A: chapter 1, Susa
P('A01a', "{SUSA}, in cold, clear winter light; snow lies on the far mountains. Very wide view.")
P('A01b', "{NEH}, walks alone along a terrace of {PHALL}, a golden cup in his hand, and looks out over the winter plain. One man. Medium-wide view.")
P('A02a', "{HANANI}, and three other dusty travellers with staffs step in through a high doorway; {NEH}, hurries toward them with open arms. Medium-wide view.")
P('A02b', "Close view of two brothers: {NEH}, on the left, holds the shoulders of {HANANI}, on the right, and searches his tired face. Two men.")
P('A03a', "{HANANI}, sits on a stone bench, bent forward, his hands open and empty, and tells sad news to {NEH}, who stands before him. Two men. Dim evening light. Medium view.")
P('A03b', "Painted as a memory in grey, smoky light: {RUINW}. A few poor people in rags search among the stones. Wide view.")
P('A03c', "Painted as a memory in grey light: a great wooden city gate, burnt black, lies broken in its stone gateway, and thin goats climb over it. Medium-wide view.")
P('A04a', "{NEH}, has sunk down on the floor beside a column and weeps, his face in his hands. One man alone. {PHALL} lies dark behind him. Medium view.")
P('A04b', "Night: {NEH}, kneels on a flat roof under countless stars, his hands lifted, an untouched bowl of food beside him. One man alone. Medium-wide view.", 'I')
P('A05a', "An immense night sky with bands of silver stars over the dark roofs of an ancient mud-brick city; one tiny kneeling man on one roof. Very wide view.")
P('A05b', "Close view of the lifted, wet face of {NEH}, in pale moonlight, his lips parted in prayer. One man.")
P('A06a', "Grey dawn: {NEH}, lies with his forehead on the floor of a small, bare room of mud brick, his arms stretched out before him. One man alone. Medium view.")
P('A06b', "Close view: two open hands of a praying man, lit by the flame of one small, open clay oil lamp on the floor.")
P('A06c', "Painted as a memory: a long line of Judean captives in torn tunics, fathers, mothers and children, walks away from a burning hill town under a red sky. Wide view.")
P('A11a', "{NEH}, rises from his knees at a window in the first golden sunlight, calm and resolved. One man alone. Medium view.")
P('A11b', "Close view: the hands of {NEH}, in moss-green sleeves, pour dark wine from a slender silver jug into a wide golden bowl.")
P('A11c', "{NEH}, walks between tall columns toward a bright doorway, a covered silver tray in his hands, two Persian guards with long spears left and right. Three men. Medium-wide view.")

# ===== B: chapter 2
P('B01a', "Spring: {ART}, sits at a table with fruit and golden bowls in {PHALL}; {NEH}, comes toward him with a golden wine bowl. Two men. Medium-wide view.")
P('B01b', "Close view of the face of {NEH}, his eyes lowered and full of sorrow, a golden bowl of wine held before his chest. One man.")
P('B02a', "{ART}, leans forward on his golden chair and looks sharply and thoughtfully at someone in front of him. One man. Medium view.")
P('B02b', "Close view: the golden bowl trembles in two hands in moss-green sleeves, and the dark wine makes rings.")
P('B03a', "{NEH}, bows before {ART}, on his golden chair, one hand on his heart, and speaks with grief in his face. Two men. {PHALL}. Medium view.")
P('B03b', "Painted as a memory: old, simple tombs cut into a rocky hillside, thorn bushes before their dark doorways, and above them {RUINW}. Grey evening. Wide view.")
P('B04a', "Close view of {NEH}, for one breath with closed eyes, his face lifted a little, a quiet light on his forehead. One man.")
P('B05a', "{NEH}, stands upright before the golden chair and points with an open hand toward the far west beyond the columns, his eyes shining; {ART}, listens. Two men. Medium view.")
P('B05b', "Painted as a hope in soft morning light: strong golden walls rise again round a small hill town of low, flat-roofed stone houses. Very wide view.")
P('B06a', "{ART}, and beside him {QUEEN}, sit side by side on golden chairs; she lays her hand on his arm, and both look kindly at someone before them. Two people. Medium view.")
P('B06b', "{NEH}, on a brown horse, with a small escort of Persian riders in soft felt hoods, long trousers and belted tunics, rides out of a high, straight brick gate into the green spring plain. Wide view.", 'I')
P('B11a', "{NEH}, and his riders halt on a hill and look down at {TOWNJ}, its wall broken in many places. Seen from behind. Evening light. Very wide view.")
P('B12a', "Deep night: {NEH}, leads a small grey donkey through a narrow lane between stone houses; three men in dark cloaks follow him on foot. Moonlight. Medium-wide view.")
P('B12b', "Close view of {NEH}, on the lane at night, a finger to his lips, moonlight on half his face. One man.", 'I')
P('B13a', "Moonlight: {NEH}, rides on a small grey donkey along the outside of {RUINW}, and looks up at it. One man. Wide view.")
P('B13b', "Close view: the hand of {NEH}, rests on a cracked, soot-black block of limestone in the moonlight, ash on his fingers.")
P('B13c', "A burnt gateway at night: two scorched stone posts with black, charred beams between them, the moon behind. The place is deserted. Medium-wide view.")
P('B17a', "Morning: {NEH}, stands on a heap of fallen stones before a crowd of {JUDS}, and points at the broken wall behind him. Medium-wide view.")
P('B17b', "Close view of the glowing, urgent face of {NEH}, in the morning sun, one fist closed before his chest. One man.")
P('B18a', "Close view of four Judean faces side by side, an old man, a young man, a mother and a boy, in which hope wakes. Morning sun.", 'I')
P('B18b', "{JUDS}, roll up their sleeves, lift the first stones together and pass them from hand to hand along a line. Medium-wide view.")
P('B19a', "On the stony road before the wall three men on horses look down and laugh with scorn: {SANB}; beside him {TOB}; and {GESH}. Three men. Medium view.")
P('B19b', "Close view of the mocking face of {SANB}, one eyebrow raised, his horse's ears in front. One man.")
P('B20a', "{NEH}, stands alone and upright in a gap of the broken wall, his arms at his sides, and looks calmly up at three riders seen from behind. Medium-wide view.")
P('B20b', "Low view: the hands of an old mason set one big, squared, golden block of stone firmly on the old foundation.")

# ===== C: chapter 4
P('C01a', "{SANB}, strikes the table with his fist in a dim stone hall, red with anger; cups fall over. One man. Medium view.")
P('C02a', "{SANB}, stands with spread arms before rows of soldiers in brown tunics with round shields and mocks; the soldiers laugh. Medium-wide view.")
P('C02b', "Painted in pale light: a weary old Judean, a thin boy and a woman strain together to drag one burnt block out of a mound of rubble. Three people. Medium view.")
P('C02c', "Close view: a heap of cracked, soot-black limestone blocks with grass growing between them; one small lizard sits in the sun.")
P('C03a', "{TOB}, bends toward {SANB}, with a thin smile and points with his thumb over his shoulder. Two men. Medium view.")
P('C03b', "Close view: a small red fox stands on top of a new, rough stone wall in evening light and looks around.")
P('C06a', "{WALLW}, full of life: {JUDS}, mix mortar, haul baskets on ropes and set stones, the wall as high as their shoulders. Morning light. Wide view.")
P('C06b', "Close view: a father and his two daughters, in dusty work tunics, push one heavy squared stone into its place together. Three people.")
P('C06c', "Seen from high above: the ring of the half-finished wall runs round a small hill town, hundreds of tiny people working along it. Very wide view.")
P('C09a', "Dusk on the wall: twelve {JUDS}, kneel close together among the stones and pray with lifted hands, spears leaning beside them. Medium-wide view.")
P('C09b', "Night: two watchmen with spears and dark cloaks stand on the unfinished wall under the stars and look out over black hills. Two men. Wide view.")
P('C10a', "Close view of an exhausted Judean stone carrier who sits against a heap of rubble, his hands bandaged with rags, dust on his face. One man.")
P('C10b', "A mountain of broken stones, ash and charred beams, and before it five small, tired men with baskets. Hard noon light. Wide view.")
P('C14a', "{NEH}, stands on a block of stone and calls out to a dense crowd of {JUDS}, with one arm stretched out. Storm light. Medium-wide view.")
P('C14b', "A Judean father with a spear stands in a gap of the wall, his wife and three children close behind him, his free hand on the head of the smallest. Five people. Medium view.")
P('C17a', "A Judean builder carries a basket of stones on his shoulder with one hand and holds a spear in the other as he climbs a wooden ramp. One man. Medium view.")
P('C17b', "Close view: one hand presses a stone into wet mortar, the other holds the wooden shaft of a spear.")
P('C18a', "A line of masons works at {WALLW}, each man with a short, straight sword in a leather sheath at his belt. Side view. Medium-wide view.")
P('C18b', "{NEH}, walks along the wall, and close beside him a young man carries a long, curved ram's horn on a cord. Two men. Medium view.")
P('C20a', "Low view against a stormy sky: a young man on top of the wall blows a long, curved ram's horn. One man.")
P('C20b', "Men with spears and shields run together from all sides along {WALLW}, toward one place. Wide view.", 'I')
P('C21a', "The first grey light of dawn over the wall: rows of men with spears stand as dark shapes, while others already lift stones. Wide view.")
P('C21b', "The stars come out over {WALLW}; tired builders lay down their tools by a small fire. Wide view.")

# ===== D: chapter 5
P('D01a', "A crowd of poor {JUDS}, the women in front, presses into a courtyard with lifted hands and crying faces. Medium-wide view.")
P('D02a', "Close view: a thin mother in a patched blue dress shows an empty clay grain jar; three hungry children cling to her. Four people.")
P('D03a', "An old farmer of Judah stands at the edge of his small vineyard and gives a lump of sealed clay to a rich man in a wine-red robe; he looks away in shame. Two men. Medium view.")
P('D03b', "A dry field of short, withered barley under a white sun; one farmer lets dust run through his fingers. One man. Wide view.")
P('D06a', "Close view of {NEH}, burning anger in his dark eyes, his jaw tight. One man.")
P('D07a', "{NEH}, stands before five {RICH}, who sit on a stone bench, and points at them with an outstretched arm. Medium view.")
P('D07b', "Great assembly in a wide square: on one side a few {RICH}, on the other a great crowd of poor {JUDS}, and between them {NEH}. Wide view.")
P('D09a', "Two {RICH}, lower their eyes and are silent; a poor man in a torn tunic looks at them from the side. Three men. Medium view.")
P('D09b', "{NEH}, speaks earnestly with open hands, the poor crowd out of focus behind him. One man in front. Medium view.")
P('D11a', "Evening light over green vineyards, silver olive trees and small stone houses on terraced hills. The place is deserted and silent. Wide view.")
P('D11b', "Close view: a jar of oil, a jar of wine, a heap of golden grain and a few rough pieces of silver lie on a mat, and two hands push them across to two other hands.")
P('D12a', "An old noble of Judah in a saffron robe rises with a bowed head and lays his hand on his heart; other {RICH}, nod behind him. Medium view.")
P('D12b', "Three priests in plain white linen robes and white head cloths stand with lifted right hands before a row of {RICH}, who swear with lifted hands. Medium-wide view.")
P('D13a', "{NEH}, holds the front folds of his moss-green robe with both hands and shakes them out hard before the assembly; dust flies. One man in front. Medium view.")
P('D13b', "The whole assembly of {JUDS}, throws up its arms and shouts for joy; people embrace each other. Wide view.")
P('D13c', "A young girl of about fourteen runs home into the arms of her mother before a small stone house. Two people. Golden evening light. Medium view.", 'I')

# ===== E: chapter 6
P('E02a', "{SANB}, whispers to a messenger in a short tunic, his hand on the man's shoulder, {GESH}, silent beside them. Three men. Dim light. Medium view.")
P('E02b', "A wide, empty plain with one lonely village of mud brick, armed riders waiting hidden behind a hill in front. Wide view.", 'I')
P('E03a', "{NEH}, high on the scaffold of {WALLW}, a trowel of wood in his hand, looks down at a messenger on a horse and shakes his head. Two men. Medium-wide view.")
P('E03b', "Close view: the dusty hands of {NEH}, smooth wet mortar along a course of golden stone.")
P('E04a', "The same messenger rides away once more over the dry hills, small on a winding road, dust behind him. One rider. Very wide view.")
P('E09a', "Night: {NEH}, alone on the unfinished wall, leans with both hands on the stones, his head bowed in prayer. One man. Medium view.")
P('E09b', "Close view: two rough, strong hands close firmly round the wooden handle of a mason's hammer, moonlight on the knuckles.")
P('E15a', "{TOWNJ}, in the clear light of late summer; the wall runs unbroken all the way round it, strong and golden. Very wide view.")
P('E15b', "Two carpenters and {NEH}, set a great new wooden door on its stone hinges in a city gate, the sun behind it. Three men. Medium-wide view.")
P('E16a', "Far away on a hill {SANB}; {TOB}; and {GESH}, stand and stare at the finished wall, pale and silent. Three men seen from the side. Medium view.")
P('E16b', "{JUDS}, old and young, stand in a long row on top of the finished wall against a golden evening sky, their arms lifted in thanks. Wide view.")

NOTES = [
 "Text: selected whole verses of Nehemiah 1-6, cut from the BSB by program: 1:1-6, 1:11, 2:1-6, 2:11-13, 2:17-20, 4:1-3, 4:6, 4:9-10, 4:14, 4:17-18, 4:20-21, 5:1-3, 5:6-7, 5:9, 5:11-13, 6:2-4, 6:9, 6:15-16. All other verses are left out, among them the list of builders in chapter 3 and the hired prophet of 6:10-14.",
 "Nehemiah tells the story himself, so NE speaks the narration too. HA the men from Judah, AX Artaxerxes, SA Sanballat (with the others in 2:19 and 6:9), TO Tobiah, PE and PW men and women of Judah, NB the nobles.",
 "Dramatized (I): the prayer on the roof, the escort on the road, the finger on the lips, the faces of 2:18, the run to the horn, the freed girl of 5:5, the riders behind the hill. 2:9 names officers and cavalry with him.",
 "1:11 says 'this man': the king. 2:12 the one animal is not named; it is painted as a donkey. Still ids: A = chapter 1, B = 2, C = 4, D = 5, E = 6, then verse and letter.",
]
style = "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. Persia and Judah almost two thousand five hundred years ago: where people are described they are fully dressed in simple garments of linen or wool of that time. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects."
finish(ID, "The Wall", "Nehemiah 1-6", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Nehemiah 1 to 6.", "Faces, clothing and some gestures are dramatized."], style, takes=1)
json.dump({"letters": {"A": "bneh1_", "B": "bneh2_", "C": "bneh4_", "D": "bneh5_", "E": "bneh6_"},
 "cues": {"tension": ["B02a", "C01a"], "swell": ["B18b", "E15a"], "strike": "C20a", "resolve": "E16b"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
