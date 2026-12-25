#!/usr/bin/env python3
"""Builds episodes/s07e01a/episode.json (Ezekiel 1-3, 8, 10-11, condensed; a paintings unit, no clips). Run from the repo root.
Borrowed pictures ("reuse") are fetched at assembly; lay the shots with pipeline/layreuse.sh, only after the last generate run."""
import sys, re; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e01a'; b = L('s05e06b'); c6 = L('s05e06c'); d6 = L('s05e06d'); BK = 'EZK'
C = {'TEMPLE_P': c6['characters']['TEMPLE_P']}
def ch(k, name, ref, desc, voice=''): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
ch('EZEKIEL', "Ezekiel the priest and prophet", 'REF-EZEKIEL', "Ezekiel the son of Buzi, an exiled Judean priest of thirty, a lean, straight-backed man of middle height with olive-brown skin, a long, narrow, intense face with hollow cheeks, a high, broad forehead, a slightly hooked nose and very large, dark, wide-awake eyes under straight black brows, thick, wavy black hair to his collar and a full, black, untrimmed beard, bareheaded, wearing an ankle-length long-sleeved robe of undyed, worn linen with a plain white woven sash, a dark plum-brown wool cloak over his shoulders and worn leather sandals", "bm_daniel")
ch('CHER', "one of the four living creatures, which is a cherub and not a man,", 'REF-CHERUB-EZEKIEL', "a mighty living creature of the heavens, taller than any man, upright and of human form, its body and straight legs like smooth, glowing burnished bronze, wrapped close from the shoulders to the knees in two of its great, brown-gold feathered wings, while its two other wings are stretched high upward; its feet are the cloven, polished bronze hooves of a calf; it has one head with four faces that look to four sides: in front the calm, grave, beardless face of a grown man, on the side of its right shoulder the face of a lion, on the side of its left shoulder the face of an ox, and at the back the face of an eagle; under the wings two human hands")
B = {k: b['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'AIR', 'CITY']}
B.update({k: c6['blocks'][k] for k in ['NOBLOOD', 'COURT', 'BALTAR', 'EXILEBG']}); B['FACE'] = d6['blocks']['FACE']; B['IDOLS'] = d6['blocks']['IDOLS']
B.update({
 "EXILES": L('s06e04a')['blocks']['EXILES'],
 "KEBAR": "the River Kebar, a broad, slow, greenish-brown canal with reeds and date palms in the flat, bare, brown plain of the land of the Chaldeans",
 "TELABIB": "Tel-abib, a poor settlement of low, flat-roofed huts of brown mud brick beside a canal with date palms in a flat, bare plain",
 "PLAINBG": "Behind there is only a flat, empty brown plain under a wide sky, out of focus: no buildings, no people",
 "ROOMBG": "Behind there is only a plain, dim wall of brown mud brick, out of focus: indoors, no windows",
 "GLORY": "a blazing, living radiance of amber, fire and white-golden light, soft and round like the sun behind mist, surrounded by one wide ring of light in the colours of a rainbow",
 "NOFIG": "In the light there is no figure, no face, no hand, no body and no human shape",
 "HEAVBG": "The whole picture is only cloud, fire and light from edge to edge: no earth, no ground, no landscape, no onlookers",
 "WHEEL": "one tremendous, high, upright wheel of clear, shining, sea-green beryl stone, and inside it, set crosswise at a right angle, a second wheel of the same size, so that it could roll to all four sides",
 "FOURC": "four heavenly creatures, all four alike and each just like the one on the reference sheet: upright, bronze-golden, with a man's face in front, a lion's face on the left, an ox's face on the right and an eagle's head above, two wings raised and two folded round the body, and bronze hooves",
 "WIND": "a strong, invisible wind that tears at his hair, his robe and his cloak",
 "ELDJ": "elders of Judah in exile, grey-bearded men between fifty and seventy in worn ankle-length robes of brown, grey and dull blue with plain head cloths",
})
PLAN = [(1, 1), (1, 2, 'n'), (1, 3, 'n')] + [(1, v) for v in (4, 5, 6, 7, 10, 11, 13, 15, 16, 18, 20, 22, 24, 26, 27, 28)] + [(2, 1), (2, 2), (2, 3), (2, 6, 'o'), (2, 8, 'o'), (2, 9), (2, 10), (3, 1), (3, 3), (3, 4), (3, 14), (3, 15), (3, 16), (3, 17),
        (8, 1), (8, 3), (8, 11), (8, 12), (8, 16), (10, 4), (10, 18), (10, 19), (10, 20), (11, 14), (11, 16, 'o'), (11, 17, 'o'), (11, 19, 'o'), (11, 20, 'o'), (11, 22), (11, 23), (11, 24), (11, 25)]
n = 0
for x in PLAN:      # 'n' = the narrator; 'o' = the LORD's quotation was opened in an earlier verse
    c, v = x[:2]; f = x[2] if len(x) > 2 else ''; inq = f == 'o'; segs = []
    for part in re.split('([“”])', bsb.verse(BK, c, v)):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip(): segs.append({"sp": 'G' if inq else 'N' if f == 'n' else 'EZ', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bezk{c}_{v:02d}", "ref": {"book": BK, "ch": c, "v": [v, v]}, "segs": segs})
print(len(author._beats), 'beats', n, 'words')
CH = dict(A=1, B=2, C=3, D=8, E=10, F=11); _reuse, ORDER = [], {}
def put(c, v, i): ORDER.setdefault(f"bezk{c}_{v:02d}", []).append(i)
def R(c, v, unit, still, tag='I'):
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [x['id'] for x in e['clips'] if x['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (c, v)); i = f"R{c}{v:02d}{'abcdef'[k]}"; put(c, v, i)
    if still not in e['selects']: print('NOT YET SELECTED THERE:', unit, still)
    _reuse.append({"id": i, "ch": c, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
GROUP = ('A11a', 'A15a', 'A20a', 'A22a', 'A24b', 'E18b', 'E19a', 'F22a')      # several creatures: the sheet is attached without naming the token
def P(i, prompt, tag='T'): put(CH[i[0]], int(i[1:3]), i); S(i, prompt, '', tag, refs=['CHER'] if i in GROUP else None)
REF('REF-EZEKIEL', "Character reference sheet of {EZEKIEL}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times, empty hands, lips closed. {SHEETBG}.")
REF('REF-CHERUB-EZEKIEL', "Reference painting of {CHER}. It stands alone and complete in the middle of the picture, seen straight from the front, from the tips of its raised wings down to its bronze hooves. The man's face looks at us; joined to it on the left side of the picture a lion's face in profile looks to the left, and on the right side of the picture an ox's face in profile looks to the right; behind them the beak and crown of an eagle rise. Exactly four wings: two raised, two folded round the body. Solemn, awesome, noble, not a monster. {SHEETBG}. {NOPEOPLE}. {NOWRITE}.")

# ===== A: chapter 1, the heavens opened
P('A01a', "On the bank of {KEBAR}: a tired group of {EXILES}, sits among bundles and clay jars, and among them stands {EZEKIEL}, looking to the horizon. {NOHALO}. Morning. Wide view.")
P('A01b', "Seen from behind: {EZEKIEL}, very small on a river bank among reeds, and over him the whole sky tears open: the clouds part and boundless golden light stands behind them. {ONE}. {NOFIG}. Very wide view.")
P('A02a', "A long line of {EXILES}, with bundles walks toward us along a dusty road between canals, a few foreign soldiers in fringed dull-red tunics with pointed bronze helmets and spears beside them; far behind the high, straight mud-brick walls of a huge city. {GRAVE}. Wide view.", 'I')
P('A03a', "Portrait of the face of {EZEKIEL}, listening with his whole being, the wind in his hair. {ONE}. {FACE}. {NOHALO}. {PLAINBG}.")
P('A03b', "{EZEKIEL}, stands on the bank of {KEBAR}, one hand pressed to his chest, as if a great weight had come upon him; the reeds round him all bend one way. {ONE}. {NOHALO}. Medium-wide view.")
P('A04a', "From the far north a gigantic, dark whirlwind and a mountain-high storm cloud come over a flat brown plain, fire flashing inside the cloud and brilliant light all round its edges; in front, tiny, one man in a plum-brown cloak on a river bank. {ONE}. Very wide view.")
P('A04b', "The inside of a great storm cloud: dark blue-grey walls of cloud round a heart of fire, and in the centre of the fire a clear gleam like glowing amber. {HEAVBG}. {NOFIG}.")
P('A05a', "In the middle of fire and glowing cloud, still dim and dark against the light, stand exactly four tall, upright, winged forms like men, two in front and two behind. Only their outlines are seen. {HEAVBG}. Wide view.")
P('A06a', "{CHER}, stands in glowing cloud and small flames, seen straight from the front from its raised wings to its hooves. Exactly one creature. {HEAVBG}.")
P('A07a', "Close view of two straight legs like burnished bronze, that end in the cloven, polished hooves of a calf, standing on glowing cloud; sparks are mirrored in the metal; the lower feathers of two great wings above them. {HEAVBG}. {NOPEOPLE}.")
P('A10a', "Close view of the head of {CHER}, with three of its faces: in the middle, looking at us, the calm, beardless face of a man, on the left side a lion's face looking left, on the right side an ox's face looking right. Exactly one head. {HEAVBG}.")
P('A10b', "Close view in profile of the fourth face of a heavenly creature: the noble head of a golden-brown eagle with a clear amber eye, brown-gold wings raised behind it, firelight on the feathers. {HEAVBG}.")
P('A11a', "Seen from above and from afar: {FOURC} stand in a square, one at each corner, back to back; each has two wings spread upward that touch the wing tips of its neighbours, and two folded round its body. Exactly four creatures. {HEAVBG}. Wide view.")
P('A13a', "Between tall, half-seen, winged forms at the left and right edges burn heaps of glowing coals, and flames like torches run back and forth; white lightning springs out of the fire. {HEAVBG}. {NOPEOPLE}. Wide view.")
P('A15a', "{CHER}, stands on dark, flat ground on the left, and beside it on the right stands {WHEEL}, as high as the creature itself. Exactly one creature. Clouds and firelight behind. {NOWRITE}. Wide view.")
P('A16a', "{WHEEL}. It stands alone on dark ground before glowing cloud, light shining through the green stone. {NOPEOPLE}. {NOWRITE}. Medium view.")
P('A18a', "Very close view of the high, curved rim of a wheel of sea-green beryl stone; the rim is covered all along with many calm, open, living, dark eyes. {NOPEOPLE}. {NOWRITE}. Glowing cloud behind.")
P('A20a', "{FOURC} rise from the ground into a stormy sky, and beside each one of them rises one great upright wheel of green stone. Exactly four creatures and four wheels. Seen from below. {NOPEOPLE}. Wide view.")
P('A22a', "At the lower edge of the picture stand {FOURC}, and above their raised wing tips an immense, flat, clear vault spreads out like ice or crystal, sparkling, awesome, light streaming down through it. {HEAVBG}. {NOPEOPLE}. Wide view from below.")
P('A24a', "A tremendous waterfall and wild, white, roaring water between black rocks, spray in golden light. {EMPTY}. Wide view.", 'I')
P('A24b', "{FOURC} stand quite still in a row in glowing cloud, their heads raised, all their wings lowered. Exactly four creatures. {HEAVBG}. {NOPEOPLE}. Wide view.")
P('A26a', "One great, high-backed, straight, plain royal throne, cut from a single block of deep-blue, shining sapphire, stands on a wide, clear floor of crystal high above the clouds; on its seat and all round it burns {GLORY}. {NOFIG}. Only cloud and light fill the lower half of the picture: no crowd, no spectators, no silhouettes, no ground. Seen straight from the front. Wide view.")
P('A27a', "Nearer view, straight from the front: a high-backed, straight throne cut from deep-blue, shining sapphire, its back and two arms clearly seen; on its seat stands a tall, upright blaze, above clear as glowing amber, below like leaping fire, so bright that the throne glows. {NOFIG}. Only cloud and light fill the lower half of the picture: no crowd, no spectators, no silhouettes, no ground.")
P('A28a', "After rain: one complete, bright rainbow stands in a dark-blue cloud over a wide, wet, flat plain with a shining river. {EMPTY}. Very wide view.")
P('A28b', "{EZEKIEL}, has fallen facedown on the ground among the reeds, his forehead and both open hands in the dust, his face quite hidden, and over him lies strong golden light. {ONE}. {NOFIG}. {NOHALO}. Medium view.")

# ===== B: chapter 2, the call and the scroll
P('B01a', "Close view of {EZEKIEL}, on the ground on his elbows, lifting his dusty face a little, his eyes full of awe, golden light on him from the right. {ONE}. {NOFIG}. {NOHALO}.")
P('B02a', "{EZEKIEL}, stands upright on a river bank, just raised to his feet by {WIND}, his arms a little away from his body, his face lifted. {ONE}. {NOFIG}. {NOHALO}. Medium-wide view.")
R(2, 3, 's03e03d', 'A08b', 'T')
P('B03a', "Seen from the front: a crowd of Judeans, men and women in brown, blue and red wool, stands in a narrow stone street with folded arms, stubborn faces and hard, closed mouths; two men in front stop their ears with their hands and turn their heads away. {GRAVE}. Medium view.")
P('B06a', "Close view of four hard, hostile faces of bearded Judean men side by side, their mouths scornful, their eyes narrow. {FOUR}: four men. Dim light, a mud-brick wall behind.")
P('B06b', "Low, close view: dry thorn branches and briers on cracked brown earth, and between them two dark scorpions with raised tails; behind them, out of focus, the sandaled feet and the linen hem of a man who stands still. {HANDS}: no hands are seen.")
P('B08a', "Close view of {EZEKIEL}, standing, listening, his lips just parted, his eyes wide and steady. {ONE}. {FACE}. {NOFIG}. {NOHALO}. {PLAINBG}.")
P('B09a', "Out of a dense, golden-white, shining cloud on the right one strong, calm hand and forearm reach out and hold a rolled-up scroll of pale parchment toward {EZEKIEL}, on the left, who looks at it, astonished. Only one hand comes out of the cloud, no other part of a body. {NOHALO}. Medium view.")
P('B10a', "Close view: a parchment scroll lies unrolled across the whole picture on soft, glowing, golden cloud; its front, and its back where the end curls up, are both densely covered with rows of tiny, dark, blurred, unreadable strokes. {NOPEOPLE}. No hands. {HEAVBG}.")
P('B10b', "Three women in black shawls sit on the ground in ashes beside a cold hearth and weep, one with her hands stretched to the sky. {THREE}. {NOBLOOD}. Grey light. Medium view.", 'I')

# ===== C: chapter 3, sweet as honey, seven days, the watchman
P('C01a', "{EZEKIEL}, holds a rolled parchment scroll in both hands before his chest and looks down at it. {ONE}. {NOHALO}. {PLAINBG}. Medium-close view.")
P('C03a', "{EZEKIEL}, bites into the end of a rolled parchment scroll that he holds with both hands. {ONE}. {NOHALO}. {PLAINBG}. Close view, head and hands.")
P('C03b', "Portrait of the face of {EZEKIEL}, his eyes closed in wonder, his lips closed, tasting something sweet, warm golden light on him. {ONE}. {FACE}. {NOHALO}. {PLAINBG}.")
P('C04a', "Seen from behind: {EZEKIEL}, stands on a low dyke and looks at {TELABIB}, where people move about between the huts. Evening smoke. {NOHALO}. Wide view.")
P('C14a', "{EZEKIEL}, is lifted and carried through the air high above a flat brown plain with shining canals by {WIND}, his cloak streaming behind him, his arms spread. {ONE}. {NOHALO}. No wings. Very wide view.")
P('C14b', "Close view of {EZEKIEL}, walking against the wind, his brows drawn together, bitterness and anger in his eyes, his mouth closed hard. {ONE}. {NOHALO}. {PLAINBG}. Head and shoulders.")
P('C15a', "Before the mud-brick huts of {TELABIB}: {EZEKIEL}, sits silent on the bare ground with his hands lying in his lap, and round him in a half circle sit eight {EXILES}, silent too, and look at him. {GRAVE}. {NOHALO}. Medium-wide view.")
P('C15b', "Close view of an old exile woman and a small boy who watch somebody outside the picture on the left with worried, questioning eyes. {TWO}. {ROOMBG}.", 'I')
P('C16a', "Night: {EZEKIEL}, still sits on the same spot on the bare ground, alone under an immense sky full of stars, his cloak drawn round him. {ONE}. {NOHALO}. Wide view.")
P('C17a', "At dawn a watchman in a brown cloak stands on the top of a high stone city wall, a curved ram's horn at his lips, and looks out over wide, dark hills; far away dust rises. {ONE}. Wide view from the side.")
P('C17b', "Close view of {EZEKIEL}, standing upright, grave and resolved, daybreak on his face. {ONE}. {NOHALO}. {PLAINBG}. Head and chest.")

# ===== D: chapter 8, carried to Jerusalem in visions
P('D01a', "In a dim, low room of brown mud brick {EZEKIEL}, sits on a mat on the right, and before him on the floor sit five {ELDJ}, waiting. Exactly six people. {GRAVE}. {NOHALO}. One clay lamp. Medium-wide view.")
P('D03a', "High between earth and heaven, among torn clouds, {EZEKIEL}, hangs upright in the air, his hair blown straight upward, his robe streaming, far below him a brown land with a river. {ONE}. {NOHALO}. No wings. Wide view.")
P('D03b', "{AIR}: from high in the clouds one looks down on a pale walled city on a ridge among brown hills, and in it on a wide paved court a tall, long, pale golden, flat-roofed house. {EMPTY}. Very wide view.")
P('D03c', "In the deep shadow of a high, square stone gateway stands one heavy idol: an upright, square block of dark basalt, higher than a man, roughly carved into a stern, bearded face with blank eyes, without arms or legs, on a stone step, a clay bowl of smoking incense before it. A statue of stone. {NOPEOPLE}. {NOWRITE}. Medium view.")
P('D11a', "In a dark, windowless stone room a great many {ELDJ}, crowd in rows, each swinging a small bronze censer, thick clouds of incense between them; on the walls behind them crude carved outlines of snakes, lizards and beasts. {GRAVE}. No writing. Wide view.")
P('D11b', "Close view of one distinguished Judean of about fifty with a well-kept grey-black beard and a fine dark-green robe, who holds a small, flat, open bronze pan with a long handle, coals and rising smoke in it; his face is lit from below, his eyes are evasive. {ONE}. Dark background.")
P('D12a', "An old man of Judah kneels alone in a dark, narrow stone chamber before a small bronze bull statuette in a wall niche and looks back over his shoulder toward the door, as if somebody could see him. {ONE}. {NOWRITE}. One clay lamp. Medium view.")
P('D16a', "Early morning in {COURT}: in front, seen from the side, about twenty-five men in long robes bow low to the right, toward a great, red, rising sun; behind them on the left, unheeded, stands {TEMPLE_P}. {NOHALO}. Wide view.")
P('D16b', "Close view from the side of three grey-bearded men in long robes who kneel side by side, their arms stretched out toward the right, their eyes on a low, golden morning sun outside the picture; behind their backs on the left, out of focus, two bronze pillars and a golden door. {THREE}. {NOHALO}. Their hands are empty.")

# ===== E: chapter 10, the glory leaves the threshold
P('E04a', "{TEMPLE_P}: over the threshold of its open golden door, between the two bronze pillars, stands {GLORY}, and thick, luminous cloud pours out of the doorway. {NOFIG}. {NOPEOPLE}. Wide view.")
P('E04b', "{COURT}, quite filled with a flood of golden brightness and drifting luminous cloud, so that walls and paving almost vanish in it. {NOFIG}. {NOPEOPLE}. Wide view.")
P('E18a', "Close to the front of {TEMPLE_P}: the golden double door between the two bronze pillars stands open and is dark inside; a soft cloud of golden light has left the threshold and floats away over the paving toward the right edge. {NOFIG}. {NOPEOPLE}. Quite empty paving: no jars. Medium-wide view.")
P('E18b', "Above the raised wings of {FOURC}, who stand side by side, floats {GLORY}. Exactly four creatures. {NOFIG}. {HEAVBG}. Wide view.")
P('E19a', "Over a high, square stone gateway in a long, pale city wall hang in the morning air {FOURC}, one great wheel of green stone beside each, and above them {GLORY}. {NOFIG}. {NOPEOPLE}. Seen from outside, from below. Very wide view.")
P('E20a', "{EZEKIEL}, stands on pale stone paving and looks up, one hand before his mouth, recognising what he sees; moving golden light on his face and robe. {ONE}. {NOFIG}. {NOHALO}. Behind him only a plain, pale stone wall. Medium view.")

# ===== F: chapter 11, a heart of flesh; the glory on the mountain
P('F14a', "Close view of {EZEKIEL}, on his knees, his head bowed, listening with closed eyes, tears on his cheeks. {ONE}. {NOHALO}. Behind him only a plain, pale stone wall.")
P('F16a', "Night in a poor mud-brick hut: a family of {EXILES}, father, mother, a girl and a small boy, kneels close together on a mat round one clay lamp and prays with open hands; soft golden light rests on them. {FOUR}. {NOFIG}. {NOHALO}. Medium view.")
P('F17a', "From many sides long lines of people with bundles, children and donkeys come over a wide, dry land and join into one great stream that goes toward far green hills in the west. {NOWRITE}. Seen from above. Very wide view.")
P('F17b', "Seen from behind: an old man in a worn brown cloak and a girl of about ten stop on a hilltop and see before them a green land with terraces, vineyards and olive trees in the morning light. {TWO}. Wide view.")
P('F19a', "Close view: two rough, open hands hold a cold, grey, heavy stone, about as big as a fist. {HANDS}: exactly two hands. Dark background, cold light.", 'I')
P('F19b', "Close view: a bearded man of about forty-five with a hard, closed, scarred face bursts into tears, his whole face softening, both hands laid on his chest. {ONE}. {FACE}. Warm light from the side, dark background.", 'I')
P('F20a', "On a green hillside a great, glad crowd of men, women and children in plain wool clothes of brown, cream, blue and red stands close together with lifted faces in soft golden light. {NOFIG}. {NOHALO}. Wide view.")
P('F22a', "{FOURC} spread their wings wide over the flat roofs of a pale stone city at evening, great green wheels beside them, above them {GLORY}. Exactly four creatures. {NOFIG}. Very wide view.")
P('F23a', "Evening: over the top of a long hill with olive trees, east of a walled, pale stone city, stands {GLORY}. Between the hill and the city lies a deep, dark valley. {NOFIG}. {NOPEOPLE}. Very wide view.")
P('F23b', "{TEMPLE_P}, at dusk, grey and lifeless, no light in its open door, dead leaves on the platform. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')
P('F24a', "{EZEKIEL}, is carried by {WIND}, through a glowing evening sky toward a flat plain with a shining river. {ONE}. {NOHALO}. No wings. Seen from behind. Wide view.")
P('F24b', "In a dim, low room of brown mud brick {EZEKIEL}, opens his eyes and holds on to the wall with one hand, dazed; {ELDJ}, three old men, lean toward him. {FOUR}. {NOHALO}. One clay lamp. Medium view.")
P('F25a', "By {KEBAR}, at sunset: {EZEKIEL}, stands and speaks with both hands raised, and before him sits a crowd of {EXILES}, spellbound. {NOHALO}. Wide view.")
P('F25b', "Close view of three listening {EXILES}: a grey-bearded man with wet eyes, a young mother with a baby and a boy of about twelve. {THREE}, and one baby. Evening light.")

notes = ["Text (every verse whole, one beat per verse, cut from the BSB by program): Ezekiel " + '; '.join(f"{k}:" + ', '.join(str(p[1]) for p in PLAN if p[0] == k) for k in (1, 2, 3, 8, 10, 11)) + ". A condensed tier 2 unit (paintings, no clips), after the spine's note: selected chapters 1-3, 10-11; four verses of chapter 8 show why the glory departs.",
 "LEFT OUT: 1:8-9, 12, 14, 17, 19, 21, 23, 25 (repeated description), 2:4-5, 7, 3:2, 5-13, 18-27 (the watchman's task is told again in chapter 33, unit s07e01c), the signs of the brick and the hair and the words of judgment in 4-7, 8:2, 4-10, 13-15, 17-18, chapter 9 (the slaughter in the city and the mark), 10:1-3, 5-17, 21-22, 11:1-13, 15, 18, 21, and chapters 12-16.",
 "Speakers: EZ Ezekiel, who tells his book himself in the first person; N narrator only for 1:2-3, which speak of him in the third person; G the LORD.",
 "Still ids: A = chapter 1, B = 2, C = 3, D = 8, E = 10, F = 11, then verse and letter. BORROWED ART: ids R<chapter><verse><letter>. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-EZEKIEL (1:1 'the thirtieth year' is taken as his age, I; also for s07e01b to d) and REF-CHERUB-EZEKIEL (1:5-11; also for Ezekiel 41 and 43). His looks are I.",
 "GOD: 1:26-27 says 'a figure like that of a man' on the throne. By the rule of the project the Father is not shown as a figure: the pictures give only amber, fire and brilliant light over a sapphire throne. 2:9: the hand with the scroll is pictured because the text names it; nothing else of a body is seen. 8:3: the hand that takes him by the hair is not pictured.",
 "The colour of the wings and wheels between bronze and beryl follows 1:7 and 1:16. The creatures of Revelation 4 (s10e01a) are painted differently because John describes them differently. Whether the visions were seen with the eyes or in the spirit is not decided."]
finish(ID, "By the River Kebar", "Ezekiel 1–3; 8; 10–11 (selected verses)", C, B, {"G": "bm_george -2", "EZ": "bm_daniel"}, notes, ["Every spoken word is Scripture: verses from Ezekiel 1–3, 8 and 10–11.", "The imagery is artistic interpretation."], b['style'].replace("The hill country of Israel in the early Iron Age, about three thousand years ago:", "The ancient Near East in the time of the exile, about two thousand six hundred years ago:"), takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
ids = {x['id'] for x in author._beats}; print('no beat', set(ORDER) - ids, '| no picture', sorted(ids - set(ORDER)), '|', len(_reuse), 'borrowed')
print({x['id'][4:]: round(sum(len(s['text'].split()) for s in x['segs']) / max(len(ORDER.get(x['id'], [])), 1)) for x in author._beats})
todo = [s for s in J['stills'] if s['id'] not in J['selects']]
print('no sheet:', ','.join(s['id'] for s in todo if not s['refs'] or s['refs'] == ['TEMPLE_P'])); print('sheet:', ','.join(s['id'] for s in todo if s['refs'] and s['refs'] != ['TEMPLE_P']))
json.dump({"letters": {}, "beat_of": {i: k for k, v in ORDER.items() for i in v}, "cues": {"tension": ["D11a", "D16a"], "swell": ["A26a", "A27a"], "strike": "A28b", "resolve": "F17a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
