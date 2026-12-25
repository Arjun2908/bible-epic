#!/usr/bin/env python3
"""Builds episodes/s04e01f/episode.json and layout.json (Joshua 22-24, selected verses). Run from the repo root. PAINTINGS unit: no clips of its own.
Joshua 24:2-7 retells Genesis and Exodus: those pictures are borrowed (R) with their banked clips. Pictures are laid in the order in which P and R are called."""
import sys, json; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's04e01f'; c4 = L('s04e01c'); d4 = L('s04e01d'); b4 = L('s04e01b')
C = {'JOSHUA_OLD': c4['characters']['JOSHUA_OLD'], 'PHINEHAS': L('s03e05e')['characters']['PHINEHAS']}
B = {k: d4['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'HEADS', 'HILLBG', 'VILL', 'MAPVIEW']}
B.update({k: b4['blocks'][k] for k in ['TENTM', 'ISRM', 'ELDERSI', 'HILLS']}); B['SHECHEM'] = L('s02e03e')['blocks']['SHECHEM']; B['COFFIN'] = L('s02e05c')['blocks']['COFFIN']
B.update({
 "NOWRITE": "No writing, no letters, no signs and no pictures on anything",
 "EMPTY": "A pure landscape with no human being in it: not one person, figure or silhouette anywhere, near or far",
 "REUB": "a stocky man of about fifty in an ochre-yellow knee-length wool tunic with a short grey-black beard",
 "GAD": "a tall, broad man of about forty-five in a dark-red knee-length wool tunic with a long black beard",
 "MANA": "a lean man of about fifty-five in a dull-blue knee-length wool tunic with a grey beard",
 "EASTM": "bearded Israelite men with warm olive-brown skin in knee-length wool tunics of ochre-yellow, dark red and dull blue, with leather belts",
 "WALTAR": "one huge, high, square altar of rough, uncut, pale fieldstones, as high as three men, broad and massive, with a flat, bare top; no steps, no fire, no smoke, nothing lying on it",
 "JORDAN": "the river Jordan, a calm, green, winding river between reeds and tamarisks in a deep, warm valley, brown hills beyond it",
 "SHILOH": "a wide, green, open valley among low, stony hills, where {TENTM}, stands",
 "OAK": "one very old, mighty oak with a wide, dark crown",
 "BIGSTONE": "one large, upright, rough, uncut grey stone, higher than a man, smooth on no side and without any mark",
 "IDOLS": "small, crude household idols of clay and dull bronze, no longer than a finger, like broken toys, not human in shape",
 "GOODLAND": "green hills with stone terraces, vineyards, old olive groves and fields of ripe wheat",
 "OLDBG": "Behind there is only the soft, hazy green of a hillside, out of focus: no buildings",
 "PEOPLEJ": "a great, dense crowd of {HEBREWS}",
})
B = {k: v.replace('{TENTM}', B['TENTM']).replace('{HEBREWS}', B['HEBREWS']) for k, v in B.items()}
VO = {"JO": C['JOSHUA_OLD']['voice'], "PI": C['PHINEHAS'].get('voice') or "am_liam -1", "EA": "am_onyx", "ME": "am_eric", "PE": "am_echo"}
C['PHINEHAS'] = {**C['PHINEHAS'], 'voice': VO['PI']}
n = 0
def say(ch, v, who=None, open_=False):      # words inside the double quotation marks go to who (a list: one speaker per quotation); open_ = the quotation was opened in an earlier (perhaps left out) verse
    global n
    segs = []; inq = open_; q = 0
    for part in re.split('([“”])', bsb.verse('JOS', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert who or not inq, (ch, v); w = who if not isinstance(who, list) else who[min(q, len(who) - 1)]
            segs.append({"sp": w if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bjos{ch}_{v:02d}", "ref": {"book": 'JOS', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(22, 1), (22, 2, 'JO'), (22, 4, 'JO', 1), (22, 6), (22, 10), (22, 11, 'ME'), (22, 12), (22, 13), (22, 15), (22, 16, 'PI'), (22, 17, 'PI', 1), (22, 21), (22, 22, 'EA'), (22, 24, 'EA', 1), (22, 26, 'EA', 1), (22, 27, 'EA', 1), (22, 31, 'PI'), (22, 33), (22, 34, 'EA'),
          (23, 1), (23, 2, 'JO'), (23, 3, 'JO'), (23, 6, 'JO', 1), (23, 8, 'JO', 1), (23, 11, 'JO', 1), (23, 14, 'JO', 1), (23, 16, 'JO', 1),
          (24, 1), (24, 2, 'JO'), (24, 3, 'JO', 1), (24, 4, 'JO', 1), (24, 5, 'JO', 1), (24, 6, 'JO', 1), (24, 7, 'JO', 1), (24, 9, 'JO', 1), (24, 10, 'JO', 1), (24, 11, 'JO', 1), (24, 13, 'JO', 1), (24, 14, 'JO', 1), (24, 15, 'JO', 1), (24, 16, 'PE'), (24, 18, 'PE', 1), (24, 19, 'JO'), (24, 21, 'PE'), (24, 22, ['JO', 'PE']),
          (24, 23, 'JO'), (24, 25), (24, 26), (24, 27, 'JO'), (24, 28), (24, 29), (24, 31), (24, 32)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bjos{ch}_{v:02d}", []).append(i)
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[k]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): put({'A': 22, 'B': 23, 'C': 24}[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)

# ===== A: chapter 22, the altar called Witness
P('A01a', "{JOSHUA_OLD}, stands on the right before {SHILOH}; and facing him on the left stands a close group of {EASTM}, their spears laid on the ground before them, and listen. {GRAVE}. Clear morning light. Wide view, from the side.")
P('A02a', "Close view of {JOSHUA_OLD}, speaking warmly to someone on the left, gratitude in his old eyes. {ONE}. {NOHALO}. {OLDBG}.")
P('A02b', "Close view of three men side by side: {REUB}, {GAD}, and {MANA}, sunburnt and scarred by years of war, listening, moved. {THREE}: three men. {GRAVE}. {OLDBG}.")
P('A04a', "{JOSHUA_OLD}, seen from behind, points with an outstretched arm across {JORDAN}. {ONE}. Wide view from a hill.")
P('A04b', "Painted as something spoken of, in soft golden light: a wife with a small boy and a girl stands before a low fieldstone house in green hill pastures and shades her eyes with her hand, looking for someone far away. No men. Medium-wide view.", 'I')
P('A06a', "{JOSHUA_OLD}, lifts both open hands in blessing over a crowd of {EASTM}, who bow their heads before him. {GRAVE}. {NOHALO}. {OLDBG}. Medium-wide view.")
P('A06b', "Seen from behind: a long column of {EASTM}, with loaded donkeys, cattle and flocks, goes down a dusty road into the valley of {JORDAN}. Evening light. Very wide view.")
P('A10a', "Many {EASTM}, haul big pale fieldstones on wooden sledges and with ropes to the bank of {JORDAN}, where the lowest courses of a great square structure of rough stones already lie. Wide view.")
P('A10b', "{WALTAR}. It stands alone and enormous on the bank of {JORDAN}, in low golden light; some tiny men at its foot show how big it is. Very wide view, from low down.")
P('A11a', "A dusty, breathless messenger of about twenty-five with a short black beard in a brown tunic kneels on one knee before three {ELDERSI}, and points back over his shoulder; the elders are alarmed. {FOUR}: four men. {HILLBG}. Medium view, from the side.")
P('A11b', "Alarm in the hill country: before {VILL}, {HEBREWS}, run together, stop their work and point toward a far, hazy river valley; every hand is empty. Wide view.", 'I')
P('A12a', "{SHILOH}; before it a great host of {ISRM}, streams together from all sides, a forest of upright spears. {GRAVE}. Dark, cloudy sky. Very wide view.")
P('A12b', "Close view of {ISRM}, shoulder to shoulder in the front row, their faces hard and troubled, their spears upright. {GRAVE}. {HILLBG}.")
P('A13a', "{PHINEHAS}, walks first along a stony road down toward a green river valley, a plain staff in his hand, and behind him come ten dignified chiefs in long robes of brown, grey, cream and dull green. {GRAVE}. Seen from the front. Wide view.")
P('A15a', "On open pasture, {PHINEHAS}, with several {HEADS}, behind him, stands on the right; facing him on the left, a few steps away, stand {REUB}, {GAD}, and {MANA}, taken aback. A gap of open grass lies between the two groups. {GRAVE}. Wide view, from the side.")
P('A16a', "Close view of {PHINEHAS}, speaking with burning earnestness, his brows drawn together. {ONE}. {NOHALO}. {OLDBG}.")
P('A16b', "{PHINEHAS}, seen from behind in the foreground, points with one arm at {WALTAR}, that towers far off by the river. {ONE}. Wide view.")
P('A17a', "Painted as a memory in sick, yellow-grey light: a deserted lane between low cloth tents, all their curtains drawn shut, and a row of fresh, plain heaps of stones, graves, on the bare plain behind. {NOPEOPLE}. {NOWRITE}, no crosses. Wide view.")
P('A21a', "{REUB}, {GAD}, and {MANA}, stand close together, shocked, their open, empty hands lifted before their chests to swear that they are innocent. {THREE}: three men. {OLDBG}. Medium view.")
P('A22a', "{GAD}, has sunk to his knees and lifts his face and both open hands to a wide, bright, cloudy sky. {ONE}. {NOHALO}. {OLDBG}. Medium-wide view.")
P('A22b', "Close view of {REUB}, tears in his eyes, speaking with all his heart. {ONE}. {NOHALO}. {OLDBG}.")
P('A24a', "Painted as something feared that has not happened, in pale, cold light: on the near bank of a broad river stands a small group of children and young people in ochre-yellow, dark red and dull blue, shut out, and looks across the water at people on the far bank who have turned their backs on them. Wide view, from behind the children.", 'I')
P('A26a', "{MANA}, crouches and lays the last flat fieldstone on the edge of a high wall of rough, pale stones, thoughtful and careful. {ONE}. The river valley far below. Medium view.", 'I')
P('A27a', "{WALTAR}. {JORDAN}, flows quietly past it in clear morning light; on its bare top grows a tuft of grass. {NOPEOPLE}. Wide view.")
P('A27b', "Painted as something hoped for, in soft, golden light: a grandfather with a white beard in a dull-blue tunic stands with a small boy and a small girl before the huge rough stones of a high altar, one hand laid on the stone, and tells them its story. {THREE}. Medium-wide view.", 'I')
P('A31a', "{PHINEHAS}, his stern face loosened in relief, grasps {REUB}, by both forearms; the two look at each other. {TWO}. {OLDBG}. Medium view, from the side.")
P('A31b', "{PHINEHAS}, stands on the left and lifts his face to a wide, clearing sky, his eyes wet, his hands open at his sides, while behind him {HEADS}, breathe out in relief. {NOHALO}. {OLDBG}. Medium-wide view.")
P('A31c', "A wide, green river valley after a storm: dark clouds draw away, and broad, warm sunlight falls on pastures with grazing flocks. {EMPTY}. Very wide view.", 'I')
P('A33a', "{HEBREWS}, a great crowd, before {SHILOH}, lift their open hands to the sky in thanks, and spears lie in heaps on the ground. {NOHALO}. Warm, clear light. Wide view.")
P('A33b', "Close view: a bronze-headed spear is laid down on the grass by a man's hand, beside a shield of brown hide. {HANDS}: exactly one hand.", 'I')
P('A34a', "Evening. {WALTAR}. It stands between the river and the hills, and on both banks of {JORDAN}, small groups of people stand and look at it in peace. Very wide view.")

# ===== B: chapter 23, 'I am old'
P('B01a', "{GOODLAND}, in the light of late afternoon, and among them {VILL}, with peaceful smoke; people work in the fields, no one carries a weapon. Very wide view.")
P('B01b', "Close view: one old, wrinkled, spotted hand rests on the top of a plain, straight wooden staff. {HANDS}: exactly one hand, coming from a long sleeve of cream wool under a rust-red cloak. {OLDBG}.")
P('B02a', "{JOSHUA_OLD}, sits on a flat boulder under a tree, bent and white-haired; round him in a half circle stand {ELDERSI}, and {HEADS}. {GRAVE}. {HILLBG}. Wide view.")
P('B03a', "Close view of {JOSHUA_OLD}, looking up from his staff, his old eyes clear and awake. {ONE}. {NOHALO}. {OLDBG}.")
P('B03b', "Painted as a memory in dusty golden light: across a wide valley a routed army of tiny, distant men streams away over the hills under one huge, bright bank of cloud. No bodies. {NOWRITE}. Very wide view.")
P('B06a', "Close view: an open leather scroll lies on a cream cloth on a flat stone, turned away from us so that only its plain, blank back and wooden rollers are seen; beside it lies an old hand. {HANDS}: exactly one hand. {NOWRITE}.")
P('B06b', "One straight, narrow, pale path runs exactly through the middle of a green plain toward the hills, without a bend to the right or to the left. {EMPTY}. Wide view.", 'I')
P('B08a', "Close view: a strong young hand and an old hand grasp each other firmly by the wrist. {HANDS}: exactly two hands, one from a brown sleeve, one from a cream sleeve. {OLDBG}.", 'I')
P('B11a', "{JOSHUA_OLD}, has risen and stretches one open, trembling hand toward {ELDERSI}, who stand before him, moved. {NOHALO}. {HILLBG}. Medium-wide view, from the side.")
P('B14a', "{JOSHUA_OLD}, stands alone on a hill at sunset, seen from behind, leaning on his staff, a long path before him that leads away into golden light. {ONE}. {NOHALO}. Very wide view.")
P('B14b', "Close view: a hand lets ripe, golden grains of wheat run onto a full, overflowing clay jar of grain; beside it lie grapes, figs and olives. {HANDS}: exactly one hand.", 'I')
P('B16a', "Close view of {JOSHUA_OLD}, his face now full of grave warning, one finger lifted. {ONE}. {NOHALO}. Dark clouds behind him.")
P('B16b', "{EMPTY}. Painted as a warning, in dead grey light: terraces with withered vines and burnt fields, broken walls and an empty fieldstone house under a black sky. Wide view.", 'I')

# ===== C: chapter 24, the covenant at Shechem
P('C01a', "{SHECHEM}. On the open ground before the town {PEOPLEJ}, gathers from all sides, families, elders and children, thousands of people, small. Clear morning light. Very wide view.")
P('C01b', "{JOSHUA_OLD}, stands on a flat rock under {OAK}, before a great crowd that fills the valley, seen from behind. {NOHALO}. Wide view.")
R(24, 2, 's01e03b', 'S2'); R(24, 2, 's01e03b', 'R1')
R(24, 3, 's02e01a', 'E3'); R(24, 3, 's02e01a', 'F1'); R(24, 3, 's02e02c', 'F1')
R(24, 4, 's02e03a', 'A27a'); R(24, 4, 's02e03g', 'A08a'); R(24, 4, 's02e05a', 'A01b')
R(24, 5, 's03e01d', 'G06a'); R(24, 5, 's03e02a', 'L51a')
R(24, 6, 's03e02a', 'L37a'); R(24, 6, 's03e02b', 'M08a'); R(24, 6, 's03e02b', 'M13c')
R(24, 7, 's03e02b', 'M10a'); R(24, 7, 's03e02b', 'M24a'); R(24, 7, 's03e02b', 'M27a'); R(24, 7, 's03e02b', 'M27c'); R(24, 7, 's03e02d', 'P01b')
P('C09a', "Painted as a memory: on a high, bare cliff stands a heavy, dark-bearded king in a purple robe, seen from behind, his fists clenched, and looks down on a wide camp of countless low tents in the plain below. {ONE}. Very wide view.")
P('C10a', "Painted as a memory: on a mountain top at sunrise an old, bearded seer in a dark-striped mantle, seen from behind, his arms spread wide over a camp far below, which lies in golden light; on seven small stone heaps beside him thin smoke rises. {ONE}. {NOHALO}. Wide view.")
P('C11a', "Painted as a memory: a very long column of {HEBREWS}, walks over the dry, stony bed of a river between reeds toward green palm groves on the far side. Very wide view, from behind.")
P('C11b', "Painted as a memory: a fallen, long wall of tan mud brick lies in a great heap of rubble and dust before palm trees. {NOPEOPLE}. No bodies. Wide view.")
P('C13a', "{GOODLAND}, in rich evening light; an Israelite family picks grapes in a vineyard in the foreground, a full basket between them. Wide view.")
P('C13b', "Close view: old, gnarled olive branches heavy with ripe olives, and a brown hand that picks them. {HANDS}: exactly one hand.")
P('C14a', "Close view: a man's hand opens and lets {IDOLS}, fall into the dust. {HANDS}: exactly one hand.", 'I')
P('C15a', "{JOSHUA_OLD}, stands upright on the rock and stretches out one arm toward the people, his cloak dark against a bright sky. {ONE}. {NOHALO}. Medium view, from below.")
P('C15b', "Very close view of the face of {JOSHUA_OLD}, unshakable, his eyes full of quiet fire. {ONE}. The eyes are quite natural, without glow. {NOHALO}. {OLDBG}.")
P('C15c', "{JOSHUA_OLD}, stands before a simple fieldstone house, and round him stand his grown sons and daughters, their wives and husbands and small children, close together, all looking ahead, calm and firm. {GRAVE}. {NOHALO}. Medium-wide view.", 'I')
P('C16a', "{PEOPLEJ}, calls out with one voice, faces lifted, every hand empty. {HILLBG}. Medium-wide view.")
P('C18a', "Close view of the faces of three Israelites in a crowd: an old woman with a cream head scarf, a bearded man of forty and a young man, deeply moved, speaking. {HILLBG}.")
P('C18b', "Painted as a memory: a wide river valley and green hills at sunrise, over which a high, dense, bright bank of cloud moves on before a tiny, endless column of people. Very wide view.", 'I')
P('C19a', "{JOSHUA_OLD}, shakes his head and holds up one flat hand against the crowd before him, seen from behind. {GRAVE}. {NOHALO}. Dark clouds have come up over the hills. Medium-wide view.")
P('C19b', "{EMPTY}. A great storm cloud, lit from within by golden-white light, stands over a dark mountain and the small trees of a valley. No face and no shape in the cloud. Very wide view.", 'I')
P('C21a', "{PEOPLEJ}, press forward and stretch their open, empty right hands toward someone on the left, earnest and resolute. {HILLBG}. Medium view.")
P('C22a', "{JOSHUA_OLD}, stands on the right on the flat rock and looks from face to face over the people in the front row on the left, who meet his eyes. {GRAVE}. {NOHALO}. Medium-wide view, from the side.")
P('C23a', "Under {OAK}, people throw {IDOLS}, and rings into a pit in the ground; three men and a woman stand at its edge. {FOUR}. {GRAVE}. Medium-wide view.", 'I')
P('C25a', "{JOSHUA_OLD}, on the right and three {ELDERSI}, on the left lift their open right hands to an oath, facing each other. {FOUR}: four men. {NOHALO}. {HILLBG}. Medium view, from the side.")
P('C26a', "{JOSHUA_OLD}, sits on a stone and writes with a reed pen in a scroll on his knees; the scroll is turned away from us, only its blank back is seen. {ONE}. {NOWRITE}. {NOHALO}. {OLDBG}. Medium view.")
P('C26b', "Six bearded Israelite men in wool tunics pull with ropes and push with their shoulders to raise {BIGSTONE}, under {OAK}. Medium-wide view.")
P('C27a', "{BIGSTONE}. It stands upright under {OAK}, and {JOSHUA_OLD}, lays one flat hand on it and speaks to people outside the picture on the left. {ONE}. {NOHALO}. Medium view.")
P('C27b', "Close view: an old, wrinkled hand lies flat on the rough, grey surface of a big stone. {HANDS}: exactly one hand, coming from a long cream wool sleeve. Dappled light.")
P('C28a', "Seen from a hill: many separate columns of families with donkeys and flocks part from one green valley and go in all directions over the hills, each on its own road, in evening light. Very wide view.")
P('C29a', "An empty, flat boulder under a tree at dusk; a plain, straight wooden staff leans against it, and a folded rust-red wool cloak lies on it. {NOPEOPLE}. Medium view.", 'I')
P('C29b', "Dawn: a long, silent procession of {HEBREWS}, seen from behind, climbs a green mountain slope toward a low cave in the rock; far in front four men carry a wooden bier with a body wrapped wholly in white linen. {GRAVE}. Very wide view.")
P('C31a', "Early morning in the hill country: old and young {HEBREWS}, stand together before {SHILOH}, with bowed heads. {NOHALO}. Wide view.")
P('C31b', "Close view: an old man with a long white beard in a grey robe sits by a low evening fire and tells a story to three children, who look up at him. {FOUR}. {NOHALO}. Warm firelight.", 'I')
P('C32a', "{COFFIN}, very old and weathered, stands on the grass beside an open, stone-lined grave on a plot of land with olive trees; six {ELDERSI}, stand round it with bowed heads. {GRAVE}. {NOWRITE}, no crosses. Medium-wide view.")
P('C32b', "{SHECHEM}. In the foreground a plain, long heap of white stones lies among olive trees and red anemones in the first sunlight. {NOPEOPLE}. {NOWRITE}, no crosses. Wide view.")

NOTES = [
 "Text: selected, whole verses of Joshua 22 to 24; every word verbatim BSB, one beat per verse. Spoken: 22:1-2, 4, 6, 10-13, 15-17, 21-22, 24, 26-27, 31, 33-34; 23:1-3, 6, 8, 11, 14, 16; 24:1-7, 9-11, 13-16, 18-19, 21-23, 25-29, 31-32. The other verses are left out; nothing is summed up.",
 "Speakers: N narrator; JO Joshua (also where he hands on the words of the LORD, 24:2-13); PI Phinehas for the delegation; EA one speaker for Reuben, Gad and Manasseh; ME the messengers of 22:11; PE the people.",
 "Still ids: A = chapter 22, B = 23, C = 24, then verse and letter; R = borrowed pictures with their clips (24:2-7), listed under 'reuse'. layout.json is written by this script. Tags: T from the text, I inferred, D dramatized.",
 "Sheets: Joshua is JOSHUA_OLD of s04e01c, Phinehas the sheet of s03e05e (the text gives no year for chapter 22). The leaders of the eastern tribes are blocks (REUB, GAD, MANA), known by the colour of their tunics (I). Balak and Balaam (24:9-10) are seen from behind.",
 "22:10 'imposing altar': a high square of uncut stones without fire or offerings (22:26). On which bank it stood is read differently; the pictures show it beside the river and do not decide. 24:7 'darkness': the pillar of cloud between the camps. 24:11: the fighting at Jericho is only a fallen wall.",
 "24:14, 23 the foreign gods are small broken things without a human shape; no worship is shown. 24:26 the scroll is never readable. God is never a figure: cloud and light. Joshua's death is a staff and a folded cloak, his burial a wrapped body far off.",
 "24:32 the coffin is that of s02e05c (Genesis 50:26); the plot is the one bought in Genesis 33:19.",
]
finish(ID, "Choose This Day", "Joshua 22-24, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Joshua 22 to 24.", "The imagery is artistic interpretation."], d4['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {b['id'] for b in author._beats}; assert set(ORDER) <= have, set(ORDER) - have; print('beats without a picture:', sorted(have - set(ORDER)))
LX = json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {}
beat_of = {i: b for b, o in ORDER.items() for i in o}
json.dump({"letters": {}, "beat_of": beat_of, "min_shot": 2.6, "cues": {"tension": ["A11a", "A17a"], "swell": ["C15a", "C16a"], "strike": "C27a", "resolve": "C32b"}, **LX}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
wc = {b['id']: sum(len(s['text'].split()) for s in b['segs']) for b in author._beats}
for b, o in ORDER.items():
    if not 8 <= wc[b] / len(o) <= 27: print('  words per picture', b, wc[b], len(o))
print(len(_reuse), 'reused')
