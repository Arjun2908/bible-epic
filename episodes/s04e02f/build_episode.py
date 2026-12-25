#!/usr/bin/env python3
"""Builds episodes/s04e02f/episode.json and layout.json (Judges 11-12, selected). Run from the repo root. LITE unit: clips from the cheaper model, so every motion counts the people."""
import sys, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e02f'; a = L('s04e02a'); g = L('s04e02e')
C = {}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('JEPHTHAH', 'Jephthah the Gileadite', 'REF-JEPHTHAH', 'am_michael -1', "Jephthah the Gileadite, a tall, powerfully built Israelite man of about forty-five with sun-browned olive skin, a broad, hard, weathered face, an old, pale scar across his left cheekbone, dark brown eyes under heavy brows, short, thick black hair with grey at the temples and a short, dense black beard with one grey streak at the chin, wearing a knee-length tunic of dark rust-brown wool, a wide, plain leather belt with a short bronze sword in a leather sheath, a rough charcoal-grey wool cloak and leather sandals")
CH('DAUGHTER', 'the daughter of Jephthah', 'REF-JEPHTHAH-DAUGHTER', 'af_sarah', "the daughter of Jephthah, a tall, grown Israelite woman of about twenty-five, clearly an adult, with olive-brown skin, strong cheekbones, a firm jaw, dark brown eyes under straight brows and long black hair in one thick braid under a cream linen head scarf, wearing an ankle-length, long-sleeved dress of madder-red wool with a broad cream-coloured woven belt and simple sandals")
CH('AKING', 'the king of the Ammonites', 'REF-KING-AMMON-JEPHTHAH', 'am_fenrir -2', "the king of the Ammonites, a heavy, thick-necked man of about fifty with sun-browned skin, a wide, fleshy face with a flat nose and small, cold black eyes, a long, square, oiled black beard and black hair to his shoulders, a plain, broad gold band round his head, wearing an ankle-length robe of dark purple-brown wool with an ochre fringe and a wide leather belt")
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL', 'SHEETBG', 'ISRM', 'HILLS', 'NOWRITE', 'EMPTY', 'GOODLAND', 'FORMLESS', 'FORD', 'PEOPLEJ']}
B.update({k: g['blocks'][k] for k in ['AMMON', 'AMCAMP', 'ELDERG', 'GILEAD', 'MIZPAHG', 'ICAMP']})
B.update({
 "HOUSEJ": "a large, low, flat-roofed farmhouse of rough grey fieldstone with one plain, dark wooden door, on a high hilltop of Gilead between old oaks; no arches, no columns",
 "YOUNGJ": "a tall, strong Israelite youth of about eighteen with short, thick black hair, a first thin black beard and heavy brows, in a knee-length tunic of dark rust-brown wool",
 "BROTHERS": "well-dressed young Israelite men between twenty and twenty-five with curly dark hair and short beards, in knee-length tunics of cream, blue-grey and dull green wool with coloured belts",
 "BAND": "rough, shabby Israelite outlaws of twenty to fifty with unkempt dark hair and beards, in patched, knee-length brown and grey tunics and worn cloaks, with knives, clubs and spears; no helmets",
 "TOB": "a dry, wild upland of black basalt rocks, yellow grass and thorn bushes under a wide sky",
 "ELDER": "the oldest of the elders of Gilead, an Israelite man of about sixty with a grave, lined face, a long grey beard and grey hair, in an ankle-length dark-green wool robe and a thick brown mantle",
 "MESS": "two Israelite messengers, bearded men of about thirty in dusty, knee-length cream tunics and short brown cloaks, each with a plain walking staff",
 "KTENT": "inside a large, dim tent of dark brown cloth, plain rugs on the ground, one bronze fire bowl",
 "FRIENDS": "grown Israelite women between twenty and thirty, clearly adults, in ankle-length, long-sleeved wool dresses of grey-blue, brown, olive-green and ochre with linen head scarves",
 "DRUM": "a plain, round hand drum of wood and pale hide, without any metal discs",
 "EPHR": "men of Ephraim: proud, bearded Israelite fighting men with olive-brown skin in knee-length tunics of bright cream wool with broad dark-blue belts and dark-blue cloaks, with bronze-headed spears and rectangular hide shields; no helmets",
 "GILM": "men of Gilead: rough, bearded Israelite fighting men with olive-brown skin in knee-length tunics of dark brown and grey wool, with bronze-headed spears and rectangular hide shields; no helmets",
 "GRAVEX": "a burial cave in a rock face, closed: leaning upright against it one huge, thick, rough, oval slab of grey stone covers its mouth completely like a lid; the rock around the slab is solid, with no dark opening, no gap and no doorway",
})
VO = {"EL": "bm_lewis -1", "BR": "am_echo -1", "EP": "am_onyx", "FU": "am_puck", "GM": "bm_daniel -1"}
J = 'JDG'
SP = {(J, 11, 2): 'BR', (J, 11, 6): 'EL', (J, 11, 7): 'JE', (J, 11, 8): 'EL', (J, 11, 9): 'JE', (J, 11, 10): 'EL', (J, 11, 12): 'JE', (J, 11, 13): 'AK', **{(J, 11, v): 'JE' for v in range(15, 28)},
      (J, 11, 30): 'JE', (J, 11, 31): 'JE', (J, 11, 35): 'JE', (J, 11, 36): 'DA', (J, 11, 37): 'DA', (J, 11, 38): 'JE', (J, 12, 1): 'EP', (J, 12, 2): 'JE', (J, 12, 3): 'JE', (J, 12, 4): 'EP', (J, 12, 5): ['FU', 'GM', 'FU'], (J, 12, 6): ['GM', 'FU']}
