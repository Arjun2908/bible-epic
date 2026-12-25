#!/usr/bin/env python3
"""Builds episodes/s08e05a/episode.json (Mark 8:22-26; Matthew 16:13-28; 17:1-20). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's08e05a'; a = L('s08e01a'); b = L('s08e02b'); m = L('s03e01a'); jb = L('s08e02a'); d = L('s08e04c')
C = {'JESUS': a['characters']['JESUS'], **{k: b['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'PHILIP']}, 'MOSES': m['characters']['MOSES'], 'JOHN_B': jb['characters']['JOHN_B']}
C['ELIJAH'] = {"name": "Elijah", "ref": "refs/REF-ELIJAH.jpg", "voice": "bm_fable -2",
  "desc": "Elijah the prophet, a rugged, weather-beaten Israelite man of about sixty, broad-shouldered and lean, with sun-darkened olive-brown skin, a craggy, square face with a broken nose, fierce, clear grey eyes under bushy grey brows, wild, thick, shoulder-length grey-black hair and a broad, bushy grey-black beard to the chest, wearing a calf-length dark-brown tunic with a wide, plain leather belt around his waist and over it a heavy, shaggy, blackish-brown mantle of goat's hair, and leather sandals"}
C['JESUS_T'] = {"name": "Jesus transfigured", "ref": "refs/REF-JESUS-TRANSFIGURED.jpg", "voice": "am_adam 1",
  "desc": "Jesus, transfigured: the same first-century Galilean Jewish man of about thirty with the same olive-brown face, dark brown eyes, short black hair and short trimmed black beard, but his face itself shines from within, forehead, cheeks and nose bright as sunlight, and his tunic, mantle and belt have all become pure, dazzling white, white as light, without any other colour"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'MEMORY', 'NOWRITE', 'CROWD', 'PRIESTS', 'COURTBG']}
B.update({k: b['blocks'][k] for k in ['EMPTY', 'FOUR', 'TASSEL']}); B['DISC'] = d['blocks']['DISC']
B.update({
 "BLIND": "a blind Galilean Jewish man of about forty-five with olive-brown skin, a broad, patient, weathered face, his eyes closed, short brown-grey hair and a short brown-grey beard, in a plain knee-length tunic of faded blue-grey wool with a rope belt",
 "SEES": "a Galilean Jewish man of about forty-five with olive-brown skin, a broad, weathered face with open, clear brown eyes, short brown-grey hair and a short brown-grey beard, in a plain knee-length tunic of faded blue-grey wool with a rope belt",
 "BETH": "a fishing village of low, flat-roofed houses of black basalt stone near a wide blue lake, with green hills round it, in the bright light of forenoon under a pale blue sky; no towers, no domes",
 "FIELDBG": "Behind there are only green fields and olive trees in daylight, out of focus: no houses, no people",
 "SPRINGS": "the foot of a huge, bare cliff of tawny and reddish limestone, where clear, shallow springs run out among boulders, plane trees and oleander, far in the north a long mountain with snow on its top, in clear daylight under a pale blue sky; no buildings, no temples, no statues, no caves with figures",
 "CLIFFBG": "Behind there is only the tawny limestone cliff in daylight, out of focus: no buildings, no statues",
 "MOUNT": "the bare, stony top of a high mountain with short grass between grey rocks, far below in the haze lie blue hills; no buildings, no trees",
 "MTBG": "Behind there is only a dull, dark blue-grey sky over a bare mountain top",
 "PATH": "a steep, stony mountain path between grey rocks and low bushes in clear morning light; no buildings",
 "FATHER": "a Galilean Jewish man of about forty with olive-brown skin, a thin, care-worn, narrow face with deep lines, short black hair with grey in it and a short black beard with grey in it, in an ankle-length tunic of dull yellow-brown wool with a cloth belt and a dark-brown mantle",
 "BOY": "his son, a slight Jewish boy of about twelve with olive-brown skin, short, tousled black hair and a pale, thin face, in a knee-length long-sleeved tunic of plain grey-green wool",
 "SCRIBES": "scribes and elders, grave, dignified Jewish men with long, well-combed grey and black beards, in ankle-length tunics of dark grey and brown wool and long tasselled mantles of dark blue and black with cloth wound round their heads",
 "JERUS": "Jerusalem in the first century on its hill, a walled city of pale limestone with the high, plain white and gold sanctuary standing above its flat roofs; no domes, no minarets, no crosses",
 "ROADBG": "Behind there are only a dry hillside and olive trees in daylight, out of focus",
})
VO = {"JS": b['voices']['JS'], "PE": "am_onyx 1", "BL": "am_echo -1", "DI": "am_eric", "G": "bm_george -2", "FA": "bm_daniel"}
M16 = {('MAT', 16, v): 'JS' for v in range(13, 29)}; M17 = {('MAT', 17, v): 'JS' for v in range(1, 21)}
SP = {('MRK', 8, 23): 'JS', ('MRK', 8, 24): 'BL', ('MRK', 8, 26): 'JS', **M16, **M17, ('MAT', 16, 14): 'DI', ('MAT', 16, 16): 'PE', ('MAT', 16, 22): 'PE', ('MAT', 17, 4): 'PE', ('MAT', 17, 5): 'G', ('MAT', 17, 10): 'DI', ('MAT', 17, 15): 'FA', ('MAT', 17, 16): 'FA', ('MAT', 17, 19): 'DI'}
beats([('MRK', 8, 22, 26), ('MAT', 16, 13, 28), ('MAT', 17, 1, 20)], SP)

REF('REF-ELIJAH', "Character reference sheet of {ELIJAH}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.")
REF('REF-JESUS-TRANSFIGURED', "Character reference sheet of {JESUS_T}: full-body front view and a head-and-shoulders portrait side by side, plain dark-grey background. The attached portrait shows the same man in his everyday clothes; keep his face, his hair and his beard exactly. Now his forehead, cheeks and nose shine from within like the sun, by far the brightest thing in the picture, and his whole clothing is dazzling white. No halo, no ring, no rays round his head. {SHEETBG}.", ['JESUS'])

# ===== Mark 8:22-26 the blind man
S('A22a', "On the lane into {BETH}: {JESUS}, walks in from the left with {PETER}, and {ANDREW}, while from the right villagers in brown and grey wool lead {BLIND}, toward him by the arms. {TASSEL}. Medium-wide view.",
  "The villagers bring the blind man one slow step nearer and stop; the three men on the left stand and wait. Everyone stays the same size." + MANT + AIR)
S('A22b', "Two villagers, a bearded man in brown wool and an old woman with a linen head shawl, plead with {JESUS}, and hold out open hands toward {BLIND}, who stands between them with closed eyes and bowed head. {FOUR}. A black basalt wall behind. Medium view.",
  "The old woman speaks a few pleading words; the blind man stands quite still with closed eyes; the man in the cream mantle listens with closed lips. Exactly four people." + MANT)
S('A23a', "Seen from the side on a field path outside {BETH}: {JESUS}, walks ahead and holds {BLIND}, by the hand, who follows him with careful steps. {TWO}. The village lies behind them on the left. Medium-wide view.",
  "The two walk slowly on in the direction they already face, hand in hand from start to finish, staying the same size. Exactly two people." + MANT + AIR)
S('A23b', "Close view: the strong brown hand of a working man, coming from a sleeve of undyed wool, firmly holds the groping hand of another man, coming from a faded blue-grey sleeve. {HANDS}. Exactly two hands. {FIELDBG}.",
  "The two hands hold each other quietly; the thumb of the leading hand moves a very little. Exactly two hands.")
S('A23c', "{JESUS}, on the left, stands close before {BLIND}, on the right, and lays both hands gently over the man's closed eyes. {TWO}. {FIELDBG}. Medium-close view, from the chest up.",
  "He keeps both hands resting quietly over the man's eyes; both breathe slowly. Exactly two people. No light comes from the hands." + MANT)
S('A23d', "{JESUS}, on the left, has lowered his hands and looks searchingly into the face of {SEES}, on the right, who blinks uncertainly. {TWO}. {FIELDBG}. Medium view.",
  "He asks a quiet question and waits; the other man blinks slowly. Exactly two people." + LIPS + MANT)
S('A24a', "What a man sees whose sight is only half restored: everything is blurred and swimming, pale daylight, green and brown smears, and in it several tall, dark, upright shapes like tree trunks with branches, which might be people walking. Nothing has a sharp edge. No faces.",
  "The blurred upright shapes sway very slightly from side to side. Nothing becomes sharp and nothing comes nearer." + SKY)
S('A24b', "Close view of the face of {SEES}, his eyes half open and narrowed, puzzled, straining to see something in the distance. {ONE}. {FIELDBG}.",
  "He narrows his eyes and looks slowly from side to side; he speaks a few wondering words." + LIPS + EYES)
S('A25a', "{JESUS}, seen half from behind on the left, again lays his hands on the closed eyes of {BLIND}, on the right, whose face is lifted in trust. {TWO}. {FIELDBG}. Close view, from the chest up.",
  "He holds his hands still over the closed eyes and then draws them back a very little. Exactly two people." + MANT)
S('A25b', "Close view of the face of {SEES}, his eyes now wide open, clear and brown, full of astonishment, his lips closed. {ONE}. {FIELDBG}. {NOHALO}.",
  "His wide eyes move slowly over everything he sees; he breathes in. His lips stay closed." + EYES)
S('A25c', "What a healed man sees: a green field in sharp, bright daylight, every flower, every blade of grass and every leaf of an olive tree clear and distinct, a small brown bird on a branch, far off a blue lake. {EMPTY}. Wide view.",
  "Only the grass and the flowers in front stir a very little; the bird sits still. The lake is flat and does not move." + SKY)
S('A26a', "{JESUS}, on the left, points with a kind, serious face along a path that leads away through the fields to a single small farmhouse, away from the village; {SEES}, on the right, listens with his hand on his heart. {TWO}. Medium-wide view.",
  "He speaks a few quiet words, his arm stretched toward the path; the other man nods slowly. Exactly two people." + LIPS + MANT)
S('A26b', "Seen from behind: {SEES}, walks alone along a field path toward a single small farmhouse of black basalt stone, his arms a little open, his head turned to look at the flowers beside the path. {ONE}. Wide view.",
  "He walks slowly on along the path, seen from behind the whole time. Exactly one person." + AIR + SKY)

# ===== Matthew 16:13-28 Caesarea Philippi
S('B13a', "{SPRINGS}. {JESUS}, and a group of {DISC}, small in the wide landscape, come along the path beside the water. {TASSEL}. Very wide view.",
  "The small group walks slowly on along the path, all staying small. The water lies flat and only glitters a little." + SKY)
S('B13b', "In {SPRINGS}: {JESUS}, sits on a boulder in the middle and asks a question with one open hand; {PETER}, {ANDREW}, {JAMES_Z}, and {JOHN_Z}, sit on the ground round him and listen. Exactly five men in the picture. Medium-wide view.",
  "He asks a quiet question and looks from one to another; the four others sit still and listen. Exactly five men." + LIPS + MANT)
S('B14a', "{ANDREW}, on the left and {PHILIP}, on the right, sitting side by side on boulders, answer eagerly and look at each other. {TWO}: two grown, bearded men. {CLIFFBG}. Medium view.",
  "The man on the left speaks a few words; the man on the right listens and nods once. Exactly two men." + LIPS)
S('B14b', "{MEMORY}. {JOHN_B}, stands on the stony bank of a brown river and calls out with one arm raised. {ONE}. {NOHALO}. Medium-wide view.",
  "He stands with raised arm and breathes; the river lies quiet behind him: no waves, no foam." + LIPS)
S('B14c', "{MEMORY}. {ELIJAH}, stands alone on a bare mountain ridge under a dark, stormy sky, his heavy mantle of hair drawn round him. {ONE}. {NOHALO}. Medium-wide view.",
  "He stands without moving and looks into the distance; his mantle hangs still." + SKY)
S('B14d', "{MEMORY}. An old prophet of Israel, white-bearded, in a torn grey robe, sits on the ground among the shadows of a bare stone room with his head in his hands. {ONE}. {NOHALO}. {NOWRITE}. Medium view.",
  "The old man sits bowed and breathes slowly; he does not lift his head.")
S('B15a', "Close view of the face of {JESUS}, from the chest up, looking straight at someone near us with a calm, earnest, searching look. {ONE}. {CLIFFBG}.",
  "He asks one quiet question and waits, his look steady." + LIPS + EYES + MANT)
S('B15b', "{JAMES_Z}, {JOHN_Z}, and {ANDREW}, sit side by side on the ground and say nothing; one looks at the ground, one at the others, one straight ahead. {THREE}: three men. {CLIFFBG}. Medium view.",
  "The three men sit in silence; one lowers his eyes. Their lips stay closed. Exactly three men.")
S('B16a', "{PETER}, has risen to his feet before {JESUS}, who sits on a boulder on the right; Peter stands on the left and speaks with a shining, certain face, one hand on his breast. {TWO}. {CLIFFBG}. Medium view.",
  "The standing man speaks firmly, his hand on his breast; the seated man looks up at him with closed lips. Exactly two men." + LIPS + MANT)
S('B16b', "Close view of the face of {PETER}, speaking with full conviction, his eyes wide and bright. {ONE}. {CLIFFBG}. {NOHALO}.",
  "He speaks a few firm words, his eyes steady." + LIPS + EYES)
S('B17a', "{JESUS}, on the right, has risen and lays both hands on the shoulders of {PETER}, on the left, and looks at him with deep gladness, lips closed. {TWO}. {CLIFFBG}. Medium-close view.",
  "He speaks quiet words, his hands resting on the other man's shoulders; the other looks at him and does not move. Exactly two men." + LIPS + MANT)
S('B17b', "{EMPTY}. High above the snowy top of a long mountain the clouds stand open and a soft, clear light rests in the opening. {FORMLESS}. Very wide view.",
  "A still painting: the clouds and the soft light stay exactly as they are painted: no rays, no beams, no sun disc. Only the grass in front stirs a very little.", 'I')
S('B18a', "{EMPTY}. Seen from below, the huge, tawny limestone cliff rises like a wall out of the ground, solid and unmoved, in the light of evening. The clear water runs out at its foot. No buildings, no statues. Wide view.",
  "Only the shallow water at the foot of the cliff glitters a little; it stays flat. The rock stands exactly as it is painted." + SKY)
S('B18b', "{IMAGINED}. A great, peaceful gathering of men, women and children of many peoples, with light-brown, olive, dark-brown and black skin, in simple coloured clothes of wool and linen, stand close together on a broad ledge of rock, small under a wide sky. No building, no leader. Wide view.",
  "The people stand quietly together; here and there a head turns. The number of people stays the same." + SKY, 'I')
S('B18c', "{NOPEOPLE}. In deep darkness stands a huge, closed double gate of black stone and heavy dark bronze bolts, set in black rock, cold and silent. {NOWRITE}. No figures, no faces, no skulls, no fire. Wide view from below.",
  "A still life: nothing moves. The gate stays shut from the first moment to the last, and no gap appears between its leaves. The dim light stays the same.", 'I')
S('B19a', "Close view: a large, simple key of dull bronze with a long, plain shaft and three square teeth lies on the open, strong hand of a fisherman coming from a rust-brown sleeve. {HANDS}. One hand only. {CLIFFBG}.",
  "The open hand holds the key quite still; the fingers close a very little. The key keeps its shape and size and does not shine.", 'I')
S('B19b', "Close view: two strong hands coming from rust-brown sleeves draw a knot tight in a thick rope of plaited flax. {HANDS}. Exactly two hands. A plain, dark background.",
  "The two hands hold the rope and pull the knot a little tighter. Exactly two hands, one rope.", 'I')
S('B19c', "Close view: two strong hands coming from rust-brown sleeves lie beside a thick rope of plaited flax whose knot has been undone; the rope lies open and loose on a flat stone. {HANDS}. Exactly two hands. A plain, dark background.",
  "The two hands lift slowly away from the loose rope. The rope stays where it lies. Exactly two hands.", 'I')
S('B20a', "{JESUS}, stands in the middle and lays one finger on his closed lips with a grave look; {PETER}, {JAMES_Z}, and {JOHN_Z}, stand close before him and listen. {FOUR}: four men. {CLIFFBG}. Medium view.",
  "He keeps his finger at his closed lips and looks from one to another; the others stand still. Exactly four men." + MANT)
S('B21a', "On a hill road at evening: {JESUS}, stands in front with a grave face and points with his arm toward the south, where range after range of hills fades into the dusk; {PETER}, {ANDREW}, and {JOHN_Z}, stand behind him, troubled. {FOUR}: four men. Medium-wide view.",
  "He speaks gravely, his arm stretched out; the three others look where he points and do not move. Exactly four men." + LIPS + MANT + SKY)
S('B21b', "{IMAGINED}. {EMPTY}. {JERUS}, seen from far off at the end of a long, empty road under dark clouds. Very wide view.",
  "Nothing moves but the thin grass beside the road. The city and the clouds stay exactly as they are painted.")
S('B21c', "{IMAGINED}. Five {SCRIBES}, and beside them two {PRIESTS}, stand in a half circle on a paved court and look coldly and silently at someone who is not in the picture. Exactly seven men. {COURTBG}. Medium-wide view.",
  "The men stand and stare; one narrows his eyes. Nobody takes a step. Lips stay closed. Exactly seven men.")
S('B21d', "{IMAGINED}. {EMPTY}. At first light in a garden a low doorway cut into a wall of rock stands open, and a big, round, flat stone lies rolled to its side; the doorway is dark and empty. Medium-wide view.",
  "A still painting: the doorway stays dark and empty and the stone does not move. Only the leaves in front stir a very little." + SKY)
S('B22a', "On the hill road {PETER}, on the left, has taken {JESUS}, on the right, aside by the arm and speaks to him with a horrified, pleading face, his free hand raised in refusal. {TWO}. {ROADBG}. Medium view.",
  "The bearded man in rust-brown speaks urgently and shakes his head once; the other stands still and looks at the ground. Exactly two men." + LIPS + MANT)
S('B22b', "Close view of the face of {PETER}, frightened and stubborn, his brows drawn together, speaking. {ONE}. {ROADBG}. {NOHALO}.",
  "He speaks a few urgent words." + LIPS + EYES)
S('B23a', "{JESUS}, on the right, has turned round and faces {PETER}, on the left, with a stern look, his arm stretched out and his open hand pointing to the ground behind himself; Peter has let go of him and draws back, shocked. {TWO}. {ROADBG}. Medium view.",
  "The man in the cream mantle speaks sternly, his arm staying where it is; the other stands frozen with closed lips. Exactly two men." + LIPS + MANT)
S('B23b', "Close view: the sandalled foot of a walking man, with the hem of a rust-brown tunic above it, has struck against a rough, half-buried stone in the middle of a dusty path. No face. Only feet and lower legs in the picture.",
  "A still life: the foot rests against the stone and the hem of the tunic stirs a very little. The stone does not move.", 'I')
S('B24a', "{JESUS}, stands on a rise beside the road and speaks to {DISC}, who stand below him and look up with grave faces, seen from behind and from the side. {TASSEL}. {ROADBG}. Medium-wide view.",
  "He speaks calmly with one open hand; the men listen without moving. The number of men stays the same." + LIPS + MANT)
S('B24b', "{IMAGINED}. Seen from behind: a lone, bearded man in a plain brown tunic walks uphill on a stony road, bent under a long, heavy, rough-hewn wooden beam that lies across his shoulders. {ONE}. No blood, no soldiers. Medium-wide view.",
  "He takes slow, heavy steps up the road, seen from behind the whole time; the beam stays on his shoulders. Exactly one person." + AIR + SKY)
S('B25a', "{IMAGINED}. A frightened, bearded man in a rich blue mantle crouches in a dark storeroom among big jars and clutches a small wooden chest to his breast with both arms. {ONE}. No writing, no coins to be seen. Medium view.",
  "He crouches quite still, clutches the chest and looks anxiously to one side. The chest stays closed.", 'I')
S('B25b', "{IMAGINED}. In morning light a poor, bearded man in a plain grey tunic walks out through an open door with empty, open hands and a calm, glad face, lips closed. {ONE}. {NOHALO}. Medium view.",
  "He takes one slow step out of the door and stands still, his hands open and empty, his lips closed.", 'I')
S('B26a', "{IMAGINED}. {ONE}: a bearded man in splendid robes of purple and gold wool stands small on a high terrace; before him, as far as the eye can see, lie palaces, vineyards, ships on a river and wide golden fields. Seen from behind. No statues, no domes. Very wide view.",
  "He stands without moving, seen from behind the whole time. The land below stays exactly as it is painted." + SKY, 'I')
S('B26b', "{NOPEOPLE}. {IMAGINED}. The same splendid terrace in grey dusk: a robe of purple and gold wool lies empty and crumpled on the paving stones beside an overturned golden cup. Nobody is there. Medium view.",
  "A still life: nothing moves. Only the grey light grows a very little dimmer.", 'I')
S('B27a', "{EMPTY}. Over a dark, wide land the whole sky stands open from one end to the other: towering clouds full of golden-white glory, light upon light, streaming from far, far above. {FORMLESS}. No throne. Very wide view.",
  "The great clouds and the light stay exactly as they are painted; only the thin grass in the dark foreground stirs. No sun disc, no star, no figure appears.")
S('B27b', "Close view of the face of {JESUS}, from the chest up, speaking solemnly and looking far into the distance. {ONE}. {ROADBG}.",
  "He speaks solemnly, his eyes on the distance." + LIPS + EYES + MANT)
S('B28a', "Close view of the faces of {JAMES_Z}, on the left, {PETER}, in the middle, and {JOHN_Z}, on the right, side by side, listening with great, astonished eyes, lips closed. {THREE}: three men. {ROADBG}. {NOHALO}.",
  "The three men listen; one draws a slow breath. Their lips stay closed. Exactly three men." + EYES)

# ===== Matthew 17:1-13 the mountain
S('C01a', "On {PATH}: {JESUS}, climbs ahead, highest up, and behind him climb {PETER}, {JAMES_Z}, and {JOHN_Z}. All are seen from behind and below, all backs to us. {FOUR}: four men. Wide view.",
  "The four men climb slowly on, seen from behind the whole time, staying the same size. Exactly four men." + MANT + AIR + SKY)
S('C01b', "{EMPTY}. One high mountain stands alone above green hills in the first light of morning, its bare top in the clouds. Very wide view.",
  "Nothing moves but the grass in front. The mountain and the clouds stay exactly as they are painted.", 'I')
S('C02a', "On {MOUNT}, under a dull, dark blue-grey sky: {JESUS_T}, stands alone on the rocks, his arms a little open. His face is like the sun, by far the brightest thing in the picture, and his white clothes light up the stones at his feet. {ONE}. No ring of light, no disc behind his head. Medium-wide view.",
  "He stands quite still. His face shines the whole time, from the first moment to the last, and his white clothes stay just as bright and hang still. No rays, no beams, no ring and no wings appear.")
S('C02b', "Close view, from the chest up, of {JESUS_T}, looking calmly ahead. His forehead, cheeks and nose shine from within; his eyes stay dark and gentle. The background behind his head is dark and plain, with no ring and no disc. {ONE}.",
  "He looks calmly ahead and breathes. His face shines the whole time, from the first moment to the last. No rays, no ring and no disc appear." + " His eyes stay dark and gentle.")
S('C02c', "Close view of {PETER}, on the left, {JAMES_Z}, in the middle, and {JOHN_Z}, on the right, crouching on the rocks, lit up by a strong white light from the front, shielding their eyes with their hands, overwhelmed. {THREE}: three men. {MTBG}.",
  "The three men crouch still with their hands before their brows and stare; the white light on them stays the same. Exactly three men." + EYES)
S('C03a', "On {MOUNT}, under a dull, dark blue-grey sky: {JESUS_T}, stands in the middle; on the left stands {MOSES}, and on the right stands {ELIJAH}; both have turned to him and talk with him. {THREE}. No wings, no halo, no ring of light. Medium-wide view.",
  "The two old men speak quietly to the man in white, who turns his eyes from one to the other. All robes hang still. His face shines the whole time. Exactly three people. No rays appear.")
S('C03b', "Close view of {MOSES}, on the left and {ELIJAH}, on the right, side by side, lit from one side by a clear white light, speaking gravely with someone who is outside the picture. {TWO}: two old men. {MTBG}. {NOHALO}.",
  "The man on the left speaks a few quiet words; the other listens with closed lips. The light on them stays the same. Exactly two men." + LIPS)
S('C04a', "On {MOUNT}: {PETER}, stands on the left with both hands spread out and speaks, bewildered and eager, toward {JESUS_T}, on the right. {TWO}. Medium-wide view.",
  "The man on the left speaks a few eager words with open hands; the man in white looks at him quietly, his face shining the whole time. Exactly two people. No rays appear." + LIPS)
S('C04b', "{IMAGINED}. {NOPEOPLE}. On a bare mountain top three small shelters of leafy branches stand side by side in one row, with a clear gap between each and the next: three in all and no more. Wide view.",
  "Only the leaves on the three shelters stir a very little. There are exactly three shelters from beginning to end." + SKY, 'I')
S('C05a', "On {MOUNT}: a great, bright, softly shining white cloud has come down over the mountain top and has wrapped it round; in it three standing figures are only faint, pale shapes, and in front {PETER}, {JAMES_Z}, and {JOHN_Z}, small and dark, seen from behind, shrink back. Wide view.",
  "The bright cloud stays exactly as it is painted, soft and shining, without any shape in it. The three small men in front stay where they are and shrink together a little. Exactly three men in front.")
S('C05b', "{EMPTY}. The inside of a bright cloud: only soft, white and pale-golden, shining mist from edge to edge, a few grey rocks at the bottom of the picture. {FORMLESS}.",
  "The bright mist glimmers very softly and stays exactly as it is painted. No figure, no face, no bird and no shape of any kind ever appears in it. No rays, no sun disc.")
S('C06a', "On {MOUNT}, in bright white light: {PETER}, {JAMES_Z}, and {JOHN_Z}, lie facedown on the ground, their foreheads on the rock, their hands over their heads; no face can be seen. {THREE}: three men. Medium-wide view.",
  "The three men lie facedown and do not move; only their backs rise and fall with their breath. No one lifts his head. Exactly three men.")
S('C07a', "On {MOUNT}, in quiet, ordinary daylight: {JESUS}, bends down and lays his hand on the shoulder of {PETER}, who lies facedown on the ground; beside him lie {JAMES_Z}, and {JOHN_Z}. {FOUR}: four men. Medium view.",
  "He keeps his hand on the man's shoulder and speaks quietly; the men on the ground stay down. Exactly four men." + LIPS + MANT)
S('C07b', "Close view: the strong brown hand of a working man, coming from a sleeve of undyed wool, rests gently on a broad shoulder in a rust-brown tunic with a dark-grey mantle. {HANDS}. One hand only. A grey rock behind.",
  "The hand rests quietly on the shoulder, which rises and falls with a breath. One hand only.")
S('C08a', "On {MOUNT}, in quiet, ordinary daylight: {JESUS}, stands alone on the rocks in his everyday clothes; in front, seen from behind, {PETER}, {JAMES_Z}, and {JOHN_Z}, kneel and look up at him. There is no one else. {FOUR}: four men. Wide view.",
  "The three kneeling men look up without moving, seen from behind; he looks at them kindly. Exactly four men." + MANT + SKY)
S('C09a', "On {PATH}: {JESUS}, comes down toward us and speaks earnestly over his shoulder to {PETER}, {JAMES_Z}, and {JOHN_Z}, who follow him. {FOUR}: four men. Medium-wide view.",
  "He stands still on the path and speaks a few earnest words to the three behind him, who listen. Nobody takes a step. Exactly four men." + LIPS + MANT + AIR)
S('C10a', "On {PATH}: {JOHN_Z}, on the left, asks a question with a puzzled face; {JESUS}, on the right, listens to him. {TWO}. Medium view.",
  "The young man in wine-red asks a few words; the other listens with closed lips. Exactly two men." + LIPS + MANT)
S('C11a', "{MEMORY}. {ELIJAH}, stands before a heap of loose, rough stones built up as an altar and lifts both arms to a dark sky. {ONE}. No fire. {NOHALO}. Medium-wide view.",
  "He stands with lifted arms and breathes; nothing else moves. No fire and no light appears." + SKY, 'I')
S('C12a', "Close view of the face of {JESUS}, from the chest up, sorrowful, speaking and looking down the path. {ONE}. Behind there are only grey rocks, out of focus.",
  "He speaks a few sorrowful words and lowers his eyes. His face stays dry." + LIPS + EYES + MANT)
S('C12b', "{MEMORY}. {JOHN_B}, sits in a dark dungeon of rough stone against the wall, looking up at a small, high opening with daylight. {ONE}. No chains to be seen, no blood. {NOHALO}. Medium view.",
  "He sits still and looks up toward the opening; his chest rises and falls. The light stays the same.")
S('C13a', "On {PATH}: {PETER}, {JAMES_Z}, and {JOHN_Z}, have stopped and look at each other with sudden understanding and grief, lips closed. {THREE}: three men. Medium view.",
  "The three men look at one another; one bows his head. Their lips stay closed and nobody smiles. Exactly three men.")

# ===== Matthew 17:14-20 the boy
S('C14a', "At the foot of a mountain in bright daylight a big, restless {CROWD}, fills an open meadow; {JESUS}, with {PETER}, {JAMES_Z}, and {JOHN_Z}, comes down toward them on the right. {TASSEL}. No buildings. Wide view.",
  "The four men stand at the edge of the meadow and look at the crowd; heads in the crowd turn to them. Everyone stays the same size." + MANT + SKY)
S('C14b', "{FATHER}, has fallen on his knees on the grass on the left before {JESUS}, on the right, and lifts both hands to him, desperate. {TWO} near us; behind them, far and out of focus, only the crowd. Medium view.",
  "The kneeling man speaks pleading words with lifted hands; the other looks down at him with closed lips. Two people in front." + LIPS + MANT)
S('C15a', "{IMAGINED}. {FATHER}, kneels on an earth floor and holds {BOY}, who lies stiffly across his arms with closed eyes and clenched fists. {TWO}. A bare wall of basalt stone behind. Medium view.",
  "The father holds the boy firmly and bends over him; the boy lies stiff with closed eyes. Exactly two people. The father's face stays dry.")
S('C15b', "{IMAGINED}. {FATHER}, pulls {BOY}, who has gone limp, back by both arms from a small cooking fire on the ground. The boy is unhurt and does not touch the fire. {TWO}. Medium view.",
  "The father holds the boy tightly to himself, away from the fire. The fire stays small. Exactly two people.")
S('C15c', "{IMAGINED}. {FATHER}, stands up to his knees in the shallow edge of a lake and carries {BOY}, dripping and limp with closed eyes, in his arms. {TWO}. Medium-wide view.",
  "He stands still with the boy in his arms and breathes hard. The water lies flat: no waves, no splashes, and nothing drips. Exactly two people.")
S('C16a', "Beside the crowd {ANDREW}, and {PHILIP}, stand helplessly with lowered eyes and empty, hanging hands; before them {BOY}, sits crumpled on the grass. {THREE}: two grown, bearded men and one boy. Medium view.",
  "The two men stand still, and one shakes his head slowly; the boy sits bowed and does not look up. Exactly three people. Lips stay closed.")
S('C17a', "{JESUS}, stands on the left before a dense half circle of {CROWD}, and speaks with pain and indignation in his face, one hand stretched out, palm up. {TASSEL}. Medium view.",
  "He speaks a few sorrowful, stern words, his hand stretched out; the people look at him in silence." + LIPS + MANT)
S('C17b', "Seen from the side: {FATHER}, leads {BOY}, who can hardly stand, with an arm round his shoulders across the grass toward {JESUS}, who waits on the right with an open hand. {THREE}. Medium-wide view.",
  "The father and the boy take one slow step and stop; the man on the right holds out his hand. Exactly three people." + MANT)
S('C18a', "{BOY}, lies on his back on the grass with clenched fists and closed eyes; {JESUS}, stands over him, upright and stern, one hand stretched out flat above him in command. {TWO} near us. No creature, no spirit, no shadow figure and no light. Medium view.",
  "The standing man holds his hand out and speaks one stern word; the boy lies still and his fists slowly open. No shape comes out of him and no light appears. Two people." + LIPS + MANT)
S('C18b', "{FATHER}, kneels on the grass and holds {BOY}, in his arms, who sits upright now, awake, with clear open eyes, and looks at him quietly. {TWO}. A green meadow behind, out of focus. {NOHALO}. Medium-close view.",
  "The father presses his cheek to the boy's hair and closes his eyes; the boy looks calmly ahead. Exactly two people. Lips stay closed.")
S('C19a', "Evening, inside a simple house of black basalt stone lit by one small clay oil lamp: {JESUS}, sits on a mat on the right; {ANDREW}, {PHILIP}, and {JAMES_Z}, stand before him on the left, and Andrew asks him something, ashamed. {FOUR}: four men. {NOWRITE}. Medium view.",
  "The tall man in green asks a few quiet words; the others stand with lowered eyes; the seated man listens. The small flame stays small. Exactly four men." + LIPS + MANT)
S('C20a', "Close view: on the open palm of a strong brown hand, coming from a sleeve of undyed wool, lies one single tiny, round, dark-brown mustard seed, no bigger than the head of a pin. {HANDS}. One hand, one seed. A dark background with warm lamplight.",
  "The open hand holds quite still, a still painted picture; the tiny seed stays where it lies and keeps its size. One hand, one seed.")
S('C20b', "By lamplight: {JESUS}, seated on a mat, holds out his open hand with something tiny on it and speaks with quiet warmth to {ANDREW}, and {PHILIP}, who bend forward to see it. {THREE}: three men. A dark basalt wall behind. Medium view.",
  "He speaks quietly, his open hand staying where it is; the two others look at it. Exactly three men." + LIPS + MANT)
S('C20c', "{EMPTY}. Dusk: one huge, dark mountain with a bare top stands against a clear evening sky; in front of it in the grass one small, slender mustard plant with yellow flowers. Wide view, low over the ground.",
  "Only the small mustard plant stirs a very little. The mountain and the sky stay exactly as they are painted.", 'I')

NOTES = [
 "Text: Mark 8:22-26, Matthew 16:13-28 and 17:1-20, every listed verse complete, one beat per verse, cut from the BSB by program (pipeline/author.py). Matthew 17:21 is not in the BSB main text and is not listed. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology.",
 "Speakers: N narrator, JS Jesus, PE Peter, BL the blind man, DI the disciples, G the voice from the cloud, FA the father.",
 "Still ids: A = Mark 8, B = Matthew 16, C = Matthew 17, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized.",
 "Mark 8:23 'spit on the man's eyes' is spoken and not pictured in close-up; the healing is two layings-on of hands with a blurred view between (T: 'like trees walking around'). No light comes from hands.",
 "Matthew 16:18: what 'this rock' means is disputed. The pictures show Peter, a cliff and a gathered people side by side and do not decide. The keys, binding and loosing are plain objects (I). 'The gates of Hades' is a shut gate in the dark. 16:14 Jeremiah is an unnamed old prophet without a sheet.",
 "16:21 suffering, death and resurrection are pictured only as a far city, waiting men and an empty rock tomb (I). 16:23: no devil is shown; the words are to Peter. 16:24 the cross is a rough beam on a man's shoulders seen from behind. 16:27-28: glory is formless light and cloud, and what 'will not taste death' refers to is not decided. The scribes, elders and priests are painted as dignified men; Jesus and everyone who follows him are Jews like them.",
 "17:1 the mountain is not identified. 17:2 follows the text: the face shines like the sun and the clothes are white as light; no halo, disc or rays. New sheet JESUS_T. 17:3 Moses is REF-MOSES (his age at this appearing is not stated); Elijah is a new sheet from 2 Kings 1:8 (hair, leather belt), to be reused in 1 and 2 Kings. 17:5 the Father is only a bright cloud.",
 "17:15-18 the illness is shown quietly (stiff, limp), the demon never; the boy is unhurt and fully clothed.",
]
finish(ID, "Who Do You Say I Am?", "Mark 8:22-26; Matthew 16:13-28; 17:1-20", C, B, VO, NOTES, ["Every spoken word is Scripture: Mark 8:22-26; Matthew 16:13-28; 17:1-20, complete.", "The imagery is artistic interpretation."], a['style'])
