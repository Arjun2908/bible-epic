#!/usr/bin/env python3
"""Builds episodes/s06e04b/episode.json and layout.json (Isaiah 49, 52, 53, 54 and 55, selected). Run from the repo root. PAINTINGS unit: no clips of its own; a few pictures of creation and the flood are borrowed (R)."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e04b'; q = L('s06e03d'); v4 = L('s04e01d')
C = {'ISAIAH': json.load(open('episodes/s06e03c/cast.json'))['characters']['ISAIAH']}
B = {k: v4['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HILLBG']}
B.update({
 "NOWRITE": "No writing, no letters, no signs and no pictures on anything",
 "EMPTY": "A pure landscape with no human being in it: not one person, figure or silhouette anywhere, near or far",
 "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 "NOGORE": "No blood, no open wounds and no dead bodies anywhere",
 "SERV": "the servant, a man of about thirty-five with sun-browned olive skin, short, dusty dark hair and a plain, ankle-length tunic of coarse, undyed grey-brown wool, barefoot",
 "NOFACE": "His face is not seen",
 "NATIONS": q['blocks']['NATIONS'], "PROMISE": q['blocks']['PROMISE'],
 "EXILES": "Judean exiles, tired men and women with olive skin and dark hair in worn, dusty wool tunics and dresses of brown, grey and faded red, the women with head scarves",
 "RUINS": "the ruins of Jerusalem on a hill: broken walls of pale stone, burnt gateways, heaps of rubble overgrown with thistles",
 "KINGS": "kings of different nations, bearded and clean-shaven, dark-skinned and fair, in rich robes of purple, crimson, blue and gold with plain gold circlets",
 "SHEEP": "cream-white sheep",
 "FEAST": "loaves of fresh bread, bowls of milk, clay jugs of wine, honey, grapes, figs and pomegranates",
})
VO = {"IS": C['ISAIAH']['voice'], "G": "bm_george -2", "SV": "am_michael", "ZI": "bf_emma -1"}
n = 0
def say(ch, v, base='IS', who='G', open_=False):      # base = who speaks the words outside the double quotation marks
    global n
    segs = []; inq = open_
    for part in re.split('([“”])', bsb.verse('ISA', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip(): segs.append({"sp": who if inq else base, "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bisa{ch}_{v:02d}", "ref": {"book": 'ISA', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(49, 1, 'SV'), (49, 2, 'SV'), (49, 3, 'SV'), (49, 4, 'SV', 'SV'), (49, 5, 'SV'), (49, 6, 'SV'), (49, 13), (49, 14, 'IS', 'ZI'), (49, 15), (49, 16, 'G'),
          (52, 7, 'IS', 'IS'), (52, 8), (52, 9), (52, 10), (52, 13, 'G'), (52, 14, 'G'), (52, 15, 'G')] + [(53, v) for v in range(1, 11)] + [(53, 11, 'G'), (53, 12, 'G'),
          (54, 7), (54, 8), (54, 9), (54, 10, 'IS', 'G', 1), (55, 1), (55, 2, 'IS', 'G', 1), (55, 3, 'IS', 'G', 1), (55, 4, 'IS', 'G', 1), (55, 5, 'IS', 'G', 1), (55, 6), (55, 7), (55, 8), (55, 9), (55, 10, 'IS', 'G', 1), (55, 11, 'IS', 'G', 1), (55, 12, 'IS', 'G', 1), (55, 13, 'IS', 'G', 1)]: say(*x)
for b in author._beats:
    if b['id'] in ('bisa49_16', 'bisa52_10', 'bisa53_12', 'bisa54_10', 'bisa55_13'): b['pause'] = 2.8
print(len(author._beats), 'beats', n, 'words')
CH = {'A': 49, 'B': 52, 'C': 53, 'D': 54, 'E': 55}
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bisa{ch}_{v:02d}", []).append(i)
def R(ch, v, unit, still, tag='I'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[k]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='I'): put(CH[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)

# ===== A: Isaiah 49, the Servant, a light for the nations; Zion not forgotten
P('A01a', "{ISAIAH}, stands on a rock above a wide, stormy sea at dawn and calls out toward far islands, one arm lifted. {ONE}. {NOHALO}. Wide view.")
P('A01b', "Seen from high above: a blue sea with many green islands and distant, hazy coasts in morning light. {EMPTY}. Very wide view.", 'T')
P('A01c', "Close view: a mother's two brown hands rest protectingly on the wool of her wide, violet-brown dress over her unborn child. {HANDS}: exactly two hands. Fully covered by cloth. Soft light.", 'T')
P('A02a', "Close view: a sharp, plain, leaf-shaped bronze sword lies half drawn in shadow on dark cloth, one bright line of light along its edge. {NOPEOPLE}. {NOWRITE}.", 'T')
P('A02b', "Close view: one single, smooth, polished arrow stands apart in a plain leather quiver that leans against a dark rock wall. {NOPEOPLE}. {NOWRITE}.", 'T')
P('A03a', "{SERV}, kneels, seen from behind, on a dark plain before a wide, soft, golden light on the horizon. {ONE}. {NOFACE}. {FORMLESS}. {NOHALO}. Wide view.", 'T')
P('A04a', "Evening. {SERV}, seen from behind, sits bent on a stone at the edge of a stony, half-ploughed field, his empty hands hanging, a broken wooden hoe beside him. {ONE}. {NOFACE}. Medium-wide view.", 'T')
P('A04b', "{SERV}, seen from behind, has stood up and lifts his head to the first light over the hills. {ONE}. {NOFACE}. {NOHALO}. Medium-wide view.")
P('A05a', "{SERV}, seen from behind, walks ahead along a hill road, and scattered groups of {EXILES}, come from several sides and follow him. {NOFACE}. {NOHALO}. Wide view.", 'T')
P('A05b', "An old shepherd leads scattered {SHEEP}, together from many paths into one fold of rough stones at evening. {ONE}. Wide view.")
P('A06a', "Night. One small clay oil lamp burns on a high stone, and its light spreads far over dark hills, where one after another small lights appear in far villages. {NOPEOPLE}. Very wide view.", 'T')
P('A06b', "{PROMISE}: {NATIONS}, stand together on a shore, a great many of them, and turn their faces to a wide, warm light over the sea. {FORMLESS}. {NOHALO}. Wide view.", 'T')
P('A13a', "Mountains, forests and a valley with a river in jubilant morning light after rain, birds rising from the trees, clouds drawing away. {EMPTY}. Very wide view.", 'T')
P('A13b', "An old, poor woman in a grey dress lifts her tear-stained face, and a first smile comes over it, warm light on her cheeks. {ONE}. {HILLBG}. Close view.")
P('A14a', "Dusk. A woman in a torn, dark mourning dress and black veil sits alone on the ground before {RUINS}, her head on her knees. {ONE}. {GRAVE}. Wide view.", 'T')
P('A15a', "A mother of about thirty in a brown wool dress and cream head scarf holds her small, sleeping child close, wrapped in a shawl, her cheek against its hair. {TWO}. Fully dressed. Soft, warm light, a plain wall behind. Medium view.", 'T')
P('A15b', "Night. A mother in a brown wool dress stands in the doorway of a house with a small lamp in her hand and looks out into the dark, waiting for her child. {ONE}. Medium-wide view.")
P('A16a', "Close view: two open, brown hands of an old potter, palms up; in the palms lies damp, reddish clay in which the small shape of a walled city has been pressed. {HANDS}: exactly two hands. {NOWRITE}. Warm light from above.")
P('A16b', "{PROMISE}: the walls of Jerusalem, whole again, of pale stone, on a green hill. {NOPEOPLE}. No domes, no spires. Very wide view.", 'T')

# ===== B: Isaiah 52, good news on the mountains; the Servant lifted up
P('B07a', "Close, low view: the dusty, bare feet of a runner on a rocky mountain path in the first sunlight, small stones flying. Only feet and the hem of a short tunic are seen.", 'T')
P('B07b', "A messenger of about twenty-five in a short, belted cream tunic runs along a high mountain ridge at sunrise, his face shining with joy, one arm lifted. {ONE}. {NOHALO}. Seen from the side. Wide view.", 'T')
P('B07c', "Seen from a broken city wall: far away on the crest of a mountain, tiny against the bright morning sky, one single runner comes nearer. {ONE}. Very wide view.", 'T')
P('B08a', "Three watchmen in plain wool cloaks stand on a broken wall and shout for joy, their arms round one another's shoulders, their faces turned to the sunrise. {THREE}. {NOHALO}. Medium view.", 'T')
P('B09a', "{RUINS}. Among the broken walls {EXILES}, men, women and children, sing and embrace one another in golden morning light. {NOHALO}. Wide view.", 'T')
P('B09b', "Close view: a young, green vine with fresh leaves climbs over a broken, blackened block of pale stone. {NOPEOPLE}. {NOWRITE}.")
P('B10a', "A mighty, golden light breaks through a dark bank of cloud and falls in broad brightness over mountains, plains and seas. {EMPTY}. {FORMLESS}. Very wide view.", 'T')
P('B13a', "{SERV}, seen from behind and from below, stands high on the bare top of a mountain in clear light, his arms hanging at his sides, far above the clouds. {ONE}. {NOFACE}. {NOHALO}. Very wide view.", 'T')
P('B14a', "A crowd of {NATIONS}, stares in horror at someone outside the picture on the right; some hold their hands before their mouths, some turn away. {GRAVE}. Medium-wide view.", 'T')
P('B14b', "{SERV}, bent and broken, stands in deep shadow before a dark wall, his head sunk on his chest, one arm drawn over his face. {ONE}. {NOFACE}. {NOGORE}. Medium view.", 'T')
P('B15a', "Four {KINGS}, stand side by side, their lips closed, one hand laid over their mouths, looking in awe at someone outside the picture on the left. {FOUR}. Plain dark background. Medium view.", 'T')
P('B15b', "Close view of the face of one old, dark-skinned king with a white beard and a plain gold circlet, his eyes wide with understanding. {ONE}. Dark background.", 'T')

# ===== C: Isaiah 53. The Servant is never named and his face is never shown ('like one from whom men hide their faces').
P('C01a', "Evening. {ISAIAH}, stands before a small group of people, who shake their heads and turn away from him. {GRAVE}. {HILLBG}. Medium-wide view.", 'T')
P('C01b', "Close view of {ISAIAH}, speaking low, with grief and wonder. {ONE}. {NOHALO}. Dark, plain background.")
P('C02a', "Close view: one single, tender, light-green shoot pushes up out of cracked, dry, grey ground. {NOPEOPLE}.", 'T')
P('C02b', "{SERV}, seen from behind, walks along a crowded, narrow village street; the people pass by and take no notice of him. {NOFACE}. {NOHALO}. Wide view.", 'T')
P('C03a', "{SERV}, stands alone in an empty square, seen from behind; at the edges men pull their cloaks before their faces and turn their backs on him. {NOFACE}. {GRAVE}. Wide view.", 'T')
P('C03b', "Close view: the bowed, dusty, dark-haired head of a man, seen from behind, on his shoulder a coarse, torn, grey-brown wool tunic; rain runs down. {ONE}. {NOFACE}. Dark background.", 'T')
P('C04a', "{SERV}, seen from behind, carries a sick, old man on his back up a steep, stony path. {TWO}. {NOFACE}. {NOHALO}. Wide view.", 'T')
P('C04b', "Close view: a man's strong, brown hands lift a heavy, dark bundle from the shoulders of a bent old woman in grey. {ONE}: only the old woman's face is seen. {HILLBG}.", 'T')
P('C04c', "Three men in brown and dark-green robes stand together, point at someone below the picture and judge him with hard faces. {THREE}. Grey sky. Seen from below. Medium view.", 'T')
P('C05a', "Close view: one long, black thorn has gone through a piece of coarse, grey-brown wool cloth; behind it only darkness. {NOPEOPLE}. {NOGORE}.", 'T')
P('C05b', "{SERV}, seen from behind, on his knees, bowed down to the ground under an enormous, dark block of stone that lies across his shoulders. {ONE}. {NOFACE}. {NOGORE}. Dark plain, one pale strip of light. Wide view.", 'T')
P('C05c', "Morning light: a sick young woman sits up on her mat, touches her own cheek and breathes freely, healed. {ONE}. Plain wall behind. Medium view.", 'T')
P('C06a', "Seen from high above: {SHEEP}, scattered over bare, broken, dark hills, every one going its own way on its own path, far from each other. {NOPEOPLE}. Very wide view.", 'T')
P('C06b', "From all sides long, dark shadows run together over a grey plain to one single, small, standing man, seen from behind, in the middle. {ONE}. {NOFACE}. Very wide view, from above.", 'T')
P('C07a', "{SERV}, his hands bound before him with a rope, stands silent and upright, his head bowed, before a shouting crowd, seen from behind him. {NOFACE}. {NOGORE}. Dark sky. Wide view.", 'T')
P('C07b', "One single, white lamb is led on a cord along a dark, narrow lane toward a dark doorway; only the hand and the sleeve of the man who leads it are seen. {NOGORE}. Medium-wide view.", 'T')
P('C07c', "Close view: a sheep lies quite still and silent on straw while two brown hands hold a fold of its thick, cream wool. {HANDS}. Soft light. No tools.", 'T')
P('C08a', "Between two armed guards in dark leather {SERV}, seen from behind, is led away through a high, dark gateway into blackness. {THREE}. {NOFACE}. {NOGORE}. Wide view.", 'T')
P('C08b', "A single, young, green tree lies cut down on bare, stony ground in cold, grey light. {NOPEOPLE}. Medium view.")
P('C09a', "Dusk. A rough, grey hillside with a few nameless heaps of stones, graves, and beside them, apart, one single, fine rock tomb with a low, square, dark doorway. {NOPEOPLE}. {NOWRITE}, no crosses. Wide view.", 'T')
P('C09b', "Close view: a plain, folded, clean white linen cloth lies on a bare, grey stone bench in the dark, one thin ray of light on it. {NOPEOPLE}.")
P('C10a', "Night over a bare hill under a crushing, black sky; one single, small, bowed figure kneels on it, seen from behind and from very far away. {ONE}. {NOFACE}. {NOGORE}. Very wide view.", 'T')
P('C10b', "The black sky tears open: broad, warm morning light pours over the same bare hill, and at its foot fresh, green wheat springs up everywhere. {EMPTY}. {FORMLESS}. Very wide view.", 'T')
P('C10c', "{PROMISE}: on a green hillside {SERV}, seen from behind, stands and looks out over a countless crowd of families and children in the valley. {NOFACE}. {NOHALO}. Very wide view.", 'T')
P('C11a', "{SERV}, seen from behind as a dark shape, steps out of a dark, rocky passage into full, golden daylight. {ONE}. {NOFACE}. {NOHALO}. Medium-wide view.", 'T')
P('C11b', "Many people drop heavy, dark bundles from their shoulders on a road in morning light and straighten up, amazed and free. {NOHALO}. Wide view.", 'T')
P('C12a', "In wide, bright light {KINGS}, and poor people stand side by side in two long rows, and between them {SERV}, seen from behind, walks upright toward a golden horizon. {NOFACE}. {NOHALO}. Very wide view.", 'T')
P('C12b', "Close view: a full clay jar is poured out over dry earth to the last drop of clear water. {HANDS}: exactly two hands. Dark background.", 'T')
P('C12c', "{SERV}, seen from behind, kneels with lifted, open hands before a wide, warm light, and behind him a crowd of ragged, bound men sits in the dark. {NOFACE}. {FORMLESS}. {NOHALO}. Wide view.", 'T')

# ===== D: Isaiah 54, everlasting kindness
P('D07a', "A road in heavy rain, on which a woman in a dark dress walks alone, seen from behind; far ahead the clouds open. {ONE}. Very wide view.", 'T')
P('D07b', "At the door of a house an old man in a brown robe with open arms receives a weeping woman in a worn, dark dress, who comes home. {TWO}. Warm evening light. Medium-wide view.", 'T')
P('D08a', "A short, dark thunderstorm passes away over a wide valley, and behind it the whole land lies in calm, golden light. {EMPTY}. Very wide view.", 'T')
R(54, 9, 's01e02e', 'K3'); R(54, 9, 's01e02e', 'M1')
P('D10a', "A mighty mountain breaks apart, its cliffs sliding down in clouds of dust under a dark sky. {EMPTY}. Very wide view.", 'T')
P('D10b', "In the middle of a broken, trembling, dusty land of fallen rocks one small, low house stands unharmed, warm light in its open doorway. {NOPEOPLE}. Wide view.")

# ===== E: Isaiah 55, come to the waters
P('E01a', "Thirsty, dusty travellers, men, women and children in worn clothes, run down a dry slope to a wide, clear spring under palm trees. {NOHALO}. Wide view.", 'T')
P('E01b', "Close view: a very old, poor woman drinks clear water from her cupped hands, her eyes closed, drops shining on her wrinkled face. {ONE}. Green, soft background.", 'T')
P('E01c', "On a long cloth on the grass lie {FEAST}. A smiling man in a brown tunic holds out a loaf with both hands to a ragged beggar, who shows his empty purse. {TWO}. Medium view.", 'T')
P('E02a', "At a dim market stall a tired man lays silver pieces on the board and receives a loaf that is only a grey stone. {TWO}. {GRAVE}. Medium view.", 'T')
P('E02b', "A great company of poor people, old and young, sits at one long, low table under green trees and eats {FEAST}, glad and satisfied. {NOHALO}. Wide view.", 'T')
P('E03a', "Close view of an old man with a white beard, his hand behind his ear, listening with all his heart, warm light on his face. {ONE}. {HILLBG}.", 'T')
P('E03b', "Painted as a memory in golden light: an old, white-bearded king with a plain gold circlet and a dark-blue mantle, seen from behind, plays a small wooden harp on a palace roof above Jerusalem at evening. {ONE}. {NOHALO}. Wide view.")
P('E04a', "On a high hill stands a plain, tall wooden pole with one long, plain, golden-yellow banner in the wind, and from the plains below people look up to it. {NOWRITE}. Very wide view.")
P('E05a', "{NATIONS}, run together from all sides over a green plain toward a city on a hill in bright morning light. {NOHALO}. Very wide view.", 'T')
P('E06a', "A young man in a brown cloak kneels in the first light on a hilltop and stretches his open hands toward the brightening sky. {ONE}. {NOHALO}. {FORMLESS}. Medium-wide view.", 'T')
P('E07a', "On a dark road a man of about forty in a dark-red cloak stops, lets a plain bronze dagger fall into the dust and turns round toward a far, warm light. {ONE}. {NOGORE}. Wide view.", 'T')
P('E07b', "The same man of about forty in a dark-red cloak kneels at a lit doorway, and an old man in a brown robe bends down and lifts him up by both arms. {TWO}. Warm light. Medium view.", 'T')
P('E08a', "{ISAIAH}, tiny, stands on a plain at night and looks up at the immense, starry sky. {ONE}. {NOHALO}. Very wide view.", 'T')
P('E09a', "Seen from the bottom of a deep valley: sheer mountains, above them towering clouds, and above the clouds the endless, deep-blue sky with first stars. {EMPTY}. Very wide view, from below.", 'T')
P('E10a', "Soft, steady rain falls on brown, ploughed fields, and little streams glitter in the furrows. {EMPTY}. Wide view.", 'T')
P('E10b', "Quiet, thick snow falls on bare mountain slopes and dark cypress trees. {EMPTY}. Wide view.", 'T')
P('E10c', "Close view: a farmer's hand strews golden seed over dark, wet earth, in which green blades already sprout. {HANDS}: exactly one hand.", 'T')
P('E11a', "Close view: a warm, round loaf of bread is broken by two brown hands, steam rising, behind it a window with ripe wheat fields. {HANDS}: exactly two hands.")
P('E11b', "Wide, ripe, golden wheat fields wave in the wind to the horizon under a blue sky with a few white clouds. {EMPTY}. Very wide view.", 'T')
P('E12a', "{EXILES}, men, women and children, walk out of a dark city gate into the light, singing, their few belongings on donkeys, their faces glad. {NOHALO}. Wide view.", 'T')
P('E12b', "A forest of tall, green trees on a mountainside bends in a joyful morning wind, all its leaves glittering like clapping hands. {EMPTY}. Wide view.", 'T')
P('E13a', "Close view: out of an old, black, dead thornbush grows a slender, fresh green cypress. {NOPEOPLE}.", 'T')
P('E13b', "A wasteland has become a garden: myrtles in white blossom, cypresses and clear brooks fill a once dry valley in evening light. {EMPTY}. Very wide view.", 'T')

NOTES = [
 "Text: selected, connected passages of Isaiah 47-57: 49:1-6, 13-16; 52:7-10, 13-15; 53 complete; 54:7-10; 55 complete. Every word verbatim BSB, one beat per verse. Left out: chapters 47-48, 49:7-12, 17-26, 50-51, 52:1-6, 11-12, 54:1-6, 11-17, 56-57. Nothing is summed up.",
 "Speakers: IS Isaiah (his own words and the words around the speeches), G the LORD, SV the Servant of 49:1-6, ZI Zion (49:14). 53:11-12 are given to the LORD ('My righteous Servant'), 53:1-10 to the prophet.",
 "The Servant: 49:3 calls him Israel, 49:5-6 sends him to Israel; Acts 8:32-35 and other places of the New Testament hear chapter 53 of Jesus. The film does not decide this here: he is one unnamed man (block SERV), always from behind or with hidden face, which follows 53:3. The fulfilment in the Gospels is told in s08e07e and s09e02a.",
 "53:5 'pierced', 'crushed', 'stripes' are painted as images (a thorn, a stone), without wounds or blood; 53:8-9 a cut-down tree and a tomb.",
 "Still ids: A = 49, B = 52, C = 53, D = 54, E = 55, then verse and letter; R = borrowed. layout.json is written by this script. T = the image is in the words, I = chosen by the maker.",
 "God is never a figure: light, weather and land. 49:16 'inscribed on the palms of My hands' is painted as a potter's hands, not as the hands of God. 54:7-8 the woman who comes home is an image of Zion. 55:3 David is seen from behind.",
]
finish(ID, "He Was Pierced for Our Transgressions", "Isaiah 49, 52-55, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: passages of Isaiah 49 and 52 to 55.", "The imagery is artistic interpretation."], q['style'].replace('Israel, Judah and Assyria in the days of the kings, about two thousand seven hundred and fifty years ago', 'Judah and Babylon in the days of the prophets, more than two thousand five hundred years ago'), takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); assert 'prophets' in J['style']; J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {b['id'] for b in author._beats}; assert set(ORDER) == have, set(ORDER) ^ have
mixed = {b: o for b, o in ORDER.items() if any(i[0] == 'R' for i in o) and any(i[0] != 'R' for i in o)}
LX = json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {}
json.dump({"letters": {}, "beat_of": {i: b for b, o in ORDER.items() for i in o}, "skip": [i for o in mixed.values() for i in o], "again": mixed, "min_shot": 2.6,
           "cues": {"tension": ["B14a", "C08b"], "swell": ["C10b", "C12a"], "strike": "C05b", "resolve": "E13b"}, **LX}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs']); k = len(ORDER[b['id']])
    if not 7 <= w / k <= 28: print('  words per picture', b['id'], w, k)
print(len(_reuse), 'reused')
