#!/usr/bin/env python3
"""Builds episodes/s04e01c/episode.json (Joshua 11-13, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e01c'; n = L('s03e05e'); k5 = L('s05e01b'); cast = json.load(open('episodes/s03e05g/cast.json'))
C = {'JOSHUA_70': cast['JOSHUA_70'], 'JOSHUA_OLD': {"name": "Joshua son of Nun in his old age", "ref": "refs/REF-JOSHUA-OLD.jpg", "voice": "am_fenrir -1",
 "desc": "Joshua son of Nun in his old age, a broad-shouldered Israelite man who looks about eighty-five, slightly bent but still dignified, with weathered olive-brown skin, a square, earnest face with a short straight nose, many deep wrinkles, hollow cheeks and steady dark eyes under bushy white brows, short, thin, curly snow-white hair and a short, neat, snow-white beard, wearing an ankle-length long-sleeved tunic of undyed cream wool with a wide dark-brown leather belt, a rust-red wool cloak fastened on his left shoulder and leather sandals, and leaning on a plain, straight wooden staff; no weapon, no helmet and no armour"}}
B = {k: n['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'HEBREWS', 'LEADERS', 'MEN', 'ISW'] if k in n['blocks']}
B['RULERS'] = k5['blocks']['RULERS']; B['PTOWN'] = k5['blocks']['PTOWN']
B['ANAK'] = L('s03e05c')['blocks']['ANAK']
B.update({
 "JABIN": "Jabin, king of Hazor, a heavy, proud Canaanite man of about fifty-five with olive skin, a hooked nose, a long, square-cut, black-and-grey beard and black hair to his shoulders under a plain, broad gold head band, in an ankle-length wrapped robe of deep crimson wool with a thick fringed hem",
 "CKINGS": "Canaanite kings, mature bearded men with olive skin, each with a plain, narrow gold band round his head and an ankle-length wrapped robe with a fringed hem, each robe in another colour: ochre, dark green, dark blue and brown",
 "CARMY": "Canaanite warriors, bearded men with olive skin in knee-length tunics of dull red, brown and white wool with plain round bronze caps, bronze-headed spears and small round hide shields; no plumes, no crests",
 "CHARS": "light, open, two-wheeled wooden chariots with thin six-spoked wheels, each drawn by two brown horses",
 "HAZOR": "the great city of Hazor on a huge, broad, flat-topped earth mound: a long, high, sloping wall of tan mud brick on a foundation of dark stones and behind it crowded flat roofs; no domes, no arches, no spires",
 "MEROM": "a green upland valley with a small, clear lake and reeds between steep, wooded hills",
 "TOWN": "a small walled Canaanite town of tan mud brick and rough stone with low flat roofs and one plain, square gateway; no domes, no arches, no spires",
 "HILLBG": "Behind there are only bare, pale hills and open sky, out of focus: no walls, no buildings",
 "JCAMP": "a camp of low tents of plain cream, brown and grey wool cloth on green grass between bare hills; no walls, no buildings",
 "TENTIN": "inside a low, wide tent of dark-brown wool cloth held by plain wooden poles, a woven mat on the ground, daylight through the open side",
 "GRAVE": "Every face is grave, the lips closed; nobody smiles",
 "NOBLOOD": "No blood, no wounds and no dead bodies",
 "AIR": "Seen from the air like a map of the land, but painted as a real landscape",
})
VO = {"G": "bm_george -2"}
def part(ch, x, y, skip=()): beats([('JOS', ch, x, y)], {('JOS', ch, v): 'G' for v in range(x, y + 1)}, skip={('JOS', ch, v) for v in skip})
part(11, 1, 23, skip=(12, 14)); part(12, 1, 24, skip=(3, 5)); part(13, 1, 33, skip=(9, 10, 11, 12, 14, 17, 18, 19, 20, 21, 22, 26, 27))
def cut(i, keep):      # only the first words of a verse
    b = next(b for b in author._beats if b['id'] == i); assert len(b['segs']) == 1 and b['segs'][0]['text'].startswith(keep), i; b['segs'][0]['text'] = keep
cut('bjos12_02', "Sihon king of the Amorites, who lived in Heshbon.")
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-JOSHUA-OLD', "Character reference sheet of {JOSHUA_OLD}, about twenty-five years after the attached portrait: his hair and beard are now completely snow-white and thin, his cheeks are hollow, his forehead and the skin round his eyes and mouth are full of deep wrinkles and his shoulders are a little bent. On the left the whole figure from the hair of his head down to his sandals stands completely inside the picture, on the right a head-and-shoulders portrait of the same man. {SHEETBG}.", refs=['JOSHUA_70'])
# ===== 11:1-9 the waters of Merom
P('A01a', "{JABIN}, sits on a heavy wooden chair in a dim hall with plain mud-brick walls and sends off a young messenger in a short brown tunic, pointing to the doorway with a stretched-out arm. {TWO}. {NOWRITE}. Medium view.")
P('A01b', "A rider in a short brown tunic gallops on a brown horse along a hill road away from {HAZOR}, which lies behind him in the early morning light. {ONE}. Seen from the side. Wide view.", 'I')
P('A02a', "{AIR}: far in the north one white snow mountain, below it steep wooded hills, and in the middle of green country one small, harp-shaped blue lake; on the left, far off, the straight line of the sea. {EMPTY}. {NOWRITE}. Clear morning light. Very wide view.")
P('A03a', "Six {CKINGS}, stand close round a low table in a tent and bend over it with hard, resolute faces; {JABIN}, in the middle, lays his fist on the table. Nothing lies on the table. Medium view.", 'I')
P('A04a', "From three sides endless columns of {CARMY}, pour over green hills down into one wide valley, countless as sand, in dusty golden light. Seen from high above. Very wide view.")
P('A04b', "A long line of {CHARS}, rolls side by side toward us over a grassy plain, in each chariot one driver in a plain tunic and one bearded warrior with a round bronze cap. Low view, medium-wide.")
P('A05a', "Evening over {MEROM}: on both shores the countless tents and cooking fires of an immense army, rows of horses tied beside standing chariots. Seen from a wooded hill. Very wide view.")
P('A06a', "Night in {JCAMP}: {JOSHUA_70}, kneels alone on the grass before his tent, his face lifted, listening; soft, pale golden light falls on him from the sky outside the picture. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('A06b', "Close view of {JOSHUA_70}, listening, the fear leaving his furrowed face, his eyes wide open and calm, soft golden light from the side on his cheek. {ONE}. Dark night behind him. {NOHALO}. Head and shoulders.")
P('A06c', "Close view of a war horse's head, a strong brown stallion with a plain leather bridle, nostrils wide, ears laid back, in the blue light before dawn. One single horse. {NOPEOPLE}. {NOWRITE}.", 'I')
P('A07a', "Dawn mist in a dark wood on a steep slope: {JOSHUA_70}, in front, his arm stretched out to the right, leads a crowd of {ISW}, who run down between the trees. {NOHALO}. {NOBLOOD}. Medium-wide view.")
P('A07b', "Seen from a hill: at daybreak a wide line of {ISW}, storms out of the forest edge down onto the sleeping tents beside {MEROM}, where men start up in confusion and horses rear. {NOBLOOD}. Wide view.")
P('A08a', "{CARMY}, seen from behind, flee in panic through a rocky green valley, throwing down their shields; all run away from us. {NOBLOOD}. Medium-wide view.")
P('A08b', "Tiny figures of fleeing men stream along a white coast road toward a far, walled harbour town of tan stone on a headland beside a deep-blue sea. Seen from the hills above. {NOBLOOD}. Very wide view.", 'I')
P('A08c', "The battlefield at evening, empty and silent: broken spears, small round hide shields and a fallen bronze cap lie in trampled grass, crows fly far off in a red sky. {NOPEOPLE}. {NOBLOOD}. Low, wide view.", 'I')
P('A09a', "A great heap of wooden chariots burns with high orange flames beside the dark water of a small lake at dusk; {JOSHUA_70}, seen from behind, stands before the fire and watches. {ONE}. {NOHALO}. Wide view.")
P('A09b', "Very close view: a thin wooden chariot wheel with six spokes lies in a fire, its rim already glowing and charred, sparks rise into the dark. {NOPEOPLE}. {NOWRITE}.")
# ===== 11:10-15 Hazor
P('A10a', "{ISW}, seen from behind, a great army, march toward {HAZOR}, which stands high and dark against a stormy sky before them. All backs to us. Very wide view.")
P('A10b', "In a dim hall with plain mud-brick walls a heavy wooden royal chair lies overturned on the floor, and beside it a crimson robe with a fringed hem and one plain gold head band lie in a shaft of daylight. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}. Medium view.", 'I')
P('A11a', "Night: {HAZOR}, burns from end to end; one immense fire stands over the whole mound, and the smoke covers half of the starless sky. Seen from far across the dark plain. {NOPEOPLE}. Very wide view.")
P('A11b', "An empty street between burnt mud-brick houses in grey morning light, ash drifting over a broken clay jar and an open, blackened doorway; nothing lives here any more. {EMPTY}. {NOBLOOD}. Medium view.")
P('A13a', "{AIR}: many small walled towns of tan mud brick, each on its own steep, round earth mound, stand unharmed in a green plain, and far behind them one single mound is black and smokes. {EMPTY}. Very wide view.")
P('A15a', "{JOSHUA_70}, sits alone on a stone at dusk and holds a plain leather scroll, still rolled up, with both hands against his breast, his head bowed in thought. {ONE}. {NOWRITE}. {NOHALO}. {HILLBG}. Medium view.", 'I')
# ===== 11:16-23 the whole land
P('A16a', "{AIR}, from the south: in front a dry yellow steppe, then brown hills with valleys, on the left green foothills that sink to a plain and the blue sea, on the right a deep, hot valley with a pale salt lake. {EMPTY}. {NOWRITE}. Very wide view.")
P('A17a', "A bare, smooth, pale limestone mountain ridge rises alone out of a burning yellow desert. {EMPTY}. Hard midday light. Very wide view.")
P('A17b', "The great white snow mountain Hermon above a green valley with cedars and a clear, rushing stream. {EMPTY}. Cool morning light. Very wide view.")
P('A18a', "Weary {ISW}, with grey in their beards and patched, dusty tunics climb a stony mountain path in cold rain, their shields on their backs. Seen from the side. {GRAVE}. Medium-wide view.", 'I')
P('A19a', "Before the gate of {TOWN}, on a rocky hill, old men in patched, worn robes stand beside Israelite men in clean cream and brown tunics and share water from a clay jar in peace. Exactly five men. {GRAVE}. Medium-wide view.", 'I')
P('A20a', "On the wall of {TOWN}, stands a dense row of {CARMY}, with raised spears and hard, defiant faces, looking down at someone outside the picture. A dark storm sky behind them. Seen from below. Medium view.")
P('A21a', "Three {ANAK}, stand before a stone gateway in the hill country; beside them a normal man of their town reaches only to their chests. {GRAVE}. {FOUR}. Seen from slightly below. Medium view.")
P('A21b', "{JOSHUA_70}, seen from behind, with a line of {ISW}, stands on a ridge at sunrise and looks up toward {TOWN}, on the high hill before them. {NOHALO}. Wide view.")
P('A22a', "One giant, broad man with long black hair and a dark-red robe walks away alone down a road toward a low, white town on a flat green coastal plain beside the sea; the houses and palm trees are far off and small. Seen from behind. {ONE}. Wide view.", 'I')
P('A23a', "{JOSHUA_70}, stands on a high rock and stretches out one open hand over a wide, sunlit land of green valleys and terraced hills, while a crowd of {LEADERS}, stands below him and looks out over it. {NOHALO}. Wide view.")
# ===== 12:1-6 the kings east of the Jordan
P('B01a', "{AIR}: a gigantic, deep, red-brown gorge with a thin silver river cuts through a high, flat, golden plateau, and far in the north stands one white snow mountain. {EMPTY}. Evening light. Very wide view.")
P('B02a', "Sihon, king of the Amorites, a lean, hard-faced man of about forty-five with a pointed black beard, a plain gold head band and a dark-blue robe with a fringed hem, stands on the wall of his city and looks over a golden plateau. {ONE}. Memory of an earlier day, in warm, hazy light. Medium view.")
P('B04a', "Og, king of Bashan, a giant of a man with a massive chest, a wild, grey-black beard, a plain gold head band and a brown robe with a fur collar, sits on a huge stone seat; a normal servant who stands beside him is no taller than the seated king. {TWO}. A dark hall of black basalt blocks. {NOWRITE}. Medium-wide view.")
P('B06a', "On a green plateau with oak trees families of {HEBREWS}, with cattle and flocks of sheep come over a hill and look with joy at their new land. Late afternoon light. Wide view.")
# ===== 12:7-24 the thirty-one kings
P('B07a', "{AIR}: a long, narrow land between a blue sea on the left and a deep river valley on the right, with a white snow mountain at its far end; the shadows of clouds lie over green and brown hills. {EMPTY}. {NOWRITE}. Very wide view.")
P('B08a', "Rows of old stone terraces with olive trees and vines on steep hills, one behind the other to the horizon, in low, golden light. {EMPTY}. Very wide view.")
P('B09a', "A great heap of fallen mud-brick walls among date palms in a hot, flat valley, bare mountains behind it: the ruin of Jericho. {EMPTY}. White noon light. Wide view.")
P('B09b', "A burnt, black, abandoned hill of rubble on a stony ridge, thistles growing between the stones. {EMPTY}. Grey light. Wide view.")
P('B10a', "{TOWN}, stands on one long, narrow mountain ridge between two deep valleys, bare, pale hills round it: the old Jerusalem of the Jebusites. No temple, no towers. {EMPTY}. Early morning. Wide view.")
P('B11a', "A mighty fortress town on a steep mound: {TOWN}, with a double wall and a long ramp up to its gate, in green foothills. {EMPTY}. Hard afternoon light. Wide view.")
P('B12a', "Very close view: one plain gold head band lies in the dust beside a broken spear shaft, a small lizard on the ground beside it. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}.", 'I')
P('B14a', "At the edge of a yellow desert {TOWN}, lies half buried in drifting sand, its gate standing open and empty. {EMPTY}. Hazy evening light. Wide view.")
P('B15a', "A steep, bushy limestone hill with dark cave mouths above a green valley with a dry stream bed. {EMPTY}. Late light. Wide view.")
P('B16a', "Six empty royal chairs of dark, heavy wood stand in one row on a bare, windy hilltop at dusk, on the seat of each lies one plain gold head band. Six chairs, no more. {NOPEOPLE}. {NOWRITE}. Medium-wide view.", 'I')
P('B18a', "Clear springs rise among reeds and willows at the foot of a green mound with the grey remains of walls on it; a white heron stands in the water. {NOPEOPLE}. Morning light. Wide view.", 'I')
P('B19a', "The burnt mound of Hazor by day: a long, black, broken wall on a huge, broad earth mound in a green valley, grass already growing on the ash, a flock of crows above it. {EMPTY}. Wide view.")
P('B21a', "{TOWN}, stands on a steep mound at the edge of a vast, flat, green plain with one winding stream; far behind it a single round mountain. {EMPTY}. Dramatic clouds and sunlight. Very wide view.")
P('B22a', "A long, dark-green, wooded mountain ridge falls steeply into a deep-blue sea with white foam at its foot: Mount Carmel. {EMPTY}. Very wide view.")
P('B23a', "{TOWN}, stands on a low, rocky headland right above the sea, waves break on the rocks below its wall, and small wooden fishing boats lie on the sand of the bay. {EMPTY}. Evening light. Wide view.")
P('B24a', "A great, loose heap of plain gold head bands, dull and dusty, and a few bronze spear heads lie on one rough brown wool cloth on the ground, in low evening light. The heap fills the picture from edge to edge. {NOPEOPLE}. {NOWRITE}. Close view.", 'I')
P('B24b', "{JOSHUA_70}, alone on a hill at sunset, his hand on the hilt of his sheathed sword, looks back over the darkening land, tired and grave. {ONE}. {NOHALO}. Medium-wide view.", 'I')
# ===== 13:1-7 the land that remains
P('C01a', "{JOSHUA_OLD}, comes slowly out of his tent into the morning light, bent, one hand on his staff, the other on the tent pole. {ONE}. {NOHALO}. {HILLBG}. Medium view.")
P('C01b', "Close view of the old, wrinkled, spotted hands of {JOSHUA_OLD}, folded over the top of his plain, straight wooden staff. {HANDS}: exactly two hands.")
P('C01c', "Close view of {JOSHUA_OLD}, who looks up, listening, his white brows raised; soft, pale golden light falls on his wrinkled face from outside the picture. {ONE}. {FORMLESS}. {NOHALO}. {HILLBG}. Head and shoulders.")
P('C02a', "{AIR}: a flat, green and yellow coastal plain with a long, straight, sandy beach and a blue sea, on it several walled towns far apart from each other. {EMPTY}. Very wide view.")
P('C03a', "{RULERS}, stand on the flat roof of a house and look inland toward far blue hills. Exactly five men. {GRAVE}. {PTOWN}, below them. Medium-wide view.")
P('C04a', "A rich harbour town of tan stone on a small rocky island close to the shore, broad wooden cargo ships with one square sail before it, in golden evening light. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('C05a', "High mountains with ancient, dark, broad cedars in the snow, deep valleys full of mist below them: Lebanon. {EMPTY}. Very wide view.")
P('C06a', "{JOSHUA_OLD}, stands alone and small on a mountain ridge, leaning on his staff, and looks north to endless, unconquered blue mountains under a wide sky with golden light breaking through the clouds. Seen from behind. {ONE}. {FORMLESS}. {NOHALO}. Very wide view.")
P('C06b', "Close view: an old hand reaches into a plain clay jar to draw a lot; a few small, flat, blank pebbles lie on the woven mat beside it. {HANDS}: exactly one hand. {NOWRITE}.", 'I')
P('C07a', "In {TENTIN}: {JOSHUA_OLD}, sits on a low stool and speaks with one open hand to nine {LEADERS}, who sit on the ground in a half circle before him. {NOHALO}. {GRAVE}. Medium-wide view.")
# ===== 13:8-33 the land beyond the Jordan
P('C08a', "{AIR}: a green river winds through a deep valley; to the right of it rises a high, wide tableland with woods and golden grain. {EMPTY}. {NOWRITE}. Morning light. Very wide view.")
P('C13a', "At a village well a woman in a dull-red Israelite dress with a plain linen head scarf and a foreign woman in a striped black and ochre dress draw water side by side, not looking at each other. {TWO}: two women. Black basalt hills behind them. Medium view.", 'I')
P('C15a', "Reuben: a shepherd of about thirty in a brown wool tunic leads a very large flock of sheep over a high, golden, treeless plateau; far below on the left gleams a pale salt lake. {ONE}. Wide view.")
P('C16a', "The rim of a deep red gorge with a small stone town right on its edge, and a thin river far below. {EMPTY}. Evening light. Very wide view.")
P('C23a', "A broad, green-brown river with willows and tamarisks on both banks, and on this side a boundary stone, one plain, upright, uncarved stone, on the grass. {EMPTY}. {NOWRITE}. Wide view.")
P('C24a', "Gad: men and women of the {HEBREWS}, build a sheepfold of field stones and a flat-roofed stone house on a green hill with oak trees. Exactly five people. Medium-wide view.")
P('C25a', "Rolling green hills with oak woods, streams and small stone villages with flat roofs, blue smoke from the hearths, in the evening light: Gilead. {NOPEOPLE}. Very wide view.")
P('C29a', "A strong, bearded clan leader of about fifty in an olive-green robe stands with his grown sons, exactly four men in all, in high grass among great oaks and looks over the plain. Medium view.")
P('C30a', "{AIR}: a wide, dark volcanic tableland with green pastures and many small walled towns of black basalt stone scattered over it to the horizon. {EMPTY}. Very wide view.")
P('C31a', "Big, dark-red cattle graze in deep grass before the open, abandoned gate of an old royal city of black basalt blocks. {NOPEOPLE}. {NOWRITE}. Warm light. Wide view.")
P('C32a', "Memory of an earlier day, in soft, hazy light: seen from behind, an old man with long white hair and a charcoal-grey mantle with one crimson stripe stands on a river plain and points across the land with his staff, and before him stand many {LEADERS}, who listen. Wide view.")
P('C33a', "{EMPTY}. An open hillside at night under a clear sky full of stars; on the grass in front lies one shepherd's staff and beside it one small bundle, all that someone owns. Wide view.", 'I')
P('C33b', "Seen from the side: a Levite family, a father in a plain cream wool tunic with a broad dark-grey woven belt, a mother in a brown dress and a small daughter, stand with empty hands on a hill at sunrise, their faces lifted to the light, content and quiet. {THREE}. {FORMLESS}. {NOHALO}. Medium view.")
notes = ["Text: Joshua 11:1-11, 13, 15-23; 12:1-2 (first sentence), 4, 6-24; 13:1-8, 13, 15-16, 23-25, 28-33, one beat per verse, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 11:12 and 11:14 (they repeat 11:10-11 for the other cities: their people were killed, the plunder and livestock kept), 12:2 from 'He ruled' and 12:3, 12:5 (the borders of Sihon and Og), 13:9-12 (the same borders again), 13:14 (nearly the same words as 13:33; it names the offerings by fire as Levi's inheritance), 13:17-22 (towns of Reuben, the deaths of the chiefs of Midian and of Balaam), 13:26-27 (towns of Gad).",
 "Speakers: N narrator, G the LORD.",
 "Still ids: A = chapter 11, B = 12, C = 13, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheet: REF-JOSHUA-OLD (13:1 'old and well along in years'; derived from REF-JOSHUA-SEVENTY). How old Joshua was is not said; 24:29 gives 110 at his death.",
 "The destruction of the cities (11:10-11, 11:20-22) is spoken as written and neither softened nor explained; it is pictured only by its silence: an overturned chair, a burning city seen from afar, an empty street. No killing, no bodies. The hamstringing of the horses is spoken only.",
 "Places are painted as landscapes without names. Their sites are disputed for several towns (Ai, Madon, Lasharon, Goiim); no picture claims a site. The four robes, the harp-shaped lake and the maps from the air are I. 11:19: the Hivites of Gibeon and Israelites in peace (I). 12:24: the heap of head bands is not a count of thirty-one.",
 "God is voice and formless light only.",
 "Shots are laid with autoshots.py (paintings mode: no view over 6 seconds)."]
style = n['style'].replace('The time of Moses in the desert', 'The land of Canaan in the time of Joshua'); assert 'Canaan' in style
finish(ID, "The Whole Land", "Joshua 11-13 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from Joshua 11–13.", "The imagery is artistic interpretation."], style, takes=2)
