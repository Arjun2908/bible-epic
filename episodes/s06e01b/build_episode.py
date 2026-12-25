#!/usr/bin/env python3
"""Builds episodes/s06e01b/episode.json and layout.json (1 Kings 14-15 with 2 Chronicles 14-16, selected). Run from the repo root. PAINTINGS unit: no clips."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e01b'; a = L('s04e02a'); k = L('s05e06d')
def other(u, *keys):       # a character of a neighbouring unit, if it is already written
    try: c = L(u)['characters']
    except OSError: return None
    return next((c[x] for x in keys if x in c), None)
AH, JE = k['characters']['AHIJAH_S'], k['characters']['JEROBOAM']
C = {}
def CH(key, name, ref, voice, desc): C[key] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
C['JEROB'] = other('s06e01a', 'JEROBOAM_K', 'JEROBOAM_KING', 'JEROBOAM') or JE
C['REHOB'] = other('s06e01a', 'REHOBOAM') or {"name": "Rehoboam", "ref": "refs/REF-REHOBOAM.jpg", "voice": "am_echo", "desc": "WAITING for s06e01a"}
CH('AHIJAH_B', 'Ahijah the Shilonite in his old age, blind', 'REF-AHIJAH-SHILONITE-BLIND', AH['voice'], "Ahijah the Shilonite, a prophet of the LORD, now a tall, bony, bent man of about eighty with brown, deeply wrinkled skin, a narrow face with a high-bridged nose, blind, clouded, pale-grey eyes under bushy white brows, long, thin, straight white hair to his shoulders and a long, straight white beard, wearing an ankle-length robe of undyed cream wool with a rope belt and worn leather sandals")
CH('JWIFE', 'the wife of Jeroboam', 'REF-JEROBOAMS-WIFE', 'af_sarah', "the wife of Jeroboam, a slender, clearly mature Israelite woman of about forty with olive-brown skin, a long, fine face with fine lines round the mouth, large, tired, dark-ringed brown eyes and dark hair with first grey strands, disguised as a poor woman: an ankle-length, long-sleeved dress of coarse, patched grey-brown wool and a wide, faded dark-grey shawl over her head and shoulders")
CH('ASA', 'Asa king of Judah', 'REF-ASA', 'am_puck', "Asa, king of Judah, an upright, strong man of about thirty-five with olive-brown skin, an open, resolute face with a straight nose, clear dark brown eyes, short, wavy dark-brown hair and a neat, full dark-brown beard, a plain, narrow gold band round his head, wearing an ankle-length robe of cream linen with a dark-green border, a dark-green wool mantle and a brown leather belt")
CH('BAASHA', 'Baasha king of Israel', 'REF-BAASHA', 'am_fenrir -1', "Baasha son of Ahijah of the house of Issachar, a huge, coarse, heavy-shouldered man of about forty-five with sun-reddened skin, a low forehead, a broken nose, small, hard black eyes, a shaved head and a thick, bushy black beard, wearing a knee-length tunic of dark brown wool, a corselet of brown leather, a black fur over one shoulder and a wide belt with a bronze sword in a leather sheath")
B = {x: a['blocks'][x] for x in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL', 'SHEETBG', 'HILLS', 'NOWRITE', 'EMPTY', 'GOODLAND', 'FORMLESS']}
B.update({
 "BOY": "Abijah, a pale, thin Israelite boy of about nine with dark, sweat-damp curls in a white linen shirt",
 "TIRZAH": "a small royal city of pale stone on a green hill, low flat roofs behind a plain, square-towered wall; no arches, no domes, no spires",
 "AHOUSE": "a poor, small, old stone house with one low, plank-built doorway; no arches",
 "AROOM": "a bare, dim room with rough stone walls and a clay floor, a mat and one clay jar",
 "PROOM": "a plain, high room with walls of smooth pale stone and a ceiling of cedar beams; no carving, no pictures, no arches",
 "JERUSW": "Jerusalem, a walled city of pale stone on a narrow ridge between two deep valleys, low flat roofs; no arches, no domes, no spires, no columns",
 "TWALL": "one high, plain wall of huge, squared, pale stone blocks",
 "EGYPT": "Egyptian soldiers, clean-shaven, brown-skinned men with short, straight black hair, bareheaded, in knee-length white linen tunics with brown leather belts, with bronze spears and tall hide shields rounded at the top",
 "JUDAH": "soldiers of Judah, bearded men with olive-brown skin and dark hair, bareheaded or with a plain brown cloth band round the hair, in simple, knee-length, long-sleeved tunics of cream, brown and grey wool with cloth belts, with spears and large rectangular shields of brown hide; no helmets, no armour, no metal",
 "CUSH": "Cushite warriors, tall, strong, very dark-skinned men with close-cropped black hair, in knee-length tunics of white and ochre linen with leopard-skin sashes, with long spears and big hide shields",
 "ARAMK": "Ben-hadad, king of Aram, a stout man of about fifty with a long, curled black beard and shoulder-length curled hair held by a broad, plain gold band, bareheaded, in a long fringed robe of dark blue and red",
 "AZARIAH": "Azariah son of Oded, a wiry Israelite man of about thirty-five with a sun-burnt face, wild, short black hair and a short black beard, in a plain, knee-length tunic of light-brown wool with a rope belt",
 "HANANI": "Hanani the seer, a small, grey-bearded Israelite man of about sixty with a high, bald forehead and very clear eyes, in an ankle-length robe of undyed grey wool with a brown mantle",
 "ASAOLD": "King Asa in his old age, a heavy, white-bearded man of about seventy-five with short white hair, a plain, narrow gold band round his head, in a cream robe and a dark-green mantle",
 "GRANDM": "Maacah, the queen mother, a haughty, clearly old woman of about seventy with a sharp, powdered face and white hair under a high purple head cloth, in a purple robe with gold necklaces",
 "POLE": "a tall, thick, upright wooden pole, a plain peeled tree trunk without any carving, without a crossbeam and without branches",
 "RAMAH": "a hilltop fortress half built of big, pale stone blocks, with wooden scaffolding and stacks of cedar beams",
})
VO = {"JR": C['JEROB'].get('voice') or "am_eric", "AH": AH['voice'], "G": "bm_george -2", "AS": "am_puck", "AZ": "am_liam", "HN": "bm_lewis"}
K, R2 = '1KI', '2CH'
SP = {(K, 14, 2): 'JR', (K, 14, 3): 'JR', (K, 14, 5): 'G', **{(K, 14, v): 'AH' for v in range(6, 17)}, (K, 15, 19): 'AS', (R2, 14, 11): 'AS', (R2, 15, 2): 'AZ', (R2, 15, 7): 'AZ', (R2, 16, 7): 'HN', (R2, 16, 8): 'HN', (R2, 16, 9): 'HN'}
beats([(K, 14, 1, 14)], SP); beats([(K, 14, 17, 18), (K, 14, 21, 22), (K, 14, 25, 28), (K, 14, 31, 31), (K, 15, 8, 8), (K, 15, 11, 11), (K, 15, 13, 15), (R2, 14, 9, 12), (R2, 15, 1, 2), (R2, 15, 7, 7), (R2, 15, 12, 12), (R2, 15, 15, 15), (K, 15, 17, 22), (R2, 16, 7, 10), (K, 15, 23, 30)], SP)
ORDER = {}; CHAP = {'A': 'b1ki14_', 'B': 'b1ki15_', 'C': 'b2ch14_', 'D': 'b2ch15_', 'E': 'b2ch16_'}
def P(i, prompt, tag='T'): ORDER.setdefault(CHAP[i[0]] + i[1:3], []).append(i); S(i, prompt, '', tag)
def SHEET(key, ref, who, extra, refs=()): REF(ref, "Character reference sheet of {" + key + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. " + who + " hands are empty, the lips are closed. " + extra + " No halo. {SHEETBG}.", refs)
C['AHIJAH_S'] = AH; C['JEROBOAM'] = JE
for x in ('CALF', 'SHRINE'): B[x] = L('s06e01a')['blocks'][x]
SHEET('AHIJAH_B', 'REF-AHIJAH-SHILONITE-BLIND', 'His', 'Twenty-five years have passed since the attached sheet: he is clearly a very old man now, white-haired, deeply wrinkled, bent, with blind, milky eyes that look at nothing.', ['AHIJAH_S'])
SHEET('JWIFE', 'REF-JEROBOAMS-WIFE', 'Her', 'A worried, proud face.')
SHEET('ASA', 'REF-ASA', 'His', 'A calm, resolute face.')
SHEET('BAASHA', 'REF-BAASHA', 'His', 'The sword stays in its sheath.')

# ===== 1 Kings 14:1-18 the sick boy
P('A01a', "Night in {PROOM}: {BOY}, lies on a low bed with closed eyes, his face shining with fever; a grown maidservant lays a wet cloth on his forehead by the light of one small clay lamp. {TWO}. {GRAVE}. Medium view.")
P('A01b', "Close view of {JEROB}, watching from a dark doorway with fear in his eyes. {ONE}. {NOHALO}.", 'I')
P('A02a', "In {PROOM}, {JEROB}, bends close to {JWIFE}, and whispers to her, holding out to her the edge of the faded dark-grey shawl. {TWO}. {GRAVE}. Medium view.")
P('A02b', "Close view: a woman's two hands take a golden necklace and golden rings off and lay them on a table beside a folded, coarse grey-brown dress. {HANDS}: exactly two hands. Lamplight.", 'I')
P('A03a', "Close view of a plain table: ten flat, round loaves of bread lie side by side in two straight rows, exactly five in the back row and exactly five in the front row, a small gap between each and the next, none on top of another; on the right a small heap of little cakes on a cloth and one clay jar of golden honey. Seen a little from above. {NOPEOPLE}. {NOWRITE}. Lamplight.")
P('A04a', "{JWIFE}, a basket on her arm, walks alone and bent along a stony hill road in grey morning light and draws the shawl over her face. {ONE}. {HILLBG}. Medium-wide view.")
P('A04b', "Close view of {AHIJAH_B}, sitting before a rough stone wall, his milky eyes wide open and looking at nothing, his long, thin hands on the head of a staff. {ONE}. {NOHALO}. Soft light from the left.")
P('A05a', "{AHIJAH_B}, sits alone on a mat in {AROOM}, and has lifted his blind face; quiet, golden light without a source fills the poor room. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('A05b', "Seen from a hill: a tiny woman in a dark-grey shawl comes along the road toward {AHOUSE}, alone at the edge of a small village. {ONE}. Wide view.")
P('A06a', "Low view from inside a dark room: on the threshold of a low, open door stand a woman's two feet in worn sandals under the hem of a patched grey-brown dress, bright daylight behind them. No face is seen.")
P('A06b', "In {AROOM}: {AHIJAH_B}, seated on the right, has stretched out his open hand toward the door before she could speak; {JWIFE}, stands on the left in the doorway, frozen with shock, her basket on her arm. {TWO}. {NOHALO}. Medium view.")
P('A07a', "Painted as a memory in soft golden light: {JEROBOAM}, stands on a hill above a great, cheering crowd of {HEBREWS}, who lift their open hands to him. {NOHALO}. Wide view.")
P('A07b', "Painted as a memory in soft golden light: close view of {JEROBOAM}, with lowered eyes, who already wears a plain, narrow gold band round his forehead over his short black hair; behind him, out of focus, men lift their open hands. {NOHALO}.")
P('A08a', "Painted as a memory in soft golden light: close view of a big, new, dark-blue cloak being torn into pieces by two strong old hands. {HANDS}: exactly two hands.")
P('A08b', "Painted as a memory in soft golden light: a shepherd king, an auburn-bearded man with a plain gold band, kneels alone with his open hands lifted on a hill at sunrise, seen from the side, a small wooden lyre beside him. {ONE}. {NOHALO}. Medium-wide view.", 'I')
P('A09a', "Night at {SHRINE}, with {CALF}; before it by torchlight {HEBREWS}, lie on their faces. {NOWRITE}. {NOHALO}. No arches. Wide view.")
P('A09b', "{JEROB}, seen from behind, walks away from us toward a golden glow, and behind him on the ground lies a trampled leather scroll in the dust. {ONE}. {NOWRITE}. Seen from behind, medium-wide view.", 'I')
P('A10a', "Close view of {AHIJAH_B}, speaking hard words with a face full of pain, one long finger raised. {ONE}. {NOHALO}. Dark stone wall behind him.")
P('A10b', "{EMPTY}. A black storm rolls over {TIRZAH}, and only one last strip of light lies on the king's house. {FORMLESS}. Very wide view.", 'I')
P('A11a', "At dusk three lean, half-wild dogs trot along the foot of a dark city wall, and above them in the grey sky circle big black birds. {NOPEOPLE}. {NOGORE}. Wide view.")
P('A11b', "{EMPTY}. A bare, ploughed field under a heavy, dark sky; on a broken cart sit three black ravens. {NOGORE}. Wide view.")
P('A12a', "Close view of {JWIFE}, who has let the shawl slide from her hair; she has turned pale with grief, her natural skin quite ashen but not white, her eyes full of tears, her lips pressed together, one hand on her throat. {ONE}. {NOHALO}. Behind her only the dark doorway.")
P('A13a', "Close view of the sleeping, pale face of {BOY}, on a white pillow, peaceful, a soft, quiet light on it. {ONE}. {NOHALO}.")
P('A13b', "In the lanes of {TIRZAH}, stand {HEBREWS}, at their doors with covered heads and weep, and look up toward the king's house. {GRAVE}. {NOHALO}. Evening. Medium-wide view.")
P('A14a', "In a camp of soldiers a huge man with a shaved head and a black fur over his shoulder, seen from behind, looks from a dark hill toward the lights of {TIRZAH}. {ONE} in the foreground. Night. Wide view.", 'I')
P('A17a', "{JWIFE}, hurries with a blowing shawl up the last steep road toward the open gate of {TIRZAH}; evening. {ONE}. Seen from behind, wide view.")
P('A17b', "In {PROOM}, seen from behind her: {JWIFE}, stands with one foot on the threshold of an open door and holds on to the door post; inside, small and far away, women kneel round a low bed and cover their faces. {GRAVE}. {NOHALO}. Medium-wide view.")
P('A18a', "A very long funeral procession of {HEBREWS}, goes with bowed heads over a green hill at evening; in front four men carry a small, wholly covered bier on their shoulders. {GRAVE}. Very wide view.")
P('A18b', "{JWIFE}, kneels alone before the closed rock grave in the last light, her forehead against the stone. {ONE}. {NOHALO}. Medium view.", 'I')
# ===== 14:21-31 Rehoboam and Shishak
P('A21a', "{REHOB}, sits on a cedar chair in {PROOM}, richly dressed and bored, and looks away while two old counsellors speak to him. {THREE}. Medium view.")
P('A21b', "{EMPTY}. {JERUSW}, in clear morning light, on its highest place the tall, golden-trimmed house of the LORD, a plain rectangular building of white stone. Very wide view.")
P('A22a', "On a high, green hill under a great, dark tree stands {POLE}, beside two rough standing stones, and {HEBREWS}, bow down before it in the dusk. {NOWRITE}. {NOHALO}. Wide view.")
P('A25a', "A vast army of {EGYPT}, with many light war chariots, each with two horses, comes over the hills toward us in clouds of yellow dust. {NOWRITE}, no banners. {NOGORE}. Very wide view.")
P('A25b', "On the city wall of Jerusalem {JUDAH}, stand and stare down in silence at a sea of enemy tents and camp fires. {GRAVE}. Night. Wide view.", 'I')
P('A26a', "{EGYPT}, carry golden shields, golden bowls and chests in a long line down a broad flight of steps in front of {TWALL}. {NOGORE}. Medium-wide view.")
P('A26b', "Close view: big, round, shining shields of beaten gold are thrown on top of one another onto an ox cart, dark hands reaching for them. {NOWRITE}. {HANDS}.")
P('A27a', "In a smoky workshop {REHOB}, looks at a dull brown bronze shield that a smith in a leather apron holds up to him; more bronze shields lean along the wall. {TWO}. {NOWRITE}. Medium view.")
P('A28a', "{JUDAH}, in two rows carry round bronze shields, as the king in a rich blue robe, seen from behind, walks between them toward a high doorway in {TWALL}. {NOWRITE}. Medium-wide view.")
P('A28b', "Close view: in a dim guardroom a soldier's hand hangs a dull bronze shield back on a wooden peg beside many others; on the wall an empty row of pegs, thick with dust. {HANDS}: exactly one hand. {NOWRITE}.", 'I')
P('A31a', "An old king wholly wrapped in white linen is carried on a bier by six men into a dark opening in the rock below the wall of {JERUSW}; torches. {GRAVE}. {NOHALO}. Medium-wide view.")
# ===== 1 Kings 15:8-15 Asa
P('B08a', "{ASA}, still very young, stands in the first sun on the steps before {TWALL}, while an old priest in white sets the plain gold band on his head and the people below lift their hands. {NOHALO}. Medium-wide view.")
P('B11a', "Close view of {ASA}, looking up with an honest, resolute face in morning light. {ONE}. {NOHALO}. Behind him only sky.")
P('B13a', "In {PROOM}, {ASA}, stands upright and sad and points to the door; {GRANDM}, has risen from her high seat and stares at him in rage. {TWO}. {GRAVE}. Medium view.")
P('B13b', "In a deep valley below a city wall {ASA}, strikes with an axe at the foot of {POLE}, which already leans; men pull at it with ropes. {NOHALO}. Medium-wide view.")
P('B13c', "Night in the deep Kidron Valley: a thick, broken wooden pole burns on a high fire, and round it stand dark figures, seen from behind. {NOHALO}. Wide view.")
P('B14a', "{EMPTY}. On a far hilltop in the evening haze still stand a few rough standing stones under a dark tree, forgotten or overlooked. {NOWRITE}. Wide view.", 'I')
P('B15a', "Seen from behind and a little below, all with their backs to us, going up and away from us: a king in a dark-green mantle with a plain gold band on his dark-brown hair climbs a broad flight of steps toward a high, dark doorway in {TWALL}, and after him priests in white linen carry silver bowls, golden cups and chests on their shoulders. We see no face. {NOHALO}. {NOWRITE}. Medium-wide view.")
# ===== 2 Chronicles 14:9-12 Zerah
P('C09a', "Seen from very high above: an army without end, countless as sand, fills a wide, dry valley from edge to edge, with rows of chariots in front. {NOWRITE}, no banners. {NOGORE}. Very wide view.")
P('C09b', "Close view of the front row: five {CUSH}, stand shoulder to shoulder with grim, proud faces, dust in the sun behind them. Exactly five men. {NOGORE}.")
P('C10a', "In a valley {JUDAH}, stand in one thin, long line, very few, and opposite them the whole plain is black with the enemy. {NOGORE}. Very wide view from the side.")
P('C11a', "{ASA}, in a leather corselet, has knelt down in the dry grass in front of the line of his soldiers and cries to heaven with lifted, open hands. {NOHALO}. {NOGORE}. Medium-wide view.")
P('C11b', "Close view of {ASA}, crying out, his eyes wet, dust on his face, a wide sky behind him. {ONE}. {NOHALO}.")
P('C12a', "{EMPTY}. A mighty light breaks through dark storm clouds over a wide valley and drives a wall of dust before it. {FORMLESS}. Very wide view.", 'I')
P('C12b', "{CUSH}, in great number, seen from behind, flee over a dusty plain toward the far horizon; shields and spears lie on the ground. {NOGORE}. Wide view.")
# ===== 2 Chronicles 15 Azariah
P('D01a', "On a country road {AZARIAH}, runs toward the returning army, his arms open, a great wind in his tunic and in the grass. {ONE} in the foreground. {FORMLESS}. {NOHALO}. No bird. Medium-wide view.")
P('D02a', "{AZARIAH}, on the left, stands before {ASA}, and speaks to him with glowing earnestness, one hand pointing up; soldiers listen far behind, out of focus. {NOHALO}. Medium view.")
P('D02b', "Close view: an old Israelite shepherd kneels in the dark with a small lamp and has found a lost lamb between thorns; it looks at him. {ONE}. {NOHALO}.", 'I')
P('D07a', "Close view of {AZARIAH}, his hand laid on a broad shoulder in a dark-green mantle in the foreground, saying: be strong. {TWO}. {NOHALO}. Evening sun.")
P('D12a', "Before {TWALL}, a great crowd of {HEBREWS}, stands with their right hands laid on their hearts, and in front {ASA}, with his head bowed. {NOHALO}. Wide view.")
P('D15a', "Jubilation in the streets of Jerusalem: {HEBREWS}, men, women and children, embrace, sing and dance, and priests in white linen blow curved ram's horns on a flat roof. {NOHALO}. Wide view.")
# ===== 1 Kings 15:17-22 Baasha and Ben-hadad
P('B17a', "{BAASHA}, stands with his fists on his hips on a hill before {RAMAH}, where hundreds of workers drag stones. {NOWRITE}. Medium-wide view.")
P('B17b', "Two soldiers with crossed spears stop an old farmer with a loaded donkey at a stone barrier across a hill road. {THREE}. {GRAVE}. Medium view.", 'I')
P('B18a', "In a dim treasury {ASA}, now about fifty with grey in his beard, watches with a hard face as two servants put the last golden bowls and silver bars into sacks; the shelves behind are almost empty. {THREE}. {NOWRITE}. Medium view.")
P('B18b', "In a hall with red-painted pillars of wood {ARAMK}, bends greedily over an open chest full of silver and gold, both hands in it, while two messengers of Judah kneel before him. {THREE}. {NOWRITE}. Medium view.")
P('B19a', "{PROOM} by lamplight: {ASA}, now about fifty with grey in his beard, leans over a table with a small, rolled leather letter in his hand and speaks to a kneeling messenger. {TWO}. {NOWRITE}. Medium view.")
P('B20a', "Horsemen and chariots of Aram, long-haired, bearded men in dark-blue and brown fringed tunics, bareheaded, with spears, charge at dawn through green fields toward a small walled town beside a blue lake; far off smoke already rises. {NOGORE}. {NOWRITE}. Very wide view.")
P('B21a', "{BAASHA}, has torn a small leather letter in two and shouts an order over his shoulder; behind him workers let their ropes fall. {NOWRITE}. {RAMAH}. Medium view.")
P('B22a', "A human chain without end: hundreds of men of Judah of every age, old and young, pass big stones and cedar beams from hand to hand down the hill from {RAMAH}. {NOHALO}. Wide view.")
P('B22b', "{EMPTY}. On another hill a new, small fortress of the same pale stones stands finished in the evening sun over the green land. {NOWRITE}. Wide view.")
# ===== 2 Chronicles 16:7-10 Hanani
P('E07a', "In {PROOM}, {HANANI}, stands quite alone and fearless before {ASA}, who is now about sixty with a grey beard and sits on a cedar chair. {TWO}. {GRAVE}. {NOHALO}. Medium view.")
P('E07b', "Close view of {HANANI}, speaking calmly and sadly, without fear. {ONE}. {NOHALO}. {PROOM}.")
P('E08a', "Painted as a memory in soft golden light: a young king with dark-brown hair in a dark-green mantle kneels small on a wide field, and before him an army without end turns to flight in clouds of dust. {NOGORE}. {NOHALO}. Very wide view.")
P('E09a', "{EMPTY}. Seen from very high above, the whole land lies under a deep evening sky, hills, valleys, small villages, a far sea; quiet golden light moves over it in wide, soft bands. {FORMLESS}. Very wide view.")
P('E09b', "In that light, seen from above, a single poor old woman kneels in prayer on the flat roof of a small stone house, in the middle of a wide, dark village. {ONE}. {NOHALO}. Wide view.", 'I')
P('E10a', "{ASA}, now about sixty with a grey beard, has sprung up from his cedar chair, his face red with fury, and points at the door; two guards take {HANANI}, by the arms. {FOUR}. {NOGORE}. Medium view.")
P('E10b', "Close view of {HANANI}, sitting in a dark cell with his feet fastened between two heavy wooden beams, his clear eyes lifted to a thin ray of daylight. {ONE}. {NOHALO}. {NOGORE}.")
# ===== 1 Kings 15:23-30
P('B23a', "{ASAOLD}, sits in a chair with both feet wrapped in thick linen on a cushion and stares out of a doorway at the evening. {ONE}. {NOHALO}. {PROOM}. Medium view.")
P('B23b', "Close view: a physician's two hands wrap a clean linen bandage round a swollen old foot on a cushion, beside it small jars of ointment. Indoors, a plain, dim stone wall behind. {HANDS}: exactly two hands. {NOGORE}.", 'I')
P('B24a', "Evening over {JERUSW}: a long line of torches moves slowly to a dark opening in the rock below the city wall. {GRAVE}. Very wide view.")
P('B25a', "A soft, vain Israelite king of about twenty-five with a thin dark beard and oiled hair, a gold band on his head, in a rust-orange silk-smooth robe, sits on a cedar chair and yawns. {ONE}. {PROOM}. Medium view.")
P('B26a', "Close view of {CALF}, by torchlight; in front a man's hand with a golden ring lays incense on a small fire bowl. Exactly one hand, no face is seen. {NOWRITE}. Medium view.")
P('B27a', "Night in a camp before a besieged town: {BAASHA}, stands with four armed men in the shadow of a tent, and they look with narrowed eyes toward one large, lamplit tent in the middle of the camp. Exactly five men. {NOGORE}. Medium-wide view.")
P('B28a', "Close view: a king's plain golden circlet, a crown band as wide as a man's head, lies on trampled ground beside a tipped-over clay cup; a big, hairy hand reaches down for it. {HANDS}: exactly one hand. {NOGORE}. Torchlight.")
P('B29a', "{EMPTY}. The king's house of {TIRZAH}, stands dark and empty in the grey morning, its door hanging open, a child's wooden horse and a torn curtain on the steps. {NOGORE}. Wide view.")
P('B29b', "In a hall a long table stands deserted, with overturned, empty, dry clay cups, broken bread and fallen stools; one small clay lamp has gone out; nobody is left. No liquid, nothing red, no stains. {NOPEOPLE}. {NOGORE}. Medium-wide view.", 'I')
P('B30a', "{CALF}, dull, dusty and deserted in cold, grey morning light, dead leaves round its feet. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')

NOTES = [
 "PAINTINGS unit. Text, every verse whole, cut from the BSB by program: 1 Kings 14:1-14, 17-18, 21-22, 25-28, 31; 15:8, 11, 13-15; 2 Chronicles 14:9-12; 15:1-2, 7, 12, 15; 1 Kings 15:17-22; 2 Chronicles 16:7-10; 1 Kings 15:23-30.",
 "Left out: 14:15-16 (Israel uprooted; told in 2 Kings 17), 14:19-20, 23-24, 29-30; 15:1-7, 9-10, 12, 16, 31-34 and the rest of 2 Chronicles 13-17 (Abijah's battle, Asa's building, the oath with its penalty, Jehoshaphat).",
 "The Chronicles passages are put where they fall in the reign of Asa: the Cushites and Azariah before the war with Baasha, Hanani after the treaty with Ben-hadad. How the years of 2 Chronicles 15:19 and 16:1 fit 1 Kings 15:33 and 16:8 is an old question; no year of it is spoken here.",
 "15:2 and 15:10 call Maacah mother and grandmother; the BSB says grandmother of Asa in 15:13 and she is painted as an old woman.",
 "Speakers: N narrator, JR Jeroboam, G the LORD to Ahijah (14:5), AH Ahijah (also the LORD's message, 14:7-14), AS Asa, AZ Azariah, HN Hanani.",
 "Violence: 14:10-11 is only a storm, dogs and birds; the boy's death is a mother at a threshold and a covered bier; 15:27-29 a gold band on the ground and an empty house. The boy's age, the disguise and all looks are I.",
 "Sheets made here: REF-AHIJAH-SHILONITE-BLIND (derived from REF-AHIJAH-SHILONITE of s05e06d), REF-JEROBOAMS-WIFE, REF-ASA, REF-BAASHA. Jeroboam comes from s05e06d or s06e01a, Rehoboam from s06e01a.",
 "Still ids: A = 1 Kings 14, B = 1 Kings 15, C, D, E = 2 Chronicles 14, 15, 16, then verse and letter.",
]
STYLE = a['style'].replace("The land of Canaan in the time of the judges, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time,", "The hill country of Israel and Judah in the days of the kings, about two thousand nine hundred years ago: where people are described they are people of that time,")
assert 'days of the kings' in STYLE
finish(ID, "The Eyes of the LORD", "1 Kings 14-15; 2 Chronicles 14-16, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from 1 Kings and 2 Chronicles.", "The imagery is artistic interpretation."], STYLE, takes=2)
bt = {b['id']: sum(len(s['text'].split()) for s in b['segs']) for b in author._beats}; assert not set(ORDER) - set(bt), set(ORDER) - set(bt); print('no picture:', set(bt) - set(ORDER))
print('thin:', [(q, w, len(ORDER.get(q, []))) for q, w in bt.items() if w / max(1, len(ORDER.get(q, []))) > 26])
lp = f'episodes/{ID}/layout.json'; lay = json.load(open(lp)) if os.path.exists(lp) else {}
lay.update({"letters": {}, "beat_of": {i: q for q, o in ORDER.items() for i in o}}); lay.setdefault("cues", {"tension": ["A12a", "A17b"], "swell": ["C11a", "C12b"], "strike": None, "resolve": "B30a"})
json.dump(lay, open(lp, 'w'), indent=1)
