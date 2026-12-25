#!/usr/bin/env python3
"""Builds episodes/s06e05f/episode.json (Jeremiah 37-43 and 51:59-64, selected verses). Run from the repo root. PAINTINGS unit: no clips. The fall of the city itself is told in s06e05c: some of its pictures are borrowed (R)."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e05f'; d = L('s06e05d'); c5 = L('s06e05c'); b5 = L('s06e05b')
EX = L('s06e05e')['characters']
C = {'JEREMIAH_O': EX['JEREMIAH_O'], 'BARUCH': EX['BARUCH'],
 'ZEDEK_32': c5['characters']['ZEDEK_32'], 'NEBUZAR': c5['characters']['NEBUZAR'], 'GEDALIAH': c5['characters']['GEDALIAH'],
 'EBED': {"name": "Ebed-melech the Cushite", "ref": "refs/REF-EBED-MELECH.jpg", "voice": "am_michael -2",
  "desc": "Ebed-melech the Cushite, a tall, broad-shouldered man of about forty from Cush, with very dark brown skin, a smooth, clean-shaven, noble face with high cheekbones, a broad nose and warm, fearless dark eyes, a closely shaved head, wearing an ankle-length robe of plain white linen with a broad saffron-yellow sash and one narrow bronze arm ring"}}
B = {k: b5['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JERU', 'BABYLON', 'JUDAH', 'GUARDJ', 'BABSOL', 'BABOFF', 'EXILESJ', 'INNERP', 'ROOMBG']}
B.update({k: c5['blocks'][k] for k in ['WALLJ', 'SIEGE', 'MIZPAH']})
B.update({
 "OFFICS": "four officials of Judah, well-fed, bearded men between forty and sixty in ankle-length robes of dark red, dark green, ochre and grey-blue wool with clean, plain linen turbans",
 "IRIJAH": "Irijah, a captain of the guard, a thick-set man of about thirty-five with a black beard in a brown wool tunic with a leather corselet and a pointed bronze cap",
 "GATEB": "a square city gate of pale golden stone with heavy wooden doors",
 "GCOURT": "a small, bare courtyard of trodden earth between high walls of pale stone, with a narrow roofed passage along one side; no plants",
 "CIST": "a deep, bell-shaped, dark cistern cut into the rock, its floor covered with thick, dark mud, light falling only through one small, round opening high above",
 "DUNG": "a low, dark, vaulted underground cell of rough stone",
 "JOHANAN": "Johanan son of Kareah, a hard, weather-beaten commander of about forty with a short, brown beard and a scar across his eyebrow in a dark-brown tunic with a worn leather corselet",
 "COMM": "commanders of the last troops of Judah, dusty, bearded men in brown and grey wool tunics with worn leather corselets",
 "SCROLLB": "a plain leather scroll on wooden rollers, turned away from us so that only its blank back is seen",
 "SERAIAH": "Seraiah, a dignified man of about fifty with a grey-black beard in a dark-green robe with a clean cream linen turban",
})
VO = {"JR": C['JEREMIAH_O']['voice'], "G": "bm_george -2", "IR": "am_fenrir", "ZE": c5['characters']['ZEDEK_32']['voice'], "OF": "bm_fable -1", "EB": C['EBED']['voice'], "NZ": "am_onyx -1", "NN": "am_fenrir -2", "PE": "am_eric", "JH": "am_liam -1"}
n = 0
def say(ch, v, who=None, open_=False):      # words inside the double quotation marks go to who (a list: one speaker per quotation); open_ = the quotation was opened in an earlier verse
    global n
    segs = []; inq = open_; q = 0
    for part in re.split('([“”])', bsb.verse('JER', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert who or not inq, (ch, v); w = who if not isinstance(who, list) else who[min(q, len(who) - 1)]
            segs.append({"sp": w if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bjer{ch}_{v:02d}", "ref": {"book": 'JER', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(37, 11), (37, 12), (37, 13, 'IR'), (37, 15), (37, 16), (37, 17, ['ZE', 'JR', 'JR']), (37, 18, 'JR'), (37, 20, 'JR', 1), (37, 21), (38, 1), (38, 2, 'JR'), (38, 4, 'OF'), (38, 5, 'ZE'), (38, 6), (38, 7), (38, 8), (38, 9, 'EB'), (38, 10, 'ZE'), (38, 11), (38, 12, 'EB'), (38, 13),
          (38, 14, 'ZE'), (38, 17, 'JR'), (38, 18, 'JR', 1), (38, 19, 'ZE'), (38, 20, 'JR'), (38, 28), (39, 1), (39, 2), (39, 8), (39, 11), (39, 12, 'NN'), (39, 14), (39, 15), (39, 16, 'G'), (39, 18, 'G', 1), (40, 2, 'NZ'), (40, 4, 'NZ', 1), (40, 6),
          (42, 1), (42, 2, 'PE'), (42, 3, 'PE', 1), (42, 7), (42, 8), (42, 10, 'G', 1), (42, 11, 'G', 1), (43, 2, 'JH'), (43, 4), (43, 5), (43, 7), (51, 59), (51, 61, 'JR'), (51, 63, 'JR', 1), (51, 64, 'JR', 1)]: say(*x)
for b in author._beats:
    if b['id'] in ('bjer43_07', 'bjer39_18'): b['pause'] = 2.4
print(len(author._beats), 'beats', n, 'words')
CH = {'A': 37, 'B': 38, 'C': 39, 'D': 40, 'E': 42, 'F': 43, 'G': 51}
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bjer{ch}_{v:02d}", []).append(i)
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[k]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): put(CH[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)
SH = "full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-EBED-MELECH', "Character reference sheet of {EBED}: " + SH)

# ===== A: Jeremiah 37, arrest
P('A11a', "Seen from the top of {WALLJ}: far below a great Babylonian army with tents, horses and wagons breaks camp and draws off toward the east in clouds of dust. Very wide view.")
P('A11b', "On {WALLJ}, {GUARDJ}, throw up their arms and embrace one another, cheering. Morning light. Medium-wide view.", 'I')
P('A12a', "{JEREMIAH_O}, a small bundle over his shoulder, walks alone through a busy street of Jerusalem toward {GATEB}. {ONE} in the foreground. Seen from behind. Wide view.")
P('A13a', "In the opening of {GATEB}, {IRIJAH}, grips {JEREMIAH_O}, hard by the arm and shouts at him; the bundle has fallen to the ground. {TWO}. {GRAVE}. Medium view, from the side.")
P('A13b', "Close view of {JEREMIAH_O}, shaking his head, startled and hurt, looking at someone on the right. {ONE}. {NOHALO}. Pale golden stone wall behind him.")
P('A15a', "In a stone hall {OFFICS}, stand round {JEREMIAH_O}, who has sunk to his knees with bowed head, and rage at him, one with a lifted staff. Exactly five people. {NOBLOOD}. {INNERP}. Medium-wide view.")
P('A15b', "Close view: a heavy wooden door with iron bands falls shut in a dark stone wall, two hands push the thick wooden bar across it. {HANDS}: exactly two hands.")
P('A16a', "{JEREMIAH_O}, sits on the ground in {DUNG}, his arms round his knees, one single thin ray of light on the wall. {ONE}. {NOHALO}. Wide view.")
P('A17a', "Night. In a small palace chamber {ZEDEK_32}, bends anxiously toward {JEREMIAH_O}, who stands before him pale and dusty; one small, flat clay lamp on a low table. {TWO}. {INNERP}. Medium view, from the side.")
P('A17b', "Close view of {JEREMIAH_O}, by lamplight, answering quietly and without fear. {ONE}. {NOHALO}. {ROOMBG}.")
P('A18a', "{JEREMIAH_O}, holds out both thin, chafed wrists before {ZEDEK_32}, who looks aside, ashamed. {TWO}. {NOBLOOD}. {INNERP}. Medium view, from the side.")
P('A20a', "{JEREMIAH_O}, kneels before the seated {ZEDEK_32}, and pleads for his life with folded hands. {TWO}. {INNERP}. Medium-wide view, from the side.")
P('A20b', "Painted as something feared: a dark, vaulted cell, a clay bowl overturned on the wet stones, an empty heap of straw. {NOPEOPLE}. Close view.", 'I')
P('A21a', "{JEREMIAH_O}, sits against the wall in {GCOURT}, in daylight and takes one small, round loaf of bread from the hand of a guard in a brown tunic. {TWO}. Medium-wide view.")
P('A21b', "A narrow street of bakers: cold clay ovens with open, dark mouths, an empty wooden board, two or three last small loaves. {NOPEOPLE}. {NOWRITE}. Medium view.")

# ===== B: Jeremiah 38, the cistern
P('B01a', "{OFFICS}, stand close together in a doorway and listen with angry faces to someone outside. {FOUR}: four men. {GRAVE}. Medium view.")
P('B02a', "In {GCOURT}, {JEREMIAH_O}, stands on a stone step and speaks with lifted hand to {JUDAH}, who crowd at a low wooden gate and listen, thin and frightened. {NOHALO}. Wide view.")
P('B02b', "{SIEGE}. In the middle on its hill {JERU}, under a dark, smoky sky. {EMPTY}. Very wide view.")
P('B04a', "In a palace hall {OFFICS}, stand before {ZEDEK_32}, who sits on a plain throne, and press him, one pointing back toward the door. Exactly five people. {INNERP}. Medium-wide view, from the side.")
P('B04b', "Close view of one official of Judah of about fifty in a dark-red robe with a clean cream linen turban, speaking with hard, narrow eyes. {ONE}. {ROOMBG}.")
P('B05a', "Close view of {ZEDEK_32}, helpless, lifting both empty hands, his eyes turned away. {ONE}. {ROOMBG}.")
P('B06a', "In {GCOURT}, four men in brown and grey tunics let {JEREMIAH_O}, down on ropes into a round, dark opening in the ground; only his head and shoulders are still seen. Exactly five people. {GRAVE}. Medium-wide view.")
P('B06b', "{CIST}. {JEREMIAH_O}, stands up to his knees in the mud, small, his face lifted to the light high above. {ONE}. {NOHALO}. Wide view, from the side.")
P('B06c', "Close view: two bare feet of a man sink deep into thick, dark, wet mud. Only the legs and the hem of a grey-brown tunic are seen.")
P('B07a', "In a palace passage {EBED}, stops, a water jug in his hand, and listens in dismay to a whispering servant girl. {TWO}. {INNERP}. Medium view.")
P('B07b', "{ZEDEK_32}, sits on a plain chair in the shade of {GATEB}, two {GUARDJ}, behind him, and people wait before him. {GRAVE}. Medium-wide view.")
P('B08a', "{EBED}, strides alone with long steps through a street of Jerusalem in bright noon light, his white robe flying, his face resolute. {ONE}. Medium-wide view.")
P('B09a', "{EBED}, stands upright before {ZEDEK_32}, who sits on a chair at a stone gate, and speaks boldly, one hand stretched out. {TWO}. {NOHALO}. Medium view, from the side.")
P('B09b', "Close view of {EBED}, speaking with burning compassion. {ONE}. {NOHALO}. Pale golden stone wall behind him.")
P('B10a', "Close view of {ZEDEK_32}, lifting his head, for once decided, one hand raised to give an order. {ONE}. Pale golden stone wall behind him.")
P('B11a', "In a dim storeroom {EBED}, gathers old rags and worn-out clothes from a heap into his arms. {ONE}. {ROOMBG}. Medium view.")
P('B11b', "Seen from the bottom of a deep, dark cistern: high above in the small, round, bright opening the head and shoulders of a man bend over, and a bundle of rags comes down on a rope. View straight up.")
P('B12a', "Close view of {EBED}, who kneels at the edge of a dark, round opening in the ground, bends over it and calls down gently, a rope in his hands. {ONE}. {GCOURT}.")
P('B12b', "{CIST}. {JEREMIAH_O}, muddy, pushes thick, old rags under his arms and lays a rope round his chest. {ONE}. {NOHALO}. Medium view.")
P('B13a', "In {GCOURT}, many strong men in brown and cream tunics, {EBED}, first of all, pull together on a long rope that runs down into a round opening in the ground. Seen from the side. Wide view.")
P('B13b', "{EBED}, lifts {JEREMIAH_O}, covered with dark mud, out of a round opening in the ground with both arms into bright daylight. {TWO}. {NOHALO}. Medium view.")
P('B14a', "In a narrow, dim stone passage {ZEDEK_32}, in a dark cloak, one finger at his lips, stands close before {JEREMIAH_O}. {TWO}. {INNERP}. Medium view, from the side.")
P('B14b', "Close view of {JEREMIAH_O}, listening, tired and wary, his head a little bent. {ONE}. {NOHALO}. {ROOMBG}.")
P('B17a', "{JEREMIAH_O}, speaks urgently to {ZEDEK_32}, one hand on the king's arm. {TWO}. {INNERP}. Medium view, from the side.")
P('B17b', "Painted as something that could be, in soft, pale morning light: the gate of an unharmed city of pale golden stone stands open, and a small man in a violet robe walks out alone with empty, open hands toward a waiting army. {NOBLOOD}. Very wide view.", 'I')
P('B18a', "Painted as a warning: {JERU}, stands in flames in the night. {NOPEOPLE}. Very wide view.")
P('B18b', "Close view of {JEREMIAH_O}, warning, his eyes full of sorrow. {ONE}. {NOHALO}. {ROOMBG}.")
P('B19a', "Close view of {ZEDEK_32}, full of fear, biting his lip, his fingers at his throat. {ONE}. {ROOMBG}.")
P('B20a', "Close view of {JEREMIAH_O}, pleading, compassion in his deep eyes. {ONE}. {NOHALO}. {ROOMBG}.")
P('B28a', "Evening. {JEREMIAH_O}, sits alone in {GCOURT}, and looks up to a square of red sky, against which smoke drifts. {ONE}. {NOHALO}. Wide view, from above.")

# ===== C: Jeremiah 39, the fall
R(39, 1, 's06e05c', 'A01a'); R(39, 1, 's06e05c', 'A01b'); R(39, 2, 's06e05c', 'A04a')
R(39, 8, 's06e05c', 'A09c'); R(39, 8, 's06e05c', 'A10a')
P('C11a', "In a great tent {NEBUZAR}, stands at attention before a king in a rich robe, who is seen only from behind on a high chair, and receives an order. {TWO}. {GRAVE}. Medium-wide view.")
P('C12a', "{NEBUZAR}, followed by two {BABSOL}, comes through a smoking, broken gateway into a small courtyard, where {JEREMIAH_O}, sits on the ground and looks up. {FOUR}. {NOBLOOD}. Medium-wide view.")
P('C14a', "{GEDALIAH}, lays his own olive-green mantle round the shoulders of {JEREMIAH_O}, and leads him out through a broken gate. {TWO}. Morning light. Medium view.")
P('C15a', "Painted as a memory: at night in {GCOURT}, {JEREMIAH_O}, lifts his head and listens to a soft light from above. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('C16a', "At the low wooden gate of a courtyard {JEREMIAH_O}, speaks to {EBED}, who listens gravely, his hand on his heart. {TWO}. {NOHALO}. Night, faint light. Medium view, from the side.")
P('C16b', "Black smoke and red firelight stand over the roofs of a city of pale stone at night. {NOPEOPLE}. Wide view.")
P('C18a', "In the grey morning after the fire {EBED}, walks unharmed out of a smoke-blackened gate into the open land, the first sun on his face. {ONE}. {NOHALO}. Wide view.", 'I')
P('C18b', "Close view of {EBED}, tears of thanks in his eyes, looking up. {ONE}. {NOHALO}. Pale morning sky behind him.", 'I')

# ===== D: Jeremiah 40, free
P('D02a', "Among a long line of {EXILESJ}, bound with ropes, {NEBUZAR}, stops before {JEREMIAH_O}, whose wrists are chained, and speaks to him. {GRAVE}. Medium-wide view, from the side.")
P('D04a', "Close view: a soldier's strong hands open a heavy bronze shackle on the thin wrist of an old man. {HANDS}: exactly three hands. {NOBLOOD}.")
P('D04b', "{NEBUZAR}, stands beside {JEREMIAH_O}, on a hill and points with a wide gesture over the empty land. {TWO}. {NOHALO}. Wide view.")
P('D04c', "Where two roads part: on the left a long column of captives disappears in dust toward the east, on the right a narrow path leads back into bare hills; {JEREMIAH_O}, stands between, seen from behind. {NOHALO}. Very wide view.")
P('D06a', "{JEREMIAH_O}, comes on foot to the gate of {MIZPAH}, and {GEDALIAH}, comes out to meet him with open arms; some poor people of Judah stand by. {NOHALO}. Medium-wide view.")

# ===== E: Jeremiah 42, 'pray for us'
P('E01a', "At a caravan camp under a few trees {JOHANAN}, with {COMM}, and behind them {JUDAH}, old and young with bundles, comes up to {JEREMIAH_O}, who sits on a stone. {NOHALO}. Wide view.")
P('E02a', "{JOHANAN}, kneels before {JEREMIAH_O}, and pleads with folded hands; many ragged people stand behind him. {NOHALO}. Medium view, from the side.")
P('E02b', "Close view of the faces of a tired mother, a small child and an old man, hollow-cheeked, looking hopefully at someone on the left. {THREE}. Dusty light.")
P('E03a', "A fork in a sandy road at dusk: one way leads back to dark hills, the other to a far, flat, hazy land with palm trees. {EMPTY}. Wide view.")
P('E07a', "{JEREMIAH_O}, kneels alone on a hill at night under the stars, his face in his hands, waiting. {ONE}. {NOHALO}. {FORMLESS}. Wide view.")
P('E08a', "{JEREMIAH_O}, stands on a rock and calls with a lifted arm; {JUDAH}, come running from their tents. {NOHALO}. Morning light. Wide view.")
P('E10a', "Painted as a promise, in clear morning light: a ruined house of pale stone is being built up again by a family, and beside it a woman plants a young vine in dark earth. Medium-wide view.")
P('E10b', "Close view: two old hands press the earth firmly round a small, green olive seedling. {HANDS}: exactly two hands. Warm light.")
P('E11a', "Close view of {JEREMIAH_O}, speaking with great urgency and kindness. {ONE}. {NOHALO}. Pale sky behind him.")
P('E11b', "Painted as a promise: people of Judah of every age sleep peacefully by a small fire under the open sky, and one watchman leans on his staff. {NOHALO}. No soldiers. Wide view.")

# ===== F: Jeremiah 43, to Egypt
P('F02a', "{JOHANAN}, and four {COMM}, shout at {JEREMIAH_O}, their faces dark with anger, one shaking his fist; {JEREMIAH_O}, stands silent. {NOHALO}. Medium-wide view, from the side.")
P('F02b', "Close view of {JOHANAN}, his lips curled in scorn, pointing at someone on the left. {ONE}. Dusty light.")
P('F04a', "{JOHANAN}, on a donkey, turns his back on a green hill country and gives the sign to set out toward the south. Behind him {COMM}. {GRAVE}. Wide view.")
P('F05a', "A long, tired procession of {JUDAH}, with donkeys, bundles and small children winds southward through sand dunes. Very wide view, from above.")
P('F05b', "Among the walking people {JEREMIAH_O}, and {BARUCH}, are led along by two armed men, looking back. {FOUR}. {NOHALO}. {GRAVE}. Medium view.")
P('F07a', "Seen from behind, the people of Judah stand before a border town of Egypt: a long, flat fortress of tan mud brick with slanting walls at a broad, brown river arm with palms. {NOWRITE}, no statues, no pyramids. Very wide view.")
P('F07b', "{JEREMIAH_O}, stands alone on a brick pavement before a tan mud-brick wall in glaring light, his mantle drawn close round him, and looks at the ground. {ONE}. {NOHALO}. Medium-wide view.", 'I')

# ===== G: Jeremiah 51:59-64, the scroll in the Euphrates
P('G59a', "Painted as a memory: {JEREMIAH_O}, on the left lays {SCROLLB}, into the hands of {SERAIAH}, on the right, before a loaded donkey. {TWO}. {NOWRITE}. {NOHALO}. Medium view, from the side.")
P('G59b', "Painted as a memory: a royal travelling party with horses, donkeys and tents moves over a wide, flat, brown land along a great river. Very wide view.")
P('G61a', "{SERAIAH}, stands on the bank of a broad river, opposite {BABYLON}, and reads aloud from {SCROLLB}. {ONE}. {NOWRITE}. Wide view, from behind and the side.")
P('G63a', "Close view: a man's two hands tie a heavy grey stone with cord to a rolled-up leather scroll. {HANDS}: exactly two hands. {NOWRITE}.")
P('G63b', "{SERAIAH}, on the river bank throws a scroll with a stone tied to it in a high arc out over the brown water of a wide river. {ONE}. {NOWRITE}. Evening light. Medium-wide view.")
P('G64a', "Rings spread on the dark, brown, still surface of a great river, where something has just sunk; the huge walls of a city are mirrored upside down in the water and break apart in the rings. {NOPEOPLE}. Close, low view.")
P('G64b', "Painted as something that has not yet happened: the enormous walls of Babylon lie broken down, half buried in sand, an empty waste under a red evening sky. {EMPTY}. Very wide view.")

NOTES = [
 "Text: selected, whole verses of Jeremiah: 37:11-13, 15-18, 20-21; 38:1-2, 4-14, 17-20, 28; 39:1-2, 8, 11-12, 14-16, 18; 40:2, 4, 6; 42:1-3, 7-8, 10-11; 43:2, 4-5, 7; 51:59, 61, 63-64. Every word verbatim BSB, one beat per verse. Left out: the verses between, chapters 41 (told in s06e05c from 2 Kings 25), 44-50 and 52. Nothing is summed up.",
 "Speakers: N narrator, JR Jeremiah (also where he hands on the words of the LORD in 38:2, 17-18), G the LORD (39:16-18, 42:10-11), IR Irijah, ZE Zedekiah, OF the officials, EB Ebed-melech, NN Nebuchadnezzar, NZ Nebuzaradan, PE the people, JH Johanan and the others (43:2).",
 "The scroll for Babylon (51:59-64) belongs to the fourth year of Zedekiah, before these events; it stands at the end because the book itself closes Jeremiah's words with it ('Here end the words of Jeremiah').",
 "Still ids: A = 37, B = 38, C = 39, D = 40, E = 42, F = 43, G = 51, then verse and letter; R = borrowed from s06e05c. T from the text, I inferred. layout.json is written by this script.",
 "New sheet: REF-EBED-MELECH (from Cush, 38:7; the rest I). Jeremiah and Baruch are the sheets of s06e05e, Zedekiah, Nebuzaradan and Gedaliah those of s06e05c.",
 "37:15 the beating is a lifted staff, no blow. 39:6-7 is not spoken here (told in s06e05c). Whether the two imprisonments of chapters 37 and 38 are one is not decided; they are told in the order of the text.",
]
finish(ID, "Out of the Cistern", "Jeremiah 37-43; 51:59-64, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Jeremiah 37 to 43 and 51.", "The imagery is artistic interpretation."], d['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {b['id'] for b in author._beats}; assert set(ORDER) == have, set(ORDER) ^ have
mixed = {b: o for b, o in ORDER.items() if any(i[0] == 'R' for i in o) and any(i[0] != 'R' for i in o)}
LX = json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {}
json.dump({"letters": {}, "beat_of": {i: b for b, o in ORDER.items() for i in o}, "skip": [i for o in mixed.values() for i in o], "again": mixed, "min_shot": 2.6,
           "cues": {"tension": ["A13a", "B06c"], "swell": ["B13a", "B13b"], "strike": "B06a", "resolve": "G64a"}, **LX}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs']); k = len(ORDER[b['id']])
    if not 7 <= w / k <= 30: print('  words per picture', b['id'], w, k)
print(len(_reuse), 'reused')
