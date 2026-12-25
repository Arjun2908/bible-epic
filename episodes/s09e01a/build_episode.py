#!/usr/bin/env python3
"""Builds episodes/s09e01a/episode.json (Acts 1:1-2, 12-26; Acts 2). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
import author, bsb
author.ST = " Everything else in the picture is a still painting and stays exactly as it is painted, the sky too." + author.ST
_S = author.S
def S(i, prompt, motion, tag='T', dur=6, refs=None):      # a motion prompt that asks for no motion is a picture without a clip (saves its cost)
    _S(i, prompt, '' if motion.startswith(('A still life: nothing moves', 'A still painting: nothing moves')) else motion, tag, dur, refs)
ID = 's09e01a'; a = L('s08e01a'); b = L('s08e02b'); t3 = L('s08e03b'); r = L('s08e08c'); o = L('s05e04f')
C = {**{k: r['characters'][k] for k in ['JESUS', 'PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'THOMAS', 'PHILIP', 'MATTHEW']}, 'MARY_M': b['characters']['MARY_M'], 'DAVID_O': o['characters']['DAVID_O']}
C['JAMES_B'] = {"name": "James the brother of the Lord", "ref": "refs/REF-JAMES-BROTHER.jpg", "voice": "bm_daniel",
  "desc": "James the brother of Jesus, a first-century Galilean Jewish man of about twenty-eight, lean and upright, with olive-brown skin, a long, earnest, bony face with hollow cheeks, a straight nose and steady dark brown eyes under straight brows, black hair to his ears parted in the middle and a full, untrimmed black beard, wearing an ankle-length tunic of plain undyed grey linen with a rope belt, a dark-brown wool mantle and leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'MEMORY', 'NOWRITE', 'TEMPLE']}
B.update({k: r['blocks'][k] for k in ['EMPTY', 'JERUS', 'EMPTYH', 'GRAVE']}); B['FOUR'] = b['blocks']['FOUR']
B.update({
 "UPPER": "a large, plain upper room in daylight: bare, smooth, whitewashed walls, a flat ceiling of wooden beams, a floor covered with woven mats, soft daylight from an open doorway outside the picture; no windows, no chairs, no pictures, no curtains",
 "UBG": "Behind there is only a bare, whitewashed wall in soft daylight, out of focus: no windows, no pictures, no writing",
 "OLIVET": "the stony, green slope of the Mount of Olives with old, gnarled olive trees, in clear daylight under a pale blue sky",
 "LUKE": "a learned man of about fifty with a narrow, thoughtful face, short grey-brown hair and a trimmed grey-brown beard, in a long tunic of plain cream wool and a dull blue mantle",
 "WOMEN": "two mature Jewish women of about forty and fifty in ankle-length wool dresses of dull green and brown with plain linen head shawls",
 "BELIEVERS": "a gathering of about a hundred and twenty plain Jewish men and women, the men bearded, in wool tunics and mantles of brown, grey, dull green, ochre and wine-red, the women with linen head shawls, sitting close together on mats",
 "JOSEPH_J": "Joseph called Barsabbas, a stout, good-humoured Jewish man of about forty-five with a round face, thinning grey-black hair and a wide grey-black beard, in a knee-length tunic of dull blue-grey wool and a tan mantle",
 "MATTHIAS": "Matthias, a quiet, slim Jewish man of about thirty-five with a gentle, long face, straight light-brown hair and a short light-brown beard, in a knee-length tunic of dull olive-green wool and a cream-and-brown striped mantle",
 "FLAMES": "one single small, clear, golden-orange tongue of flame hovers a hand's breadth above each head, touching no one and burning nothing",
 "STREET": "a broad paved street in Jerusalem between plain, flat-roofed limestone houses in clear morning light; no arches, no towers, no signs",
 "STBG": "Behind there are only plain limestone house walls in clear morning light, out of focus",
 "NATIONS": "a dense crowd of Jews from many lands, each in the dress of his country: Parthians in belted coats and trousers, Mesopotamians in fringed robes, clean-shaven Egyptians in white linen, dark-skinned Libyans in striped cloaks, Cretans in short tunics, Romans in plain off-white wool mantles, Arabs in long wrapped head cloths, and Judeans in tasselled mantles",
 "STEPS": "a flight of broad, plain limestone steps before a large, plain, flat-roofed house in Jerusalem, in clear morning light",
 "ELEVENB": "the other apostles, bearded men in knee-length wool tunics of green, slate-blue, wine-red, ochre, moss-green and grey",
 "MOCKERS": "three well-fed Jewish men with trimmed beards in good red-brown and blue mantles",
 "POOL": "a large, open, stepped stone pool in Jerusalem full of clear, calm water, with broad steps leading down into it on all sides, in clear daylight; no arches, no columns, no statues",
 "HOUSER": "the plain main room of a house with whitewashed walls, a low beamed ceiling and mats on the floor, lit by a few small open clay oil lamps; no windows, no pictures",
 "COURTT": "a wide paved court of the temple in Jerusalem before the high, plain, square white and gold sanctuary, in clear morning light; no domes, no statues, no crosses",
})
VO = {"PE": "am_onyx 1", "AP": "am_eric", "CR": "bm_lewis 1", "MO": "am_echo", "PP": "am_michael"}
A1 = {('ACT', 1, v): 'PE' for v in range(16, 23)}; A1.update({('ACT', 1, 24): 'AP', ('ACT', 1, 25): 'AP'})
beats([('ACT', 1, 1, 2), ('ACT', 1, 12, 26)], A1)
A2 = {('ACT', 2, v): 'PE' for v in range(14, 41)}; A2.update({('ACT', 2, v): 'CR' for v in range(7, 13)}); A2[('ACT', 2, 13)] = 'MO'; A2[('ACT', 2, 37)] = 'PP'
beats([('ACT', 2, 1, 33)], A2)
for v in (34, 35, 36):     # a quotation inside the quotation: the whole of these verses is Peter's
    author._beats.append({"id": f"bact2_{v}", "ref": {"book": "ACT", "ch": 2, "v": [v, v]}, "segs": [{"sp": "PE", "text": bsb.verse('ACT', 2, v).rstrip('”’')}]})
beats([('ACT', 2, 37, 47)], A2)
OIL = " The small lamp flames stay small and steady."
FL = " Every flame stays exactly as small as it is painted, in the same place above the same head; no flame grows, falls, spreads or touches anyone, and no new flame appears."
STILL = " Everything else is a still painting and stays exactly as it is painted."

REF('REF-JAMES-BROTHER', "Character reference sheet of {JAMES_B}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. His face is serious, with closed lips. {SHEETBG}.")

# ===== Acts 1
S('A01a', "{LUKE}, sits at a plain wooden table by the light of one small open clay lamp and holds a reed pen above a long, blank sheet of papyrus; a second, rolled-up papyrus scroll lies beside it. {ONE}. {NOWRITE}. Behind him only a dark, plain wall. Medium view.",
  "He sits still and thinks, the pen resting in his hand above the blank sheet; he does not write and the sheet stays blank. The small flame stays small. Exactly one man.", 'I')
S('A02a', "{MEMORY}. {JESUS}, sits among {PETER}, {JOHN_Z}, and {ANDREW}, on a grassy hillside and teaches them with one open hand. {FOUR}. Medium-wide view.",
  "He speaks a few quiet words; the three others sit still and listen with closed lips. Exactly four men." + MANT)
S('A12a', "{OLIVET}. {PETER}, {JOHN_Z}, {JAMES_Z}, and {ANDREW}, seen from behind, walk down a stony path toward {JERUS}, which lies across the valley. {FOUR}. {EMPTYH}. Wide view.",
  "The four men walk slowly on down the path, seen from behind the whole time; the city stays as it is painted. Exactly four men." + AIR + SKY)
S('A13a', "{PETER}, and {JOHN_Z}, climb a plain outside staircase of limestone, from left to right, toward the open door of an upper room on the flat-roofed house. {TWO}. Clear daylight. Medium-wide view.",
  "They climb slowly on up the steps toward the doorway they already face. Exactly two men." + SKY)
S('A13b', "In {UPPER}: {JAMES_Z}, {ANDREW}, {PHILIP}, and {THOMAS}, sit side by side on the mats and look toward us, quiet and thoughtful. {FOUR}. {GRAVE}. Medium view.",
  "The four men sit still and breathe; one slowly folds his hands. Exactly four men.")
S('A13c', "In {UPPER}: {MATTHEW}, stands in the middle; on his left stand two bearded Galilean men, one in moss-green, one in cream-and-brown stripes; on his right two more, one in grey, one in dark ochre. Exactly five men in one row. {GRAVE}. {EMPTYH}. Medium view.",
  "The five men stand still in one row and breathe quietly. Nobody takes a step. Exactly five men.")
S('A14a', "In {UPPER}: {MARY_M}, kneels in prayer between {WOMEN}, all three with bowed heads and hands folded before them. {THREE}: three women. {NOHALO}. Medium view.",
  "The three women kneel still in prayer, their lips moving a very little. Exactly three women. Their shawls stay over their hair.")
S('A14b', "In {UPPER}: {JAMES_B}, kneels in prayer in front, his hands open before him; behind him kneel three younger bearded men, his brothers, in brown, grey and dull green tunics, with bowed heads. {FOUR}. {NOHALO}. Medium view.",
  "The four men kneel still in prayer and breathe. Exactly four men." )
S('A15a', "In {UPPER}, crowded to the walls with {BELIEVERS}, all seen from behind: {PETER}, has stood up at the far end and speaks to them with one hand raised. Wide view.",
  "Only the standing man moves: he speaks and his raised hand moves a little. The whole gathering sits still with their backs to us; nobody turns round." + LIPS)
S('A16a', "{MEMORY}. {DAVID_O}, sits alone by night with a small lyre on his knee and looks up, listening. {ONE}. {NOHALO}. Behind him only a dark, plain wall. Medium view.",
  "He sits still and listens, his fingers resting on the strings. Exactly one man." + EYES)
S('A16b', "{MEMORY}. By night a file of men with torches, seen small and from behind, follows one single man with a dark mantle over his head along a path between black olive trees. No face is seen. Wide view.",
  "The file stands almost still under the trees; only the torch flames flicker, small and in their places. Nobody turns round.")
S('A17a', "In {UPPER}: an empty place on a mat between {THOMAS}, on the left and {PHILIP}, on the right, who both look down at it in silence. {TWO}. {GRAVE}. Medium view.",
  "The two men look down at the empty place and do not move; only their breathing is seen. Exactly two men.", 'I')
S('A18a', "{EMPTY}. A bare, desolate field of reddish earth and stones under a dark, heavy evening sky, one dead, leafless tree at its edge. {NOPEOPLE}. Wide view.",
  "A still life: nothing moves. The dark sky dims very slightly. Nobody comes.", 'I')
S('A19a', "On a street corner in Jerusalem under a dull sky four {ELEVENB}, no apostles but ordinary townsmen, talk in low voices with shocked faces; one points out of the picture to the right. {FOUR}. {STBG}. Medium view.",
  "One man speaks low and keeps pointing to the right; the three others listen, shocked, with closed lips. Exactly four men.", 'I')
S('A20a', "An abandoned, empty stone hut without a door in dry thistles, its flat roof half fallen in, at dusk. {NOPEOPLE}. {NOWRITE}. Medium-wide view.",
  "A still life: nothing moves; the thistles stand still. Only the light dims very slightly.", 'I')
S('A21a', "Close view of {PETER}, speaking earnestly and steadily to people outside the picture on the right. {ONE}. {UBG}. From the chest up.",
  "He speaks a few earnest words and keeps looking to the right. Exactly one man." + LIPS + EYES)
S('A22a', "{MEMORY}. Seen from behind, {JESUS}, stands waist-deep in the calm brown water of the Jordan before a gaunt man with long dark hair and a rough garment of camel hair. {TWO}. {NOHALO}. Medium-wide view.",
  "The two men stand still in the water; the water lies flat and smooth: no waves, no rings, no foam. Exactly two men.")
S('A22b', "{MEMORY}. In soft early light the open, square, dark doorway of a rock-cut tomb in a garden, the big, round, solid stone rolled aside, folded white linen lying inside. {NOPEOPLE}. {NOWRITE}.",
  "A still life: nothing moves. The light stays exactly as it is painted. Nobody comes.")
S('A23a', "In {UPPER}: {JOSEPH_J}, on the left, and {MATTHIAS}, on the right, stand side by side before the seated gathering, whose bowed backs are seen in the foreground. {EMPTYH}. {GRAVE}. Medium view.",
  "The two men stand still, humble and a little anxious; the seated people in front do not move. Exactly two men are standing.")
S('A24a', "In {UPPER}: {PETER}, {JOHN_Z}, {ANDREW}, and {JAMES_Z}, stand in a close circle with bowed heads and hands lifted a little, palms up, praying aloud. {FOUR}. {NOHALO}. Medium view.",
  "The four men pray with bowed heads; one speaks quietly, the others listen. Their hands stay as they are painted. Exactly four men." + LIPS)
S('A26a', "Close view: over a spread woollen cloth on a mat two hands of a man, coming from rust-brown sleeves, tip a small, plain clay jar; exactly two small stones, one white and one black, lie on the cloth before it. {HANDS}. {NOWRITE}. Exactly two stones.",
  "The two hands hold the jar still; the two stones lie on the cloth and do not move. Exactly two stones from beginning to end.", 'I')
S('A26b', "In {UPPER}: {PETER}, on the left, lays his hand on the shoulder of {MATTHIAS}, on the right, who bows his head, deeply moved. {TWO}. {UBG}. Medium view.",
  "He keeps his hand on the other's shoulder; the man on the right bows his head a little more. Exactly two men. Nobody smiles.")

# ===== Acts 2:1-13
S('B01a', "The first light of a clear morning over {JERUS}, seen from a flat roof; loaves of new wheat bread and a sheaf of ripe wheat lie on the parapet in the foreground. {NOPEOPLE}. Wide view.",
  "A still life: nothing moves. The sky does not change and no sun appears.")
S('B01b', "In {UPPER}: {PETER}, {JOHN_Z}, {MARY_M}, and {JAMES_Z}, sit in the front row of a large seated group of men and women who fill the room, all quiet and waiting. {GRAVE}. Medium-wide view.",
  "The whole group sits still and waits; only their breathing is seen. Nobody stands up.")
S('B02a', "In {UPPER}: a mighty rush of wind fills the room: {JOHN_Z}, {ANDREW}, and {THOMAS}, sitting on the mats, start and look up with wide eyes, hair and mantles pressed back by the wind. {THREE}. No light, no fire yet. Medium view.",
  "The wind presses against hair and clothes; the three men look up, amazed, and hold on to the mat. Nobody stands up. Exactly three men. No dust flies and nothing glows.")
S('B02b', "{EMPTY}. High above the flat roofs of Jerusalem in clear morning light the whole sky is swept by a mighty wind: long, thin, bright streaks of cloud all driven one way, down toward one large, plain, flat-roofed house. {FORMLESS}. Wide view.",
  "The long clouds and the city are a still painting; only a few olive leaves in front stream in the wind. No lightning, no beam and no shape appears.", 'I')
S('B03a', "In {UPPER}, now dim: {PETER}, {JOHN_Z}, {MARY_M}, {ANDREW}, and {MATTHEW}, sit side by side in one row and look up in awe; {FLAMES}. Exactly five people and exactly five small flames. No other light. Medium-wide view.",
  "The five people look up in awe and breathe; the five small flames flicker gently in their places. Exactly five people and five flames." + FL)
S('B03b', "Close view of {PETER}, looking up, his face full of awe, lit warmly from above; one single small, clear, golden-orange tongue of flame hovers a hand's breadth above his curly hair and does not touch it. {ONE}. Dark, plain background. No halo, no ring, no rays.",
  "He breathes in awe; the one small flame flickers gently above his head." + FL + EYES)
S('B03c', "In {UPPER}, dim, seen from the back over many heads: a large seated gathering of men and women, seen from behind, and above every single head hovers one small golden-orange tongue of flame. Nothing burns. Wide view.",
  "The gathering sits still, seen from behind; the many small flames flicker gently." + FL)
S('B04a', "In {UPPER}: {JAMES_Z}, {PHILIP}, and {THOMAS}, have risen to their feet and speak all at once with shining, astonished faces and open hands, each looking in a different direction; above each head hovers one small golden-orange tongue of flame. {THREE}. Medium view.",
  "Each of the three men speaks quietly in his own way, their open hands low; nobody shouts." + LIPS.replace('His', 'Their').replace('his mouth never opens', 'no mouth opens') + FL)
S('B05a', "{STREET}. {NATIONS}, goes about its morning, talking and carrying nothing. {NOWRITE}. Wide view.",
  "The people stand in small groups and talk quietly; nobody walks toward us and nobody looks at the viewer." + AIR)
S('B06a', "In {STREET}: {NATIONS}, all seen from behind, presses together before one large, plain, flat-roofed house and looks up at its open upper door. Wide view.",
  "The crowd stands pressed together, seen from behind, and looks up; nobody turns round." + AIR)
S('B06b', "Close view of three men in the crowd: a Parthian with a long black beard in a belted coat of dark red wool, a clean-shaven Egyptian in white linen and an Arab with a wrapped cream head cloth, all bewildered, one with his hand behind his ear. {THREE}. {STBG}.",
  "The three men listen, bewildered, and look at each other; their lips stay closed. Exactly three men.")
S('B07a', "At the top of {STEPS}: {ANDREW}, and {JAMES_Z}, speak with open hands to {NATIONS}, standing below them and seen from behind. Exactly two men on the steps. Medium-wide view.",
  "The two men on the steps speak eagerly with small gestures; the crowd below stands still with their backs to us." + LIPS)
S('B08a', "Medium-close view: an old Mesopotamian Jew with a long white beard, in a fringed dark-green robe, grips the arm of his neighbour, a Roman Jew with short grey hair and a trimmed beard in a plain off-white mantle, and points to his own ear, his face full of wonder. {TWO}. {STBG}.",
  "The old man speaks a few astonished words and keeps pointing to his ear; the other nods slowly. Exactly two men." + LIPS)
S('B09a', "Seen from very high up, like a great painted land without borders or writing: two great rivers wind through a wide, flat, yellow-green plain toward a far blue gulf, bare violet mountains behind them to the east. {EMPTY}. {NOWRITE}.",
  "A still painting: only the two rivers glitter very slightly. No clouds, no cloud shadows, no new water." )
S('B09b', "Seen from very high up: a broad, brown highland with snow on one far mountain, falling toward a deep blue sea with a ragged green coast and small islands. {EMPTY}. {NOWRITE}.",
  "A still painting: only the sea glitters very slightly. No waves, no foam, no clouds, no cloud shadows.")
S('B10a', "Seen from very high up: a long green river valley with palm groves runs through endless yellow desert to a blue sea. {EMPTY}. {NOWRITE}. No pyramids, no buildings.",
  "A still painting: only the river glitters very slightly. No clouds, no cloud shadows.")
S('B10b', "A small, broad ancient sailing ship with one square, plain, cream-coloured sail on a calm blue sea, a line of pilgrims in different clothes standing at its rail, a pale rocky coast far ahead. Clear daylight. Wide view.",
  "The ship lies on the calm sea and hardly moves; the people at the rail stand still. The sea is flat: no waves, no foam." + SKY, 'I')
S('B11a', "A row of faces in the crowd, seen from the side in clear morning light: a Cretan with short curly hair, an Arab with a wrapped head cloth, a grey-haired Judean woman with a linen shawl and a dark-skinned Libyan in a striped cloak, all listening with wonder. {FOUR}. {STBG}.",
  "The four people listen with wonder and do not move from their places; their lips stay closed. Exactly four people.")
S('B12a', "In {STREET}: five bearded men from different lands stand in a ring, perplexed, with open hands and raised brows, and ask one another. Exactly five men. {STBG}. Medium view.",
  "One of the men asks a short question; the four others look at one another. Nobody takes a step. Exactly five men." + LIPS)
S('B13a', "{MOCKERS}, stand side by side at the edge of a crowd, all three with their arms folded over their chests, and look mockingly at something outside the picture on the right, their lips closed. {THREE}. Nobody holds anything: no cup, no glass, no jar. {STBG}. Medium view.",
  "The three men stand with folded arms and look mockingly to the right; one slowly shakes his head a little. Their arms stay folded. Exactly three men.")

# ===== Acts 2:14-36 Peter's sermon
S('C14a', "On {STEPS}: {PETER}, stands in front and lifts one hand to the crowd; behind him in a row stand {JOHN_Z}, {JAMES_Z}, {ANDREW}, and {THOMAS}. Exactly five men. Seen from below. Medium-wide view.",
  "The man in front speaks, his hand lifted and still; the four behind him stand still. Exactly five men." + LIPS)
S('C14b', "From behind {PETER}, who stands at the left edge of the picture and is seen from the back: below him {NATIONS}, fills the whole street, all faces lifted to him. {STREET}. Wide view.",
  "The man in front moves his hand a little; the crowd stands still and listens. Nobody pushes." + AIR)
S('C15a', "The clear, bright sky of early forenoon over the flat roofs of Jerusalem, on one roof a woman lays flat bread dough on a board, thin, long morning shadows on the walls. {ONE}. Medium-wide view.",
  "The woman presses the dough with both hands; everything else is still." + SKY, 'I')
S('C16a', "{MEMORY}. The prophet Joel, a gaunt Israelite man of about sixty with long grey hair and beard in a coarse brown mantle, stands alone in a field eaten bare by locusts and lifts his face to the sky. {ONE}. {NOHALO}. Medium-wide view.",
  "He stands with lifted face and breathes; his mantle hangs still. No locusts fly." + SKY)
S('C17a', "{EMPTY}. A soft, warm rain of light falls evenly from a wide, pale golden sky over fields, villages and hills to the far horizon. {FORMLESS}. {IMAGINED}. Wide view.",
  "The soft light stays exactly as it is painted; nothing else moves. No beams, no streaks, no sun disc appear.", 'I')
S('C17b', "A young Jewish man of about twenty and a young Jewish woman of about twenty-five, both fully dressed in plain wool, stand side by side on a hill at daybreak and speak with lifted faces. {TWO}. {IMAGINED}. {NOHALO}. Medium view.",
  "The two speak quietly with lifted faces and do not touch each other. Exactly two people." + SKY, 'I')
S('C17c', "An old Jewish man with a long white beard sleeps on a mat at night under a brown blanket, a peaceful look on his face, soft light on his closed eyes. {ONE}. {FORMLESS}. A plain, dark wall behind. Close view.",
  "He breathes slowly in his sleep, his eyes closed. The soft light stays exactly the same from the first frame to the last. No shape appears.", 'I')
S('C18a', "A manservant with a yoke of two clay jars and a maidservant, a grown woman of about thirty with a linen head shawl and a basket of bread, stop in a plain courtyard and look up, their tired faces transformed by joy. {TWO}. {NOHALO}. Medium view.",
  "The two stand still and look up; they keep holding the jars and the basket. Exactly two people. Lips closed.", 'I')
S('C19a', "{EMPTY}. A dark land under a dreadful sky: on the horizon a long line of deep red fire-glow, and great, still columns of black smoke standing against a dim, copper-coloured heaven. No volcano. Wide view.",
  "The columns of smoke stand still like painted pillars; only the far glow breathes very faintly. Nothing explodes, no sparks fly, nothing falls.")
S('C20a', "{EMPTY}. The sun as a black disc with a thin, pale rim in a dark sky, and lower down, over a black ridge, a great, dull, blood-red moon. Exactly one sun and one moon. Wide view.",
  "A still painting: nothing moves and nothing changes. No rays, no flare, no second moon.")
S('C21a', "An old blind beggar in grey rags, a richly dressed merchant and a Jewish mother with a small child in her arms kneel side by side and call out with lifted faces. Exactly four people. {STBG}. {NOHALO}. Medium view.",
  "They call out quietly with lifted faces and stay on their knees; nobody's mouth opens wide. Exactly four people.", 'I')
S('C22a', "{MEMORY}. {JESUS}, on the right, lays his hand on the bandaged eyes of a kneeling blind man; a lame man with a wooden crutch and a woman with a sick child wait behind him on the left. Exactly five people. {NOHALO}. Medium view.",
  "He keeps his hand on the blind man's eyes; the others wait and do not move. Exactly five people." + MANT)
S('C22b', "Close view of {PETER}, speaking with great earnestness to the people below him on the right, his open hand before his chest. {ONE}. {STBG}.",
  "He speaks a few earnest words, his hand still. Exactly one man." + LIPS + EYES)
S('C23a', "On a flat grey stone lie a heavy wooden mallet and exactly three long, rough iron nails; behind them a dark, empty hill under a black noon sky. {NOPEOPLE}. {NOWRITE}. No blood. Close view.",
  "A still life: nothing moves. Only the light dims very slightly. Exactly three nails.")
S('C23b', "Close view of several faces in the crowd, two bearded Judean men and a woman with a linen shawl, struck, their eyes lowered, one with his hand before his mouth. {THREE}. {STBG}. {GRAVE}.",
  "The three stand still and lower their eyes. Exactly three people. Their faces stay dry.", 'I')
S('C24a', "In the first light of dawn the great, solid, round stone lies rolled away from the low, square doorway of a tomb cut in pale rock; the inside is empty, and soft white light rests on a stone bench with folded linen. {NOPEOPLE}. {NOWRITE}. {FORMLESS}. Wide view.",
  "A still life: nothing moves. The soft light stays exactly as it is painted: no beams and no figure appear.")
S('C25a', "{MEMORY}. {DAVID_O}, stands on a wide, perfectly flat roof terrace of plain clay with a low, straight stone parapet, at evening under a dull blue sky, a small lyre in his arm, and sings with a calm, happy face. The floor under his feet is level: no gable, no slope, no tiles, no shingles. {ONE}. {NOHALO}. Medium view.",
  "He sings quietly, his fingers moving a little on the strings. Exactly one man." + LIPS + SKY)
S('C27a', "A deep, black gorge between towering walls of rock, seen from far below; high above, a narrow strip of clear, bright sky. {EMPTY}. View looking up.",
  "A still painting: nothing moves. The strip of sky stays exactly as it is.", 'I')
S('C28a', "{EMPTY}. A narrow, pale path leads up out of a dark valley over a green hill into wide, clear morning light. {FORMLESS}. No sun. Wide view.",
  "Only the grass at the edge of the path stirs a very little. The light stays exactly as it is painted." + SKY, 'I')
S('C29a', "An old rock-cut tomb in Jerusalem: leaning upright against a low limestone face one huge, thick, rough, dusty slab of grey stone covers the mouth of the burial cave completely like a lid; the rock around the slab is closed and solid: no dark opening, no doorway, no lintel; dry grass grows before it; two men in tasselled mantles stand before it with bowed heads. {TWO}. {NOWRITE}. No columns, no statues. Medium-wide view.",
  "The two men stand still with bowed heads; the stone does not move. Exactly two men." + SKY, 'I')
S('C30a', "{MEMORY}. {DAVID_O}, sits on a plain cedar chair and looks, deep in thought, into a soft golden light on the right, one hand raised as in an oath. {ONE}. {FORMLESS}. {NOHALO}. Medium view.",
  "He sits still, his hand raised; the soft light stays exactly the same size, shape and brightness. Exactly one man." + EYES)
S('C30b', "An empty, plain, high-backed cedar throne with a purple cloth laid over its arm in a quiet hall, soft daylight falling on the seat. {NOPEOPLE}. {NOWRITE}. {IMAGINED}.",
  "A still life: nothing moves. The soft light stays exactly as it is painted.", 'I')
S('C32a', "On {STEPS}: {PETER}, in the middle with one arm stretched out to those beside him, {JOHN_Z}, and {JAMES_Z}, on his left, {ANDREW}, and {THOMAS}, on his right, all with firm, open faces. Exactly five men in one row. Medium view.",
  "The man in the middle speaks, his arm stretched out and still; the others stand firm and still. Exactly five men." + LIPS)
S('C33a', "{EMPTY}. High above the clouds an immeasurable height of golden-white radiance, wide, calm and glorious, over a deep blue sea of cloud without any land. {FORMLESS}. Looking up.",
  "A still painting: nothing moves. The radiance glimmers very softly and stays the same size. No beams, no rays and no shape appear.", 'I')
S('C34a', "Close view of {DAVID_O}, very old, looking up in wonder and humility, his hand on his heart. {ONE}. {MEMORY}. {NOHALO}.",
  "He looks up and breathes, his hand on his heart. Exactly one man. His lips stay closed." + EYES)
S('C35a', "A plain, low wooden footstool stands on the bare stone floor of a great, empty hall; before it on the floor lie a few dropped crowns, a broken spear and a cracked shield. {NOPEOPLE}. {NOWRITE}. {IMAGINED}.",
  "A still life: nothing moves. Only the light dims very slightly.", 'I')
S('C36a', "On {STEPS}: {PETER}, stands with both arms stretched out over the crowd, whose heads are seen from behind at the bottom of the picture, his face burning with earnestness. {STBG}. Exactly one man on the steps. View from below.",
  "He speaks with stretched-out arms that stay where they are painted; the crowd in front stands still. Exactly one man on the steps." + LIPS)
S('C36b', "{MEMORY}. {JESUS}, seen from the front against a clear, pale sky, looks at us with calm majesty and great kindness, his lips closed. {ONE}. {NOHALO}. Head and shoulders.",
  "He looks at us quietly and breathes; his lips stay closed. The dark background stays dark and empty. Exactly one man." + EYES + MANT)

# ===== Acts 2:37-47
S('D37a', "In {STREET}: {NATIONS}, stands stricken: in front an old Judean man with a white beard beats his breast with bowed head, beside him a Parthian covers his face with one hand. Medium view.",
  "The old man lays his fist on his breast and bows his head; the people round him stand still. Nobody cries out.")
S('D37b', "At the foot of {STEPS}: a bearded Judean man in a brown tasselled mantle stretches both open hands up to {PETER}, who stands above him on the right with {JOHN_Z}. {THREE}. Medium view.",
  "The man below asks with stretched-out hands; the two above look down at him with closed lips. Exactly three men." + LIPS)
S('D38a', "On {STEPS}: {PETER}, bends down to the people below him and holds out one open hand to them, his face kind and urgent; the backs of a few listeners are seen in front. {STBG}. Medium view.",
  "He speaks a few kind, urgent words, his hand held out and still; the listeners stand still." + LIPS + EYES)
S('D39a', "In the crowd a young father holds a small girl of about three on his arm and an old grandmother with a linen shawl holds a boy of about six by the hand; all four look up and listen. {FOUR}. {STBG}. Medium view.",
  "The four listen; the little girl leans her head on her father's shoulder. Exactly four people.")
S('D39b', "{EMPTY}. A long, pale road runs from the hills of Jerusalem over plain after plain toward a far sea and distant blue coasts under a great open sky. No sun in the picture. Very wide view.",
  "A still painting: only the grass in front stirs a very little." + SKY, 'I')
S('D40a', "Close view of {PETER}, pleading with the people, his brow furrowed with concern, both hands open. {ONE}. {STBG}.",
  "He pleads quietly; his open hands stay as they are painted. Exactly one man." + LIPS + EYES)
S('D41a', "In {POOL}: {PETER}, stands waist-deep in the water on the right and lays his hand on the shoulder of a bearded man in a long tunic, who has just come up out of the water with wet hair and closed eyes. {TWO}. Medium view.",
  "The two men stand still in the water; it lies calm and flat: no waves, no rings, no splashes. Exactly two men.")
S('D41b', "{POOL}. Long lines of men and women of many lands, all fully dressed, wait on the broad steps round the whole pool, while in the water several pairs of people stand. Very wide view from above.",
  "The people on the steps stand still and wait; the water lies calm and flat: no waves, no foam. Nobody new appears.")
S('D42a', "In {HOUSER}: {JOHN_Z}, sits and teaches with one open hand; round him on the mats sit six men and women who listen eagerly. Exactly seven people. Medium view.",
  "The man in wine-red speaks quietly; the six others sit still and listen with closed lips. Exactly seven people." + LIPS + OIL)
S('D42b', "Close view: the hands of a man, coming from rust-brown sleeves, break one flat, round loaf of bread in two over a low wooden table with one plain clay cup; the open hands of others wait at the edge of the table. Only hands and forearms are in the frame, no faces. Exactly one loaf.",
  "The two hands hold the two halves of the loaf still; a few crumbs lie on the table and do not move. Nothing is poured.")
S('D43a', "In a lane in Jerusalem {JAMES_Z}, takes by both hands a lame man of about forty with a brown beard, who stands up from his mat, amazed; three neighbours look on with awe. Exactly five people. {STBG}. Medium view.",
  "The two men hold each other's hands firmly and look at each other, the man on the ground amazed; the three neighbours stand still. Exactly five people.", 'I')
S('D44a', "In a courtyard with one fig tree men and women of different lands and ages sit together in one large circle on mats and share bread, olives and figs from clay bowls. {EMPTYH}. Clear daylight. Wide view from above.",
  "The people sit in their places and talk quietly; each keeps the place he is painted in." )
S('D45a', "A well-dressed man of about fifty in a blue mantle lays a small, open leather purse with weighed silver pieces into the hands of {ANDREW}, on the right. {TWO}. {STBG}. Medium view.",
  "Both men hold the purse still between them; the silver lies in it and does not move. Nothing falls and nothing is taken out. Exactly two men.")
S('D45b', "At the door of a poor house {PHILIP}, gives a basket of bread and a folded woollen blanket to a poor old man in dark grey with a thin little boy at his side. {THREE}. Medium view.",
  "The basket stays where it is between the two men, held by both of them; the old man looks up gratefully and the boy watches. Exactly three people.")
S('D46a', "In {COURTT}: {PETER}, {JOHN_Z}, {JAMES_Z}, and {MATTHEW}, stand together in the front with open, lifted hands and pray; a crowd of worshippers, men and women, stands behind them. {NOHALO}. Wide view.",
  "The four men in front pray quietly with lifted hands; the crowd behind stands still." + AIR + SKY)
S('D46b', "In {HOUSER}: {MARY_M}, {JAMES_B}, {THOMAS}, and two women with linen shawls sit round a low table with bread, olives and lentils and look at one another with glad faces, lips closed. Exactly five people. Medium view.",
  "The five people sit still and look at one another gladly; the food lies untouched on the table. Exactly five people. Lips stay closed, no teeth show." + OIL)
S('D47a', "At evening on a street in Jerusalem a group of believers, men and women, walks singing past open doors, from which neighbours look out kindly; warm lamplight in the doorways. Deep blue, clear dusk sky. Wide view.",
  "The group stands and sings quietly; the neighbours in the doorways look on. The light in the doorways stays as it is painted." + SKY)
S('D47b', "In a doorway {PETER}, on the left, holds out his hand in welcome to a shy young couple and an old man, who come in from the dark street with one small clay lamp. {FOUR}. Medium view.",
  "The man on the left holds out his hand; the three newcomers stand in the doorway and bow their heads a little. Nobody goes past. Exactly four people." + OIL)
S('D47c', "Night over {JERUS}, seen from far: in the dark houses one small, warm light after another shines in doorways all over the city, many more than anyone can count. {NOPEOPLE}. A calm, dark-blue, starry sky. Very wide view.",
  "A still painting: the many small lights stay exactly as small as they are painted. Every star stays exactly where it is; no streak crosses the sky.", 'I')

NOTES = {
 "Text": "Acts 1:1-2, 12-26 and all of Acts 2, every verse complete, cut from the BSB by program. Acts 1:3-11 (the forty days, the promise and the ascension) is left out here because s08e08c has just told it; 1:12 follows directly on 1:2, which names the ascension.",
 "I": "Luke is not named in Acts; the writer (A01a) is a man at a table and is not named on screen. The 'one place' of 2:1 is painted as the upper room of 1:13 and the sermon on the steps of the same house: Acts does not say. The lands of 2:9-11 are painted as landscapes seen from high up and as the clothes of the crowd. The lots are two small stones (the text does not say what was used).",
 "choices": "The death of Judas (1:18-19) is spoken as written and never pictured: only an empty field; the difference from Matthew 27:5-8 is not explained. God, the Spirit and the right hand of God are wind, small flames and formless light, never a figure. 'Tongues like flames of fire': one small flame above each head, burning nothing; whether they rested on the Twelve or on all is left open by showing both. 2:18-21 (blood, fire, smoke, dark sun, red moon) is painted as Joel's words say, without a date. 2:23 is a mallet and three nails. 'Baptized' (2:38, 41): standing in a stepped pool, the manner not decided. The number 'about three thousand' is not pictured as a count. Bartholomew is not identified with Nathanael and has no face of his own. The brothers of Jesus are pictured as men of twenty to thirty, their exact kinship not discussed.",
}
finish(ID, "The Day of Pentecost", "Acts 1:1-2, 12-26; Acts 2", C, B, VO, [k + ': ' + v for k, v in NOTES.items()],
       ["Every spoken word is Scripture: Acts 1:1-2, 12-26 and Acts 2, complete.", "The imagery is artistic interpretation."], a['style'])