VO.update(JE=C['JEPHTHAH']['voice'], DA=C['DAUGHTER']['voice'], AK=C['AKING']['voice'])
beats([(J, 11, 1, 15), (J, 11, 19, 21), (J, 11, 23, 24), (J, 11, 27, 40), (J, 12, 1, 15)], SP)
E_ = " Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted."
def N(n): return f" Exactly {n} from beginning to end; nobody enters the picture."
SHUT = " Lips stay closed."; NIN = " Nobody enters the picture and nobody leaves it."
ORDER, _reuse = {}, []
def put(b, i): ORDER.setdefault(b, []).append(i)
def bid(i): return f"bjdg{11 if i[0] == 'A' else 12}_{int(i[1:3]):02d}"
def M(i, prompt, motion, tag='T'): put(bid(i), i); S(i, prompt, motion + E_, tag)
def P(i, prompt, tag='T'): put(bid(i), i); S(i, prompt, '', tag)
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); i = f"R{ch}{v:02d}{'abcdef'[n]}"; put(f"bjdg{ch}_{v:02d}", i)
    _reuse.append({"id": i, "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def SHEET(k, ref, who, extra): REF(ref, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. " + who + " hands are empty, the lips are closed. " + extra + " {SHEETBG}.")
SHEET('JEPHTHAH', 'REF-JEPHTHAH', 'His', 'The sword stays in its sheath at his belt. No halo.')
SHEET('DAUGHTER', 'REF-JEPHTHAH-DAUGHTER', 'Her', 'A calm, open, dignified face. No halo.')
SHEET('AKING', 'REF-KING-AMMON-JEPHTHAH', 'His', 'No weapon is seen.')

# ===== 11:1-3 the outcast
M('A01a', "{JEPHTHAH}, stands on a black basalt rock with one hand on the hilt of his sheathed sword and looks out over a wild land, seen a little from below. {ONE}. {NOHALO}. {TOB}, under heavy morning clouds. Medium view.",
  "He stands firm and breathes calmly; only the edge of his cloak stirs a little." + N('one man') + SHUT)
P('A01b', "In the doorway of a poor, small stone house at the edge of a village an Israelite woman of about forty in a faded violet dress and a dark shawl lays her hand on the shoulder of {YOUNGJ}; two women on the lane behind them turn their backs. Everyone is fully dressed. Exactly four people. {GRAVE}. Medium view.", 'I')
M('A02a', "Before the door of a big fieldstone house four of {BROTHERS}, stand in a closed row on the left, and the foremost points away down the road with a stretched-out arm; on the right stands {YOUNGJ}, alone, a small bundle at his feet, his fists clenched. Exactly five men. {GRAVE}. Medium view.",
  "The foremost brother speaks angrily and keeps pointing down the road; the youth on the right stands still and looks at him with closed lips." + N('five men'))
P('A02b', "The dark wooden door of a big fieldstone house is shut; {YOUNGJ}, stands before it seen from behind, one open hand laid flat on the closed wood. {ONE}. Cold evening light. Medium view.", 'I')
M('A03a', "{YOUNGJ}, seen from behind, walks away alone on a stony road toward far, bare hills, a bundle on his shoulder; grey rain clouds. {ONE}. Wide view.",
  "He walks slowly on with small steps, always seen from behind." + N('one man'))
M('A03b', "Night in {TOB}: round a fire sit seven of {BAND}, and in their middle {JEPHTHAH}, leans forward on his knees and speaks; all look at him. {NOHALO}. {NOGORE}. Medium-wide view.",
  "The man in the middle speaks quietly; the others sit still and listen; the small fire flickers." + NIN)
P('A03c', "Seen from the side: {JEPHTHAH}, strides ahead over a ridge of black rocks, and behind him in a loose line a dozen of {BAND}. {NOGORE}. Sunrise. Wide view.")
# ===== 11:4-11 the elders
R(11, 4, 's04e02e', 'A17a')
M('A04a', "{AMMON}, a great host in dense rows, march up a broad green valley of Gilead, spears upright. {NOWRITE}, no banners, no horses. {NOGORE}. Wide view from a height.",
  "The far rows march slowly on in the direction they already face." + NIN)
M('A05a', "Three of {ELDERG}, with travelling staffs ride one behind the other on grey donkeys along a stony path through {TOB}. Exactly three men and three donkeys. {GRAVE}. Side view, wide.",
  "The donkeys walk slowly on with nodding heads; the three men sit still." + N('three men and three donkeys') + SHUT)
M('A06a', "{ELDER}, on the right, stands with two other elders of Gilead behind him and holds out both open hands toward {JEPHTHAH}, who stands on the left with folded arms. {FOUR}. {GRAVE}. {TOB}. Medium view.",
  "The old man in green speaks earnestly with open hands; the man with folded arms listens without moving, his lips closed." + N('four men'))
M('A07a', "Close view of {JEPHTHAH}, his brows drawn together, old bitterness in his eyes. {ONE}. {NOHALO}. Behind him only black rocks and yellow grass, out of focus.",
  "He speaks low and bitterly, his head still." + N('one man') + LIPS + EYES)
P('A07b', "Close view of three elders of Gilead, bearded men between fifty and seventy in brown, grey and dark-green robes, who lower their eyes in shame. {THREE}. {GRAVE}. Grey sky behind them.", 'I')
M('A08a', "{ELDER}, with his right hand laid on his heart, pleads, his eyes lifted to the taller man before him, of whom we see only the shoulder in a charcoal-grey cloak from behind. {TWO}. {GRAVE}. Medium-close view.",
  "The old man speaks and keeps his hand on his heart; the shoulder in the foreground does not move." + N('two men') + LIPS)
M('A09a', "{JEPHTHAH}, leans forward with one foot on a rock and asks a hard question, one finger raised; {ELDER}, faces him. {TWO}. {GRAVE}. {TOB}. Medium view.",
  "The man with the raised finger speaks slowly; the old man listens with closed lips." + N('two men') + LIPS)
M('A10a', "Three of {ELDERG}, stand side by side, the middle one in dark green, and each lifts his open right hand toward the wide sky to swear. {THREE}. {GRAVE}. {NOHALO}. {TOB}. Medium view from a little below.",
  "They stand still with their right hands lifted; the middle one speaks." + N('three men') + LIPS)
M('A11a', "On {MIZPAHG}: {PEOPLEJ}, crowd round {JEPHTHAH}, who stands on a flat rock while {ELDER}, puts a bronze-headed spear into his hand. {NOHALO}. {GRAVE}. Medium-wide view.",
  "The two men hold the spear between them exactly as it is painted and stand still; the crowd looks on without moving." + NIN + SHUT)
P('A11b', "On {MIZPAHG}, at the edge of the cliff: {JEPHTHAH}, stands with his head uncovered and lowered and his open hands lifted before a wide morning sky full of quiet golden light; the people stand small and silent far behind him. {FORMLESS}. {NOHALO}. Wide view.")
# ===== 11:12-28 words before war
M('A12a', "{JEPHTHAH}, stands before {ICAMP}, and speaks to {MESS}, who listen with bowed heads. {THREE}. {GRAVE}. Medium view.",
  "The man in the charcoal-grey cloak speaks calmly; the two messengers listen with closed lips." + N('three men') + LIPS)
M('A12b', "{MESS}, walk side by side toward {AMCAMP}, which fills the valley before them; both are seen from behind. {TWO} in the foreground. {NOGORE}. Wide view.",
  "The two men walk slowly on with small steps, always seen from behind." + NIN)
M('A13a', "{KTENT}: {AKING}, sits broad on a low wooden seat and stretches one heavy arm out to the side as if over a great land; {MESS}, stand before him, seen from behind. {THREE}. Medium view.",
  "The seated king speaks and keeps his arm stretched out; the two messengers stand still, seen from behind." + N('three men') + LIPS)
P('A13b', "{EMPTY}. Seen from very high above: a broad, green and brown highland between two deep river gorges, one in the foreground and one far away, with the long, deep Jordan valley shining on the left side. No border lines. {NOWRITE}. Very wide view.")
M('A14a', "Close view of {JEPHTHAH}, by firelight, thinking, his fist at his chin, the dark tents of his camp behind him out of focus. {ONE}. {NOHALO}. Night.",
  "He sits still and thinks; the firelight on his face trembles very slightly." + N('one man') + SHUT + EYES, 'I')
M('A15a', "The same two messengers, {MESS}, stand once more in {KTENT}, before {AKING}; one of them speaks, his open hand held out, upright and without fear. {THREE}. {GRAVE}. Side view, medium.",
  "The messenger with the open hand speaks calmly; the king and the other messenger stay silent and still." + N('three men') + LIPS)
R(11, 19, 's03e05e', 'A21a')
R(11, 20, 's03e05e', 'A23a')
R(11, 21, 's03e05e', 'A24a')
P('A23a', "Painted as a memory in soft golden light: Israelite families, men, women and children with flocks and laden donkeys, come over the crest of a hill and see a wide, green land of villages and fields spread out before them in the morning sun; they are seen from behind. {NOHALO}. {NOWRITE}. Wide view.")
P('A24a', "Close view of a small, crude, dark stone figure of a seated god with a tall cap and hollow, blind eyes on a rough stone block, a dead fire bowl before it, in a dim room. {NOPEOPLE}. {NOWRITE}.", 'I')
P('A24b', "{EMPTY}. {GOODLAND}, on the high land of Gilead, a wide, clear morning sky full of quiet golden light above them. {FORMLESS}. Very wide view.", 'I')
M('A27a', "Close view of one messenger, a bearded Israelite of about thirty in a dusty cream tunic, who lifts his right hand toward heaven and speaks with a clear, fearless face in a dim tent. {ONE}. {NOHALO}.",
  "He speaks clearly, his hand stays lifted." + N('one man') + LIPS + EYES)
P('A27b', "{EMPTY}. Two dark hills stand opposite each other under one enormous sky; on each hill burn many small camp fires, and between the clouds one still, pale light stands over both. {FORMLESS}. {NOWRITE}. Dusk. Very wide view.", 'I')
M('A28a', "Close view of {AKING}, his head turned scornfully away, his heavy lids lowered, one hand waving the matter off. {ONE}. Dim tent behind him.",
  "He slowly lowers his hand and keeps his face turned away." + N('one man') + SHUT)
# ===== 11:29-33 Spirit, vow, victory
M('A29a', "{JEPHTHAH}, stands on a windy height, his face lifted, his cloak and the grass and the oak branches pressed to one side by a great wind, wide, clear light over the whole land. {ONE}. {FORMLESS}. {NOHALO}. No bird. Medium-wide view.",
  "The grass and the oak leaves bend in the wind; the man stands firm and still and his cloak keeps its painted shape." + N('one man') + SHUT)
P('A29b', "{JEPHTHAH}, marches at the head of a long column of {ISRM}, down a wooded ridge of {GILEAD}. {NOGORE}. Morning. Wide view.")
M('A30a', "Night before the battle: {JEPHTHAH}, kneels alone on bare rock with both arms lifted to a dark sky full of stars, far below him the camp fires of the enemy. {ONE}. {NOHALO}. Medium-wide view.",
  "He kneels still with lifted arms and speaks; every star stays exactly where it is." + N('one man') + LIPS)
P('A31a', "Painted as a thought in soft, warm light: {HOUSEJ}, seen straight from the front, its dark wooden door still closed, a swept yard before it in the evening sun. {NOPEOPLE}. No animals. Wide view.", 'I')
P('A31b', "Close view of {JEPHTHAH}, by night, his eyes shut tight and his jaw set, sweat on his forehead, having said too much. {ONE}. {NOHALO}. Dark rock behind him.", 'I')
M('A32a', "{JEPHTHAH}, with his short bronze sword pointing forward, runs down a slope at the head of a wave of {ISRM}, with lowered spears; dust and early light. No enemy is seen. {NOGORE}. Medium-wide view.",
  "The men lean forward and shout; they stay in their places as painted, only the cloaks and the grass move." + NIN)
P('A32b', "A great host of {AMMON}, seen from behind, flees in disorder over a wide plain, shields and spears thrown away on the ground. {NOGORE}. Wide view.")
M('A33a', "Seen from high above: a wide highland at evening with many small walled towns on hill after hill to the horizon, and from each one rises a thin column of dark smoke. {NOPEOPLE}. {NOGORE}. Very wide view.",
  "The thin columns of smoke rise very slowly." )
P('A33b', "Before {JEPHTHAH}, who stands upright with a grave face, kneel four of {AMMON}, bareheaded, and lay their spears and round shields on the ground. Behind them there is only open, trampled grassland and low, empty hills under a grey sky: no buildings, no columns, no ruins, no rock walls. Exactly five men. {GRAVE}. {NOGORE}. Medium view.", 'I')
# ===== 11:34-40 the daughter
M('A34a', "Evening gold: {JEPHTHAH}, comes home, tired and with a smile, up the path to {HOUSEJ}, seen from behind; the dark wooden door stands a little open. {ONE}. {NOHALO}. Wide view.",
  "He walks slowly on with small steps, seen from behind; the door does not move." + N('one man'))
M('A34b', "Out of the open door of {HOUSEJ}, dances {DAUGHTER}, first and alone, laughing with joy, {DRUM}, in her raised left hand and her right hand striking it. {ONE}. {NOHALO}. Medium-wide view.",
  "She strikes the small drum lightly and sways on the spot; the hem of her dress swings a little." + N('one woman'))
P('A34c', "Close view of {DAUGHTER}, radiant, her eyes shining with love as she sees her father, {DRUM}, held beside her cheek. {ONE}. {NOHALO}. Warm evening light.")
P('A34d', "Painted as a memory in soft golden light: {JEPHTHAH}, younger, his beard quite black, kneels in the yard of a stone house and holds out both arms to his only child, a little girl of three in a red dress, who runs to him. {TWO}. {NOHALO}. Medium view.", 'I')
M('A35a', "{JEPHTHAH}, stands stock-still in the yard in the evening light, his face white with horror, both hands gripping the torn neckline of his tunic. {ONE}. {NOHALO}. Behind him only the path and dark oaks. Medium view.",
  "He stands as if turned to stone, breathing hard, both hands stay at his torn neckline." + N('one man') + SHUT)
M('A35b', "{JEPHTHAH}, has sunk to his knees on the ground, his torn neckline open, one hand stretched out toward {DAUGHTER}, who stands before him with the hand drum sinking in her hand, no longer laughing. {TWO}. {NOHALO}. {GRAVE}. Side view, medium-wide.",
  "The kneeling man speaks brokenly with his hand stretched out; the woman stands still and looks at him with closed lips." + N('two people') + LIPS)
P('A35c', "Close view of {JEPHTHAH}, both hands pressed against his temples, tears in his eyes, unable to take back what he has said. {ONE}. {NOHALO}. Dark evening background.")
M('A36a', "Close view of {DAUGHTER}, very pale, but upright and calm, speaking to her father with great love and sorrow. {ONE}. {NOHALO}. Behind her only the dark, plain stone wall of the house.",
  "She speaks quietly and calmly, her head still; no tear runs." + N('one woman') + " Her lips barely part and no teeth show." + EYES)
P('A36b', "{DAUGHTER}, stands beside her kneeling father {JEPHTHAH}, and holds his bowed head gently against her side with one hand. {TWO}. {NOHALO}. {GRAVE}. Dusk before the stone wall of a house. Medium view.", 'I')
M('A37a', "Inside a stone room by the light of one small clay oil lamp {DAUGHTER}, sits on the floor mat opposite {JEPHTHAH}, and asks him for something, one hand lifted toward the dark mountains in the open doorway. {TWO}. {GRAVE}. {NOHALO}. Medium view.",
  "The woman speaks quietly and her hand stays lifted toward the doorway; the man looks at her with closed lips." + N('two people'))
M('A38a', "Grey morning: {JEPHTHAH}, stands alone in the doorway of {HOUSEJ}, one hand on the door post; far off on the path {DAUGHTER}, and five of {FRIENDS}, go up toward the mountains, small and seen from behind. {GRAVE}. Wide view.",
  "The man in the doorway stands still; the small women far off walk slowly on, always seen from behind." + NIN + SHUT)
M('A38b', "On a high, bare mountainside {DAUGHTER}, sits on a rock with her arms round her knees and looks into the distance; five of {FRIENDS}, sit close round her, one leans her head on her shoulder. Exactly six women. {GRAVE}. {NOHALO}. Pale evening. Medium-wide view.",
  "The six women sit still; their head scarves stir a little in the wind." + N('six women') + SHUT)
P('A38c', "Night in the mountains: seven grown Israelite women in long wool dresses and head scarves stand far apart along a dark ridge under the moon with bowed heads, small black silhouettes. {NOHALO}. Very wide view.")
M('A39a', "{DAUGHTER}, comes back alone up the path to {HOUSEJ}, seen from behind, in the last light, upright, her hands empty; in the doorway far ahead waits the small, dark figure of her father. {TWO}. {GRAVE}. Wide view.",
  "She walks slowly on with small steps, seen from behind; the man in the doorway does not move." + N('two people'))
P('A39b', "Dusk: {DRUM}, as flat and shallow as a plate, lies alone on the swept ground before the closed door of a stone house, a door of plain, upright dark planks without crossbars. {NOPEOPLE}. No fire. Low, close view.", 'I')
P('A39c', "{JEPHTHAH}, sits alone in a dark room on the floor against a bare stone wall, his head sunk into his hands. {ONE}. {NOHALO}. One cold ray of light on the floor. Medium-wide view.", 'I')
M('A40a', "Many of {FRIENDS}, walk in a long line up a green mountain path in the early light, seen from the side, some with {DRUM}, hanging silent at their side. {GRAVE}. Wide view.",
  "The women walk slowly on in the direction they already face." + NIN + SHUT)
P('A40b', "Close view of four Israelite women of different ages, from twenty to sixty, sitting together on a mountain meadow, singing a lament with closed eyes and arms round each other's shoulders. {FOUR}. {NOHALO}.")
# ===== 12:1-6 Ephraim
M('B01a', "{EPHR}, a great crowd, wade through {FORD}, toward us, spears on their shoulders, angry faces. {NOGORE}. Wide view.",
  "The men stand in the shallow water and shift their spears a little; the river stays calm and flat." + NIN)
M('B01b', "Before {HOUSEJ}: one tall captain of {EPHR}, on the left with a burning torch in his lifted hand shouts at {JEPHTHAH}, who stands on the right before the door with his arms at his sides; four Ephraimites stand behind the captain. Exactly six men. {NOGORE}. Medium-wide view.",
  "The captain speaks angrily and holds the torch still; the man before the door does not move, his lips closed." + N('six men'))
M('B02a', "Close view of {JEPHTHAH}, answering, older and harder now, more grey in his beard, a cold, tired anger in his eyes. {ONE}. {NOHALO}. Behind him only the dark wooden door.",
  "He speaks low and coldly, his head still." + N('one man') + LIPS + EYES)
P('B02b', "Painted as a memory: {JEPHTHAH}, stands on a hilltop beside a tall signal fire at night and looks out over dark, empty hills; nobody comes. {ONE}. {NOHALO}. Wide view.", 'I')
M('B03a', "{JEPHTHAH}, steps close to the tall captain of {EPHR}, and holds his own two open, empty palms up before him. They stand outdoors in grey daylight; behind them there is only the plain, rough fieldstone wall of a farmhouse and an old oak. No torches. {TWO}. {NOGORE}. {GRAVE}. Medium-close side view.",
  "The man with the open palms speaks; the captain stares back with closed lips." + N('two men') + LIPS)
P('B03b', "Close view of the tall captain of {EPHR}, his jaw set, red torchlight on his face, too proud to give way, two of his men behind him out of focus. {THREE}. {NOGORE}.", 'I')
P('B04a', "{GILM}, come from all sides out of the oak woods in the grey light and gather round {JEPHTHAH}, who stands on a rock and points toward the west. {NOGORE}. {GRAVE}. Wide view.")
P('B04b', "Two lines of shields press against each other on a wooded slope: on the left {GILM}, on the right {EPHR}; all are bearded Israelites, brothers against brothers. No blow falls. {NOGORE}. Medium-wide view.")
M('B05a', "{GILM}, exactly six of them, stand in a row with upright spears on the bank of {FORD}, and bar the way. {GRAVE}. {NOGORE}. Early mist-free morning. Medium-wide view.",
  "The six men stand still and look ahead; the river stays calm and flat." + N('six men') + SHUT)
M('B05b', "On the river bank one frightened, exhausted man in a torn bright-cream tunic with a dark-blue belt, his cloak pulled over his head, stands before two of {GILM}, who cross their spears before him. {THREE}. {NOGORE}. Medium view.",
  "The man in cream speaks pleadingly; the two guards hold their crossed spears still, their lips closed." + N('three men') + LIPS)
M('B06a', "Close view of a hard-faced Gileadite guard with a black beard in a dark-brown tunic, who leans forward and watches a mouth closely, one finger raised to his own lips. {ONE}. Reeds behind him.",
  "He speaks one word slowly and keeps his finger raised." + N('one man') + LIPS + EYES)
M('B06b', "Very close view of the sweating, fearful face of a bearded man of about thirty in a dark-blue hooded cloak, his lips just parting for one word. {ONE}. Reeds behind him out of focus.",
  "He says one short word with trembling lips; his eyes stay wide open." + N('one man') + LIPS + EYES)
P('B06c', "{EMPTY}. Evening at {FORD}: along the whole stony bank lie dropped dark-blue cloaks, shields and staffs, hundreds of them, as far as the bend of the river. {NOGORE}. Grey light. Very wide view.", 'I')
# ===== 12:7-15 four judges
M('B07a', "{JEPHTHAH}, now with white in his hair and beard, sits alone on a stone seat in the gateway of a hill town while a few people wait before him at a distance. {GRAVE}. {NOHALO}. {NOWRITE}. Medium-wide view.",
  "He sits still and looks at the people; the people stand still." + NIN + SHUT)
P('B07b', "{EMPTY}. {GRAVEX}, on a green slope of Gilead, a bronze-headed spear leaning against the slab, last evening light. Wide view.", 'I')
P('B08a', "Ibzan, a stout, dignified Israelite of about sixty with a round, friendly face, a short white beard and a long blue-grey robe, sits judging under a fig tree before a small hill village of fieldstone houses; five people stand before him. {NOHALO}. Medium-wide view.", 'I')
M('B09a', "A great wedding in the open: under garlands of green branches a very long row of brides in cream dresses with flower wreaths and bearded bridegrooms in festive coloured tunics stands side by side from one edge of the picture to the other. All are grown men and women. {NOHALO}. Wide view.",
  "The brides and bridegrooms stand side by side and look at each other; the garlands sway a little." + NIN)
P('B09b', "Seen from high above: long wedding processions of many people with lamps and green branches wind along the roads of {HILLS}, some leaving a hill village, others coming toward it. Dusk. {NOWRITE}. Very wide view.")
P('B10a', "At evening many sons and daughters of an old family, seen from behind, stand with bowed heads before {GRAVEX}. {GRAVE}. Medium-wide view.")
P('B11a', "Elon, a thin, tall Israelite of about fifty-five with a long face, black hair streaked with white and a narrow beard, in a striped brown-and-cream robe, walks with a staff through ripe barley fields and speaks with a farmer beside him. {TWO}. {NOHALO}. Medium-wide view.", 'I')
P('B12a', "{EMPTY}. {GRAVEX}, under one old, wide oak on a hill above barley fields, clear morning. Wide view.")
P('B13a', "Abdon, a cheerful, broad Israelite of about seventy with a bald head, a big white beard and a wine-red robe, stands on the flat roof of his house on a hilltop and looks proudly down on the yard. {ONE}. {NOHALO}. Medium view.", 'I')
M('B14a', "Seen from the side: a very long line of grown, bearded Israelite men and youths in tunics of many colours rides on white, grey and brown donkeys through an olive grove, from the left edge of the picture to the right edge and on out of it. Only donkeys, no horses. Wide view.",
  "The donkeys walk slowly on in the direction they already face, with nodding heads." + NIN)
P('B14b', "Low view: a close crowd of donkeys with long ears and colourful wool blankets comes toward us down a village lane, on them laughing young men; children run beside them. No horses. {VILL}. Medium view.")
P('B15a', "{EMPTY}. {GRAVEX}, high in {HILLS}, small under a huge evening sky, the last light on the ridge. Very wide view.")

NOTES = [
 "Text: selected, connected passages of Judges 11-12, every verse whole, cut from the BSB by program (pipeline/author.py): 11:1-15, 19-21, 23-24, 27-40; 12:1-15.",
 "Left out: 11:16-18 (the road round Edom and Moab, told in Numbers 20-21), 11:22 (the borders of the land, already named in 11:13) and 11:25-26 (Balak and the three hundred years). All belong to the one message of Jephthah, which goes on without a change of sense.",
 "Speakers: N narrator, JE Jephthah (also his message in the mouth of the messengers, 11:12, 15-27), EL the elders of Gilead, BR his brothers, AK the king of the Ammonites, DA his daughter, EP the men of Ephraim, GM the Gileadites at the ford, FU the fugitive.",
 "LITE unit. Still ids: A = chapter 11, B = chapter 12, then verse and letter; R = borrowed (11:4 from s04e02e, Judges 10:17; 11:19-21 from s03e05e, Numbers 21); clips V-<still id>. layout.json is written by the build script. Tags: T from the text, I inferred.",
 "New sheets: REF-JEPHTHAH, REF-JEPHTHAH-DAUGHTER, REF-KING-AMMON-JEPHTHAH (this unit only; not Nahash). The text gives no names or looks of the daughter and the king, and no ages (I). She is painted as a grown woman.",
 "11:30-40 THE VOW: whether 'he did to her as he had vowed' means that she was sacrificed or that she was given to the LORD unmarried is disputed. The words are spoken as written and the pictures decide nothing: she returns, a drum lies before a closed door, he sits alone. No altar, fire, knife or death is shown.",
 "11:1 'the son of a prostitute' is spoken; the picture is only a mother with her son whom the neighbours avoid. 11:37-39 'mourn my virginity' is spoken; the pictures are women sitting and walking in the mountains.",
 "11:24 Chemosh: Jephthah's words to the king are spoken as written; the picture is a small, blind stone figure. 11:29 the Spirit of the LORD is wind and clear light, no figure and no dove.",
 "12:4-6: brothers against brothers; no blow and no dead are shown. The killing at the ford is a bank full of dropped cloaks; the number 42,000 is spoken and not pictured. 12:9 and 12:14: thirty, forty and seventy cannot be counted in a painting, so rows and riders run on out of the picture.",
]
finish(ID, "The Vow of Jephthah", "Judges 11-12, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Judges 11 and 12.", "The imagery is artistic interpretation."], a['style'], takes=2)
p = f'episodes/{ID}/episode.json'; e = json.load(open(p)); e['reuse'] = _reuse; json.dump(e, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {x['id'] for x in author._beats}; print('no picture of its own:', sorted(have - set(ORDER))); assert not set(ORDER) - have
bt = {b['id']: sum(len(s['text'].split()) for s in b['segs']) for b in author._beats}; print('thin:', [(k, n, len(ORDER.get(k, []))) for k, n in bt.items() if n / max(1, len(ORDER.get(k, []))) > 30], 'rich:', [(k, n, len(ORDER[k])) for k, n in bt.items() if k in ORDER and n / len(ORDER[k]) < 8])
import os
lp = f'episodes/{ID}/layout.json'; lay = json.load(open(lp)) if os.path.exists(lp) else {}
lay.update({"letters": {}, "beat_of": {i: k for k, o in ORDER.items() for i in o}}); lay.setdefault("again", {"bjdg11_21": ["A13b"]}); lay.setdefault("cues", {"tension": ["A35a", "A39a"], "swell": ["A29a", "A32a"], "strike": None, "resolve": "A40b"})
json.dump(lay, open(lp, 'w'), indent=1)
