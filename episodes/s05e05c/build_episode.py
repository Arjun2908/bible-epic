#!/usr/bin/env python3
"""Builds episodes/s05e05c/episode.json and layout.json (Psalms 84, 88, 90, 91, 100 and 103, each complete). Run from the repo root.
PAINTINGS unit: no clips of its own; pictures of creation, Sinai and the desert are borrowed (R) with their banked clips. Pictures are laid in the order in which P and R are called."""
import sys, json; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's05e05c'; p1 = L('s05e05a'); m = L('s03e03d')
C = {'DAVID_M': {**p1['characters']['DAVID_M']}, 'MOSES': {**m['characters']['MOSES'], 'voice': ''}}
B = {k: p1['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL', 'NOWRITE', 'EMPTY', 'FORMLESS', 'LYRE', 'GREEN']}
B.update({
 "PILG": "Israelite pilgrims of all ages with walking sticks and small bundles, men with dark beards in knee-length wool tunics of cream, brown and grey, women in ankle-length, long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves, and children",
 "YOUTH": "a slim young Israelite of about twenty with warm olive-brown skin, curly black hair and a first thin beard, in a knee-length tunic of faded blue-grey wool with a rope belt",
 "GATE": "a high, plain, open gate of pale, squared stone in a long, pale stone wall, without any carving, column or tower, out of which clear, golden morning light streams",
 "LAM": "a haggard Israelite man of about fifty with hollow cheeks, tangled, long grey-brown hair and a rough grey-brown beard, in a worn, ankle-length tunic of dark brown wool",
 "TRAV": "a sunburnt Israelite traveller of about thirty with a short black beard, in a knee-length cream wool tunic with a dark-green mantle, a staff in his hand and a small leather bag at his side",
 "OLDW": "an Israelite woman of about eighty with a deeply wrinkled, kind face and white hair under a cream linen head scarf, in a dark-red wool dress",
 "NOANGEL": "No angel, no wings and no other figure is seen",
})
VO = {"MO": "bm_daniel -1", "DA": "am_puck -1", "G": "bm_george -2"}
n = 0; inq = False
def psalm(ch, last, who, quoted=None):
    global n, inq
    for v in range(1, last + 1):
        segs = []
        for part in re.split('([“”])', bsb.verse('PSA', ch, v)):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif part.strip(): segs.append({"sp": (quoted or {}).get(v, who) if inq else who, "text": part.strip()}); n += len(part.split())
        b = {"id": f"bpsa{ch}_{v:02d}", "ref": {"book": 'PSA', "ch": ch, "v": [v, v]}, "segs": segs}
        if v == last: b['pause'] = 3.2      # a breath between two psalms
        author._beats.append(b)
    assert not inq, ch
