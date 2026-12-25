#!/usr/bin/env python3
"""Builds episodes/s10e01a/episode.json (Revelation 1-4). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's10e01a'; a = L('s08e01a'); q = L('s09e01b'); p = L('s09e01a')
C = {k: q['characters'][k] for k in ['JESUS', 'JOHN_Z']}
C['JOHN_OLD'] = {"name": "John in old age", "ref": "refs/REF-JOHN-OLD.jpg", "voice": "bm_lewis -2",
  "desc": "John as a very old man of about ninety, thin, frail and a little bent, with deeply wrinkled olive-brown skin, a narrow, keen, thoughtful face with a pointed chin, a fine straight nose and large, intent, still bright dark eyes under white brows, wavy, thin white hair to his ears and a long, thin white beard, wearing an ankle-length, threadbare tunic of undyed grey-brown wool with a rope belt, a patched, dull wine-red mantle and worn leather sandals"}
C['JESUS_R'] = {"name": "the risen Jesus in glory", "ref": "refs/REF-JESUS-GLORY.jpg", "voice": "am_adam 1",
  "desc": "the risen Jesus in glory, as John saw him: the same man with the same olive-brown skin, the same strong, calm face and the same short-cropped curly hair and short trimmed beard as before, but hair and beard are white as wool and snow; his eyes are living human eyes with dark pupils and flame-coloured amber irises, bright and clear like fire; a warm light lies on his whole face as if it shone like the sun; he wears one single garment, a plain, white, long-sleeved robe that hangs straight from both shoulders down to his feet, with a broad golden sash bound high round his chest, close under the armpits, and nothing at the waist; no mantle, no cloth over his shoulder, no tassels; his feet are bare, without sandals, and gleam like polished bronze"}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE']}
B['EMPTYH'] = p['blocks']['EMPTYH']; B['MEMORY'] = p['blocks']['MEMORY']
B.update({
 "PATMOS": "the island of Patmos, bare, steep, grey-brown volcanic rock with a few thorn bushes above a wide, dark-blue sea; no buildings, no churches, no ships",
 "ROCKBG": "Behind there is only grey-brown rock, out of focus",
 "STANDS": "exactly seven separate, tall, slender lampstands of pure gold, each standing alone on its own foot and each with one single clear flame on top, spread in a wide half circle: seven in all and no more; not one branched candlestick",
 "DARKV": "The background is a deep, dark, blue-black space without walls, floor or horizon",
 "STARS7": "exactly seven small, clear, white points of light like stars, side by side in one gentle curve",
 "PEOPLEA": "Christians of a Greek-speaking city in Asia, men clean-shaven or with short beards and women with pinned-up hair or head shawls, slaves and free, light and dark-skinned, in simple tunics and mantles of cream, brown, green, blue and grey wool",
 "HOUSEA": "the plain main room of a house with smooth, plastered walls, mats on the floor and one small clay oil lamp; no windows, no pictures, no crosses",
 "HBG": "Behind there is only a plain, dim, plastered wall, out of focus",
 "CITYR": "no domes, no church, no crosses, no modern things",
 "THRONE": "a great, high, simple throne made of clear, white-golden light, on which there is only a glowing radiance in the deep red and honey colours of jasper and carnelian stone, without any figure: no person, no face, no hands, no body is seen in it",
 "BOW": "round the throne stands one complete, wide ring of emerald-green light",
 "SEA": "before it lies a perfectly flat, still, transparent floor like clear crystal glass, without a wave",
 "TORCH": "exactly seven tall, burning torches of fire in one row, seven in all",
 "ELDERSR": "elders, old and dignified men with white and grey beards in long, plain white robes with simple, plain golden circlets on their heads",
 "LION": "a great living creature like a lion with a golden mane, with six long, feathered wings, its body and wings covered with many calm, open, dark eyes",
 "CALF": "a great living creature like a strong young red-brown bull, with six long, feathered wings, its body and wings covered with many calm, open, dark eyes",
 "MANF": "a great living creature with the calm, beardless face of a man, wrapped in six long, feathered wings that cover its body, the wings covered with many calm, open, dark eyes",
 "EAGLE": "a great living creature like a flying golden-brown eagle, with six long, feathered wings, its body and wings covered with many calm, open, dark eyes",
 "HEAV": "The whole background is only deep blue-black space with a soft golden radiance: nothing of the earth is seen, no hills, no mountains, no land, no lake, no clouds, no human beings",
 "SOLEMN": "Solemn, beautiful and full of awe, not frightening, not a monster",
})
VO = {"JN": "bm_lewis -2", "JS": "am_adam 1", "G": "bm_george -2", "LC": "am_onyx -2", "EL": "bm_daniel -1"}
SP = {('REV', 1, 8): 'G', ('REV', 1, 11): 'JS', **{('REV', 1, v): 'JS' for v in range(17, 21)}, **{('REV', 2, v): 'JS' for v in range(1, 30)}, **{('REV', 3, v): 'JS' for v in range(1, 23)}, ('REV', 4, 1): 'JS', ('REV', 4, 8): 'LC', ('REV', 4, 11): 'EL'}
beats([('REV', 1, 1, 20), ('REV', 2, 1, 29), ('REV', 3, 1, 22), ('REV', 4, 1, 11)], SP)
for b in author._beats:
    if (b['ref']['ch'], b['ref']['v'][0]) >= (1, 4):       # John himself speaks from his greeting on ('I, John')
        for s in b['segs']: s['sp'] = 'JN' if s['sp'] == 'N' else s['sp']
    if b['id'] == 'brev2_13':      # misprint in the BSB snapshot ('you have hold fast'): the clause is left out, never corrected
        x, y = b['segs'][0]['text'].split(' and yet you have hold fast to My name. '); b['segs'] = [{"sp": "JS", "text": x}, {"sp": "JS", "text": y}]
_reuse = []
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); _reuse.append({"id": f"R{ch}{v:02d}{'abcdef'[n]}", "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN + " No one new enters from any side."
GL = " His face shines the whole time, from the first moment to the last, exactly as bright as it is painted; his hair stays white. No rays, no ring and no new light appear."
LS = " Every flame stays exactly as small and as clear as it is painted; no flame appears or goes out."

REF('REF-JOHN-OLD', "Character reference sheet of the same man nearly seventy years older, {JOHN_OLD}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. Unmistakably a very old man of ninety: many deep wrinkles, white hair and white beard. One person only, shown twice. His hands are empty, his lips are closed. {SHEETBG}.", ['JOHN_Z'])
REF('REF-JESUS-GLORY', "Character reference sheet of {JESUS_R}: full-body front view and a head-and-shoulders portrait side by side, plain dark-grey background. One person only, shown twice, in the same long, plain, white robe reaching to the feet and the same broad golden sash level round the chest both times. His eyes are natural human eyes with visible dark pupils and amber irises, not glowing lamps, not blank. His skin is living skin, not metal. His hands are empty, his lips are closed. No halo, no crown, no wings, no sword. The plain dark-grey painted background fills the whole picture from edge to edge: no landscape, no other people anywhere.", ['JESUS'])

# ===== A: 1:1-8 the greeting
P('A01a', "Morning twilight over {PATMOS}. {FORMLESS}. One soft, clear brightness lies on the highest rock. Very wide view from the sea.")
S('A02a', "Before a low, natural cave in the rock {JOHN_OLD}, sits on a flat stone and holds a reed pen above a long, blank sheet of papyrus on his knees, looking up, thinking. {ONE}. {NOWRITE}. Grey-blue sea far below. Medium view.",
  "He sits still and looks up, the pen resting in his hand above the blank sheet; he does not write. Exactly one man. His lips stay closed." + EYES + FR)
S('A03a', "In {HOUSEA}: a clean-shaven man of about forty stands and reads aloud from an open scroll, whose writing we do not see; {PEOPLEA}, about fifteen of them, sit close together on the mats and listen. Medium-wide view.",
  "The reader speaks quietly, his eyes on the scroll; the others sit still and listen. The small lamp flame stays small." + LIPS + FR)
P('A04a', "{EMPTY}. A broad, green and brown land of hills, long river valleys and a deeply cut blue coast, seen from a great height in clear morning light, with seven small, far-apart, pale cities in it. {NOWRITE}. Very wide view.")
P('A04b', "{DARKV}; in it burn {TORCH}, clear and still, and over them lies a calm golden brightness. {FORMLESS}. {NOPEOPLE}.")
R(1, 5, 's08e07e', 'L46b'); R(1, 5, 's08e08a', 'B05b')
S('A06a', "{PEOPLEA}, about ten of them, old and young, slave and free, kneel together with open hands and lifted, quiet faces in clear morning light on a hilltop. {NOHALO}. {EMPTYH}. Medium view.",
  "They kneel still, each in the posture he is painted in, and breathe quietly. No light grows." + SKY + FR)
R(1, 7, 's08e06d', 'B30c')
S('A07b', "On a dark plain under a sky full of golden-white cloud people of all nations stand close together and look up, many with their hands before their faces, mourning. Seen from the side. No figure in the sky. Wide view.",
  "The people stand and look up; some bow their heads into their hands. Everyone stays where he stands. The sky is a still painting." + FR)
P('A08a', "{DARKV}; from edge to edge one immense, calm, white-golden radiance without centre and without shape. {FORMLESS}. {NOPEOPLE}.")

# ===== B: 1:9-20 the vision on Patmos
S('B09a', "{JOHN_OLD}, stands alone on {PATMOS}, leaning on a plain, straight stick, his mantle drawn tight, and looks out over the empty sea toward a far, blue coast. {ONE}. {NOHALO}. Wide view.",
  "He stands still and looks out over the sea; the sea is a still painting. Exactly one man. Lips stay closed." + SKY + FR)
P('B09b', "Close view of two thin, old, wrinkled hands with the marks of rough rope on the wrists, folded on a patched, dull wine-red wool cloth. {HANDS}: exactly two hands.", 'I')
S('B10a', "{JOHN_OLD}, kneels in prayer on a flat rock in the first light of morning, his eyes closed; suddenly he starts and lifts his head: he has heard something behind him. {ONE}. {ROCKBG}. {NOHALO}. Medium view.",
  "He kneels and holds his breath; his eyes open wide. He does not turn round. Exactly one man. Lips stay closed." + EYES + FR)
P('B11a', "Close view: a new, empty roll of papyrus lies half unrolled on a flat rock beside a small clay ink pot and a reed pen, lit from the side by a clear, golden light. {NOPEOPLE}. {NOWRITE}: the sheet is quite blank.")
S('B12a', "{JOHN_OLD}, seen from behind, small in the foreground, has turned round and stands before {STANDS}. {DARKV}. {NOWRITE}. Wide view.",
  "The old man stands quite still with his back to us." + LS + " Exactly one man, exactly seven lampstands." + FR)
S('B13a', "In the middle of {STANDS}, stands {JESUS_R}, tall and still, his arms at his sides, facing us. {ONE}. {DARKV}. Wide, solemn view.",
  "He stands quite still." + GL + LS + " Exactly one man, exactly seven lampstands." + FR)
S('B14a', "Close view of {JESUS_R}, looking straight at us with infinite seriousness and love; his white hair and beard are like fresh snow, his eyes like small, clear flames. {ONE}. {DARKV}.",
  "He looks straight ahead and does not move; his lips stay closed." + GL + " His eyes stay exactly as they are painted." + FR)
S('B15a', "Close view, low: the two bare feet of a man under the hem of a long white robe gleam like polished, glowing bronze on a dark, smooth floor that mirrors them. Only the feet and the hem are seen. {DARKV}.",
  "The feet stand quite still; the glow stays exactly as it is painted. No fire, no sparks. Exactly two feet.")
P('B15b', "{EMPTY}. A mighty, broad waterfall of dark water thunders down between black rocks into a deep basin, painted in thick strokes. Wide view.", 'I')
S('B16a', "{JESUS_R}, seen from the chest up, holds his open right hand out toward us, and over the palm shine {STARS7}. {ONE}. {DARKV}.",
  "The hand stays open and still; the seven points of light stay exactly where they are and as small as they are painted. Exactly seven." + GL + FR)
P('B16b', "{JESUS_R}, seen from the side, from the chest up; from his lips there goes out, like a word become visible, one long, straight, slender, double-edged sword of pure, clear light. {ONE}. {DARKV}. Solemn, no blood, no violence.")
S('B17a', "{JOHN_OLD}, lies face down on the dark ground, his arms stretched out before him, like a dead man, before the gleaming bronze feet and the hem of a long white robe at the right edge. Exactly one whole person is seen. {DARKV}. Medium view.",
  "He lies quite still, his face to the ground. The feet do not move. Nothing else moves." + FR)
S('B17b', "{JESUS_R}, bends down on the right and lays his right hand gently on the shoulder of {JOHN_OLD}, who lies on the ground on the left and dares to lift his head. {TWO}. {DARKV}. Medium view.",
  "The hand rests on the old man's shoulder and stays there; the bending man speaks quietly." + LIPS + GL + " Exactly two men." + FR)
S('B18a', "Close view of {JESUS_R}, speaking, alive, with a deep, quiet joy. {ONE}. {DARKV}.",
  "He speaks calmly and looks a little down to the left." + LIPS + GL + FR)
R(1, 18, 's08e08a', 'B01a', 'I')
P('B18b', "Close view: one strong, olive-brown right hand coming from a wide white sleeve holds up a ring with exactly two big, old, plain iron keys before deep darkness. {HANDS}: exactly one hand. {NOWRITE}.")
S('B19a', "{JOHN_OLD}, kneels on the rock, the blank papyrus before him, and reaches for the reed pen, awe and obedience in his face; clear golden light falls on him from the right, from outside the picture. {ONE}. {ROCKBG}. Medium view.",
  "His hand lies on the pen; he looks to the right and listens. The light stays exactly as it is painted. Exactly one man. Lips stay closed." + EYES + FR)
P('B20a', "Seen from above: {STANDS}; high over each of the seven flames shines one small, clear star, seven stars in all. {DARKV}. {NOPEOPLE}. {NOWRITE}.")

# ===== C: 2:1-11 Ephesus and Smyrna
S('C01a', "{JESUS_R}, seen from the side, walks slowly among {STANDS}, his hand near one of the flames as if to guard it. {ONE}. {DARKV}. Medium-wide view.",
  "He pauses in his walk and stands still, his hand staying near the flame. He never passes a lampstand." + GL + LS + " Exactly one man." + FR)
P('C01b', "{EMPTY}. Ephesus, a great harbour city of white and cream-coloured houses with tiled roofs between two green hills at the end of a calm, blue bay, in evening light. {CITYR}. Very wide view.")
S('C02a', "In {HOUSEA}: four serious believers, two men and two women of about fifty with tired, faithful faces, sit round a table and question a smooth, smiling, well-dressed stranger, who stands before them and lowers his eyes. Exactly five people. Medium view.",
  "The oldest man asks a quiet question; the stranger stands with lowered eyes. Exactly five people." + LIPS + FR)
S('C03a', "Close view of a woman of about fifty with work-worn hands and a tired, patient face, carrying a heavy basket of bread through a narrow evening street. {ONE}. A plain, pale wall behind.",
  "She stands with the basket on her arm, breathes and looks ahead. Exactly one woman. Lips stay closed." + FR, 'I')
S('C04a', "In {HOUSEA}: people sit together at a table with bread, each looking straight before him, cold and silent, a space between one and the next; the small lamp burns very low. Exactly six people. {NOSMILE}. Medium view.",
  "Nobody looks at the others; they sit still. The small flame stays low. Exactly six people." + FR)
P('C05a', "{STANDS}, but one of them, at the right end, is burning low and seems to fade into the dark. {DARKV}. {NOPEOPLE}.")
S('C05b', "An old, clean-shaven man in {HOUSEA}, has knelt down before a younger one and takes both his hands, weeping, to be reconciled. {TWO}. Medium-close view.",
  "The two hold each other's hands from the first frame to the last. Their faces stay as they are painted. Exactly two men. Lips stay closed." + FR, 'I')
S('C07a', "In {HOUSEA}: a girl of about twelve and an old, blind man sit side by side among other listeners and listen with all their heart, the old man with a hand behind his ear. Medium-close view.",
  "The two sit still and listen. Lips stay closed." + FR)
R(2, 7, 's01e01b', 'I5')
P('C08a', "{EMPTY}. Smyrna, a fine city of pale stone houses that climbs from a round harbour up to a green hill, under a stormy, slate-grey sky. {CITYR}. Very wide view.")
S('C09a', "In a bare, broken-down room a poor family of five in patched clothes shares one small loaf of bread, close together, with bright, peaceful eyes. Exactly five people. Dim lamplight. Medium view.",
  "The father breaks the bread and gives a piece to the smallest child, who keeps it. Exactly five people. Lips stay closed." + FR)
S('C09b', "On a street a young couple in patched wool clothes walks with lowered heads past a house wall, along which stand five well-dressed townspeople who point at them and whisper. Exactly seven people. {NOSMILE}. Medium view.",
  "The couple stands still with lowered heads; one of the townspeople whispers to another. No one touches them. Exactly seven people." + FR)
S('C10a', "Two soldiers in rust-brown tunics and plain iron mail push open the door of a dark cell for a grey-bearded believer with tied hands, who goes in upright and calm. {THREE}: three men. Medium view.",
  "The three men stand for a moment at the open door; the prisoner looks straight ahead. No one strikes. Exactly three men." + FR)
P('C10b', "Close view: one plain wreath of fresh green laurel leaves with a clear, soft, golden gleam on them lies on a dark stone. {NOPEOPLE}. {NOWRITE}.")
S('C10c', "Night in a prison cell: the grey-bearded believer with tied hands kneels in the straw and looks up, a deep peace on his face; pale morning light falls through a small, square opening. {ONE}. {NOHALO}. Medium view.",
  "He kneels still and breathes. The light stays exactly as it is painted. Exactly one man. Lips stay closed." + EYES + FR, 'I')
P('C11a', "{EMPTY}. A dark valley behind, and before us a wide, green height in the first clear light of morning. {FORMLESS}. No sun disc. Wide view.", 'I')

# ===== D: 2:12-29 Pergamum and Thyatira
S('D12a', "Close view of {JESUS_R}, his face severe now, his eyes like clear flames, looking straight at us. {ONE}. {DARKV}.",
  "He speaks severely, his head quite still." + LIPS + GL + FR)
P('D13a', "{EMPTY}. Pergamum: on the top of one very steep, high mountain stands a proud city of plain white buildings with a big, square, open altar terrace from which dark smoke rises straight up, and houses crowd round the foot. {CITYR}. Dark evening sky. Very wide view.")
S('D13b', "Before a high, white marble wall one single, grey-haired man in a plain brown tunic stands alone, upright and calm, before a crowd of angry men, seen from behind. No weapons. {NOWRITE}. Medium-wide view.",
  "The man stands quite still and looks up. The backs of the crowd do not move. No one touches him." + FR)
P('D13c', "Close view: a plain brown wool cloak lies folded on empty white marble steps, a few small wild flowers laid on it. {NOPEOPLE}. {NOWRITE}. Grey morning light.", 'I')
P('D14a', "{MEMORY}. On a rocky height above a wide plain full of small, low tents stand, seen from behind, a king in a purple mantle and beside him an old, bearded man in a long, striped cloak, who points down at the camp. {TWO}. Wide view.")
S('D14b', "At a rich evening table in a hall with plain dark walls, before a small, smoking stone altar, two believers in simple tunics are being pulled down laughing onto a couch by well-dressed friends who hold out meat and wine to them; one of the two hesitates. Exactly six people. Everyone is fully dressed. Medium view.",
  "One friend holds out a cup; the hesitating man looks at it and does not take it. Everyone stays in his place. Exactly six people." + FR)
S('D16a', "In {HOUSEA}: a believer of about forty has covered his face with both hands; a woman beside him lays her hand on his arm. {TWO}. {HBG}. Medium-close view.",
  "He sits still with covered face; her hand rests on his arm. Exactly two people." + FR, 'I')
R(2, 17, 's03e02d', 'P14b')
P('D17b', "Close view: one open, olive-brown hand holds a small, smooth, pure white stone, its other side turned toward the palm. {HANDS}: exactly one hand. {NOWRITE}. Dark background, clear light on the stone.")
P('D18a', "{EMPTY}. Thyatira, a town of workshops and low, plain houses in a wide, flat, green valley, with long strips of crimson-red and blue dyed cloth hung out to dry. {CITYR}. Clear daylight. Wide view.")
S('D19a', "In a courtyard in Thyatira three believers, a dyer with red-stained hands, his wife and an old man, wash and bandage the foot of a tired traveller and set food before him. {FOUR}. Warm light. Medium view.",
  "The woman holds the bandage on the traveller's foot; the others look at him kindly. Exactly four people. Lips stay closed." + FR)
S('D20a', "In a rich room a proud, mature woman of about fifty in a crimson dress and golden earrings, her hair pinned high, sits on a high-backed chair and teaches with half-closed eyes and one lifted hand; believers in plain tunics sit at her feet, spellbound. Everyone is fully dressed. {NOWRITE}. Medium-wide view.",
  "She speaks slowly, her hand lifted and still; the listeners sit still at her feet." + LIPS + FR)
S('D21a', "Close view of the same proud, mature woman of about fifty in a crimson dress and golden earrings: she turns her face away with closed lips and a cold smile and will not listen. {ONE}. {HBG}.",
  "She keeps her face turned away and does not move. Her lips stay closed." + FR)
P('D22a', "A wide, rich bed with crimson covers stands empty and disordered in a dark room; an overturned cup lies on the floor before it. {NOPEOPLE}. {NOWRITE}. Cold, grey light.")
S('D23a', "Very close view of the eyes of {JESUS_R}, like small, clear, steady flames that see through everything. Only the eyes, brows and the bridge of the nose fill the picture. {DARKV}.",
  "The eyes look straight at us and do not move; they stay exactly as bright and as large as they are painted. No fire spreads." + FR)
S('D24a', "In a plain workshop at evening a small group of believers, two weavers and a slave woman of about thirty, stand close together and hold on to one another's hands. {THREE}. {NOSMILE}. Medium view.",
  "The three hold each other's hands from the first frame to the last and stand still. Exactly three people." + FR)
P('D27a', "Close view: a heavy, dark iron staff lies across a heap of red-brown clay potsherds on stone. {NOPEOPLE}. {NOWRITE}. Clear side light.")
P('D28a', "{EMPTY}. One single, clear, small, bright star stands low in a deep-blue sky before daybreak, over a dark line of hills. Only one star in the whole sky, a tiny point without rays. Wide view.")

# ===== E: 3:1-13 Sardis and Philadelphia
P('E01a', "{EMPTY}. Sardis: a wealthy city at the foot of a steep, crumbling mountain ridge with a proud old fortress on it, half fallen, in pale, cold light. {CITYR}. Very wide view.")
S('E01b', "In a fine, large house {PEOPLEA}, well dressed, sit at a gathering with polished faces, but their eyes are empty and several have fallen asleep; the lamp has gone out and only a thin grey light is left. {NOWRITE}. Medium-wide view.",
  "The people sit without moving; one head sinks a little. The lamp stays dark." + FR)
S('E02a', "A young woman of about thirty kneels on the floor of a dark room and shields one last, tiny, glowing wick of a clay lamp with both hands. {ONE}. Only her face and hands are lit. Medium-close view.",
  "She holds her hands round the tiny glow, which stays exactly as small as it is painted. Exactly one woman. Lips stay closed." + EYES + FR)
P('E03a', "Night: a heavy, plain wooden house door stands a hand's breadth open, and a strip of moonlight lies across the dark floor of a sleeping house. {NOPEOPLE}. {NOWRITE}.")
S('E04a', "Painted as a promise, in clear, bright morning light: exactly four people in long, plain, white robes, an old woman, a young man, a dark-skinned man and a girl of twelve, walk beside {JESUS_R}, over a green height. Exactly five people. No wings, no haloes. Wide view.",
  "The five walk slowly on together in the direction they already face." + GL + " Exactly five people. The robes hang still." + SKY)
P('E05a', "Close view: a great, thick, old closed book roll with golden end knobs lies on a plain white stone in clear, bright light. {NOPEOPLE}. {NOWRITE}.")
S('E05b', "{JESUS_R}, seen from the side, stands with one arm round the shoulders of a small, humble old woman in a white robe and holds out his other hand toward a great, formless, golden brightness on the right, as one who names a friend. {TWO}. {FORMLESS}. Medium view.",
  "He speaks quietly, his arm round her shoulders and staying there; she looks up." + LIPS + GL + " Exactly two people. The brightness stays exactly as it is painted." + FR)
P('E07a', "{EMPTY}. Philadelphia: a small, modest hill town above green vineyards at the edge of a wide, black, volcanic plain, in fresh morning light. {CITYR}. Wide view.")
P('E07b', "Close view: one strong, olive-brown right hand coming from a wide white sleeve turns one large, plain, old key in the lock of a high wooden door. {HANDS}: exactly one hand. {NOWRITE}.")
S('E08a', "In a dark wall stands one high, plain double door wide open, and clear, golden morning light streams out of it; before it, small, stands a group of about eight {PEOPLEA}, seen from behind. {FORMLESS}. Wide view.",
  "The people stand still before the open door, seen from behind. The light stays exactly as it is painted; the door stays wide open." + FR)
S('E08b', "Close view of four poor believers, two old women, a lame young man on a crutch and a grey-bearded slave, who hold a closed scroll together, with weak hands and steadfast faces. {FOUR}. {HBG}.",
  "The four hold the closed scroll and look straight ahead; their lips stay closed. Exactly four people." + FR)
S('E09a', "{JESUS_R}, sits on a low stone and has laid his hand on the head of a kneeling, grey-bearded slave in a patched tunic, looking at him with great love. {TWO}. {DARKV}. Medium view.",
  "His hand rests on the kneeling man's head and stays there." + GL + " Exactly two men. Lips stay closed." + FR)
P('E10a', "{EMPTY}. A huge, dark wall of storm cloud draws up over a whole wide land with cities, rivers and coast, while one small town on its hill still lies in clear light. No rays. Very wide view.", 'I')
S('E11a', "Close view of the thin hands of an old woman holding fast one plain wreath of green laurel leaves against her grey wool dress. {HANDS}: exactly two hands.",
  "The hands hold the wreath fast and do not move. Exactly two hands.")
P('E12a', "In a great, bright, open hall of white stone without walls one single, strong, plain, white pillar stands in the foreground in clear light, others far behind. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('E12b', "{EMPTY}. High above a dark, sleeping earth, in the opened, golden-white morning sky, a far, shining city of light, plain, square and beautiful, seems to come down out of the clouds. No towers, no spires, no domes, no crosses. Very wide view.")

# ===== F: 3:14-22 Laodicea
P('F14a', "{EMPTY}. Laodicea: a rich city of white marble houses on a flat hill in a broad valley; behind it, across the valley, a cliff of snow-white limestone with warm, steaming pools. {CITYR}. Bright, hazy noon light. Very wide view.")
S('F14b', "{JESUS_R}, stands facing us with one open hand, faithful and grave, among {STANDS}. {ONE}. {DARKV}. Medium-wide view.",
  "He speaks calmly, his open hand still." + LIPS + GL + LS + FR)
S('F16a', "In a marble courtyard a thirsty, dusty traveller has taken a mouthful from a clay cup and turns his face away in disgust; the cup is still in his hand and a servant stands beside him with a jug. {TWO}. Medium view.",
  "He turns his face away and holds the cup away from him; nothing is spat out and nothing is poured. Exactly two men." + FR, 'I')
S('F17a', "In a splendid room a stout, richly dressed, clean-shaven man of about fifty-five in a fine black wool mantle with many rings leans back on a couch among chests of gold and folded cloths, deeply satisfied with himself. {ONE}. {NOWRITE}. Medium view.",
  "He leans back and looks at his rings with closed lips and a satisfied look. Exactly one man." + FR)
S('F17b', "The same stout, clean-shaven man of about fifty-five as he truly is: he sits on the bare ground in a dark, empty place, wrapped in a torn grey blanket up to his neck, his eyes blind and clouded, one hand held out, begging. {ONE}. {DARKV}. Medium view.",
  "He holds his empty hand out and does not move; his eyes stay dull and sightless. Exactly one man. Lips stay closed." + FR)
P('F18a', "Close view: on a dark stone lie side by side a small bar of pure, glowing gold, a folded, snow-white robe and a small open clay pot with pale salve. {NOPEOPLE}. {NOWRITE}.")
S('F18b', "Close view of {JESUS_R}, bending toward a stout, clean-shaven man of about fifty-five in a white robe, and touching his closed eyelids gently with his fingertips. {TWO}. {DARKV}.",
  "The fingertips rest on the closed eyelids and stay there." + GL + " Exactly two men. Lips stay closed." + FR, 'I')
S('F19a', "Close view of {JESUS_R}, looking straight at us with sorrow and great love, one hand on his breast. {ONE}. {DARKV}.",
  "He speaks quietly, his hand resting on his breast." + LIPS + GL + FR)
S('F20a', "Night before the plain wooden door of a small stone house, overgrown at its foot with dry weeds: {JESUS}, stands on the left, seen from the side, a small clay lamp in his left hand, and knocks with his right hand, listening. {ONE}. {NOHALO}. Medium view.",
  "He stands before the closed door, his knuckles resting on the wood, and listens. The door stays closed. The small lamp flame stays small. Exactly one man." + MANT + FR)
S('F20b', "Inside a small, plain house: an old man in a brown tunic opens the door from within and sees {JESUS}, standing on the threshold with a small clay lamp; behind him the dark night. {TWO}. Warm lamplight. Medium view.",
  "The old man holds the open door and looks at the other, moved; neither takes a step. Exactly two men. Lips stay closed." + MANT + FR)
S('F20c', "In a small, plain house {JESUS}, and an old man in a brown tunic, sit across from each other at a low table with bread, olives and one small clay lamp and eat together like old friends. {TWO}. {NOHALO}. Medium view.",
  "Jesus holds out a piece of bread and the old man takes it and keeps it. The small flame stays small. Exactly two men. Lips stay closed." + MANT + FR)
P('F21a', "{DARKV}; in the distance stands {THRONE}, and a broad, white path of light leads up to it from the foreground. {NOPEOPLE}. Wide view.")
S('F22a', "In {HOUSEA}: {PEOPLEA}, sit close together at the end of the reading, quite still, and look at one another, shaken and awake; the reader has lowered the closed scroll. {NOWRITE}. Medium-wide view.",
  "Nobody speaks; two of them take each other's hand and keep it. The small lamp flame stays small." + FR)

# ===== G: 4:1-11 the throne
S('G01a', "{JOHN_OLD}, seen from behind, stands on the dark rock of the island and looks up at the evening sky, in which one high, plain, narrow doorway of clear, golden-white light stands open. {ONE}. {FORMLESS}. Very wide view.",
  "The old man stands quite still with his back to us and looks up. The doorway of light stays exactly the same size, shape and brightness from the first frame to the last. Exactly one man." + FR)
S('G01b', "Close view of the lifted face of {JOHN_OLD}, lit softly from above, his eyes wide with longing and awe. {ONE}. {ROCKBG}. {NOHALO}.",
  "He looks up without moving and breathes. The light stays exactly as it is painted. Lips stay closed." + EYES + FR)
P('G02a', "{DARKV}; high in the middle, far away, stands {THRONE}. {NOPEOPLE}. Very wide, solemn view.")
P('G03a', "Nearer view: {THRONE}; {BOW}. {SEA}. {NOPEOPLE}. Wide view.")
S('G04a', "On both sides of a great, white-golden light in the middle stand in two long, curved rows twenty-four simple thrones of white stone, twelve on the left and twelve on the right, and on every throne sits one of the {ELDERSR}. No figure in the light. Very wide view from in front.",
  "The elders sit quite still. The light in the middle stays exactly as it is painted: no figure, no ray appears." + FR)
S('G04b', "Close view of three {ELDERSR}, side by side on their thrones of white stone, their faces turned to a great light on the right in endless reverence. {THREE}: three men.",
  "The three sit still and look to the right. The light on their faces stays as it is painted. Exactly three men. Lips stay closed." + EYES + FR)
P('G05a', "{THRONE}; {BOW}; from it go out jagged, white flashes of lightning into the dark on both sides, and before it stand {TORCH}. {NOPEOPLE}. Wide, mighty view.")
P('G06a', "{EMPTY}. A perfectly flat, endless, transparent floor like clear crystal glass reaches from edge to edge and mirrors a far, white-golden and emerald-green light at the horizon. No waves. {NOPEOPLE}. Low, very wide view.")
S('G06b', "Round {THRONE}, stand, one on each side and one before and one above, exactly four great winged living creatures: one like a lion, one like a young bull, one with the face of a man, one like a flying eagle, each with six feathered wings covered with eyes. {SOLEMN}. Exactly four creatures. Very wide view.",
  "The four creatures stay in their places; their wings tremble a very little. The light stays exactly as it is painted and no figure appears in it. Exactly four creatures." + FR)
S('G07a', "{LION}. {DARKV}, lit from the right by a great golden light. Exactly one creature. {SOLEMN}. Medium view.",
  "It stands quite still and breathes; its wings do not spread and its mouth stays closed. The eyes stay open and calm. Exactly one creature." + FR)
S('G07b', "{CALF}. {DARKV}, lit from the left by a great golden light. Exactly one creature. {SOLEMN}. Medium view.",
  "It stands quite still and breathes; its wings do not spread. The eyes stay open and calm. Exactly one creature." + FR)
S('G07c', "{MANF}. {DARKV}, lit from the right by a great golden light. Exactly one creature. {SOLEMN}. Medium view.",
  "It stands quite still, its face calm; its wings do not spread. The eyes stay open and calm. Exactly one creature." + FR)
S('G07d', "{EAGLE}, gliding with outspread wings. {DARKV}, lit from below by a great golden light. Exactly one creature. {SOLEMN}. Wide view.",
  "It hangs gliding in the same place with outspread wings, which tremble a very little. The eyes stay open and calm. Exactly one creature." + FR)
P('G08a', "Very close view of large, overlapping, white and golden-brown feathers of a mighty wing, in which many calm, open, dark eyes are set like jewels. {SOLEMN}. No face. Fills the whole picture.")
S('G08b', "Seen from below: the four great winged creatures, the lion, the young bull, the one with a man's face and the eagle, with lifted heads round one immense, white-golden radiance, praising. Exactly four creatures. {FORMLESS}. {SOLEMN}. Very wide view.",
  "The four keep their places and their lifted heads. The radiance stays exactly as it is painted: no figure appears in it. Exactly four creatures." + FR)
S('G10a', "On a clear crystal floor before a great white-golden light on the right a long row of {ELDERSR}, has fallen on their knees and faces, their hands on the ground. Seen from the side. No figure in the light. Wide view.",
  "The elders stay bowed on the floor, quite still. The light stays exactly as it is painted." + FR)
S('G10b', "Close view: the old, wrinkled hands of two men in white sleeves lay two simple, plain golden circlets down on a clear crystal floor that mirrors them; other golden circlets already lie there. {HANDS}: exactly four hands. {NOWRITE}.",
  "The hands rest on the two circlets and stay there. Nothing rolls and nothing new appears. Exactly four hands.")
S('G11a', "Close view of one of the {ELDERSR}, a very old man with a long white beard, bareheaded now, kneeling, his face lifted to a great light, praising with all his heart. {ONE}. {DARKV}. {NOHALO}.",
  "He speaks in praise, his face lifted as it is painted. The light stays as it is." + LIPS + EYES + FR)
R(4, 11, 's01e01a', 'E7'); R(4, 11, 's01e01a', 'I7')

NOTES = [
 "Text: Revelation 1:1 to 4:11, complete, one beat per verse, cut from the BSB by program (pipeline/author.py). 2:13: the local BSB snapshot misprints one clause ('and yet you have hold fast to My name'); it is left out (ellipsis on screen), restore it if the snapshot is corrected.",
 "Speakers: N narrator (1:1-3); JN John, who speaks in the first person from 1:4 on (all other narration of the book: s10e01b to s10e01e should keep this voice, bm_lewis -2); JS Jesus (1:11, 1:17 to 3:22 and 4:1, the voice of 1:10); G the Lord God (1:8); LC the four living creatures; EL the elders.",
 "Still ids: A = 1:1-8, B = 1:9-20, C = 2:1-11, D = 2:12-29, E = 3:1-13, F = 3:14-22, G = 4:1-11, then verse and letter; clips V-<still id>. R ids are borrowed pictures ('reuse', fetched at assembly by pipeline/reuse.py). Tags: T from the text, I inferred, D dramatized. Lean unit (budget): things and places have no clip.",
 "RULE of the unit notes: John's visions are painted as he describes them and no interpretive school is chosen. The letters are read to seven real churches of his day; no church stands for an age of history. 'The time is near' and 'I am coming soon' are spoken as written.",
 "New sheets: JOHN_OLD (John at about ninety, derived from REF-JOHN-ZEBEDEE; that the John of Patmos is the apostle is the traditional view, the text says only 'John': I) and JESUS_R (Jesus as 1:13-16 describes him: white hair, eyes like fire, shining face, golden sash, feet like bronze; derived from REF-JESUS). For 3:20 he is the ordinary JESUS sheet (I).",
 "God on the throne is never shown as a figure: colour and light of jasper and carnelian, an emerald ring (4:3). The sword of 1:16 is painted once, as a sword of light. The seven lampstands are seven separate stands, as the text counts them, not one branched lampstand.",
 "2:9 and 3:9 are spoken as written (John and Jesus are Jews themselves); no Jews are pictured in these verses, only the believers who suffer and who are loved. 2:14 and 2:20-22 'sexual immorality' is spoken and not pictured; 'Jezebel' is a proud teacher, a mature woman, fully dressed; her sickness is an empty bed. 2:23 is only a look. 2:13 Antipas stands alone; his death is a folded cloak.",
 "3:16 is a man who turns from a cup. 3:17 'naked' is a man wrapped in a torn blanket. 4:6-8 the creatures have the six wings and many eyes of the text, painted calm and solemn.",
]
finish(ID, "The Revelation to John", "Revelation 1-4", C, B, VO, NOTES, ["Every spoken word is Scripture: Revelation 1 to 4, complete except one clause of 2:13.", "The imagery is artistic interpretation."], a['style'])
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(_reuse), 'reused pictures')
