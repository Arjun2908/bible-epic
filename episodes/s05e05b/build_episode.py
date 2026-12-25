#!/usr/bin/env python3
"""Builds episodes/s05e05b/episode.json and layout.json (Psalms 42, 46, 51, 63 and 67, each complete). Run from the repo root. PAINTINGS unit: no clips of its own."""
import sys, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's05e05b'; a = L('s05e04a'); f = L('s05e04b'); c = L('s05e03c')
C = {'DAVID_F': f['characters']['DAVID_F'], 'KORAHITE': {"name": "the singer of the sons of Korah", "ref": "refs/REF-KORAH-SINGER.jpg", "voice": "am_michael",
  "desc": "a singer of the sons of Korah, a short, stocky Israelite Levite of about forty-five with sun-browned olive skin, a round, warm-hearted face with full cheeks, a broad nose and large, dark, sad eyes under heavy black eyebrows, a high, balding forehead with close-cropped, tightly curled black hair, and a full, bushy black beard with one broad grey streak in the middle, wearing an ankle-length long-sleeved tunic of ochre-yellow wool with a wide white linen sash and a short, dark-brown wool cloak, and leather sandals"}}
B = {k: a['blocks'][k] for k in ['DSACK', 'CITY', 'CHAMBERBG', 'OPENBG', 'NOHALO', 'HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'TENT']}
B.update({k: f['blocks'][k] for k in ['DESERTD', 'FORMLESS', 'LEVITES', 'ALTAR']}); B['CROWD'] = c['blocks']['CROWD']
B.update({
 "FOUR": "Exactly four people in the picture, no one else",
 "NOPEOPLE": "No people and no human figures anywhere, not even small or far away",
 "NOWRITE": "No writing, no letters, no signs and no pictures on anything",
 "NOGORE": "No blood, no wounds and no dead bodies anywhere",
 "HERMON": "the foot of Mount Hermon, a mighty mountain with a long crest of snow, where cold springs and white waterfalls burst out between dark rocks and green oaks",
 "SCORN": "three well-dressed foreign men with trimmed black beards in ankle-length robes of dark red, ochre and green with fringed hems",
 "RIVERC": "a clear, quiet river that flows past the foot of a small walled town of pale stone on its ridge, green trees and grass along its banks; no domes, no arches, no temple",
 "NATIONS": "people of many peoples of the ancient world, each in the clothes of his own land: dark-skinned Cushites in white cotton with ivory bracelets, Egyptians in pleated white linen, curly-bearded men of Mesopotamia in fringed wool, islanders in bright kilts, desert people in striped cloaks",
})
VO = {"KO": "am_michael", "EN": "am_onyx", "KC": "bm_daniel", "G": "bm_george -2", "D": "am_puck", "KW": "bf_emma"}
WHO = {42: 'KO', 46: 'KC', 51: 'D', 63: 'D', 67: 'KW'}; LEN = {42: 11, 46: 11, 51: 19, 63: 11, 67: 7}
QUOTE = {(42, 3): 'EN', (42, 9): 'KO', (42, 10): 'EN', (46, 10): 'G'}
words = 0
for ch, n in LEN.items():      # a psalm has no narrator: outside of quotation marks the psalmist speaks
    for v in range(1, n + 1):
        t = bsb.verse('PSA', ch, v); segs = []; inq = False
        for part in re.split('([“”])', t):
            if part in '“”' and part: inq = part == '“'
            elif part.strip(): segs.append({"sp": QUOTE[(ch, v)] if inq else WHO[ch], "text": part.strip()})
        assert not inq, (ch, v)
        b = {"id": f"bpsa{ch}_{v:02d}", "ref": {"book": "PSA", "ch": ch, "v": [v, v]}, "segs": segs, "pause": 3.4 if v == n else 1.2}
        author._beats.append(b); words += len(t.split())
print(len(author._beats), 'beats', words, 'words')
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bpsa{ch}_{v:02d}", []).append(i)
PS = dict(A=42, B=46, C=51, D=63, E=67)
def P(i, prompt, tag='I'): put(PS[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)
def R(ch, v, unit, still, tag='I'):       # a picture (and its clip, if it has one) already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [x['id'] for x in e['clips'] if x['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[n]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})

REF('REF-KORAH-SINGER', "Character reference sheet of {KORAHITE}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His whole head and his feet are in the picture. His hands are empty, his lips are closed. The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other people anywhere.")

# ===== A: Psalm 42, far from the house of God
P('A01a', "{NOPEOPLE}. A lean brown deer with its head low and its mouth open, exhausted, stands on cracked, dry ground before an empty, stony stream bed in glaring heat. Exactly one deer. Medium view.", 'T')
P('A01b', "{NOPEOPLE}. A brown deer lowers its mouth to a clear mountain stream among ferns and wet stones and drinks, rings spreading on the water. Exactly one deer. Medium-close view.", 'T')
P('A02a', "{KORAHITE}, kneels on dry, stony ground and stretches one open hand toward a far, hazy line of hills in the south. {ONE}. {NOHALO}. {OPENBG}. Medium-wide view.")
P('A03a', "Close view of {KORAHITE}, weeping silently in the light of a small night fire, a piece of dry bread untouched in his hand. {ONE}. {NOHALO}. Dark night behind him.", 'T')
P('A03b', "{SCORN}, stand together on the right and point at {KORAHITE}, who sits alone on a stone on the left with bowed head; they laugh at him. {FOUR}. {OPENBG}. Medium view.", 'T')
P('A04a', "Painted as a golden memory with soft edges: {KORAHITE}, seen from the front, walks singing with a small wooden lyre at the head of {CROWD}, who carry green branches. Medium-wide view.", 'T')
P('A04b', "Painted as a golden memory with soft edges: a great procession of {CROWD}, seen from behind, all with their backs to us, climbs a terraced road toward the open gate of {CITY}. Very wide view.", 'T')
P('A05a', "{KORAHITE}, sits on the rock at the edge of a still, dark pool and looks down at his own reflection in the water, as if he spoke to it. {ONE}. Dusk. Medium view.")
P('A05b', "Close view of the face of {KORAHITE}, lifted out of shadow into the first weak light of morning, his wet eyes open. {ONE}. {NOHALO}. Dark rock behind him.")
P('A06a', "{EMPTY}. {HERMON}, in cold blue early light; far to the south a river valley loses itself in haze. No buildings. Very wide view.", 'T')
P('A06b', "Seen from behind: {KORAHITE}, stands small on a rocky height under the snow of a mighty mountain and looks down a long river valley toward the far south. {ONE}. Wide view.", 'T')
P('A07a', "{EMPTY}. A mighty white waterfall plunges between black rocks into a deep, boiling dark-green pool. Seen from below. Wide view.", 'T')
P('A07b', "Out of a dark, heaving sea of high waves rise only the head, the shoulders and one lifted hand of a dark-haired, bearded man in a grey wool tunic; a great wave stands over him. {ONE}. Wide view.", 'T')
P('A08a', "By day: {KORAHITE}, walks along a green river bank in warm sunlight, his face calm for the first time. {ONE}. {NOHALO}. No buildings. Medium-wide view.", 'T')
P('A08b', "By night: {KORAHITE}, sits under a wide sky full of stars and plays softly on a small wooden lyre, his eyes closed, his lips singing. {ONE}. {NOHALO}. Medium-wide view.", 'T')
P('A09a', "{KORAHITE}, leans with both flat hands and his forehead against one huge, grey standing rock. {ONE}. {NOHALO}. Rain light. Medium view.", 'T')
P('A10a', "Close view of {SCORN}, exactly three faces side by side, mocking, one with his hand cupped at his mouth to call out. {THREE}. Hard light, dark background.", 'T')
P('A11a', "{KORAHITE}, stands upright on a rocky height at sunrise, his mantle moving in the wind, the small wooden lyre held against his chest, and sings toward the light. {ONE}. {NOHALO}. No buildings. Medium-wide view.", 'T')
P('A11b', "{NOPEOPLE}. At sunrise a brown deer stands on a green height beside a bright stream, its head lifted. Exactly one deer. Wide view.")

# ===== B: Psalm 46, a fortress
P('B01a', "In a wild storm at night an Israelite father, mother and two small children sit close together, dry and safe, in the shelter of one immense overhanging rock, a small fire before them. {FOUR}. Medium-wide view.")
P('B02a', "{EMPTY}. A whole mountain breaks apart, and its peak slides in a mass of rock and dust into a raging dark sea. Very wide, mighty view.", 'T')
P('B03a', "{EMPTY}. Giant, foaming waves strike against black cliffs that crumble; spray flies as high as the clouds. Very wide view.", 'T')
P('B04a', "{EMPTY}. {RIVERC}. Soft morning light. Wide view.", 'T')
P('B04b', "Children and women in long wool dresses and plain linen head scarves draw clear water from a bright brook under green trees; two children splash and laugh. {NOWRITE}. Medium view.")
P('B05a', "{EMPTY}. The first golden line of day breaks over {CITY}, standing firm on its ridge while the dark night clouds draw off. Very wide view.", 'T')
P('B06a', "{NOPEOPLE}. A tall royal palace of mud brick with thick walls and towers breaks in two and falls into itself in clouds of dust. No domes, no arches, no columns. {NOWRITE}. Wide view.", 'T')
P('B06b', "Two vast armies, tiny as ants, stand against each other on a dark plain, while between them from the sky down to the ground breaks one great golden light before which both shrink back. {FORMLESS}. {NOGORE}. Very wide view.", 'T')
P('B07a', "{CITY}, by night, and over it, higher than all walls, a quiet, protecting golden light in the clouds like a wide roof. {FORMLESS}. {EMPTY}. Very wide view.")
P('B08a', "Seen from behind: three Israelites, a man, a woman and a boy, stand on a hill at dawn and look down on an empty battlefield plain, where only abandoned tents and overturned chariots lie in the mist. {THREE}. {NOGORE}. Wide view.", 'T')
P('B09a', "Close view: a wooden war bow broken in the middle and a spear shaft snapped in two lie on dewy grass among small white flowers. {NOPEOPLE}. {NOWRITE}.", 'T')
P('B09b', "{NOPEOPLE}. On a wide plain a huge heap of round hide-covered shields burns in a high, clear fire under a quiet evening sky. {NOWRITE}. Medium-wide view.", 'T')
P('B10a', "{EMPTY}. A lake at daybreak, completely still, smooth as polished metal; mountains and golden sky mirrored in it without a ripple. Very wide view.", 'T')
P('B10b', "Close view of an old Israelite woman with a deeply lined, brown face and a plain linen head scarf, her eyes closed, quite still, warm light on her face. {ONE}. {NOHALO}. Dark, quiet background.")
P('B11a', "{EMPTY}. One immense, golden-lit rock cliff stands unmoved like a fortress over a stormy land, sunlight on its top, dark clouds breaking on it. No buildings. Very wide view.")

# ===== C: Psalm 51, a broken heart
R(51, 1, 's05e04a', 'P01a'); R(51, 1, 's05e04a', 'P01b')
P('C02a', "Close view: weathered hands wring out a cream wool cloth over a clay basin, and dark water runs from it into the clear water. {HANDS}: exactly two hands. {NOGORE}. Dim light.")
R(51, 3, 's05e04a', 'P03a')
P('C04a', "{DSACK}, seen from high above, kneels tiny in the middle of a wide, empty, dark stone floor in one single pale shaft of light. {ONE}. {FORMLESS}. {NOHALO}. No furniture. Wide view.")
P('C04b', "Close view of {DSACK}, looking up, seen and known, unable to hide his eyes. {ONE}. {NOHALO}. {CHAMBERBG}.")
P('C05a', "Painted as a far memory in brown shadow: a young Israelite mother in a dark room bends over a newborn child wrapped in cream wool, a single oil lamp beside her. {TWO}. Medium view.")
P('C06a', "{DSACK}, sits on the stone floor with one small clay oil lamp in his cupped hands, whose light falls on his own breast and face. {ONE}. {NOHALO}. {CHAMBERBG}. Medium-close view.")
P('C07a', "Close view: a hand holds a small bunch of green hyssop twigs with tiny blue flowers over a clay bowl of clear water, bright drops falling from it. {HANDS}: exactly one hand.", 'T')
P('C07b', "{EMPTY}. Fresh, untouched snow lies on a mountain ridge under a clear, pale morning sky. Wide view.", 'T')
P('C08a', "Seen from a dark room through an open doorway: outside in bright sunlight a small group of Israelite women plays round hand drums and laughs; inside on the left, in shadow, {DSACK}, listens with lifted head. Medium-wide view.", 'T')
P('C09a', "{DSACK}, kneels with his face wholly hidden in both hands, his forehead almost on the ground. {ONE}. {NOHALO}. {CHAMBERBG}. Medium view.")
R(51, 10, 's05e04a', 'P10b'); R(51, 10, 's05e04a', 'P10a')
R(51, 11, 's05e04a', 'P11a'); R(51, 12, 's05e04a', 'P12a')
P('C12b', "Close view of {DSACK}, the first light of day on his tired face, tears still on his cheeks, and in his eyes a beginning of joy. {ONE}. {NOHALO}. {CHAMBERBG}.")
P('C13a', "In a plain stone courtyard {DSACK}, sits on a low step and speaks earnestly to four rough, downcast Israelite men in brown tunics, who sit on the ground before him and listen. Exactly five people. {NOHALO}. Medium-wide view.", 'T')
P('C14a', "Close view: a man's two open, empty hands tremble in dim light above a stone floor on which the shadow of a sword falls. {HANDS}: exactly two hands. {NOGORE}. No sword is seen, only its shadow.")
P('C15a', "Close view of {DSACK}, singing with his lips open and his eyes closed, his face freed. {ONE}. {NOHALO}. {CHAMBERBG}.", 'T')
P('C16a', "{NOPEOPLE}. {ALTAR}, but no fire burns on it and nothing lies on it: bare stones, cold ashes, one unbound white lamb grazes quietly beside it. Evening light. Medium-wide view.", 'T')
R(51, 17, 's05e04a', 'P17a'); R(51, 17, 's05e04a', 'P17b')
P('C18a', "Israelite builders in brown and cream tunics set huge, rough boulders into the growing wall of a small hill town, pulling with ropes and wooden levers; morning light. No domes, no arches. {NOWRITE}. Wide view.", 'T')
P('C19a', "In front of a large cream-white tent {ALTAR}; round it stand {LEVITES}, with lifted hands, and a crowd of Israelites kneels behind them. {NOGORE}. {NOHALO}. Wide view.", 'T')

# ===== D: Psalm 63, in the wilderness of Judah
P('D01a', "{EMPTY}. {DESERTD}, in white, burning noon light, the ground cracked open like broken clay. Very wide view.", 'T')
P('D01b', "{DAVID_F}, comes slowly over a ridge of the bare desert before sunrise, his lips dry, and looks up to the sky. {ONE}. {NOHALO}. {OPENBG}. Medium-wide view.", 'T')
P('D02a', "Painted as a golden memory with soft edges: inside a large plain tent a man in a cream robe, seen from behind, kneels before a glowing, formless golden light that fills the far end of the tent. {ONE}. {FORMLESS}. {NOHALO}. Wide view.", 'T')
P('D03a', "Close view of {DAVID_F}, dusty and exhausted, who smiles quietly with cracked lips, warm light on his face. {ONE}. {NOHALO}. {OPENBG}.", 'T')
P('D04a', "Seen from the side at sunrise: {DAVID_F}, stands on a bare desert hill and lifts both hands high, palms open. {ONE}. {NOHALO}. Wide view.", 'T')
P('D05a', "On a flat stone in the desert lie only a handful of dates, a piece of flat bread and a clay cup of water; beside them sits {DAVID_F}, singing gratefully as if at a feast. {ONE}. Medium view.", 'T')
P('D06a', "Deep night in the desert: {DAVID_F}, lies awake on his mantle on the ground beside glowing embers, one arm under his head, and looks up at countless stars. {ONE}. {NOHALO}. Wide view from the side.", 'T')
P('D07a', "{NOPEOPLE}. On a rock ledge a great eagle spreads its wide wings over two downy young birds in the nest and shades them from the sun. Exactly three birds. Medium view.", 'T')
P('D08a', "Close view: a man's dusty hand grips the edge of a rock on a steep desert cliff and holds fast, warm light on the rock. {HANDS}: exactly one hand.", 'T')
P('D08b', "On a narrow path along a sheer desert cliff {DAVID_F}, walks upright and sure between the rock wall and the deep drop. {ONE}. {NOHALO}. Wide view.")
P('D09a', "{EMPTY}. A dark, bottomless cleft splits a desert plain, dust running down over its edges into the blackness. Wide view.", 'T')
P('D10a', "{NOPEOPLE}. At dusk three foxes trot over a deserted, stony field where a bronze sword and a round shield lie half covered with sand. {NOGORE}. {NOWRITE}. Exactly three foxes. Medium-wide view.", 'T')
P('D11a', "Close view of {DAVID_F}, who has let the hood of his mantle slide back from his grey-streaked auburn hair and laughs quietly with joy into the rising sun. {ONE}. {NOHALO}. {OPENBG}.", 'T')
P('D11b', "On a bare desert height at sunrise {DAVID_F}, stands and sings, and behind him his small company, men and women in brown and cream wool, lift their right hands. {NOHALO}. Wide view.", 'T')

# ===== E: Psalm 67, all the peoples
P('E01a', "Many Israelite faces of all ages, men, women and children, turned up to the left, all lit by the same soft, warm, golden light, like a blessing. {FORMLESS}. {NOHALO}. Medium-close view.", 'T')
P('E02a', "{EMPTY}. Seen from a great height at sunrise: light runs out from one small hill land in the middle over seas, deserts, rivers and far coasts to the edge of the world. No writing, no border lines. Very wide view.", 'T')
P('E03a', "A wide, joyful crowd of {NATIONS}, stands side by side on a green plain with lifted hands and sings. {NOWRITE}. Wide view.", 'T')
P('E04a', "Medium view of five people dancing hand in hand: a dark-skinned Cushite man in white, an Egyptian woman in a long, long-sleeved white linen dress, a curly-bearded man in fringed wool, a woman in a striped desert cloak and an Israelite man in a brown tunic; all laugh. Exactly five people.", 'T')
P('E04b', "Under a wide tree an old judge with a white beard sits between two men of different peoples, a dark-skinned man in white cotton and a man in a striped desert cloak, who give each other their hands in peace. {THREE}. Medium view.", 'T')
P('E05a', "Seen from high above: from all sides long columns of {NATIONS}, tiny, come over hills and plains toward one bright hill in the middle. Very wide view.", 'T')
P('E06a', "{EMPTY}. Endless golden fields of ripe wheat, vineyards heavy with dark grapes and olive trees in warm evening light. Very wide view.", 'T')
P('E06b', "Israelite reapers, men and women, carry high sheaves of golden wheat home over a field at sunset, singing. Exactly seven people. {NOWRITE}. Medium-wide view.", 'T')
P('E07a', "{EMPTY}. The last coast at the end of the world: a rocky shore, islands and a boundless sea in the glory of the evening, golden light on every wave. {FORMLESS}. Very wide view.", 'T')
P('E07b', "Seen from behind: a small dark-skinned girl in white cotton and a small Israelite boy in a brown tunic stand hand in hand on a shore and look out at the shining sea. {TWO}. Wide view.")

NOTES = [
 "PAINTINGS unit. Text: Psalms 42, 46, 51, 63 and 67, each complete, one beat per verse, cut from the BSB by program. The superscriptions are not spoken (the gate cites numbered verses only): 42 'A Maskil of the sons of Korah'; 46 'Of the sons of Korah'; 51 'A Psalm of David. When Nathan the prophet came to him after his adultery with Bathsheba'; 63 'A Psalm of David, when he was in the Wilderness of Judah'; 67 'A Psalm. A song'. The word Selah is read where it stands.",
 "Left out: every other psalm between 42 and 78 (43-45, 47-50, 52-62, 64-66, 68-78). Parts of 56 and 59 are in s05e02c and s05e02b.",
 "Speakers: KO a singer of the sons of Korah (42), EN the mockers (42:3, 10), KC the congregation (46), G the LORD (46:10), D David (51, 63), KW a woman of Israel (67). There is no narrator.",
 "Psalm 51 borrows its pictures for verses 1, 3, 10-12 and 17 from 2 Samuel 12 as told in s05e04a. Psalm 63 is set in the flight from Absalom, because verse 11 calls him king; the superscription does not say which stay in the wilderness is meant (I).",
 "Images of poetry are painted as images (deer, breakers, falling mountains, foxes, hyssop, snow, eagle's wings for 'the shadow of Your wings'). God is formless light only. 42:4: the house of God is not shown; the procession climbs to the City of David. 46:4: the river is painted as the vision the words give; Jerusalem has no river.",
 "51:14: only the shadow of a sword and empty hands. 51:16: an altar without an offering. 63:9-10: a cleft and foxes on a deserted field, no dead. 46:8-9: no dead.",
 "Still ids: A = Psalm 42, B = 46, C = 51, D = 63, E = 67, then verse and letter; R = borrowed. New sheet: REF-KORAH-SINGER (KORAHITE).",
]
finish(ID, "Why Are You Downcast, O My Soul?", "Psalms 42, 46, 51, 63 and 67", C, B, VO, NOTES, ["Every spoken word is Scripture: five whole psalms.", "The imagery is artistic interpretation."], a['style'], takes=2)
p = f'episodes/{ID}/episode.json'; e = json.load(open(p)); e['reuse'] = _reuse; json.dump(e, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {x['id'] for x in author._beats}; assert set(ORDER) == have, set(ORDER) ^ have
mixed = {b: o for b, o in ORDER.items() if len(o) > 1 and any(i[0] == 'R' for i in o)}
json.dump({"letters": {}, "beat_of": {i: k for k, o in ORDER.items() for i in o}, "skip": [i for o in mixed.values() for i in o], "again": mixed, "min_shot": 2.7, "cues": {"tension": ["B02a", "B06b"], "swell": ["E03a", "E07a"], "strike": None, "resolve": "A11b"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
print(len(_reuse), 'reused')
