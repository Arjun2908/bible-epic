#!/usr/bin/env python3
"""Builds episodes/s05e05a/episode.json and layout.json (Psalms 1, 8, 19, 22, 23 and 27, each complete). Run from the repo root.
PAINTINGS unit: no clips of its own; pictures of creation and of the shepherd are borrowed (R) with their banked clips. Pictures are laid in the order in which P and R are called."""
import sys, json; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's05e05a'; d = L('s05e02e'); q = L('s04e01d')
C = {'DAVID_M': {**d['characters']['DAVID_M']}}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL']}
B.update({
 "NOWRITE": "No writing, no letters, no signs and no pictures on anything",
 "EMPTY": "A pure landscape with no human being in it: not one person, figure or silhouette anywhere, near or far",
 "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 "LYRE": L('s05e02a')['blocks'].get('LYRE', "a small wooden lyre with two curved arms, a crossbar and eight strings"),
 "MAN": "a bearded Israelite man of about forty with warm olive-brown skin and short dark hair in an ankle-length tunic of plain cream wool with a brown mantle",
 "SUFF": "a very thin Israelite man of about forty-five with sunken cheeks, close-cropped grey-black hair and a short grey stubble beard, in a torn, dusty, ankle-length tunic of grey sackcloth",
 "MOCK": "richly dressed men with dark beards in long robes of dark green, purple-brown and ochre wool",
 "SCROLL": "an old leather scroll on two plain wooden rollers, turned away from us so that only its blank back is seen",
 "TENTD": "a plain, large tent of brown and cream woven cloth on a green hilltop",
 "GREEN": "deep, soft green pastures with small wild flowers in a wide valley",
})
VO = {"DA": "am_puck -1"}
n = 0
def psalm(ch, last, who):
    global n
    for v in range(1, last + 1):
        t = re.sub('[“”]', '', bsb.verse('PSA', ch, v)).strip() if ch != 8 else bsb.verse('PSA', ch, v); segs = []
        for part in re.split('([“”])', bsb.verse('PSA', ch, v)):
            if part not in '“”' and part.strip(): segs.append({"sp": who, "text": part.strip()}); n += len(part.split())
        b = {"id": f"bpsa{ch}_{v:02d}", "ref": {"book": 'PSA', "ch": ch, "v": [v, v]}, "segs": segs}
        if v == last: b['pause'] = 3.2      # a breath between two psalms
        author._beats.append(b)
