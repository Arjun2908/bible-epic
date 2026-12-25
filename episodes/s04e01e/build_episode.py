#!/usr/bin/env python3
"""Builds episodes/s04e01e/episode.json (Joshua 18-21, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e01e'; c = L('s04e01c'); H = L('s03e05d')['characters']['ELEAZAR_H']
hd = H['desc']; a, z = hd.index(', a sturdy'), hd.index(', now in the holy garments')
C = {'JOSHUA_OLD': c['characters']['JOSHUA_OLD'], 'ELEAZAR_H': H, 'ELEAZAR_OLD': {"name": "Eleazar the high priest in his old age", "ref": "refs/REF-ELEAZAR-OLD.jpg", "voice": "",
 "desc": hd[:a] + ", now an old man of about seventy, sturdy and calm, with warm olive-brown, wrinkled skin, a square, open face with a rounded nose, grey brows and steady dark brown eyes, short, straight grey hair and a full, evenly trimmed, round, grey-white beard" + hd[z:].replace(', now in the holy', ', in the holy')}}
B = {k: c['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'HEBREWS', 'LEADERS', 'MEN', 'TOWN', 'AIR', 'GRAVE', 'NOBLOOD', 'HILLBG', 'JCAMP']}
B.update({
 "SHILOHT": "the Tent of Meeting at Shiloh: one long, low, box-shaped, flat-roofed tent wholly covered with plain brown leather hides, its narrow front closed by one tall curtain of broad, plain bands of blue, purple and scarlet without any figures, standing in a wide court of bare earth fenced by one straight wall of plain white linen hangings",
 "TENTBG": "Behind there is only one tall, closed curtain woven in broad, plain bands of blue, purple and scarlet without any figures, and beside it plain white linen hangings",
 "LINENBG": "Behind there is only one straight wall of plain white linen hangings on slender wooden posts under a clear sky",
 "LOTJAR": "a plain, wide-mouthed clay jar with a few small, rough, uneven grey river pebbles in it",
 "SURV": "surveyors, bearded Israelite men between thirty and fifty with warm olive-brown skin, in knee-length tunics of cream, brown and grey wool with leather satchels, water skins and plain walking staffs",
 "LEVMEN": "Levites, bearded Israelite men of different ages with warm olive-brown skin, each in a plain, ankle-length cream wool tunic with a broad, dark-grey woven belt",
 "ELDERS": "white-bearded town elders in long robes of plain brown, grey and ochre wool",
 "RUNNER": "a frightened young Israelite man of about twenty-five with a short dark beard and curly hair, in a dusty, knee-length, ochre-brown tunic, without any weapon, his hands empty",
 "AVENGER": "a grim, broad man of about forty with a thick black beard in a knee-length dark-red tunic, a plain wooden spear in his hand",
 "GATEW": "the plain, square, stone gateway of a small walled town, with two flat stone benches; no arch, no tower",
})
VO = {"G": "bm_george -2", "JO": "am_fenrir -1", "LV": "bm_daniel"}
def part(ch, x, y, sp={}, skip=()): beats([('JOS', ch, x, y)], {('JOS', ch, v): w for v, w in sp.items()}, skip={('JOS', ch, v) for v in skip})
part(18, 1, 11, {3: 'JO', 4: 'JO', 5: 'JO', 6: 'JO', 7: 'JO', 8: 'JO'}); part(18, 20, 20)
part(19, 1, 1); part(19, 9, 10); part(19, 16, 17); part(19, 22, 24); part(19, 26, 26); part(19, 31, 33); part(19, 39, 40); part(19, 47, 51)
part(20, 1, 9, {v: 'G' for v in range(2, 7)}); part(21, 1, 3, {2: 'LV'}); part(21, 41, 45)
def cut(i, keep):      # only one sentence of a verse
    b = next(b for b in author._beats if b['id'] == i); assert len(b['segs']) == 1 and keep in b['segs'][0]['text'], i; b['segs'][0]['text'] = keep
cut('bjos19_26', "On the west the border touched Carmel and Shihor-libnath,"); author._beats[[b['id'] for b in author._beats].index('bjos19_26')]['segs'][0]['text'] = "On the west the border touched Carmel"
cut('bjos19_22', "The border reached Tabor, Shahazumah, and Beth-shemesh, and ended at the Jordan.")
print(sum(len(s['text'].split()) for b in author._beats for s in b['segs']), 'words,', len(author._beats), 'beats')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-ELEAZAR-OLD', "Character reference sheet of {ELEAZAR_OLD}, about thirty years after the attached portrait: his hair and beard are now grey-white, his forehead and the skin round his eyes are full of wrinkles; the garments are exactly the same. On the left the whole figure from the turban down to the bare feet stands completely inside the picture, on the right a head-and-shoulders portrait of the same man. {SHEETBG}.", refs=['ELEAZAR_H'])

# ===== A: 18:1-10 Shiloh, the survey
P('A01a', "On a green, round hilltop between terraced hills stands {SHILOHT}, seen from its narrow front end, so that the banded curtain faces us and the long brown roof runs away from us; it is new and quiet in the first sunlight; on the slopes round it lie hundreds of low tents of cream, brown and grey wool cloth. Seen from a neighbouring hill. Very wide view.")
P('A01b', "Israelite men of the {HEBREWS}, pull with all their strength on ropes and raise a tall wooden post for the white linen fence of a court, while others drive wooden pegs into the ground. {LINENBG}. Exactly six men. Medium-wide view.")
P('A02a', "Seven {LEADERS}, stand side by side in one row before the white linen wall of the court and wait with empty, uncertain faces: three on the left, one in the middle, three on the right. Exactly seven men. {LINENBG}. Medium-wide view.")
P('A03a', "{JOSHUA_OLD}, standing on a low rock, rebukes a crowd of {HEBREWS}, who look up at him, one arm stretched out toward the wide land. {NOHALO}. {HILLBG}. Medium-wide view.")
P('A03b', "Portrait of the face of {JOSHUA_OLD}, speaking urgently, his white brows drawn together. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. {HILLBG}. {NOHALO}.")
P('A03c', "{AIR}: wide, sunlit, green and golden hills and valleys, quite empty, waiting, with one winding road running into them. {EMPTY}. Very wide view.", 'I')
P('A04a', "Three {SURV}, step forward out of a crowd of {HEBREWS}, and look at someone outside the picture on the right, ready to go. {GRAVE}. Medium view.")
P('A05a', "{AIR}, from the west: in the south dry, brown, stony hills, in the north higher, green, wooded hills, and between them a broad belt of land in bright sunlight, while the south and the north lie in the shadow of clouds. {EMPTY}. {NOWRITE}. Very wide view.")
P('A06a', "In the court before {SHILOHT}: {JOSHUA_OLD}, lays one hand on the rim of {LOTJAR}, that stands on a low flat stone, and speaks to a half circle of {LEADERS}. {NOHALO}. Medium-wide view.")
P('A07a', "Seen from behind: {LEVMEN}, exactly five, stand in one row before the closed, banded curtain of the great tent, their heads bowed. {TENTBG}. Medium view.")
P('A07b', "Beyond a broad, green-brown river families of the {HEBREWS}, with flocks of sheep and brown cattle settle on a high, green tableland: stone sheepfolds, a few flat-roofed houses. Wide view across the river.")
P('A08a', "Early morning: a long file of {SURV}, leaves the camp of tents and goes down a green hill away from us into the wide land; {JOSHUA_OLD}, seen from behind in the foreground, lifts his hand after them. {NOHALO}. Wide view.")
P('A09a', "Two {SURV}, stretch a long, knotted measuring cord between them over a stony field below {TOWN}; a third man stands between them and watches it. {THREE}: three men. Medium-wide view.", 'I')
P('A09b', "Three small {SURV}, walk along the crest of a mountain ridge against an immense sky, one behind the other; far below them lies a blue lake among hills. {THREE}: three men. Seen from the side. Very wide view.")
P('A09c', "One of the {SURV}, a man of about forty, sits on a rock above a valley, a sheet of pale leather on his knees, a reed pen in his hand, and looks up attentively at the land before him; the leather is turned away from us, we see only its blank back. {ONE}. {NOWRITE}. Medium view.")
P('A09d', "Dusty and sunburnt, three {SURV}, stand before {JOSHUA_OLD}, on the right; the foremost holds out to him with both hands one large, rolled-up leather scroll tied with a cord. {FOUR}: four men. {NOWRITE}. {NOHALO}. {LINENBG}. Medium view.")
P('A10a', "Close view: the old, wrinkled hand of a man in a cream wool sleeve draws one small, rough, uneven grey river pebble out of {LOTJAR}. {HANDS}: exactly one hand. {NOWRITE}. Dark background, warm light.")
P('A10b', "Before {SHILOHT}: {JOSHUA_OLD}, on the left, and {ELEAZAR_OLD}, on the right, stand on both sides of a low flat stone with {LOTJAR}, and a large crowd of {LEADERS}, stands in a half circle and watches in silence. {NOHALO}. Wide view.")

# ===== B: 18:11-19:48 the seven lots
P('B11a', "Portrait of a lean, keen-eyed Israelite clan leader of about forty-five with a short, pointed dark beard, in a rust-brown robe, who holds one small, rough, uneven grey river pebble up between his fingers, moved and proud. {ONE}. {LINENBG}. {NOWRITE}. Head and shoulders.", 'I')
P('B11b', "{AIR}: a narrow strip of rugged, pale limestone hills with small walled towns on their tops, falling away steeply on the right into a hot, deep, yellow valley with one green oasis of palm trees. {EMPTY}. {NOWRITE}. Very wide view.")
P('B20a', "A broad river with thick green tamarisks and willows winds in great loops through a pale, bare, chalky valley floor. {EMPTY}. Morning light. Seen from above. Very wide view.")
P('C01a', "Close view: a hand in a dark-blue wool sleeve lays one small, rough, uneven grey river pebble into the open palm of another man in an olive-green sleeve. {HANDS}: exactly two hands. {NOWRITE}. {LINENBG}.", 'I')
P('C01b', "A lonely well with a ring of rough stones under a great tamarisk tree in a wide, dry, golden steppe with black goats; far behind it {TOWN}, small. {NOPEOPLE}. Wide view.")
P('C09a', "Two families of the {HEBREWS}, meet at a boundary heap of field stones between two fields of barley; the one with much cattle opens its hand and invites the other, which has only a few goats, to come in. Medium-wide view.")
P('C10a', "{AIR}: gentle green hills with oak woods, and between them a small, bright valley with olive groves and one little stone village on a slope. {EMPTY}. {NOWRITE}. Soft morning light. Very wide view.")
P('C16a', "A father and a mother of the {HEBREWS}, with three children and a loaded donkey, stand on a green hill and look down, overjoyed, on a small stone village in the valley below them. Exactly five people. Seen half from behind. Wide view.", 'I')
P('C17a', "A strong, broad-shouldered Israelite clan leader of about fifty with a full, greying beard, in an ochre robe, kneels down on a field, lets dark, rich earth run through his fingers and smiles quietly. {ONE}. A wide green plain behind him. Medium view.", 'I')
P('C22a', "One single, round, dome-shaped green mountain stands quite alone above a wide, flat plain of ripe, golden grain. {EMPTY}. Late light. Very wide view.")
P('C23a', "Harvest: men and women of the {HEBREWS}, cut ripe wheat with small, curved flint sickles and bind sheaves on a wide, golden plain. Medium-wide view.", 'I')
P('C24a', "Seen from the side: a row of {LEADERS}, watches intently as {ELEAZAR_OLD}, reaches down with one hand into {LOTJAR}. {TENTBG}. {NOHALO}. Medium view.")
P('C26a', "A long, dark-green, wooded mountain ridge falls steeply into a deep-blue sea, with white surf at its foot. {EMPTY}. Seen from the beach. Very wide view.")
P('C31a', "An old olive press: a heavy round stone rolls in a stone basin full of dark olives, pushed on its wooden beam by two men of the {HEBREWS}, golden oil runs into a clay jar; behind them old olive trees and far off the blue sea. {TWO}: two men. Medium-wide view.", 'I')
P('C32a', "Portrait of a tall, slim Israelite clan leader of about fifty with a long, dark, narrow beard, in a dark-blue robe, who holds one small, rough, uneven grey river pebble against his breast in his closed fist, moved, with a quiet, grateful face, his lips closed, looking to the right. {ONE}. {LINENBG}. {NOWRITE}. {NOHALO}. Head and shoulders.", 'I')
P('C33a', "One immense, ancient oak tree with a gnarled trunk stands alone on a green pass between hills; far below on the right a harp-shaped blue lake and a river that runs out of it. {EMPTY}. Very wide view.")
P('C39a', "A man and two half-grown sons of the {HEBREWS}, haul a net full of silver fish over the pebbles of a lake shore in early light; one small, plain wooden boat lies beside them. {THREE}. Steep green hills across the blue water. Medium-wide view.", 'I')
P('C40a', "{LOTJAR}, nearly empty, seen from above: on its dark bottom lies one single, last, uneven grey river pebble. {NOPEOPLE}. {NOWRITE}. Very close view.", 'I')
P('C40b', "{AIR}: low, green foothills with vineyards that sink to a flat coast; at the edge of the blue sea on a rocky headland one small, walled harbour town. {EMPTY}. {NOWRITE}. Very wide view.")
P('C47a', "Families of the {HEBREWS}, with bundles, donkeys and frightened children leave a village in the foothills behind them and come toward us along a road under a dark sky; far behind them small, dark groups of armed men stand on the hills. {GRAVE}. Wide view.", 'I')
P('C47b', "Seen from behind: a long column of Israelite fighting men in brown and grey tunics with spears and round hide shields marches north through a green valley toward one great, snow-white mountain far ahead. Wide view.")
P('C47c', "At the foot of a snow-capped mountain a clear, cold, rushing spring breaks out between ferns and old trees below {TOWN}; blue smoke rises from a few hearths. {NOPEOPLE}. {NOBLOOD}. Wide view.")
P('C48a', "An old grandfather of the {HEBREWS}, sits on a stone before a new house and tells a story to four children, who sit at his feet; a spring glitters behind them. Exactly five people. Evening light. Medium view.", 'I')

# ===== D: 19:49-51 Joshua's own inheritance
P('D49a', "A crowd of {LEADERS}, stands before {JOSHUA_OLD}, who sits on a low stone, last of all; the foremost of them bows and points with an open hand to the hills on the right. {NOHALO}. {HILLBG}. Medium-wide view.")
P('D50a', "{JOSHUA_OLD}, quite alone, walks up a stony path toward a small, ruined town of broken walls on a wooded, rugged hill. {ONE}: seen from behind. {NOHALO}. Wide view.")
P('D50b', "{JOSHUA_OLD}, without his cloak, lifts a rough building stone onto a half-built wall together with two young men of the {HEBREWS}. {THREE}: three men. {NOHALO}. Bright daylight, wooded hills behind. Medium view.", 'I')
P('D50c', "Evening: {JOSHUA_OLD}, sits at rest on a bench before the door of a small, newly built stone house, his hands folded over his staff, a young olive tree beside him. {ONE}. {NOHALO}. Warm, low light. Medium-wide view.", 'I')
P('D51a', "At the entrance of the Tent of Meeting: {ELEAZAR_OLD}, stands in the middle with both hands lifted in blessing, {JOSHUA_OLD}, stands beside him on the left, and before them, seen from behind, kneels a great crowd of {HEBREWS}. {TENTBG}. {NOHALO}. Wide view.")
P('D51b', "{LOTJAR}, now empty, lies on its side on a low flat stone before the closed, banded curtain of the great tent; beside it one large, rolled-up leather scroll tied with a cord. {NOPEOPLE}. {NOWRITE}. {TENTBG}. Evening light. Close view.", 'I')

# ===== E: 20 the cities of refuge
P('E01a', "Portrait of the face of {JOSHUA_OLD}, listening with lifted head, soft, pale golden light on his wrinkled face from outside the picture. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. {FORMLESS}. {NOHALO}. Dark tent cloth behind him.")
P('E02a', "Memory of an earlier day, in soft, hazy light: seen from behind, a very old man with long white hair and a charcoal-grey mantle with one crimson stripe stands on a river plain and speaks with a lifted hand to a great crowd of {HEBREWS}. Wide view.")
P('E03a', "In a wood two men of the {HEBREWS}, fell an oak with bronze axes; the bronze head has just come loose from the wooden handle of the left man and flies through the air, both men stare at it in horror. {TWO}: two men. {NOBLOOD}. Nobody is touched. Medium-wide view.", 'I')
P('E03b', "{RUNNER}, runs for his life along a stony road between bare hills, looking back over his shoulder. {ONE}. Seen from the side. Medium-wide view.")
P('E04a', "{RUNNER}, breathless, stands before {GATEW}, on the left, both hands held out, and tells his case to four {ELDERS}, who sit on the stone benches on the right and listen gravely. Exactly five men. Medium-wide view.")
P('E04b', "One of the {ELDERS}, a friendly, white-bearded man, lays his arm round the shoulders of {RUNNER}, and leads him through {GATEW}, into the town, seen from behind. {TWO}: two men. Medium view.")
P('E05a', "{AVENGER}, stands outside before {GATEW}, in hard evening light; three {ELDERS}, stand side by side in the gateway with calmly lifted, open hands and do not let him in. {FOUR}: four men. {NOBLOOD}. No blow is struck. Medium view.")
P('E06a', "In a small open square {RUNNER}, stands in the middle, his head bowed, before a wide half circle of sitting men of the {HEBREWS}, who hear his case; one white-bearded elder rises to speak. {GRAVE}. Wide view from slightly above.")
P('E06b', "Years later: the same man, now with grey in his curly hair and beard, in the same ochre-brown tunic, runs with open arms toward an old mother in a grey-blue dress before a small stone house among fig trees. {TWO}: one man and one woman. Medium-wide view.", 'I')
P('E07a', "{TOWN}, stands high on a green, wooded hill above a small blue lake and reeds, bright in the morning sun, a clear, broad road leads up to its open gate. {NOPEOPLE}. Wide view.")
P('E07b', "{TOWN}, lies in a green valley exactly between two steep, high, bare mountains. {EMPTY}. Midday light. Wide view.")
P('E07c', "{TOWN}, stands among vineyards and old oaks on high, dry, golden hills. {EMPTY}. Evening light. Wide view.")
P('E08a', "{AIR}: beyond a deep, green river valley a high, wide tableland, on it, far apart from each other, three small walled towns, each lit by the evening sun. {EMPTY}. {NOWRITE}. Very wide view.")
P('E09a', "A foreign traveller, a dark-skinned man in a striped black and ochre robe, and an Israelite man in a cream tunic stand side by side before {GATEW}, both tired and dusty; an old elder holds out a bowl of water to them. {THREE}: three men. Medium view.")

# ===== F: 21 the Levites; the promise kept
P('F01a', "Six {LEVMEN}, some white-haired, come from the left before {ELEAZAR_OLD}, and {JOSHUA_OLD}, who stand on the right before the great tent; the foremost Levite bows. {TENTBG}. {NOHALO}. Medium-wide view.")
P('F02a', "Portrait of an earnest, white-bearded Levite of about seventy in a plain cream wool tunic, speaking with one open hand at his breast. {ONE}. {LINENBG}. {NOHALO}. Head and shoulders.", 'I')
P('F03a', "Before the open gate of {TOWN}, a town leader in an olive-green robe welcomes a Levite family: a father in a cream wool tunic with a broad dark-grey belt, a mother in a brown dress and two children with their few goats. Exactly five people. Medium-wide view.")
P('F41a', "{AIR}: green, hilly land with many small walled towns scattered over it far into the distance, each with a ring of bright green pasture round its wall. {EMPTY}. {NOWRITE}. Golden light. Very wide view.")
P('F42a', "A Levite shepherd boy of about fourteen in a cream tunic lies in deep grass and flowers and watches over sheep and goats; behind him, near, the wall of a small stone town. {ONE}. Medium-wide view.", 'I')
P('F43a', "Memory of a day long ago, in soft, hazy night light: seen from behind, one old man in a simple mantle stands on a hill before an oak tree and looks up to a sky with thousands of small stars. {ONE}. Very wide view.")
P('F43b', "On many terraced hillsides, one behind the other, the {HEBREWS}, plant young vines, build low stone houses and lead flocks to water, in full, warm morning sunlight. Very wide view from above.")
P('F44a', "Evening peace: bronze-headed spears and round hide shields lean unused against the wall of a stone house, a grapevine already grows round them, and a small child of the {HEBREWS}, sleeps beside them in its mother's lap. Exactly two people: a mother and a child. Medium view.")
P('F45a', "At a long, low table under a fig tree three generations of a family of the {HEBREWS}, eat bread, grapes, figs and olives together, the oldest lifts his cup in thanks. Exactly eight people. Evening light. Medium-wide view.", 'I')
P('F45b', "{JOSHUA_OLD}, seen from behind, stands on a hilltop at sunset, leaning on his staff, and looks over the whole wide, peaceful land with small lights in its towns. {ONE}. {NOHALO}. Very wide view.")

NOTES = [
 "Text: Joshua 18:1-11, 20; 19:1, 9-10, 16-17, 22 (first sentence), 23-24, 26 (opening words of the border), 31-33, 39-40, 47-51; 20:1-9; 21:1-3, 41-45, one beat per verse, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: the lists of border points and towns (18:12-19, 21-28; 19:2-8, 11-15, 18-21, 25, 27-30, 34-38, 41-46) and the list of the forty-eight Levite cities (21:4-40), whose sum 21:41 gives. No sentence is cut so that its meaning changes.",
 "Speakers: N narrator, G the LORD, JO Joshua, LV the family heads of the Levites.",
 "Still ids: A = 18:1-10, B = 18:11-20, C = 19:1-48, D = 19:49-51, E = 20, F = 21, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheet: REF-ELEAZAR-OLD. Joshua is JOSHUA_OLD of s04e01c (13:1). Ages are I.",
 "How the lots were cast is not described: blank pebbles drawn from a clay jar are I. 'The document' (18:9) is a rolled scroll, no writing is shown. The land is painted as landscape without names; several sites are disputed and no picture claims one.",
 "19:47 tells ahead of time (Judges 18). Only the march and the place are shown, not the fall of Leshem. 20:3: the accident is the example Moses gives in Deuteronomy 19:5 (an axe head that flies off), shown before anyone is hurt. 21:43: the oath to the fathers is Abraham under the stars (Genesis 15), seen from behind.",
 "God is voice and formless light only.",
]
finish(ID, "The Land Divided", "Joshua 18-21 (selected verses)", C, B, VO, NOTES, ["Every spoken word is Scripture: verses from Joshua 18–21.", "The imagery is artistic interpretation."], c['style'], takes=2)
