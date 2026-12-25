#!/usr/bin/env python3
"""Builds episodes/s05e05d/episode.json and layout.json (Psalms 110, 117, 118, 121, 126, 130, 133, 139 and 150, each complete). Run from the repo root.
PAINTINGS unit: no clips of its own; a few pictures are borrowed (R) with their banked clips. Pictures are laid in the order in which P and R are called."""
import sys, json; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's05e05d'; d = L('s05e02e'); q = L('s05e05a')
C = {'DAVID_M': {**d['characters']['DAVID_M']}}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'HEBREWS', 'NOWRITE', 'EMPTY', 'FORMLESS', 'LYRE', 'MAN', 'SCROLL']}
B.update({
 "PILGRIMS": "Israelite pilgrims, men, women, old people and children in simple ankle-length and knee-length clothes of cream, brown, dull red and grey-blue wool, with staffs and small bundles",
 "GATE": "one great, square, open gateway in a high, plain wall of huge pale stones, with two tall, plain wooden door leaves and one straight beam above; no arch, no columns, no carving",
 "ZION": "a small, walled city of pale stone houses with flat roofs on a hill ridge among higher green and brown hills; no domes, no columns, no pointed roofs",
 "THRONE": "one tall, plain, empty golden throne",
 "PRIESTS": "Israelite priests, bearded men in ankle-length plain white linen tunics with woven sashes and plain white linen caps",
 "WATCH": "a bearded Israelite watchman in a thick brown cloak",
 "DEEP": "an Israelite man of about fifty with a short grey-streaked black beard and wet, dark hair, in a torn dark-grey wool tunic",
 "SOLEMN": "All faces are serious, the lips closed",
 "NOBLOOD": "No blood, no wounds, no dead bodies",
 "SKYONLY": "Only sky fills the whole picture from edge to edge: no earth, no ground, no hills",
})
VO = {"DA": "am_puck -1", "G": "bm_george -2", "PE": "am_echo"}
QUOTE = {110: 'G', 118: 'PE', 126: 'PE', 139: 'DA'}      # who speaks the words inside quotation marks
n = 0; inq = False
def psalm(ch, last, who):
    global n, inq
    for v in range(1, last + 1):
        segs = []
        for part in re.split('([“”])', bsb.verse('PSA', ch, v)):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif re.search('[A-Za-z]', part): segs.append({"sp": QUOTE[ch] if inq else who, "text": part.strip(' —') if ch == 139 and v == 11 else part.strip()}); n += len(part.split())
        b = {"id": f"bpsa{ch}_{v:02d}", "ref": {"book": 'PSA', "ch": ch, "v": [v, v]}, "segs": segs}
        if v == last: b['pause'] = 3.2      # a breath between two psalms
        author._beats.append(b)
    assert not inq
for a in [(110, 7, 'DA'), (117, 2, 'N'), (118, 29, 'N'), (121, 8, 'N'), (126, 6, 'N'), (130, 8, 'N'), (133, 3, 'DA'), (139, 24, 'DA'), (150, 6, 'N')]: psalm(*a)
print(len(author._beats), 'beats', n, 'words')
CH = {'A': 110, 'B': 117, 'C': 118, 'D': 121, 'E': 126, 'F': 130, 'G': 133, 'H': 139, 'I': 150}
_reuse, ORDER = [], {}
def put(ch, v, i): ORDER.setdefault(f"bpsa{ch}_{v:02d}", []).append(i)
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    k = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[k]}"; put(ch, v, i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='I'): put(CH[i[0]], int(i[1:3]), i); S(i, prompt, '', tag)

