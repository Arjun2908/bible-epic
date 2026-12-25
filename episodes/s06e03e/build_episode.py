#!/usr/bin/env python3
"""Builds episodes/s06e03e/episode.json (Isaiah 17-30, selected oracles; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e03e'; d = L('s06e03d'); a = L('s06e03a')
C = {'ISAIAH': d['characters']['ISAIAH'], 'TEMPLE_P': a['characters']['TEMPLE_P']}
B = {k: d['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'GRAVE', 'NOBLOOD', 'EMPTY', 'JERU', 'JUD', 'NATIONS']}
B.update({k: a['blocks'][k] for k in ['ASSY', 'JSOLD', 'HALLBG', 'HILLBG', 'COURT']})
B.update({"SKYBG": "Behind there is only a wide sky with soft clouds, out of focus: no buildings",
 "EGY": "Egyptians, slender, clean-shaven, brown-skinned men with short black hair in plain white linen kilts and shoulder cloths, and women in long white linen dresses",
 "ASP": "Assyrians, broad men with light-brown skin, curled black hair and long curled black beards in ankle-length fringed robes of dark blue and ochre, and women in long fringed dresses with shawls",
 "RICHJ": "rich men of Jerusalem, well-fed, bearded, in fine wool robes of blue, red and ochre with gold rings",
 "ENVOYS": "envoys of Judah, five bearded men in travelling cloaks of blue, brown and ochre wool",
 "MOUNT": "a high, broad, green mountaintop in clear golden light, with wide, blue distance on every side",
 "POOR": "poor people of Judah, thin, in patched wool clothes of brown and grey"})
VO = {"IS": C['ISAIAH']['voice'], "G": "bm_george -2", "PE": "am_echo", "RI": "am_eric -1"}
def run(c, vs, sp={}, inq=()):       # words outside the double quotation marks are Isaiah's; inq: verses that lie wholly inside a quotation begun before
    for v in vs:
        n0 = len(author._beats)
        if v in inq:
            t = author.bsb.verse('ISA', c, v).replace('“', '').replace('”', '').strip(); author._beats.append({"id": f"bisa{c}_{v:02d}", "ref": {"book": "ISA", "ch": c, "v": [v, v]}, "segs": [{"sp": sp[v], "text": t}]}); continue
        beats([('ISA', c, v, v)], {('ISA', c, v): sp[v]} if v in sp else {})
        for b in author._beats[n0:]:
            for s in b['segs']:
                if s['sp'] == 'N': s['sp'] = 'IS'
run(17, [12, 13, 14]); run(19, [23, 24, 25], {25: 'G'}); run(22, [9, 10, 11, 12, 13], {13: 'PE'})
run(24, [1, 4, 5, 6, 19]); run(25, [1, 4, 6, 7, 8, 9], {9: 'PE'}); run(26, [1, 2, 3, 4, 19])
run(28, [16], {16: 'G'}); run(29, [13, 15, 18, 19], {13: 'G', 15: 'RI'}); run(30, [1, 2, 15, 16, 18, 19, 21, 26], {1: 'G', 2: 'G', 15: 'G', 16: ['PE', 'PE'], 21: 'G'}, inq=(2,))
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
# ===== 17:12-14 the nations like the sea
P('A12a', "{ISAIAH}, stands on a flat stone roof in Jerusalem before a storm, his mantle pulled by the wind, and listens to something far away. {ONE}. {NOHALO}. {SKYBG}. Medium view.")
P('A12b', "A vast, dark, stormy sea: huge black-green waves rise and break under a low sky. {EMPTY}. No ships. Wide view.")
P('A12c', "An immense army of many peoples fills a whole plain from edge to edge, thousands of tiny spears and banners of plain cloth without signs, rolling forward through dust like waves of the sea. Seen from high above. Very wide view.")
P('A13a', "A strong wind sweeps golden chaff in long streaks off a threshing floor on a hilltop, into a dark sky. {EMPTY}. Medium-wide view.")
P('A13b', "Seen from behind: a great army of {ASSY}, flees in disorder over bare hills, away from us, spears and shields thrown down on the ground in front. {NOBLOOD}. Wide view.")
P('A14a', "Evening: before the walls of {JERU}, thousands of enemy tents with fires stand in the valley under a blood-red sky. Very wide view.")
P('A14b', "The same valley before the walls of {JERU}, in the first cold morning light: it is quite empty, only trampled grass, cold ashes and a few fallen tent poles. {NOPEOPLE}. Very wide view.")
# ===== 19:23-25 the highway
P('B23a', "A broad, straight, pale road runs from a green river land with palm trees in the foreground over hills to the far horizon, seen from high above in golden morning light. {EMPTY}. No pyramids. Very wide view.")
P('B23b', "On a broad, pale road a caravan of {EGY}, from the left and a caravan of {ASP}, from the right meet, and the first men greet each other with open arms. No weapons. {NOHALO}. Medium-wide view.")
P('B23c', "Side by side {EGY}, and {ASP}, kneel together on a green hill with bowed heads, all turned the same way toward soft light. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('B24a', "Three men sit together on the ground around one round loaf of flat bread in a green field: a clean-shaven Egyptian in white linen, an Assyrian with a long curled black beard in a fringed blue robe, and an Israelite with a brown beard in a plain cream wool tunic. {THREE}. {NOHALO}. {HILLBG}. Medium view.")
P('B25a', "Soft golden light falls in one wide band through opening clouds onto three lands at once: a green river valley with palms on the left, a hill country with vineyards in the middle, a wide brown plain with two rivers on the right. {FORMLESS}. {NOPEOPLE}. Seen from very high above. Very wide view.")
# ===== 22:9-13 the city that would not weep
P('C09a', "Workers of Judah in short tunics fill a wide breach in a pale stone city wall with rough stones, in haste; soldiers look on. {NOBLOOD}. Medium-wide view.")
P('C09b', "Men and women with clay jars and leather buckets scoop water out of a long, rectangular pool between rough stone walls, in a line up the steps. Medium-wide view.")
P('C10a', "Labourers tear down a small, flat-roofed stone house with iron bars and wooden beams; a family of four stands beside it with bundles and watches. {NOHALO}. Dust. Medium view.")
P('C11a', "A long, new reservoir of dressed stone between two high, parallel city walls, dark still water in it, the evening sky mirrored in it. {NOPEOPLE}. Wide view.")
P('C11b', "{ISAIAH}, stands alone at the edge of a dark pool between two high walls and lifts his eyes to the sky, while behind him busy men with baskets hurry past without looking up. {NOHALO}. Medium-wide view.")
P('C12a', "{ISAIAH}, seen from the side, kneels on a stone street in the grey morning, his mantle laid aside, ash on his silver hair, his face in both hands. {ONE}. {NOHALO}. Medium view.")
P('C13a', "A loud feast by night on a roof in Jerusalem: {RICHJ}, and women in fine dresses lie and sit around low tables with roast meat, bread and clay cups and laugh, lamps and torches. No glass. {NOHALO}. Medium-wide view.")
P('C13b', "Close view of a fat, bearded man of about fifty in a red robe, laughing with a shining face, a brimming clay cup lifted in his hand; behind him, out of focus, the light of a fire. {ONE}. {NOHALO}.")
# ===== 24 the earth laid waste
P('D01a', "A wide land lies in ruins under a dark copper sky: cracked earth, burnt fields, a broken city far off with drifting ash. {EMPTY}. Very wide view.")
P('D04a', "Dying vines on a cracked, grey hillside, dry leaves and shrivelled grapes, a pale sun behind dust. {EMPTY}. Medium-wide view.")
P('D04b', "An old nobleman in a torn robe of blue wool sits in the dust before the broken pillar of his gate and stares before him, his gold ring loose on his thin hand. {ONE}. {NOHALO}. Medium view.")
P('D05a', "A clay tablet, blank and without any signs, lies broken in two on dry, stained earth, fallen from a stone step. {NOWRITE}. {NOPEOPLE}. Close view.", 'I')
P('D06a', "A few people, five in all, small and grey with dust, walk one behind another over an endless burnt plain. Exactly five people. {NOBLOOD}. Very wide view.")
P('D19a', "An earthquake: a huge, black crack tears open right across a stony plain, rocks fall from a mountainside, dust rises under a dark sky. {EMPTY}. Wide view.")
P('D19b', "The heavy stone tower of a great city breaks and falls sideways in clouds of dust, seen from far off. {NOPEOPLE}. Wide view.")
# ===== 25 the feast on the mountain
P('E01a', "{ISAIAH}, stands on a hill at daybreak, both arms lifted, the first sun on his face, singing praise with half-open lips. {ONE}. {NOHALO}. {SKYBG}. Medium view.")
P('E01b', "Stars pale over dark mountains while a golden dawn rises behind them. {EMPTY}. Very wide view.")
P('E04a', "In a violent rainstorm {POOR}, an old man, a mother and three children, sit dry and safe under a huge overhanging rock and look out into the rain. Exactly five people. {NOHALO}. Medium view.")
P('E04b', "In a burning hot desert a tired woman with a child in her arms sits in the deep, cool shadow of a great rock, eyes closed. {TWO}. {NOHALO}. Medium-wide view.")
P('E06a', "On {MOUNT}, stands one very long, low table on green grass, laid with white linen, bread, grapes, figs, roast meat, clay bowls and jugs of dark wine; no one has sat down yet. {NOPEOPLE}. No glass, no metal cups, no chairs. Wide view.")
P('E06b', "On {MOUNT}: {NATIONS}, sit on the grass along both sides of one very long, low table, share bread and pass clay cups to one another with glad faces. {NOHALO}. Wide view.")
P('E06c', "Close view: dark-red wine is poured from a clay jug into a plain clay cup held by a brown hand; beside it another, lighter hand breaks bread. {HANDS}. Warm light.")
P('E07a', "A gigantic, dark-grey, thin cloth lies like a cloud over hills and valleys; at one edge it is lifted and tears, and golden light breaks in under it. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('E07b', "Close view of an old, brown-skinned woman who lifts a black mourning veil from her face with both hands and looks up into bright morning light, amazed. {ONE}. {SKYBG}. {NOHALO}.")
P('E08a', "On a rocky hillside in the first sunlight stands an open, empty rock tomb, its heavy square stone slab lying broken before it, white spring flowers in front. {EMPTY}. No cross. Wide view.", 'I')
P('E08b', "Close view of the face of a mother of about forty, one tear on her cheek, her eyes closed, and warm, golden light that rests on her wet cheek; she begins to smile. {ONE}. {FORMLESS}. {NOHALO}.")
P('E08c', "{NATIONS}, old and young, stand close together, their faces lifted, wet with tears and bright with joy, all lit by the same soft golden light from above. {FORMLESS}. {NOHALO}. Medium view.")
P('E09a', "A crowd of {JUD}, runs and dances with joy up a green slope toward the light, children in front, hands in the air. {NOHALO}. Medium-wide view.")
# ===== 26 the strong city
P('F01a', "{JERU}, shining in early sunlight above mist, its walls strong and whole. {NOPEOPLE}. Wide view from below.")
P('F02a', "Seen from inside: the two heavy cedar leaves of a great, plain, square city gate are pushed open by four men, and morning light and a long procession of {JUD}, stream in. {NOHALO}. Wide view.")
P('F03a', "An old man of Judah with a white beard sits quietly under a fig tree with folded hands and closed eyes, perfectly calm, while behind him a dark storm passes over the hills. {ONE}. {NOHALO}. Medium view.")
P('F03b', "A small, still mountain lake at evening, smooth as a mirror, in it the whole sky. {EMPTY}. Wide view.")
P('F04a', "One immense, solitary rock stands unmoved in a raging sea, waves break white at its foot, a strip of light behind it. {EMPTY}. Wide view.")
P('F19a', "Dawn over a wide field of old, grass-grown graves of earth and flat stones; dew shines like countless small lights on the grass. {EMPTY}. No crosses, no gravestones. Wide view.")
P('F19b', "Seen from behind: many people in clean, simple, cream linen clothes, men, women and children, rise from the grass of a wide hillside at sunrise, stretch out their arms and help one another up, all turned toward the rising sun. {NOHALO}. No wings. Wide view.")
P('F19c', "Close view: a young, living, brown hand comes up out of dark, crumbling earth between dewy blades of grass and opens to the morning sun. {HANDS}: exactly one hand.", 'I')
# ===== 28:16 the cornerstone, 29 the closed eyes and the open ones
P('G16a', "One great, perfectly squared block of pale golden limestone lies alone at the corner of a deep, fresh building trench on a hill, warm light on it; builders' ropes and a wooden mallet beside it. {NOPEOPLE}. {NOWRITE}. Medium view.")
P('G16b', "Close view: the rough, brown hand of a stonemason rests flat on the smooth upper face of a great squared stone. {HANDS}: exactly one hand. {NOWRITE}.")
P('G13a', "In {COURT}: a row of {RICHJ}, stands with lifted hands and moving lips, but their eyes look sideways at one another, bored; behind them the front of the temple with its two bronze pillars. {NOHALO}. Medium-wide view.")
P('G13b', "Close view of a bearded man of Judah of about forty with lifted hands, praying with his mouth, while his cold eyes look aside. {ONE}. {HALLBG}. {NOHALO}.")
P('G15a', "In a deep, dark cellar with rough stone walls four {RICHJ}, put their heads together over one small oil lamp and whisper. {FOUR}. {NOHALO}. {NOWRITE}. Medium view.")
P('G18a', "Close view of a blind man of about thirty with a brown beard, who opens clear, living brown eyes in wonder and lifts his hand before them, morning light on his face. {ONE}. {NOHALO}. {SKYBG}.")
P('G18b', "{ISAIAH}, sits on a stone bench and reads aloud from an open scroll; a deaf old man leans close with a hand behind his ear, and his face lights up. {TWO}. {NOWRITE}. {NOHALO}. {HILLBG}. Medium view.")
P('G19a', "{POOR}, men, women and children, dance in a ring on a stony hill at sunset with a small hand drum, laughing. {NOHALO}. Medium-wide view.")
# ===== 30 the way
P('H01a', "By lamplight in a palace room {RICHJ}, stand close round a table and press a seal ring into a lump of clay on a rolled papyrus. {NOWRITE}. {NOHALO}. {HALLBG}. Medium view.")
P('H02a', "{ENVOYS}, ride on donkeys, with camels loaded with chests behind them, through a red, stony desert toward the south. {NOHALO}. No writing. Wide view.")
P('H02b', "{ENVOYS}, bow deeply in a high Egyptian hall of plain, pale stone before a seated, clean-shaven Egyptian ruler in white pleated linen with a broad collar and a blue head cloth, who does not look at them. Exactly six people. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('H15a', "Close view of {ISAIAH}, speaking quietly, with great sorrow and love in his grey eyes, one open hand held out. {ONE}. {HALLBG}. {NOHALO}.")
P('H15b', "A shepherd of Judah sits quietly on a hillside at dusk among his resting sheep, his staff beside him, one lamb asleep against his knee. {ONE}. {NOHALO}. Wide, peaceful view.")
P('H16a', "Horsemen of Judah in blue-grey cloaks flee at full gallop through a narrow valley toward us, looking back over their shoulders; far behind them a dark mass of riders and dust. No stirrups. {NOBLOOD}. Wide view.")
P('H18a', "After the storm: soft, warm light breaks through torn clouds and rests on {JERU}, while rain still falls on the far hills. {FORMLESS}. {NOPEOPLE}. Wide view.")
P('H19a', "An old woman of Jerusalem in a brown dress sits weeping on a stone step, and a small girl wipes the tears from her cheek with the end of her own head scarf. {TWO}. {NOHALO}. Medium view.")
P('H19b', "At night a young man of Judah kneels alone on a flat roof under a great starry sky, his face lifted, calling out in prayer. {ONE}. {NOHALO}. Wide view.")
P('H21a', "Seen from behind: a lonely traveller with a staff stands at a place where a mountain path divides in two, his head turned a little, listening to something behind him. {ONE}. Morning mist. Wide view.")
P('H21b', "The same traveller, seen from behind, small, walks on along a narrow path in full, clear sunlight toward a wide green valley. {ONE}. Very wide view.")
P('H26a', "A full moon as bright as day stands over a silver land of hills, rivers and olive trees, every leaf shining. {EMPTY}. Very wide view.")
P('H26b', "Close view: careful hands of an old woman wind a clean strip of linen round the forearm of a young man. Only the two old hands and the young arm are in the frame, no faces. {NOBLOOD}.")
P('H26c', "{ISAIAH}, seen from behind, stands small on a high ridge before an immense sunrise that fills land and sky with gold, his mantle still. {ONE}. {NOHALO}. Very wide view.")
notes = ["Text: Isaiah 17:12-14; 19:23-25; 22:9-13; 24:1, 4-6, 19; 25:1, 4, 6-9; 26:1-4, 19; 28:16; 29:13, 15, 18-19; 30:1-2, 15-16, 18-19, 21, 26; one beat per verse, every verse whole, in the order of the book, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: the single oracles against Moab, Damascus, Cush, Egypt, Babylon, Edom, Arabia and Tyre (Isaiah 15-21 and 23), Isaiah's sign of walking stripped and barefoot (20), Shebna (22:15-25), most of chapters 24, 26-29 and the judgment on Assyria in 30:27-33. Isaiah 15-16 is not told.",
 "Speakers: IS Isaiah (all words outside quotation marks), G the LORD where the text quotes Him, PE the people, RI those who hide their plans (29:15).",
 "Still ids: A = Isaiah 17, B = 19, C = 22, D = 24, E = 25, F = 26, G = 28 and 29, H = 30, then verse and letter. Tags: T pictures the words of the verse, I inferred, D dramatized.",
 "No new sheets: ISAIAH is that of s06e03c, the temple that of s05e06c.",
 "These are pictures of the prophet's words, not of dated events. 17:14 is not tied to one enemy. 22:13 is spoken by the revellers. 25:6-8 and 26:19 are painted as the words say (feast, veil, tears, the dead rising); how and when is not decided, and no figure of the LORD is shown, only light. 28:16: only a stone is painted; its reading in 1 Peter 2:6 belongs to the letters. 24:5 the broken blank tablet stands for the broken covenant (I).",
 "Shots are laid with autoshots.py (paintings mode: no view over 6 seconds)."]
finish(ID, "He Will Swallow Up Death", "Isaiah 17-30 (selected oracles)", C, B, VO, notes, ["Every spoken word is Scripture: from Isaiah 17 to 30.", "Verses are selected.", "The imagery is artistic interpretation."], d['style'], takes=2)
