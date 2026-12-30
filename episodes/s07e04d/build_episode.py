#!/usr/bin/env python3
"""Builds episodes/s07e04d/episode.json (Nehemiah 13; Malachi 1-4, selected verses): the end of the Old Testament. Run from the repo root. New pictures by the free painter; some are borrowed."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's07e04d'; C = {}; a = L('s07e04b'); B = dict(a['blocks'])
B["MAL"] = "Malachi, a lean Judean prophet of about forty-five with burning dark eyes, long, dark, wind-blown hair and a full dark beard, in a rough, undyed wool tunic and a dark-grey mantle"
B["PRIE"] = "Judean priests, bearded men in ankle-length white linen robes with woven sashes and white head cloths"
VO = {"NE": "am_michael", "G": "bm_george -2", "PE": "am_echo", "ML": "am_eric"}
Q = {('NEH', 13, v): 'NE' for v in range(1, 32)}
Q.update({('MAL', c, v): 'G' for c in range(1, 5) for v in range(1, 20)}); Q.update({('MAL', 1, 2): ['G', 'PE', 'G', 'G'], ('MAL', 2, 14): 'PE', ('MAL', 2, 17): 'PE'})
beats([('NEH', 13, 4, 12), ('NEH', 13, 14, 19), ('NEH', 13, 23, 24), ('NEH', 13, 31, 31), ('MAL', 1, 1, 2), ('MAL', 1, 6, 6), ('MAL', 1, 8, 8), ('MAL', 1, 10, 11), ('MAL', 2, 10, 10), ('MAL', 2, 13, 14), ('MAL', 2, 17, 17), ('MAL', 3, 1, 3), ('MAL', 3, 6, 11), ('MAL', 3, 16, 18), ('MAL', 4, 1, 2), ('MAL', 4, 4, 6)], Q, main={'NEH': 'NE', 'MAL': 'ML'})
import author
for b in author._beats:
    if b['id'] == 'bmal3_16':
        for s in b['segs']: s['sp'] = 'N'
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
P('A04a', "An old, soft-faced high priest in white linen opens a storeroom door for a richly dressed foreign lord with a sly smile. Two men. Medium view.")
P('A05a', "Servants carry carpets, couches and chests of a rich lord into a big stone storeroom and push out the last grain jars. Medium-wide view.")
P('A05b', "Close view: a silver incense bowl lies thrown into a corner in the dust.")
P('A06a', "{NEH}, stands before a Persian king as on the stone reliefs of Persepolis, with a long, square-cut, curled black beard and a tall, fluted, cylindrical golden crown, and asks him for leave. Two men. Medium-wide view.")
P('A07a', "{NEH}, on a tired horse, with a small escort, sees {TOWNJ}, again on its hill at evening. Seen from behind. Wide view.")
P('A07b', "{NEH}, stands in the doorway of a storeroom furnished like a palace and cannot believe his eyes. One man. Medium view.")
P('A08a', "{NEH}, throws a carved chest out through a doorway; carpets, cushions and dishes fly into the court. One man. Low, dramatic view.")
P('A09a', "{PRIE}, sprinkle clear water in an empty stone room and carry bowls and grain jars back in. Medium-wide view.")
P('A10a', "A Levite singer in a worn white robe ploughs a stony field alone behind an ox; his small harp hangs on a tree. One man. Wide view.")
P('A11a', "{NEH}, stands before sitting nobles in rich mantles and asks them a question with a stretched-out arm; they look at the floor. Medium-wide view.")
P('A11b', "Singers in white linen come back through the gate with their harps on their backs. Medium view.")
P('A12a', "A line of farmers with baskets and jars fills the storerooms again. Wide view.")
P('A14a', "Night: {NEH}, kneels alone on a flat roof, his hands open to the stars. One man. Medium-wide view.")
P('A15a', "Men tread grapes in a stone winepress, purple juice to their knees, others load sacks on donkeys. Medium-wide view.")
P('A15b', "Through a city gate push donkeys loaded with wine jars, grapes and figs. Medium-wide view.")
P('A16a', "Traders from Tyre with oiled black beards and colourful striped robes sell silver fish from flat baskets in a street. Medium view.")
P('A17a', "Close view of {NEH}, angry and in pain, one hand lifted. One man.")
R('A18a', 's06e05c', 'A09a'); 
P('A19a', "Evening shadows: {NEH}, points, and strong servants push shut the two high cedar doors of a city gate. Medium-wide view.")
P('A23a', "A Judean man and his foreign wife in a bright, fringed dress stand at the door with their children. Medium view.")
P('A24a', "Two small children look up at an old Judean grandfather who speaks to them, and they do not understand him; he is sad. Three people. Medium view.")
P('A31a', "{NEH}, grown old and grey, stands alone on the new city wall at sunset and looks up to the sky. One man. Wide view.")

P('B01a', "{MAL}, stands before dawn on a stone stair above a silent town, his mantle blowing, and begins to speak. One man. Medium-wide view.")
R('B02a', 's02e03e', 'B04b'); P('B02b', "Close view of the bored, doubting face of a rich man of Judah who shrugs his shoulders. One man.")
P('B06a', "A young son of a farmer rises in respect before his old father, who comes in from the field. Two men. Medium view.")
P('B06b', "Two {PRIE}, yawn and lean lazily against the wall beside a neglected altar full of cold ash. Medium view.")
P('B08a', "A priest leads a thin, lame, blind sheep by a rope to a stone altar and turns his face away. One man, one sheep. Medium view.")
P('B08b', "A stern Persian governor as on the stone reliefs of Persepolis, with a square curled beard and a tall fluted cylindrical cap, looks with disgust at a sick sheep that is offered to him. Medium view.")
P('B10a', "Two tall, plain cedar doors stand half shut in a grey wind, dead leaves blow over the threshold. No people. Medium view.")
P('B11a', "The sun rises over the whole round earth, over islands, deserts, green coasts and snow mountains, and from everywhere thin white columns of incense rise into the light. No people. Very wide view.", 'I')
P('C10a', "Brothers and sisters of one family sit at one table with their backs turned to each other. Five people. Medium-wide view.")
P('C13a', "Old men lie weeping over the steps of a cold stone altar in the rain. Wide view.")
P('C14a', "A grey-haired wife stands alone at the door of her house with a bundle, and her husband walks away without looking back. Two people. Medium-wide view.")
P('C17a', "{MAL}, stands with folded arms before a circle of mocking men on a market place. Medium view.")
P('C17b', "A fat, laughing oppressor sits at a rich table, and a beggar outside at the window looks up questioningly to heaven. Medium-wide view.")
R('D01a', 's08e02a', 'A01a'); R('D01b', 's08e01d', 'L42b')
P('D02a', "A blazing white fire roars in the mouth of a clay smelting furnace, and people step back from it with their hands before their faces. Medium-wide view.")
P('D02b', "Close view: strong hands scrub a stained white linen cloth in clear, foaming water until it shines.")
P('D03a', "A silversmith sits bent over a clay crucible of liquid silver and waits patiently until his own face is mirrored in it. One man. Medium view.")
P('D06a', "One huge mountain stands unmoved under racing clouds and changing light. No people. Very wide view.")
P('D07a', "Seen from behind: a lost son with torn clothes stops on a long road and looks back to the small light of his father's house. One man. Wide view.")
P('D08a', "At night a man secretly takes sacks out of a full storeroom under his mantle. One man. Medium view.")
P('D09a', "A dry, brown field with thin, empty ears of grain, a farmer kneels in it and lets dust run through his fingers. One man. Wide view.")
P('D10a', "A farmer sets his last full basket down in a storeroom with a trusting face. One man. Medium view.")
P('D10b', "The clouds open like high windows, and warm golden rain pours down on a thirsty land that turns green under it. No people. Very wide view.", 'I')
P('D11a', "Close view: heavy, dark grapes on a healthy vine in the sun after rain, drops hanging on them.")
P('D16a', "At night a few poor people of Judah sit close together round one lamp in a small room and speak with one another in earnest. Medium view.")
P('D16b', "A great, old, open scroll without any writing lies in the middle of a golden light. No people. Close view.", 'I')
P('D17a', "Close view: a father lays his hand protectively round the head of his son who has worked beside him in the field. Two people.")
P('D18a', "Wheat and dry thorn bushes stand side by side in one field in the last sunlight. No people. Close, low view.")
P('E01a', "A wall of fire runs over a wide field of dry stubble at night. No people. Very wide view.", 'I')
P('E02a', "A tremendous golden sun rises, and its rays spread over the land like two mighty wings. No people. Very wide view.", 'I')
P('E02b', "Young brown calves leap out of an open stall into a green spring meadow full of flowers in the first sun. Wide view.")
R('E04a', 's03e03d', 'A15a')
R('E05a', 's06e01c', 'D37a'); R('E05b', 's08e02a', 'A02a')
P('E06a', "An old father and his grown son, who have not spoken for years, fall into each other's arms in a doorway. Two men. Medium view.")
P('E06b', "{MAL}, rolls up his scroll, ties it and walks away into the dusk, a small figure on a long road. One man, seen from behind. Very wide view.")
P('E06c', "Night over Judea: a small, dark, sleeping town on bare hills, no light in any window, an endless silent sky. No people. Very wide view.")
P('E06d', "Silent night over dark hills, and very low on the horizon one single clear star has appeared. No people. Very wide view.")
P('A18b', "Judean nobles in rich mantles stand with lowered heads in a city gate at evening, ashamed. Four men. Medium view.")
P('A19b', "Outside a tall, shut city gate traders with loaded donkeys sit on the ground in the moonlight and wait in vain. Medium-wide view.")
P('B10b', "Close view: grey ash and a few dead sparks on an old stone altar under a cold sky.")
P('B11b', "On a far southern coast dark-skinned families kneel on the sand at sunrise with small smoking clay bowls. Wide view.", 'I')
P('C14b', "Close view of an old wife's tired, dignified face, tears in her eyes, a thin bronze bracelet on her wrist. One woman.")
P('D07b', "Seen from behind: a father stands with wide open arms on a hill path, and far below someone begins to climb toward him. Very wide view.")
P('D11b', "A swarm of locusts turns away over a green valley with vineyards like a dark cloud that is driven off. No people. Wide view.")
P('E01b', "Close view: one dry stalk in flames, and behind it only red darkness.")

P('A06b', "Seen from far off: a small troop of riders crosses a wide, dry plain between two rivers toward the west. Very wide view.")
P('A10b', "Close view: a dusty little wooden harp hangs on the branch of an olive tree and moves in the wind.")
P('C10b', "Close view of a hand that draws back from the outstretched hand of a brother.")
P('C13b', "Close view of an old man of Judah who weeps with his forehead on cold, wet stone.")
P('D03b', "Close view: glowing liquid silver in a clay crucible, clear and still as a mirror, small red flames round it.")
P('D17b', "A small carved wooden box is opened, and in it on blue cloth lie shining precious stones. Close view.")

NOTES = ["Text: selected whole verses of Nehemiah 13 and Malachi 1-4, cut from the BSB by program; what is left out is left out whole, verse by verse.",
 "NE Nehemiah, who tells chapter 13 himself; ML Malachi; G the words of the LORD; PE the answers of the people; N the narrator (Malachi 3:16).",
 "3:1 and 4:5 are followed by pictures of John the Baptist and of the boy Jesus in the temple because the Gospels name John as this messenger (Matthew 11:10-14); they are borrowed from those films. God is never pictured: only light, fire and cloud.",
 "The last pictures stand for the roughly 400 years without a prophet before John: no word is spoken about them, because Scripture does not tell of them."]
finish(ID, "The Last Prophet", "Nehemiah 13; Malachi", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Nehemiah 13 and Malachi.", "After Malachi about 400 years pass before John the Baptist."], a['style'], takes=1)
json.dump({"letters": {"A": "bneh13_", "B": "bmal1_", "C": "bmal2_", "D": "bmal3_", "E": "bmal4_"}, "sort": True,
 "cues": {"tension": ["A08a", "B10a"], "swell": ["D10b", "E02a"], "strike": "E01a", "resolve": "E06d"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
