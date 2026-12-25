#!/usr/bin/env python3
"""Builds episodes/s06e05g/episode.json (Joel, Nahum, Habakkuk, Zephaniah, Obadiah: one short selection from each; a paintings unit: no clips). Run from the repo root."""
import sys, re; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e05g'; j = L('s06e05e'); t = L('s05e06c')
def ch(name, ref, voice, desc): return {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
C = {"JOEL": ch("Joel the prophet", "REF-JOEL", "bm_lewis", "Joel son of Pethuel, a lean, weather-worn Judean man of about fifty-five with dark olive-brown skin, a long, furrowed face with a crooked nose and deep-set, urgent brown eyes, cropped, stiff grey hair and a short, square, grey beard, wearing an ankle-length tunic of rust-red wool with a cord belt and a coarse, dark-grey mantle over one shoulder"),
 "NAHUM": ch("Nahum the prophet", "REF-NAHUM", "am_onyx", "Nahum the Elkoshite, a broad, heavy-boned Judean man of about forty-five with brown skin, a wide, stern face with a flat nose and heavy black brows, a bald, uncovered head and a thick, black, spade-shaped beard, wearing an ankle-length tunic of slate-grey wool with a wide leather belt and a dark-red mantle"),
 "HABAKKUK": ch("Habakkuk the prophet", "REF-HABAKKUK", "bm_daniel", "Habakkuk the prophet, a slight, thoughtful Judean man of about thirty-eight with olive-brown skin, a thin, sensitive face with a high forehead, a narrow nose and large, questioning dark eyes with shadows under them, short, straight dark-brown hair and a sparse, short brown beard, wearing an ankle-length tunic of undyed oat-coloured wool with a plain cloth belt and a moss-green mantle"),
 "ZEPHANIAH": ch("Zephaniah the prophet", "REF-ZEPHANIAH", "am_eric", "Zephaniah son of Cushi, a tall, noble-looking Judean man of about thirty with very dark brown skin, a fine, oval face with high cheekbones and calm, piercing black eyes, close-cropped, tightly curled black hair and a very short black beard, wearing an ankle-length tunic of deep ochre-yellow wool with a woven brown belt and a cream mantle"),
 "OBADIAH": ch("Obadiah the prophet", "REF-OBADIAH-PROPHET", "bm_fable -1", "Obadiah the prophet, an old, bent Judean man of about seventy with sun-browned, leathery skin, a small, sharp face with a hooked nose and one drooping eyelid over bright brown eyes, thin white hair tied under a faded blue head cloth and a wispy, long white beard, wearing an ankle-length tunic of faded blue wool, a patched brown mantle and leaning on a plain, straight stick"),
 "TEMPLE_P": t['characters']['TEMPLE_P']}
B = {k: j['blocks'][k] for k in ['EMPTY', 'FORMLESS', 'SHEETBG', 'JERU', 'JUDAH', 'BABSOL', 'PRIESTSJ', 'ELDERSJ', 'EXILESJ', 'SCROLLB']}
B.update({"HANDS": "Only hands and forearms are in the frame, no faces", "ONE": "Exactly one person in the picture, no one else", "TWO": "Exactly two people in the picture, no one else", "THREE": "Exactly three people in the picture, no one else",
 "NOHALO": "No halo, no rays and no glow around any person", "NOPEOPLE": "No people anywhere", "NOWRITE": "No writing, no letters, no signs and no pictures on anything", "NOBLOOD": "No blood, no wounds and no dead bodies", "GRAVE": "Every face is grave, the lips closed; nobody smiles",
 "HILLBG": "Behind there are only pale limestone hills with olive trees, far off and out of focus: no buildings",
 "SKYONLY": "Only sky fills the whole picture from edge to edge: no earth, no ground, no hills, nobody looks on",
 "LOCUSTS": "desert locusts, thick-bodied, yellow-brown, winged insects as long as a finger",
 "NINEVEH": "Nineveh, an immense city of tan mud brick and pale stone beside a broad brown river: very high, straight, crenellated walls, square gate towers and terraced palaces with flat roofs; no domes, no arches, no round columns",
 "ASSY": t['blocks'].get('ASSY') or L('s06e05a')['blocks']['ASSY'],
 "WTOWER": "the flat top of a square watchtower of pale stone with a low parapet, high above the land",
 "EDOM": "a mountain land of sheer, high, rose-red and ochre sandstone cliffs with deep, narrow clefts",
 "EDOMH": "simple square doorways and small windows cut straight into the cliff high up, like nests, without any carving, columns or facade",
 "EDOMITES": "men of Edom, red-bearded and dark-bearded men with red-brown skin in knee-length tunics of rust and ochre wool with striped cloaks"})
VO = {"G": "bm_george -2", "JL": C['JOEL']['voice'], "NA": C['NAHUM']['voice'], "HB": C['HABAKKUK']['voice'], "ZP": C['ZEPHANIAH']['voice'], "OB": C['OBADIAH']['voice'], "PE": "af_sarah", "EN": "am_liam"}
nw = 0
def V(book, chv, out, inside='G', start=False):      # one beat per verse; `out` speaks outside the quotation marks, `inside` within; start=True: the verse stands inside a quotation opened earlier
    global nw; c, v = chv; segs = []; q = start
    for p in re.split('([“”])', bsb.verse(book, c, v)):
        if p == '“': q = True
        elif p == '”': q = False
        elif p.strip(' —'): segs.append({"sp": inside if q else out, "text": p.strip()}); nw += len(p.split())
    author._beats.append({"id": f"b{book.lower()}{c}_{v:02d}", "ref": {"book": book, "ch": c, "v": [v, v]}, "segs": segs})
V('JOL', (1, 1), 'N')
for v in (2, 3, 4, 12): V('JOL', (1, v), 'JL')
for v in (1, 2, 12, 13): V('JOL', (2, v), 'JL')
for v in (25, 28, 29, 32): V('JOL', (2, v), 'JL', start=True)
V('NAM', (1, 1), 'N')
for v in (3, 5, 6, 7, 8, 15): V('NAM', (1, v), 'NA')
for v in (18, 19): V('NAM', (3, v), 'NA')
V('HAB', (1, 1), 'N')
V('HAB', (1, 2), 'HB', 'HB'); V('HAB', (1, 3), 'HB'); V('HAB', (1, 5), 'HB'); V('HAB', (1, 6), 'HB', start=True)
V('HAB', (2, 1), 'HB'); V('HAB', (2, 2), 'HB')
for v in (3, 4, 14): V('HAB', (2, v), 'HB', start=True)
V('HAB', (2, 20), 'HB')
for v in (17, 18, 19): V('HAB', (3, v), 'HB')
V('ZEP', (1, 1), 'N')
for v in (14, 15): V('ZEP', (1, v), 'ZP', start=True)
V('ZEP', (2, 3), 'ZP')
for v in (14, 15): V('ZEP', (3, v), 'ZP')
V('ZEP', (3, 16), 'ZP', 'PE'); V('ZEP', (3, 17), 'ZP', 'PE', start=True)
V('OBA', (1, 1), 'N', 'EN'); V('OBA', (1, 3), 'OB', start=True); V('OBA', (1, 4), 'OB', start=True)
for v in (10, 11, 12, 15, 17): V('OBA', (1, v), 'OB', start=True)
V('OBA', (1, 21), 'OB')
print(len(author._beats), 'beats', nw, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
sheet = " On the left the whole figure from the hair of the head down to the feet stands completely inside the picture, on the right a head-and-shoulders portrait of the same person. {SHEETBG}."
for k in list(C)[:5]: REF(C[k]['ref'][5:-4], "Character reference sheet of {" + k + "}, standing, his lips closed." + sheet)
# ===== JOEL (J = chapter 1, K = chapter 2)
P('J01a', "{JOEL}, stands alone at dawn on a stony field terrace, his head lifted, listening. {ONE}. {FORMLESS}. {NOHALO}. {HILLBG}. Medium view.")
P('J02a', "{JOEL}, on the left speaks urgently to a half circle of six {ELDERSJ}, who sit on stones under an old oak and look at him, dismayed. {GRAVE}. Medium-wide view.")
P('J03a', "By the light of a small hearth fire an old Judean grandfather with a white beard tells a story to four children who sit close round him on the earth floor, wide-eyed. Exactly five people. Medium view.")
P('J04a', "A sky over green vineyards and wheat fields goes dark on one side: an immense, brown, living cloud of insects comes over the hills. {EMPTY}. Very wide view.")
P('J04b', "Very close view: {LOCUSTS}, cover one green ear of wheat and one half-eaten vine leaf completely; the insects fill the picture from edge to edge. {NOPEOPLE}.")
P('J04c', "A field after the swarm: bare, gnawed stalks, bare earth, not one green leaf left to the horizon; a few last {LOCUSTS}, on a stone in front. {EMPTY}. Wide view.")
P('J12a', "A dead orchard: a fig tree with white, peeled branches, a withered vine on a terrace wall, a brown date palm; dry leaves on cracked ground under a white sky. {EMPTY}. Wide view.")
P('K01a', "A watchman of Judah in a brown tunic stands on a city wall of pale stone and blows a long, curved ram's horn, his cheeks full, against a dark, stormy sky. {ONE}. Seen from the side and from below. Medium view.")
P('K01b', "In a street of flat-roofed stone houses {JUDAH}, stop in the middle of their work and look up in fright. {GRAVE}. {NOBLOOD}. Medium-wide view.")
P('K02a', "Black clouds roll over a mountain land at daybreak and only one thin, pale line of light lies on the farthest ridge. {EMPTY}. No sun disc. Very wide view.")
P('K02b', "Along a whole chain of dark mountains an army without number comes on in long lines, tiny and close as grains of sand, like a shadow that spreads over the ridges. Seen from very far away. {NOBLOOD}. Very wide view.")
P('K12a', "{JUDAH}, men, women and children in coarse, dark sackcloth sit on the ground with bowed heads and ashes on their hair in a wide, paved court. {GRAVE}. {NOBLOOD}. Medium-wide view.")
P('K13a', "Close view: two rough hands that had begun to tear the neckline of a brown wool tunic have let go of the cloth and lie open, one on the other, over the heart. {HANDS}: exactly two hands.")
P('K13b', "A Judean father of about forty in a cream tunic runs down a path with open arms toward his ragged, grown son of about twenty, who comes home with bowed head. {TWO}. Evening light. {HILLBG}. Medium view.", 'D')
P('K25a', "The same terraced land in full harvest: golden wheat, heavy dark grapes, green fig trees, sheaves standing in the sun. {EMPTY}. Very wide view.")
P('K28a', "A great, soft, warm wind of golden light comes down over a land full of people of every age, who stand on hills and roofs and lift their faces. {FORMLESS}. {NOHALO}. No sun disc. Very wide view.")
P('K28b', "A Judean girl of about fourteen in a grey-blue dress and her brother of about sixteen in a cream tunic stand on a flat roof at dusk and speak with shining joy to the people in the lane below. {TWO}. {NOHALO}. Medium view.")
P('K28c', "A very old Judean man with a white beard sleeps under a fig tree, his face full of peace, a soft golden light on him. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('K29a', "In a kitchen yard a Judean servant woman of about forty with a water jar and an old manservant with a load of wood stand still and look up, their tired faces lit by soft golden light from above. {TWO}. {FORMLESS}. {NOHALO}. Medium view.")
P('K32a', "Night and storm: one single man in a grey tunic kneels on a bare hill and calls upward with open hands, and one calm, clear opening of light stands in the clouds before him. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('K32b', "{JERU}, quiet and safe in the first morning light, while black storm clouds draw off behind it. {EMPTY}. Very wide view.")
# ===== NAHUM (N = 1, O = 3)
P('N01a', "{NAHUM}, stands on a high rock, his mantle wrapped round him, and looks far into the distance to the north, his face dark. {ONE}. {NOHALO}. Stormy evening sky. Medium view.")
P('N01b', "{NINEVEH}, in hard afternoon light, proud and endless, boats on the river before its walls. {NOWRITE}. Very wide view.")
P('N03a', "A gigantic, slowly turning storm of dark cloud stands over a wide plain, dust whirling below it, one soft golden brightness deep inside it. {FORMLESS}. {EMPTY}. Very wide view.")
P('N05a', "A mountain range breaks and slides: rocks and earth pour down a steep slope into a valley under a yellow-grey sky. {EMPTY}. Very wide view.")
P('N06a', "Glowing fire runs along a dark ridge, and a huge rock splits in two before it. {EMPTY}. No volcano, no crater, no lava. Wide view.")
P('N07a', "A small Judean family, a father, a mother and a child, sits safe and dry under a mighty overhanging rock while a storm of rain beats down outside. {THREE}. Warm light on their faces. {NOHALO}. Medium view.")
P('N08a', "A broad, brown flood breaks through a gap in the high mud-brick wall of {NINEVEH}, and pours into its streets. {NOPEOPLE}. {NOBLOOD}. Wide view.")
P('N15b', "A young Judean messenger in a short cream tunic comes running over a mountain ridge at sunrise, one arm raised, calling. {ONE}. {NOHALO}. Far below, small, {JERU}. Wide view.")
P('O18a', "Night in a huge hall of dark stone: an Assyrian king with a long, square, curled black beard and a tall, cone-shaped hat sleeps sunk down on his high seat, and round him lie sleeping officers beside fallen cups. {NOWRITE}. {NOBLOOD}. Medium-wide view.")
P('O19a', "The ruins of a once enormous city: long, broken mud-brick walls half buried in sand and thistles, one fallen gate tower, a fox in the empty street. {EMPTY}. Evening light. Very wide view.")
P('O19b', "On a road people of many lands, a dark-skinned man in white, a Judean woman with a head scarf, a bearded trader in green, stop, hear the news of a messenger and clap their hands. Medium view.")
# ===== HABAKKUK (H = 1, I = 2, L = 3)
P('H01a', "{HABAKKUK}, sits alone at night by a tiny, flat, open clay lamp in a bare stone room, both hands at his temples, his eyes wide open. {ONE}. {NOHALO}. Medium view.")
P('H02a', "{HABAKKUK}, stands in a dark, empty lane, his face and both open hands lifted to a silent, black sky, crying out. {ONE}. {NOHALO}. Medium view.")
P('H02b', "Through a doorway, half in shadow: two strong men in fine robes push an old Judean man in a patched tunic roughly out of his own house and hold his bundle. {THREE}. {NOBLOOD}. {GRAVE}. Medium view.")
P('H03a', "In a town square a rich judge in a dark-green robe takes a leather bag under the table from a fat man in purple, while a poor widow in grey stands before him unheard. {THREE}. {NOWRITE}. Medium view.")
P('H05a', "{HABAKKUK}, seen from behind, stands on a ridge and looks out, stunned, over a wide land in which many far cities smoke. {ONE}. {NOBLOOD}. Very wide view.")
P('H06a', "An endless army of {BABSOL}, marches out of a red dust haze straight toward us, shield beside shield, horsemen at its sides. {NOBLOOD}. Wide view.")
P('I01a', "{HABAKKUK}, stands on {WTOWER}, wrapped in his moss-green mantle, both hands on the parapet, and waits, looking into the grey dawn. {ONE}. {NOHALO}. Medium-wide view from the side.")
P('I02a', "{HABAKKUK}, kneels on the tower floor and presses a stylus into one of two flat, blank tablets of pale, wet clay. {ONE}. {NOWRITE}. {NOHALO}. Seen from the side. Medium view.")
P('I03a', "Close view of {HABAKKUK}, at night on the tower, patient, a small lamp's light on one side of his face, his eyes on the horizon. {ONE}. {NOHALO}. Dark blue night sky behind him.")
P('I04a', "A swollen, proud king in a gold-embroidered dark-red robe with a square black beard sits high on a throne above heaps of treasure, his chin lifted, alone in a cold, dark hall. {ONE}. {NOWRITE}. Medium view.")
P('I04b', "A plain Judean man of about forty in a patched brown tunic walks alone with a small lamp along a narrow path through deep darkness, calm and upright. {ONE}. {NOHALO}. Wide view.")
P('I14a', "The whole earth from a great height: seas, coasts, mountains and plains lie under one wide, soft, golden light that fills every valley as water fills the sea. {EMPTY}. {FORMLESS}. No sun disc. Very wide view.")
P('I20a', "{TEMPLE_P}, in deep, still evening light, not one person in its wide court, no wind, no smoke. {EMPTY}. Wide view.")
P('I20b', "A great crowd of {JUDAH}, stands in complete silence before dawn, all heads bowed, no one moves. {GRAVE}. {NOHALO}. Medium-wide view.")
P('L17a', "A bare fig tree without a bud beside a withered vine on a terrace, grey winter light. {EMPTY}. Medium-wide view.")
P('L17b', "An empty sheepfold of field stones with its gap standing open and an empty wooden manger beside it, dry straw blowing over the ground. {EMPTY}. Medium-wide view.")
P('L18a', "Between the bare fig tree and the empty fold {HABAKKUK}, stands with lifted face and open arms, a deep, quiet joy on his thin face, warm light on him. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('L19a', "A slender brown deer stands sure-footed high on a narrow crag above deep valleys in the golden morning. One single deer. {NOPEOPLE}. Wide view.")
P('L19b', "{HABAKKUK}, small, walks along the crest of a high mountain ridge into the morning light. Seen from behind. {ONE}. {NOHALO}. Very wide view.")
# ===== ZEPHANIAH (Y = 1, Z = 2 and 3)
P('Y01a', "{ZEPHANIAH}, stands in a gateway of plain pale stone in Jerusalem, one hand on the wall, his eyes on the people who pass by. {NOHALO}. {NOWRITE}. Medium view.")
P('Y14a', "{SKYONLY}: a wall of black cloud rushes on from the right and swallows the last light. Very wide view.")
P('Y14b', "Close view of a strong, bearded warrior of about forty in a leather corselet, his mouth open in a bitter cry, his spear fallen from his hand. {ONE}. {NOBLOOD}. Dark sky behind him.")
P('Y15a', "{JERU}, under a sky of heavy, black clouds, all its colours gone, dust blowing through its open gate. {EMPTY}. Very wide view.")
P('Z03a', "Simple country people of {JUDAH}, kneel quietly together on a hillside before a dark sky, close to each other, sheltered under one great, old oak. {GRAVE}. {NOHALO}. Medium-wide view.")
P('Z14a', "{JUDAH}, women with hand drums of wood and hide, men and children, sing with all their hearts in a wide, sunny street. Medium-wide view.")
P('Z14b', "Close view of a Judean woman of about thirty-five with a linen head scarf, singing with shining eyes, a small child on her arm who laughs. {TWO}. {NOHALO}. Eyes quite natural.")
P('Z15a', "From the city wall two watchmen in brown tunics see a dark army far away turn round and withdraw over the hills; morning breaks. {TWO}. Seen from behind. Wide view.")
P('Z16a', "Close view: a strong hand takes hold of a tired, hanging hand and lifts it gently. {HANDS}: exactly two hands. Warm light.", 'I')
P('Z17a', "A sleeping child of about four lies on its mother's lap at evening; she bends over it and sings softly. {TWO}. {NOHALO}. Warm, low light. Medium-close view.", 'I')
P('Z17b', "Soft, golden morning light lies over the flat roofs and terraces of {JERU}, and fills every street with quiet warmth. {FORMLESS}. {EMPTY}. No sun disc. Wide view.")
# ===== OBADIAH (X)
P('X01a', "{OBADIAH}, sits on a rock at the edge of the desert, leaning on his stick, and looks across a deep valley at far, red mountains. {ONE}. {NOHALO}. Medium-wide view.")
P('X03a', "{EDOM}. High up in the rock face {EDOMH}. A few tiny men look down from there. Very wide view from below.")
P('X03b', "Close view of a proud, red-bearded Edomite chief of about fifty in a striped rust cloak, leaning on the sill of a rock window high above the valley, looking down scornfully. {ONE}.")
P('X04a', "An eagle sits on its nest at the very top of a red crag under a sky full of stars. One single eagle. {NOPEOPLE}. Wide view.")
P('X10a', "Two brothers in shepherd's clothes stand apart on a stony hill: a red-haired, bearded man turns his back on a dark-haired, bearded man who reaches out a hand to him. {TWO}. {GRAVE}. Medium view.")
P('X11a', "In the foreground {EDOMITES}, four of them, stand with folded arms on a hill, seen from behind, and only watch while far below smoke rises from {JERU}. {NOBLOOD}. Wide view.")
P('X12a', "Two {EDOMITES}, stand at the roadside and point and laugh at a line of {EXILESJ}, who are led past. {NOBLOOD}. Medium view.")
P('X15a', "Dark clouds gather over the red mountains, and one empty rock doorway high in the cliff stands open and black. {EMPTY}. Wide view.")
P('X17a', "{JERU}, on its hill, clear and quiet after rain, families with bundles come up the road toward its open gate. Seen from behind them. Wide view.")
P('X21a', "{SKYONLY}: wide, golden-white morning brightness spreads evenly over all the clouds. {FORMLESS}. No sun disc, no rays. Very wide view.")
P('X21b', "The city on the hill and the far red mountains lie together under one single, wide, peaceful, golden sky. {EMPTY}. No sun disc. Very wide view.")
notes = ["Text: Joel 1:1-4, 12; 2:1-2, 12-13, 25, 28-29, 32; Nahum 1:1, 3, 5-8, 15; 3:18-19; Habakkuk 1:1-3, 5-6; 2:1-4, 14, 20; 3:17-19; Zephaniah 1:1, 14-15; 2:3; 3:14-17; Obadiah 1:1, 3-4, 10-12, 15, 17, 21. One beat per verse, every verse whole, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "This is one short selection from each of five short books, as the story spine asks; everything not listed is LEFT OUT, among it the nations' judgment of Joel 3, the fall of Nineveh in Nahum 2, the five woes and most of the hymn of Habakkuk, the oracles on the nations in Zephaniah 2, and Obadiah 1:5-9, 13-14, 16, 18-20.",
 "DECISION: the date of Joel is uncertain and the book names no king; that of Obadiah is disputed. The film does not date them: the order Joel, Nahum, Habakkuk, Zephaniah, Obadiah is that of the story spine, with Obadiah last because 1:11 looks back on foreigners in the gate of Jerusalem. Only Zephaniah's date (the days of Josiah, 1:1) is spoken.",
 "Speakers: N narrator (the headings), JL Joel, NA Nahum, HB Habakkuk, ZP Zephaniah, OB Obadiah, G the LORD, EN the envoy of Obadiah 1:1, PE what will be said to Jerusalem (Zephaniah 3:16-17). In Joel 2:25-32, Zephaniah 1:14-15 and most of Obadiah the BSB's quotation marks make the LORD the speaker.",
 "Still ids: J and K = Joel 1 and 2, N and O = Nahum 1 and 3, H, I and L = Habakkuk 1, 2 and 3, Y and Z = Zephaniah 1 and 2-3, X = Obadiah, then verse and letter (Z03a is 2:3). Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-JOEL, REF-NAHUM, REF-HABAKKUK, REF-ZEPHANIAH, REF-OBADIAH-PROPHET (not the steward Obadiah of 1 Kings 18). The Bible describes none of them; their looks are I.",
 "Images of speech are painted as images: the locusts are painted as insects and the army of 2:2 as an army, without deciding whether Joel means one or two things; the storm of Nahum 1:3 as weather; God only as light. Nahum 3:18: the sleeping king and officers. No killing and no dead are shown.",
 "Shots are laid with autoshots.py (paintings mode: no view over 6 seconds)."]
style = j['style'].replace("Jerusalem and Babylon in the time of the prophet Jeremiah, about two thousand six hundred years ago", "Judah and its neighbours in the time of the prophets, more than two thousand five hundred years ago"); assert 'neighbours' in style
finish(ID, "The Day of the LORD", "Joel, Nahum, Habakkuk, Zephaniah, Obadiah (selections)", C, B, VO, notes, ["Every spoken word is Scripture: verses from Joel, Nahum, Habakkuk, Zephaniah and Obadiah.", "The imagery is artistic interpretation."], style, takes=2)
lay = {'J': 'bjol1_', 'K': 'bjol2_', 'N': 'bnam1_', 'O': 'bnam3_', 'H': 'bhab1_', 'I': 'bhab2_', 'L': 'bhab3_', 'Y': 'bzep1_', 'Z': 'bzep3_', 'X': 'boba1_'}
have = {('bzep2_03' if s['id'] == 'Z03a' else lay[s['id'][0]] + s['id'][1:3]) for s in author._stills if s['tag'] != 'REF'}; ids = {b['id'] for b in author._beats}; print('beats without picture', sorted(ids - have), 'pictures without beat', sorted(have - ids))
json.dump({"letters": lay, "beat_of": {"Z03a": "bzep2_03"}, "cues": {"tension": ["H05a", "I01a"], "swell": ["Z14a", "Z17b"], "strike": None, "resolve": "L18a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1) if not __import__('os').path.exists(f'episodes/{ID}/layout.json') else None
