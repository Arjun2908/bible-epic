#!/usr/bin/env python3
"""Builds episodes/s05e06d/episode.json (1 Kings 9-11, condensed; a paintings unit, no clips). Run from the repo root.
Borrowed pictures ("reuse") are fetched at assembly; lay the shots with pipeline/layreuse.sh, only after the last generate run."""
import sys, re; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's05e06d'; b = L('s05e06b'); c6 = L('s05e06c')
C = {k: c6['characters'][k] for k in ('TEMPLE_P',)}
def ch(k, name, ref, desc, voice=''): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
ch('SOLOMON_45', "Solomon at about forty-five", 'REF-SOLOMON-FORTYFIVE', "Solomon, king of Israel, an upright, well-built Israelite man of about forty-five with a warm, ruddy olive-brown complexion, an oval face with strong cheekbones, a high forehead with two fine lines, a straight nose, large, dark, thoughtful eyes and a calm, serious mouth, curly dark auburn-brown hair to his ears with the first grey at the temples and a full, neatly trimmed auburn-brown beard with two narrow streaks of grey, a gold band as wide as a finger round his head, wearing an ankle-length long-sleeved robe of fine white linen with a broad woven gold border, a wide gold and crimson sash, a deep crimson wool mantle with a gold fringe over his shoulders and leather sandals", "am_michael 1")
ch('SOLOMON_OLD', "Solomon in old age", 'REF-SOLOMON-OLD', "Solomon, king of Israel, in old age, a heavy, stooping Israelite man of about sixty with a tired, ruddy olive-brown complexion, an oval face grown full and slack with deep lines and pouches under his large, dark, clouded eyes, a high, furrowed forehead, a straight nose and a weary mouth, curly grey hair to his ears and a full, grey beard with a last trace of auburn, a gold band as wide as a finger round his head, wearing an ankle-length long-sleeved robe of fine white linen with a broad woven gold border, a wide gold sash, a long, heavy mantle of deep crimson wool with a gold fringe over his shoulders and leather sandals", "am_michael 1")
ch('SHEBA', "the queen of Sheba", 'REF-QUEEN-SHEBA', "the queen of Sheba, a tall, dignified South Arabian woman of about thirty-eight with deep brown skin, a long, noble face with high cheekbones, a narrow nose, full lips and large, very alert black eyes, black hair in many fine braids gathered at the nape of her neck under a light veil of saffron-yellow cloth that leaves her whole face seen, a narrow gold circlet on her brow, large plain gold earrings, wearing an ankle-length long-sleeved robe of deep turquoise-blue cloth closed to the neck with a broad saffron-yellow and gold woven border, a long saffron-yellow mantle and gold bracelets", "af_bella -1")
ch('JEROBOAM', "Jeroboam", 'REF-JEROBOAM', "Jeroboam the son of Nebat, a strong, energetic Israelite man of about thirty with sun-browned skin, a square face with a broad jaw, a short, straight nose, quick, ambitious grey-green eyes under thick, straight black brows, short, thick, straight black hair and a short, dense black beard, wearing a knee-length short-sleeved tunic of rust-orange wool with a wide dark-brown leather belt, a short dark-green cloak thrown back over his shoulders and leather sandals laced to the shin")
ch('AHIJAH_S', "Ahijah the prophet from Shiloh", 'REF-AHIJAH-SHILONITE', "Ahijah the Shilonite, a prophet of the LORD, a tall, bony Israelite man of about fifty-five with brown, weathered skin, a narrow, deeply lined face with a high-bridged nose, deep-set, piercing light-brown eyes under bushy grey brows, long, thin, straight iron-grey hair to his shoulders and a long, straight, iron-grey beard, wearing an ankle-length robe of undyed cream wool with a rope belt and worn leather sandals", "bm_daniel -1")
B = {k: b['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'AIR', 'CITY', 'THALL', 'THRONE', 'ISR', 'WORKM', 'OFFIC', 'GOLDHALL']}
B.update({k: c6['blocks'][k] for k in ['NOBLOOD', 'SKYBG', 'WALLBG', 'PRIESTS', 'ELDERS', 'COURT', 'BALTAR', 'CAPTIVES']})
B.update({
 "PALBG": "Behind there are only a smooth pale stone wall and one cedar-wood post in soft shadow: indoors, no windows, no animals",
 "FACE": "Only one head and one pair of shoulders in the picture; no full figure anywhere",
 "THRONEI": "the upper part of the great throne of Solomon: one high seat of pale ivory overlaid with shining gold, its tall back rounded at the top, a straight armrest on each side and beside each armrest one golden lion statue on its four feet; before the seat the topmost golden steps of a stair with one golden lion statue at the left end and one at the right end of each step; the lower part of the stair lies outside the picture",
 "RUIN": "a great heap of rubble on a hilltop: broken, tumbled blocks of pale golden limestone, split and burnt cedar beams, thistles and dry grass growing between them, no wall left standing",
 "SHEBANS": "the servants of the queen of Sheba, South Arabian men and women with dark brown skin and black hair, all alike in ankle-length robes of indigo-blue and white striped cloth with plain white head cloths",
 "CARAVAN": "a very large caravan of tall, light-brown camels with loaded saddlebags, wooden chests and woven bags hung with red tassels",
 "IDOLS": "crude, heavy, lifeless stone idols: upright, square blocks of dark basalt as high as a man, each roughly carved into a stern, bearded or veiled face with blank eyes; plainly statues of stone, not living people, not dolls",
 "WIVES": "foreign royal women, grown women between thirty and fifty, fully dressed in long-sleeved, ankle-length robes closed to the neck, each in the colours of her own land: moss-green, brick-red, violet, ochre and dark blue, with head veils and gold jewellery",
 "FOREIGNK": "foreign kings and nobles of the ancient world, bearded men in rich ankle-length robes: an Aramean in fringed dark red, a Hittite with a tall round felt cap, a man of the desert in striped wool, a Cushite in white cotton",
 "SHIPS": "broad, high-sided wooden sea ships with one square, plain, cream-coloured sail and long oars",
 "TERRACE": "a building site below a high city wall: great stepped terraces of rough stone filled with earth, ramps, ropes, wooden sledges and heaps of cut blocks",
 "FIELD": "a wide, empty, stony field with yellow grass beside a pale dirt road; low hills on the horizon, no houses, no trees, no other people",
 "CLOAKN": "a wide, new, bright blue wool cloak",
 "EGOFF": "clean-shaven Egyptian officials with reddish-brown skin and shoulder-length black hair in ankle-length sleeved robes of pleated white linen",
})
N, G, Q_, AH = 'N', 'G', 'Q', 'AH'
VO = {"G": "bm_george -2", "Q": "af_bella -1", "AH": "bm_daniel -1"}
# (chapter, verse, speaker of the quoted words, quotation already open?)
PLAN = [(9, 1), (9, 2), (9, 3, G), (9, 4, G, 1), (9, 5, G, 1), (9, 6, G, 1), (9, 7, G, 1), (9, 8, G, 1), (9, 9, G, 1),
        (10, 1), (10, 2), (10, 3), (10, 4), (10, 5), (10, 6, Q_), (10, 7, Q_, 1), (10, 9, Q_, 1), (10, 10), (10, 13), (10, 18), (10, 20), (10, 22), (10, 23), (10, 24), (10, 26),
        (11, 1), (11, 2, G), (11, 3), (11, 4), (11, 6), (11, 7), (11, 8), (11, 9), (11, 11, G), (11, 12, G, 1), (11, 13, G, 1), (11, 14), (11, 26), (11, 28), (11, 29), (11, 30),
        (11, 31, AH), (11, 33, AH, 1), (11, 34, AH, 1), (11, 35, AH, 1), (11, 36, AH, 1), (11, 38, AH, 1), (11, 39, AH, 1), (11, 40), (11, 42), (11, 43)]
n = 0
for x in PLAN:
    c, v, who, inq = (list(x) + [None, 0][len(x) - 2:])[:4] if len(x) < 4 else x; segs = []
    for part in re.split('([“”])', bsb.verse('1KI', c, v)):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip():
            assert who or not inq, (c, v); segs.append({"sp": who if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"b1ki{c}_{v:02d}", "ref": {"book": "1KI", "ch": c, "v": [v, v]}, "segs": segs})
print(len(author._beats), 'beats', n, 'words')
CH = dict(A=9, B=10, C=11); _reuse, ORDER = [], {}
def put(c, v, i): ORDER.setdefault(f"b1ki{c}_{v:02d}", []).append(i)
def R(c, v, unit, still, tag='I'):
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [x['id'] for x in e['clips'] if x['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (c, v)); i = f"R{c}{v:02d}{'abcdef'[k]}"; put(c, v, i)
    if still not in e['selects']: print('NOT YET SELECTED THERE:', unit, still)
    _reuse.append({"id": i, "ch": c, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): put(CH[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)
def sheet(i, k, more='', refs=()): REF(i, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times, empty hands, lips closed." + more + " {SHEETBG}.", refs)
sheet('REF-SOLOMON-FORTYFIVE', 'SOLOMON_45', refs=['SOLOMON']); sheet('REF-SOLOMON-OLD', 'SOLOMON_OLD', ' He looks clearly old, grey and heavy.', refs=['SOLOMON'])
C['SOLOMON'] = c6['characters']['SOLOMON']
sheet('REF-QUEEN-SHEBA', 'SHEBA'); sheet('REF-JEROBOAM', 'JEROBOAM'); sheet('REF-AHIJAH-SHILONITE', 'AHIJAH_S')

# ===== A: chapter 9, the LORD appears a second time
P('A01a', "{TEMPLE_P}, stands finished in full morning sunlight on a hilltop, and a little below it, across an open court, a wide, plain, flat-roofed palace of pale stone and cedar. {NOPEOPLE}. {NOWRITE}. Very wide view.")
P('A01b', "{SOLOMON_45}, stands on a flat roof with one hand on the low stone wall and looks out with quiet satisfaction over a pale stone city in the morning light. {ONE}. {NOHALO}. Medium view, from the side.")
P('A02a', "Night: {SOLOMON_45}, wakes and sits up on a low wooden bed in a plain stone room, his face turned to a soft, golden light that grows from the left edge of the picture. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
R(9, 2, 's05e06a', 'D07a')
P('A03a', "Portrait of the face of {SOLOMON_45}, listening in awe, soft golden light on his forehead and cheeks, his eyes quite natural. {ONE}. {FACE}. {FORMLESS}. {NOHALO}. Dark, plain background.")
P('A03b', "Deep night: over {TEMPLE_P}, lies one broad, calm, soft golden light from above, and its stones glow gently. {FORMLESS}. {NOPEOPLE}. Wide view.")
R(9, 4, 's05e02e', 'P01a')
P('A04a', "{SOLOMON_45}, kneels on the stone floor of a dark room, his head bowed and one hand laid on his heart, in soft golden light from the left. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
R(9, 5, 's05e03d', 'A09c')
P('A06a', "Seen from behind: a long line of {ISR}, walks away from us along a path up a dark, bare hill, toward a red fire on its top; on the left, small and far behind them, a pale golden building stands in clear light, and nobody looks at it. Dusk. Wide view.")
P('A06b', "An Israelite father in a brown tunic pushes his unwilling young son of about twelve gently forward before two {IDOLS}, a clay bowl of smoking incense on the ground. {TWO}: a man and a boy; the two idols are of stone. {NOHALO}. Dark evening. Medium view.")
P('A07a', "A long, broken line of {CAPTIVES}, walks from right to left across a wide, dusty plain between a few foreign soldiers with spears. {NOBLOOD}. {GRAVE}. Grey light. Wide view from the side.")
P('A07b', "Four foreign merchants in striped and fringed robes stand at the roadside, laugh behind their hands and point toward someone outside the picture on the left. Exactly four men. A bare, dusty road behind them. Medium view.")
P('A08a', "{RUIN}. A jackal stands on the stones under a grey sky. {NOPEOPLE}. Wide view.")
P('A08b', "Two travellers in dusty brown and striped cloaks, with a loaded donkey, have stopped on a road and stare up at {RUIN}. {TWO}: two men, seen from behind. Wide view.")
P('A09a', "Among tumbled blocks of pale stone a grey-haired shepherd leaning on a staff on the left explains something gravely to a younger traveller in a dark-blue cloak on the right, one open hand toward the stones. {TWO}: two men. Evening light. Medium view.")
R(9, 9, 's03e02d', 'P01a', 'T')
P('A09b', "Seen from behind, a crowd of {ISR}, has thrown itself down on its knees before three {IDOLS}, on a dark hilltop, red firelight on the stone. {NOHALO}. Wide view.")
P('A09c', "First grey daylight: {SOLOMON_45}, sits alone on the edge of a low bed in a plain stone room, his hands folded, and thinks with a grave face. {ONE}. {NOHALO}. Medium view.", 'I')

# ===== B: chapter 10, the queen of Sheba and the wealth of Solomon
P('B01a', "In a high, cool hall of pale mud plaster {SHEBA}, sits on a carved wooden chair on the right and leans forward, listening eagerly; before her on the left a sun-burnt merchant in a brown cloak tells his news with both hands spread wide. {TWO}. {NOWRITE}. Medium-wide view.")
P('B02a', "{CARAVAN}, led by {SHEBANS}, winds in one long, curved line over red-golden sand dunes from the right front into the far distance. Low evening sun, long shadows. Very wide view.")
P('B02b', "Seen from behind and a little from above, {CARAVAN}, climbs a road toward {CITY}, and on the hill above the town shines a tall, pale golden building; people run together along the road. Wide view.")
P('B02c', "In {THALL}: {SHEBA}, on the left and {SOLOMON_45}, on the right walk toward each other and greet each other with a dignified bow of the head; behind her stand three of {SHEBANS}. {NOHALO}. Exactly five people. Medium-wide view.")
P('B03a', "{SHEBA}, and {SOLOMON_45}, sit facing each other on two cedar chairs at a small table; she asks, bent forward with one finger lifted, he listens calmly with folded hands. {TWO}. {PALBG}. {NOHALO}. Medium view.")
P('B03b', "Close view of {SOLOMON_45}, answering with quiet warmth, one open hand lifted before his chest. {ONE}. {PALBG}. {NOHALO}.")
P('B04a', "Indoors: {SHEBA}, walks slowly with lifted head through a long, splendid palace hall with a polished pale stone floor, two rows of tall, smooth, square, planed posts of red-brown cedar, plain dressed stone walls and a flat cedar ceiling; daylight falls in from small, high windows. {ONE}. Quite empty: no jars, no baskets, no tools, no trees. {NOWRITE}. No arches. Wide view.")
P('B05a', "A long royal table laden with bread, roasted meat, grapes, figs, pomegranates and golden cups; on its far side sit {SOLOMON_45}, in the middle and many {OFFIC}, to both sides of him. {NOHALO}. {NOWRITE}. The near side of the table is empty. Wide view.")
P('B05b', "Four young Israelite cupbearers, beardless men of about twenty, all alike in spotless white linen robes with crimson sashes, stand side by side in a straight row, each holding one plain golden cup before his chest. {FOUR}. {GRAVE}. {PALBG}. Medium view.")
P('B05c', "{COURT}: {BALTAR}, with a high fire and a straight column of smoke in the evening sky; small {PRIESTS}, stand round it. {NOBLOOD}. {NOHALO}. Wide view.")
P('B05d', "Portrait of the face of {SHEBA}, overwhelmed, her lips just parted, her eyes wide and shining, the fingers of one hand laid on her collarbone. {ONE}. {FACE}. {NOHALO}. Soft golden background.")
P('B06a', "{SHEBA}, stands on the left and speaks with an open, lifted hand to {SOLOMON_45}, who sits on {THRONE}, on the right and looks at her. {TWO}. {PALBG}. {NOHALO}. Medium view.")
P('B07a', "Close view of {SHEBA}, speaking frankly with a warm, admiring face, both open palms held out before her. {ONE}. {PALBG}. {NOHALO}. Head and chest.")
P('B09a', "{SHEBA}, seen from the side, has lifted her face and both open hands toward the sky and praises God; morning light on her saffron veil. {ONE}. {SKYBG}. {NOHALO}. Medium view.")
P('B09b', "In {THALL}: {SOLOMON_45}, on the right has risen from his seat and helps a poor, white-haired Israelite widow in a patched grey dress up from her knees, while a rich man in a purple-striped robe on the left looks down, ashamed. {THREE}. {NOHALO}. Medium-wide view.")
P('B10a', "Six of {SHEBANS}, walk one behind the other from left to right, each carrying one gift: an open chest of small, rough gold bars, a sealed clay jar, a woven basket heaped with brown resin, a bundle of cinnamon sticks, a small chest of coloured stones, a tall alabaster jar. Exactly six people. {PALBG}. Medium-wide view.")
P('B10b', "Close view from above: heaps of golden-brown frankincense, dark myrrh, cinnamon bark and red saffron on a blue cloth, and among them small, uncut, glowing precious stones, green, red and deep blue; a dark brown hand lays down one more. {HANDS}: exactly one hand.")
P('B13a', "{SOLOMON_45}, on the right holds out a folded, shining, richly woven crimson cloth on both hands to {SHEBA}, on the left, who receives it with a bow of the head. {TWO}. {PALBG}. {NOHALO}. Medium view.")
P('B13b', "Golden evening on a desert road: {SHEBA}, sits high on a tall camel in a plain wooden saddle, seen from the side, and turns her head for one last look back; behind her follow camels led by {SHEBANS}. Wide view.")
P('B18a', "Close view, straight from the front, that shows nothing but one high, empty royal seat of pale ivory overlaid with shining gold, its tall back rounded at the top, a straight armrest on each side and beside each armrest one golden lion statue on its four feet; the picture ends at the feet of the two lions, so that no step and no stair is seen. Exactly two lions. Indoors: dark cedar panels fill the whole background from edge to edge, no sky, no landscape. {NOPEOPLE}. {NOWRITE}.")
P('B20a', "Indoors, close view from the side: on a stair of four broad, high golden steps stand four whole golden lion statues, one at the end of each step, each complete with body, four legs, mane and closed mouth, all looking the same way to the left. Behind them only the dark, plain cedar wall of a hall fills the whole background: no sky, no landscape. {NOPEOPLE}.")
P('B20b', "{SOLOMON_45}, sits upright and still in the middle of {THRONEI}. {ONE}. {NOHALO}. Indoors: dark cedar panels fill the whole background from edge to edge, no sky, no landscape. Seen straight from the front. Medium-wide view.")
P('B22a', "Four {SHIPS}, run before the wind over a deep-blue sea toward a harbour shore, white foam at their bows. Morning light. Very wide view.")
P('B22b', "On a wooden landing stage sun-browned sailors in short tunics carry long, curved, pale elephant tusks and heavy chests of gold down a plank from {SHIPS}. {NOWRITE}. Busy, strong movement. Medium-wide view.")
P('B22c', "On the stones of a harbour a small brown ape sits on a coil of rope and holds a fig, and beside it a blue peacock with a long, folded tail stands on a wooden crate; an astonished Israelite boy of about eight crouches before them. {ONE}: the boy. Medium view.")
P('B23a', "{SOLOMON_45}, stands in his crimson mantle on a high palace terrace, seen from below and from the side, the wind in the gold fringe, the evening sun on his face. {ONE}. {SKYBG}. {NOHALO}. Medium view.")
P('B24b', "{SOLOMON_45}, sits on a cedar chair on the left and speaks with one lifted hand; before him on the right sit and stand five of {FOREIGNK}, all listening, bent forward. Exactly six people. {PALBG}. {NOHALO}. Medium-wide view.")
P('B26a', "On a dusty plain below a walled hill town hundreds of light two-wheeled war chariots stand in long, straight rows, each a low, open, waist-high wooden box on two spoked wheels, drawn by two brown horses side by side. Seen from above and from the side. Very wide view.")

# ===== C: chapter 11, the divided heart, the torn cloak
P('C01a', "Seen from the side: a foreign princess, a grown woman of about thirty in a brick-red robe and veil, rides on a white donkey through a stone city gate, women with chests and bundles follow her on foot. {NOWRITE}. Medium-wide view.")
R(11, 2, 's03e06a', 'E01a')
R(11, 2, 's03e06a', 'E01b')
P('C02a', "{SOLOMON_OLD}, sits on a cushioned bench in a walled garden between two of {WIVES}, one in moss-green and one in violet, and holds the hand of the one in moss-green, looking only at her. {THREE}. Warm, heavy evening light. Medium view.")
P('C03a', "A wide, square inner court of a palace, seen from an upper floor: low, plain, flat-roofed houses of pale stone with plain square doorways and thick, square cedar posts stand round it; great numbers of {WIVES}, sit and walk in groups on carpets among olive trees and cream awnings. No men, no fountains, no arches, no round columns. {NOWRITE}. Very wide view.")
P('C04a', "Night: a veiled foreign wife in a violet robe walks ahead with a small oil lamp in one hand and with the other leads {SOLOMON_OLD}, by the hand up a dark, stony hill path. {TWO}. {NOHALO}. Medium-wide view from the side.")
P('C04b', "Portrait of the face of {SOLOMON_OLD}, half in deep shadow and half in red firelight, his look dull and uncertain. {ONE}. {FACE}. {NOHALO}. Dark background.")
P('C06a', "{SOLOMON_OLD}, seen from the side, stands on the left before one tall stone idol on the right, a square block of dark basalt with a stern, blank-eyed bearded face, and lays grains of incense into a smoking bowl. {ONE}: the old king; the idol is of stone. {NOHALO}. Night, red coals. Medium view.")
P('C07a', "On a bare hill in the front {WORKM}, set up a low, square stone platform and drag an upright block of dark basalt to it with ropes; across a deep valley behind them lies {CITY}, and above the town, clear and bright, a tall, pale golden building. Wide view.")
P('C07b', "Close view from below: the blank, stern face of a stone idol, a rough block of black basalt with a square beard and empty eyes, thin smoke before it, a dark sky behind. A statue of stone. {NOPEOPLE}. {NOWRITE}.")
P('C08a', "Three {WIVES}, one in ochre, one in dark blue and one in brick-red, stand before a rough stone altar on a hilltop and swing small bronze bowls with smoking incense; two {IDOLS}, behind the altar. Exactly three women. {NOBLOOD}. Dusk. Medium view.")
P('C09a', "A dark, towering storm cloud stands over {TEMPLE_P}, and over the hills round it; the first cold gust bends the trees. {FORMLESS}. {NOPEOPLE}. Wide view.", 'I')
P('C09b', "{SOLOMON_OLD}, seen from the side, walks heavily away to the right along a wall with his head turned from a soft golden light that comes from the left. {ONE}. {FORMLESS}. {NOHALO}. {WALLBG}. Medium view.", 'I')
P('C11a', "Night in a plain, dark stone room: {SOLOMON_OLD}, has sunk on his knees and lifts one arm before his eyes against a strong, stern white-golden light from the left. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('C11c', "Seen from behind, a strong young man in a rust-orange tunic, a servant among many {WORKM}, hauls on a rope on {TERRACE}. His face is not seen. Medium-wide view.", 'I')
P('C12a', "{SOLOMON_OLD}, sits bent forward on the edge of a low bed, his forehead in one hand, one small oil lamp beside him. {ONE}. {NOHALO}. {PALBG}. Medium view.", 'I')
P('C13a', "{AIR}: a broad land of dark hills under heavy clouds, and in the middle of it one single hill with a small, pale walled town in one calm beam of sunlight. {EMPTY}. {FORMLESS}. Very wide view.", 'I')
R(11, 13, 's05e03d', 'A08c')
P('C14a', "On a ridge of bare red sandstone an Edomite prince of about forty-five with a hooked nose, a short red-brown beard and a dark-red desert cloak sits on a black horse and looks grimly down into a green land; behind him wait six riders. Exactly seven men. Wide view.")
P('C26a', "{JEROBOAM}, stands with his sleeves pushed up and a coil of rope over one shoulder and looks straight past us with a proud, restless face. {ONE}. {SKYBG}. {NOHALO}. Medium view.")
P('C28a', "On {TERRACE}: {JEROBOAM}, stands on a block and directs with an outstretched arm a team of {WORKM}, who pull a huge stone up a ramp. {NOWRITE}. Wide view.")
P('C28b', "{SOLOMON_OLD}, leaning on a staff on the left, lays one hand on the shoulder of {JEROBOAM}, on the right, who bows his head; behind them, blurred, a building site. {TWO}. {NOHALO}. Medium view.")
P('C29a', "{JEROBOAM}, walks out of a high stone city gate onto a pale road with a small bundle and a stick, alone. {ONE}. Wide view from the side.")
P('C29b', "In {FIELD}: {AHIJAH_S}, wrapped in {CLOAKN}, stands in the middle of the road on the right and faces {JEROBOAM}, who has stopped on the left. {TWO}. Very wide view.")
P('C29c', "Portrait of the face of {AHIJAH_S}, wrapped to the chin in {CLOAKN}, his piercing eyes fixed on someone on the left. {ONE}. {FACE}. {SKYBG}. {NOHALO}.")
P('C30a', "{AHIJAH_S}, holds {CLOAKN}, up before him with both fists and tears it with great force from top to bottom; {JEROBOAM}, on the left steps back, startled. {TWO}. In {FIELD}. Medium view.")
P('C30b', "Very close view: two old, sinewy hands tear thick, bright blue wool cloth apart, the threads snap along the rip. {HANDS}: exactly two hands.")
P('C31a', "{AHIJAH_S}, on the right holds out a thick bundle of torn, bright blue cloth strips to {JEROBOAM}, on the left, who takes them in both arms. {TWO}. In {FIELD}. Medium view.")
P('C31b', "Close view from the front: a man in a rust-orange wool tunic, only his chest and arms seen, no face, holds a thick, loose heap of torn, uneven, bright blue wool rags pressed against his chest with both forearms; ragged threads hang down. {HANDS}: exactly two hands. A pale, stony field behind, out of focus.")
P('C33b', "Seen from the side, a row of {ISR}, on their knees bows down to the ground toward the left before a dark, upright stone, clay lamps on the ground. {NOHALO}. Night. Medium-wide view.")
P('C33c', "Close view of {AHIJAH_S}, speaking with sorrow and severity, one hand lifted, no cloak on his shoulders. {ONE}. {SKYBG}. {NOHALO}. Head and chest.")
P('C34a', "{SOLOMON_OLD}, sits heavy and lonely, his head sunk, on {THRONEI}. {ONE}. {NOHALO}. Indoors: dark cedar panels fill the whole background from edge to edge, no sky, no landscape. Late, low light. Seen from the front. Medium-wide view.")
R(11, 34, 's05e03b', 'C10a')
P('C35a', "Portrait of the face of {JEROBOAM}, listening, his mouth firmly closed, amazement and ambition in his eyes. {ONE}. {FACE}. {SKYBG}. {NOHALO}.")
P('C36a', "Close view: one small clay oil lamp with a steady, golden flame burns in a deep window opening of pale stone, and outside, out of focus, lies a dark town at night. {NOPEOPLE}.")
P('C38a', "In {FIELD}: {AHIJAH_S}, on the right lays one hand on the shoulder of {JEROBOAM}, on the left, and speaks urgently to him; Jeroboam holds a bundle of torn blue cloth against his chest. {TWO}. {NOHALO}. Medium view.")
P('C38b', "{AIR}: green hills, vineyards, many small villages and winding roads to a far blue lake and a snow-topped mountain, in clear morning light. {EMPTY}. Very wide view.")
R(11, 39, 's05e03d', 'A05b')
P('C39a', "Seen from behind, {AHIJAH_S}, walks away from us along a pale road through yellow grass, without a cloak, two strips of torn blue cloth in his hand, small under a wide evening sky. {ONE}. Wide view.", 'I')
P('C40a', "In {THALL}: {SOLOMON_OLD}, has risen from his chair and gives a hard order with an outstretched arm to three Israelite guards in dark-blue tunics with spears. {FOUR}. {GRAVE}. {NOHALO}. Medium-wide view.")
P('C40b', "Night: {JEROBOAM}, runs bent low between rocks through moonlit desert, a short bundle on his back, and looks over his shoulder. {ONE}. Wide view.")
P('C40c', "In a bright hall with plain, painted columns {JEROBOAM}, kneels on one knee on the left before the Egyptian king Shishak, a stern, clean-shaven man of about fifty in a pleated white linen robe and a blue and gold striped head cloth, who sits on a chair on the right; two {EGOFF}, stand behind the chair. {FOUR}. {NOWRITE}. Medium-wide view.")
P('C42a', "{SOLOMON_OLD}, very old and tired, stands at a window opening and looks out at a pale city in the last evening light. {ONE}. {NOHALO}. Seen from the side. Medium view.")
P('C43a', "Seen from behind, a long, silent procession of {ELDERS}, and {ISR}, follows a bier covered with a crimson cloth through a steep street of {CITY}, toward a rock-cut tomb. {GRAVE}. {NOWRITE}. Grey morning. Wide view.")
P('C43b', "Seen from behind, very near, only his back, shoulders and head: a grown prince of about forty with curly brown hair, in a fine blue robe, stands before one high, empty royal seat of pale ivory overlaid with shining gold, its tall back rounded at the top, a straight armrest on each side and beside each armrest one golden lion statue on its four feet, which fills the middle of the picture. No step and no stair is seen. {ONE}. His face is not seen. Indoors: dark cedar panels fill the whole background from edge to edge, no sky, no landscape. Medium-close view.", 'I')

left = {9: '10-28 (the twenty towns given to Hiram, the forced labor, the store cities, the fleet of Ezion-geber)', 10: "8, 11-12, 14-17, 19, 21, 25 and 27-29 (the queen's word to his servants, the almug wood, the weight of gold, the shields, the form of the seat, the tribute and the horse trade)", 11: '5 and 10 (repeated in 33 and 9), 15-25 (how Hadad and Rezon became enemies), 27, 32, 37 and 41'}
notes = ["Text (every verse whole, one beat per verse, cut from the BSB by program): 1 Kings " + '; '.join(f"{k}:" + ', '.join(str(p[1]) for p in PLAN if p[0] == k) for k in (9, 10, 11)) + ". A condensed tier 2 unit (paintings, no clips). 2 Chronicles 7:11-22 and 9 tell the same.",
 "LEFT OUT: " + '; '.join(f"{k}:{v}" for k, v in left.items()) + ".",
 "Speakers: N narrator, G the LORD, Q the queen of Sheba, AH Ahijah (he speaks the LORD's words). Solomon says nothing in these chapters.",
 "Still ids: A = 1 Kings 9, B = 10, C = 11, then verse and letter. BORROWED ART: ids R<chapter><verse><letter>. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-SOLOMON-FORTYFIVE (9-10; twenty years of building after his fourth year, 9:10) and REF-SOLOMON-OLD (11:4 'when Solomon grew old'), both derived from REF-SOLOMON-YOUNG; REF-QUEEN-SHEBA, REF-JEROBOAM (also for 1 Kings 12-14), REF-AHIJAH-SHILONITE (also for 1 Kings 14, there blind with age). Their looks are I. The throne of 10:18-20 is never shown whole, because no take kept twelve lions on six steps: the pictures show its upper part or one side of the stair.",
 "The home of the queen is not told; she is painted as a South Arabian (I). Nothing is hinted between her and Solomon beyond the text. His age is not given anywhere; the wives are grown women, shown fully dressed; no worship of Molech beyond smoke and stone is shown. The idols are unnamed blocks of stone, because the text does not describe them.",
 "God is voice and formless light only. The ruin of 9:7-8 and the exile are pictured as things not yet happened. Rehoboam is seen only from behind (his sheet belongs to 1 Kings 12). In 11:29-31 the new cloak is Ahijah's own; the BSB says 'Ahijah had wrapped himself in a new cloak'."]
finish(ID, "The Divided Heart", "1 Kings 9–11 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from 1 Kings 9–11.", "The imagery is artistic interpretation."], b['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
ids = {x['id'] for x in author._beats}; print('no beat', set(ORDER) - ids, '| no picture', sorted(ids - set(ORDER)), '|', len(_reuse), 'borrowed')
print({x['id'][4:]: round(sum(len(s['text'].split()) for s in x['segs']) / max(len(ORDER.get(x['id'], [])), 1)) for x in author._beats})
print('stills without a new sheet:', ','.join(s['id'] for s in J['stills'] if not s['refs'] and not s['id'].startswith('REF')))
json.dump({"letters": {}, "beat_of": {i: k for k, v in ORDER.items() for i in v}, "skip": ["A09b", "A09c", "C02a", "R1102b"], "again": {"b1ki9_09": ["A09b", "A09c"], "b1ki11_02": ["C02a"]}, "cues": {"tension": ["A07a", "A08a"], "swell": ["B20b", "B23a"], "strike": "C30a", "resolve": "C36a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
