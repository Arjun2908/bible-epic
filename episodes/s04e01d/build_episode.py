#!/usr/bin/env python3
"""Builds episodes/s04e01d/episode.json (Joshua 14-17, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e01d'; a = L('s04e01a'); c5 = L('s03e05c'); f5 = L('s03e05f')
o = L('s04e01c'); el = L('s04e01e')
C = {'JOSHUA': o['characters']['JOSHUA_OLD'], 'CALEB': c5['characters']['CALEB'], 'MOSES': c5['characters']['MOSES'], 'ELEAZAR_H': el['characters']['ELEAZAR_OLD'], 'MAHLAH': f5['characters']['MAHLAH']}
C['CALEB_85'] = {"name": "Caleb son of Jephunneh at eighty-five", "ref": "refs/REF-CALEB-85.jpg", "voice": "am_michael -2", "desc": "Caleb son of Jephunneh at eighty-five, a tough, compact, wide-shouldered old Israelite man, still upright and full of strength, with sun-browned olive skin, a broad, open, fearless, deeply wrinkled face with high cheekbones, a crooked, once-broken nose and lively amber-brown eyes under thick white brows, thick, wavy snow-white hair tied back at the nape with a leather cord and a full, dense, snow-white beard, wearing a knee-length long-sleeved tunic of ochre-yellow wool with a wide dark-brown leather belt, a dark-green wool mantle rolled over one shoulder, and leather sandals"}
C['ACSAH'] = {"name": "Acsah", "ref": "refs/REF-ACSAH.jpg", "voice": "af_bella", "desc": "Acsah, the daughter of Caleb, a grown Israelite woman of about twenty-eight with sun-browned olive skin, a broad, open face with high cheekbones, a straight nose, a confident mouth and lively amber-brown eyes under thick dark brows, wavy dark-brown hair in one thick braid under a cream linen head scarf, wearing an ankle-length, long-sleeved, high-necked dress of deep blue wool with a woven ochre-yellow belt, and leather sandals"}
C['OTHNIEL'] = {"name": "Othniel son of Kenaz", "ref": "refs/REF-OTHNIEL.jpg", "voice": "am_liam", "desc": "Othniel son of Kenaz, a tall, athletic Israelite man of about thirty-five with sun-browned olive skin, an oval, calm face with a high forehead, a strong straight nose and deep-set dark-brown eyes, shoulder-length wavy black hair held by a narrow leather headband and a short, full black beard, wearing a knee-length short-sleeved tunic of dark-red wool with a wide leather belt, a short grey-brown cloak, and leather sandals; no helmet and no armour"}
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'NOGORE', 'GRAVE', 'HEBREWS', 'CAMP', 'CAMPBG', 'TROOPS']}
B.update({"ANAK": c5['blocks']['ANAK'], "SIST": f5['blocks']['SIST'],
 "MAPVIEW": "seen from very high above, as an eagle sees it, the land spread out below like a painted map, without any writing, lines or signs on it; no birds, no people",
 "SANDMAP": "a flat bed of damp, pale sand as wide as a table on the ground, in which hands have shaped the land in small: a ridge of low sand hills down its length, a scratched furrow for the river and an oval hollow for the lake beside it; no letters, no signs, no flags",
 "HEADS": "heads of the families of Israel, dignified, bearded Israelite men between fifty and seventy with warm olive-brown skin and greying dark hair, in ankle-length wool tunics and mantles of brown, grey, cream and dull green",
 "JUDAHMEN": "men of Judah, bearded Israelite men with curly dark hair in knee-length wool tunics of brown, grey and dull crimson",
 "JOSEPHMEN": "chiefs of the house of Joseph, five proud, well-fed, bearded Israelite men between forty and sixty with warm olive-brown skin, in knee-length wool tunics of olive-green and brown with broad woven belts and cream mantles",
 "CTOWN": "a small Canaanite town on a hilltop: a ring wall of rough grey fieldstones and mud brick with one plain square gate and crowded flat-roofed houses behind it; no arches, no domes, no columns, no pointed towers",
 "CHARIOTS": "light Canaanite war chariots of dark wood with two spoked wheels, their rims, axles and side panels fitted with dull grey iron, each drawn by two brown horses",
 "CANAAN": "Canaanites: black-bearded men in long wrapped robes and kilts of dark red, ochre and blue-striped wool with cloth headbands, and women in long striped dresses with shawls",
 "HILLBG": "Behind there are only pale limestone hills with olive trees, far off and out of focus: no buildings",
 "VILL": "a small village of low, flat-roofed houses of rough fieldstone and mud plaster; no arches, no domes, no columns"})
VO = {"CA": C['CALEB_85']['voice'], "AC": "af_bella", "MA": C['MAHLAH']['voice'], "SJ": "am_onyx", "JO": C['JOSHUA']['voice']}
def part(ch, vs, sp={}):
    for v in vs: beats([('JOS', ch, v, v)], {('JOS', ch, v): sp[v]} if v in sp else {})
def run(ch, x, y, sp): beats([('JOS', ch, x, y)], {('JOS', ch, v): sp for v in range(x, y + 1)})
part(14, [1, 2, 4, 5]); run(14, 6, 12, 'CA'); part(14, [13, 14, 15])
part(15, [1, 2, 4, 8, 12, 13, 14, 15, 16, 17, 18], {16: 'CA', 18: 'CA'}); part(15, [19], {19: 'AC'})
part(15, [20, 21, 32, 33, 36, 48, 51, 61, 62, 63]); part(16, [1, 2, 3, 4, 10])
part(17, [1, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16], {4: 'MA', 14: 'SJ', 15: 'JO', 16: 'SJ'}); run(17, 17, 18, 'JO')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
SHEET = "full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background."
REF('REF-CALEB-85', "Character reference sheet of the same man forty-five years older, {CALEB_85}: " + SHEET + " Unmistakably an old man: many deep wrinkles, snow-white hair and beard, but a straight back and strong arms. The same bones, crooked nose, eyes and clothes as in the attached portrait. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", refs=['CALEB'])
REF('REF-ACSAH', "Character reference sheet of {ACSAH}: " + SHEET + " One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")
REF('REF-OTHNIEL', "Character reference sheet of {OTHNIEL}: " + SHEET + " One person only, shown twice. The hands are empty, no weapon, the lips are closed. {SHEETBG}.")
# ===== 14:1-5 the land divided
P('A01a', "The land of Canaan {MAPVIEW}: a long green river valley in the foreground, behind it a long chain of pale limestone hills with olive-green slopes, behind the hills a flat golden plain, and at the far horizon a narrow strip of blue sea. Early morning light. Very wide view.")
P('A01b', "{ELEAZAR_H}, and {JOSHUA}, stand side by side before a half circle of seated {HEADS}. {NOHALO}. {GRAVE}. {CAMPBG}. Medium-wide view.")
P('A02a', "{ELEAZAR_H}, holds a plain clay jar with both hands, and one of the {HEADS}, reaches into its opening to draw a lot. {TWO}. {NOHALO}. {GRAVE}. {CAMPBG}. Medium view.", 'I')
P('A02b', "Close view: an old man's open palm holds one small, smooth, white pebble just drawn from the dark opening of a plain clay jar beside it. {HANDS}. No marks on the pebble.", 'I')
P('A04a', "Two groups of {HEBREWS}, men, women and children, stand on two neighbouring low hilltops with a shallow green valley between them and look across at each other, one people that has become two. Evening light. Wide view.", 'I')
P('A04b', "A Levite, a bearded man of about forty in a long cream wool tunic with a grey belt, walks with his wife and his small son behind a flock of sheep and goats on a green pasture before {VILL}. {THREE}. Medium-wide view.")
P('A05a', "Close view from above of {SANDMAP}. The hands of three men lay small white pebbles in rows along the sand hills, dividing the land into portions. {HANDS}: exactly six hands.", 'D')
# ===== 14:6-15 Caleb
P('A06a', "{CALEB_85}, strides at the head of a group of {JUDAHMEN}, straight toward us between the tents, his white head high. {CAMPBG}. {NOHALO}. Medium-wide view.")
P('A06b', "{CALEB_85}, on the left, and {JOSHUA}, on the right, stand face to face, two old comrades, their hands on each other's forearms. {TWO}. {CAMPBG}. {NOHALO}. Medium view.")
P('A07a', "Forty-five years earlier at the edge of the desert: {MOSES}, stands on the right with one arm stretched out toward far blue hills; {CALEB}, stands before him on the left with a walking staff, ready to go. {TWO}. {NOHALO}. Medium-wide view.")
P('A07b', "{CALEB}, stands before a crowd of listening {HEBREWS}, and holds up a branch with ripe pomegranates and figs, his face open and glad. {NOHALO}. Bright desert light, low tents far behind. Medium view.")
P('A08a', "A dense crowd of {HEBREWS}, at dusk, frightened: women hold their heads, men stare at the ground, a father presses his child to himself. {NOHALO}. {CAMPBG}. Medium view.")
P('A08b', "{CALEB}, stands alone and unmoved on a flat rock in the middle of a stormy evening crowd that turns its back on him, his face calm and fearless, his eyes lifted. {NOHALO}. Medium view from slightly below.")
P('A09a', "{MOSES}, lifts his right hand toward the sky and swears; {CALEB}, stands before him with bowed head. {TWO}. {NOHALO}. Wide, bare desert plain behind them in golden light. Medium view.")
P('A09b', "Very close view of a man's feet in worn leather sandals stepping onto a stony hill path between wild flowers, his footprints behind him in the dust, green hills beyond. Only the feet and the hem of an ochre-yellow tunic are in the frame.")
P('A10a', "An endless, thin line of {HEBREWS}, with loaded donkeys and flocks wanders through a huge, empty desert of red and grey rock under a burning sky. Very wide view from a hill.")
P('A10b', "Close view of {CALEB_85}, speaking, wind in his white hair, his amber-brown eyes shining with life. {ONE}. {CAMPBG}. {NOHALO}. Head and shoulders.")
P('A11a', "{CALEB_85}, climbs a steep, rocky hillside with long strides, far ahead of two breathless young men below him. {THREE}. Morning light. Medium-wide view.", 'D')
P('A12a', "Seen from behind and from the side: {CALEB_85}, points with his outstretched arm to a high range of blue hills in the south; {JOSHUA}, stands beside him and follows his gaze. {TWO}. {NOHALO}. No tents, no buildings. Medium-wide view.")
P('A12b', "Three {ANAK}, stand on top of a high, thick city wall of huge rough grey stones and look down at us grimly. {THREE}. Low angle from the foot of the wall. Threatening sky. No arches.")
P('A12c', "Close view of {CALEB_85}, his face lifted in trust, his lips closed, warm evening light on his wrinkles. {ONE}. {HILLBG}. {NOHALO}.")
P('A13a', "{JOSHUA}, lays both hands on the bowed white head of {CALEB_85}, who kneels before him, and blesses him. {TWO}. {NOHALO}. {CAMPBG}. Medium view.")
P('A14a', "{CALEB_85}, kneels in a vineyard on a hillside and lets a handful of dark earth run through his fingers, moved and thankful. {ONE}. {NOHALO}. {HILLBG}. Medium view.", 'I')
P('A15a', "Hebron, {CTOWN}, but larger, on a green hill among vineyards and olive terraces under big evening clouds. {NOPEOPLE}. Wide view.")
P('A15b', "Peace after war: in the foreground a bronze-headed spear and a hide shield lean forgotten against an olive tree; behind them a man ploughs a brown field with two oxen in golden light. {ONE}. No buildings. Medium-wide view.", 'I')
# ===== 15:1-12 the borders of Judah, a map montage
P('B01a', "The southern desert of the land {MAPVIEW}: bare red and ochre mountains cut by dry, winding valleys, fading into haze on the horizon. Very wide view.")
P('B02a', "The southern end of the Salt Sea {MAPVIEW}: a pale turquoise bay with white crusts of salt along its shore, between steep, bare, brown and rose-coloured mountains. Very wide view.")
P('B04a', "A broad, dry desert river bed with a thin silver thread of water winds between yellow dunes to a blue sea, {MAPVIEW}. Very wide view.")
P('B08a', "Jerusalem of the Jebusites, a small, narrow, strongly walled town of grey stone on a steep ridge between two deep, dark valleys, seen from the opposite hill in the morning sun; plain square towers, flat roofs, no arches, no domes, no temple. {NOPEOPLE}. Wide view.")
P('B12a', "A long, straight coastline {MAPVIEW}: on the right golden dunes and green fields, on the left the deep blue Great Sea with lines of white surf, running to the horizon. Evening light. Very wide view.")
# ===== 15:13-19 Hebron, Debir, Acsah
P('B13a', "{JOSHUA}, sits on a low stone, bends over {SANDMAP}, and lays one white pebble on the highest sand hill; {CALEB_85}, kneels on the other side and looks at it with empty hands. {TWO}. {NOHALO}. {CAMPBG}. Medium view from above.", 'D')
P('B14a', "Seen from behind: {CALEB_85}, with a spear in his hand climbs a steep, rocky path at dawn, away from us, up toward the closed gate of a town wall of huge rough stones high above him; {TROOPS}, climb beside and behind him, all with their backs to us. {NOGORE}. Wide view.")
P('B14b', "Three {ANAK}, flee with long strides over a stony ridge, seen from behind, looking back over their shoulders, their robes flying. {THREE}. {NOGORE}. Dusty evening light. Wide view.")
P('B15a', "A long column of {TROOPS}, marches in single file along a mountain ridge under racing clouds; far ahead on another hill lies {CTOWN}. Very wide view.")
P('B16a', "{CALEB_85}, stands on a rock before a crowd of {TROOPS}, and calls out to them, one arm stretched toward a walled hill town behind him. {NOHALO}. Medium-wide view.")
P('B17a', "{OTHNIEL}, a bronze sword lowered in his hand, stands dusty and breathing hard in the broken open gate of {CTOWN}; behind him {TROOPS}, stream in. {NOGORE}. Medium-wide view.")
P('B17b', "Before a plain wall of dark woven tent cloth, in warm evening light from the left: {ACSAH}, on the left and {OTHNIEL}, on the right stand facing each other and hold each other's right hand; {CALEB_85}, stands between and behind them and lays both his hands over their joined hands. {THREE}. {NOHALO}. No furniture, no lamps, no candles, no barrels, no jars. Medium view.")
P('B18a', "{ACSAH}, speaks eagerly to {OTHNIEL}, on a dry, stony field and points over the parched land; he listens with folded arms. {TWO}. {NOHALO}. {HILLBG}. Medium view.")
P('B18b', "{ACSAH}, slides down from the back of a grey donkey before {CALEB_85}, who comes to meet her with open arms. {TWO}, and one donkey. {NOHALO}. {HILLBG}. Medium-wide view.")
P('B18c', "Close view of {CALEB_85}, bending his head with a kind, questioning look and speaking. {ONE}. {NOHALO}. {HILLBG}.")
P('B19a', "Close view of {ACSAH}, speaking frankly and warmly, both open hands held out before her. {ONE}. {NOHALO}. {HILLBG}. Head and chest.")
P('B19b', "Cracked, dry, yellow land of the Negev under a white sky, one thorn bush, a wide empty horizon. {NOPEOPLE}. Low, wide view.")
P('B19c', "A clear spring gushes from a cleft in a pale rock face high on a hillside and falls over ferns and moss into a small stone basin, bright drops in the sun. {NOPEOPLE}. Medium view.")
P('B19d', "{ACSAH}, kneels at a wide, green pool in a valley and lifts clear water in her two hands, laughing softly; {CALEB_85}, stands behind her and smiles. {TWO}. {NOHALO}. Reeds and fig trees. Medium view.")
# ===== 15:20-63 the cities of Judah
P('B20a', "Families of {HEBREWS}, with loaded donkeys, goats and children come over a hill crest and see a wide, green, sunlit land before them. Seen from the side. Wide view.")
P('B21a', "{VILL}, on the edge of the southern desert, goats round a trough, a few date palms, red mountains on the horizon in the evening haze. Wide view.")
P('B32a', "At a deep desert well with a low ring of rough stones two Israelite women in long wool dresses pull up a leather bucket on a rope, sheep crowd round them. {TWO}. Medium-wide view.")
P('B33a', "Soft, rolling, green foothills with wheat fields, sycamore figs and small stone villages on the hilltops, {MAPVIEW}. Very wide view.")
P('B36a', "Barley harvest in the foothills: {HEBREWS}, cut the golden grain with short sickles and bind sheaves; on a hill behind them {VILL}. Medium-wide view.", 'I')
P('B48a', "High hill country: stone terraces with vines and olive trees climb a steep slope to {VILL}, on top, morning mist in the valley. Wide view.")
P('B51a', "A grandfather and a small boy, Israelites in simple wool tunics, build a low terrace wall of rough fieldstones on a hillside. {TWO}. {HILLBG}. Medium view.", 'I')
P('B61a', "The wilderness of Judah {MAPVIEW}: countless bare, rounded, cream and ochre hills with sharp shadows falling away in steps to a pale blue salt lake. Very wide view.")
P('B62a', "The oasis of En-gedi: a thin white waterfall drops down a high red-brown cliff into a green pool among palms and reeds; two wild goats with curved horns stand on a ledge. {NOPEOPLE}. Medium-wide view.")
P('B63a', "Evening: {JUDAHMEN}, stand on a hill, seen from behind, and look across a deep, dark valley at the strong, closed grey stone walls and square towers of the Jebusite town on the opposite ridge, small fires burning on its wall. No arches, no domes. {NOGORE}. Wide view.")
P('B63b', "At a well below a grey stone town wall an Israelite woman in a brown wool dress and a Jebusite woman in a blue-striped dress fill their clay jars side by side without looking at each other. {TWO}. Medium view.", 'I')
# ===== 16 Joseph's allotment
P('C01a', "A strong, clear spring flows out between stones and date palms and runs in small channels through a green oasis on a wide hot plain; behind it bare, brown mountains rise like a wall. {NOPEOPLE}. Wide view.")
P('C03a', "A long ridge path winds down from the hills to the west, two shepherds with their flock on it, far below a golden plain and a shining strip of sea in the evening sun. {TWO}. Very wide view.")
P('C04a', "{JOSEPHMEN}, stand before {ELEAZAR_H}, who holds out one open hand with two white pebbles on it. Exactly six people. {NOHALO}. {GRAVE}. {CAMPBG}. Medium-wide view.", 'I')
P('C10a', "Gezer, {CTOWN}, but larger, on a low hill above a wide plain, its gate shut, watchmen with spears small on the wall. Late sun. Wide view.")
P('C10b', "{CANAAN}, men only, five of them, carry heavy baskets of stones on their shoulders up a slope in a line, tired and bitter; an Israelite overseer with a staff stands by. Exactly six people. No whip, no chains. {NOGORE}. Medium-wide view.")
# ===== 17 Manasseh
P('D01a', "A strong, bearded Israelite tribal chief of about fifty with curly dark hair, in a knee-length tunic of rough brown wool, a shaggy sheepskin over his shoulders, bare legs and leather sandals, holds a bronze-headed spear and stands on a high grassy plateau with oak woods, a great herd of cattle grazing far behind him. {ONE}. No coat, no trousers, no buttons, no boots. Medium-wide view.", 'I')
P('D03a', "Five sisters stand in one row, seen from the front: {MAHLAH}, in the middle, and {SIST}, two on each side of her. Exactly five women, no one else. {NOHALO}. {GRAVE}. {CAMPBG}. Medium view.")
P('D03b', "Close view of {MAHLAH}, looking straight ahead, resolute, her lips closed; two of her sisters stand behind her, out of focus. {THREE}. {NOHALO}. {CAMPBG}.")
P('D04a', "{MAHLAH}, and {SIST}, exactly five women, stand close together on the left, seen from the side, and look to the right at {ELEAZAR_H}, and {JOSHUA}, who stand on the right, turned toward the women, and listen. Exactly seven people. {NOHALO}. {CAMPBG}. Medium-wide view.")
P('D04b', "Close view of {MAHLAH}, speaking calmly and firmly, one open hand lifted. {ONE}. {NOHALO}. {CAMPBG}. Head and chest.")
P('D04c', "{JOSHUA}, lays one white pebble into the open hands of {MAHLAH}, and nods to her with respect. {TWO}. {NOHALO}. {CAMPBG}. Medium view.", 'I')
P('D05a', "Close view from above of damp, pale sand shaped into low hills; on it lie exactly ten small white pebbles in two straight rows, five in the upper row and five in the lower row. Nothing else. {NOPEOPLE}.", 'D')
P('D06a', "{SIST}, exactly four women, walk through a green field of their own with their hands brushing the ears of barley, glad and at peace, evening sun behind them. {HILLBG}. Medium-wide view.", 'I')
P('D11a', "Megiddo, {CTOWN}, but larger and stronger, on a high mound above a vast, flat, green valley with a winding stream. Morning haze. Wide view.")
P('D11b', "Dor, {CTOWN}, but on a rocky headland directly above the blue sea, surf on the rocks, two small wooden boats drawn up on the sand. {NOPEOPLE}. Wide view.")
P('D12a', "{CANAAN}, about eight men, stand shoulder to shoulder in the gateway of their town with crossed arms and hard, determined faces and bar the way. {NOGORE}. Medium view.")
P('D13a', "{CANAAN}, men only, tread wet clay and form mud bricks in the hot sun beside a half-built wall; two Israelites with staffs look on. No whip, no chains. {NOGORE}. Medium-wide view.")
P('D14a', "{JOSEPHMEN}, stand before {JOSHUA}, and complain; the foremost of them spreads both hands. Exactly six people. {NOHALO}. {CAMPBG}. Medium-wide view.")
P('D14b', "A narrow green valley crowded from side to side with {HOSTJ}, seen from a hill. Very wide view.")
P('D15a', "Close view of {JOSHUA}, answering firmly, with a wry, knowing look in his eyes. {ONE}. {NOHALO}. {CAMPBG}. Head and shoulders.")
P('D15b', "A dense, dark, wild oak forest covers steep hills to the horizon, mist between the trees, one shaft of sunlight. {NOPEOPLE}. Wide view.")
P('D16a', "Close view of one of the chiefs of Joseph, a broad, bearded Israelite man of about fifty in an olive-green wool tunic and a cream mantle, speaking with a worried frown, his hand pointing away. {ONE}. {NOHALO}. {CAMPBG}.")
P('D16b', "Seen exactly from the side: three {CHARIOTS}, one behind the other, gallop from left to right across a wide, flat, green valley floor. In each chariot, a small, open, waist-high box on two high spoked wheels, stands one bearded Canaanite driver upright, holding the reins. Exactly six horses, two side by side before each chariot. Clods of earth fly. No wagons, no carts. {NOGORE}. Wide view.")
P('D17a', "{JOSHUA}, stands on the left, turned toward {JOSEPHMEN}, on the right, and speaks to them with fire in his old face, his free hand clenched to a fist before his chest. Exactly six people. {NOHALO}. {CAMPBG}. Medium view.")
P('D18a', "Ten Israelite men in wool tunics fell tall oaks with bronze axes in a sunlit forest clearing, one tree is just falling, chips fly. Medium-wide view.", 'I')
P('D18b', "A freshly cleared hillside between forest edges: tree stumps, the first few small, box-shaped fieldstone houses with completely flat mud roofs, a woman in a brown wool dress and head scarf plants a young olive tree in the foreground, thin smoke of cooking fires. No sloping roofs, no gables, no chimneys. Morning sun. Wide view.", 'I')
P('D18c', "Seen from behind: {JOSHUA}, and beside him a crowd of {HEBREWS}, stand on a high, wooded ridge and look down on a wide green valley far below, where a few chariots stand as tiny as toys. Sunrise. {NOHALO}. Wide view.", 'D')
B['HOSTJ'] = a['blocks']['HOST']
notes = ["Text: selected whole verses of Joshua 14-17, one beat per verse, cut from the BSB by program. This is a condensed tier 2 unit (paintings, no clips). Spoken: 14:1-2, 4-15; 15:1-2, 4, 8, 12-21, 32-33, 36, 48, 51, 61-63; 16:1-4, 10; 17:1, 3-6, 11-18.",
 "LEFT OUT: 14:3 (the eastern tribes, told in chapter 13), most of the border points of Judah (15:3, 5-7, 9-11), the full lists of its cities (15:22-31, 34-35, 37-47, 49-50, 52-60; the first and last verse of a list are spoken, so the totals named in the text stay true), the borders of Ephraim (16:5-9), the clans and borders of Manasseh (17:2, 7-10).",
 "Speakers: N narrator, CA Caleb, AC Acsah, MA the daughters of Zelophehad (voice of Mahlah), SJ the sons of Joseph, JO Joshua.",
 "Still ids: A = Joshua 14, B = 15, C = 16, D = 17, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-CALEB-85 (from REF-CALEB; 14:10 names his age), REF-ACSAH, REF-OTHNIEL (faces and ages are I; Judges 1 and 3 reuse them). The others are taken word for word: Joshua in his old age (JOSHUA_OLD of s04e01c, from 13:1 on), Eleazar in his old age (ELEAZAR_OLD of s04e01e), Caleb at forty and Moses (s03e05c), Mahlah and her sisters (s03e05f).",
 "MAP MONTAGE: the land is shown from high above, without any writing or border lines, because a painted border would claim more than is known of many of these places. The land modelled in sand with pebbles is D. How the lots were drawn is not told: jar and pebble are I.",
 "15:17 'son of Caleb's brother Kenaz' is spoken as the BSB has it. 15:18 is spoken as the BSB has it (she urged him). 14:12 and 15:14: the sons of Anak are driven out and flee; no killing is shown. 15:63, 16:10, 17:12-13: spoken and shown as failures of Israel; forced labour is shown without whips or chains and not praised. 17:16 iron chariots: wood with iron fittings (I).",
 "Shots are laid with autoshots.py (paintings mode: no view over 6 seconds)."]
finish(ID, "Give Me This Hill Country", "Joshua 14-17 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: from Joshua 14 to 17.", "Verses are selected.", "The imagery is artistic interpretation."], a['style'], takes=2)
