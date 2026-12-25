#!/usr/bin/env python3
"""Builds episodes/s08e06a/episode.json (John 11:1-53). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e06a'; a = L('s08e01a'); b = L('s08e02b'); t = L('s08e03b'); m = L('s08e05b'); d = L('s08e03d')
C = {'JESUS': a['characters']['JESUS'], **{k: b['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'PHILIP']}, 'THOMAS': t['characters']['THOMAS'], 'MARTHA': m['characters']['MARTHA'], 'MARY_B': m['characters']['MARY_B']}
C['LAZARUS'] = {"name": "Lazarus", "ref": "refs/REF-LAZARUS.jpg", "voice": "",
  "desc": "Lazarus of Bethany, the brother of Martha and Mary, a Jewish man of about thirty-six with olive-brown skin, a long, gentle, oval face with strong cheekbones, a straight nose, large hazel eyes and a high forehead, thick, wavy, chestnut-brown hair to his ears and a full, short, chestnut-brown beard, slim, in an ankle-length tunic of soft wheat-yellow wool with a dark-brown woven belt and leather sandals"}
C['CAIAPHAS'] = {"name": "Caiaphas", "ref": "refs/REF-CAIAPHAS.jpg", "voice": "bm_fable -2",
  "desc": "Caiaphas the high priest, a Jewish man of about fifty-five with olive-brown skin, a heavy, square, commanding face with a broad forehead, cool, heavy-lidded grey-brown eyes, a strong hooked nose and a wide, well-combed iron-grey beard to the chest, stout and upright, in an ankle-length robe of fine cream-white linen with a wide sash of dark purple, a long mantle of dark-purple wool and a high, smoothly wound turban of plain white linen; no breastplate, no crown, no gold plate"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'MEMORY', 'NOWRITE', 'PRIESTS']}
B.update({k: m['blocks'][k] for k in ['EMPTY', 'FOUR', 'TASSEL', 'DISC', 'GRAVE']})
B['SOLDIERS'] = d['blocks']['SOLDIERS']
B.update({
 "BETHANY": "Bethany, a small village of low, flat-roofed houses of pale limestone among olive and fig trees on a hillside; no domes, no towers, no arches",
 "HROOM": "the plain main room of a village house with whitewashed, rough stone walls, a low beamed ceiling and woven mats on an earth floor, in dull grey daylight from an open doorway outside the picture; no windows, no table, no chairs, no pictures",
 "HBG": "Behind there is only a plain, whitewashed, rough stone wall in shadow",
 "JORDAN": "the quiet far bank of the Jordan: a narrow, slow, brown-green river between reeds, willows and tamarisks in a wide, pale valley, with bare hills on the other side, in clear daylight under a pale blue sky; no buildings",
 "JBG": "Behind there are only reeds, willow leaves and pale hills in daylight, out of focus: no buildings",
 "EDGE": "a bend of a stony country road outside the village, between a low field-stone wall and old olive trees, in overcast, silvery daylight under a pale grey sky; no houses",
 "EDGEBG": "Behind there are only grey-green olive trees in overcast daylight, out of focus: no houses, no people",
 "LANE": "a narrow village lane between low limestone houses in overcast daylight; no arches, no signs",
 "SLAB": "a face of natural pale limestone rock among olive trees, and leaning upright against it one huge, thick, rough, oval slab of grey stone, taller than a man's chest and wider than it is tall, which covers the mouth of a burial cave completely like a lid; the rock around the slab is closed and solid: no dark opening, no doorway, no lintel, no pillars and no black gap is seen anywhere",
 "OPENT": "a burial cave in a face of pale limestone rock among olive trees, with a low, square entrance that stands open and black, and a big, thick, rough slab of grey limestone leaning against the rock on its left side; it is natural rock, not a building, no carving, no writing",
 "ROCKBG": "Behind there is only a face of pale limestone rock in overcast daylight, out of focus",
 "MOURNERS": "mourning neighbours from Jerusalem, bearded Jewish men and grown women with olive-brown skin in ankle-length tunics, dresses and mantles of charcoal grey, dark brown and dull blue wool, the women with dark linen head shawls",
 "COUNCIL": "members of the Sanhedrin, grave Jewish men between forty and seventy with full beards, some in plain cream linen robes and wound white turbans, some in dark brown, charcoal and dark-green tunics with long tasselled mantles and wound head cloths, all with empty hands",
 "CHALL": "a council chamber with plain walls of large pale limestone blocks and one low stone bench running in a half circle along the wall, lit by a few small clay oil lamps on ledges; no windows, no statues, no pictures, no arches",
 "CBG": "Behind there is only a plain wall of large pale limestone blocks in deep shadow",
 "MESS": "a messenger, a young bearded man with short black hair in a dusty knee-length grey tunic with a rope belt and a small shoulder bag",
 "SICK": "his olive-brown face thin, tired and shining with the sweat of fever, warm in colour, his eyes half closed, in a plain cream linen undertunic, covered to the chest by a brown wool blanket",
 "LAZF": "Lazarus, a Jewish man of about thirty-six with olive-brown skin, a long, gentle, oval face with strong cheekbones, large hazel eyes, thick, wavy, chestnut-brown hair to his ears and a full, short, chestnut-brown beard",
 "WRAPPED": "the body of a man wrapped from head to foot in clean, plain, cream-white linen, only a quiet, covered shape: no face, no hands and no skin to be seen",
 "BOUND": "a living, upright man wrapped in burial linen: a long, plain, cream-white linen sheet covers his whole body, narrow strips of clean linen are wound round it, round his wrists and round his ankles, and a separate plain linen cloth is wrapped round his head and hides his whole face; the linen is clean and dry, not torn, not rotten, no blood, no skin to be seen",
})
VO = {"JS": b['voices']['JS'], "MT": "bf_emma", "MB": "af_heart", "DI": "am_eric", "TH": "am_echo", "JW": "bm_daniel", "JX": "am_michael -1", "PR": "bm_lewis", "CA": "bm_fable -2"}
J = lambda *v: {('JHN', 11, x): 'JS' for x in v}
SP = {**J(4, 7, 9, 10, 11, 14, 15, 23, 25, 26, 40, 41, 42, 43, 44), **{('JHN', 11, x): 'MT' for x in (3, 21, 22, 24, 27, 28)}, ('JHN', 11, 8): 'DI', ('JHN', 11, 12): 'DI', ('JHN', 11, 16): 'TH', ('JHN', 11, 32): 'MB',
      ('JHN', 11, 34): ['JS', 'JW'], ('JHN', 11, 36): 'JW', ('JHN', 11, 37): 'JX', ('JHN', 11, 39): ['JS', 'MT'], ('JHN', 11, 47): 'PR', ('JHN', 11, 48): 'PR', ('JHN', 11, 49): 'CA', ('JHN', 11, 50): 'CA'}
beats([('JHN', 11, 1, 53)], SP)
for b in author._beats: b['pause'] = {'16': 1.4, '27': 1.3, '34': 1.6, '35': 6.0, '42': 1.4, '43': 4.0, '44': 3.4, '45': 1.4}.get(b['id'][-2:], 0.85)      # silences for the assembly
HER = LIPS.replace('His', 'Her').replace('his', 'her')
SHAWL = " Her shawl stays over her hair and hangs still."
WET = " The face stays exactly as wet as it is painted: nothing runs down it."
SAME = " The number of people stays the same."

REF('REF-LAZARUS', "Character reference sheet of {LAZARUS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. He looks healthy, calm and grave. {SHEETBG}.")
REF('REF-CAIAPHAS', "Character reference sheet of {CAIAPHAS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.")

# ===== 11:1-6 the message
S('A01a', "{BETHANY}, in dull grey early morning light under a low, overcast sky; one house stands a little apart with an open, dark doorway. {EMPTY}. Wide view.",
  "A still painting: the houses and the sky do not change. Only the leaves of the olive tree in front stir a very little.")
S('A01b', "In {HROOM}: {LAZARUS}, lies sick on a low bed of straw and blankets, {SICK}; {MARTHA}, kneels on the left and lays a folded wet linen cloth on his brow, and {MARY_B}, sits on the right and holds his hand in both of hers. {THREE}. The walls are bare: nothing hangs on them. Medium view.",
  "The sick man breathes weakly; the woman on the left keeps the cloth on his brow; the woman on the right holds his hand. Nobody smiles. Exactly three people. The cloth does not drip." + SHAWL)
S('A02a', "Close view: a grown woman's two hands coming from long sleeves of dull teal-green wool lift a small, slim, sealed jar of smooth, milky-white alabaster out of a plain wooden chest lined with linen. {HANDS}. Exactly two hands, one jar. {NOWRITE}.",
  "The two hands hold the little jar and turn it a very little. It stays closed and nothing runs out. Exactly two hands.", 'I')
S('A02b', "{IMAGINED}. Seen from behind: a grown woman in a dull teal-green wool dress kneels bent low on a woven mat at the bare feet of a seated man of whom only the feet and the hem of an undyed wool tunic are seen; her long, dark-brown hair is let down and falls forward over his feet. No face is seen. A small white alabaster jar stands on the mat beside her. Medium view.",
  "She stays bent low and still; only her shoulders rise and fall with her breath. The jar does not move. No face is ever seen.")
S('A03a', "At the open door of a limestone house at dawn: {MARTHA}, on the left and {MARY_B}, in the middle speak urgently to {MESS}, who stands on the right, ready to run; Martha's arm points down the road. {THREE}. {GRAVE}. Medium view.",
  "The woman in brick-red speaks a few urgent words, her arm staying stretched out; the young man listens and nods once; the woman in teal stands still. Exactly three people." + HER + SHAWL)
S('A03b', "On {JORDAN}: {MESS}, out of breath and dusty, stands on the left and gives his message with open hands to {JESUS}, who stands on the right; behind Jesus stand {PETER}, and {ANDREW}. {FOUR}: four men. {TASSEL}. Medium-wide view.",
  "The young man speaks a few breathless words with open hands; the three others listen without moving, their lips closed. Exactly four men." + LIPS + MANT)
S('A04a', "On {JORDAN}: {JESUS}, on the right, lays his hand on the shoulder of {MESS}, on the left, and answers him with calm certainty. {TWO}. {JBG}. Medium view.",
  "The man in the cream mantle speaks a few calm words, his hand resting on the other's shoulder; the young man listens with closed lips. Exactly two men." + LIPS + MANT)
S('A04c', "{EMPTY}. Before sunrise a dark range of bare hills lies under a wide sky, and along its whole edge rests one long, low, clear band of soft golden light. {FORMLESS}. No sun. Very wide view.",
  "A still painting: the band of light stays exactly as it is painted, with no sun disc, no rays and no beams. Only the thin grass in front stirs a very little.", 'I')
S('A05a', "{MEMORY}. In a whitewashed village room by lamplight {JESUS}, sits on a mat at a low round tray with bread, together with {LAZARUS}, on the left, {MARTHA}, and {MARY_B}, on the right; they are friends, at ease and quietly glad, with closed lips. {FOUR}. {NOHALO}. The wall behind their heads is plain dark brown and unlit. Medium view.",
  "The four sit together; the man in wheat-yellow says a few quiet words and the others listen. Exactly four people. The bread stays on the tray." + LIPS + MANT + SHAWL, 'I')
S('A06a', "On {JORDAN}, at dusk under a dim violet-grey sky: {JESUS}, sits alone on a stone at the water's edge and looks across the river toward the dark hills, seen from the side. {ONE}. {NOHALO}. Wide view.",
  "He sits quite still and looks across the river. The river is a flat painted surface and does not change. Exactly one person." + MANT + SKY)
S('A06b', "{MARTHA}, stands in the open doorway of a limestone house in the grey dusk, one hand on the door post, and looks down a long, empty road for someone who does not come. {ONE}. The road is empty. Medium-wide view.",
  "She stands still and looks down the road; slowly her hand sinks from the door post. Nobody comes. Exactly one woman." + SHAWL + SKY, 'I')
# ===== 11:7-16 the disciples
S('A07a', "On {JORDAN}, in early morning light: {JESUS}, has risen and points with his arm across the river toward the bare hills in the west; {PETER}, {JOHN_Z}, and {THOMAS}, sit on the ground round him and look up in surprise. {FOUR}: four men. {TASSEL}. Medium-wide view.",
  "He speaks a few clear words, his arm staying stretched out; the three seated men look up at him and do not move. Exactly four men." + LIPS + MANT)
S('A08a', "{ANDREW}, on the left, {JAMES_Z}, in the middle and {PHILIP}, on the right, stand close together and speak in alarm to someone in front of them, their brows drawn up, one hand raised in warning. {THREE}: three grown, bearded men. {JBG}. {GRAVE}. Medium view.",
  "The man on the left speaks a few anxious words; the two others look at him and then ahead, their lips closed. Exactly three men." + LIPS)
S('A08b', "{MEMORY}. Close view: four or five men's fists, coming from sleeves of dark brown and grey wool, each closed round a rough grey stone, in front of plain pillars of white limestone. {HANDS}. Nobody is struck.",
  "The fists tighten round the stones and stay where they are. No stone is thrown. The number of hands stays the same.")
S('A09a', "{JESUS}, stands on the river bank in bright morning light and answers calmly, one open hand lifted a little toward the bright sky. {ONE}. {JBG}. {NOHALO}. Medium view, from the waist up.",
  "He speaks quietly, his hand staying where it is." + LIPS + EYES + MANT + SKY)
S('A09b', "A bearded traveller in a brown tunic and a grey mantle walks with a sure step along a stony hill path in full, clear daylight, every stone and every thorn bush distinct, his staff straight and plain in his hand. {ONE}. Seen from the side. {NOHALO}. Wide view.",
  "He walks steadily on in the direction he already faces, seen from the side the whole time, staying the same size. Exactly one man." + AIR + SKY)
S('A10a', "The same stony hill path in almost complete darkness without a moon: a bearded traveller in a brown tunic and a grey mantle has struck his foot against a stone and stumbles, one arm stretched out before him, feeling for something to hold. {ONE}. No lamp, no light. Wide view, deep blue-black tones.",
  "He sways and gropes with his outstretched hand and stays on his feet. It stays dark: no light and no star appears. Exactly one man.")
S('A11a', "Close view of the face of {JESUS}, from the chest up, speaking with quiet tenderness, his eyes lowered in thought. {ONE}. {JBG}.",
  "He speaks a few quiet words." + LIPS + EYES + MANT)
S('A12a', "{PETER}, on the left, relieved, spreads one hand and speaks; {ANDREW}, in the middle and {JAMES_Z}, on the right, nod, their faces eased, lips closed. {THREE}: three men. {JBG}. Medium view.",
  "The man on the left speaks a few easy words; the two others nod once. Exactly three men." + LIPS)
S('A13a', "{IMAGINED}. {LAZARUS}, lies peacefully asleep on his side on a low bed under a brown wool blanket, one hand under his cheek, his face rested and healthy, in warm morning light. {ONE}. {HBG}. Medium-close view.",
  "He sleeps; only the blanket over his chest rises and falls slowly. His eyes stay closed.")
S('A13b', "Inside a small, dark rock chamber cut into limestone lies {WRAPPED}, on a low stone bench, in the last faint grey light. {NOPEOPLE} but this one covered shape. No lamp, no writing. Medium-wide view.",
  "A still life: nothing moves at all. The covered shape lies perfectly motionless from the first frame to the last and the dim light stays the same.")
S('A14a', "On {JORDAN}: {JESUS}, stands on the right and says something plainly and gravely; {PETER}, {JOHN_Z}, and {ANDREW}, stand before him on the left, struck silent, their faces fallen. {FOUR}: four men. {TASSEL}. {GRAVE}. Medium view.",
  "The man in the cream mantle speaks a few plain words; the three others stand frozen with closed lips; one lowers his eyes. Exactly four men." + LIPS + MANT)
S('A15b', "On {JORDAN}: {JESUS}, seen from the side, has taken his plain straight staff and has turned to a path that leads away to the right; he looks back over his shoulder at someone behind him with an inviting, open hand. {ONE}. Medium-wide view.",
  "He stands and speaks a few words over his shoulder, his open hand held out. He does not walk on. Exactly one man." + LIPS + MANT)
S('A16a', "{THOMAS}, on the left, resolute and grim, grips the arm of {PHILIP}, on the right, and speaks to him and to {JOHN_Z}, who stands behind them. {THREE}: three grown, bearded men. {JBG}. {GRAVE}. Medium view.",
  "The man in moss-green speaks a few firm words, his hand on the other's arm; the two others look at him with closed lips. Exactly three men." + LIPS)
S('A16b', "Seen from far behind and a little above, small in a wide desert land: a small company of thirteen men climbs one behind the other up a steep, stony road between bare, tawny hills. The leader, highest up and a little ahead, is a man in a cream mantle; the twelve who follow him in a loose line wear plain wool tunics and mantles of brown, green, ochre, wine-red, slate-blue and grey. All backs to us. Nobody else is on the road. {NOHALO}. Clear daylight, a pale blue sky. Very wide view.",
  "The small group walks slowly on up the road, seen from behind the whole time, all staying small." + SAME + AIR + SKY)
# ===== 11:17-31 Bethany
S('B17a', "{SLAB}. {NOPEOPLE}. Overcast, silvery daylight; a few withered flowers lie on the ground before the stone. Medium-wide view.",
  "A still life: the stone lies across the entrance and does not move; no gap appears. Only the olive leaves above stir a very little.")
S('B18a', "{EMPTY}. In the foreground on the slope of a hill lies {BETHANY}; from it a pale road runs over the ridge of the hill, and far beyond the ridge, small in the haze, stand the walls of a great limestone city. Overcast daylight. Very wide view from above.",
  "A still painting: nothing moves but the olive leaves in the foreground. The road stays empty and the city stays far away.")
S('B19a', "On the road over the hill come {MOURNERS}, about ten of them, walking slowly toward {BETHANY}, seen from behind, all with their backs to us, going toward the village. Overcast daylight. Wide view.",
  "The people walk slowly on toward the village, seen from behind the whole time." + SAME + AIR + SKY)
S('B19b', "In {HROOM}: {MARTHA}, and {MARY_B}, sit close together on a mat on the floor in the middle, pale and worn with weeping; around them sit and stand {MOURNERS}, and one old woman lays her hand on Mary's shoulder. {GRAVE}. Medium-wide view.",
  "The two sisters sit still with lowered eyes; the old woman's hand rests on the one sister's shoulder; the others sit quietly. Lips stay closed." + SAME + SHAWL)
S('B20a', "{MARTHA}, hurries out of the last houses of {BETHANY}, onto the road, holding her shawl at her throat with one hand, her face strained with grief and hope. {ONE}. Overcast daylight. Seen from the side. Medium-wide view.",
  "She walks quickly on in the direction she already faces, seen from the side, staying the same size. Exactly one woman. She does not look at the viewer." + SHAWL + AIR)
S('B20b', "In {HROOM}: {MARY_B}, sits alone on a mat against the wall, her knees drawn up under her dress and her arms round them, staring at the floor. {ONE}. {HBG}. Medium view.",
  "She sits quite still like a portrait and stares at the floor; only her breath moves. Her mouth does not move at all." + SHAWL)
S('B21a', "At {EDGE}: {MARTHA}, on the left, has come up to {JESUS}, on the right, and stands before him with open, empty hands. {TWO}. {TASSEL}. {GRAVE}. Medium-wide view.",
  "The woman speaks a few sorrowful words with open hands; the man stands still and looks at her with compassion, his lips closed. They do not touch. Exactly two people." + HER + SHAWL + MANT)
S('B21b', "Close view of the face of {MARTHA}, turned to the right, speaking, her eyes red with weeping, reproach and trust in her look. {ONE}. {EDGEBG}. {NOHALO}.",
  "She speaks a few quiet words. She does not smile." + HER + WET + SHAWL)
S('B23a', "Close view of the face of {JESUS}, from the chest up, turned to the left, speaking with great calm and kindness to someone before him. {ONE}. {EDGEBG}.",
  "He speaks a few quiet words." + LIPS + EYES + MANT)
S('B24a', "At {EDGE}: {MARTHA}, on the left, nods wearily and answers, one hand pressed to her breast; {JESUS}, seen half from behind on the right, listens. {TWO}. {EDGEBG}. {GRAVE}. Medium view.",
  "The woman speaks a few words and nods once; the man stands still and does not speak. They do not touch. Exactly two people." + HER + SHAWL + MANT)
S('B24b', "{IMAGINED}. {EMPTY}. A wide hillside of old rock-cut graves at daybreak: many low, square, dark openings in the pale rock, and before every one its stone lies rolled aside; the whole sky above is one even, soft, golden brightness. {FORMLESS}. No sun. Wide view.",
  "A still painting: the open graves and the sky stay exactly as they are painted. Nothing comes out and no figure appears. Only the grass in front stirs a very little.")
S('B25a', "At {EDGE}: {JESUS}, on the right, faces {MARTHA}, on the left, and speaks with quiet authority, one hand held open before his own breast; she looks at him with wide eyes. {TWO}. {TASSEL}. Medium view.",
  "The man speaks calmly, his hand staying at his breast; the woman listens with closed lips and does not move. They do not touch. Exactly two people." + LIPS + MANT + SHAWL)
S('B25b', "Very close view of the face of {JESUS}, looking straight ahead with a clear, steady, living look, speaking. {ONE}. The background is plain, soft, grey-green and darker than his face.",
  "He speaks a few quiet words, his eyes steady. No zoom, no pull-back." + LIPS + EYES)
S('B26a', "{IMAGINED}. Seen from behind: men, women and children of all ages in simple coloured wool clothes walk together through a green meadow toward a wide, clear, soft morning brightness at the end of the land. All backs to us. {FORMLESS}. No building. Wide view.",
  "The people walk slowly on, seen from behind the whole time, all keeping their places. The soft brightness stays exactly as it is painted: no sun disc, no rays." + SAME, 'I')
S('B26b', "Over the shoulder of {JESUS}, who is seen from behind on the right, we see {MARTHA}, on the left, listening to his question with parted lips, a dawning thought in her wet eyes. {TWO}. {EDGEBG}. Medium-close view.",
  "She listens and breathes in slowly; the man stands still, seen from behind the whole time. Exactly two people." + WET + SHAWL + MANT)
S('B27a', "At {EDGE}: {MARTHA}, on the left, stands upright before {JESUS}, on the right, both hands crossed on her breast, and speaks her belief aloud with a firm, open face. {TWO}. {TASSEL}. Medium view.",
  "The woman speaks firmly, her hands staying on her breast; the man listens, his lips closed. They do not touch. Exactly two people." + HER + SHAWL + MANT)
S('B27b', "Close view of the face of {MARTHA}, lifted a little, speaking with certainty, her eyes wet and bright, her worn face calm. {ONE}. {EDGEBG}. {NOHALO}.",
  "She speaks a few firm words, her eyes steady." + HER + WET + SHAWL)
S('B28a', "In {HROOM}: near the doorway {MARTHA}, on the left, bends to {MARY_B}, on the right, one hand on her arm, and whispers to her aside; far behind them two mourning women in dark shawls sit on the floor with their backs to us. Exactly four people. {GRAVE}. Medium view.",
  "The woman in brick-red whispers a few words; the woman in teal only listens, her lips closed. A gap stays between their faces. Exactly four people." + SHAWL)
S('B29a', "In {HROOM}: {MARY_B}, has sprung to her feet from the mat and turns to the bright doorway on the right, one hand stretched out before her, her face awake with longing. {ONE}. Medium-wide view.",
  "She stands and breathes quickly, her hand stretched toward the light; she takes only one small step. Exactly one woman." + SHAWL)
S('B30a', "At {EDGE}: {JESUS}, sits waiting on the low field-stone wall; {PETER}, {THOMAS}, and {JOHN_Z}, stand under the olive trees a few steps behind him and look down the road. {FOUR}: four men. {TASSEL}. Wide view.",
  "The four men wait; the seated man lifts his eyes a little toward the road. Nobody walks. Exactly four men." + MANT + SKY)
S('B31a', "In {HROOM}: {MOURNERS}, six of them, sit on the floor and look up all together, surprised, toward the bright doorway on the right; an empty mat lies in the middle. No woman in teal. {GRAVE}. Medium-wide view.",
  "The six people look toward the doorway; one old man begins to rise and stays bent. Exactly six people." + SAME, refs=[])
S('B31b', "In {LANE}: far ahead a woman in a dull teal-green dress and a long grey-green shawl hurries away from us; behind her, nearer to us, follow {MOURNERS}, about eight of them. All are seen from behind, all backs to us. Wide view.",
  "They all walk on away from us, seen from behind the whole time; the woman in teal stays far ahead." + SAME + AIR)
# ===== 11:32-37
S('B32a', "At {EDGE}: {MARY_B}, has fallen on her knees at the feet of {JESUS}, her hands flat on the ground before his sandals, her head bowed low; he stands on the right and bends toward her. {TWO}. {TASSEL}. Medium-wide view.",
  "The kneeling woman's shoulders shake a little; she stays on her knees with bowed head; the man stands bent toward her and does not touch her. Exactly two people." + SHAWL + MANT)
S('B32b', "Close view, from above, of the lifted face of {MARY_B}, wet with tears, speaking, broken with grief. {ONE}. Behind her there is only stony ground. {NOHALO}.",
  "She speaks a few broken words. She does not smile, the corners of her mouth stay down." + HER + WET + SHAWL)
S('B33a', "At {EDGE}: {MOURNERS}, about nine of them, stand close together and weep, some with a hand over the eyes, some with a shawl held before the mouth. All eyes are lowered. {GRAVE}. Medium-wide view.",
  "The people stand and weep quietly, each keeping the posture he is painted in; only shoulders and breath move." + SAME)
S('B33b', "Close view of the face of {JESUS}, from the chest up, deeply troubled: his brows drawn together in pain, his jaw tight, his eyes on someone who kneels below him outside the picture. {ONE}. {EDGEBG}.",
  "He breathes in deeply through closed lips, his brows tight with sorrow; his lips stay closed." + EYES + MANT)
S('B34a', "At {EDGE}: {JESUS}, stands on the left in side view, turned to the right, and asks a question; {MARTHA}, and {MARY_B}, stand in the middle, leaning on each other; a grey-bearded man in a charcoal-grey mantle stands on the right, looks at Jesus and points with his arm away to the right, along a path that leads between the olive trees out of the picture. {FOUR}. {GRAVE}. Medium view.",
  "The grey-bearded man says a few words, his arm staying stretched out toward the path; the others look where he points. Exactly four people." + LIPS + MANT + SHAWL)
S('B35a', "Close view of the face of {JESUS}, in three-quarter profile, weeping silently: tears stand in his eyes and his cheeks are wet, his lips closed, his whole face open in grief. {ONE}. The background is plain, dull grey and darker than his face.",
  "He weeps in silence: his eyes close slowly and open again, and he breathes. His lips stay closed. He does not smile." + WET + EYES + MANT)
S('B35b', "Seen from a little distance: {JESUS}, stands among the olive trees with bowed head, one hand over his eyes, his shoulders bent with weeping. {ONE}. Overcast, silvery daylight. {NOHALO}. Medium-wide view.",
  "He stands bowed with his hand over his eyes; only his shoulders move with his breath. Exactly one man." + MANT + SKY)
S('B36a', "Two {MOURNERS}, a grey-bearded man in charcoal grey on the left and an old woman in dark brown on the right, stand side by side, deeply touched; he bends to her and says something quietly, his open hand pointing ahead. {TWO}. {EDGEBG}. Medium view.",
  "The old man says a few quiet words; the old woman nods slowly with closed lips. Exactly two people." + LIPS)
S('B37a', "Two bearded men in dark-brown and dull-blue mantles stand apart with folded arms and doubtful, critical faces; the one on the left speaks behind his hand to the one on the right. {TWO}. {EDGEBG}. {GRAVE}. Medium view.",
  "The man on the left mutters a few words; the other listens, frowning, and shakes his head once. Exactly two men." + LIPS)
S('B37b', "{MEMORY}. Close view: the strong brown hand of a working man, coming from a sleeve of undyed wool, spreads a little wet grey clay with two fingers over the closed eyelids of a bearded, sunburnt man with untidy black-brown hair. Only this one hand and this one face. {NOHALO}.",
  "The two fingers rest quite still on the closed eyelid; the man breathes. The eyes stay closed and the clay stays where it is. Exactly one hand and one face.")
# ===== 11:38-44 the tomb
S('C38a', "{JESUS}, seen from behind, stands alone a few steps before {SLAB}. He faces the grey slab, his head bowed, his fists closed. {ONE}. Overcast daylight. Wide view.",
  "He stands still before the stone, seen from behind the whole time; only his shoulders rise and fall. The stone does not move. Exactly one man." + MANT)
S('C39a', "In the middle of the picture: {SLAB}. {JESUS}, stands on the left and points with his outstretched arm at the grey slab; {PETER}, {JAMES_Z}, and a bearded man in a charcoal-grey tunic stand on the right beside the stone and look at him, startled. {FOUR}: four men. {TASSEL}. Medium-wide view.",
  "The man in the cream mantle says a few firm words, his arm staying stretched out; the others do not move. The stone stays where it is. Exactly four men." + LIPS + MANT)
S('C39b', "{MARTHA}, on the left, has stepped before {JESUS}, on the right, and lifts one hand in alarm to hold him back, her other hand holding the edge of her shawl before her mouth and nose. {TWO}. {ROCKBG}. {GRAVE}. Medium view.",
  "The woman speaks a few alarmed words behind the edge of her shawl, her lifted hand staying where it is; the man looks at her calmly with closed lips. They do not touch. Exactly two people." + SHAWL + MANT)
S('C40a', "{JESUS}, on the right, looks at {MARTHA}, on the left, with deep, steady kindness and asks her something; her hand has sunk and she looks up at him. {TWO}. {ROCKBG}. {TASSEL}. Medium-close view.",
  "The man speaks a few quiet words; the woman looks at him with closed lips and does not move. They do not touch. Exactly two people." + LIPS + SHAWL + MANT)
S('C41a', "At the burial cave in the pale limestone rock: {PETER}, {JAMES_Z}, and a bearded man in a charcoal-grey tunic push with all their strength, shoulders and hands against the big, thick, rough slab of grey limestone; it has moved aside a little way to the left and a strip of black opening shows at its right edge. {THREE}: three men. No tools, no ropes, no levers. Medium view.",
  "The three men strain with shoulders and hands against the stone; the stone stays exactly where it is. Exactly three men." + AIR)
S('C41b', "Before {OPENT}: {JESUS}, stands on the right in side view, his head tilted back and his eyes lifted to the pale grey sky, his hands open at his sides, praying. {ONE}. No light beam, no opening in the clouds. Medium-wide view.",
  "He speaks quietly toward the sky, his hands staying open at his sides. The opening stays black and empty. Exactly one man." + LIPS + MANT + SKY)
S('C42a', "Among the olive trees {MARTHA}, and {MARY_B}, hold each other by the hand in the front, and behind them {MOURNERS}, about eight of them, stand close together; all look with wide eyes and held breath toward the left. {GRAVE}. Medium-wide view.",
  "All stand quite still and keep looking in the direction in which they are painted; only their breath moves. Lips stay closed, no one looks at the viewer." + SAME + SHAWL)
S('C42b', "Close view of the face of {JESUS}, his eyes lifted, speaking to his Father with trust, in even, grey daylight. {ONE}. {ROCKBG}.",
  "He speaks a few quiet words, his eyes lifted. The sky light stays the same: no ray and no beam." + LIPS + EYES + MANT)
S('C43a', "{JESUS}, stands with his feet set firmly apart, in side view, and calls with a loud voice toward the left, his mouth open, one arm stretched out in command toward the black, low, square opening in the pale rock on the left. {ONE}. It is full, overcast, silvery daylight under a pale, light-grey sky, with olive trees behind him. Medium-wide view.",
  "He calls out one short, loud call, his arm staying stretched out toward the opening, and then stands still. The opening stays black and empty. Exactly one man." + MANT)
S('C43b', "Close, straight view into the low, square, black opening of a rock tomb, with rough edges of pale limestone; far inside, deep in the darkness, something pale can only just be guessed at. {NOPEOPLE}. No writing.",
  "Nothing moves; the darkness stays dark and the faint paleness stays deep inside, as it is painted. Nothing comes out.")
S('C44a', "In the low, square, black opening of {OPENT}, stands {BOUND}. {ONE}. He stands alone and upright just inside the opening in the grey daylight. Medium-wide view.",
  "He stands swaying a very little, his bound hands before him; he does not walk. The linen stays wrapped round his whole body and his face. Exactly one person.")
S('C44b', "{MOURNERS}, about nine of them, start back in awe among the olive trees: hands before their mouths, eyes wide, one old man sunk on his knees; all look toward the left. No one smiles. Medium-wide view.",
  "The people stand frozen in awe, each keeping the posture he is painted in; only their breath moves. No one looks at the viewer." + SAME)
S('C44c', "Before the pale limestone rock stands {LAZF}. He is still wrapped like a bundle in burial linen: a long, plain, cream-white linen sheet covers his whole body from the neck to the ground, wound round with narrow strips of linen, and his arms are hidden under it; only his head is free: his face is alive, his eyes open and dazzled by the light. He wears nothing yellow and no belt. On the left {MARTHA}, and on the right {MARY_B}, unwind with careful hands the first loose linen strips from his shoulders. {THREE}. {ROCKBG}. Medium view.",
  "The two women hold the loose linen in their hands and look at his face; the man blinks slowly in the light and breathes. The linen stays wrapped round his body up to the neck. Exactly three people." + SHAWL, refs=['MARTHA', 'MARY_B'])
S('C44d', "Close view: in the middle {LAZF}, his eyes closed, alive and warm, his neck and shoulders wrapped in plain, cream-white burial linen, nothing yellow; {MARY_B}, on the left and {MARTHA}, on the right, press their wet faces against his cheeks. {THREE}. {ROCKBG}. {NOHALO}. {GRAVE}. Heads and shoulders only, no hands.",
  "The three hold their heads together and only breathe, each face staying as it is painted; nobody smiles. Exactly three people." + WET + SHAWL, 'D', refs=['MARTHA', 'MARY_B'])
S('C45a', "{MOURNERS}, seven of them, look with wonder and new faith toward {JESUS}, who stands quietly on the left, seen half from behind; an old woman has gone down on her knees with folded hands. {TASSEL}. {ROCKBG}. Medium-wide view.",
  "The people look at him in silence; the old woman stays on her knees. The man in the cream mantle stands still. Lips stay closed." + SAME + MANT)
# ===== 11:46-53 the council
S('C46a', "Seen from behind: two bearded men in dark-brown and dull-blue mantles walk quickly away along the pale road over the ridge toward a great limestone city in the distance, in the evening light. {TWO}. All backs to us. Wide view.",
  "The two men walk on quickly toward the city, seen from behind the whole time. Exactly two men." + AIR + SKY)
S('C46b', "In a plain stone court at dusk a bearded man in a dull-blue mantle on the left tells something eagerly with both hands to two {COUNCIL}, on the right, who listen with narrowed eyes. {THREE}: three men. {GRAVE}. Medium view.",
  "The man on the left speaks eagerly with small movements of his hands; the two others listen without moving, their lips closed. Exactly three men." + LIPS)
S('C47a', "In {CHALL}, at night: about fifteen {COUNCIL}, sit side by side on the stone bench in a half circle and talk to one another in agitation; {CAIAPHAS}, sits in the middle of them, silent. Wide view.",
  "The men on the bench turn their heads to one another and talk in low voices; no one stands up. The man in dark purple in the middle sits quite still." + SAME)
S('C47b', "An old, thin member of the Sanhedrin with a long white beard, in a cream linen robe and a wound white turban, has risen from the stone bench and spreads both open hands helplessly as he speaks; two bearded men in dark mantles sit on either side of him and look up at him. {THREE}: three men. {CBG}. Medium view.",
  "The standing old man speaks, his open hands staying spread; the two seated men look up at him with closed lips. Exactly three men." + LIPS)
S('C48a', "{IMAGINED}, but in dull grey and red-brown tones. Seen from behind, a long column of {SOLDIERS}, with plain spears held upright marches on a road toward a great walled city of pale limestone on a hill, with a tall, plain, square white sanctuary above its roofs. No banners, no eagles. All backs to us. Very wide view.",
  "The column stays small and seen from behind; the men only shift a little where they stand. The spears stay upright. No one new enters. The city and the sky stay exactly as they are painted.")
S('C48b', "Four {COUNCIL}, seen close, side by side on a stone bench in lamplight, with fear and worry in their faces, looking at one another and at the floor. {FOUR}: four men. {CBG}. {GRAVE}. Medium-close view.",
  "The four men sit in silence; one rubs his beard, one looks at the floor. Lips stay closed. Exactly four men.")
S('C49a', "In {CHALL}, at night: {CAIAPHAS}, has risen from the middle of the bench and stands over the others with cold impatience, one hand raised flat to silence them; three {COUNCIL}, on either side look up at him. Medium-wide view.",
  "The standing man speaks a few cold words, his hand staying raised; the seated men look up at him and do not move." + SAME + LIPS)
S('C50a', "Close view of the face of {CAIAPHAS}, speaking with cool, weighed calm, his heavy-lidded eyes moving from one to another. {ONE}. {CBG}. {NOHALO}.",
  "He speaks slowly and coolly, his eyes moving a little to one side." + LIPS + EYES)
S('C50b', "{IMAGINED}. Seen from high above: one single man in a cream mantle stands alone in the middle of a wide, empty, paved square, and far behind him, at the edge of the square, stands a great dark multitude of people. No faces can be made out. No crosses, no soldiers. Very wide view.",
  "A still painting: the lone man stands quite still in the middle and the multitude stays at the edge. Nobody walks into the empty square.", 'I')
S('C51a', "{CAIAPHAS}, stands in the dim council chamber, his own words still on his lips, and looks with a slight, puzzled frown past us into the darkness; lamplight on one half of his face, the other half in deep shadow. {ONE}. {CBG}. {NOHALO}. Medium view, from the waist up.",
  "He stands still, his lips closed; his eyes move slowly to one side. The lamplight stays the same.", 'D')
S('C52a', "{IMAGINED}. {FORMLESS}. In a wide, open land at daybreak many small groups of people of all peoples, in simple clothes of many colours, come from every side along many paths that all lead toward one green hill in the middle. No building, no figure on the hill. Very wide view from high above.",
  "The small groups move a very little along their paths toward the hill, all staying small. The green hill stays empty. The light stays exactly as it is painted: no sun disc, no rays.", 'I')
S('C52b', "{IMAGINED}. Close view: the hands of six people, old and young, men and women, with light-brown, olive, dark-brown and black skin, coming from wool sleeves of different colours, clasp one another in one close circle. {HANDS}. {NOWRITE}.",
  "The hands hold one another quietly in the circle; the grip tightens a very little. The number of hands stays the same.", 'I')
S('C53a', "In {CHALL}, late at night: {CAIAPHAS}, and four {COUNCIL}, stand close together with their heads bent toward each other round one small clay oil lamp on a ledge, whispering, their long shadows on the wall. Exactly five men. {GRAVE}. No weapons. Medium view.",
  "The five men stand with bent heads and whisper; nobody takes a step. The small flame and the shadows stay as they are painted. Exactly five men.")
S('C53b', "{EMPTY}. Night over the hill of {BETHANY}, a few small lamplit doorways, and far beyond the ridge the dark walls of the great city under a heavy, starless sky. Very wide view.",
  "A still painting: the small lights stay as small as they are painted, no new light appears and the clouds do not move. Only the olive leaves in front stir a very little.", 'I')

NOTES = {
 "T": "Everything the verses name: the sick man in Bethany and his sisters, the message, the two days, the talk of day and night, sleep and death, Thomas's word, the four days, the consolers, Martha on the road and Mary in the house, the falling at his feet, the weeping, the cave with a stone laid across it, the stone taken away, the raised eyes, the loud call, the man bound hand and foot with a cloth round his face, the unwrapping, the report, the council, Caiaphas.",
 "I": "Jesus's appearance (historical assumption, PIPELINE.md). The place where the message reaches him is the far side of the Jordan (John 10:40). The house, the tomb among olive trees and the council chamber are not described in the text. The disciples who speak in 11:8 and 11:12 are not named; the message of 11:3 is given in Martha's voice. The mourners are neighbours and friends in dark wool. Caiaphas wears fine everyday dress, not the vestments of the temple service. Things only spoken of (the anointing of 11:2, the last day, the coming of the Romans, the gathering of the scattered) are painted as imagined.",
 "D": "The three embracing after the unwrapping (C44d); Caiaphas looking puzzled after his own words (C51a).",
 "choices": "John 11:1-53 is spoken complete. When Lazarus died in relation to the message is not worked out in the picture. 11:2 looks forward to John 12:3 and is shown without a face; she is not identified with the woman of Luke 7. What moved Jesus in 11:33 and 11:38 (grief, anger or both) is not decided: his face shows pain. No decay and no dead face is shown; the body is a wrapped shape. No light, glow or effect accompanies the raising. The men who plot are painted as individuals under fear of Rome (11:48), without caricature; many of those present believe (11:45). 11:51-52 is John's own comment and is spoken by the narrator; no cross is shown.",
}
finish(ID, "Lazarus, Come Out", "John 11:1-53", C, B, VO, [k + ': ' + v for k, v in NOTES.items()],
       ["Every spoken word is Scripture: John 11:1-53, complete.", "The imagery is artistic interpretation."], a['style'])
if os.path.exists(f'episodes/{ID}/shots.json'):      # laid by pipeline/lay.py
    p = f'episodes/{ID}/episode.json'; e = json.load(open(p)); e.update(json.load(open(f'episodes/{ID}/shots.json'))); json.dump(e, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
