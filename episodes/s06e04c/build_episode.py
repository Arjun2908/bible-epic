#!/usr/bin/env python3
"""Builds episodes/s06e04c/episode.json (Isaiah 58-66, selected; a paintings unit: no clips). Run from the repo root. Needs REF-ISAIAH of s06e03c."""
import sys, re, json; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e04c'; a = L('s06e04a'); b4 = L('s06e04b')
C = {'ISAIAH': a['characters']['ISAIAH']}
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'EMPTY', 'FORMLESS', 'GRAVE', 'HILLBG', 'JERU', 'NOBLOOD', 'ISRAELP', 'SKYONLY']}
B.update({k: b4['blocks'][k] for k in ['SERV', 'EXILES', 'RUINS', 'KINGS']})
B.update({
 "RICHF": "well-fed, bearded men of Jerusalem in long robes of blue, crimson and ochre wool",
 "WORKERS": "thin labourers in ragged, sweat-stained, knee-length brown and grey tunics",
 "ROOM": "a simple house with rough, whitewashed fieldstone walls and a woven mat on the floor",
 "ROOMBG": "Behind there is only one rough, whitewashed fieldstone wall with nothing on it",
 "JERUB": "Jerusalem, rebuilt and shining, a walled city of pale golden limestone on its hill, flat roofs with gardens between them; no domes, no arches, no towers",
 "NATIONSP": "people of many nations of the ancient world, dark-skinned, olive-skinned and fair, men and women, in robes and tunics of many colours",
 "WALLBG": "Behind there is only one high wall of rough, pale golden limestone blocks, out of focus",
})
VO = {"G": "bm_george -2", "IS": "bm_daniel -1", "PE": "am_echo"}
n = 0
def say(ch, v, q='G', open_=False, out='IS'):      # out = who speaks outside the double quotation marks (the prophet), q = inside them (a list: one per quotation)
    global n
    segs = []; inq = open_; i = 0
    for part in re.split('([“”])', bsb.verse('ISA', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; i += 1
        elif part.strip(' —?'):
            segs.append({"sp": (q if not isinstance(q, list) else q[min(i, len(q) - 1)]) if inq else out, "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bisa{ch}_{v:02d}", "ref": {"book": 'ISA', "ch": ch, "v": [v, v]}, "segs": segs})
O = True
say(58, 3, ['PE', 'G']); [say(58, v, 'G', O) for v in (6, 7, 8, 10, 11)]
[say(59, v) for v in (1, 2, 9, 10, 16, 20)]
[say(60, v) for v in (1, 2, 3, 4, 18, 19)]
[say(61, v) for v in (1, 2, 3, 10)]
say(62, 1); say(62, 4)
say(63, 9); [say(64, v) for v in (1, 6, 8)]
say(65, 1); [say(65, v, 'G', O) for v in (17, 18, 19, 21, 24, 25)]
say(66, 1); say(66, 2, 'G', O); say(66, 13, 'G', O); say(66, 22)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

# ===== A: Isaiah 58, the true fast
P('A03a', "On a fast day a group of {RICHF}, kneel in a row on a stone pavement in sackcloth thrown over their fine robes, ashes on their heads, their eyes lifted reproachfully to a closed grey sky. {GRAVE}. {WALLBG}. Medium-wide view.")
P('A03b', "On the same day in a field outside a city a rich man in a crimson robe stands with folded arms and drives on four {WORKERS}, who drag a heavy block of stone with ropes. Exactly five men. {NOBLOOD}. {HILLBG}. Medium-wide view.")
P('A06a', "Close view: two strong hands break open a rusty iron shackle on the thin wrist of another man. {HANDS}: exactly three hands. {NOBLOOD}. {NOWRITE}.")
P('A06b', "A heavy wooden ox yoke lies broken in two on a stony field, its cords untied, and beyond it, small, a man walks away upright and free toward the morning light, seen from behind. {ONE}. Wide view.")
P('A07a', "In {ROOM}, a father breaks a round flat loaf in two and gives the bigger half to a ragged stranger who sits beside him on the mat; the mother and a small child look on. Exactly four people, with the child. {NOHALO}. Warm light. Medium view.")
P('A07b', "In a cold, dark lane a woman in a dull-red dress lays her own thick wool cloak round the shoulders of a shivering old man in rags. {TWO}. {NOHALO}. {WALLBG}. Medium view.")
P('A08a', "{EMPTY}. Dawn breaks over dark hills: a wide, golden light pours over the whole edge of the land and the night draws back. Very wide view.")
P('A10a', "At deep night one small house stands with its door wide open on a dark hill, and warm light streams out of it over a line of poor people who come up the path. {NOHALO}. Wide view.")
P('A11a', "{EMPTY}. In the middle of a sun-scorched brown land lies one green, blossoming, well-watered garden with fig trees, pomegranates and herbs between low stone walls. Wide view, from above.")
P('A11b', "Close view: a clear spring wells up between mossy stones and runs over into a small channel, wet green leaves round it. {NOPEOPLE}.")
# ===== B: Isaiah 59
P('B01a', "{ISAIAH}, stands on the city wall of Jerusalem under a dark sky and calls down to people outside the picture, one arm stretched out. {ONE}. {NOHALO}. Behind him only heavy clouds. Medium view.")
P('B02a', "A tall, dark, endless wall of rough black stones cuts across a plain; on the near side, in the shadow, small people stand with their hands against it, and beyond it, unreachable, a wide golden light. {FORMLESS}. {GRAVE}. Very wide view.")
P('B09a', "A group of six {ISRAELP}, stands close together on a hilltop at night and looks for the dawn, but the horizon stays black. Exactly six people. {GRAVE}. Medium-wide view, from the side.")
P('B10a', "In bright midday light five men and women with closed eyes feel their way along a rough stone wall, one behind the other, their hands on the stones. Exactly five people. {GRAVE}. Medium-wide view, from the side.")
P('B10b', "Close view: the groping, dusty hand of a blind man on a rough stone wall, finding no door. {HANDS}: exactly one hand.", 'I')
P('B16a', "A wide, empty city square at dusk with one overturned judge's stool in the middle; not one person has come. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('B16b', "{SKYONLY}. Out of a towering, black bank of storm clouds breaks an immense, warm, golden light. {FORMLESS}.")
P('B20a', "At first light {JERU}, on its hill, and on the road below it a few kneeling people with faces lifted toward a wide brightness that comes over the hills. {FORMLESS}. {NOHALO}. Wide view.")
# ===== C: Isaiah 60
P('C01a', "Close view of a woman of about forty in a grey dress and head scarf who has sat in the dust; she rises and lifts her face, and a strong, golden morning light falls full upon it. {ONE}. {NOHALO}. {WALLBG}.", 'I')
P('C02a', "Seen from very high above: thick, black darkness lies over the whole land, and only over one hill with a small walled city a wide, soft, golden brightness rises. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('C03a', "Three {KINGS}, at the head of a long train of {NATIONSP}, stop on the crest of a hill at daybreak and shade their eyes from the brightness before them. {NOHALO}. Medium-wide view, from the side.")
P('C04a', "In the left foreground, large, seen from behind, stands an old mother with white hair and stretches out both arms; from far down the road a big crowd of {EXILES}, comes toward her and toward us, their faces to us, waving, some running. {NOHALO}. {HILLBG}. Wide view.")
P('C04b', "Close view: a strong man of about thirty carries a small girl with dark curls on his arm along a dusty road; she looks forward full of joy. {TWO}. {NOHALO}. {HILLBG}.")
P('C18a', "A wide, quiet street in {JERUB}: children play on the paving, an old man sits in the sun, the big wooden gate stands open and no guard is there. {NOWRITE}. Wide view.")
P('C19a', "{JERUB}, seen from a hill, filled from within with a soft, even, golden light that comes neither from sun nor moon, under a deep, clear sky without sun and without moon. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('C19b', "Close view of an old man and a boy whose faces are lit by a wide, soft, golden light, their eyes calm and glad. {TWO}. {NOHALO}. The eyes are quite natural, without glow. {WALLBG}.", 'I')
# ===== D: Isaiah 61
P('D01a', "{SERV}, seen from behind, his face never seen, goes down into a poor, crowded lane, and beggars, a widow and lame men turn their faces up to him. {NOHALO}. {GRAVE}. Medium-wide view.")
P('D01b', "Close view: careful hands wind a clean strip of linen round the thin forearm of a weeping person. {HANDS}: exactly three hands. {NOBLOOD}.")
P('D01c', "Out of a dark, low prison doorway men in rags step blinking into bright sunlight, the first with his arms half lifted. Exactly four men. {NOBLOOD}. Medium-wide view.")
P('D02a', "A row of mourners in black and grey sackcloth sits on the ground by a wall, and a man kneels before an old woman among them and holds both her hands. {NOHALO}. {WALLBG}. Medium view.")
P('D03a', "Close view: gentle hands brush grey ashes from the hair of a young widow and lay a wreath of fresh white and red wild flowers on it. {NOHALO}. {WALLBG}.")
P('D03b', "The same kind of people who mourned now walk in bright, clean robes of cream, blue and red through a green field, singing, with hand drums. {NOHALO}. {HILLBG}. Medium-wide view.")
P('D03c', "{EMPTY}. A stand of huge, old, deep-rooted oaks on a green hill in the morning sun. Wide view, from below.")
P('D10a', "Close view: a bridegroom of about twenty-five with a short black beard, in a white robe with an embroidered border and a wound linen headdress, laughing with closed lips for joy. {ONE}. {NOHALO}. {WALLBG}.")
P('D10b', "A bride, a grown woman of about twenty-five in a long red and gold dress and a cream veil laid back over her hair, fastens a necklace of blue and gold beads, two women friends beside her. {THREE}. {ROOMBG}. Medium view.")
# ===== E: Isaiah 62
P('E01a', "Night. {ISAIAH}, stands wide awake on the city wall of Jerusalem and speaks into the dark, one hand on the stones. {ONE}. {NOHALO}. Behind him there is only the dark night sky with stars above black, empty hills: no town, no houses, no towers, no lights. Medium view.")
P('E01b', "At night on a high wall burns one single, big, blazing torch in an iron holder, and its light falls far over the dark land. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('E04a', "{RUINS}, under a grey sky, a cold wind in the dry grass. {NOPEOPLE}. Wide view.")
P('E04b', "{EMPTY}. The same hill in spring: green terraces, almond trees in full white blossom, and on top {JERUB}, in clear light. Wide view.")
# ===== F: Isaiah 63
P('F09a', "At night a long column of weary people with children and flocks walks through a bare desert, and one tall, wide, softly glowing cloud goes before them. {FORMLESS}. {NOHALO}. Very wide view.")
P('F09b', "Close view: a father carries his sleeping little son wrapped in his brown cloak through the desert, the child's head on his shoulder. {TWO}. {NOHALO}. Behind them only sand hills in evening light.", 'I')
# ===== G: Isaiah 64
P('G01a', "A small, lonely man in grey, seen from behind, stands on a mountain top with both arms stretched up to an enormous sky whose clouds are torn open from edge to edge. {ONE}. {NOHALO}. {FORMLESS}. Very wide view, from below.")
P('G06a', "Close view: one brown, withered leaf is torn from a bare branch and carried off by the wind, many others already flying in the grey air. {NOPEOPLE}.")
P('G06b', "Close view: a torn, stained, grey rag hangs on a thorn bush in the wind. {NOPEOPLE}. {NOBLOOD}. {HILLBG}.")
P('G08a', "Close view: the wet, strong hands of a potter shape a soft bowl of brown clay on a turning wheel. {HANDS}: exactly two hands. {NOWRITE}.")
P('G08b', "A family of {EXILES}, father, mother and two children, kneels in the dust among broken walls, their faces and open hands lifted. {FOUR}. {NOHALO}. Medium view.", 'I')
# ===== H: Isaiah 65
P('H01a', "A crowd of people comes along a road toward us, away from a wide, warm, golden light that fills the horizon behind their backs; their faces are in shadow, sullen, looking at the ground; only one child in the middle, seen from behind, has turned round and looks back into the light. {FORMLESS}. {NOHALO}. Medium-wide view.", 'I')
P('H17a', "{EMPTY}. A wholly new morning: a radiant, clear sky over an untouched land of green hills, clear rivers and blossoming trees down to a bright sea. Very wide view, from the air.")
P('H17b', "{EMPTY}. Dark, old storm clouds roll away to the left and dissolve, and under them an old battlefield of broken shields is already overgrown with fresh grass and flowers. Wide view.", 'I')
P('H18a', "A crowd of {ISRAELP}, dances in a wide ring, hand in hand, on a green meadow before {JERUB}. {NOHALO}. Wide view, from above.")
P('H19a', "Close view of an old woman with white hair whose face, still wet with tears, opens into quiet joy as a hand strokes her cheek dry. {NOHALO}. {WALLBG}.")
P('H21a', "A young family sets the last flat roof beam on a new small stone house, green vines already planted before it. {FOUR}. {HILLBG}. Medium-wide view.")
P('H21b', "Close view: a farmer and his wife pick ripe, dark grapes from their own vine and taste them, the basket full. {TWO}. {NOHALO}. Green leaves behind them.")
P('H24a', "A woman kneels in {ROOM}, and has only just folded her hands and opened her lips, and already the first sunlight falls through the open door upon her. {ONE}. {NOHALO}. Medium view.", 'I')
P('H25a', "On a green hillside a big grey wolf and a white lamb graze side by side, their heads close together in the grass. No other animals. {NOPEOPLE}. Medium view, from the side.")
P('H25b', "A big lion with a dark mane and a brown ox stand side by side at one wooden manger and eat straw. {NOPEOPLE}. {HILLBG}. Medium view, from the side.")
P('H25c', "{EMPTY}. A wide, high, green mountain in golden evening light, deer, sheep and wild goats at peace on its slopes. Very wide view.")
# ===== I: Isaiah 66
P('I01a', "Seen from an enormous height: the whole wide, curved earth with seas and lands, small under a boundless, radiant sky of light. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('I01b', "Workmen, tiny as ants, stand before a big, unfinished building of pale stone under an immense sky full of towering clouds. Very wide view.", 'I')
P('I02a', "{EMPTY}. Mountains, a waterfall, a lake and a forest in the first light of the day, fresh as on the day they were made. Wide view.")
P('I02b', "Close view of a poor man of about fifty in a patched grey tunic, his head bowed low, both hands on his heart, tears on his cheeks. {ONE}. {NOHALO}. {ROOMBG}.")
P('I13a', "A mother of about thirty-five in a dull-red dress and cream head scarf holds her crying little son of about five close and strokes his hair. {TWO}. {NOHALO}. {ROOMBG}. Close view.")
P('I22a', "{EMPTY}. A new, deep blue sky with the last stars over a new, green, blossoming earth at sunrise. {NOWRITE}. Very wide view.")
P('I22b', "On a green hill at sunrise three generations stand hand in hand, grandparents, parents and children, seen from behind, and before them an endless multitude of {NATIONSP}, streams toward a wide, golden light. {FORMLESS}. {NOHALO}. Very wide view.", 'I')

NOTES = [
 "Text: selected, whole verses of Isaiah 58 to 66; every word verbatim BSB, one beat per verse: 58:3, 6-8, 10-11; 59:1-2, 9-10, 16, 20; 60:1-4, 18-19; 61:1-3, 10; 62:1, 4; 63:9; 64:1, 6, 8; 65:1, 17-19, 21, 24-25; 66:1-2, 13, 22. The rest is left out for length, among it the winepress (63:1-6) and the last verse of the book (66:24). Paintings unit.",
 "Speakers: IS the prophet (all words outside quotation marks), G the LORD, PE the people who complain (58:3). 61:1-3 stands without quotation marks in the BSB and does not name its speaker; it stays in the prophet's voice.",
 "Still ids: A = chapter 58, B = 59, C = 60, D = 61, E = 62, F = 63, G = 64, H = 65, I = 66, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "61:1: the one who is sent is painted as the unnamed servant of s06e04b, seen only from behind. Luke 4:16-21, where Jesus reads this passage of himself, is told in s08e02d; this unit does not decide.",
 "God is never pictured: light, sky, a cloud, the works named. 'His own arm' (59:16) is light breaking through clouds.",
 "65:17-25 and 66:22 are painted as clear, bright mornings; how and when they are fulfilled is not discussed.",
]
finish(ID, "New Heavens and a New Earth", "Isaiah 58-66, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Isaiah 58 to 66.", "The imagery is artistic interpretation."], a['style'], takes=2)
M_ = dict(zip('ABCDEFGHI', range(58, 67)))
from collections import Counter
c = Counter(f"bisa{M_[s['id'][0]]}_{s['id'][1:3]}" for s in author._stills); assert set(c) == {b['id'] for b in author._beats}, set(c) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / c[b['id']] <= 22: print('  words per picture', b['id'], w, c[b['id']])
print(sum(c.values()), 'pictures')