for a in [(1, 6, 'N'), (8, 9, 'DA'), (19, 14, 'DA'), (22, 31, 'DA'), (23, 6, 'DA'), (27, 14, 'DA')]: psalm(*a)
print(len(author._beats), 'beats', n, 'words')
CH = {'A': 1, 'B': 8, 'C': 19, 'D': 22, 'E': 23, 'F': 27}
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bpsa{ch}_{v:02d}", []).append(i)
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[k]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='I'): put(CH[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)

# ===== A: Psalm 1, two ways
P('A01a', "Dawn. {MAN}, stands alone where a road divides, seen from behind: to the left a broad road runs down toward a noisy, smoky town, to the right a narrow path climbs along a clear stream into green hills. {ONE}. {NOHALO}. Wide view.")
P('A01b', "At a town gate three {MOCK}, sit on a stone bench and laugh scornfully at people outside the picture; {MAN}, walks past them without stopping, his face turned away. {FOUR}. Medium-wide view.")
P('A02a', "{MAN}, sits by the light of one small clay lamp at night and reads with quiet joy in {SCROLL}. {ONE}. {NOWRITE}. {NOHALO}. Dark, plain mud-brick wall behind him. Medium view.")
P('A03a', "One great, strong tree with a wide, dark-green crown full of ripe fruit stands beside a clear, flowing stream, its roots reaching into the water, in golden morning light. {NOPEOPLE}. Wide view.")
P('A03b', "Close view: ripe red pomegranates and fresh, wet, shining green leaves on a branch above glittering water. {NOPEOPLE}.")
P('A04a', "On a windy threshing floor a farmer in a brown tunic throws grain into the air with a wooden fork, and a storm wind drives the light, golden chaff away in a long cloud. {ONE}. Evening light. Medium-wide view.", 'T')
P('A05a', "Three {MOCK}, small, turn away from a bright, open city gate and go with bowed heads into a dark, dusty wind. {THREE}. Seen from the side. Wide view.")
P('A06a', "Two roads seen from high above in late light: one, narrow and bright, winds safely along a stream to a green height; the other, broad and dark, breaks off at the edge of a black ravine. {EMPTY}. Very wide view.")

# ===== B: Psalm 8, what is man
R(8, 1, 's01e01a', 'I7')
P('B01a', "{DAVID_M}, stands on a hilltop at nightfall, seen from behind, {LYRE}, in his hand, under an immense, clear sky in which the first stars appear. {ONE}. {NOHALO}. Very wide view.")
P('B02a', "Close view of three small children of about four to six years with dark curls in plain wool tunics, singing with open mouths and shining faces in morning light. {THREE}. {HILLBG}.")
P('B02b', "An armed warrior in dark leather with a spear has stopped at the edge of a village and lowers his spear, silenced, before a mother who sits singing with a small child on her lap. {THREE}. Medium-wide view.")
R(8, 3, 's01e01a', 'E6'); R(8, 3, 's01e01a', 'E7')
P('B04a', "One single, tiny man stands on a wide, dark plain under the glowing band of the Milky Way and countless stars that fill almost the whole picture. {ONE}. {NOHALO}. Very wide view.")
P('B04b', "Very close view: the tiny hand of a newborn child holds one finger of a grown man's brown hand. {HANDS}. Soft, warm light.")
P('B05a', "Close view of {DAVID_M}, looking up, moved, morning light on his face, the wind in his hair. {ONE}. {NOHALO}. Behind him only a wide sky.")
R(8, 6, 's01e01a', 'H3')
R(8, 7, 's01e01a', 'G2'); R(8, 7, 's01e01a', 'G3')
R(8, 8, 's01e01a', 'F5'); R(8, 8, 's01e01a', 'F1'); R(8, 8, 's01e01a', 'F3')
R(8, 9, 's01e01a', 'E8')

# ===== C: Psalm 19, the heavens and the law
R(19, 1, 's01e01a', 'E11')
R(19, 2, 's01e01a', 'E9'); R(19, 2, 's01e01a', 'E10')
P('C03a', "Absolute silence: a vast desert under a cold, clear, starry night sky; not a tree, not a tent. {EMPTY}. Very wide view.")
P('C04a', "Seen from very high above, as an eagle sees it: seas, mountain ranges and green lands lie curved to a far horizon in the first light of morning. {EMPTY}. Very wide view.")
R(19, 4, 's01e01a', 'E5')
P('C05a', "A happy bridegroom, a young Israelite man of about twenty-five with a short black beard, in a festive robe of cream and crimson wool with a wreath of leaves on his hair, steps out of the doorway of a fieldstone house into bright morning sun. {ONE}. {NOHALO}. Medium view.", 'T')
P('C05b', "A strong runner of about thirty in a short, belted tunic runs with a joyful face along a hill road into the rising sun, seen from the side. {ONE}. {NOHALO}. Medium-wide view.", 'T')
P('C06a', "The burning midday sun stands over a wide, golden land of stone terraces and dry riverbeds; the air trembles with heat. {EMPTY}. Very wide view.")
P('C07a', "An exhausted old man in a worn grey tunic sits up on his mat in the first light and lifts his head, new life in his face; beside him lies {SCROLL}. {ONE}. {NOWRITE}. {NOHALO}. Medium view.")
P('C08a', "Close view of the face of an old Israelite woman with a cream head scarf, listening, a bright, quiet joy in her eyes. {ONE}. The eyes are quite natural, without glow. {NOHALO}. Warm light from the left, plain dark wall behind.")
P('C09a', "A clear, cold mountain spring runs over clean, white stones in the early light. {NOPEOPLE}. Close view.")
P('C10a', "Close view: small nuggets of raw gold lie in a plain clay bowl on dark cloth, and beside it a piece of golden honeycomb drips honey into a second bowl. {NOPEOPLE}. {NOWRITE}.", 'T')
P('C11a', "{DAVID_M}, stops on a narrow mountain path at dusk, just before a deep, dark cleft, and steps back, warned. {ONE}. {NOHALO}. Wide view.")
P('C12a', "{DAVID_M}, kneels at a dark, still pool at night and looks at his own dim face in the water. {ONE}. {NOHALO}. Moonlight. Medium view.")
P('C13a', "Close view: a man's two hands are held under a thin stream of clear water and washed. {HANDS}: exactly two hands. Dark background.")
P('C14a', "{DAVID_M}, sits on a rock at sunrise with {LYRE}, on his knee and sings with closed eyes. {ONE}. {NOHALO}. {HILLBG}. Medium view.")
P('C14b', "One mighty, single rock stands firm in a wide valley in the full light of morning, with a small, green tree in its shelter. {EMPTY}. Wide view.")

# ===== D: Psalm 22, forsaken and heard. The sufferer is left unnamed.
P('D01a', "Night. {SUFF}, kneels alone on bare, cracked ground, bent far back, his arms pressed to his chest, and cries out to an empty, black sky. {ONE}. {NOHALO}. Wide view.")
P('D01b', "Very close view of the face of {SUFF}, his eyes full of tears, his cracked lips open in a groan. {ONE}. {NOHALO}. Dark background.")
P('D02a', "Glaring, white midday: {SUFF}, sits against a bare rock, tiny in a wide, shadowless desert, his face lifted. {ONE}. {NOHALO}. Very wide view.")
P('D02b', "{SUFF}, lies awake on the bare ground at night, his eyes open, under cold stars. {ONE}. {NOHALO}. Medium view, from above.")
P('D03a', "{HEBREWS}, a great assembly, stand with lifted faces and open hands and sing, while golden light falls on them through high clouds. {FORMLESS}. {NOHALO}. Wide view.")
R(22, 4, 's03e02b', 'M29a')
R(22, 5, 's03e02b', 'L22b')
P('D06a', "{SUFF}, crouches in the dust at the edge of a street, his arms over his head, while people, seen only as robe hems and feet, pass by. No other faces. Low, close view.")
P('D07a', "Three {MOCK}, look down at someone below the picture, sneering, one shaking his head, one pointing with his finger. {THREE}. Seen from below. Grey sky. Medium view.", 'T')
P('D08a', "Close view of one of the {MOCK}, bending forward with a cruel, false smile. {ONE}. Grey sky behind him.", 'T')
P('D09a', "Painted as a memory in soft, golden lamplight: a young mother of about thirty in a brown wool dress and cream head scarf holds a newborn child wrapped in linen against her shoulder, her cheek on its head. Fully dressed. Medium view.", 'T')
P('D10a', "Close view: a newborn child, wrapped in plain linen, sleeps in two open, brown hands. {HANDS}. Soft light from above. {FORMLESS}.")
P('D11a', "{SUFF}, stands alone on a dark plain and stretches one hand toward a narrow, pale strip of light on the horizon. {ONE}. {NOHALO}. Seen from behind. Very wide view.")
P('D12a', "A ring of huge, black, long-horned bulls with lowered heads closes in through dust from all sides, seen from the ground in the middle. {NOPEOPLE}. Wide view.", 'T')
P('D13a', "Close view: the wide-open, roaring jaws of a lion in dark red light. {NOPEOPLE}. No blood.", 'T')
P('D14a', "Close view: water runs out of an overturned clay jar and sinks away into dry, cracked earth. {NOPEOPLE}.", 'T')
P('D14b', "Close view: a lump of yellow wax melts and runs down beside a small flame on a flat stone in the dark. {NOPEOPLE}.", 'T')
P('D15a', "Close view: a broken, sun-baked potsherd lies on cracked, white earth in burning light. {NOPEOPLE}. {NOWRITE}.", 'T')
P('D15b', "{SUFF}, lies stretched out in the dust, one cheek on the ground, his lips dry and cracked. {ONE}. {NOHALO}. No blood, no wounds. Low, close view.", 'T')
P('D16a', "Night: a pack of lean, wild dogs with glinting teeth stands in a half circle in the dark, and behind them the dark silhouettes of men with clubs. No faces. Medium-wide view.", 'T')
P('D16b', "Close view: two thin, outstretched, trembling hands of a man lie open on dark, rough ground, a strip of torn linen wound round each palm. {HANDS}: exactly two hands. No blood.", 'T')
P('D17a', "{SUFF}, stands bent, his arms crossed over his thin chest, his tunic hanging loose on his bones, in the middle of a ring of staring men, seen from behind them. {NOHALO}. Medium-wide view.", 'T')
P('D18a', "Close view: rough hands tear at a plain, woven tunic, and beside it small, marked pebbles are thrown on a stone. {HANDS}. No blood. {NOWRITE}.", 'T')
P('D19a', "Close view of {SUFF}, who lifts his head with his last strength, a first, faint light on his face. {ONE}. {NOHALO}. Dark background.")
P('D20a', "A dog's dark shape and the blade of a bronze sword stick out as sharp, black shadows against a red evening sky. {NOPEOPLE}. No blood. Medium view.", 'T')
P('D21a', "The storm breaks open: over a dark plain the clouds part, and one broad, golden light falls on the small figure of {SUFF}, who has risen to his knees; dark beasts flee from the edge of the light. {ONE}. {FORMLESS}. {NOHALO}. Very wide view.", 'T')
P('D22a', "{SUFF}, now upright, his face free and full of light, comes with open arms toward a group of {HEBREWS}, who run to meet him. {NOHALO}. Clear morning light. Medium-wide view.")
P('D23a', "{HEBREWS}, old and young, kneel and stand together on a green hillside with lifted hands in the morning sun and praise. {NOHALO}. Wide view.", 'T')
P('D24a', "Close view: a thin, tired hand is held firmly in the two hands of another person. {HANDS}: exactly three hands. Warm light.")
P('D25a', "{SUFF}, stands in the middle of a large, seated assembly and sings, one hand on his heart. {NOHALO}. {HILLBG}. Wide view.", 'T')
P('D26a', "Poor people in worn, patched wool clothes, men, women and children, sit on the grass round a long cloth with bread, olives, grapes and jugs and eat their fill, glad. {NOHALO}. Warm light. Wide view.", 'T')
P('D27a', "From all sides long lines of people of many lands, dark-skinned, light-skinned, in robes, furs and striped mantles, walk over hills and along coasts toward one bright, high mountain. {FORMLESS}. Very wide view.", 'T')
P('D28a', "Seen from high above the clouds: all the lands and seas of the earth lie in golden morning light. {EMPTY}. {FORMLESS}. Very wide view.")
P('D29a', "A rich man in a crimson robe with gold rings and an old beggar in rags kneel side by side, both with their foreheads to the ground, before a golden light from the left. {TWO}. {FORMLESS}. {NOHALO}. Medium view.", 'T')
P('D30a', "By a fire at evening a white-haired grandfather tells a story to a circle of six children of different ages, who listen with wide eyes. {NOHALO}. Medium-wide view.", 'T')
P('D31a', "A mother with a child in her arms stands in an open doorway and looks toward a green morning land, in which an old man points out the far mountains to a boy. {NOHALO}. Wide view.")

# ===== E: Psalm 23, the shepherd
R(23, 1, 's08e05d', 'J04a')
P('E02a', "A flock of cream-white sheep lies peacefully in {GREEN}, in clear morning light. {NOPEOPLE}. Wide view.", 'T')
P('E02b', "Sheep drink at the edge of a still, clear pool that mirrors the sky; the shadow of a shepherd with a staff lies on the grass beside them. No person is seen. Medium view.", 'T')
P('E03a', "Seen from behind, a shepherd in a grey-brown tunic with a straight staff walks ahead on a safe, narrow, sunlit path along a green slope, and his sheep follow him in a line. {ONE}. {NOHALO}. Wide view.", 'T')
P('E04a', "A deep, narrow, dark gorge with sheer black walls; far down in it a shepherd, tiny, seen from behind, leads one line of white sheep through the shadow; one single, pale strip of light lies ahead. {ONE}. {NOHALO}. Very wide view.", 'T')
P('E04b', "Close view: a strong hand holds a straight wooden staff, and beside it one white sheep presses its head against the shepherd's knee, in deep shadow. {HANDS}: exactly one hand.", 'T')
P('E05a', "On a stone table in the open stand bread, roast meat, grapes and a jug, richly laid, in warm light; far behind, in the dark, stand the silhouettes of armed men, who do not come nearer. Wide view.", 'T')
P('E05b', "Close view: a plain clay cup is filled to the brim, and clear, red wine runs over its edge; beside it stands a small flask of golden oil. {NOPEOPLE}.", 'T')
P('E06a', "{DAVID_M}, walks on a green path in golden evening light toward {TENTD}, whose open entrance shines warmly, a few white sheep behind him. {ONE}. {NOHALO}. Seen from behind. Wide view.")

# ===== F: Psalm 27, whom shall I fear
P('F01a', "{DAVID_M}, stands at the mouth of a dark cave, and full morning light falls on him. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('F01b', "One strong, plain fortress of rock and fieldstone on a high crag stands bright in the sun above a dark, stormy valley. {NOPEOPLE}. No towers with points, no flags. Wide view.")
P('F02a', "In a dark, rocky pass armed men stumble and fall over one another in the dust; their spears drop from their hands. No blood. Wide view.", 'T')
P('F03a', "Night: hundreds of enemy campfires burn in a ring all round one single dark hill; on its top stands one man, tiny and calm. {ONE} on the hill. {NOHALO}. Very wide view.", 'T')
P('F03b', "Close view of {DAVID_M}, calm and fearless, the glow of distant fires on his face. {ONE}. {NOHALO}. Night.")
P('F04a', "{DAVID_M}, sits quietly on the ground before {TENTD}, seen from behind, and looks into the soft golden light that comes from its entrance. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('F04b', "Close view of {DAVID_M}, at peace, golden light on his face, his eyes resting on something beautiful outside the picture. {ONE}. {NOHALO}. The eyes are quite natural, without glow.")
P('F05a', "While a storm rages over the land, {DAVID_M}, sits dry and safe under the wide, heavy cloth of a tent, looking out into the rain. {ONE}. Medium view.", 'T')
P('F05b', "{DAVID_M}, stands on top of a very high, bare rock above a raging, brown flood. {ONE}. {NOHALO}. Very wide view.", 'T')
P('F06a', "{DAVID_M}, his head held high, plays {LYRE}, and walks singing at the head of a crowd of {HEBREWS}, with tambourines of hide and wooden flutes. {NOHALO}. Bright daylight. Medium-wide view.", 'T')
P('F07a', "{DAVID_M}, kneels on a hillside in grey dawn and lifts both open hands. {ONE}. {NOHALO}. Medium view.")
P('F08a', "Close view of {DAVID_M}, searching the wide morning sky with longing eyes. {ONE}. {NOHALO}. {FORMLESS}.")
P('F09a', "{DAVID_M}, stands small and alone before one huge, closed bank of dark cloud, one hand stretched toward it. {ONE}. {NOHALO}. Seen from behind. Very wide view.")
P('F10a', "A lonely child of about seven in a worn tunic stands before a closed house door at dusk, and warm light from the open door of the neighbouring tent falls across its path. {ONE}. Medium-wide view.")
P('F11a', "One straight, level, bright path runs across a rough, broken land of rocks and pits to the far hills. {EMPTY}. Wide view.", 'T')
P('F12a', "In a dim gateway two {MOCK}, whisper behind raised hands and look aside with hard eyes. {TWO}. Medium view.", 'T')
P('F13a', "A green, blossoming spring valley with almond trees in flower, a brook and small fields in clear light, people and children at work and play in it. Very wide view.", 'T')
P('F14a', "{DAVID_M}, sits on a rock on a high ridge at the end of the night, his mantle round his shoulders, and waits, his face toward the east, where the sky begins to grow light. {ONE}. {NOHALO}. No sun disc. Wide view.")
R(27, 14, 's01e01a', 'I9')

NOTES = [
 "Text: Psalms 1, 8, 19, 22, 23 and 27, each complete, every word verbatim BSB, one beat per verse. The titles above the psalms are not in the local BSB copy and are not spoken. All other psalms of Book I are left out here; parts of 3, 34 and others are spoken in the units of 1 and 2 Samuel.",
 "Speakers: N narrator (Psalm 1, which has no title); DA the voice of the grown David of s05e02e (Psalms 8, 19, 22, 23, 27, which carry his name in their titles).",
 "Still ids: A = Psalm 1, B = 8, C = 19, D = 22, E = 23, F = 27, then verse and letter; R = borrowed pictures with their clips ('reuse'). layout.json is written by this script.",
 "Poetry: the pictures paint the images of the poem, not events. T = the image is in the words, I = chosen by the maker.",
 "Psalm 22: the sufferer is an unnamed man. The Gospels hear this psalm at the cross (Matthew 27:46, John 19:24); the film shows those verses in s08e07e and does not decide here how David himself meant them. 22:16 follows the BSB main text ('pierced'); painted as open hands bound with linen, no wounds.",
 "Psalm 23: the shepherd is a human shepherd seen from behind or only his hand, staff or shadow; God is not pictured. 27:4 'the house of the LORD' and 'temple' are painted as a tent, because the temple is not yet built in David's days (2 Samuel 7).",
 "Psalm 8:5 and 8:4 'son of man' are spoken as written and painted as mankind.",
]
finish(ID, "The LORD Is My Shepherd", "Psalms 1, 8, 19, 22, 23, 27", C, B, VO, NOTES, ["Every spoken word is Scripture: six complete psalms.", "The imagery is artistic interpretation."], q['style'].replace("The land of Canaan in the time of Joshua, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time", "The land of Israel in the time of David, about three thousand years ago: where people are described they are Israelites of that time"), takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); assert 'time of David' in J['style']; J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {b['id'] for b in author._beats}; assert set(ORDER) == have, set(ORDER) ^ have
mixed = {b: o for b, o in ORDER.items() if any(i[0] == 'R' for i in o) and any(i[0] != 'R' for i in o)}
LX = json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {}
json.dump({"letters": {}, "beat_of": {i: b for b, o in ORDER.items() for i in o}, "skip": [i for o in mixed.values() for i in o], "again": mixed, "min_shot": 2.5,
           "cues": {"tension": ["D01a", "D20a"], "swell": ["D21a", "D23a"], "strike": None, "resolve": "F14a"}, **LX}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs']); k = len(ORDER[b['id']])
    if not 7 <= w / k <= 30: print('  words per picture', b['id'], w, k)
print(len(_reuse), 'reused')
