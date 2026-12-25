#!/usr/bin/env python3
"""Builds episodes/s06e03f/episode.json (Isaiah 32, 33, 35, 38 and Micah 1-7, selected whole verses). Run from the repo root. Paintings unit: no clips."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e03f'; d = L('s06e03d'); c = L('s06e03c'); m = L('s03e02c'); bl = L('s03e05e'); a0 = L('s02e02a')
C = {'ISAIAH': c['characters']['ISAIAH'], 'HEZEKIAH': L('s06e03b')['characters']['HEZEKIAH'], **{k: m['characters'][k] for k in ['MOSES', 'AARON', 'MIRIAM']}, 'BALAAM': bl['characters']['BALAAM'], 'BALAK': bl['characters']['BALAK'], 'ABRAHAM': next(v for k, v in L('s02e02b')['characters'].items() if v['ref'] == 'refs/REF-ABRAHAM.jpg')}
C['MICAH'] = {"name": "the prophet Micah of Moresheth", "ref": "refs/REF-MICAH-PROPHET.jpg", "voice": "am_fenrir -1", "desc": "the prophet Micah of Moresheth, a short, stocky, strong countryman of about fifty with sun-browned olive skin, a round, broad, furrowed face with a flat, wide nose, blazing amber-brown eyes under bristling reddish-grey brows, a bald crown with a ring of short, curly, reddish-grey hair and a short, bristly, reddish-grey beard, wearing a calf-length tunic of coarse ochre-brown wool, a sheepskin waistcoat with the fleece inside, a rope belt and heavy leather sandals"}
B = {k: d['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'GRAVE', 'NOBLOOD', 'EMPTY', 'JERU', 'JUD', 'HILLB', 'WALLB', 'RULERS', 'NATIONS', 'PROMISE']}
B.update({
 "BEDROOM": "a high, dim room of a palace with plain walls of dark cedar boards, a low bed with cream wool covers and one small clay oil lamp",
 "FARMBG": "Behind there are only small terraced fields and low stone walls, out of focus",
})
V = {('ISA', 32): [1, 2, 14, 15, 16, 17, 18], ('ISA', 33): [20, 21, 22], ('ISA', 35): list(range(1, 11)), ('ISA', 38): [9, 10, 14, 17, 19, 20],
     ('MIC', 1): [1, 3], ('MIC', 2): [1, 2], ('MIC', 3): [8, 9, 11, 12], ('MIC', 4): [3, 4], ('MIC', 5): [2, 4], ('MIC', 6): [1, 2, 3, 4, 5, 6, 7, 8], ('MIC', 7): [7, 8, 18, 19, 20]}
LAST = {('ISA', 32): 20, ('ISA', 33): 24, ('ISA', 35): 10, ('ISA', 38): 22, ('MIC', 1): 16, ('MIC', 2): 13, ('MIC', 3): 12, ('MIC', 4): 13, ('MIC', 5): 15, ('MIC', 6): 16, ('MIC', 7): 20}
sp = {(b, ch, v): ('HE' if ch == 38 else 'IS' if b == 'ISA' else 'G' if ch == 6 else 'LE') for (b, ch), n in LAST.items() for v in range(1, n + 1)}
beats([(b, ch, 1, n) for (b, ch), n in LAST.items()], sp)      # whole chapters first, so that every quotation opens and closes where the BSB does it
author._beats[:] = [b for b in author._beats if b['ref']['v'][0] in V[(b['ref']['book'], b['ref']['ch'])]]
for b in author._beats:      # outside of quotation marks the prophet himself speaks; the headings 38:9 and Micah 1:1 are the narrator's
    r = b['ref']; k = (r['book'], r['ch'], r['v'][0])
    for s in b['segs']:
        if s['sp'] == 'N' and k not in (('ISA', 38, 9), ('MIC', 1, 1)): s['sp'] = 'HE' if r['ch'] == 38 else 'IS' if r['book'] == 'ISA' else 'MI'
print(len(author._beats), 'beats', sum(len(s['text'].split()) for b in author._beats for s in b['segs']), 'words')
def P(i, prompt, tag='I'): S(i, prompt, '', tag)
REF('REF-MICAH-PROPHET', "Character reference sheet of {MICAH}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: Isaiah 32
P('A01a', "{ISAIAH}, stands on a flat roof above {JERU}, at daybreak and looks far into the distance with one hand lifted. {ONE}. {NOHALO}. Medium-wide view.")
P('A01b', "{PROMISE}: a king, seen from behind and far off, sits on a plain stone seat in an open gate, and before him a poor widow and a rich man stand side by side, both heard alike. {THREE}. {NOHALO}. {WALLB}. Wide view.", 'T')
P('A02a', "A shepherd boy and his three sheep sit safe and dry in the lee of a huge rock while a brown sandstorm sweeps over the desert behind it. Exactly one boy. Wide view.", 'T')
P('A02b', "A thin, clear stream of water runs over cracked, dry, reddish earth, and small green plants stand along both its edges. {NOPEOPLE}. Close view from low down.", 'T')
P('A14a', "The ruined, roofless hall of a forsaken palace of pale stone, grass and thistles between the slabs; three wild donkeys and a few grazing sheep stand in it. {NOPEOPLE}. Grey evening light. Wide view.", 'T')
P('A15a', "{EMPTY}. Broad, soft, bright rain falls from an open, light-filled sky on a bare, cracked desert, and where it falls the ground turns green. {FORMLESS}. Very wide view.", 'T')
P('A15b', "{PROMISE}: an orchard of fig, almond and pomegranate trees in full leaf and fruit stands where dunes of sand still lie at its edge. {NOPEOPLE}. Wide view.", 'T')
P('A16a', "At a rough well in a green field a strong bearded man in a brown tunic draws water for a poor old woman in a grey dress and lets her go first. {TWO}. {FARMBG}. Medium view.")
P('A17a', "Close view: the hands of an old farmer lie open and at rest on his knees in the evening sun, earth in the cracks of the skin. {HANDS}: exactly two hands.")
P('A18a', "{PROMISE}: a small village of low, flat-roofed stone houses among olive trees at evening, open doors, no wall and no guard, {JUD}, sitting together before the houses, a child asleep on a lap. Wide view.", 'T')

# ===== B: Isaiah 33, Zion
P('B20a', "{JERU}. It lies in deep, golden evening peace, sheep grazing on the green slopes before its open gate. Very wide view.", 'T')
P('B20b', "Close view: a strong wooden tent peg stands deep in firm green ground with a tight, well twisted rope round it, dew on the grass. {NOPEOPLE}.", 'T')
P('B21a', "{EMPTY}. {PROMISE}: a wide, calm, shining river with broad side arms flows between green banks; no ship, no boat, no oar on it. Very wide view.", 'T')
P('B22a', "Seen from behind, a crowd of {JUD}, stands on a hill with lifted open hands under an immense morning sky full of clear, warm light. {FORMLESS}. {NOHALO}. Wide view.")

# ===== C: Isaiah 35, the desert shall blossom
P('C01a', "{EMPTY}. A bare, stony desert at sunrise, and over its whole breadth thousands of small rose-red and white flowers have opened. Very wide view.", 'T')
P('C02a', "Close view of rose-red wild flowers opening between dry stones, drops of water on the petals. {NOPEOPLE}. Early light.", 'T')
P('C02b', "{EMPTY}. A green mountain range with huge, dark cedars, white mist in the valleys and clear golden light breaking over the highest ridge. {FORMLESS}. Very wide view.", 'T')
P('C03a', "Close view: a young woman's two hands take hold of an old man's limp, trembling hands and lift them. {HANDS}: exactly four hands. {HILLB}.", 'T')
P('C03b', "On a dusty road a sturdy young man in a brown tunic holds an exhausted old man in a grey tunic under the arms, whose knees give way. {TWO}. {HILLB}. Medium view.", 'T')
P('C04a', "Close view of {ISAIAH}, bending forward, speaking with great tenderness and strength to someone before him. {ONE}. {HILLB}. {NOHALO}.")
P('C04b', "A frightened family of {JUD}, father, mother and two children, sits close together by night under a rock and lifts its eyes to the first light on the horizon. {FOUR}. {NOHALO}. Medium-wide view.")
P('C05a', "Very close view of the face of an old Israelite man, his eyes open wide, clear and brown, seeing for the first time, wet with tears; a green leaf held close before them in his fingers. {ONE}. His eyes are natural, without any glow.", 'T')
P('C05b', "A young woman in a dull-red dress stands with one hand behind her ear under a blossoming tree full of small birds, and hears, amazed. {ONE}. Soft morning light. Medium view.", 'T')
P('C06a', "A bearded man of about thirty in a grey tunic leaps high into the air with both arms lifted on a green meadow; two old wooden crutches lie parallel in the grass beside him. {ONE}. {NOHALO}. Medium-wide view.", 'T')
P('C06b', "A rush of clear water breaks out of a dry rock face in the desert and pours foaming over the sand. {NOPEOPLE}. Medium-wide view.", 'T')
P('C07a', "A quiet pool with green reeds, tall papyrus and grass in the middle of a yellow desert, two white herons in the shallow water. {NOPEOPLE}. Wide view.", 'T')
P('C08a', "{EMPTY}. One broad, straight, raised road of pale, level stones runs through a blossoming desert toward a far, golden city on a hill. Very wide view.", 'T')
P('C08b', "On a broad, pale, level road {JUD}, old and young, walk side by side, seen from behind, away from us toward a far city on a hill. Medium-wide view.", 'T')
P('C09a', "A little girl of about five runs alone and without fear along a broad, pale road between flowers, her arms spread wide; no animal near or far. {ONE}. Medium-wide view.", 'T')
P('C10a', "{PROMISE}: a great, joyful procession of {JUD}, comes in through the open gate of a city of pale golden stone, singing, with small hand drums, green branches and wreaths of flowers on their heads. Wide view.", 'T')
P('C10b', "Close view of an old woman with a wreath of small wild flowers on her white hair, laughing with closed lips through the last tears, a child's cheek against hers. {TWO}. Warm light.", 'T')

# ===== D: Isaiah 38, the writing of Hezekiah
P('D09a', "{HEZEKIAH}, pale and thinner after his illness, sits at a low table by a window in the morning light and writes with a reed pen on a sheet of papyrus that is turned away from us. {ONE}. {NOWRITE}. {NOHALO}. Medium view.", 'T')
P('D10a', "Night in {BEDROOM}: {HEZEKIAH}, lies on the bed, grey-faced, his hair damp with sweat, and stares into the dark. {ONE}. No headband. Medium view.", 'T')
P('D10b', "Seen from inside a dark rock passage: a heavy, dark, half-open stone door, beyond it only blackness, and on this side the last strip of evening light on the floor. {NOPEOPLE}. {NOWRITE}. Medium-wide view.")
P('D14a', "A small grey dove sits alone, its feathers ruffled, on a stone window ledge against a dull, rainy sky. {NOPEOPLE}. Close view.", 'T')
P('D14b', "Close view of {HEZEKIAH}, lying on his side, his tired, wet eyes turned upward, his lips barely open. {ONE}. No headband. {NOHALO}. Dim lamplight.", 'T')
P('D17a', "Morning in {BEDROOM}: {HEZEKIAH}, sits upright on the edge of the bed, his face in the warm light of the window, one hand on his breast, breathing in as if for the first time. {ONE}. {NOHALO}. Medium view.", 'T')
P('D17b', "Seen from behind: a heavy, dark sack falls from a man's back into a deep, dark ravine; the man in a deep-blue robe stands upright at the edge and looks ahead into the light and does not turn round. {ONE}. {NOHALO}. Wide view.")
P('D19a', "A young father of Judah in a brown tunic sits at evening before his house with a boy and a girl on his knees and tells them something great, one hand lifted to the sky. {THREE}. {FARMBG}. Medium view.", 'T')
P('D20a', "In a court of pale golden stone {HEZEKIAH}, stands singing among six bearded musicians in white linen, who play small wooden lyres and harps. Exactly seven men. {NOHALO}. {WALLB}. Medium-wide view.", 'T')
P('D20b', "Close view: old fingers pluck the strings of a small wooden lyre in evening light. {HANDS}: exactly two hands. {NOWRITE}.", 'T')

# ===== E: Micah 1-3
P('E01a', "{MICAH}, walks alone with a staff out of a small farming village among low green hills, toward a road that leads up to the far mountains. {ONE}. Morning. Wide view.")
P('E01b', "Close view of {MICAH}, standing still, struck by what he sees before his inner eye, his brow furrowed. {ONE}. {NOHALO}. {FARMBG}.")
P('E03a', "{EMPTY}. Under a sky torn open by blinding light a whole range of high mountains trembles, rock breaks from the ridges and dust rises. {FORMLESS}. Very wide view.", 'T')
P('E21a', "Night: two of {RULERS}, sit up on a wide couch by a lamp, bend their heads together over a plan and move small stones on a cloth like fields. {TWO}. {NOWRITE}. Medium view.", 'T')
P('E22a', "At first light a rich man in a purple robe stands with folded arms at the edge of a small field, while two of his servants pull the boundary stone out of the ground; the old farmer stands by helpless. {FOUR}. {FARMBG}. Medium-wide view.", 'T')
P('E22b', "A farmer, his wife and their two small children go away from their little stone house with bundles on their backs, seen from behind, the door open behind them. {FOUR}. Grey light. Wide view.", 'T')
P('E38a', "{MICAH}, stands in the midst of a crowded street of the city, his fist on his breast, full of courage, and speaks aloud; {JUD}, stop and stare at him. {NOHALO}. {WALLB}. Medium-wide view.", 'T')
P('E39a', "{MICAH}, on the left, small and unafraid, points at three of {RULERS}, who look down on him from the top of a broad stair on the right. {FOUR}. {GRAVE}. {WALLB}. Medium-wide view.", 'T')
P('E3Ba', "Close view: under the edge of a table one hand in a wide purple sleeve takes a small leather bag from another hand. {HANDS}: exactly two hands. {NOWRITE}. Dim light.", 'T')
P('E3Bb', "Three of {RULERS}, lean back on cushions at a rich table, sure of themselves, and wave the warning away with ringed hands. {THREE}. Warm lamplight. Medium view.", 'T')
P('E3Ca', "{EMPTY}. A bare hill under a grey sky: heaps of rubble and broken pale walls, and over them ploughed furrows; on the top low, wild wood and thorn bushes. Very wide view.", 'T')

# ===== F: Micah 4-5
P('F43a', "By a blazing open forge a bearded smith beats a glowing iron sword flat on an anvil stone into the blade of a plough; finished ploughshares and curved pruning knives lie beside him. {ONE}. Medium view.", 'T')
P('F43b', "{PROMISE}: men of {NATIONS}, lay down spears and shields in one great heap on a green meadow and hold out their open hands to one another. {NOBLOOD}. Wide view.", 'T')
P('F44a', "An old man and his wife sit under the vine and the fig tree before their small stone house, grapes hanging over them, a lamb asleep at their feet. {TWO}. Golden evening light. Medium-wide view.", 'T')
P('F52a', "Bethlehem, a very small hill village of a few low, flat-roofed stone houses among terraced fields, at the first light of day under one wide, clear sky. {EMPTY}. Very wide view.", 'T')
P('F52b', "Seen from a dark hillside: the tiny village on its hill, one single small window lit in the deep blue night, and above it an endless depth of stars. {NOPEOPLE}. No one star is bigger than the others. Very wide view.")
P('F54a', "A shepherd, seen from behind and from far off, stands with his staff on a high ridge against the bright morning light, and round him a great flock of sheep rests in peace. {ONE}. {NOHALO}. Wide view.", 'T')
P('F54b', "{EMPTY}. Seen from very high: green hills, plains, far islands and the shining sea lie in one calm morning light out to the curve of the horizon. Very wide view.", 'T')

# ===== G: Micah 6, the LORD's case
P('G61a', "{MICAH}, stands alone on a rock in a wide valley and calls out to the high mountains round him, both arms spread. {ONE}. {NOHALO}. Wide view.", 'T')
P('G62a', "{EMPTY}. Ancient, dark, silent mountains stand like a court of witnesses in a half circle round an empty plain under a heavy sky. Very wide view.", 'T')
P('G62b', "Seen from low down: huge, dark, bare roots of rock, the foundations of a mountain, go down into the earth under a heavy sky; one small olive tree grows at their foot. {NOPEOPLE}. Medium-wide view.", 'T')
P('G63a', "Close view of the faces of an old man, a young man and a woman of Judah side by side, ashamed, their eyes lowered. {THREE}. {GRAVE}. {WALLB}. Soft light from above.")
P('G64a', "Seen as a memory with dim edges: a dense crowd of freed Israelite slaves in worn wool tunics streams out through a high gate of mud brick into the red dawn, seen from behind. Wide view.", 'T')
P('G64b', "Seen as a memory with dim edges: {MOSES}, in the middle, {AARON}, on the left and {MIRIAM}, on the right stand side by side on a desert hill and look ahead. {THREE}. {NOHALO}. Medium view.", 'T')
P('G65a', "Seen as a memory with dim edges: on a high, bare rock {BALAAM}, stands with lifted open hands beside {BALAK}, who wrings his hands in anger; far below lies a great camp of tents. {TWO}. Medium-wide view.", 'T')
P('G65b', "Seen as a memory with dim edges: a long line of Israelites crosses a dry, stony river bed from right to left in clear morning light, a far wall of water standing at the edge of the picture. Very wide view.", 'T')
P('G66a', "A rich man in a dark-red robe kneels with bowed forehead on the pavement of a wide court, two fine, living, year-old calves on a rope beside him. {ONE}. {NOBLOOD}. {WALLB}. Medium-wide view.", 'T')
P('G67a', "Thousands of living rams stand pressed together on a wide plain up to the horizon, their horns shining in the sun. {NOPEOPLE}. Wide view.", 'T')
P('G67b', "Golden olive oil runs in a broad, slow stream over pale stones out of many overturned jars. {NOPEOPLE}. {NOWRITE}. Close view.", 'T')
P('G68a', "Close view of {MICAH}, his anger gone, speaking softly and earnestly to one man. {ONE}. {NOHALO}. {WALLB}. Warm light.", 'T')
P('G68b', "At a market stall an honest merchant lets the full pan of a simple bronze hand balance sink in favour of a poor widow and smiles at her with closed lips. {TWO}. {NOWRITE}. {WALLB}. Medium view.")
P('G68c', "A bearded man in a brown tunic kneels in the dust of a road and binds up the bruised foot of a stranger in a grey cloak. {TWO}. {HILLB}. {NOBLOOD}. Medium view.")
P('G68d', "An old man, bent and small, walks at daybreak along a quiet field path toward a wide, soft, golden light on the horizon, seen from behind. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")

# ===== H: Micah 7
P('H07a', "{MICAH}, sits alone on a low stone wall at night, wrapped in his cloak, and looks to the east and waits. {ONE}. {NOHALO}. Moonlight. Medium-wide view.", 'T')
P('H08a', "In a dark pit of rubble a man in a grey tunic has raised himself on one knee and lifts his face; one clear beam of morning light falls on him from above. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.", 'T')
P('H18a', "Close view of a man of Judah of about forty with a dark beard, kneeling, his face lifted, the burden gone from it, tears of relief on his cheeks. {ONE}. {NOHALO}. Clear morning sky behind.")
P('H18b', "{EMPTY}. A black thundercloud draws away over the hills, and the whole land before it lies washed and shining in the evening sun. Very wide view.")
P('H19a', "Seen under water: a dark, heavy stone sinks through deep, blue-green sea down into the blackness, a last thread of small bubbles above it. {NOPEOPLE}. Medium view.", 'T')
P('H19b', "{EMPTY}. The wide, open sea at evening, smooth to the horizon, no trace of anything on it. Very wide view.", 'T')
P('H20a', "Seen as a memory with dim edges: {ABRAHAM}, stands at night before his tent and lifts his face to an endless, starry sky. {ONE}. {NOHALO}. Wide view.", 'T')
P('H20b', "Morning over {JERU}. On the road to it {MICAH}, seen from behind, small, his staff in his hand, stands still and looks at it. {ONE}. {NOHALO}. Very wide view.")

# xAI refused all generation from 25 Dec 2026 19:03 UTC on: these seven were never made (A01a: both takes show a Greek temple). The five of Hezekiah are replaced by pictures borrowed from s06e03b.
UNMADE = ['A01a', 'D09a', 'D10a', 'D14b', 'D17a', 'D20a', 'G62b']
author._stills[:] = [x for x in author._stills if x['id'] not in UNMADE]; author._clips[:] = [x for x in author._clips if x['from'] not in UNMADE]
b3 = L('s06e03b'); _reuse = []
for rid, still, v in [('R38a', 'A06a', '38:9'), ('R38b', 'A03a', '38:14'), ('R38c', 'B05a', '38:17'), ('R38d', 'C26b', '38:19'), ('R38e', 'B04a', '38:20')]:
    _reuse.append({"id": rid, "v": v, "unit": 's06e03b', "still": still, "take": b3['selects'][still], "clip": None, "tag": 'I', "shows": next(x['prompt'] for x in b3['stills'] if x['id'] == still)[:140]})

NOTES = [
 "Text: selected, whole verses, every word verbatim BSB, one beat per verse. Spoken: Isaiah 32:1-2, 14-18; 33:20-22; 35:1-10; 38:9-10, 14, 17, 19-20; Micah 1:1, 3; 2:1-2; 3:8-9, 11-12; 4:3-4; 5:2, 4; 6:1-8; 7:7-8, 18-20. Left out: the rest of these chapters; Isaiah 31 (trust in Egypt) and 34 (judgment on Edom) whole; Isaiah 36, 37 and 39, whose story is told from 2 Kings 18-20 in s06e03b and s06e03c; Micah 4:1-2, which stands almost word for word in Isaiah 2 (s06e03d).",
 "Speakers: N narrator (the headings Isaiah 38:9 and Micah 1:1), IS Isaiah, HE Hezekiah (38:10-20), MI Micah, G the LORD (the quotation in 6:1-5), LE the leaders (the quotation in 3:11).",
 "Still ids: A = Isaiah 32, B = 33, C = 35, D = 38; E, F, G, H = Micah: the first figure is the chapter, the second the verse (E3B = 3:11, E3C = 3:12; E01, E03 = chapter 1; H = chapter 7 with two figures for the verse). A paintings unit: no clips.",
 "Isaiah 32:1 and Micah 5:2, 4: the king and the ruler are seen only from behind and far off; the film does not say here who he is. Matthew 2:6 quotes Micah 5:2 in s08e01b. Isaiah 35:5-6: the healed are ordinary people of the promise; Matthew 11:5 comes back to it.",
 "Micah 6:7 'Shall I present my firstborn' is spoken and not pictured. God is never shown: light, sky, voice.",
 "Five pictures of Hezekiah are borrowed from s06e03b (list 'reuse'); lay the shots with pipeline/layreuse.sh.",
 "New sheet: REF-MICAH-PROPHET (MICAH; not the Micah of Judges 17). Sheets of others: ISAIAH, HEZEKIAH, MOSES, AARON, MIRIAM, BALAAM, BALAK, ABRAHAM. Micah's looks and age are I.",
]
finish(ID, "What Does the LORD Require", "Isaiah 32-38; Micah", C, B, {'IS': 'bm_daniel -1', 'HE': 'am_michael 1', 'G': 'bm_george -2', 'MI': 'am_fenrir -1', 'LE': 'am_echo'}, NOTES, ["Every spoken word is Scripture: selected verses of Isaiah 32 to 38 and Micah.", "The imagery is artistic interpretation."], d['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
MAP = {}
for s in author._stills:
    if s['tag'] == 'REF': continue
    i = s['id']; t = i[1:3]
    ch, v = {'A': (32, None), 'B': (33, None), 'C': (35, None), 'D': (38, None), 'H': (7, None)}.get(i[0], (None, None))
    if ch: v = int(t)
    elif t in ('01', '03') and i[0] == 'E': ch, v = 1, int(t)
    else: ch, v = int(t[0]), int(t[1], 16)      # B = 11, C = 12
    MAP[i] = f"b{'isa' if i[0] in 'ABCD' else 'mic'}{ch}_{v:02d}"
MAP.update({r['id']: f"bisa38_{int(r['v'].split(':')[1]):02d}" for r in _reuse})
ids = [b['id'] for b in author._beats]; assert set(MAP.values()) == set(ids), set(MAP.values()) ^ set(ids)
p = f'episodes/{ID}/layout.json'; lay = json.load(open(p)) if os.path.exists(p) else {"min_shot": 2.8, "cues": {"tension": ["E22b", "E3Ca"], "swell": ["C10a", "C10b"], "resolve": "H18a"}}
lay['beat_of'] = MAP; json.dump(lay, open(p, 'w'), indent=1)
