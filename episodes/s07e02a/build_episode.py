#!/usr/bin/env python3
"""Builds episodes/s07e02a/episode.json and layout.json (Daniel 1-3, selected). Run from the repo root. LITE unit: every motion counts the people."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e02a'; a = L('s04e02a'); k = L('s06e05b')
C = {'NEBUCH': k['characters']['NEBUCH']}
def CH(key, name, ref, voice, desc): C[key] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('DANIEL', 'Daniel as a young man', 'REF-DANIEL-YOUNG', 'am_puck 1', "Daniel, a slender, upright Judean man of about twenty with light olive-brown skin, a clear, narrow face with high cheekbones, a straight nose and calm, very attentive dark brown eyes, short, wavy black hair and only a first trace of a black beard along the jaw, wearing an ankle-length, long-sleeved tunic of plain cream linen, a deep-red woven sash and leather sandals")
CH('SHADRACH', 'Shadrach, Hananiah', 'REF-SHADRACH', 'am_michael', "Shadrach, a tall, strong Judean man of about twenty-three with olive-brown skin, a square, honest face with a short black beard and thick brows, wearing a wound turban of dark-blue linen, a knee-length, long-sleeved robe of dark-blue wool with a cream belt, loose cream trousers and leather shoes")
CH('MESHACH', 'Meshach, Mishael', 'REF-MESHACH', 'am_michael', "Meshach, a short, stocky Judean man of about twenty-three with olive-brown skin, a round, broad face with a curly brown beard and warm brown eyes, wearing a wound turban of ochre-yellow linen, a knee-length, long-sleeved robe of ochre-yellow wool with a brown belt, loose brown trousers and leather shoes")
CH('ABEDNEGO', 'Abednego, Azariah', 'REF-ABEDNEGO', 'am_michael', "Abednego, a lean, wiry Judean man of about twenty-two with olive-brown skin, a long, thin face with a thin, straight black beard and a pointed chin, wearing a wound turban of moss-green linen, a knee-length, long-sleeved robe of moss-green wool with a red belt, loose grey trousers and leather shoes")
CH('DSTATUE', 'the statue of the dream', 'REF-DREAM-STATUE', '', "a gigantic statue of a standing, long-bearded king with his arms at his sides: the head of shining gold, the chest and the arms of bright silver, the belly and the thighs of reddish-brown bronze, the lower legs of dark grey iron, and the feet a patchwork of dark iron and pale brown clay")
B = {x: a['blocks'][x] for x in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'SHEETBG', 'NOWRITE', 'EMPTY', 'FORMLESS']}
B.update({x: k['blocks'][x] for x in ['BABSOL', 'BABOFF', 'EXILESJ']}); B['BABYLON'] = L('s06e04a')['blocks']['BABYLON']
B.update({
 "PALACE": "a high, dim palace hall with plain walls of deep-blue glazed brick and straight ceiling beams of dark wood; no arches, no round columns, no pictures",
 "THRONE": "a high-backed throne of dark wood and ivory on three plain steps",
 "YOUTHS": "four Judean youths of about eighteen with olive-brown skin and short black hair in plain, ankle-length cream linen tunics",
 "ASHP": "Ashpenaz, the chief of the court officials, a heavy, beardless Babylonian man of about fifty with a smooth, worried, kind face, in an ankle-length fringed robe of violet wool and a low round cap",
 "WISE": "astrologers of Babylon, lean Mesopotamian men between forty and sixty with light-brown skin, clean-shaven faces and completely shaved, bare heads, in ankle-length, fringed robes of saffron-yellow and white linen; no beards, no hats, no caps",
 "ARIOCH": "Arioch, the commander of the king's guard, a scarred, powerful Babylonian man of about forty-five with a square, curled black beard, a pointed bronze helmet and a knee-length dark-red fringed tunic with a wide leather belt",
 "ROOMD": "a simple room with plain, tan mud-brick walls, woven mats on the floor and one small open clay oil lamp; no glass, no chairs",
 "GSTATUE": "an immensely tall, very slender statue of a standing man, all of shining gold, ten times as high as it is wide, as high as a tower, on a low square base",
 "DURA": "a wide, flat, dusty plain under a burning sky, the far walls of Babylon on the horizon",
 "CROWDB": "officials of many nations, men with light-brown, olive-brown and dark-brown skin in long fringed robes of blue, red, ochre and white with caps and turbans",
 "MUSIC": "musicians with a long curved horn, a reed flute, a lyre, a tall harp and double pipes",
 "FURN": "a huge, square, tower-like furnace of blackened brick, open at the top, with one low, wide opening at its foot, a ramp of earth leading up to its upper edge",
 "FOURTH": "a fourth man, tall and calm, in a plain, long white robe, whose face and clothes shine with a quiet, clear light, without wings and without a halo",
})
VO = {"AS": "bm_lewis", "WI": "bm_fable", "AR": "am_onyx -1", "FR": "am_michael", "HE": "am_eric 1", "NE": C['NEBUCH']['voice'], "DA": C['DANIEL']['voice']}
D = 'DAN'
SP = {(D, 1, 10): 'AS', (D, 1, 12): 'DA', (D, 1, 13): 'DA', (D, 2, 3): 'NE', (D, 2, 4): 'WI', (D, 2, 5): 'NE', (D, 2, 10): 'WI', (D, 2, 11): 'WI', **{(D, 2, v): 'DA' for v in range(20, 24)}, (D, 2, 25): 'AR', (D, 2, 26): 'NE', **{(D, 2, v): 'DA' for v in range(27, 46)}, (D, 2, 47): 'NE',
      (D, 3, 4): 'HE', (D, 3, 5): 'HE', (D, 3, 6): 'HE', (D, 3, 9): 'WI', (D, 3, 12): 'WI', (D, 3, 14): 'NE', (D, 3, 15): 'NE', (D, 3, 16): 'FR', (D, 3, 17): 'FR', (D, 3, 18): 'FR', (D, 3, 24): ['NE', 'WI'], (D, 3, 25): 'NE', (D, 3, 26): 'NE', (D, 3, 28): 'NE'}
for p in [[(D, 1, 1, 3), (D, 1, 6, 8), (D, 1, 11, 12)], [(D, 1, 14, 15), (D, 1, 17, 17), (D, 1, 19, 19)], [(D, 2, 1, 5)], [(D, 2, 10, 12), (D, 2, 16, 22)], [(D, 2, 25, 28), (D, 2, 31, 40), (D, 2, 44, 45), (D, 2, 47, 48)], [(D, 3, 1, 1), (D, 3, 4, 4), (D, 3, 5, 6), (D, 3, 8, 9), (D, 3, 12, 26), (D, 3, 28, 28)], [(D, 3, 30, 30)]]: beats(p, SP)
E_ = " Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted."
def N(n): return f" Exactly {n} from beginning to end; nobody enters the picture."
SHUT = " Lips stay closed."; NIN = " Nobody enters the picture and nobody leaves it."
ORDER = {}
def bid(i): return f"bdan{'ABC'.index(i[0]) + 1}_{int(i[1:3]):02d}"
def M(i, prompt, motion, tag='T'): ORDER.setdefault(bid(i), []).append(i); S(i, prompt, motion + E_, tag)
def P(i, prompt, tag='T'): ORDER.setdefault(bid(i), []).append(i); S(i, prompt, '', tag)
for key, ref in (('DANIEL', 'REF-DANIEL-YOUNG'), ('SHADRACH', 'REF-SHADRACH'), ('MESHACH', 'REF-MESHACH'), ('ABEDNEGO', 'REF-ABEDNEGO')):
    REF(ref, "Character reference sheet of {" + key + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. His hands are empty, his lips are closed, his face is calm and serious. No halo. {SHEETBG}.")
REF('REF-DREAM-STATUE', "Object reference sheet: {DSTATUE}. The whole statue from the top of the head to the feet, seen straight from the front, standing alone in the middle on dark, bare ground, dark brown empty background. The five parts are sharply told apart from top to bottom: gold, silver, bronze, iron, iron mixed with clay. {NOPEOPLE}. {NOWRITE}.")

# ===== Daniel 1
M('A01a', "The army of Babylon, {BABSOL}, lies in a dense ring round Jerusalem, a walled city of pale stone on a ridge; smoke stands over the hills. {NOGORE}. {NOWRITE}. Very wide view from a height.",
  "The far smoke rises very slowly; the small soldiers stand still." + NIN)
M('A02a', "Two {BABSOL}, carry a chest with golden cups and bowls down a flight of steps before a high, plain wall of huge pale stone blocks; an old priest in white stands aside and covers his face. {THREE}. {GRAVE}. Medium view.",
  "The two soldiers stand on the steps and hold the chest; the old priest stands still with his hands before his face." + N('three men'))
P('A02b', "In a dark treasure house of glazed blue brick golden cups and bowls from Jerusalem stand in rows on a shelf at the feet of a huge, dark, bearded idol. {NOPEOPLE}. {NOWRITE}. Medium-wide view.")
M('A03a', "{NEBUCH}, on {THRONE}, gives an order with an outstretched hand to {ASHP}, who bows before him. {TWO}. {PALACE}. Medium-wide view.",
  "The seated king speaks one short order; the other man stays bowed and still." + N('two men') + LIPS)
P('A03b', "{EXILESJ}, among them {YOUTHS}, walk in a long line along a broad brown river toward {BABYLON}. {GRAVE}. {NOGORE}. Very wide view.", 'I')
M('A06a', "{YOUTHS}, stand side by side in a sunny courtyard of tan brick; the second from the left is {DANIEL}. {FOUR}. {GRAVE}. {NOHALO}. Medium view.",
  "The four stand still and look straight ahead; only their eyes move a little." + N('four men') + SHUT)
M('A07a', "{ASHP}, walks along a row of {YOUTHS}, and lays his hand on the shoulder of one of them, giving him a new name. Exactly five men. {GRAVE}. {PALACE}. Medium view.",
  "The older man speaks quietly, his hand on the shoulder; the four youths stand still with closed lips." + N('five men') + LIPS)
M('A08a', "At a table laden with roast meat, white bread and golden wine cups sits {DANIEL}, and quietly pushes the full plate away from him with one hand. {ONE}. {NOHALO}. Dim blue-brick wall behind him. Medium view.",
  "He holds his hand at the plate and looks at it calmly; nothing else moves." + N('one man') + SHUT)
P('A08b', "Close view of {DANIEL}, his jaw set, quiet and quite sure. {ONE}. {NOHALO}. Dark, plain background.")
M('A11a', "{DANIEL}, stands before a steward, a thin, bearded Babylonian man of about forty in a brown fringed robe with a wine jug in his hands, and speaks to him kindly with an open hand. {TWO}. {NOHALO}. Medium view.",
  "The young man in cream speaks politely with his open hand; the man with the jug listens with closed lips and does not pour." + N('two men') + LIPS)
P('A12a', "Close view of a plain wooden table: clay bowls with lentils, beans, cucumbers, leeks and green herbs, and one clay jug of clear water. {NOPEOPLE}. {NOWRITE}.")
M('A14a', "{YOUTHS}, sit round a low table with clay bowls of green vegetables and clay cups of water, eating and laughing quietly; at the far end of the hall other youths sit at rich, golden plates. {NOHALO}. {PALACE}. Medium-wide view.",
  "The four in front eat calmly and smile a little; those far behind sit still." + NIN)
P('A15a', "Close view of four healthy, bright faces of beardless Judean youths of about eighteen side by side in morning light, all men, bareheaded, short black hair, plain cream tunics; behind them, out of focus, three other beardless youths of the same age with pale, puffy, tired faces. {NOHALO}.")
M('A17a', "At night {DANIEL}, sits by a small clay lamp over soft clay tablets, and on the wall behind him lies a quiet, golden light without a source. {ONE}. {FORMLESS}. {NOWRITE}. {NOHALO}. {ROOMD}. Medium view.",
  "He reads quietly; only his eyes move; the small flame flickers." + N('one man') + SHUT + EYES)
M('A19a', "{NEBUCH}, sits on {THRONE}, and leans forward, surprised, to {DANIEL}, who stands before him with three other young Judeans in cream tunics. Exactly five men. {PALACE}. {NOHALO}. Medium-wide view.",
  "The young man in front speaks calmly; the king listens without moving; the three behind stand still with closed lips." + N('five men') + LIPS)
# ===== Daniel 2
M('B01a', "Deep night: {NEBUCH}, without his cap, in a white linen night tunic, sits upright in a wide, dark bed, sweat on his forehead, his eyes wide with fear. {ONE}. {PALACE}. Moonlight. Medium view.",
  "He sits still and breathes heavily; his eyes stare into the dark." + N('one man') + SHUT + EYES)
M('B02a', "Before {THRONE}, with {NEBUCH}, crowd a dozen {WISE}, bowing low. {PALACE}. Torchlight. Medium-wide view.",
  "The old men stay bowed and still; the king looks at them without moving." + NIN + SHUT)
M('B03a', "Close view of {NEBUCH}, tired and tense, dark rings under his eyes, his hand at his temple. {ONE}. Dark blue-brick wall behind.",
  "He speaks low, his hand stays at his temple." + N('one man') + LIPS + EYES)
P('B04a', "Three {WISE}, smile smoothly and spread their hands. {THREE}. {PALACE}. Medium view.")
M('B05a', "{NEBUCH}, has risen from {THRONE}, and points down at a group of {WISE}, who draw back in terror. {PALACE}. {NOGORE}. Medium-wide view.",
  "The king stands with his arm stretched out and speaks; the old men stand still, frozen with fear." + NIN + LIPS)
M('B10a', "Close view of one of {WISE}, trembling, his open hands lifted helplessly, sweat on his forehead. {ONE}. {PALACE}.",
  "He speaks fearfully; his hands stay lifted." + N('one man') + LIPS + EYES)
P('B11a', "{EMPTY}. View from the top of the great square stepped tower of {BABYLON}, up into an endless, cold night sky full of silent stars. Very wide view.", 'I')
P('B12a', "{ARIOCH}, with drawn sword leads six {BABSOL}, by torchlight through a narrow street of tan brick; people shut their doors. {NOGORE}. {NOWRITE}. Medium-wide view.")
M('B16a', "{DANIEL}, stands small and calm before {NEBUCH}, who sits brooding on {THRONE}. {TWO}. {PALACE}. {NOHALO}. Wide view.",
  "The young man speaks calmly and stands still; the king does not move." + N('two men') + LIPS)
M('B17a', "In {ROOMD}, {DANIEL}, sits on the floor mat with three young Judean friends in cream tunics, their heads close together, and tells them of the danger. {FOUR}. {GRAVE}. {NOHALO}. Medium view.",
  "One of them, the one with the deep-red sash, speaks quietly; the other three listen with closed lips; the small flame flickers." + N('four men') + LIPS)
P('B18a', "The four young Judeans in cream tunics kneel in a circle on the floor with their faces to the ground and pray. {FOUR}. {NOHALO}. {ROOMD}. Seen from above.")
M('B19a', "Night: {DANIEL}, lies on his mat with open eyes, and quiet, deep golden light fills the dark room from wall to wall. {ONE}. {FORMLESS}. {NOHALO}. Medium view.",
  "He lies still and looks into the light in wonder." + N('one man') + SHUT + EYES)
M('B20a', "{DANIEL}, stands on a flat roof in the first light of dawn with lifted open hands and praises God. {ONE}. {NOHALO}. The roofs of Babylon far below. Medium view.",
  "He stands with lifted hands and speaks quietly, his head still." + N('one man') + LIPS)
P('B21a', "{EMPTY}. One wide sky over a plain: on the left summer sun over ripe fields, on the right winter clouds over bare trees, one single continuous landscape. Very wide view.")
P('B21b', "Painted as a thought: a plain golden headband, a smooth circlet as wide as a man's head, without points and without jewels, lies on dark brick steps before a plain, empty, square wooden chair in quiet morning light. No arch. {NOPEOPLE}. {NOWRITE}. Close view.", 'I')
P('B22a', "{EMPTY}. Deep darkness between black rocks, and far within it a clear, warm light. {FORMLESS}. Wide view.")
M('B25a', "{ARIOCH}, comes hurriedly before {THRONE}, with {NEBUCH}, and points back with his thumb at {DANIEL}, who stands quietly behind him. {THREE}. {PALACE}. {NOHALO}. Medium-wide view.",
  "The man with the helmet speaks and points; the king and the young man stand and sit still with closed lips." + N('three men') + LIPS)
M('B26a', "Close view of {NEBUCH}, leaning forward, his eyes narrow, doubt and hope in his face. {ONE}. Dark blue-brick wall behind.",
  "He asks one question, his head still." + N('one man') + LIPS + EYES)
M('B27a', "Close view of {DANIEL}, answering the king without fear and without pride. {ONE}. {NOHALO}. Dark hall behind him.",
  "He speaks calmly, his head still." + N('one man') + LIPS + EYES)
M('B28a', "{DANIEL}, stands before {THRONE}, with {NEBUCH}, and points with one hand up to heaven. {TWO}. {PALACE}. {NOHALO}. Medium view.",
  "The young man speaks and keeps his hand pointing up; the king listens with closed lips." + N('two men') + LIPS)
M('B31a', "Painted as a dream in deep, dark light: {DSTATUE}, stands gigantic over a dark, endless plain; at its feet, tiny as an ant, one man in a white night tunic. Seen a little from below. Very wide view.",
  "The statue stands quite still; a slow gleam of light lies on the gold." + N('one man'))
P('B32a', "Painted as a dream: close view of the head of {DSTATUE}: only the golden head, the silver shoulders and the silver chest are in the picture, dark sky behind.")
P('B33a', "Painted as a dream: very close view of two gigantic feet of a statue, a patchwork of dark iron and cracked, pale brown clay, below dark iron shins; a tiny man in a white night tunic beside them. {ONE}.")
P('B34a', "Painted as a dream: a huge, rough, unhewn stone has broken loose by itself from a dark mountainside and flies down toward the plain in a trail of dust. {NOPEOPLE}. No hands, no tools. Wide view.")
P('B34b', "Painted as a dream: the huge, rough stone has struck the feet of {DSTATUE}: the iron and clay feet burst into pieces, and the whole statue begins to lean. {NOPEOPLE}. Wide view.")
P('B35a', "Painted as a dream: gold, silver, bronze, iron and clay, broken as fine as chaff, blow away in the wind in one long, glittering cloud over a summer threshing floor. {NOPEOPLE}. Wide view.")
M('B35b', "Painted as a dream: one single, immense, green mountain rises out of the plain and fills the whole land to the horizon in the first light of morning. {EMPTY}. Very wide view.",
  "The morning light lies still on the mountain; thin mist hangs in the valleys. No people.")
M('B37a', "{NEBUCH}, listens from {THRONE}, gripping the arms of his seat, unable to look away. {ONE}. {PALACE}. Medium view.",
  "He sits still and listens; only his fingers grip a little harder." + N('one man') + SHUT + EYES)
P('B38a', "{BABYLON}, in the full gold of evening, ships on the broad river, fields and herds to the horizon. {NOWRITE}. Very wide view.")
P('B39a', "Painted as a thought: three armies pass one behind the other over a wide, dark plain, tiny and far away, the first with silver-grey shields, the second with bronze shields, the third with black iron shields. {NOWRITE}, no banners. {NOGORE}. Very wide view.")
P('B40a', "Close view: an iron hammer lies on a heap of broken clay, bronze and silver pieces on dark ground. {NOPEOPLE}. {NOWRITE}.")
P('B44a', "{EMPTY}. The immense green mountain in full, clear daylight, rivers run down from it on all sides into a blooming land. {FORMLESS}. Very wide view.")
M('B45a', "{DANIEL}, has finished; he stands before the king's steps with his hands lowered, quiet and tired. {ONE}. {NOHALO}. {PALACE}. Medium view.",
  "He stands still and breathes out calmly." + N('one man') + SHUT)
M('B47a', "{NEBUCH}, has come down from his throne and lies on his knees with his hands on the floor before {DANIEL}, who steps back in alarm with raised hands. {TWO}. {PALACE}. {NOHALO}. Side view, medium-wide.",
  "The kneeling king speaks; the young man stands still with raised hands." + N('two men') + LIPS)
P('B48a', "{DANIEL}, stands beside the throne in a purple mantle over his cream tunic with a golden chain round his neck; servants set down chests and folded robes before him. {NOHALO}. {PALACE}. {NOWRITE}. Medium-wide view.")
# ===== Daniel 3
M('C01a', "On {DURA}, stands {GSTATUE}, blinding in the sun; at its foot workers tiny as ants. {NOWRITE}. Very wide view.",
  "The gold gleams quietly in the sun; the tiny people stand still." + NIN)
P('C01b', "{NEBUCH}, seen from behind and below, looks up with his arms spread at {GSTATUE}. {ONE}. {DURA}. Wide view.", 'I')
M('C04a', "A herald, a bearded Babylonian man in a red fringed robe, stands on a high brick platform and calls out over a sea of {CROWDB}. {NOWRITE}. Wide view.",
  "The herald calls out with one lifted arm; the crowd stands still and listens." + NIN + LIPS)
M('C05a', "In a row on a carpet in the sun stand and sit {MUSIC}, exactly five men, and begin to play. {DURA}. {NOWRITE}. Medium view.",
  "The five musicians play, their hands moving a little on the instruments." + N('five men'))
P('C06a', "{FURN}, on the edge of the plain; red fire glows in its opening and black smoke stands over it. {NOPEOPLE}. Wide view.")
P('C06b', "The whole plain has fallen down: thousands of {CROWDB}, lie on their faces before {GSTATUE}, and in the midst of them, far off and small, exactly three men stand upright, one in dark blue, one in ochre-yellow, one in moss-green. {NOWRITE}. Very wide view from above.")
M('C08a', "Two {WISE}, bend toward the ear of {NEBUCH}, who sits on a throne under a sunshade, and whisper with sly faces. {THREE}. {DURA}. Medium view.",
  "One of the old men whispers; the king listens and frowns; nobody else moves." + N('three men') + LIPS)
M('C12a', "Close view of one of {WISE}, with narrow, malicious eyes, one long finger pointing out of the picture to the right. {ONE}. Bright, dusty sky behind.",
  "He speaks low and keeps pointing." + N('one man') + LIPS + EYES)
M('C13a', "Two {BABSOL}, lead {SHADRACH}, {MESHACH}, and {ABEDNEGO}, side by side before the throne. Exactly five men. {GRAVE}. {NOGORE}. {PALACE}. Medium-wide view.",
  "The five stand still and look ahead." + N('five men') + SHUT)
M('C14a', "{NEBUCH}, stands before {THRONE}, purple with rage but holding himself back, and points at three men, of whom we see only the turbans and shoulders from behind: dark blue, ochre-yellow, moss-green. {FOUR}. {PALACE}. Medium view.",
  "The king speaks sharply and keeps pointing; the three with their backs to us stand still." + N('four men') + LIPS)
M('C15a', "Close view of {NEBUCH}, bending forward with a cold, mocking smile. {ONE}. Red firelight on one side of his face. Dark background.",
  "He speaks low and mockingly, his head still." + N('one man') + LIPS + EYES)
P('C15b', "Through a high, square palace window opening: far off on the plain the furnace glows red under black smoke. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')
M('C16a', "{SHADRACH}, {MESHACH}, and {ABEDNEGO}, stand shoulder to shoulder, unarmed and quite calm, and look at the king outside the picture. {THREE}. {GRAVE}. {NOHALO}. {PALACE}. Medium view.",
  "The tall one in dark blue speaks calmly; the other two stand still with closed lips." + N('three men') + LIPS)
M('C17a', "Close view of {SHADRACH}, answering, clear and without hatred. {ONE}. {NOHALO}. Dark hall behind him.",
  "He speaks calmly, his head still." + N('one man') + LIPS + EYES)
M('C18a', "Close view of {ABEDNEGO}, and {MESHACH}, side by side, the thin one speaking, both unshaken. {TWO}. {NOHALO}. Dark hall behind them.",
  "The thin one in moss-green speaks one sentence; the other stands still with closed lips." + N('two men') + LIPS)
M('C19a', "{NEBUCH}, his face twisted with fury, his fist raised, screams an order. {ONE}. {PALACE}. Red light. Medium-close view.",
  "He stands with his raised fist, trembling with rage." + N('one man') + EYES)
P('C19b', "Sweating workers throw wood and black pitch into the opening of {FURN}; white-hot flames leap high out of its top. {NOGORE}. Night sky. Wide view.")
P('C20a', "Four {BABSOL}, tie thick ropes round the arms of {SHADRACH}, {MESHACH}, and {ABEDNEGO}, who do not resist. Exactly seven men. {GRAVE}. {NOGORE}. Medium view.")
P('C22a', "Seen from far off: up the earth ramp to the upper edge of {FURN}, climb small, dark figures against a wall of white-hot flame. {NOGORE}. Very wide view, night.")
P('C23a', "Looking down from the edge into the furnace: only a sea of white and golden fire, and three loosened turbans, dark blue, ochre-yellow and moss-green, whirl down into it. {NOPEOPLE}. {NOGORE}.")
M('C24a', "{NEBUCH}, has jumped up from a throne before the open furnace and leans forward, his hands on the arms of the seat, stunned; two {BABOFF}, stand beside him. {THREE}. Bright firelight on them from the left. Night. Medium view.",
  "The king leans forward and stares; the two beside him stand still." + N('three men') + LIPS)
M('C25a', "Seen through the wide, low opening of the furnace: in the midst of golden fire four men walk upright and unharmed: {SHADRACH}, {MESHACH}, {ABEDNEGO}, unbound, and with them {FOURTH}. {FOUR}. {NOGORE}. Medium-wide view.",
  "The four men stand quietly in the golden fire; the flames flicker softly round them and touch nobody." + N('four men') + SHUT)
P('C25b', "Close view of {NEBUCH}, his face lit by golden light, his mouth a little open, his pride gone, staring. {ONE}. Dark night behind him.")
M('C26a', "{NEBUCH}, stands a safe distance before the glowing opening of {FURN}, shields his face with one arm and calls into the fire. {ONE}. Night. Medium-wide view.",
  "He calls out and holds his arm before his face; the glow flickers." + N('one man') + LIPS)
M('C26b', "{SHADRACH}, {MESHACH}, and {ABEDNEGO}, step side by side out of the glowing opening of the furnace, their robes and turbans whole and clean, calm and free. {THREE}. {NOHALO}. {NOGORE}. Medium-wide view.",
  "The three stand still before the glowing opening and look ahead; the glow behind them flickers." + N('three men') + SHUT)
P('C28a', "At first light {CROWDB}, crowd round {SHADRACH}, {MESHACH}, and {ABEDNEGO}, and touch their sleeves and beards in amazement. {NOGORE}. {NOHALO}. Medium-wide view.")
M('C28b', "{NEBUCH}, stands with bowed head and one open hand lifted toward the morning sky, humbled. {ONE}. {NOHALO}. {DURA}. Medium view.",
  "He speaks quietly with his hand lifted." + N('one man') + LIPS)
P('C30a', "Morning: {SHADRACH}, {MESHACH}, and {ABEDNEGO}, seen from behind, walk side by side along a canal with date palms toward {BABYLON}; far behind on the plain the golden statue stands small and alone. {THREE}. {NOHALO}. Very wide view.")

NOTES = [
 "LITE unit. Text: Daniel 1-3, selected, every verse whole, cut from the BSB by program: 1:1-3, 6-8, 11-12, 14-15, 17, 19; 2:1-5, 10-12, 16-22, 25-28, 31-40, 44-45, 47-48; 3:1, 4-6, 8-9, 12-26, 28, 30.",
 "Left out: 1:4-5, 9-10, 13, 16, 18, 20-21; 2:6-9, 13-15, 23-24, 29-30, 41-43, 46, 49; 3:2-3, 7, 10-11, 27, 29 (repetitions, lists and details).",
 "Speakers: N narrator, NE Nebuchadnezzar, DA Daniel, WI the astrologers (also the advisers in 3:24), AR Arioch, HE the herald, FR Shadrach, Meshach and Abednego (one voice for the answer they give together).",
 "The four kingdoms of chapter 2 are not named in the pictures: only the one Daniel names, Babylon. 2:39-40 are three far, unmarked armies (I); the mountain is painted as a mountain.",
 "3:1 the golden statue: the text gives its height and width (sixty by six cubits), not its form; a slender standing man is I. 3:17 'If the God whom we serve exists' is the BSB main text and is spoken as written.",
 "3:22-23 the soldiers' death is not pictured and no man is seen in pain. 3:25 the fourth 'looks like a son of the gods' and is called an angel in 3:28: a man in a white robe in quiet light, not identified.",
 "2:47: the king's homage is spoken from verse 47 on; verse 46 is left out and pictured. Ages are I: about eighteen in chapter 1, a little over twenty later. Robes, trousers and turbans (3:21) belong to the sheets of the three friends.",
 "New sheets: REF-DANIEL-YOUNG, REF-SHADRACH, REF-MESHACH, REF-ABEDNEGO, REF-DREAM-STATUE. Nebuchadnezzar is REF-NEBUCHADNEZZAR of s06e05b.",
 "Still ids: A, B, C = chapters 1, 2, 3, then verse and letter; clips V-<still id>.",
]
STYLE = a['style'].replace("The land of Canaan in the time of the judges, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time,", "Babylon in the days of King Nebuchadnezzar, about two thousand six hundred years ago: where people are described they are Babylonians or exiled Judeans of that time,")
assert 'Nebuchadnezzar' in STYLE
finish(ID, "The Fourth Man in the Fire", "Daniel 1-3, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Daniel 1 to 3.", "The imagery is artistic interpretation."], STYLE, takes=2)
bt = {b['id']: sum(len(s['text'].split()) for s in b['segs']) for b in author._beats}; assert not set(ORDER) - set(bt), set(ORDER) - set(bt); print(sum(bt.values()), 'words; no picture:', sorted(set(bt) - set(ORDER)))
print('thin:', [(q, w, len(ORDER.get(q, []))) for q, w in bt.items() if w / max(1, len(ORDER.get(q, []))) > 30])
lp = f'episodes/{ID}/layout.json'; lay = json.load(open(lp)) if os.path.exists(lp) else {}
lay.update({"letters": {}, "beat_of": {i: q for q, o in ORDER.items() for i in o}}); lay.setdefault("again", {"bdan2_28": ["B19a"], "bdan2_44": ["B34b"], "bdan2_45": ["B31a"], "bdan3_12": ["C06b"], "bdan3_15": ["C14a"]}); lay.setdefault("cues", {"tension": ["C19a", "C23a"], "swell": ["C25a", "C26b"], "strike": None, "resolve": "C30a"})
json.dump(lay, open(lp, 'w'), indent=1)
