#!/usr/bin/env python3
"""Builds episodes/s03e04d/episode.json (Leviticus 16-27, selected). Run from the repo root. PAINTINGS unit: no clips.
The tent and its furniture (TABT, BRA, HOLY, VEIL, MOSTHOLY) come from s03e04a word for word, the helpers CENSER, BASIN, COURT, TENTM, CAMPT from s03e04c."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e04d'; a = L('s03e03c'); t4 = L('s03e04a'); g = L('s03e04c')
C = {k: {**t4['characters'][k], 'voice': ''} for k in ['MOSES', 'AARON', 'ARK', 'TABT', 'BRA']}
C['AARON_L'] = {"name": "Aaron in the plain linen of the Day of Atonement", "ref": "refs/REF-AARON-LINEN.jpg", "voice": "",
  "desc": C['AARON']['desc'].split(', wearing')[0] + ", wearing only plain white linen, as on the Day of Atonement: an ankle-length, long-sleeved tunic of plain white linen, a plain white linen sash tied round his waist and a close-wound, plain white linen turban, with bare feet; no gold, no colours, no jewels, no breastpiece"}
B = {k: t4['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'HEBREWS', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'VEIL', 'MOSTHOLY', 'COURTBG']}
B.update({k: g['blocks'][k] for k in ['CROWD', 'CENSER', 'BASIN', 'NOGORE', 'COURT', 'CAMPT', 'TENTBG', 'TENTM', 'FOUR', 'NOSMILE']})
B.update({
 "GOAT": "a male goat with short, rough, black-brown hair and two curved horns",
 "GUIDE": "a lean, sunburnt Israelite man of about thirty-five with a narrow face, black hair and a thin black beard, in a knee-length tunic of plain brown wool with a rope belt and sandals",
 "WASTE": "a bare, waterless desert of pale gravel and jagged red-brown hills without one tree or bush",
 "LAND": "the hill country of Canaan: gentle hills with stone terraces, pale limestone and scattered olive trees",
 "LANDFOLK": "Israelites: men with warm olive-brown skin, dark hair and full dark beards in knee-length wool tunics of cream, brown and grey, and women in ankle-length, long-sleeved wool dresses of dull red, brown and grey-blue with plain linen head scarves",
 "FOREIGNER": "a foreigner, a tall, dark brown-skinned man of about thirty-five with a short, close beard and a shaven head, in a striped, knee-length tunic of rust-red and cream wool",
 "NOBLOW": "No one is struck, no stone is in the air, no wound and no blood",
 "BLASPH": "a wiry man of about twenty-five with reddish-brown skin, close-cropped black hair and a short black chin beard, in a sleeveless, knee-length tunic of dull green wool",
})
VO = {"G": "bm_george -2"}
sel = {16: [1, 2, 4, 7, 8, 9, 10, 11, 12, 13, 14, 20, 21, 22, 29, 30, 34], 17: [11], 19: [1, 2, 9, 10, 11, 13, 14, 15, 17, 18, 32, 33, 34, 35, 36], 23: [1, 2, 5, 6, 33, 34, 40, 42, 43],
       24: [10, 11, 12, 13, 14, 23], 25: [8, 9, 10], 26: [3, 4, 6, 11, 12, 13, 14, 15, 16, 17, 32, 33, 40, 41, 42, 44, 45, 46]}
words = 0; inq = False
for ch in range(16, 28):      # the quotation marks are followed through every verse of the chapters, so a verse taken from the middle of a speech keeps its speaker
    v = 1
    while True:
        try: t = bsb.verse('LEV', ch, v)
        except Exception: break
        if not t: break
        segs = []
        for part in re.split('([“”])', t):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif part.strip(): segs.append({"sp": 'G' if inq else 'N', "text": part.strip()})
        if v in sel.get(ch, []):
            author._beats.append({"id": f"blev{ch}_{v:02d}", "ref": {"book": "LEV", "ch": ch, "v": [v, v]}, "segs": segs}); words += len(t.split())
        v += 1
    if ch not in (25,): assert not inq, ('quotation open at the end of chapter', ch)
print(len(author._beats), 'beats', words, 'words')
_reuse = []
def R(ch, v, unit, still, tag='T'):       # a picture that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still)
    n = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); _reuse.append({"id": f"R{ch}{v:02d}{'abcdef'[n]}", "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": None, "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)      # paintings unit: no clips at all

REF('REF-AARON-LINEN', "Character reference sheet of {AARON_L}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same plain white linen both times. His hands are empty, his lips are closed. {SHEETBG}.", ['AARON'])

# ===== A: Leviticus 16, the Day of Atonement
P('A01a', "Close view: two shallow bronze fire pans with straight handles lie cold and abandoned on trodden earth, grey ash spilled out of them, a thin thread of smoke still rising. {NOPEOPLE}. {NOWRITE}.")
P('A01b', "{AARON}, sits bowed on the ground before a dark tent, silent in grief, his hands open on his knees, and {MOSES}, stands beside him with one hand on his shoulder. {TWO}. {TENTBG}. {NOSMILE}. Medium view.", 'I')
P('A02a', "{MOSES}, stands alone at dusk before one high curtain woven in blue, purple and scarlet and listens with lifted face; a clear golden light shines out through the narrow gap at the curtain's edge onto him. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('A02b', "In a dim, golden chamber hangs {VEIL}; along the floor under its lower edge runs one thin line of clear light. {NOPEOPLE}. {NOWRITE}. Wide view, straight from the front.")
P('A02c', "{ARK}, stands alone in {MOSTHOLY}. Above the lid, in the empty space between the two small golden cherubim, hangs a low, soft, bright cloud. {FORMLESS}. {NOPEOPLE}. Medium-wide view.")
P('A04a', "{AARON_L}, but still without his turban, his head bare, bends over {BASIN}, and pours water with both hands over his forearms, serious and quiet. {ONE}. {COURTBG}. Medium view.")
P('A04b', "{AARON_L}, stands upright and winds the last end of the plain white linen turban fast with both hands, his eyes lowered. Behind him, over a wooden rail, hang the blue robe and the colourful, gold-woven garments he has laid aside. {ONE}. {TENTBG}. Medium view.", 'I')
P('A07a', "{AARON_L}, leads two goats on short ropes, one on each side of him, each {GOAT}, both quite alike, toward us over trodden earth. Exactly two goats and one man. {COURTBG}. Medium-wide view.")
P('A08a', "Close view: two old hands open and let two small, flat, pale stones fall onto the earth; left and right at the edges of the picture stand the front legs of two dark goats. {HANDS}: exactly two hands, exactly two stones. {NOWRITE}.", 'I')
P('A09a', "{AARON_L}, stands with one hand laid on the head of {GOAT}, before {BRA}, on which a fire burns. Exactly one man and one goat. {NOGORE}. {COURTBG}. Medium view.")
P('A10a', "{GOAT}, stands alone and alive on trodden earth, a short rope round its neck, and looks back over its shoulder at us; far behind it an opening in a white linen wall shows the empty, sunlit desert. Exactly one goat. {NOPEOPLE}. Medium view.")
P('A11a', "{AARON_L}, lays both hands with his whole weight on the head of a strong young red-brown bull that stands before him, his eyes closed, praying for himself and his house. Exactly one man and one bull. {NOGORE}. {COURTBG}. Medium view.")
P('A12a', "Close view: a hand with bronze tongs lays glowing red coals into {CENSER}, held low over the fire of a square bronze altar. {HANDS}. Sparks and warm light.")
P('A12b', "Close view: two old, wrinkled hands in white linen sleeves, held together like a bowl, are heaped full of fine, pale-golden incense powder. {HANDS}: exactly two hands. Dark background.")
P('A12c', "{AARON_L}, seen from behind, a smoking, shallow bronze fire pan in his right hand, lifts the edge of {VEIL}, with his left hand and steps into the darkness behind it. {ONE}. Low golden light. Medium-wide view.")
P('A13a', "In {MOSTHOLY}: thick, pale, rolling clouds of incense rise from a bronze fire pan on the floor and cover {ARK}, so that only the tips of the golden cherubim wings and one gleam of gold still show through the smoke. {NOPEOPLE}. Medium-wide view.")
P('A14a', "Close view: one old hand in a white linen sleeve holds a small bronze bowl, the other dips the tip of one finger into the dark red that covers its bottom. {HANDS}: exactly two hands. No drops, nothing spilled. Smoke and dim golden light.")
P('A14b', "In {MOSTHOLY}, half hidden in pale smoke, stands {AARON_L}, small and bowed before {ARK}, his right hand stretched out toward it, trembling with awe. {ONE}. {NOHALO}. Wide view.")
P('A20a', "{AARON_L}, comes out of the entrance of {TENTM}, between the drawn curtains into the daylight, pale and moved; smoke clings to his white linen. {ONE}. Medium view.")
P('A20b', "{CROWD}, stands before a white linen wall and waits in deep silence, many with folded hands, all looking the same way, to the left. {NOSMILE}. Medium-wide view.", 'I')
P('A21a', "{AARON_L}, lays both his hands on the head of {GOAT}, and speaks over it with closed eyes, tears on his cheeks. Exactly one man and one goat. {NOGORE}. {COURTBG}. Medium-close view.")
P('A21b', "Close view of three {HEBREWS}, an old man, a woman and a young man, who hear their own sins named: heads bowed, one hand before the eyes, one on the breast. {THREE}. {NOSMILE}. Dark, plain background.", 'I')
P('A21c', "{AARON_L}, on the left, puts the end of a rope into the hand of {GUIDE}, on the right; between them stands {GOAT}, on the rope. Exactly two men and one goat. {COURTBG}. Medium view.")
P('A22a', "{GUIDE}, walks away from us and leads {GOAT}, on a rope into {WASTE}; the two are small under a huge, hot sky. Exactly one man and one goat. No tents. Wide view.")
P('A22b', "In {WASTE}: {GUIDE}, stands on the left with the empty rope in his hand and looks on as {GOAT}, free, without any rope, walks away from him to the right. Exactly one man and one goat. Medium-wide view.")
P('A22c', "{WASTE}, seen from high above in the last light, and in the middle of the immense emptiness, tiny as a grain, one single dark goat with a long shadow, going away. Exactly one goat. {NOPEOPLE}. Very wide view.")
P('A29a', "{CAMPT}, quite still in the middle of the day: before the tents {HEBREWS}, sit on the ground without work, fasting, their heads lowered; tools, millstones and cooking pots stand unused; no fire burns. {NOSMILE}. Wide view.")
P('A29b', "{FOREIGNER}, and an old, white-bearded Israelite man in a cream wool tunic sit side by side on the bare ground before a tent, both with bowed heads and empty hands, both fasting. {TWO}. {TENTBG}. Medium view.")
P('A30a', "Close view of an Israelite woman of about forty with a plain linen head scarf, her face wet with tears and lifted into the clear light, as if a great weight had been taken from her. {ONE}. {NOHALO}. {TENTBG}.")
P('A30b', "Close view: two cupped hands hold clear water that runs down through the fingers in bright drops into a dark bowl; everything soiled has been washed off. {HANDS}: exactly two hands.", 'I')
P('A34a', "{TABT}. Evening after the great day: a thin, straight column of smoke rises from the altar, and long shadows lie over the empty court. {NOPEOPLE}. Wide view.")
P('A34b', "{AARON_L}, and {MOSES}, stand side by side in the evening light and look out silently over the camp in front of them, which we do not see; peace lies on both old faces. {TWO}. {COURTBG}. Medium view.", 'I')

# ===== K: 17:11
P('K11a', "Close view: the tip of one old finger touches the upright horn at the corner of a square bronze altar and leaves a small, dark red mark on the bronze. {HANDS}: exactly one hand, in a white linen sleeve. No drops. Fire glows behind.")
P('K11b', "A young {HEBREWS}, one man only, kneels and holds a white lamb close in his arms, his cheek against its head, sorrow and gratitude in his face. Exactly one man and one lamb. {NOGORE}. {COURTBG}. Medium-close view.".replace('A young {HEBREWS}, one man only,', 'An Israelite man of about thirty with a short dark beard, in a knee-length tunic of cream wool,'), 'I')

# ===== B: chapter 19, be holy
P('B01a', "{MOSES}, stands on a low rock and speaks with one lifted, open hand to {CROWD}, who fill the ground before him; bare red-brown mountains behind. Medium-wide view.")
P('B02a', "Close view of {MOSES}, speaking with deep seriousness, a clear, soft light on his face. {ONE}. {NOHALO}. Behind him there is only dark mountain rock, out of focus.")
P('B09a', "Harvest in {LAND}: a bearded farmer with a bronze sickle stops before the last strip of ripe barley at the edge of his field and holds back his young son with one hand: this strip is left standing. {TWO}. Warm evening light. Medium-wide view.")
P('B10a', "In a vineyard in {LAND}, a poor widow in a patched grey dress and {FOREIGNER}, pick the last bunches of dark grapes that were left on the vines; the owner walks away behind them with his full basket and does not look back. {THREE}. Medium view.")
P('B11a', "Night in a simple house: a man of about forty with a dark beard has his hand already on a neighbour's small leather purse on a shelf and stops, ashamed, his eyes on the sleeping owner under a blanket. {TWO}. Moonlight. Medium view.", 'I')
P('B13a', "At sunset, before a field wall, a farmer with a grey beard counts small, irregular pieces of silver into the open hand of a tired, dusty day labourer, who closes his eyes in relief. {TWO}. Medium-close view.")
P('B14a', "On a stony path an old, blind man with a long stick feels his way forward; a boy of about twelve runs ahead and quickly lifts a big stone out of his way. {TWO}. {LAND}. Medium view.")
P('B15a', "At a plain town gate of rough stone an old judge with a white beard sits on a stone bench and listens with the same calm eyes to two men who stand before him side by side: one rich, in a fine purple-edged mantle, one poor, in a patched tunic. {THREE}. Medium view.")
P('B17a', "Two grown brothers in simple wool tunics stand face to face outside a house; one has laid his hand on the other's arm and speaks frankly and earnestly to him, the other looks down and listens. {TWO}. Medium-close view.")
P('B18a', "On a steep path in {LAND}, a man takes the heavy load of firewood from the bent back of his exhausted neighbour and lifts it onto his own shoulder. {TWO}. Warm light. Medium view.", 'I')
P('B18b', "Two Israelite men who were enemies, both with tears on their faces, hold each other in a tight embrace before a house wall, two stout sticks dropped at their feet. {TWO}. Medium view.", 'I')
P('B32a', "In a house full of people at a meal a young man has risen from his place on the mat and helps a very old, white-haired woman with a stick to sit down in it, bowing his head to her. {LANDFOLK}. Exactly six people. Medium view.")
P('B33a', "{FOREIGNER}, his wife in a rust-red dress and their small child, with bundles on their backs, stand tired at the open door of a stone house at dusk, and an Israelite woman in a grey-blue dress and a linen head scarf holds out a bowl of water and beckons them in. {FOUR}. Medium view.")
P('B34a', "{FOREIGNER}, and a bearded Israelite man in a cream wool tunic sit across from each other on a mat and dip their bread into the same clay bowl, talking like brothers. {TWO}. Lamplight. Medium view.")
P('B34b', "As a memory of Egypt, the edges of the picture fading into darkness: {HEBREWS}, slaves, tread wet mud with bent backs and carry heavy, dark mud bricks under a white-hot sky, an Egyptian overseer with a stick in a white linen kilt standing far behind. {NOWRITE}. No pyramids. Medium-wide view.")
P('B35a', "Close view: a simple hand-held balance of wood and bronze with two hanging pans hangs exactly level, plain, smooth grey stones as weights in one pan and golden grain in the other. {HANDS}: exactly one hand holds it from above. {NOWRITE}.")
P('B36a', "In an open market a merchant with an honest, weathered face pours grain from a full clay measure, heaped to the brim and running over, into the sack that a poor woman holds open. {TWO}. {LANDFOLK}. {NOWRITE}. Medium view.")

# ===== C: chapter 23, the feasts
P('C01a', "At first light a man with a long dark beard, in a cream wool mantle, stands on a rock and blows a long, curved ram's horn; below him lies {CAMPT}, where people come out of their tents. Exactly one man on the rock. Wide view.", 'I')
P('C05a', "Twilight before a dark tent: an Israelite father kneels with one arm round a white, year-old lamb, his three children close about him, their faces serious in the last blue light. Exactly four people and one lamb. {NOGORE}. Medium view.")
P('C06a', "An Israelite woman in a dull red dress and linen head scarf lifts a thin, flat, blistered round of unleavened bread from a hot, round stone over embers; a small stack of the same flat bread lies beside her. {ONE}. {TENTBG}. Medium-close view.")
P('C34a', "Night of the full moon: on flat roofs, in courtyards and along the terraces of a small hill town stand many little booths of green leafy branches, small lamps glowing in them, and one great, full, round moon over the hills. Wide view.")
P('C40a', "A joyful procession of {LANDFOLK}, comes toward us down a hill path in morning light, each with an arm full of palm branches, leafy myrtle boughs, long willow twigs and yellow fruit, singing. Medium-wide view.")
P('C40b', "Four children with branches of palm and willow in their hands dance in a ring and laugh, their feet off the ground, dust golden in the sun. {FOUR}. Medium view.")
P('C42a', "Inside a booth of fresh green branches, through whose roof the sunlight falls in spots, a family of six, from grandmother to small child, sits on mats round bread, grapes, olives and pomegranates. {LANDFOLK}. Exactly six people. Medium view.")
P('C43a', "At night in a booth of green branches a father lifts his small son on his arm and shows him the stars through the gaps in the leaf roof, telling him the old story. {TWO}. Small lamp. Medium-close view.")
P('C43b', "As a memory of the desert, the edges of the picture fading into darkness: small shelters of branches and cloth on a stony plain under bare red-brown mountains, and {HEBREWS}, with children and flocks among them, just come out of Egypt. Wide view.")

# ===== D: chapter 24, the man who cursed the Name
P('D10a', "In the middle of a camp of brown tents two young men have seized each other by the shoulders and wrestle in anger: one is {BLASPH}, the other a broad, bearded Israelite in a brown tunic; {HEBREWS}, hurry toward them to part them. {NOBLOW}. Medium view.")
P('D11a', "{BLASPH}, breaks loose, his face twisted with rage, and shouts upward with a raised fist; around him men and women start back in horror, some with their hands over their ears. Medium view.")
P('D11b', "Close view of an Israelite woman of about fifty in a dark grey dress and head scarf, both hands pressed against her mouth, horror and grief in her eyes. {ONE}. {TENTBG}.")
P('D11c', "Two strong Israelite men lead {BLASPH}, by the arms before {MOSES}, who looks at him with great sorrow. Exactly four people. {TENTBG}. {NOSMILE}. Medium view.")
P('D12a', "Night: {BLASPH}, sits alone on the ground in a bare tent with his arms round his knees and stares before him; outside the open tent flap stands the dark shape of one guard before a fire. {TWO}. Medium view.")
P('D13a', "Night: {MOSES}, stands alone with bowed head before the closed, glowing curtain of blue, purple and scarlet of {TENTM}, and waits for the answer. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('D14a', "Outside the camp on bare ground, seen from behind and from some way off: grave men stand in a close half circle round {BLASPH}, who kneels, and lay their hands on his head. {NOBLOW}. {NOSMILE}. Medium-wide view.")
P('D23a', "A long, silent line of {HEBREWS}, seen from behind, goes out of the camp over a stony plain toward a bare hill in dusty, grey light; in the foreground lie many plain, fist-sized stones on the ground. {NOBLOW}. Wide view.")
P('D23b', "{EMPTY}. A bare, stony place under a cold evening sky with one low heap of grey stones and long shadows. Wide view.", 'I')

# ===== E: chapter 25, the Jubilee
P('E08a', "An old, white-bearded grandfather and his grandson of about nine sit before a stone house; the old man runs his finger along a long wooden staff into which many small, plain notches are cut, one for each year. {TWO}. {NOWRITE}. Medium-close view.", 'I')
P('E09a', "On a high hill over {LAND}, a man in a cream mantle blows a long, curved ram's horn with all his strength into the red morning; far off on two other hilltops stand two more small figures and blow too. {THREE}. Wide view.")
P('E10a', "Close view: a cut rope falls from two rough, scarred wrists, and the hands open, free, in clear light. {HANDS}: exactly two hands.")
P('E10b', "A family of five in worn clothes, with bundles and a small donkey, comes home up a path to an old stone house among fig trees; the father has gone down on his knees and presses both hands into his own earth, weeping for joy. Exactly five people. {LAND}. Medium-wide view.")
P('E10c', "In the doorway of an old stone house a very old, white-haired mother holds the face of her grown son, who has come home after many years as a bond servant, in both hands. {TWO}. Medium-close view.", 'I')

# ===== F: chapter 26, the blessing, the warning and the promise
P('F03a', "Warm, heavy rain falls in silver threads on green terraced fields in {LAND}; a farmer stands in it with lifted face and open hands, wet and laughing. {ONE}. Medium-wide view.")
P('F04a', "Children on their father's shoulders and on a ladder pick figs and pomegranates from trees so full that the branches bend to the ground. Exactly five people. {LANDFOLK}. Medium view.")
P('F06a', "A mild summer night: on the flat roof of a stone house a whole family lies asleep side by side in deep peace, the door below wide open, no guard, no weapon; quiet hills under the moon. Wide view.")
P('F11a', "{TABT}. It stands in the middle of a wide camp of low tents that surround it on every side, and over the tent hangs a soft, bright, white-golden cloud. {FORMLESS}. Evening. Very wide view.")
P('F12a', "A long, wide path through a camp of brown tents at dusk, over which a clear golden light moves like someone passing by; {HEBREWS}, stand at the doors of their tents with uncovered, happy faces turned to it. {FORMLESS}. Medium-wide view.", 'I')
P('F13a', "A heavy wooden ox yoke lies broken in two on the sand; behind it an old Israelite man with stripes of old scars on his shoulders, in a cream wool tunic, slowly stands up to his full height, the light on his face. {ONE}. Medium view.")
P('F14a', "A group of five Israelite men in good, coloured wool mantles turn their backs on {MOSES}, who stands behind them with an outstretched hand, and walk toward us with cold, closed faces. Exactly six people. {NOSMILE}. Medium view.", 'I')
P('F15a', "Close view: on a house shelf stands a small, polished clay figure of a horned bull with fresh flowers and a burning lamp before it, and in the dust under the shelf lies, forgotten, a rolled-up scroll. {NOPEOPLE}. {NOWRITE}.", 'I')
P('F16a', "In a dark, poor house a man shivers with fever under a blanket, his eyes dull and sunken, and his wife lays a wet cloth on his forehead, helpless. {TWO}. {NOSMILE}. Medium view.")
P('F16b', "Foreign warriors with round shields and spears, in leather and dark wool, drive donkeys loaded with sacks of grain away over a harvested field; a farmer and his wife look on from behind a wall with empty hands. {NOBLOW}. Medium-wide view.")
P('F17a', "Men, women and children run in terror over a bare hill toward us and look back over their shoulders; behind them there is no one, only an empty hillside and one swirl of dry leaves. {LANDFOLK}. {NOBLOW}. Medium-wide view.")
P('F32a', "{EMPTY}. A town of pale stone on a hill lies in ruins, broken walls, a gate without doors, thistles in the street and dead, grey vineyards round it, under a sky like dull iron. Wide view.")
P('F33a', "A long line of {LANDFOLK}, captives with bundles and children in their arms, walks away over a wide, foreign plain toward a grey horizon, guarded by three horsemen with spears. {NOBLOW}. {NOSMILE}. Very wide view.")
P('F40a', "On the bank of a broad, slow, foreign river between date palms an old Israelite exile with a white beard has knelt down, his forehead on his clasped hands, and confesses. {ONE}. {NOHALO}. Evening light. Medium view.", 'I')
P('F41a', "By the same broad river at dusk many {LANDFOLK}, kneel close together with bowed heads, old and young, some weeping, some holding one another's hands. {NOSMILE}. {NOHALO}. Medium-wide view.", 'I')
R(26, 42, 's02e03b', 'B15a'); R(26, 42, 's02e03a', 'B25a'); R(26, 42, 's02e01c', 'F2')
P('F44a', "Close view of an old Israelite exile woman with a deeply wrinkled face, who holds her sleeping grandchild against her shoulder and looks up into the first morning light, hope returning to her eyes. {TWO}. {NOHALO}. Dark, plain background.", 'I')
R(26, 45, 's03e02b', 'M29a')
P('F46a', "{MOSES}, stands at the foot of a huge, bare, red-brown granite mountain, whose top is wrapped in cloud, and holds a closed scroll against his breast; before him, small and seen from behind, sits {CROWD}. {NOWRITE}. Wide view.".replace(', sits {CROWD}', ', sits a great crowd of Israelites'))

NOTES = [
 "PAINTINGS unit (no clips). Text: selected whole verses of Leviticus 16-26, one beat per verse, cut from the BSB by program. Spoken: " + '; '.join(f"{c}:{','.join(map(str, v))}" for c, v in sel.items()) + ".",
 "Left out: 16:3, 5-6 (which animals), 15-19 (the blood of the people's goat, the cleansing of tent and altar), 23-28 (washing, burnt offerings, what is burned outside the camp), 31-33; all of 17 but 17:11 (the place of sacrifice, no blood to be eaten); chapter 18 (forbidden unions, Molech); 19:3-8, 12, 16, 19-31, 37 (parents, Sabbath, idols, further laws); chapter 20 (penalties); chapters 21-22 (priests and offerings); 23:3-4, 7-32 (Sabbath, sheaf, weeks, trumpets), 35-39, 41, 44; 24:1-9 (lamps and bread), 15-22 (the penalties, eye for eye); 25:1-7, 11-55 (Sabbath year, land, redemption, bond service); 26:1-2, 5, 7-10, 18-31, 34-39, 43; chapter 27 (vows). The death of Nadab and Abihu (chapter 10) is told in s03e04c; 16:1 looks back to it.",
 "Speakers: N narrator, G the LORD (voice of season 3). Quotation marks are followed through the skipped verses, so every verse keeps its own speaker.",
 "T: on this day Aaron wears only plain linen (16:4), not the coloured garments; two goats, lots, incense cloud over the mercy seat, both hands on the live goat, a man who releases it in the wilderness; booths of branches in the seventh month at the full moon (the fifteenth day of a lunar month). I: the goats' colour, the lots as two pale stones (the text does not say what they were), the looks of the man with the goat, fasting as the meaning of 'humble yourselves' (16:29), the scenes of daily life for chapter 19, the ram's horn at 23:2.",
 "God is never pictured: formless light behind the curtain, the cloud above the mercy seat (16:2). Offerings are shown without slaughter; the blood of 16:14 and 17:11 is a dark red film in a bowl and one mark on the altar horn.",
 "24:10-14, 23: no blow and no stone in the air; the end is a heap of stones. Shelomith is the woman of D11b. 26:29 is left out. The blessings and warnings of chapter 26 are pictured in the land of Canaan and in exile, as the text speaks of them; no later event is named.",
 "Borrowed pictures ('reuse'): Jacob, Isaac and Abraham for 26:42 and the way through the sea for 26:45. New sheet: REF-AARON-LINEN (AARON_L), derived from REF-AARON.",
 "Still ids: A = chapter 16, K = 17, B = 19, C = 23, D = 24, E = 25, F = 26, then verse and letter; R ids are borrowed.",
]
finish(ID, "The Day of Atonement", "Leviticus 16-27, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Leviticus 16, 17, 19 and 23 to 26.", "The imagery is artistic interpretation."], a['style'], takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
