#!/usr/bin/env python3
"""Builds episodes/s06e02i/episode.json and layout.json (Hosea 3-14, selected). Run from the repo root. PAINTINGS unit: no clips."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e02i'; a = L('s04e02a')
h = L('s06e02h')['characters'] if os.path.exists('episodes/s06e02h/episode.json') else {}
def other(key, name, ref, voice): return h.get(key) or {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": "WAITING for s06e02h"}
C = {'HOSEA': other('HOSEA', 'Hosea', 'REF-HOSEA', 'bm_daniel'), 'GOMER': other('GOMER', 'Gomer', 'REF-GOMER', '')}
B = {x: a['blocks'][x] for x in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL', 'HILLS', 'NOWRITE', 'EMPTY', 'GOODLAND', 'FORMLESS']}
B.update({
 "EPHR": "a strong, broad Israelite man of about forty-five with olive-brown skin, thick dark hair, a full dark beard and a proud face, in an ochre-yellow wool tunic and a wine-red mantle",
 "SAMARIA": "Samaria, a rich, walled city of pale stone on a high, round hill, low flat roofs; no arches, no domes, no spires, no columns",
 "CALF": "a statue of a standing young bull, as big as a real calf, all of plain polished gold, on a square stone base",
 "HROOM": "a plain Israelite room with rough mud-plastered walls and a clay floor, one small open clay oil lamp; no glass, no chairs",
 "ASSYR": "Assyrian soldiers, big men with long, square, curled black beards in ankle-length fringed tunics with pointed bronze helmets, tall spears and round shields",
 "GIDOL": "four small, crude idols, a bronze bull, a stone head with a long, square beard and two upright clay pillars with tall, pointed caps",
})
VO = {"HO": C['HOSEA']['voice'] or 'bm_daniel', "G": "bm_george -2", "PE": "am_echo"}
n = 0; J = 'HOS'
def V(ch, x, y, who, q=None, pause=0):       # one beat per verse; who speaks outside, q inside the double quotation marks
    global n
    for v in range(x, y + 1):
        segs = []; cur = who
        for part in re.split('([“”])', bsb.verse(J, ch, v)):
            if part == '“': cur = q or who
            elif part == '”': cur = who
            elif part.strip(): segs.append({"sp": cur, "text": part.strip()}); n += len(part.split())
        b = {"id": f"bhos{ch}_{v:02d}", "ref": {"book": J, "ch": ch, "v": [v, v]}, "segs": segs}
        if pause and v == y: b['pause'] = pause
        author._beats.append(b)
V(3, 1, 1, 'HO', 'G'); V(3, 2, 2, 'HO'); V(3, 3, 3, 'HO'); V(3, 4, 5, 'HO', pause=2.2)
V(4, 1, 1, 'HO', 'G'); V(4, 2, 3, 'G'); V(4, 6, 6, 'G', pause=1.6)
V(5, 13, 15, 'G', pause=1.6); V(6, 1, 3, 'PE'); V(6, 4, 6, 'G', pause=1.8)
V(7, 8, 9, 'G'); V(7, 11, 11, 'G', pause=1.4); V(8, 4, 4, 'G'); V(8, 6, 7, 'G', pause=1.8)
V(10, 12, 12, 'HO', pause=2.2)
V(11, 1, 4, 'G'); V(11, 7, 9, 'G', pause=2.2)
V(12, 6, 6, 'HO', pause=1.4); V(13, 4, 6, 'G'); V(13, 14, 14, 'G', pause=2.0)
V(14, 1, 1, 'HO'); V(14, 2, 2, 'HO', 'PE'); V(14, 3, 3, 'PE'); V(14, 4, 8, 'G'); V(14, 9, 9, 'HO')
print(len(author._beats), 'beats', n, 'words')
ORDER = {}; CH = dict(zip('ABCDEFGHIJKL', [3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14]))
def P(i, prompt, tag='I'): ORDER.setdefault(f"bhos{CH[i[0]]}_{int(i[1:3]):02d}", []).append(i); S(i, prompt, '', tag)

# ===== A: 3:1-5 love her again
P('A01a', "Night in {HROOM}: {HOSEA}, sits alone on a mat beside a cold hearth and has lifted his head; quiet golden light without a source falls into the dark room. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.", 'T')
P('A01b', "At dusk {GOMER}, fully dressed, stands with a lowered, tired face in the doorway of a strange, rich house, a man's shadow on the lit wall behind her. {ONE}. {GRAVE}. Medium view.", 'T')
P('A01c', "Close view: a row of flat, round, dark raisin cakes lies on a stone ledge before {GIDOL}. {NOPEOPLE}. {NOWRITE}. Lamplight.", 'T')
P('A02a', "Close view: a man's hand lays small, rough, broken lumps of raw silver, uneven like pebbles, onto the pan of a wooden hand balance hanging from a cord. {HANDS}. No coins. {NOWRITE}.", 'T')
P('A02b', "In a dusty yard {HOSEA}, pours golden barley from a big sack onto a heap before a stout, richly dressed old man, who counts on his fingers; in the doorway behind stands {GOMER}, her head bowed under her shawl. {THREE}. {GRAVE}. Medium-wide view.", 'T')
P('A03a', "{HOSEA}, and {GOMER}, walk home side by side on an evening road with a little space between them; he looks at her gravely and kindly, she looks at the ground. {TWO}. {NOHALO}. Medium-wide view.", 'T')
P('A03b', "In {HROOM}, {GOMER}, sits by the lamp and grinds grain on a hand mill, and {HOSEA}, on the other side of the room repairs a basket; between them lies a wide, empty floor. {TWO}. {GRAVE}. Medium-wide view.", 'T')
P('A04a', "{EMPTY}. A deserted throne hall of pale stone with an empty, dusty cedar chair, dead leaves on the floor, grey light from the open door. Indoors. {NOWRITE}. Wide view.", 'T')
P('A04b', "{EMPTY}. An altar of rough stones stands cold, without fire, on a bare hill in the rain, beside it one fallen standing stone. {NOWRITE}. Wide view.", 'T')
P('A05a', "At sunrise a great, long stream of {HEBREWS}, families with children and old people, comes over the hills toward us with bowed heads and hands on their hearts. {NOHALO}. {GRAVE}. Very wide view.", 'T')
# ===== B: 4:1-3, 6 the case
P('B01a', "{HOSEA}, stands on the steps of the market of a rich hill town and lifts his hand, crying out; merchants and richly dressed women turn and stare. {NOHALO}. {NOWRITE}. Medium-wide view.", 'T')
P('B02a', "In a dark lane by torchlight two men pull a bundle out of the hands of an old merchant, while a third man, laughing, looks the other way. {FOUR}. {NOGORE}. Medium view.", 'T')
P('B02b', "Close view of two judges in fine robes at a table: one swears with his hand lifted and closes his other hand under the table round a small bag. {TWO}. {NOWRITE}. {GRAVE}.", 'T')
P('B03a', "{EMPTY}. A withered land under a dull, yellow sky: cracked fields, dead trees, a dry riverbed. Very wide view.", 'T')
P('B03b', "Close view of a dried-out pond: a small stranded fish on cracked mud, beside it a thin, dead reed; far off a single thin gazelle. {NOPEOPLE}. {NOGORE}.", 'T')
P('B06a', "A priest in a soiled white robe sleeps in a chair beside a full wine jug; an old leather scroll has slipped from his lap into the dust, and a child looks at him from the doorway. {TWO}. {NOWRITE}. Medium view.", 'T')
P('B06b', "A crowd of {HEBREWS}, stumbles through thick, grey fog with stretched-out hands like blind people. {NOHALO}. {GRAVE}. Wide view.", 'T')
# ===== C: 5:13-15
P('C13a', "{EPHR}, sits half dressed in his mantle on a bed and stares in fear at the dirty bandage round his forearm. {ONE}. {NOGORE}. {HROOM}. Medium view.", 'T')
P('C13b', "In a vast hall messengers of Israel lie on their faces before a huge, bearded Assyrian king with a tall cap, who looks past them, bored; chests of silver stand before him. {NOWRITE}. {GRAVE}. Wide view.", 'T')
P('C14a', "A mighty lion with a dark mane stands on a rock in the last red light above the hills and looks down with burning eyes. {NOPEOPLE}. {NOGORE}. Low view.", 'T')
P('C15a', "{EMPTY}. A golden light withdraws far behind the dark mountains; over the land lies a cold, blue dusk. {FORMLESS}. Very wide view.", 'T')
P('C15b', "In a ruined village at night a few {HEBREWS}, kneel in the ashes of a burnt house and lift their faces and open hands to the sky. {NOHALO}. {NOGORE}. Medium-wide view.", 'T')
# ===== D: 6:1-6
P('D01a', "An old Israelite man with a bandaged head stands up among kneeling people, holds out his hand to them and points to a bright strip of light on the horizon. {NOHALO}. {NOGORE}. Medium-wide view.", 'T')
P('D01b', "Close view: two gentle hands wind a clean linen bandage round a wounded arm. {HANDS}. {NOGORE}. Warm light.", 'T')
P('D02a', "{EMPTY}. The first sun of a clear, new morning rises over a green valley full of dew after a stormy night. Very wide view.", 'T')
P('D03a', "Farmers and children stand laughing in warm spring rain in a green field with their faces and open hands lifted, wet through. {NOHALO}. Medium-wide view.", 'T')
P('D04a', "{EMPTY}. White morning mist lies in a valley and is already dissolving in thin rags in the hard, rising sun. Wide view.", 'T')
P('D04b', "Very close view: one single drop of dew hangs on a blade of grass, half dried away in the sun. {NOPEOPLE}.", 'T')
P('D05a', "{EMPTY}. One mighty flash of lightning lights up a dark, rugged land at night. Very wide view.", 'T')
P('D06a', "On the left a rich man lays a great, fat ram before an altar of stones and looks round to see who admires him; on the right, unnoticed, a poor woman kneels and gives a blind beggar her bread. {THREE}. {NOGORE}. {NOHALO}. Medium-wide view.", 'T')
# ===== E: 7:8-9, 11
P('E08a', "Close view: one flat, round cake of bread lies on glowing coals, its lower edge burnt black, its upper side white, raw dough. {NOPEOPLE}.", 'T')
P('E09a', "{EPHR}, sits at a table with laughing foreign merchants in striped robes, who take the silver bars and jars from behind his back; he drinks and notices nothing. Exactly five men. {NOWRITE}. Medium view.", 'T')
P('E09b', "Close view from the side of the head of {EPHR}, by hard daylight: thick streaks of grey run through his dark hair and beard, and he smiles, unknowing, at someone outside the picture. {ONE}. {PLAIN}.", 'T')
P('E11a', "One white dove flutters helplessly and without direction between two high, dark cliffs. {NOPEOPLE}. Wide view.", 'T')
P('E11b', "At a fork of a desert road stands an embassy of Israel with loaded donkeys, some men pulling to the left, the others to the right, quarrelling. {NOWRITE}. {NOGORE}. Wide view.", 'T')
# ===== F: 8:4, 6-7
P('F04a', "In a torchlit hall a young man with a hard face sets a golden band on his own head, while armed men lift their spears round him; the old throne lies overturned on the floor. {NOGORE}. {NOWRITE}. Medium-wide view.", 'T')
P('F04b', "Close view: molten gold runs in a glowing stream from a clay crucible into a mould of clay, held by a craftsman's tongs. {HANDS}: no face. {NOWRITE}.", 'T')
P('F06a', "In a dim workshop an old craftsman in a leather apron polishes the back of {CALF}, with a cloth. {ONE}. {NOWRITE}. Medium view.", 'T')
P('F06b', "On a hilltop a golden bull calf lies overturned and broken into three big pieces beside its cracked stone base, smoke drifting. {NOPEOPLE}. {NOWRITE}. Wide view.", 'T')
P('F07a', "A farmer walks over a bare field and flings empty hands wide as if he were sowing, but nothing falls from them; behind him the sky grows black. {ONE}. Medium-wide view.", 'T')
P('F07b', "{EMPTY}. A huge, dark whirlwind, full of torn straw and dust, moves over ruined fields toward a small village. Very wide view.", 'T')
# ===== G: 10:12
P('G12a', "A farmer of about fifty breaks hard, stony ground with a wooden plough drawn by two oxen, sweat on his face, dark, fresh furrows behind him. {ONE}. {NOHALO}. Medium-wide view.", 'T')
P('G12b', "{EMPTY}. Soft, golden rain falls from bright clouds on wide, fresh furrows, and the first green shoots stand in them. Wide view.", 'T')
# ===== H: 11:1-4, 7-9
P('H01a', "Close view: a father's two big, strong, brown hands lift a laughing Israelite baby of about ten months in a small white tunic high into warm light. Only the father's hands and forearms are seen, no other person. {NOHALO}.", 'T')
P('H01b', "Painted as a memory in soft golden light: a great multitude of {HEBREWS}, with children and flocks, marches out of a land of brick kilns and palm trees into the open desert at dawn. {NOHALO}. {NOWRITE}. Very wide view.", 'T')
P('H02a', "Evening: a boy of about ten in a white tunic runs away from us down a hill toward smoky fires and small idols, without looking round. {ONE}. {NOWRITE}. Wide view.", 'T')
P('H03a', "Close, low view: a very small Israelite child in a white tunic takes his first steps in the grass, holding on to the forefingers of two big, brown hands that reach down from above. Only the hands and forearms of the grown man are seen. {NOHALO}.", 'T')
P('H03b', "Close view: the same two big, brown hands lay a cool, wet cloth on the forehead of a small sleeping child. {NOHALO}. Only the hands are seen. Soft lamplight.", 'T')
P('H04a', "Close view: a man's two hands gently lift a heavy wooden yoke from the neck of a tired brown ox. {HANDS}: exactly two hands. Evening sun.", 'T')
P('H04b', "A herdsman, seen from behind, kneels in the grass and lets a young calf eat green fodder from his hand. {ONE}. {NOHALO}. Medium view.", 'T')
P('H07a', "A crowd of {HEBREWS}, seen from behind, walks away down a broad road into dusty twilight, and not one looks back; in the foreground lies a small, lost child's sandal. {GRAVE}. Wide view.", 'T')
P('H08a', "{EMPTY}. A burnt, white plain without a tree or a blade of grass, two black heaps of ruins on it, under a dead sky. Very wide view.", 'T')
P('H08b', "{EMPTY}. Dark storm clouds over {HILLS}, tear open in the middle, and a warm, deep golden light breaks out and pours over the land. {FORMLESS}. Very wide view.", 'T')
P('H09a', "Rainy evening light: a small village lies unharmed in a valley, and the black storm passes away behind the hills; people come out of their doors and look up. {VILL}. {NOHALO}. Wide view.", 'T')
# ===== I: 12:6 / J: 13:4-6, 14
P('I06a', "{HOSEA}, holds out both open hands toward us, pleading, evening light on his face. {ONE}. {NOHALO}. {HILLBG}. Medium-close view.", 'T')
P('J04a', "Painted as a memory in soft golden light: seen from very high above, a tiny, endless line of people crosses a huge, yellow desert, and far in front of them stands one tall column of bright cloud. {FORMLESS}. Very wide view.", 'T')
P('J05a', "Painted as a memory in soft golden light: thirsty families kneel at a stream of clear water that runs out of a cleft rock in the desert and drink. {NOHALO}. Medium-wide view.", 'T')
P('J06a', "{EPHR}, lies full and content on cushions among laden low tables, his eyes almost shut, his lips closed in a self-satisfied smile, one hand on his belly, and does not see the open door and the bright evening sky behind him. {ONE}. {NOWRITE}. Medium view.", 'T')
P('J14a', "{EMPTY}. View from inside a deep, dark burial cave toward its open mouth: outside the first golden morning light breaks over the hills and falls in along the bare rock floor. Quite empty: no bodies, no bones.", 'T')
# ===== K: 14:1-9 return
P('K01a', "{GOMER}, stands at evening before the open, lamplit door of a small fieldstone house, hesitating on the threshold; inside {HOSEA}, has risen and holds out his hand to her. {TWO}. {NOHALO}. Medium-wide view.")
P('K02a', "{HEBREWS}, of all ages kneel in an open field at dawn, and an old man in front speaks for them with his open hands lifted. {NOHALO}. Medium-wide view.", 'T')
P('K03a', "At the edge of a pit men and women throw down {GIDOL}, and turn away from them; war horses stand unharnessed and free in the meadow behind. {NOWRITE}. {NOGORE}. Medium-wide view.", 'T')
P('K03b', "Close view: an old Israelite woman with a cream head scarf takes a small, ragged orphan boy of about five into her arms; he lays his head on her shoulder. {TWO}. {NOHALO}. {HILLBG}.", 'T')
P('K04a', "Close view of {GOMER}, her face lifted, tired and healed, warm evening light on it, a quiet hope in her eyes. {ONE}. {NOHALO}. Dark doorway behind.")
P('K05a', "Close view: white lilies open in the early light, full of shining dew. {NOPEOPLE}.", 'T')
P('K05b', "{EMPTY}. Mighty, dark-green cedars with spreading branches stand on a snow-topped mountain ridge in clear light. Wide view.", 'T')
P('K06a', "Close view: a silver-green, very old olive tree full of dark olives in the evening sun. {NOPEOPLE}.", 'T')
P('K07a', "Under one great, wide, shady tree in a field of ripe grain rest whole families, eating bread and grapes, children asleep in the grass. {NOHALO}. Wide view.", 'T')
P('K08a', "One tall, broad, evergreen cypress stands alone on a green hill in golden light, and at its foot a boy of about ten in a white tunic looks up into it. {ONE}. {NOHALO}. Wide view.", 'T')
P('K09a', "Two men on the same straight, pale road: the one in front walks upright into the morning light, the one behind has stumbled over a stone and lies on his hands and knees. {TWO}. {NOHALO}. Seen from the side, wide view.", 'T')
P('K09b', "Evening: {HOSEA}, seen from behind, stands on a hilltop and looks out over the wide, quiet land, where one lamp after another is lit in the villages. {ONE}. {NOHALO}. {NOWRITE}. Very wide view.")
B['PLAIN'] = "Behind there is only one plain, rough, mud-plastered wall in soft shadow"

NOTES = [
 "PAINTINGS unit. Text: Hosea, selected, every verse whole, cut from the BSB by program: 3:1-5; 4:1-3, 6; 5:13-15; 6:1-6; 7:8-9, 11; 8:4, 6-7; 10:12; 11:1-4, 7-9; 12:6; 13:4-6, 14; 14:1-9. Hosea 1-2 is told in s06e02h.",
 "Speakers: HO Hosea (3:1-5, 4:1, 10:12, 12:6, 14:1-2, 14:9), G the LORD, PE the people (6:1-3 and the prayer in 14:2-3). The BSB gives few quotation marks in the oracles; where the LORD says I, His voice is used. This is a choice for the ear, not a claim.",
 "Hosea and Gomer are the sheets of s06e02h. The text of chapter 3 does not name the woman; she is painted as Gomer, as 'your wife again' suggests (I). The marriage is told with restraint: a doorway, a price, two people in one room with a space between them.",
 "God is light, storm and voice only. The images of 11:1-4 (a father with a child, a herdsman) show only hands or a man from behind; they are the picture the verse uses, not a picture of God.",
 "Ephraim (7:8-9, 5:13, 13:6) is painted as one proud man (block EPHR), because the prophet speaks of him as a person (I). 5:14 and 13:14 are pictured without gore and without bodies. 13:14 'Compassion is hidden from My eyes' is spoken as the BSB main text has it.",
 "K01a and K04a (the wife at the door) are I: the book does not tell how the marriage went on.",
 "Still ids: letter = chapter (A 3, B 4, C 5, D 6, E 7, F 8, G 10, H 11, I 12, J 13, K 14), then verse and letter.",
]
STYLE = a['style'].replace("The land of Canaan in the time of the judges, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time,", "The hill country of Israel in the days of King Jeroboam the Second, about two thousand seven hundred and fifty years ago: where people are described they are Israelites of that time,")
assert 'Jeroboam' in STYLE
finish(ID, "How Could I Give You Up?", "Hosea 3-14, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Hosea.", "The imagery is artistic interpretation."], STYLE, takes=2)
bt = {b['id']: sum(len(s['text'].split()) for s in b['segs']) for b in author._beats}; assert not set(ORDER) - set(bt), set(ORDER) - set(bt); print('no picture:', set(bt) - set(ORDER))
print('thin:', [(q, w, len(ORDER.get(q, []))) for q, w in bt.items() if w / max(1, len(ORDER.get(q, []))) > 26])
lp = f'episodes/{ID}/layout.json'; lay = json.load(open(lp)) if os.path.exists(lp) else {}
lay.update({"letters": {}, "beat_of": {i: q for q, o in ORDER.items() for i in o}}); lay.setdefault("cues", {"tension": ["F04a", "F07b"], "swell": ["H08b", "H09a"], "strike": None, "resolve": "K09b"})
json.dump(lay, open(lp, 'w'), indent=1)