# ===== A: Psalm 110
P('A01a', "Night on a flat roof: {DAVID_M}, stands with lifted face and listens in awe, {LYRE}, silent in his arm; soft golden light from above on his face. {ONE}. {FORMLESS}. {NOHALO}. Dark sky behind him. Medium view.")
P('A01b', "{THRONE}, stands high in a boundless golden radiance above dark clouds, and to its right, close beside it, stands a second throne of the same kind, empty too; before them one low golden footstool. {NOPEOPLE}. {FORMLESS}. {SKYONLY}. Wide view.")
P('A02a', "A long, plain golden royal sceptre lies across the whole picture on dark crimson cloth in strong side light; behind it, small and out of focus through an open window, {ZION}. {NOPEOPLE}. {NOWRITE}. Close view.")
P('A03a', "At the first light of dawn hundreds of young Israelite men in simple white linen tunics come freely over the ridge of a green hill, side by side, faces shining, without armour and without weapons. Wide view.", 'T')
P('A04a', "{DAVID_M}, seen from the side, kneels on the stone floor of a plain, dark room and lifts his open right hand as one who hears an oath; golden light falls through a small window. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
R(110, 4, 's02e01b', 'R1')
P('A05a', "Six golden crowns of different shapes lie overturned and broken on dark stone steps before a wall of storm cloud, lit by one hard white light from the upper right. {NOPEOPLE}. {NOBLOOD}. Medium view.")
P('A06a', "A wide, empty battlefield at dusk under a heavy red-grey sky: broken spears, split shields and torn, plain banners lie scattered over the plain as far as one can see. {EMPTY}. {NOBLOOD}. Very wide view.")
P('A07a', "Close view of a clear, cool brook running over round stones beside a dusty road in the heat of the day; two brown hands scoop up water. {HANDS}: exactly two hands.", 'T')
P('A07b', "A warrior in a plain, dusty cream tunic, seen from behind, stands up from a brook beside a road and lifts his head toward the bright morning sky over green hills. {ONE}. {NOHALO}. Wide view.")

# ===== B: Psalm 117
P('B01a', "People of many nations stand together on a wide hillside and lift their hands and faces with joy: dark-skinned Cushites in white cotton, Egyptians in pleated linen, bearded men of the East in long fringed robes, desert people in striped cloaks, islanders with short curly hair, men, women and children. {NOWRITE}. Morning light. Wide view.", 'T')
P('B02b', "Evening: a golden, calm sea without end under a high sky full of soft, warm clouds. {EMPTY}. No boats. Very wide view.")

# ===== C: Psalm 118
P('C01a', "A great procession of {PILGRIMS}, comes up a wide stone-paved road toward {GATE}, in bright morning light, many carrying green leafy branches. Seen from behind. Wide view.")
P('C02a', "A crowd of {HEBREWS}, close to us, men, women and children, calls out together with lifted faces and open hands. Bright sky behind them. Medium view.", 'T')
P('C03a', "Two rows of {PRIESTS}, stand on broad stone steps and sing with lifted faces, one of them holding a long, straight silver trumpet at his side. Plain pale stone wall behind. {NOWRITE}. Medium-wide view.", 'T')
P('C04a', "At the edge of the crowd a Cushite man, a grey-haired Philistine potter and a young Moabite woman with a child on her arm, strangers who fear the God of Israel, join in the song with shining eyes. {FOUR}, one of them a small child. Medium view.")
P('C05a', "{MAN}, squeezed between two dark, high walls of rock in a narrow cleft, looks up to a thin strip of bright sky and cries out, one arm stretched upward. {ONE}. {NOHALO}. Seen from above.", 'T')
P('C05b', "{MAN}, steps out of a dark, narrow rock cleft into a wide, sunlit green plain and spreads both arms. {ONE}. {NOHALO}. Seen from behind. Wide view.", 'T')
P('C06a', "{MAN}, stands calm and upright on a road, seen from the side; before him three big armed men in dark cloaks with raised clubs hesitate and draw back. {FOUR}. {NOBLOOD}. Medium-wide view.")
P('C07a', "Close view of {MAN}, looking straight ahead with quiet, fearless eyes in warm light from the right. {ONE}. {NOHALO}. Dark wall behind him.")
P('C08a', "In a wild storm of rain and wind {MAN}, his wife and two children sit dry and safe in a deep hollow of an immense rock and look out. {FOUR}. Medium-wide view.")
P('C09a', "A rich prince's high-backed chair of dark wood stands empty in a dim hall, one of its legs cracked and giving way, a purple cloth sliding from it to the floor. {NOPEOPLE}. {NOWRITE}. No windows with glass. Medium view.")
P('C10a', "Seen from high above: one single man in a brown mantle stands alone on a small hill, and from every side dark armies with spears move toward him across the plain. {NOBLOOD}. Very wide view.", 'T')
P('C11a', "Close view from the side: {MAN}, in the middle of a ring of levelled bronze spear points that stop a hand's breadth from him; he looks up and prays. {ONE}; the men who hold the spears are outside the picture. {NOBLOOD}. {NOHALO}.")
P('C12a', "A dense, dark swarm of wild bees whirls round the bent head and the raised arm of a man in a brown mantle, on a hot hillside. {ONE}. Medium view.", 'T')
P('C12b', "A heap of dry thorn branches in the desert flares up in one quick, bright, crackling fire at dusk, already burning down to thin ash at its edge. {EMPTY}. Medium view.", 'T')
P('C13a', "On a steep mountain path {MAN}, has been pushed and falls backward over the edge, but his hand has just caught hold of a strong root in the rock; morning light on the hand. {ONE}. Medium-wide view.")
P('C14a', "{MAN}, stands on a mountain top in the wind and sings aloud with open arms, golden light on his face. {ONE}. {NOHALO}. Wide valley behind him. Medium view.")
P('C15a', "Evening in a camp of brown and cream tents on a green hill: families, {HEBREWS}, sit round their fires, clap their hands, sing and laugh. Warm light. Wide view.", 'T')
P('C16a', "A mighty shaft of golden light breaks through towering dark clouds over a mountain range and lights one green valley. {EMPTY}. {FORMLESS}. No hand, no arm. Very wide view.")
P('C17a', "A man of about forty, thin and pale after a long illness, in a cream tunic, sits up on his mat in the first sunlight, and his wife and little daughter embrace him with tears of joy. {THREE}. Plain mud-brick room. Medium view.")
P('C18a', "{MAN}, with a bruised, tired but thankful face, sits on the edge of a dry, deep pit in the evening and looks at the ground from which he has just climbed out. {ONE}. {NOBLOOD}. {NOHALO}. Medium view.")
P('C19a', "{MAN}, seen from behind, stands before the two tall, closed wooden leaves of a great, square gate in a high wall of huge pale stones and knocks with his staff. {ONE}. No arch. Medium-wide view.", 'T')
P('C20a', "{GATE}: golden morning light streams out through it toward us, and a few {PILGRIMS}, seen from behind, walk into the light. Wide view.", 'T')
P('C21a', "{MAN}, kneels just inside a great stone gateway, his forehead bowed, both open hands lifted, others passing by him with joy. {NOHALO}. Medium view.")
P('C22a', "At a building site three stonemasons in dusty brown tunics shake their heads and turn away from one big, rough, unusual block of pale stone that lies apart in the grass. {THREE}. Medium-wide view.", 'T')
P('C22b', "Low view of the corner of a high, mighty wall of pale stone blocks: at the very foot, bearing both walls, lies one great, bright stone, larger and finer than all the others, in warm sunlight. {NOPEOPLE}. {NOWRITE}. Close view.", 'T')
P('C23a', "An old grey-bearded stonemason in a dusty brown tunic lays his flat hand on a great cornerstone and looks at it full of wonder; a boy of about ten beside him looks up at him. {TWO}. Medium view.")
P('C24a', "Sunrise over {ZION}: the first light floods over the roofs and hills, birds rise, on the roofs people greet the day with lifted arms. Very wide view.", 'T')
P('C25a', "Close view of many lifted, open hands of old and young people, some holding green palm leaves and leafy willow branches, against a bright morning sky. {HANDS}.")
P('C26a', "{PRIESTS}, four of them, stand in {GATE}, and stretch out their hands in blessing over a crowd of arriving {PILGRIMS}, seen from behind. Medium-wide view.", 'T')
P('C27a', "Warm sunlight pours over a glad crowd with green branches in a wide open court before a big, square, plain altar of rough stones with a horn-shaped point at each corner. Plain high walls, no columns, no arches. {NOWRITE}. Wide view.", 'T')
P('C27b', "Close view: a man's hands lay a cord of twisted flax round one of the horn-shaped stone corners of an altar; a white lamb stands quietly beside it, alive and unhurt. {HANDS}. {NOBLOOD}.", 'T')
P('C28a', "Close view of the face of an old Israelite woman with silver hair under a cream scarf, eyes closed, tears on her cheeks, singing softly with deep joy. {ONE}. {NOHALO}. Warm light.")
P('C29a', "Seen from high above, a great crowd of thousands of {PILGRIMS}, with green branches fills the streets of {ZION}, in golden evening light. Very wide view.")

# ===== D: Psalm 121
P('D01a', "{MAN}, with a staff and a small bundle, seen from behind, stands at the foot of a long road and lifts his eyes to high, steep, bare hills in evening light. {ONE}. {NOHALO}. Wide view.", 'T')
R(121, 2, 's01e01a', 'E8')
P('D03a', "Close view of a pilgrim's sandalled foot set firmly on a narrow ledge of a steep rocky path, small stones rolling away beside it into the depth. No face.", 'T')
P('D04a', "Night: {PILGRIMS}, about ten of them, lie asleep wrapped in cloaks round a low fire on a hillside, and over them stands a great, clear sky full of stars. {FORMLESS}. Wide view.")
P('D05a', "In white noon heat {MAN}, walks along a dusty road in the cool, wide shadow of one single, great, overhanging rock, bright sunlight all round. {ONE}. Seen from the side. Wide view.")
P('D06a', "A sleeping child of about four in its mother's arms under a dark cloak, seen in cool moonlight; the mother sits against a tree and looks at the moon. {TWO}. Medium view.", 'T')
P('D07a', "{MAN}, and his young son walk hand in hand along a narrow path through a dark valley; two wolves stand far off on the ridge and do not come nearer. {TWO}. A calm, soft light lies on the path. Wide view.")
P('D08a', "Morning: in the open door of a small stone house a mother in a dull-red dress looks after her grown son, who sets out on the road with a staff and turns to wave. {TWO}. Medium-wide view.", 'T')
P('D08b', "Evening: the same small stone house at the road, a lamp in its open door; an old, white-bearded traveller with a staff comes home, and a grey-haired woman stretches out her hands to him. {TWO}. Medium-wide view.", 'T')

# ===== E: Psalm 126
P('E01a', "A long column of homecoming exiles, {PILGRIMS}, with donkeys comes over the last dry hill, and before them in the first morning light lies {ZION}; the people at the front stand still like dreamers. Seen from behind. Very wide view.", 'T')
P('E02a', "Homecoming exiles, men, women and children in dusty wool clothes, laugh, weep, embrace one another and throw up their arms at the foot of a city wall of broken pale stones. Medium view.", 'T')
P('E02b', "Foreign merchants in fringed, patterned robes with camels stop at the roadside and look with astonishment at a singing crowd of travellers in the distance. {NOWRITE}. Medium-wide view.", 'T')
P('E03a', "An old grandmother in a brown dress dances slowly hand in hand with two small girls among half-built stone houses; people round them clap. Evening sun. Medium view.")
P('E04a', "A dry, winding stream bed in the bare tan desert of the Negev, suddenly filled with fresh, rushing brown water after far rain; first green on its banks, dark clouds over far hills. {EMPTY}. Wide view.", 'T')
P('E05a', "A thin farmer in a worn grey tunic walks over dark ploughed earth under a grey sky and sows seed from a cloth bag, tears on his face. {ONE}. Medium view.", 'T')
P('E05b', "In blazing summer light reapers, men and women in cream and red wool, cut tall golden wheat with small sickles and sing. Wide view.", 'T')
P('E06a', "Seen from behind, a bent, lonely man with a bag of seed over his shoulder goes out over a wide, bare field in cold rain. {ONE}. Very wide view.", 'T')
P('E06b', "The same field in golden evening light: a sunburnt farmer with a grey-streaked beard comes toward us laughing, both arms full of tall, golden sheaves of wheat, his children running beside him. {THREE}: one man and two children. Medium-wide view.", 'T')

# ===== F: Psalm 130
P('F01a', "{DEEP}, stands up to his chest in black water at the bottom of a deep, dark rock shaft and cries upward with lifted face; far above one small, pale opening. {ONE}. {NOHALO}. Seen from above.", 'T')
P('F02a', "Close view of {DEEP}, in near darkness, his face lifted, his lips parted, pleading, drops of water on his skin, a faint light from above. {ONE}. {NOHALO}.")
P('F03a', "{DEEP}, kneels bowed on a dark stone floor among countless small, dark pebbles laid in long rows that go away into the darkness on every side. {ONE}. {NOWRITE}. Seen from above.")
P('F04a', "The same dark stone floor in soft, warm light, empty and clean, no pebble left on it: {DEEP}, on his knees lifts his head in wonder. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('F05a', "{DEEP}, sits wrapped in a grey cloak at a small, open window without glass and looks out into the night, waiting; {SCROLL}, on his knees. {ONE}. {NOHALO}. Medium view.")
P('F06a', "{WATCH}, stands alone on a high city wall in the last hour of the night, leaning on his spear, and looks to the east, where the sky is still dark. {ONE}. Seen from the side. Wide view.", 'T')
P('F06b', "Close view of {WATCH}, tired, frost in his beard; on his face the very first pale rose light of morning. {ONE}. {NOHALO}.", 'T')
P('F07a', "Families, {HEBREWS}, stand on flat roofs before sunrise and look all in one direction, toward a bright, golden horizon. Seen from behind. Wide view.")
P('F08a', "Sunrise: a pair of heavy, broken wooden stocks and a cut rope lie in the grass; beyond them, small, people walk up a hill into the morning light. {NOWRITE}. Low view.")

# ===== G: Psalm 133
P('G01a', "Seven brothers of all ages, bearded Israelite men, sit close together round a low table in a courtyard under a vine, share bread and laugh, arms on one another's shoulders. Exactly seven men. Warm evening light. Medium-wide view.", 'T')
P('G02a', "Close view of an old high priest with a long, full white beard, eyes closed, seen from the side: clear golden oil shines on his white hair and runs down over his beard onto the neck of his blue robe. {ONE}. No cup, no hand in the picture. {NOHALO}.", 'T')
P('G03a', "Early morning: the high, snow-streaked Mount Hermon far in the north; soft white mist and dew drift down from it over green lower hills with {ZION}, small, on one of them. {EMPTY}. Very wide view.", 'T')

# ===== H: Psalm 139
P('H01a', "{DAVID_M}, sits alone at night beside a small clay lamp, his hands open on his knees, and looks into the dark as one who knows that he is seen. {ONE}. {NOHALO}. Medium view.")
P('H02a', "Early morning: {DAVID_M}, rises from his mat on a flat roof, one hand on the ground, the first light on him, seen from high above. {ONE}. {NOHALO}.", 'T')
P('H03a', "Seen from very high above, one tiny man walks along a thin, winding path through a wide land of hills and fields. {ONE}. Very wide view.", 'T')
P('H04a', "Close view of {DAVID_M}, about to speak, his lips just parted, one finger near his mouth, thoughtful. {ONE}. {NOHALO}. Dark background.", 'T')
P('H05a', "{DAVID_M}, walks across a plain in thick, softly shining white mist that stands close behind him and before him on every side; his face is at peace. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('H06a', "{DAVID_M}, small, seen from behind, stands at the foot of an immense, sheer mountain whose top is lost in bright clouds, his head laid back. {ONE}. Very wide view.")
P('H07a', "{DAVID_M}, in a dark cloak hurries along a lonely night road and looks back over his shoulder. {ONE}. {NOHALO}. Medium-wide view.")
P('H08a', "A sea of high, sunlit white clouds seen from above, and over it the deep blue, endless vault of heaven with the first stars. {SKYONLY}. {NOPEOPLE}. Very wide view.", 'T')
P('H08b', "A deep, black cavern far under the earth with a still, black pool, and even there one soft, faint, golden shimmer on the lowest stone. {NOPEOPLE}. {FORMLESS}. Wide view.", 'T')
R(139, 9, 's01e01a', 'E11')
P('H09a', "A tiny, lonely hut of driftwood stands on a bare rocky headland at the farthest edge of the world, before an endless grey sea in dawn light. {EMPTY}. Very wide view.", 'T')
P('H10a', "Close view: a father's big brown hand holds the small hand of a child firmly on a steep path at the edge of the sea. {HANDS}: exactly two hands.")
P('H11a', "{DAVID_M}, crouches in the deepest darkness, only the edge of his face and one hand faintly seen, and draws his cloak round him. {ONE}. {NOHALO}. Almost black picture.", 'T')
R(139, 12, 's01e01a', 'E10')
P('H13a', "Close view of a young Israelite mother in a grey-blue dress, great with child, who lays both hands on her round, clothed belly and smiles quietly with closed lips, in soft window light. {ONE}. {NOHALO}.", 'T')
P('H13b', "Close view of a woman's hands knitting together fine threads of red, blue and white wool on a small wooden frame. {HANDS}: exactly two hands. {NOWRITE}.")
P('H14a', "{DAVID_M}, looks with wonder at his own open hand, turned in the morning light. {ONE}. {NOHALO}. Medium-close view.", 'T')
P('H15a', "Deep, dark, warm brown earth in cross-section, and in its depth fine, shining golden and red threads that weave together into one soft, round pattern of light. {NOPEOPLE}. No figure, no body, no face. Close view.")
P('H16b', "An old, thick, blank leather scroll lies half unrolled on dark stone in a pool of golden light, seen flat from the side so that only its rolled edge is seen. {NOPEOPLE}. {NOWRITE}. Close view.", 'T')
P('H17a', "{DAVID_M}, lies on his back on a grassy hill at night, his arms under his head, and looks up into an immense sky crowded with stars. {ONE}. {NOHALO}. Seen from above. Wide view.")
P('H18a', "Close view: fine golden sand runs through the fingers of a brown hand on an endless beach, grain after grain, in low light. {HANDS}: exactly one hand.", 'T')
P('H18b', "First light: {DAVID_M}, has just awoken under a tree on a hillside and sits up, a quiet smile with closed lips on his face. {ONE}. {NOHALO}. Medium view.", 'T')
P('H19a', "At night by a red fire {DAVID_M}, turns his back with a hard, sorrowful face on four dark, armed men who sit whispering behind him; he stretches out his open hand to keep them away. {NOBLOOD}. {SOLEMN}. Medium-wide view.")
P('H20a', "Close view of two men in dark, rich robes in a dim hall, one whispering with a sly face behind his hand into the other's ear. {TWO}. {NOWRITE}.", 'T')
P('H21a', "{DAVID_M}, stands alone with clenched fist and burning eyes before a dark, stormy sky. {ONE}. {NOHALO}. Medium view.")
P('H22a', "{DAVID_M}, on the left stands alone on one side of a deep, dark cleft in the rock, and far on the other side, small and dark, stands a band of armed men with spears. {NOBLOOD}. Wide view.")
P('H23a', "{DAVID_M}, has sunk to his knees; the anger has gone out of his face, he lays his open hand on his own breast and lifts his eyes. {ONE}. Soft light from above. {FORMLESS}. {NOHALO}. Medium view.", 'T')
P('H23b', "Close view: a goldsmith's small clay crucible with molten gold glowing in a charcoal fire, the surface clear and bright as a mirror. {NOPEOPLE}. {NOWRITE}.")
P('H24a', "At sunrise {DAVID_M}, seen from behind, walks along a straight, bright path that leads through green hills to a golden horizon. {ONE}. {NOHALO}. Very wide view.", 'T')

# ===== I: Psalm 150
R(150, 1, 's01e01a', 'B3')
P('I01a', "A wide open court with plain, high walls of pale stone, full of {HEBREWS}, who lift their hands in the morning light; in the middle a row of {PRIESTS}. No columns, no arches, no domes. {NOWRITE}. Wide view.", 'T')
P('I02a', "Immense snow mountains, a mighty waterfall and a rainbow in its spray, in the light after a storm. {EMPTY}. Very wide view.")
P('I03a', "Close view from the side of a white-bearded Israelite man in a white linen tunic who blows a long, curved ram's horn with all his breath. {ONE}. {NOWRITE}. Bright sky behind him.", 'T')
R(150, 3, 's05e03c', 'D16b')
P('I04a', "Young Israelite women in long-sleeved, ankle-length dresses of red, ochre and blue-grey wool dance in a ring on a hilltop and beat small hide hand drums, hair and scarves flying. Evening sun. Medium-wide view.", 'T')
P('I04b', "An old shepherd in a brown cloak blows a simple double reed pipe, and beside him a girl of about twelve plucks {LYRE}. {TWO}. Medium view.", 'T')
P('I05a', "Close view: two strong hands strike a pair of broad, dull bronze cymbals together over the head of a joyful crowd that is out of focus. {HANDS}: exactly two hands. {NOWRITE}.", 'T')
P('I06a', "An immense crowd of people of every age and every people on a green hillside sings with lifted faces, and between them stand sheep, oxen and dogs, and birds fly over them, in glorious golden morning light. {NOWRITE}. Very wide view.", 'T')
R(150, 6, 's01e01a', 'F3')
R(150, 6, 's01e01a', 'G6')

NOTES = [
 "Text: Psalms 110, 117, 118, 121, 126, 130, 133, 139 and 150, each complete. The other psalms of 110-150 are left out (among them 113-116, 119, 122, 127, 137, 145-149).",
 "Speakers: N narrator; DA David in the psalms that carry his name (110, 133, 139); G the LORD, for the words quoted as his in 110:1, 2 and 4; PE the people, for the words quoted in 118:2-4, 15-16 and 126:2.",
 "Still ids: letter = psalm (A 110, B 117, C 118, D 121, E 126, F 130, G 133, H 139, I 150), then verse and letter. R... = borrowed. Tags: T from the text, I inferred, D dramatized. Most images of a psalm are I: poetry is painted as pictures, not as events.",
 "Psalm 110: who 'my Lord' is stays open in the picture (two empty thrones, no figure). Jesus and Peter quote the verse about the Messiah (Matthew 22:44, Acts 2:34); the end card does not explain it. 110:6 'heaping up the dead' is spoken and painted as an empty battlefield.",
 "Psalm 118:22-26 is quoted in the Gospels; it is painted in its own setting, a procession to the gates in Jerusalem. The buildings are plain, because the date of the psalm is not given.",
 "Psalm 139:19-22: the words of hatred are spoken as written; no violence is shown. 139:13-16: no unborn body is shown.",
 "Psalm 126: the return from exile (I); the city stands in ruins and is half rebuilt.",
]
finish(ID, "Let Everything That Has Breath", "Psalms 110, 117, 118, 121, 126, 130, 133, 139, 150", C, B, VO, NOTES, ["Every spoken word is Scripture: nine complete psalms.", "The imagery is artistic interpretation."],
 "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. The land of Israel in the days of the kings and of the return from exile, two and a half to three thousand years ago: where people are described they are fully dressed in simple garments of wool or linen; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects.", takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {b['id'] for b in author._beats}; assert set(ORDER) == have, set(ORDER) ^ have
mixed = {b: o for b, o in ORDER.items() if any(i[0] == 'R' for i in o) and any(i[0] != 'R' for i in o)}
LX = json.load(open(f'episodes/{ID}/layout_extra.json')) if os.path.exists(f'episodes/{ID}/layout_extra.json') else {}
json.dump({"letters": {}, "beat_of": {i: b for b, o in ORDER.items() for i in o}, "skip": [i for o in mixed.values() for i in o], "again": mixed, "min_shot": 2.5,
           "cues": {"tension": ["H19a", "H22a"], "swell": ["I03a", "I05a"], "strike": None, "resolve": "I06a"}, **LX}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs']); k = len(ORDER[b['id']])
    if not 7 <= w / k <= 30: print('  words per picture', b['id'], w, k)
print(len(_reuse), 'reused')
