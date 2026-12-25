#!/usr/bin/env python3
"""Builds episodes/s08e05b/episode.json (Matthew 18:1-5, 10-14, 21-35; Luke 9:51-62; 10:25-42). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's08e05b'; a = L('s08e01a'); b = L('s08e02b'); c2 = L('s08e02c'); d = L('s08e04c')
C = {'JESUS': a['characters']['JESUS'], **{k: b['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z']}}
C['MARTHA'] = {"name": "Martha", "ref": "refs/REF-MARTHA.jpg", "voice": "bf_emma",
  "desc": "Martha of the village, a mature, sturdy, capable Jewish woman of about forty with olive-brown skin, a broad, square face with strong cheekbones, a firm jaw, fine lines round her dark brown eyes and straight dark brows, black-brown hair pinned up under a knotted head shawl of russet-brown linen, in an ankle-length, long-sleeved dress of dull brick-red wool closed to the neck with a plain oatmeal-coloured linen apron cloth tied round her waist"}
C['MARY_B'] = {"name": "Mary the sister of Martha", "ref": "refs/REF-MARY-BETHANY.jpg", "voice": "af_heart",
  "desc": "Mary the sister of Martha, a mature adult Jewish woman of about thirty-three with olive-brown skin, a long, calm, oval face with strong cheekbones, a firm chin, fine lines beside her large, attentive hazel eyes and a straight nose, dark-brown hair pinned up under a long head shawl of soft grey-green linen, in an ankle-length, long-sleeved dress of dull teal-green wool closed to the neck with a cream woven belt"}
C['DEBTOR'] = {"name": "the servant who owed ten thousand talents", "ref": "refs/REF-DEBTOR.jpg", "voice": "",
  "desc": "the king's high servant, a well-fed man of about forty-five with olive-brown skin, a fleshy, oval face with heavy-lidded dark eyes, a hooked nose and full cheeks, smooth, oiled black hair to his ears and a neat, short, pointed black beard, in an ankle-length robe of rich mustard-yellow wool with a wide wine-red sash and leather sandals"}
C['SAMARITAN'] = {"name": "the Samaritan", "ref": "refs/REF-SAMARITAN.jpg", "voice": "",
  "desc": "the Samaritan traveller, a sun-browned man of about forty-five with a lean, weather-lined, square face, kind dark eyes under thick brows, short, thick, dark-brown hair with grey at the temples and a full, short, grey-streaked brown beard, in a knee-length tunic of dull red wool with an ochre sash and a travel-worn mantle of brown and ochre stripes, with high laced sandals"}
C['LAWYER'] = {"name": "the expert in the law", "ref": "refs/REF-LAWYER.jpg", "voice": "bm_lewis",
  "desc": "the expert in the law, a learned Jewish man of about fifty with olive-brown skin, a long, narrow, clever face with a high forehead, a thin nose, sharp dark eyes and arched brows, a long, well-combed, dark-grey beard, a wound head cloth of cream linen, in an ankle-length tunic of dark grey wool and a long, dark-blue mantle with white tassels at its corners"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'NOWRITE']}
B.update({k: b['blocks'][k] for k in ['EMPTY', 'FOUR', 'TASSEL']}); B['DISC'] = d['blocks']['DISC']; B['SAMAR'] = c2['blocks']['SAMAR']
B.update({
 "HOUSE": "the plain room of a village house in Capernaum with walls of rough black basalt stone, a low beamed ceiling and woven mats on the earth floor, lit by soft daylight from an open doorway outside the picture; no windows, no furniture, no tools",
 "HOUSEBG": "Behind there is only a plain, bare, rough wall of dark basalt stone",
 "CHILD": "a little Jewish boy of about four with olive-brown skin, a round face, big dark eyes and short, tousled black curls, in a knee-length tunic of undyed oatmeal wool, barefoot, who reaches no higher than a man's hip",
 "SHEPHERD": "a shepherd, a lean, sun-browned Jewish man of about forty with a short brown beard and a plain brown head cloth, in a knee-length tunic of undyed grey-brown wool with a rope belt, a plain straight staff without a crook",
 "HILLS": "open, stony green hills in Judea with scattered thorn bushes, under a pale evening sky; no buildings, no fences",
 "KING": "a king in a story, a dignified man of about fifty-five with olive-brown skin, a strong, calm face and a trimmed, steel-grey beard, a narrow, plain gold band on his short grey hair, in a long robe of deep purple wool with a broad dark-blue border",
 "HALL": "the king's hall: a tall, plain room with smooth walls of pale limestone and four thick, plain, round stone pillars, a paved stone floor and soft daylight from the left; no windows, no arches, no writing, no statues",
 "HALLBG": "Behind there is only a plain wall of pale limestone in shadow",
 "STEWARDS": "court servants, bearded Jewish men with bare heads in plain ankle-length tunics of grey, brown and dull green wool",
 "FELLOW": "a poorer servant, a thin man of about thirty with olive-brown skin, a narrow, anxious face, short, curly brown hair and a short, thin brown beard, in a plain, patched, knee-length tunic of faded blue-grey wool",
 "WIFE": "his wife, a grown woman of about forty in a dark-green wool dress and a cream head shawl",
 "KIDS": "their two children, a boy of about ten in a brown tunic and a girl of about seven in an ochre dress",
 "JAILERS": "two broad, bearded jailers in short dark-brown tunics with leather belts, bareheaded, without weapons",
 "LANE": "a paved lane between plain limestone house walls in dull daylight; no arches, no signs",
 "ROAD": "a stony country road through the green hills of Samaria in clear morning light under a pale blue sky with a few white clouds",
 "ROADBG": "Behind there are only green and stony hills in daylight, out of focus: no houses, no people",
 "SVILL": "a small village of low, flat-roofed houses of grey field stone and mud brick on a hillside with olive trees; no domes, no towers, no arches",
 "YOUNG": "an eager young Jewish man of about twenty-five with olive-brown skin, a clean, open face, wavy brown hair and a short, soft brown beard, in a good tunic of sky-grey wool with a white belt and a new tan mantle",
 "SON": "a grave Jewish man of about thirty-five with olive-brown skin, a heavy, sad face, straight black hair and a full black beard, in an ankle-length tunic of dark charcoal wool with a rope belt",
 "THIRD": "a hesitant, stocky Jewish man of about thirty with olive-brown skin, a round face, reddish-brown hair and a short reddish-brown beard, in a knee-length tunic of dull orange-brown wool and a dark-green mantle",
 "YARD": "a shady courtyard with a plain wall of pale limestone and one old fig tree, in soft daylight; no arches, no windows",
 "YARDBG": "Behind there is only a plain wall of pale limestone in soft shadow",
 "LISTEN": "bearded Jewish men in ankle-length tunics and tasselled mantles of brown, grey and dull green wool",
 "WADI": "the road from Jerusalem down to Jericho: a narrow, stony track winding down through a deep, bare desert ravine between steep, tawny and grey limestone cliffs, in hard, bright daylight under a pale blue sky; no trees, no buildings, no walls",
 "WADIBG": "Behind there are only bare, tawny limestone rocks in daylight, out of focus",
 "TRAV": "the traveller, a Jewish man of about thirty-five with olive-brown skin, a broad, honest face, short black hair and a short, full black beard",
 "HURT": "the wounded traveller, a Jewish man of about thirty-five with short black hair and a short, full black beard, robbed of his robe, his mantle and his sandals, in nothing but a torn, dusty, long undertunic of plain linen that covers him from the neck to the knees, with dark bruises on his face and arms, his eyes closed; no blood, no open wounds",
 "BANDITS": "robbers, rough, bearded men in short, ragged dark tunics with dark cloths wound over their heads and the lower half of their faces, with heavy wooden clubs in their hands",
 "PRIEST": "a priest on a journey, a stout, dignified Jewish man of about fifty-five with a long white beard, in a clean ankle-length robe of cream-white linen, a pale-grey tasselled mantle and a wound white linen turban, with a walking staff",
 "LEVITE": "a Levite on a journey, a slim Jewish man of about thirty-five with a short, well-kept brown beard, in an ankle-length tunic of pale grey linen, a dark-brown tasselled mantle and a small, plain, round white linen cap, with a cloth bundle on his back",
 "DONKEY": "a sturdy grey-brown donkey with a plain woven saddle cloth and a rope halter",
 "INN": "a plain roadside inn: one low, flat-roofed building of rough tawny stone round a walled yard, alone in bare desert hills; no towers, no arches, no signs",
 "INNROOM": "a small, plain inn room with rough stone walls and a low bed of straw and woollen blankets on the floor, lit by one small, open clay oil lamp on a wall ledge; no windows, no furniture",
 "KEEPER": "the innkeeper, a big, bald Jewish man of about fifty with a bushy black beard, in a knee-length brown tunic with rolled sleeves and a linen cloth over one shoulder",
 "MVILL": "a small village of low, flat-roofed houses of pale limestone among olive and fig trees on a hillside, in warm late-afternoon light under a clear pale-gold sky; no domes, no towers, no arches",
 "MROOM": "the plain main room of a village house with whitewashed, rough stone walls, a low beamed ceiling and woven mats and cushions on an earth floor, in warm late-afternoon light; no windows, no table, no chairs",
 "MBG": "Behind there is only a plain, whitewashed, rough stone wall",
 "COOK": "the cooking corner of a village house: a low clay hearth with a small fire under one round clay pot, a wooden board with flat round loaves, clay bowls with lentils, olives and cucumbers, against a rough whitewashed wall; no windows, no metal pans",
 "GRAVE": "Every mouth is closed; nobody smiles and nobody looks at the viewer",
})
VO = {"JS": b['voices']['JS'], "PE": "am_onyx 1", "DI": "am_eric", "JJ": "am_michael 1", "Y1": "am_puck", "Y2": "am_echo -1", "Y3": "am_liam", "LW": "bm_lewis", "MT": "bf_emma"}
J18 = {('MAT', 18, v): 'JS' for v in range(1, 36)}
beats([('MAT', 18, 1, 5), ('MAT', 18, 10, 10), ('MAT', 18, 12, 14)], {**J18, ('MAT', 18, 1): 'DI'})
beats([('MAT', 18, 21, 35)], {**J18, ('MAT', 18, 21): 'PE'})
beats([('LUK', 9, 51, 62)], {('LUK', 9, 54): 'JJ', ('LUK', 9, 57): 'Y1', ('LUK', 9, 58): 'JS', ('LUK', 9, 59): ['JS', 'Y2'], ('LUK', 9, 60): 'JS', ('LUK', 9, 61): 'Y3', ('LUK', 9, 62): 'JS'})
beats([('LUK', 10, 25, 42)], {**{('LUK', 10, v): 'JS' for v in range(26, 43)}, ('LUK', 10, 25): 'LW', ('LUK', 10, 27): 'LW', ('LUK', 10, 29): 'LW', ('LUK', 10, 37): ['LW', 'JS'], ('LUK', 10, 40): 'MT'})

for k, i in [('MARTHA', 'REF-MARTHA'), ('MARY_B', 'REF-MARY-BETHANY'), ('DEBTOR', 'REF-DEBTOR'), ('SAMARITAN', 'REF-SAMARITAN'), ('LAWYER', 'REF-LAWYER')]:
    REF(i, "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty. The face is serious, with closed lips. {SHEETBG}." % k)

# ===== Matthew 18:1-5, 10-14
S('A01a', "In {HOUSE}: {JESUS}, sits on a mat in the middle; {PETER}, {JAMES_Z}, {JOHN_Z}, and {ANDREW}, stand and crouch before him, and one of them asks a question with an open hand. Exactly five men in the picture. {TASSEL}. {GRAVE}. Medium-wide view.",
  "The man in the rust-brown tunic asks a short question; the other men wait and look at the seated man. Exactly five men from beginning to end." + LIPS + MANT)
S('A01b', "{JAMES_Z}, on the left, and {PETER}, on the right, stand shoulder to shoulder and measure each other with proud, sidelong looks, each with his chin a little raised. {TWO}. {HOUSEBG}. {GRAVE}. Medium-close view, from the chest up.",
  "The two men look at each other sidelong; each draws himself up a very little. Their lips stay closed. Exactly two men.", 'I')
S('A02a', "In {HOUSE}: {JESUS}, sits on a mat and holds out one open hand in welcome to {CHILD}, who comes to him with shy steps; behind them stand {PETER}, and {JOHN_Z}, and look on in surprise. Exactly three men and one child. {TASSEL}. Medium-wide view.",
  "The little boy takes one small, shy step and puts his hand into the open hand of the seated man; the two men behind stand still. Exactly three men and one child." + MANT)
S('A03a', "{CHILD}, stands quietly in the middle of a half circle of grown men, who are seen only from the waist down as a ring of wool tunics of brown, green, wine-red and slate-blue. The boy looks up trustingly. {HOUSEBG}. View at the height of the child's eyes. {NOHALO}.",
  "The little boy stands still, blinks and breathes; the men round him do not move at all. Exactly one child." + FROZEN)
S('A03b', "{JESUS}, sits with one hand resting on the shoulder of {CHILD}, who stands beside him on the left, and speaks earnestly to someone outside the picture on the right. {TWO}: one man and one little boy. {HOUSEBG}. Medium-close view.",
  "He speaks a few earnest, quiet words and looks to the right; the boy stands still beside him with closed lips. Exactly two people." + LIPS + MANT)
S('A04a', "{PETER}, a big, strong man, has gone down on both knees on the earth floor before {CHILD}, so that his bearded face is lower than the face of the little boy, and looks up at him, thoughtful and ashamed. {TWO}: one man and one little boy. {HOUSEBG}. Medium view from the side.",
  "The kneeling man bows his head a very little and stays on his knees; the boy looks at him quietly. Exactly two people. Their lips stay closed.", 'D')
S('A05a', "In {HOUSE}: {JESUS}, sits on a mat and has put both his arms gently round {CHILD}, who leans against his shoulder. His face is grave and kind with closed lips. {TWO}: one man and one little boy. {NOHALO}. Medium-close view.",
  "The man and the boy sit quite still; only their breathing moves them. Both his arms stay where they are painted. Exactly two people." + MANT)
S('A10a', "In the doorway of a basalt house a big bearded man in a dark-brown robe strides past with his head held high; beside the doorstep, low in the picture, {CHILD}, sits on the ground and looks up at him, unnoticed. {TWO}: one man and one little boy. Clear daylight. Medium-wide view.",
  "The man stands with his head high and looks away over the child; the little boy slowly looks up at him. Exactly two people." + AIR, 'I')
S('A10b', "Night in a poor village room: three small children in plain wool tunics lie asleep side by side under one brown blanket on a mat; soft, pale silver-golden light rests on them from above, from outside the picture. {FORMLESS}. Exactly three children, no one else. {HOUSEBG}.",
  "The three children breathe slowly in their sleep. The soft light stays exactly the same size, shape and brightness from the first frame to the last. No one else appears.", 'I')
S('A10c', "The height of heaven above the clouds: an immeasurable depth of golden-white radiance opens far above banks of calm, deep-blue cloud. {FORMLESS}. {EMPTY}.",
  "A still life: nothing moves; the banks of cloud and the radiance are a still painting. Only the light glimmers very softly. No beams, no rays, no figure and no bird appear.", 'I')
S('B12a', "{HILLS}. A great flock of white and cream sheep, far more than anyone can count at a glance, spreads grazing over a green slope; {SHEPHERD}, stands small at its edge and counts them with a stretched-out finger. {ONE}. Wide view.",
  "The shepherd stands still and moves his pointing hand a very little; the sheep graze where they are. No sheep walks away." + SKY + AIR)
S('B12b', "One single white sheep, all alone, stands lost between thorn bushes and grey rocks in a deep, shadowy gully at dusk and lifts its head as if it were calling. Exactly one sheep. {NOPEOPLE}.",
  "The single sheep stands in its place and turns its head a little to the side. Exactly one sheep." + SKY)
S('B12c', "{SHEPHERD}, seen from the side, climbs from left to right up a steep, stony slope at dusk, leaning on his straight staff and searching the thorn bushes with his eyes; far below behind him, very small, his flock lies on a green hill. {ONE}. Wide view.",
  "He leans on his staff, stands still for a moment and searches the slope with his eyes; far below the flock does not move. Exactly one man." + SKY + AIR)
S('B13a', "{SHEPHERD}, carries one white sheep across his shoulders, holding its legs with both hands before his chest; his weathered face is full of quiet joy, his lips closed. {ONE}. Exactly one sheep. Warm early-morning light, open hills behind him. Medium-close view.",
  "He stands and breathes with quiet joy; the sheep on his shoulders blinks. Both hands keep holding its legs. His lips stay closed." + SKY)
S('B13b', "In {HILLS}, in warm early light: {SHEPHERD}, seen from behind, walks with one white sheep across his shoulders back toward his great flock, which waits on a green slope. {ONE}. Wide view.",
  "He walks slowly on toward the flock, seen from behind the whole time; the flock stays where it is. Exactly one man." + SKY + AIR)
S('B14a', "{JESUS}, sits on a mat with {CHILD}, asleep in his arms against his shoulder, and speaks softly to {JOHN_Z}, who sits facing him on the right and listens. Exactly two men and one child. {HOUSEBG}. {TASSEL}. Medium view.",
  "He speaks a few quiet words; the child sleeps on without moving; the man on the right listens with closed lips. Exactly two men and one child." + LIPS + MANT)

# ===== Matthew 18:21-35
S('C21a', "{PETER}, on the left, comes close to {JESUS}, on the right, and asks him something with a troubled face and one open hand. {TWO}. {HOUSEBG}. {TASSEL}. {GRAVE}. Medium view.",
  "The man on the left asks a quiet question; the man on the right listens with closed lips. Exactly two men." + LIPS + MANT)
S('C21b', "Close view of {PETER}, who holds up his broad left hand, open and with all five fingers spread, before his chest and touches its fingertips one after another with the forefinger of his right hand, counting to himself, his brow furrowed. Both hands are empty: he holds nothing. {ONE}. {HOUSEBG}. His lips are closed.",
  "He looks at his spread hand and moves the pointing finger a very little. His hands keep their shape and size. Exactly one man with two hands.", 'D')
S('C22a', "Close view of {JESUS}, who answers with calm, serious kindness and looks at someone outside the picture on the left. {ONE}. {HOUSEBG}. From the chest up.",
  "He speaks a few calm words and keeps looking to the left. Exactly one man." + LIPS + EYES + MANT)
S('C23a', "In {HALL}: {KING}, sits on a plain, high-backed stone seat on the right; before him stand three {STEWARDS}, one with a flat wooden tablet in his arms, its face turned away from us. Exactly four men. {NOWRITE}. {GRAVE}. Wide view.",
  "The king sits still and looks from one servant to another; the servants stand and wait. Exactly four men from beginning to end.")
S('C24a', "In {HALL}: two grey-clad court servants lead {DEBTOR}, between them before {KING}, who sits on a plain stone seat on the right. The man in yellow hangs his head. Exactly four men. {GRAVE}. Medium-wide view.",
  "The man in yellow stands with hanging head between the two servants and trembles a little; the king looks at him. Nobody takes a step. Exactly four men.")
S('C24b', "A dark, vast treasure room filled from wall to wall and up to the ceiling with stacked, dull silver ingots and heaped, plain, bulging leather sacks, a debt beyond all counting. {NOPEOPLE}. {NOWRITE}. {IMAGINED}.",
  "A still life: nothing moves. Only the soft light glimmers very slightly on the dull silver. Nothing falls, spills or rolls.", 'I')
S('C25a', "{DEBTOR}, stands in the middle and clutches to himself {WIFE}, and {KIDS}, who press against him in fear. Exactly four people: one man, one woman, one boy, one girl. {HALLBG}. {GRAVE}. Medium view.",
  "The family stands pressed close together and breathes anxiously; nobody takes a step. Exactly four people." + FROZEN)
S('C25b', "In a paved yard before a plain house wall, in dull daylight, everything a rich household owns has been carried out and piled up for sale: carved chests, rolled carpets, bronze bowls, clay jars, folded robes of mustard-yellow and wine-red wool. {NOPEOPLE}. {NOWRITE}. Medium-wide view.",
  "A still life: nothing moves; every chest, carpet, bowl and robe stays exactly as it is painted. Only the light dims very slightly.", 'I')
S('C26a', "In {HALL}: {DEBTOR}, has fallen on both knees on the stone floor before the seated {KING}, on the right, his clasped hands stretched out to him, begging. {TWO}. {GRAVE}. Medium-wide view from the side.",
  "The kneeling man begs with clasped hands and stays on his knees; the king sits still and looks down at him with closed lips. Exactly two men.")
S('C26b', "Close view of the face of {DEBTOR}, looking up to the right, his eyes wide with fear, sweat on his brow, his clasped hands below his chin. {ONE}. {HALLBG}.",
  "He begs in a low voice and looks up; his clasped hands tremble a little." + LIPS + EYES)
S('C27a', "{KING}, has risen from his seat, bends down and lays his hand on the shoulder of {DEBTOR}, who still kneels before him and looks up unbelieving. The king's face is full of compassion. {TWO}. {HALLBG}. Medium view.",
  "The king keeps his hand on the man's shoulder and looks at him kindly; the kneeling man looks up and breathes out. The king stays bent forward as he is painted. Exactly two men.")
S('C28a', "In {LANE}: {DEBTOR}, on the left, has just met {FELLOW}, on the right, and points at him with a hard, angry face; the poorer man shrinks back against the wall. {TWO}. Medium-wide view.",
  "The man in yellow stands and glares; the poorer man leans against the wall and looks at him in fear. Nobody takes a step. Exactly two men.")
S('C28b', "In {LANE}: {DEBTOR}, with a face red with rage, has seized {FELLOW}, by the neck of his tunic with both hands and presses him against the wall. The poorer man grips his wrists with both hands, his head pressed back. {TWO}. Medium-close view, from the chest up.",
  "The man in yellow holds the other fast by the neck of his tunic and shakes him a very little; the poorer man holds on to his wrists. Exactly two men with two arms each. No mouth opens wide.")
S('C29a', "In {LANE}: {FELLOW}, has fallen on both knees on the paving stones and begs with clasped hands before {DEBTOR}, who stands over him on the left with folded arms and turns his face away. {TWO}. {GRAVE}. Medium-wide view from the side.",
  "The kneeling man begs and stays on his knees; the man in yellow keeps his arms folded and his face turned away. Exactly two men.")
S('C30a', "Two broad, bearded jailers in short dark-brown tunics lead {FELLOW}, by the arms toward a low, heavy door of dark planks standing open in a bare stone wall; the poor man looks back over his shoulder. {THREE}. Dull daylight. Medium-wide view.",
  "The two jailers hold the poor man by the arms and stand before the open door; he looks back in despair. Nobody goes through the door. Exactly three men.")
S('C30b', "In a dark stone cell {FELLOW}, sits on straw on the floor with his back against the wall, his arms round his knees, his face lifted to a thin strip of daylight that falls from high above. {ONE}. No chains, no windows, no bars. Medium-wide view.",
  "He sits still and breathes heavily; the light stays exactly as it is painted: no beams grow and no dust floats. Exactly one man.", 'I')
S('C31a', "In {LANE}: three {STEWARDS}, stand close together and look with shock and grief at something outside the picture on the right; one holds his hand before his mouth. {THREE}. Medium view.",
  "The three men stand still and look to the right, full of grief; one slowly shakes his head. Exactly three men. No mouth opens wide.")
S('C31b', "In {HALL}: three {STEWARDS}, stand before the seated {KING}, on the right, and tell him something with troubled faces and open hands; the king leans forward and his face darkens. Exactly four men. Medium-wide view.",
  "One of the servants speaks a few troubled words; the king listens with closed lips and a darkening face. Exactly four men.")
S('C32a', "In {HALL}: {KING}, stands upright before his stone seat, stern and terribly grave, one arm stretched out toward {DEBTOR}, who stands small and pale at the left with his head drawn in between his shoulders. {TWO}. Wide view.",
  "The king speaks a few stern words and keeps his arm stretched out; the man in yellow stands with bowed head. Nobody takes a step. Exactly two men." + LIPS)
S('C33a', "Close view of the face of {KING}, who looks down to the left with anger and deep sorrow at once. {ONE}. {HALLBG}.",
  "He speaks a few grave words; his brow is furrowed. Exactly one man." + LIPS + EYES)
S('C34a', "{JAILERS}, one on each side, hold {DEBTOR}, by the arms and lead him away through a dark stone passage, away from us, seen from behind; he looks back over his shoulder with a frightened face. {THREE}. No chains, no weapons. Medium-wide view.",
  "The two jailers hold him by the arms; he looks back over his shoulder. They stay the same size. Exactly three men.")
S('C34b', "A low, heavy door of dark planks with a thick wooden bar laid across it stands shut in a bare wall of rough dark stone; on the threshold lies a dropped wine-red sash. {NOPEOPLE}. {NOWRITE}. Dim, cold daylight.",
  "A still life: nothing moves. The door stays shut and the sash lies still. Only the light dims very slightly.", 'I')
S('C35a', "{JESUS}, sits on a mat on the right and looks with grave, searching eyes at {PETER}, and {ANDREW}, who sit on the left and look down in silence. {THREE}. {HOUSEBG}. {TASSEL}. {GRAVE}. Medium view.",
  "He speaks a few grave words; the two others sit still and look down. Exactly three men." + LIPS + MANT)

# ===== Luke 9:51-62
S('D51a', "On {ROAD}: {JESUS}, walks ahead toward us with firm steps and a resolute face, looking straight ahead; behind him at some distance follow {PETER}, {JAMES_Z}, and {JOHN_Z}. Exactly four men. {TASSEL}. {GRAVE}. Medium-wide view.",
  "He walks with firm, slow steps, staying the same size and fully in the picture; the three others follow at the same distance. Exactly four men." + MANT + AIR + SKY)
S('D52a', "Two bearded Galilean men with travel bundles on their backs, one in an ochre-yellow tunic, one in a moss-green tunic, walk ahead along a path, seen from behind, toward {SVILL}. {TWO}. Clear daylight under a pale blue sky. Wide view.",
  "The two men walk slowly on toward the village, seen from behind the whole time. Exactly two men." + AIR + SKY)
S('D53a', "At the first house of {SVILL}: four {SAMAR}, stand side by side across the lane with stern faces and folded arms and bar the way; before them on the left stand two Galilean men, one in an ochre-yellow tunic, one in a moss-green tunic, with empty, open hands. Exactly six people. Clear daylight. {GRAVE}. Medium-wide view.",
  "One of the villagers slowly shakes his head; the others stand still with folded arms. Nobody takes a step. Exactly six people.")
S('D54a', "{JAMES_Z}, and {JOHN_Z}, side by side on the left, angry and hot, speak to {JESUS}, on the right; James points up to the sky with one finger. {THREE}. {ROADBG}. {TASSEL}. Medium view.",
  "The man in slate-blue speaks a few angry words and keeps pointing upward; the man in the cream mantle listens with closed lips. Exactly three men." + LIPS + MANT)
S('D54b', "What the two brothers wish for: high above a tiny, far-off village on a hill a dark storm cloud hangs, and deep inside the cloud red-golden fire glows; the village is unharmed, nothing burns. {EMPTY}. {IMAGINED}. Very wide view.",
  "The dark cloud hangs still and the glow inside it stays the same size and in the same place; no fire falls, no lightning strikes, nothing burns.", 'I')
S('D55a', "{JESUS}, on the right, has turned round and looks sternly at {JAMES_Z}, and {JOHN_Z}, on the left, who lower their heads; his open hand is raised to stop them. {THREE}. {ROADBG}. {TASSEL}. {GRAVE}. Medium view.",
  "He speaks one or two stern words, his hand raised and still; the two others stand with lowered heads. Exactly three men." + LIPS + MANT)
S('D56a', "In the evening {JESUS}, and a small group of {DISC}, all seen from behind, walk along a stony road away from us toward another small village of flat-roofed stone houses on the next hill, with two or three lit doorways. {TASSEL}. A calm, clear dusk sky. Wide view.",
  "The small group walks slowly on, seen from behind the whole time; the village stays as it is painted." + AIR + SKY)
S('D57a', "On {ROAD}: {YOUNG}, has come running up from the left and speaks eagerly to {JESUS}, on the right, one hand on his own chest. {TWO}. {TASSEL}. Medium view.",
  "The young man on the left speaks a few eager words with one hand held out; the man on the right listens quietly with his hand on his own chest. Nobody takes a step. Exactly two men." + LIPS + MANT + SKY)
S('D58a', "A red fox lies curled in the entrance of its den under the roots of an old olive tree and looks out with bright eyes, at dusk. Exactly one fox. {NOPEOPLE}. Close view.",
  "The fox lies still, blinks and turns one ear. Exactly one fox." + SKY)
S('D58b', "A small brown bird sits in its nest of straw and twigs in the fork of an almond branch, under a pale evening sky. Exactly one bird. {NOPEOPLE}. Close view.",
  "The bird sits still in its nest and turns its head a little. It does not fly up. Exactly one bird." + SKY)
S('D58c', "Night on a bare, stony hillside: {JESUS}, lies on the ground on his side, wrapped in his mantle, his head on a flat stone, his eyes open, under a wide, dark-blue starry sky. {ONE}. No tent, no house, no fire. Medium-wide view.",
  "He lies still and breathes slowly, his eyes open. Every star stays exactly where it is; no streak and no light crosses the sky." + MANT, 'I')
S('D59a', "On {ROAD}: {JESUS}, on the left, holds out one open hand to {SON}, on the right, who has stopped and looks at him. {TWO}. {TASSEL}. {GRAVE}. Medium view.",
  "He speaks two quiet words, his open hand held out and still; the other man stands and looks at him with closed lips. Exactly two men." + LIPS + MANT + SKY)
S('D59b', "{SON}, stands with bowed head before the dark mouth of a rock-cut family tomb in a pale limestone slope; before it on a wooden bier lies a long shape completely wrapped in white linen. {ONE}. {IMAGINED}. Dull daylight. Medium-wide view.",
  "The man stands with bowed head and breathes; the wrapped shape on the bier does not move at all. Exactly one man." + SKY, 'I')
S('D60a', "Close view of {JESUS}, who speaks with urgent, serious kindness to someone outside the picture on the right. {ONE}. {ROADBG}. From the chest up, in clear daylight.",
  "He speaks a few earnest words and keeps looking to the right. Exactly one man." + LIPS + EYES + MANT)
S('D61a', "On {ROAD}: {THIRD}, in the middle, speaks to {JESUS}, on the left, but his head is turned back over his shoulder toward a small farmhouse far off on the right, before which a few tiny figures stand. {TASSEL}. Medium-wide view.",
  "The stocky man speaks a few hesitant words, one hand open; the man in the cream mantle waits quietly with closed lips. The tiny figures stay tiny and far away. Nobody takes a step." + MANT + SKY)
S('D62a', "Close view: two brown, work-worn hands of a man, coming from short sleeves of orange-brown wool, grip the plain wooden handle of a simple ancient plough; below, its wooden share is sunk in dark, damp earth. {HANDS}. Exactly two hands.",
  "The two hands grip the handle firmly and do not let go; the plough stays where it is in the earth. Exactly two hands.")
S('D62b', "On a wide brown field in clear morning light: {THIRD}, holds the handle of a simple wooden plough drawn by two brown oxen, but looks back over his shoulder; behind him the furrow he has made runs crooked and winding. {ONE}. Exactly two oxen. Wide view.",
  "The man stands at the plough, holds the handle and looks back over his shoulder; the two oxen stand still. Exactly one man and two oxen." + SKY + AIR)

# ===== Luke 10:25-37
S('E25a', "In {YARD}: {JESUS}, sits on a low stone under the fig tree; four {LISTEN}, sit on the ground round him; among them {LAWYER}, has stood up and speaks to him with a cool, testing look. {TASSEL}. {GRAVE}. Medium-wide view.",
  "The standing man asks a question, one hand slightly raised; the seated men listen and do not move." + LIPS + MANT)
S('E26a', "{JESUS}, sits on a low stone under a fig tree and asks a quiet question in return, looking up to the right with attentive eyes, one open hand on his knee. {ONE}. {YARDBG}. Medium-close view.",
  "He asks a short, quiet question and waits, looking to the right. Exactly one man." + LIPS + EYES + MANT)
S('E27a', "Close view of {LAWYER}, who recites well-known words with closed eyes and one hand on his heart. {ONE}. {YARDBG}. From the chest up.",
  "He recites a few solemn words with closed eyes, his hand on his heart. Exactly one man." + LIPS)
S('E27b', "On a flat roof at daybreak an old Jewish man with a long white beard, a striped brown and cream mantle drawn over his head, stands with both hands open and lifted a little before his chest and his face raised in prayer. {ONE}. {NOHALO}. Flat, pale, even dawn sky without a sun. Medium view.",
  "He stands still in prayer and breathes; his lips move a very little; his hands stay where they are painted. Exactly one man." + SKY, 'I')
S('E27c', "Over a low garden wall of field stones a Jewish woman of about fifty in a brown dress and a cream head shawl hands a round flat loaf of bread to her neighbour, a bent old widow in dark grey. {TWO}: two women. Behind them only olive trees in soft morning light. Medium view.",
  "The old widow holds the loaf with both hands and keeps it to the end; the other woman lets it go, her hands empty. Exactly two women and one loaf.", 'I')
S('E28a', "{JESUS}, on the left, sitting under a fig tree, nods and speaks to {LAWYER}, who stands on the right. {TWO}. {YARDBG}. {TASSEL}. Medium view.",
  "The seated man speaks a few calm words and nods once; the standing man listens with closed lips. Exactly two men." + LIPS + MANT)
S('E29a', "Close view of {LAWYER}, who lifts one eyebrow and one finger and asks a further question with a thin, self-satisfied look. {ONE}. {YARDBG}. From the chest up.",
  "He asks a short question, his finger raised and still. Exactly one man." + LIPS)
S('E30a', "{WADI}. {TRAV}, in a good blue-grey robe and a tan mantle, with a bundle on his back and a staff, walks alone down the track toward us, small between the high cliffs. {ONE}. Wide view.",
  "The man walks slowly on down the track, staying small; the cliffs stand still. Exactly one man." + AIR + SKY)
S('E30b', "In {WADI}: four {BANDITS}, spring out from behind the rocks on both sides and surround {TRAV}, in a good blue-grey robe, who throws up his arms before his face. Exactly five men. No blow has fallen, no blades, no blood. Medium-wide view.",
  "The four robbers crouch round the traveller, clubs raised and still; he shields his face with his arms. No blow falls. Exactly five men." + AIR)
S('E30c', "In {WADI}: {HURT}, lies alone on his side at the edge of the track among the stones, motionless; beside him lies an empty, torn bundle. {ONE}. Wide view, he is small in the picture.",
  "The man lies motionless; only his chest rises and falls a very little. Nothing else moves. No one comes." + AIR + SKY)
S('E31a', "In {WADI}: {PRIEST}, walks past along the far, left edge of the track with his face turned away and his mantle gathered close to him; on the near right edge lies {HURT}. {TWO}. Medium-wide view.",
  "The priest stands at the far edge of the track, his face turned away, and draws his mantle closer; the wounded man lies motionless. The distance between them stays the same. Exactly two men." + AIR)
S('E32a', "In {WADI}, seen from low beside the wounded man: {HURT}, lies in the foreground on his side; on the other side of the track {LEVITE}, has stopped, looks across at him uneasily and keeps his distance. {TWO}. Medium-wide view.",
  "The man on the far side looks uneasily at the wounded man and leans back a little; he does not come nearer. The wounded man lies motionless. Exactly two men." + AIR)
S('E33a', "In {WADI}: {SAMARITAN}, comes down the track on foot, leading {DONKEY}, by its halter, and has just caught sight of something ahead; he looks with alarm to the right. {ONE}. Exactly one donkey. Medium-wide view.",
  "He stands still, holds the halter and looks to the right; the donkey stands beside him. Exactly one man and one donkey." + AIR + SKY)
S('E33b', "Close view of the face of {SAMARITAN}, looking down, moved to the heart with compassion, his brow drawn together, his lips closed. {ONE}. {WADIBG}.",
  "He looks down with deep compassion and breathes in; his face stays dry and his lips stay closed. Exactly one man." + EYES)
S('E34a', "In {WADI}: {SAMARITAN}, kneels on the ground beside {HURT}, holds up his head on one arm and winds a strip of clean white linen round his brow. {TWO}. Medium-close view: both men are seen only from the waist up, no legs and no feet are in the picture.",
  "The kneeling man carefully holds the linen strip against the other's brow; the wounded man lies still with closed eyes. Exactly two men with two arms each.")
S('E34b', "Close view: the brown hands of a man, coming from dull red woollen sleeves, one holding a small round clay flask, the other pressing a folded white linen cloth, damp with oil and wine, gently on the bruised forearm of another man; a second small clay flask stands on the stones. {HANDS}. Exactly two clay flasks. No blood.",
  "The hand presses the folded cloth gently on the forearm and stays there; the other hand holds the flask upright and still. Nothing is poured and nothing drips.")
S('E34c', "On the track in {WADI}: {HURT}, sits bent forward on {DONKEY}, a striped brown and ochre mantle round his shoulders, a linen bandage round his brow; {SAMARITAN}, walks close beside him, holds him upright with one arm and leads the donkey by its halter. {TWO}. Exactly one donkey. Medium-wide view from the side.",
  "They move slowly forward in the direction they already face; the rider's legs hang clear of the ground and the man on foot keeps his arm round him. Exactly two men and one donkey." + AIR + SKY)
S('E34e', "At night in {INNROOM}: {SAMARITAN}, sits on the floor beside the bed, supports the head of {HURT}, who lies under a woollen blanket with a linen bandage round his brow, and holds a clay cup to his lips. {TWO}. Medium view.",
  "He holds the cup still at the other's lips and supports his head; the lying man breathes slowly. The small lamp flame stays small. Exactly two men and one cup.")
S('E35a', "Morning in the yard of a plain stone inn: {SAMARITAN}, on the left, lays two small silver coins into the open hand of {KEEPER}, on the right. {TWO}. {GRAVE}. Medium view.",
  "The hands stay where they are painted and hold still: one coin lies in the innkeeper's open palm, the other is just being laid beside it. The innkeeper nods once with closed lips. Exactly two men and exactly two coins from beginning to end.")
S('E35b', "Close view: exactly two small, thin, worn silver coins lie on the broad, open palm of a man, coming from a brown sleeve. {HANDS}. Exactly one hand and exactly two coins, side by side. {NOWRITE}. Behind it only a rough stone wall in shadow.",
  "The open hand holds still; the two coins lie side by side in the palm and do not move. Exactly two coins from beginning to end.")
S('E35c', "Before the gate of {INN}, in clear morning light: {SAMARITAN}, stands beside {DONKEY}, one hand on its neck, and says something earnest to {KEEPER}, who nods. {TWO}. Exactly one donkey. Medium-wide view.",
  "The man in red speaks a few earnest words; the innkeeper nods once with closed lips. Nobody takes a step. Exactly two men and one donkey." + LIPS + SKY)
S('E36a', "{JESUS}, sits under a fig tree and looks up, searching and serious, at someone outside the picture on the right, one hand open before him with three fingers slightly spread. {ONE}. {YARDBG}. Medium-close view.",
  "He asks a quiet question and waits, his hand open and still. Exactly one man." + LIPS + EYES + MANT)
S('E37a', "Close view of {LAWYER}, his cool look gone: he lowers his eyes and answers quietly, humbled. {ONE}. {YARDBG}. From the chest up.",
  "He speaks a few quiet words with lowered eyes; his head stays where it is. Exactly one man." + LIPS)
S('E37b', "In {YARD}: {JESUS}, sitting on the left, points with an open hand toward the way out on the right and speaks kindly and firmly to {LAWYER}, who stands before him. {TWO}. {TASSEL}. {GRAVE}. Medium-wide view.",
  "He speaks a few words, his open hand held out and still; the standing man listens with bowed head. Exactly two men." + LIPS + MANT)

# ===== Luke 10:38-42
S('F38a', "On the path before the first house of {MVILL}: {MARTHA}, stands in front of her open door with both hands held out in welcome to {JESUS}, who comes toward her from the left; {PETER}, and {JOHN_Z}, follow behind him. Exactly four people. {TASSEL}. Medium-wide view.",
  "The woman holds out both hands in welcome and bows her head a little; the man in the cream mantle stops before her. They do not touch. Exactly four people." + MANT + SKY)
S('F39a', "In {MROOM}: {JESUS}, sits on a cushion on the right and speaks; {MARY_B}, sits on the mat at his feet on the left, her hands in her lap, and looks up at him, listening with her whole attention. {TWO}. {TASSEL}. Medium view.",
  "He speaks a few quiet words with one small movement of his hand; she sits quite still and listens with closed lips. They do not touch. Exactly two people." + LIPS + MANT)
S('F39b', "Close view of the face of {MARY_B}, looking up to the right, still, awake and wholly absorbed, her lips closed. {ONE}. {MBG}. {NOHALO}.",
  "She listens and blinks slowly; her lips stay closed and her shawl stays over her hair. Exactly one woman." + EYES)
S('F40a', "In {COOK}: {MARTHA}, hurries over her work: she bends over the board and shapes dough with both hands, her brow damp, looking back over her shoulder. {ONE}. Medium-wide view.",
  "She presses the dough with both hands and looks over her shoulder; the small fire stays small. Exactly one woman with two hands. No smoke, no steam.")
S('F40c', "In {MROOM}: {MARTHA}, stands flushed and upset on the left, both hands on her hips, and speaks to {JESUS}, who sits on a cushion on the right; between them {MARY_B}, sits on the mat and lowers her eyes. {THREE}. {TASSEL}. Medium-wide view.",
  "The standing woman speaks a few upset words; the seated man looks up at her calmly with closed lips; the seated woman does not move. Exactly three people." + LIPS.replace('His', 'Her').replace('his', 'her') + MANT)
S('F41a', "{JESUS}, sits on a cushion on the right and looks up with great kindness at {MARTHA}, who stands before him on the left and lets her hands sink. {TWO}. {MBG}. {TASSEL}. Medium view.",
  "He speaks a few gentle words; she stands still and listens with closed lips, her hands hanging at her sides. They do not touch. Exactly two people." + LIPS + MANT)
S('F42b', "Seen from the side in {MROOM}, in the last warm light of day: on the right {JESUS}, sits on a cushion, turned to the left, and speaks to the two women; on the left, turned to the right toward him and looking up at his face, sit side by side on the mat {MARY_B}, with her shawl over her hair, and beside her {MARTHA}, who has at last sat down, her hands resting in her lap. {THREE}. Both women are seen in profile. {TASSEL}. {GRAVE}. Medium-wide view.",
  "All three sit still; he speaks quietly and the two women listen with closed lips. Exactly three people." + LIPS + MANT, 'D')

NOTES = {
 "T": "Everything the verses name: the child among the disciples; the hundred sheep and the one; the king, the servant on his knees, the grip on the fellow servant, the prison; the messengers and the Samaritan village; foxes and birds; the plough; the road to Jericho, the priest, the Levite, the Samaritan, oil and wine, his own animal, the inn, two denarii; Martha at work and Mary at the Lord's feet.",
 "I": "Jesus's appearance (historical assumption, PIPELINE.md). The scene of Matthew 18 is set in a house in Capernaum (Matthew 17:24-25; Mark 9:33). The disciples who speak are not named in 18:1. 18:10: the angels are not pictured, only sleeping children under quiet light and a formless radiance. The parables have no named place: the king is an unnamed king with a plain gold band and is not painted as God. The courtyard of Luke 10:25 is assumed. Priest and Levite are in travelling dress, not in temple vestments. The Samaritan's animal is a donkey. The village of Martha and Mary is not named in Luke; John 11:1 calls it Bethany.",
 "D": "Peter on his knees before the child (A04a) and counting on his fingers (C21b). Martha sitting down beside her sister at the end (F42b): the text does not say how she answered.",
 "choices": "Verses spoken are exactly those of the spine. BSB has no Matthew 18:11 in its main text. The order of Matthew 18, Luke 9 and Luke 10 is a choice, not a claim about chronology. 'Turned him over to the jailers to be tortured' is spoken as written; the picture shows only the leading away and a shut door. 'Stripped him, beat him' is spoken; the picture shows the ambush before any blow and then a man in a torn undertunic, bruised, without blood. 'Fire from heaven' is only the brothers' wish: a glow in a cloud, nothing burns. The man of 9:59 is shown before a tomb as something imagined: whether his father had already died is not decided.",
}
finish(ID, "Who Is My Neighbor?", "Matthew 18:1-5, 10-14, 21-35; Luke 9:51-62; 10:25-42", C, B, VO, [k + ': ' + v for k, v in NOTES.items()],
       ["Every spoken word is Scripture: Matthew 18:1-5, 10-14, 21-35; Luke 9:51-62; 10:25-42, complete.", "The imagery is artistic interpretation."], a['style'])