psalm(84, 12, 'N'); psalm(88, 18, 'N'); psalm(90, 17, 'MO', {3: 'G'}); psalm(91, 16, 'N', {14: 'G', 15: 'G', 16: 'G'}); psalm(100, 5, 'N'); psalm(103, 22, 'DA')
print(len(author._beats), 'beats', n, 'words')
CH = {'A': 84, 'B': 88, 'C': 90, 'D': 91, 'E': 100, 'F': 103}
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bpsa{ch}_{v:02d}", []).append(i)
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[k]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): put(CH[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)

# ===== A: Psalm 84, the pilgrim
P('A01a', "First light on a far hill: {GATE}. Seen from a dark valley across terraces and olive trees. {NOPEOPLE}. Very wide view.")
P('A02a', "{YOUTH}, alone on a bare hillside before sunrise, has pressed one hand to his heart and looks with burning longing toward a far golden brightness on the left, outside the picture. {ONE}. {NOHALO}. Medium view.")
P('A03a', "Close view: a swallow sits in a small mud nest under the edge of a pale stone wall and feeds three open beaks; a brown sparrow sits on the ledge beside it. {NOPEOPLE}. Warm morning light.")
P('A04a', "Inside a wide, open courtyard of pale stone singers in plain white linen tunics, bearded men, stand in a row and sing with lifted faces, one with {LYRE}. {NOHALO}. {NOWRITE}. Morning light. Medium-wide view.")
P('A05a', "{PILG}, a long line of them, set out singing on a white road into the hills at dawn, {YOUTH}, at their head with a stick. Wide view.")
P('A06a', "{PILG}, tired and dusty, walk through a dry, stony gorge between bare grey rocks, and before their feet, among the stones, a clear spring breaks out of the ground. Medium-wide view.")
P('A06b', "{EMPTY}. A valley in autumn rain: silver pools shine everywhere between fresh green grass and wet rocks, light breaks through the clouds. Wide view.")
P('A07a', "{PILG}, climb a steep mountain path, the strong pull up the weak by the hand, higher and higher toward a bright ridge. Seen from below. Wide view.")
P('A08a', "Close view of an old man of the pilgrims with a white beard, praying on his knees at the roadside with open hands, evening light on his face. {ONE}. {NOHALO}. {HILLBG}.")
P('A09a', "Close view: a plain round shield of brown hide leans against a pale stone step in the sun, and beside it lies a small flask of oil made of horn. {NOPEOPLE}. {NOWRITE}.", 'I')
P('A10a', "{YOUTH}, sits happily on the worn threshold stone of {GATE}, with a broom of twigs across his knees, golden light on his back. {ONE}. {NOHALO}. Medium view.")
P('A10b', "Night: splendid, large, striped tents full of lamplight, laughter and feasting men in rich robes, seen from outside in the dark, from far off. {NOWRITE}. Wide view.")
P('A11a', "{EMPTY}. The full sun stands over green hills and pours light over fields, vines and a stream; everything glitters. Wide view.")
P('A12a', "{GATE}, close now: {PILG}, stream in through it, seen from behind, dark against the brightness, children running ahead. {FORMLESS}. Wide view.")

# ===== B: Psalm 88, darkness
P('B01a', "Night: {LAM}, kneels alone on the clay floor of a dark, empty house and cries out with lifted face; only one thin strip of moonlight falls on him. {ONE}. {NOHALO}. Medium-wide view.")
P('B02a', "Close view of {LAM}, his cracked lips open in prayer, his eyes wet, looking up into blackness. {ONE}. Black background.")
P('B03a', "{LAM}, sits bent forward on the edge of a low bed in a dark room, his arms hanging down, without strength; the morning light outside the small window does not reach him. {ONE}. Medium view.")
P('B04a', "{EMPTY}. A round, bottomless, black shaft opens in grey, rocky ground under a dull sky, a few loose stones at its rim. View from above.")
P('B05a', "{EMPTY}. Grey dusk: a row of old rock graves closed with heavy stones in a hillside, dry grass and thorns before them. {NOWRITE}. Wide view.")
P('B06a', "{LAM}, very small, sits at the bottom of a huge, dark, dry rock cistern, a tiny circle of pale light infinitely high above him. {ONE}. View from the side, very deep and tall space.")
P('B07a', "{EMPTY}. A black sea at night: an immense, dark wave rises to its full height, just before it falls. No ship. Wide view.")
P('B08a', "A street at dusk: three men, seen from behind, walk quickly away with turned heads, and in the foreground {LAM}, stands alone and lets his outstretched hand sink. {FOUR}. Medium view.")
P('B08b', "Close view: two thin hands hold on to a rough wooden lattice of a small window from inside, darkness behind. {HANDS}: exactly two hands.")
P('B09a', "{LAM}, stands in a dark doorway and spreads out both his empty hands toward the grey sky, his eyes red and half blind with weeping. {ONE}. {NOHALO}. Medium view.")
P('B10a', "{EMPTY}. A silent valley of low stone graves in fog, without a sound, without a bird. {NOWRITE}. Very wide view.")
P('B11a', "Close view: a small clay oil lamp that has gone out lies on its side on black earth, a last thread of smoke above it. {NOPEOPLE}. {NOWRITE}.", 'I')
P('B12a', "{EMPTY}. A wide, dark land under a sky without stars; a road runs into it and is lost in the blackness. Wide view.")
P('B13a', "The first grey light before sunrise: {LAM}, kneels again at the same small window, his forehead on the sill, praying in spite of everything. {ONE}. {NOHALO}. Medium view.")
P('B14a', "Close view of {LAM}, who stares with a silent question straight ahead, half his face in darkness. {ONE}. Black background.")
P('B15a', "Painted as a memory in cold, dim light: a pale, sick boy of about ten lies under a blanket on a mat, and a woman bends over him with a small lamp. {TWO}. Medium view.")
R(88, 16, 's01e01a', 'A3', 'I')
P('B17a', "{LAM}, stands up to his chest in dark, rising flood water that closes round him on every side, his face lifted, his arms spread on the water. {ONE}. Night. Medium view.")
P('B18a', "Two empty stools stand at a small, bare table with one single bowl in a dark room; at the edge of the light sits {LAM}, alone. {ONE}. Medium-wide view.")
P('B18b', "Almost complete darkness: only the faint outline of the shoulder and the bowed head of a sitting man can be seen against the black. {ONE}. No lamp, no window. Medium view.")

# ===== C: Psalm 90, the prayer of Moses
P('C01a', "{MOSES}, stands at evening on a rock above a wide desert camp of low brown tents, leaning on his staff, and prays quietly. {ONE} large in the foreground; the camp is far below. {NOHALO}. Wide view.")
R(90, 2, 's01e01a', 'D2'); R(90, 2, 's01e01a', 'A2')
P('C03a', "Close view: an old man's hand lets fine, pale dust run through his fingers, the wind carries it away. {HANDS}: exactly one hand. Dark background.")
P('C04a', "Night in a desert camp: one watchman with a spear, wrapped in a cloak, sits by a small fire that has burnt down, over him an immense sky full of stars. {ONE}. Wide view.")
P('C05a', "Early morning after rain in the desert: tender new green grass covers the pale ground, every blade with a drop of dew. {NOPEOPLE}. Low, close view.")
P('C06a', "The same kind of desert grass at evening, brown, bent and withered in a hot red light, blades breaking in the wind. {NOPEOPLE}. Low, close view.")
P('C07a', "{EMPTY}. A heavy, dark thunderstorm with a deep red glow in its heart stands over a small camp of brown tents in a desert. {FORMLESS}. Very wide view.")
P('C08a', "In a dark tent a man of about forty with a black beard has hidden something under a mat and shields his eyes with his arm, as a clear, hard light falls on him through the opening. {ONE}. {FORMLESS}. Medium view.")
P('C09a', "A very old man with a long white beard sits before his tent at sunset and lets out his breath in a sigh, his worn hands in his lap. {ONE}. Medium view.")
P('C10a', "Three generations side by side, in one row, in evening light: a small boy, a strong man of forty with a load on his shoulder and a bent, white-haired man of eighty with a stick. {THREE}. Desert plain behind. Medium view.")
P('C10b', "A flock of cranes flies away over a wide desert toward the last light, small and dark. {EMPTY}. Very wide view.")
P('C11a', "{MOSES}, kneels with covered head before a dark, high mountain on whose top a deep red-golden glow burns in the cloud. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('C12a', "Close view: an old hand lays one small round pebble beside many others in a long, straight row on a flat stone, counting. {HANDS}: exactly one hand. {NOWRITE}.", 'I')
P('C13a', "Close view of {MOSES}, looking up with tears in his eyes, asking, wind in his grey hair. {ONE}. {NOHALO}. Dark evening sky behind.")
P('C14a', "Sunrise floods a desert camp with gold: an Israelite family of five comes out of a tent, stretches out arms and laughs in the new light. Exactly five people. Medium view.")
P('C15a', "An old couple, both white-haired and scarred by a hard life, dance slowly hand in hand before their tent in the morning light, smiling. {TWO}. Medium view.")
P('C16a', "A bearded father lifts his small daughter up on a rock at dawn, and both look out over a land that shines with golden light. {TWO}. Seen from behind. Wide view.")
P('C17a', "Close view: two strong, work-worn hands press the last field stone into place on top of a new, low wall, warm light on them. {HANDS}: exactly two hands.")
P('C17b', "Israelite men and women at work together in good morning light: one ploughs with an ox, one builds a wall, one weaves on a simple loom on the ground, one plants a young olive tree. {FOUR}. Wide view.")

# ===== D: Psalm 91, under His wings
P('D01a', "Noon in a burning, stony desert: {TRAV}, sits at rest in the deep, cool, blue shadow of one mighty rock. {ONE}. Wide view.")
P('D02a', "A mighty natural rock fortress rises steeply over a plain in evening light; tiny on its high ledge, safe, stands {TRAV}. {ONE}. Very wide view.")
P('D03a', "Close view: a small brown bird flies up out of a sprung snare of thin cord on the ground, its wings wide, free. {NOPEOPLE}. {NOWRITE}.")
P('D04a', "Close view: a brown mother hen eagle on a rocky ledge spreads her broad wings over two downy chicks, in rain; only the birds, warm light under the feathers. {NOPEOPLE}.")
P('D05a', "Night: {TRAV}, sleeps peacefully beside the last embers of a small fire, wrapped in his mantle, while deep darkness stands round him. {ONE}. {NOANGEL}. Medium view.")
P('D06a', "{EMPTY}. A yellow, sick haze creeps through the empty lanes of a small town of mud brick at noon, all doors are shut. {NOWRITE}. Wide view.")
P('D07a', "{TRAV}, walks upright and calm along a road through a wide field on which broken spears and shields lie scattered as far as the eye can see. {ONE}. No bodies, no blood. Wide view.")
P('D08a', "Close view of {TRAV}, looking gravely to one side, a far red fire glow reflected on his face. {ONE}. {NOHALO}. Dusk behind.")
P('D09a', "One small tent of brown cloth stands lit from inside on a quiet hill, while black storm clouds and lightning pass by on both sides. {NOPEOPLE}. Wide view.")
P('D11a', "{TRAV}, crosses a deep gorge on a narrow natural bridge of rock; over him and beside him moves a soft, clear brightness that accompanies him. {ONE}. {FORMLESS}. {NOANGEL}. Wide view.")
P('D12a', "Close view, low: a sandalled foot is just set down safely beside a sharp, jagged stone on a steep path, clear light on the ground. Only one foot and the hem of a cream tunic are seen.")
P('D13a', "On a mountain path at sunset {TRAV}, walks straight on without fear; a lion crouches back before him to the left, and a dark cobra lies flat among the stones to the right. Exactly one man, one lion, one snake. No blood. Medium-wide view.")
P('D14a', "{EMPTY}. Out of dark, torn clouds a deep, warm, golden light opens over a small path in the hills. {FORMLESS}. Wide view.")
P('D15a', "{TRAV}, up to his waist in a wild river at dusk, has cried out, and his lifted right hand has just found hold on a strong root in a beam of warm light. {ONE}. {NOANGEL}. Medium view.")
P('D16a', "The same traveller many years later, a very old man with a long white beard in a dark-green mantle, sits before his house in evening sun with a great-grandchild on his knees, deep peace on his face. {TWO}. Medium view.")

# ===== E: Psalm 100
P('E01a', "People of many nations, dark and light-skinned, in robes of every colour of the ancient world, stand on a wide green hill, shout for joy and lift their arms. {NOWRITE}. {NOHALO}. Wide view.")
P('E02a', "Israelite women with hand drums and men with {LYRE}, and flutes come dancing up a sunny road in bright wool clothes, laughing. {NOWRITE}. Medium-wide view.")
P('E03a', "A shepherd, seen from behind in a brown mantle, walks ahead of a large flock of white sheep through {GREEN}; every sheep follows him. {ONE}. Wide view.")
P('E04a', "{GATE}: a jubilant crowd of {HEBREWS}, seen from behind, pours in with lifted hands and green branches. {FORMLESS}. Wide view.")
P('E05a', "In evening light four generations of one family sit close together under an old olive tree: {OLDW}, her daughter, her grandson with a dark beard and a newborn child in his arms. {FOUR}. Medium view.")

# ===== F: Psalm 103
P('F01a', "{DAVID_M}, sits alone on a hilltop before sunrise with {LYRE}, his eyes closed, singing softly. {ONE}. {NOHALO}. Medium-wide view.")
P('F02a', "Close view of the hands of a man in a wool sleeve on the strings of {LYRE}, golden light. {HANDS}: exactly two hands.")
P('F03a', "A man of about thirty-five who has been ill for long stands up from his mat, thin and laughing through tears, and his wife holds both his hands. {TWO}. Morning light in a simple room. Medium view.")
P('F04a', "Two strong arms from above pull a mud-stained man out of a dark cistern into the bright light; only the arms of the helper are seen. {ONE} whole person is seen. View from the side.")
P('F05a', "A mighty golden-brown eagle with fresh, shining feathers rises with wide wings over snow-topped mountains into the morning sun. {NOPEOPLE}. Wide view.")
P('F06a', "Before a town gate of rough stone an old judge helps a poor widow in a patched grey dress up from her knees, while a rich man in a purple-brown robe lowers his eyes. {THREE}. Medium view.")
R(103, 7, 's03e02b', 'M22a'); R(103, 7, 's03e03e', 'A28d')
P('F08a', "{EMPTY}. After a storm the evening sun breaks out and fills a whole wide, wet valley with mild, golden light; the dark clouds draw off. Wide view.")
P('F09a', "Close view: a man's hand lets a hard grey stone fall from its open palm onto the grass. {HANDS}: exactly one hand.", 'I')
P('F10a', "A guilty young man of about twenty-five in a torn tunic kneels with bowed head before an old man, who does not strike him but lays his own warm mantle round his shoulders. {TWO}. Medium view.")
R(103, 11, 's01e01a', 'E2')
P('F12a', "{EMPTY}. One endless plain seen from a great height: on the far left edge the sun goes up, on the far right edge deep night still lies, an immeasurable distance between them. Very wide view.")
P('F13a', "Close view: a strong, bearded father kneels and dries the tears of his small crying son with his thumb, his face full of tenderness. {TWO}. {HILLBG}.")
P('F14a', "Close view: a potter's two hands hold a small, still soft, unfinished clay bowl very gently on a simple stone wheel. {HANDS}: exactly two hands. Dust in the light.", 'I')
P('F15a', "One single red poppy blooms in the middle of a wide, sunny field of green grass. {NOPEOPLE}. Low, close view.")
P('F16a', "Hard wind sweeps over an empty, dry, brown field; the last red petals fly away. {NOPEOPLE}. Low, wide view.")
P('F17a', "{OLDW}, teaches her small great-granddaughter to fold her hands before a low evening fire. {TWO}. {NOHALO}. Medium-close view.")
P('F18a', "A father and his two grown sons carry a great, heavy beam together on their shoulders up a hill toward a new house, in step. {THREE}. Warm light. Medium-wide view.", 'I')
P('F19a', "Above an endless sea of dark clouds the highest heaven opens in a calm, boundless white-golden radiance, seen as if from the top of the world. {FORMLESS}. {EMPTY}. Very wide view.")
P('F20a', "High in the night sky, far away and tiny, a great company of tall, wingless figures in plain, shining white robes stands in still, ordered rows in golden light, all turned toward one brightness. {NOWRITE}. Very wide view.")
R(103, 21, 's01e01a', 'E1')
R(103, 22, 's01e01a', 'F2'); R(103, 22, 's01e01a', 'F6')
P('F22a', "Full morning: {DAVID_M}, stands on the hilltop with {LYRE}, in his left arm and his right hand stretched up, singing with all his soul, a whole shining land of hills behind him. {ONE}. {NOHALO}. Wide view.")

NOTES = [
 "Text: Psalms 84, 88, 90, 91, 100 and 103, each complete, every word verbatim BSB, one beat per verse ('Selah' is spoken as written). The titles above the psalms are not in the local BSB copy and are not spoken. The other psalms of 79 to 109 are left out here.",
 "Speakers: N narrator (84, 88, 91, 100); MO Moses (90, whose title names him; the voice of Moses in season 3); DA the grown David (103, whose title names him; the voice of s05e05a); G the LORD (90:3, 91:14-16).",
 "Still ids: A = Psalm 84, B = 88, C = 90, D = 91, E = 100, F = 103, then verse and letter; R = borrowed pictures with their clips ('reuse'). layout.json is written by this script.",
 "Poetry: the pictures paint the images of the poem, not events. T = the image is in the words, I = chosen by the maker.",
 "84: the house of the LORD is only a gate and a court of pale stone; no temple building is shown, because the psalm does not say of which time it speaks. 88 ends in darkness as it is written; no comfort is added. 91:11-12 the angels are pictured as a brightness only; 103:20 they are far off, without wings.",
 "91:13: nobody steps on the animals in the picture; the words are spoken as written. 103:19 God is pictured only as light.",
]
finish(ID, "From Everlasting to Everlasting", "Psalms 84, 88, 90, 91, 100, 103", C, B, VO, NOTES, ["Every spoken word is Scripture: six complete psalms.", "The imagery is artistic interpretation."], p1['style'].replace("in the time of David, about three thousand years ago", "in the time of the Old Testament, about three thousand years ago"), takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {b['id'] for b in author._beats}; assert set(ORDER) <= have, set(ORDER) - have; print('beats without a picture:', sorted(have - set(ORDER)))
mixed = {b: o for b, o in ORDER.items() if any(i[0] == 'R' for i in o) and any(i[0] != 'R' for i in o)}
LX = json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {}
json.dump({"letters": {}, "beat_of": {i: b for b, o in ORDER.items() for i in o}, "skip": [i for o in mixed.values() for i in o], "again": {**mixed, **LX.get('again', {})}, "min_shot": 2.5,
           "cues": {"tension": ["B01a", "B18b"], "swell": ["F19a", "F22a"], "strike": None, "resolve": "F22a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
print(len(_reuse), 'reused')
