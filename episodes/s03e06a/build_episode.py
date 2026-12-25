#!/usr/bin/env python3
"""Builds episodes/s03e06a/episode.json and layout.json (Deuteronomy 1-7, selected). Run from the repo root. PAINTINGS unit: no clips of its own.
Moses retells what earlier units have painted, so about half of the pictures are borrowed (R), with their banked clips. Pictures are laid in the order in which P and R are called."""
import sys, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e06a'; a = L('s03e03c'); e5 = L('s03e05e'); t4 = L('s03e04a'); d = L('s03e04d'); CAST = json.load(open('episodes/s03e05g/cast.json'))
C = {k: {**CAST[k]} for k in ['MOSES_120', 'JOSHUA_70']}; C['CALEB'] = {**L('s03e05c')['characters']['CALEB'], 'voice': ''}
B = {k: e5['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'HEBREWS', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'NOSMILE', 'CAMP', 'PLAINM', 'TRIBES']}
B.update({k: d['blocks'][k] for k in ['LAND', 'LANDFOLK', 'TENTBG']})
B.update({
 "YOUNG": "Israelites of the new generation, born in the desert: men between twenty and fifty with warm olive-brown skin, dark hair and full dark beards in knee-length wool tunics of cream, brown and grey, women in ankle-length, long-sleeved wool dresses of dull red, brown and grey-blue with plain linen head scarves, and children; nobody in the crowd has white hair",
 "MBG": "Behind there are only the far blue hills beyond the Jordan, out of focus",
 "CANTOWN": "a walled Canaanite town of tan stone and mud brick with flat roofs on a green hill",
 "HOUSEL": "a simple house of the land with walls of rough stone and plaster, a wooden door and mats on the floor",
})
VO = {"N": "am_michael", "MO": "bm_daniel -1", "G": "bm_george -2", "PE": "am_echo", "SO": "am_liam"}
VO = {**{k: v for k, v in a.get('voices', {}).items() if k == 'N'}, **{k: v for k, v in VO.items() if k != 'N'}}
sel = {1: [3, 5, 6, 8, 19, 20, 21, 25, 26, 30, 31, 32, 33, 35, 36, 37, 38], 2: [7, 14], 3: [23, 24, 25, 26, 27, 28], 4: [9, 11, 12, 23, 24, 29, 30, 31, 32, 33, 34, 35, 39], 5: [1, 3, 4, 6, 7, 22, 29], 6: [4, 5, 6, 7, 8, 9, 10, 11, 12, 20, 21, 22, 23], 7: [6, 7, 8, 9]}
QUOTE = {(1, 25): 'PE', (1, 20): 'MO', (1, 21): 'MO', (1, 30): 'MO', (1, 31): 'MO', (3, 24): 'MO', (3, 25): 'MO', (6, 20): 'SO', (6, 21): 'MO', (6, 22): 'MO', (6, 23): 'MO'}      # everyone else quoted is the LORD
inq = False; words = 0
for ch, n in {1: 46, 2: 37, 3: 29, 4: 49, 5: 33, 6: 25, 7: 26}.items():      # Moses' speech carries no quotation marks in the BSB: outside of them he speaks from 1:6 on; quotation marks are followed through the skipped verses
    for v in range(1, n + 1):
        t = bsb.verse('DEU', ch, v); segs = []
        for part in re.split('([“”])', t):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif part.strip():
                w = part.strip(); k = (ch, v)
                if inq: segs.append({"sp": QUOTE.get(k, 'G'), "text": w})
                elif k < (1, 6): segs.append({"sp": 'N', "text": w})
                elif k == (5, 1): x, y = w.split('said to them: '); segs += [{"sp": 'N', "text": x + 'said to them:'}, {"sp": 'MO', "text": y}]
                else: segs.append({"sp": 'MO', "text": w})
        if v in sel[ch]: author._beats.append({"id": f"bdeu{ch}_{v:02d}", "ref": {"book": "DEU", "ch": ch, "v": [v, v]}, "segs": segs}); words += len(t.split())
assert not inq; print(len(author._beats), 'beats', words, 'words')
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bdeu{ch}_{v:02d}", []).append(i)
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[n]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): put('ABCDEFG'.index(i[0]) + 1, int(i[1:3]), i); S(i, prompt, '', tag)

# ===== A: chapter 1
P('A03a', "{TRIBES}; beyond the camp the green Jordan valley and blue hills in early morning light. Very wide view.")
P('A05a', "{MOSES_120}, stands on a low rock before a great crowd of {YOUNG}, who stand and sit close round him on the green plain of Moab and look up at him; he is the only white-haired man. {MBG}. Medium-wide view.")
P('A05b', "Close view of {MOSES_120}, beginning to speak, his bright eyes going over the crowd. {ONE}. {NOHALO}. {MBG}.")
R(1, 6, 's03e03a', 'A09a')
P('A08a', "{EMPTY}. Seen from high above in golden morning light: a whole land of green hills, valleys, a long river and a bright, far sea, lying open like an unrolled cloth. No towns. Very wide view.")
P('A19a', "A very long column of Israelite families with bundles, donkeys and flocks, small, winds through a vast, terrible desert of cracked, pale earth and black, jagged rocks under a burning sky. No buildings. Very wide view.")
R(1, 19, 's03e02d', 'P01b')
R(1, 20, 's03e03e', 'A24b')
P('A21a', "A bearded Israelite father of about thirty with his small son on his shoulders stands on a bare ridge and looks out toward green hills on the far horizon, hope on both faces. {TWO}. Seen from the side. Medium view.", 'I')
P('A25a', "Two strong Israelite men carry between them on a long pole one huge cluster of dark grapes, laughing, down a stony hill path; pomegranates and figs hang from their belts. {TWO}. Medium view.")
P('A26a', "Israelite men and women sit in the dark openings of low brown tents with turned-away faces and folded arms and will not get up; outside the bright daylight lies on an empty path that leads toward the hills. {NOSMILE}. Medium-wide view.")
R(1, 30, 's03e02b', 'M20b'); R(1, 30, 's03e02b', 'M27c')
P('A31a', "A bearded Israelite father carries his sleeping small son in his arms against his shoulder over endless, stony desert ground at evening, his own feet dusty, his cloak laid round the child. {TWO}. Medium view.")
P('A32a', "Close view of three Israelite faces side by side in a tent opening, a man, a woman and an older man, their eyes full of doubt and lowered. {THREE}. {NOSMILE}. {TENTBG}.")
R(1, 33, 's03e02b', 'L21c'); R(1, 33, 's03e02b', 'L21a')
P('A35a', "{EMPTY}. In a bare desert, under a dull red evening sky, a long row of low, simple graves of heaped stones runs away over the pale ground into the distance. {NOWRITE}. Wide view.")
P('A36a', "{CALEB}, stands alone on a green hilltop of Canaan, one foot set firmly on a rock, and looks out over the land with shining eyes. {ONE}. {LAND}. Medium-wide view.")
P('A37a', "Close view of {MOSES_120}, who falls silent and lowers his eyes, an old pain on his face. {ONE}. {NOHALO}. {MBG}.")
P('A38a', "{MOSES_120}, on the left, lays his hand on the shoulder of {JOSHUA_70}, on the right, and shows him to the people, who are not in the picture. {TWO}. {MBG}. Medium view.")

# ===== B: chapter 2
P('B07a', "Close view of an Israelite family's things on a mat: a worn leather sandal still whole, a full water skin, a bowl of white manna flakes and a sleeping baby's hand beside them. {NOWRITE}. Warm evening light.", 'I')
R(2, 7, 's03e02d', 'P13c')
P('B14a', "Years pass: on the left a bent, white-haired Israelite couple with sticks walks slowly away toward a setting sun over a desert plain, on the right a strong young man and a young woman with a baby walk forward, toward us. {FOUR}, and one baby. Medium-wide view.", 'I')
P('B14b', "By a shallow, running brook between green banks a crowd of {YOUNG}, with bundles, children and donkeys wades across from left to right, the desert behind them, grass before them. Medium-wide view.")

# ===== C: chapter 3
P('C23a', "Night: {MOSES_120}, kneels alone on a bare hill above the sleeping camp, both hands stretched out in pleading. {ONE}. {NOHALO}. Wide view.")
P('C24a', "Close view of {MOSES_120}, his face lifted in prayer in the starlight, tears in his white beard, awe and longing in his eyes. {ONE}. {NOHALO}. Dark night sky behind.")
P('C25a', "{EMPTY}. The good land beyond the Jordan at dawn: a green river valley with palm trees, behind it hill after hill in blue and gold, and far away in the north a snow-white mountain ridge. Very wide view.")
P('C26a', "{MOSES_120}, on his knees, has let his hands sink and bows his head; a soft, clear light falls on him from above, from outside the picture. {ONE}. {FORMLESS}. {NOHALO}. Dark hill behind. Medium view.")
P('C27a', "{MOSES_120}, seen from behind, small, stands on a high, rocky mountain edge with his staff and looks out over a huge valley with a river and range after range of hills in the west. {ONE}. Very wide view.")
P('C28a', "{MOSES_120}, on the left, and {JOSHUA_70}, on the right, stand face to face, the old man's two hands on the younger man's shoulders, both moved. {TWO}. {TENTBG}. Medium-close view.")

# ===== D: chapter 4
P('D09a', "Evening before a tent: an Israelite man of about forty-five sits on a mat with his two sons and his small granddaughter close about him and tells them something with wide, moving hands; they listen with open mouths. {FOUR}. {TENTBG}. Medium view.")
R(4, 11, 's03e03a', 'A17b'); R(4, 11, 's03e03a', 'A19b')
R(4, 12, 's03e03a', 'A18c'); R(4, 12, 's03e03a', 'A20a')
P('D23a', "Close view: a man's hand in a brown wool sleeve closes firmly round a small, crude clay figure of a bull on a shelf to throw it away; dust and crumbs of clay fall. {HANDS}: exactly one hand. {NOWRITE}.", 'I')
R(4, 24, 's03e03c', 'B16a')
P('D29a', "In a foreign land of flat fields and canals an Israelite man in a worn grey tunic has stopped at the roadside in the evening and turned his face to the far west, one hand on his heart. {ONE}. {NOWRITE}. Medium-wide view.", 'I')
R(4, 30, 's03e04d', 'F41a', 'I')
R(4, 31, 's03e04d', 'F44a', 'I')
R(4, 32, 's01e01a', 'I7')
R(4, 33, 's03e03a', 'B18a')
R(4, 34, 's03e01d', 'G20c'); R(4, 34, 's03e02a', 'L37a'); R(4, 34, 's03e02b', 'M22a')
R(4, 35, 's03e02b', 'M31a')
P('D39a', "{EMPTY}. A boundless night sky full of stars over a dark, wide earth with a shining river, the first thin line of dawn along the horizon. Very wide view.")

# ===== E: chapter 5
P('E01a', "{MOSES_120}, seen from the side, stands with one hand lifted high and calls; before him a dense crowd of {YOUNG}, men, women and children, listens, many leaning forward. {MBG}. Medium-wide view.")
P('E01b', "Close view of five listening faces of {YOUNG}, a boy, a girl, a young mother, a bearded man of thirty and a bearded man of fifty, all with their eyes lifted to one speaker outside the picture. Exactly five people. Warm light.")
P('E03a', "Seen from behind {MOSES_120}, over his shoulder: his outstretched arm points to the sea of living faces of {YOUNG}, that fills the plain to the horizon. Wide view.")
R(5, 4, 's03e03a', 'A18a')
R(5, 6, 's03e02a', 'L40b'); R(5, 6, 's03e02b', 'L14c')
R(5, 7, 's03e03a', 'B03b')
R(5, 22, 's03e03e', 'A28c'); R(5, 22, 's03e03d', 'A15b')
P('E29a', "{EMPTY}. One single, small, warm lamplight shines in a tent opening in the middle of a huge, dark, sleeping camp under a night sky with a soft golden brightness at its edge. {FORMLESS}. Wide view.", 'I')

# ===== F: chapter 6, Hear, O Israel
P('F04a', "{MOSES_120}, stands on a rock against an immense, clear morning sky, both arms lifted, and cries out with all his strength. {ONE}. {NOHALO}. Low view from below, medium-wide.")
P('F05a', "Close view of a young Israelite woman of about twenty-five with a plain linen head scarf, both hands pressed on her heart, her eyes closed, her whole face full of love. {ONE}. {NOHALO}. {MBG}.")
P('F05b', "A strong Israelite man of about thirty kneels on the open plain at sunrise with wide open arms, his head thrown back. {ONE}. {NOHALO}. Medium view.", 'I')
P('F06a', "Close view of a bearded Israelite man of about forty in prayerful silence, his lips slightly parted as he repeats words to himself, one open hand laid on his chest. {ONE}. {NOHALO}. Dark, plain background.")
P('F07a', "In {HOUSEL}: a mother in a dull red dress and head scarf sits on the edge of a low bed at night by a small oil lamp and speaks softly to her two children under one blanket, who look up at her. {THREE}. Medium view.")
P('F07b', "A father walks hand in hand with his little daughter and his son of ten along a country road between fields in the morning and tells them something, pointing up at the sky. {THREE}. {LAND}. Medium-wide view.")
P('F08a', "Close view: a woman's hands tie a narrow, plain leather band round the raised hand and wrist of a young man. {HANDS}. {NOWRITE}. Warm light, plain background.")
P('F08b', "Close view of a dark-bearded man of about thirty, his eyes lowered, with a narrow, plain band bound round his forehead over his dark hair. {ONE}. {NOWRITE}. Plain, dark background.")
P('F09a', "A bearded man of about forty stands before the wooden doorpost of a stone house and writes on it with a reed pen, a small ink pot in his other hand; the marks are tiny and cannot be read. His small son watches from the threshold. {TWO}. Medium view.")
P('F10a', "Seen from behind, a group of {YOUNG}, with bundles and donkeys comes over the crest of a hill and stops in wonder: before them in the morning sun lies {CANTOWN}, great and splendid, its gate wide open. Wide view.")
P('F11a', "A courtyard with a deep stone well, great clay storage jars full of oil and grain, and behind the wall rows of green vines and old, silver-green olive trees heavy with fruit. {NOPEOPLE}. {NOWRITE}. Rich, golden light. Medium-wide view.")
P('F12a', "In {HOUSEL}: a well-fed Israelite man of about forty leans back from a table full of bread, grapes, meat and wine, content, and does not see the old, worn wooden slave's yoke that hangs in the shadow on the wall behind him. {ONE}. Medium view.", 'I')
P('F20a', "On a hill terrace with vines a boy of about ten sits before his father, a man of about forty with a dark beard, and asks him an earnest question with one lifted hand. {TWO}. {LAND}. Medium view.")
R(6, 21, 's03e03c', 'A09b')
R(6, 22, 's03e01d', 'G19b'); R(6, 22, 's03e01f', 'J15a')
R(6, 23, 's03e03c', 'A20b')
P('F23a', "The father has taken his ten-year-old son on his arm and shows him the wide, green, sunlit land with its vineyards and villages below them; both are seen from behind. {TWO}. {LAND}. Wide view.")

# ===== G: chapter 7, chosen in love
P('G06a', "A bearded Israelite shepherd of about thirty finds one small, plain, shining pearl-white pebble among countless grey stones in a brook and holds it up to the light on his fingertips. {ONE}. Medium-close view.", 'I')
P('G07a', "{EMPTY}. One tiny group of brown tents, five or six, under a single tree in the middle of an immense plain; on the horizon all round the huge, dark walls and towers of great cities. {NOWRITE}. Very wide view.", 'I')
R(7, 8, 's03e03a', 'A04b'); R(7, 8, 's03e02b', 'L03c')
P('G09a', "Seen from the side, a line of people walks along the crest of a green hill at sunrise, grandparents, parents, children, and children's children, hand in hand, so long that both ends are lost in the light. {LANDFOLK}. Very wide view.", 'I')
P('G09b', "Evening: {MOSES_120}, sits on a stone, tired and peaceful, small children of {YOUNG}, leaning at his knees, and looks with them toward the last light over the hills beyond the Jordan. Medium view.", 'I')

NOTES = [
 "PAINTINGS unit. Text: selected whole verses of Deuteronomy 1-7, one beat per verse, cut from the BSB by program: " + '; '.join(f"{c}:{','.join(map(str, v))}" for c, v in sel.items()) + ". 5:1 is divided between narrator and Moses at 'said to them:'.",
 "Left out: 1:1-2, 4, 7, 9-18 (places, the judges), 22-24, 27-29, 34, 39-46 (parts of the refusal at Kadesh and the defeat at Hormah, told in s03e05c); 2:1-6, 8-13, 15-37 and 3:1-22, 29 (Edom, Moab, Ammon, the wars with Sihon and Og, told in s03e05e, the land east of the Jordan, told in s03e05g); 4:1-8, 10, 13-22, 25-28, 36-38, 40-49; 5:2, 5, 8-21 (the Ten Commandments in full are in s03e03a), 23-28, 30-33; 6:1-3, 13-19, 24-25; 7:1-5, 10-26 (the seven nations).",
 "Speakers: N narrator (1:3, 5; 5:1a), MO Moses at 120 (the voice of Moses in season 3), who speaks without quotation marks in the BSB from 1:6 on; G the LORD; PE the spies (1:25); SO the son (6:20).",
 "The listeners are the new generation (2:14): no white hair in the crowd but Moses. Joshua is about seventy (s03e05g).",
 "Borrowed pictures ('reuse') show what Moses remembers: the sea, the pillar, Sinai, the plagues, the tablets. God is never pictured: fire, cloud and light. In the memories Moses is eighty.",
 "T: heavens, fire, the cluster of grapes carried on a pole (Numbers 13:23), bands on hand and forehead, writing on doorposts (6:8-9). I: the bands as plain leather, the pebble (7:6), the yoke on the wall (6:12), the figures in exile (4:29-31), the graves of the first generation.",
 "Still ids: A-G = chapters 1-7, then verse and letter; layout.json is written by the build script, pictures are laid in the order of the calls.",
]
finish(ID, "Hear, O Israel", "Deuteronomy 1-7, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Deuteronomy 1 to 7.", "The imagery is artistic interpretation."], a['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
mixed = {b: o for b, o in ORDER.items() if len(o) > 1}; have = {b['id'] for b in author._beats}; assert set(ORDER) <= have, set(ORDER) - have; print('beats without a picture:', sorted(have - set(ORDER)))
beat_of = {i: b for b, o in ORDER.items() for i in o}
json.dump({"letters": {}, "beat_of": beat_of, "skip": [i for o in mixed.values() for i in o], "again": mixed, "cues": {"tension": ["A26a", "A35a"], "swell": ["F04a", "F05b"], "strike": None, "resolve": "G09a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
print(len(_reuse), 'reused')
