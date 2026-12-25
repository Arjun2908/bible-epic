#!/usr/bin/env python3
"""Builds episodes/s05e06b/episode.json (1 Kings 4-6, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's05e06b'; a = L('s05e06a'); j = L('s04e01e')
C = {'SOLOMON': a['characters']['SOLOMON'],
 'HIRAM': {"name": "Hiram king of Tyre", "ref": "refs/REF-HIRAM.jpg", "voice": "bm_lewis -1",
  "desc": "Hiram, the Phoenician king of Tyre, a lively, well-fed man of about sixty with sea-tanned olive skin, a broad face with a large curved nose, laughing, shrewd light-brown eyes with deep creases, short, tightly waved silver-grey hair held by one narrow plain gold band and a short, carefully curled, silver-grey beard, wearing an ankle-length white linen robe and over it a long, wrapped mantle of deep reddish-purple wool with a fringed hem, and leather sandals"},
 'TEMPLE': {"name": "the temple of Solomon", "ref": "refs/REF-TEMPLE.jpg", "voice": "",
  "desc": "the temple that Solomon built: one tall, long, rectangular, flat-roofed house of smooth, finely dressed, pale golden limestone blocks, three times as long as it is wide; at its narrow front a high, deep, plain, square open porch as wide as the house, without any pillars, and behind it a tall double door overlaid with gold; along its two long sides and its back a lower annex of three low storeys of small chambers, half as high as the house; above the annex one row of narrow, high windows; no columns, no gable, no arches, no dome, no towers, no steps of a pyramid"}}
B = {k: j['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'AIR']}
B.update({k: a['blocks'][k] for k in ['CITY', 'HALL', 'THRONE', 'GUARD']}); B['THALL'] = B.pop('HALL')
B.update({
 "ISR": "Israelite men, women and children with olive skin and dark hair, the men bearded and in knee-length wool tunics of cream, brown and olive, the women in ankle-length dresses of dull red, blue and brown with plain linen head scarves",
 "WORKM": "Israelite workmen, strong bearded men with olive skin in short, dusty wool tunics of cream, brown and grey",
 "TYRM": "Phoenician workmen of Tyre, sun-tanned men with short curled beards in short red-brown and white tunics with plain leather belts",
 "OFFIC": "royal officials, dignified bearded Israelite men between forty and sixty-five in ankle-length robes of olive, rust, grey and ochre wool with woven belts",
 "MORIAH": "a broad, bare, flattened rock platform on a hilltop above the City of David, with a deep valley beside it and olive-covered hills beyond",
 "TYRE": "Tyre: a rich, dense harbour town of tall, flat-roofed houses of tan stone on a small rocky island close to the shore, broad wooden ships with one square sail before it; no domes, no towers, no arches",
 "LEBANON": "the high mountains of Lebanon with snow on their ridges and a dark forest of huge, ancient, flat-topped cedars on their slopes",
 "QUARRY": "a wide limestone quarry with high, step-like walls of pale, freshly cut rock under a hot sky",
 "MAINHALL": "inside the main hall of the temple: one very long, high, narrow, straight room, wholly panelled from the floor to the flat ceiling in red-brown cedar wood carved in low relief with rows of round gourds, open flowers and palm trees, lit by narrow, slanting beams of daylight from a row of small, high windows; no columns, no arches, no lamps, no furniture",
 "GOLDHALL": "inside the finished main hall of the temple: one very long, high, narrow, straight room whose walls, floor and flat ceiling are wholly overlaid with softly shining gold, the walls carved in low relief with open flowers and palm trees, lit by narrow, slanting beams of daylight from small, high windows; no columns, no arches, no windows at eye level, no furniture",
 "INNER": "the inner sanctuary of the temple: one perfectly cube-shaped room without windows, its walls, floor and ceiling wholly overlaid with softly shining gold; quite empty but for what is described; no columns, no arches, no lamp",
 "CHERUBS2": "two gigantic, equal golden statues of cherubim, each a grown, solemn, upright, long-robed winged figure with a grave adult face and straight hair, standing on its feet and three times as tall as a man, side by side, facing us, each with exactly two wings stretched straight out sideways, so that the outer wings touch the side walls and the inner wings touch each other in the middle; not children, not babies, not putti",
 "NEW": "of new, pale, freshly cut stone",
})
VO = {"S": a['voices'].get('S') or a['voices'].get('SO') or a['characters']['SOLOMON']['voice'], "H": "bm_lewis -1", "G": "bm_george -2"}
def part(ch, x, y, sp={}, skip=()): beats([('1KI', ch, x, y)], {('1KI', ch, v): w for v, w in sp.items()}, skip={('1KI', ch, v) for v in skip})
part(4, 1, 1); part(4, 7, 7); part(4, 20, 21); part(4, 25, 25); part(4, 29, 30); part(4, 32, 34)
part(5, 1, 12, {**{v: 'S' for v in (3, 4, 5, 6)}, 7: 'H', 8: 'H', 9: 'H'}); part(5, 13, 13); part(5, 15, 15); part(5, 17, 18)
part(6, 1, 2); part(6, 7, 7); part(6, 9, 9); part(6, 11, 13, {12: 'G', 13: 'G'}); part(6, 18, 18); part(6, 21, 21); part(6, 23, 23); part(6, 27, 30); part(6, 38, 38)
def cut(i, *keep):      # only whole clauses of a verse (the BSB snapshot misprints 6:1 and 6:38)
    b = next(b for b in author._beats if b['id'] == i); t = b['segs'][0]['text']; assert len(b['segs']) == 1 and all(k in t for k in keep), i; b['segs'] = [{"sp": 'N', "text": k} for k in keep]
cut('b1ki4_01', "So King Solomon ruled over Israel,")
cut('b1ki6_01', "In the four hundred and eightieth year after the Israelites had come out of the land of Egypt,", "he began to build the house of the LORD.")
cut('b1ki6_38', "the temple was finished in every detail and according to every specification. So he built the temple in seven years.")
print(sum(len(s['text'].split()) for b in author._beats for s in b['segs']), 'words,', len(author._beats), 'beats')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-HIRAM', "Character reference sheet of {HIRAM}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", refs=[])
REF('REF-TEMPLE', "Architectural reference painting of {TEMPLE}. The whole building stands completely inside the picture, seen from the front left corner and a little from above, on a bare, flat rock platform, so that its narrow front with the open porch and its one long side with the lower three-storey annex can both be seen clearly. Exactly one building, nothing round it. {NOPEOPLE}. Clear, soft daylight.", refs=[])

# ===== A: 1 Kings 4
P('A01a', "In {THALL}: {SOLOMON}, sits upright on {THRONE}, young and calm, while on both sides rows of {OFFIC}, stand and look at him. {NOHALO}. {NOWRITE}. Wide view.")
P('A07a', "A long train of loaded donkeys and ox carts with sacks of grain, baskets of fruit and clay jars climbs a road toward {CITY}, driven by {WORKM}; an official in an ochre robe walks in front. Morning light. Wide view.")
P('A07b', "In a cool storeroom an official in a rust-red robe watches as men pile up round loaves of bread, sacks of flour, baskets of figs and jars of oil. Exactly four men. {NOWRITE}. Medium view.", 'I')
P('A20a', "A joyful feast in the open: a great many {ISR}, sit in long rows on mats on a green hillside among olive trees, eat, drink from clay cups and talk; children run between them. Golden evening light. Very wide view.")
P('A20b', "{AIR}: a hilly, green land full of villages and fields under a warm sky, countless small, thin, blue threads of hearth smoke, and at its edge a long, pale sandy beach beside a blue sea. {EMPTY}. Very wide view.")
P('A21a', "Foreign envoys in fringed, striped robes of red, green and white, Arameans, Philistines and men of the desert, walk one behind the other through a high doorway of cedar posts, each carrying a gift: a chest, a bronze jar, a folded cloth, a small young gazelle. {NOWRITE}. Exactly four men. Medium-wide view.")
P('A21b', "{AIR}: on the left, far away, one great, broad river in a brown plain, on the right a flat, sandy coast, and between them a long, wide land of mountains and valleys in the light of one single evening. {EMPTY}. {NOWRITE}. Very wide view.")
P('A25a', "A white-haired Israelite farmer sits in deep peace on a stone under his own grapevine, that grows over a wooden frame, a great, broad-leaved fig tree beside him; his small granddaughter leans against his knee and eats a fig. {TWO}: an old man and a little girl. Warm evening light. Medium view.")
P('A25b', "In a quiet village lane at dusk the door of a flat-roofed stone house stands wide open; a mother sings to a baby on the doorstep, a shepherd brings his sheep home. {TWO}: a woman with a baby in her arms and a shepherd. No guards, no weapons. Medium-wide view.", 'I')
P('A29a', "Portrait of the face of {SOLOMON}, by the light of one small clay oil lamp, thinking deeply, his eyes alive and clear. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. Dark room behind him. {NOHALO}.")
P('A29b', "A vast, pale sandy beach at sunset, seen from very near the ground, so that the single grains of sand sparkle in front and the shore runs on without end. {EMPTY}. Low, very wide view.")
P('A30a', "Three old foreign sages, one Egyptian with a shaven head in a white linen robe, one Aramean with a long, curled grey beard in a dark-red fringed robe and one man of the desert in a striped brown cloak, sit side by side on a bench and listen, astonished. {THREE}: three men. A plain stone wall behind. {NOWRITE}. Medium view.", 'I')
P('A32a', "Night: {SOLOMON}, sits at a low cedar table with a reed pen in his hand over a blank sheet of papyrus, his face lifted, searching for a word; a small clay oil lamp burns beside him. {ONE}. {NOWRITE}. {NOHALO}. Medium view.")
P('A32b', "In the evening on a flat roof an Israelite musician of about fifty with a grey-streaked beard plays a small wooden lyre and sings, his eyes closed; roofs and hills in the blue dusk behind him. {ONE}. {NOWRITE}. Medium view.", 'I')
P('A33a', "Under a gigantic, ancient cedar on a mountain slope stands {SOLOMON}, very small, and lays one hand on its trunk, looking up into its crown. {ONE}. {NOHALO}. Low, wide view.")
P('A33b', "Very close view: a small, tender, grey-green hyssop plant with tiny pale-violet flowers grows out of a crack in an old, rough stone wall, in warm side light. {NOPEOPLE}.")
P('A33c', "{SOLOMON}, kneels at the edge of a garden pool and shows two boys a green lizard on a stone, while a white heron stands in the water and silver fish swim under the surface. {THREE}: a young king and two boys. {NOHALO}. Medium view.")
P('A34a', "On the road below {CITY}, long caravans of camels, horses and foreign men in striped and fringed robes of many colours come from several sides and climb up to its gate. Very wide view.")
P('A34b', "In {THALL}: {SOLOMON}, seated on {THRONE}, speaks with one open hand, and round him on the floor and on benches sit men of many nations, dark-skinned and light-skinned, in robes of many colours, and listen spellbound. {NOHALO}. {NOWRITE}. Medium-wide view.")

# ===== B: 1 Kings 5
P('B01a', "{TYRE}, in clear morning light, seen from the mainland shore. {NOPEOPLE}. Very wide view.")
P('B01b', "On a palace terrace of tan stone above the blue sea {HIRAM}, sends off two bearded envoys in fringed red-brown robes, his arm pointing to the far mountains inland. {THREE}: three men. {NOWRITE}. Medium view.")
P('B01c', "Memory of an earlier day, in soft, hazy light: {HIRAM}, his hair and beard still black, clasps the forearm of an Israelite king of about forty with reddish-brown hair and beard in a dark-blue mantle, seen half from behind. {TWO}: two men. Medium view.", 'I')
P('B02a', "{SOLOMON}, standing in {THALL}, speaks earnestly to two bearded envoys in fringed red-brown robes, who bow before him. {THREE}: three men. {NOHALO}. Medium view.")
P('B03a', "Memory in soft, hazy light: an Israelite king of about forty-five with reddish-brown hair and beard in a dusty tunic and a leather corselet, a sheathed sword at his side, stands tired on a hill among low army tents and looks into the distance. {ONE}. No fight, no blood. Medium-wide view.")
P('B04a', "Bronze-headed spears and round hide shields hang unused in one row on a wall, dusty, a small bird has built its nest on one of the shields. {NOPEOPLE}. {NOWRITE}. Quiet light. Medium view.", 'I')
P('B05a', "At dawn {SOLOMON}, stands alone on {MORIAH}, quite bare still, with his mantle round him, and looks at the empty rock where the house shall stand. {ONE}. {NOHALO}. {EMPTY} but for him. Wide view.")
P('B05b', "Memory in soft, hazy light: an old Israelite king with a white beard, propped up on a bed, holds the hand of a boy of about twelve, who sits beside him and listens. {TWO}. One small clay oil lamp. Medium view.", 'I')
P('B06a', "{LEBANON}, in cold, clear morning light, mist in the valleys. {EMPTY}. Very wide view.")
P('B06b', "Two {TYRM}, stand on both sides of a mighty cedar trunk and strike it in turn with bronze axes, chips fly, the cut is already deep. {TWO}: two men. Forest behind. Medium view.")
P('B07a', "{HIRAM}, on a terrace above the sea, spreads both arms and laughs with joy, a rolled papyrus letter in one hand. {ONE}. {NOWRITE}. {NOHALO}. Blue sea and sky behind. Medium view.")
P('B07b', "Portrait of the face of {HIRAM}, his eyes lifted gratefully, his lips closed in a warm smile. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. Blue sky behind.")
P('B08a', "{HIRAM}, sits at a table of dark wood and dictates; a young clean-shaven scribe in a white tunic writes with a reed pen on a sheet of papyrus, whose surface is turned away from us. {TWO}. {NOWRITE}. Medium view.")
P('B09a', "Down a steep mountain track a team of eight oxen drags one immense, bare cedar log on a wooden sledge, guided by four {TYRM}; far below lies the blue sea. Wide view.")
P('B09b', "On the open blue sea near the coast three long rafts of many cedar logs, bound together with ropes, are towed by one broad wooden ship with a square sail. Seen from above. Very wide view.")
P('B09c', "On a sandy beach {WORKM}, untie the ropes of a stranded raft and roll the heavy, wet cedar logs up onto the shore; a wide, flat coast behind. Medium-wide view.")
P('B10a', "Great stacks of long, red-brown cedar beams lie on a dusty square before the wall of {CITY}; a carpenter in a cream tunic lays his flat hand on the wood and smells it. {ONE}. Medium-wide view.", 'I')
P('B11a', "In a harbour of tan stone Israelite porters carry sacks of wheat and tall clay oil jars down a plank from a broad wooden ship, while a man of Tyre in a red-brown robe counts them. {NOWRITE}. Medium-wide view.")
P('B12a', "In {THALL}: {SOLOMON}, on the left, and {HIRAM}, on the right, sit opposite each other at a low table with bread and two cups of wine and give each other the right hand across it. {TWO}: two men. {NOHALO}. Medium view.")
P('B13a', "An endless column of {WORKM}, with bundles, saws and ropes on their shoulders walks away from us along a road toward far, snow-topped mountains. Seen from behind. Wide view.")
P('B15a', "In {QUARRY}: hundreds of {WORKM}, some small and far away on the steps of rock, split the stone with wooden wedges and stone hammers; white dust hangs in the hot air. Very wide view.")
P('B15b', "Close view of a porter of about thirty-five, bearded, sweat and white dust on his face, who bends under a heavy load of stone in a basket on his back, held by a strap across his forehead. {ONE}. Pale rock behind.")
P('B17a', "In {QUARRY}: twelve {WORKM}, pull with ropes one gigantic, perfectly squared pale stone block over wooden rollers, others push it with long beams. Medium-wide view.")
P('B18a', "Side by side at a stone block kneel an Israelite stonecutter with a full dark beard in a cream tunic and a man of Tyre with a short curled beard in a red-brown tunic; both smooth the same surface with bronze chisels and wooden mallets. {TWO}: two men. Medium view.")
P('B18b', "Two carpenters saw a long, straight board from a cedar log with a long bronze saw, one above, one below, fragrant sawdust falls golden through a beam of light. {TWO}: two men. Medium view.")

# ===== C: 1 Kings 6
P('C01a', "Memory of a night long ago, in dim amber light: seen from behind, a countless crowd of men, women and children with bundles, sheep and donkeys walks away from us out of a land of flat brown plains toward the first light of dawn. Very wide view.")
P('C01b', "Spring morning on {MORIAH}, red poppies in the grass at its edge: {WORKM}, lower one huge, squared, pale stone with ropes and beams into a long, straight trench in the rock; {SOLOMON}, stands beside it and watches. {NOHALO}. Medium-wide view.")
P('C02a', "The temple of Solomon half built on {MORIAH}: the long, straight, windowless lower walls {NEW} already stand twice as high as a man in the shape of one long rectangle, wooden scaffolds of poles along them, small workmen on them. Seen from above. Very wide view.")
P('C02b', "Two men stretch a long, straight measuring cord along the foot of a smooth, new, pale stone wall; one of them kneels at the corner with a wooden set square. {TWO}: two men. {NOWRITE}. Medium view.", 'I')
P('C07a', "In deep quiet four {WORKM}, lower one finished, smooth, perfectly squared, pale golden stone block without a sound onto its place on top of a long, straight wall of equally smooth, large, perfectly squared blocks, guiding it with their bare, open hands; no hammer, no chisel, no tool anywhere. {GRAVE}. Medium view.")
P('C07b', "Hammers and chisels lie side by side, unused, on a heap of stone chips in {QUARRY}, in the evening light. {NOPEOPLE}. {NOWRITE}. Close view.", 'I')
P('C09a', "High up on the open top of a tall building with walls of smooth, large, perfectly squared pale golden stone blocks men lay long, squared, red-brown cedar beams side by side across from wall to wall under a wide sky; far below lies a small walled town of flat-roofed houses. Exactly six men. Wide view.")
P('C11a', "Night on the building site: {SOLOMON}, alone among stacked cedar beams, has fallen on his knees and listens, his face lifted into a soft, pale golden light that falls on him from outside the picture. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('C12a', "Portrait of the face of {SOLOMON}, listening, awed and grave, soft golden light from above on his forehead. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. {FORMLESS}. {NOHALO}. Dark night behind him.")
P('C12b', "Close view of two hands holding a plain, closed leather scroll with great care against a dark-blue mantle, soft golden light on them. {HANDS}: exactly two hands. {NOWRITE}.", 'I')
P('C13a', "Night: one calm, wide, soft golden light lies from above on {TEMPLE}, still with wooden scaffolds at its side, and on the sleeping flat-roofed town below it. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('C13b', "{ISR}, a whole family of six with an old grandmother and a small child, stand at night on their flat roof and look up together to a soft light outside the picture, comforted. {NOHALO}. Medium view.", 'I')
P('C18a', "{MAINHALL}. {NOPEOPLE}. Seen from one end down its whole length. Wide view.")
P('C18b', "Close view: the hands of a woodcarver with a small bronze chisel finish an open flower with many petals among round gourds in a panel of red-brown cedar wood; fine curled shavings lie on his wrist. {HANDS}: exactly two hands.")
P('C21a', "Two goldsmiths with grey beards and leather aprons press a thin, shining sheet of gold with soft cloths onto a carved cedar wall, so that flowers and palm trees come out in it. {TWO}: two men. Warm light. Medium view.")
P('C21b', "{GOLDHALL}. {NOPEOPLE}. At its far end, across a high, closed double door of gold, hang several straight, fine golden chains. Seen down its whole length. Wide view.")
P('C23a', "Inside a tall wooden workshop with walls of rough planks two woodcarvers stand on ladders and carve one gigantic statue of bare, warm yellow-brown olive wood with a clearly visible wood grain: a grown, solemn, long-robed winged figure with a smooth, grave, beardless adult face and short, straight hair, three times as tall as a man, its two wings spread; not marble, not white, not a child. Wood shavings cover the floor. {TWO}: two living men. No gold. Indoors, no sky, no landscape. Wide view.")
P('C27a', "{INNER}. In it stand {CHERUBS2}. {NOPEOPLE}. Seen straight from the front, quite symmetrical. Wide view.")
P('C27b', "Close view from below: exactly in the middle the tips of two huge, golden, feathered wings, one from the left and one from the right, just touch each other. {NOPEOPLE}. No faces in the picture. Indoors: the wall of gold fills the whole background from edge to edge; no sky, no hills, no landscape, no opening.")
P('C28a', "Close view of the grave, calm, adult face of one gigantic golden statue of a winged figure with a smooth, beardless face, short, straight hair and closed lips, looking straight ahead, seen from below in dim golden light; one great golden wing beside it. A statue of gold, not a living person, no crown. {NOPEOPLE}. Not a child. Indoors: the wall of gold fills the whole background from edge to edge; no sky, no hills, no landscape, no opening.")
P('C29a', "Close view of a wall of gold in low relief: one tall palm tree in the middle, open flowers in rows above and below it, and on each side of the palm one upright, long-robed, grown winged figure in profile. {NOPEOPLE}. {NOWRITE}. Slanting light.")
P('C30a', "{SOLOMON}, barefoot, stands alone and small in the middle of {GOLDHALL}, and looks down at the floor of gold, in which the light is softly mirrored. {ONE}. {NOHALO}. Wide view from slightly above.", 'I')
P('C38a', "Autumn morning: {TEMPLE}, finished, stands in full sunlight on its rock platform, the scaffolds are gone, white doves fly over its flat roof. {NOPEOPLE}. Seen from the front left corner. Wide view.")
P('C38b', "{WORKM}, old and young, together with some {TYRM}, stand with hanging arms and dusty faces and look up, silent and proud, at something high outside the picture on the right. Exactly seven men. Morning light on their faces. Medium view.", 'I')
P('C38c', "Seen from a hill across a deep valley at sunset: {TEMPLE}, shines pale gold on the hilltop above {CITY}. {NOPEOPLE}. Very wide view.")

NOTES = [
 "Text: 1 Kings 4:1 (first clause), 7, 20-21, 25, 29-30, 32-34; 5:1-13, 15, 17-18; 6:1 (two clauses), 2, 7, 9, 11-13, 18, 21, 23, 27-30, 38 (from 'the temple was finished'), one beat per verse, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips). 2 Chronicles 2-3 tells the same.",
 "Snapshot slips avoided: 6:1 is garbled in the local copy ('the second month of the he began') and 6:38 prints 'eigth month': only the sound clauses are spoken.",
 "LEFT OUT: the lists of officials and governors (4:2-6, 8-19), the daily provisions and stables (4:22-24, 26-28), 4:31, 5:14, 16, the measurements and side rooms (6:3-6, 8, 10, 14-17, 19-20, 22, 24-26, 31-37). The forced labor of 5:13 is spoken as written.",
 "Speakers: N narrator; S Solomon (s05e06a); H Hiram; G the LORD.",
 "Still ids: A = chapter 4, B = 5, C = 6, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-HIRAM (looks are I) and REF-TEMPLE, painted after the measurements of 6:2-8 (60 x 20 x 30 cubits, portico as wide as the house, narrow high windows, three storeys of side chambers); the stone colour and flat roof are I. The bronze pillars come in 7:15-22 and are not shown.",
 "5:1: David and Hiram as friends are a memory (2 Samuel 5:11); Hiram's age is not given. The date in 6:1 is spoken as written; the dating of the Exodus is not discussed. The site is Mount Moriah (2 Chronicles 3:1).",
 "The cherubim are shown as solemn winged human figures (I); the text gives only size, wings, wood and gold (2 Chronicles 3:13: they stood on their feet).",
 "God is voice and formless light only.",
]
finish(ID, "A House for the Name", "1 Kings 4-6 (selected verses)", C, B, VO, NOTES, ["Every spoken word is Scripture: verses from 1 Kings 4–6.", "The imagery is artistic interpretation."], a['style'], takes=2)
