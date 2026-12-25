#!/usr/bin/env python3
"""Builds episodes/s05e02d/episode.json (1 Samuel 22-23 with excerpts of Psalms 142, 52, 63 and 54). Run from the repo root."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
L = lambda u: json.load(open(f'episodes/{u}/episode.json'))
E2a, E1e = L('s05e02a'), L('s05e01e')
P = 'episodes/s05e02d/episode.json'
old = json.load(open(P)) if os.path.exists(P) else {}
C = {k: E2a['characters'][k] for k in ['SAUL', 'JESSE', 'ELIAB', 'ABINADAB', 'SHAMMAH']}
C['JONATHAN'] = E1e['characters']['JONATHAN']
C['DAVID_M'] = L('s05e02e')['characters']['DAVID_M']
_c = L('s05e02c')['characters']; C['AHIMELECH'] = _c['AHIM']; C['DOEG'] = _c['DOEG']
C['ABIATHAR'] = {"name": "Abiathar the priest", "ref": "refs/REF-ABIATHAR.jpg", "voice": "am_liam 1", "desc": "Abiathar the priest, a slight, fine-boned Israelite man of about twenty-six with light olive-brown skin, a narrow, sensitive face with large, dark, grieving eyes under thin arched brows, short curly black hair and a short, soft black beard, wearing an ankle-length long-sleeved robe of white linen with a white linen sash, and a plain brown wool cloak over his shoulders, bareheaded, and simple leather sandals"}
C['GAD'] = {"name": "Gad the prophet", "ref": "refs/REF-GAD.jpg", "voice": "am_adam", "desc": "Gad the prophet, a gaunt, sinewy Israelite man of about fifty with dark sunburnt skin, a craggy face with a long hooked nose, deep furrows and piercing light-brown eyes under bushy black brows, a wild mane of black hair streaked with grey to his shoulders and a long, untrimmed, grey-streaked black beard, wearing an ankle-length tunic of rough dark-brown goat-hair cloth with a rope belt, and barefoot"}

B = {k: E2a['blocks'][k] for k in ['HANDS', 'EMPTY', 'SHEETBG', 'NOHALO', 'ONE', 'TWO', 'THREEP', 'OPENBG', 'NOBLOOD', 'IMAGINED', 'HILLBG', 'INDOORS', 'NOLIGHTFIG', 'LAMP', 'ISRAEL', 'GIBEAH', 'ISR', 'HILLSJ', 'SHALL', 'SHALLBG', 'SEAT', 'LYRE']}
B['PHIL'] = L('s05e02a')['blocks']['PHIL']
B['TALLS'] = E1e['blocks']['TALLS']
B.update({
 'BAND': "David's men: a rough, weather-beaten band of grown Israelite men between twenty and sixty with sunburnt olive-brown skin and dark or greying hair and beards, in worn, patched knee-length wool tunics of brown, grey, dull green and faded rust, some with cloth head bands",
 'SPEARS': "A few of them carry plain wooden spears or wooden clubs, held upright; no armour, no helmets, no shields and no flags",
 'ONLYD': "David is the only man with auburn-red hair",
 'CAVE': "the cave of Adullam: a wide, low, dark natural cave mouth in a pale limestone hillside with dry grass, thorn bushes and a few old oaks",
 'CAVEIN': "inside a large natural limestone cave with rough, uneven pale-brown rock walls and a floor of earth and stones; no masonry, no steps, no columns",
 'CAVEBG': "Behind there is only rough, dark cave rock, out of focus: no buildings, no animals, no jars",
 'ROCKBG': "Behind there are only bare pale rocks and open sky, out of focus: no tents, no walls, no buildings, no animals",
 'MOTHER': "David's mother, a small, bent old Israelite woman of about seventy with a kind, deeply wrinkled face and white hair under a cream linen head shawl, in an ankle-length long-sleeved dress of dull blue wool",
 'KMOAB': "the king of Moab, a stately, heavy-set man of about fifty with dark olive skin, a long, combed black beard and black hair bound with a plain bronze band, in an ankle-length fringed robe of dull orange and dark-brown striped wool",
 'MOABHALL': "a plain hall with walls of rough dark-grey basalt stone, wooden posts and a low beamed ceiling; bare walls with nothing on them",
 'STRONGHOLD': "a natural stronghold: a high, steep, flat-topped crag of bare tawny rock standing alone above dry ravines, with no buildings on it",
 'HERETH': "the forest of Hereth: a thick wood of old oak and terebinth trees with grey twisted trunks on rocky ground, with shafts of soft light",
 'TAMARISK': "one old tamarisk tree on the top of a bare hill: several slender, leaning, dark reddish-brown trunks from one root and a wide, loose crown of long, soft, drooping, needle-fine feathery sprays of blue-green foliage that hang like a cypress in mist; it is not an olive tree and has no broad leaves",
 'TREEBG': "Behind there are only feathery grey-green tamarisk branches and open sky, out of focus: no buildings, no tents, no animals",
 'SPEAR': "one long plain wooden spear with a bronze head, its butt resting on the ground, its head pointing straight up",
 'SMEN': "Saul's servants, men of Benjamin: bearded Israelite men with warm olive-brown skin and dark hair, in plain knee-length belted tunics of brown, grey and dull blue wool",
 'GUARDS': "the king's guards: strong bearded Israelite men with warm olive-brown skin and dark hair, in knee-length dark-grey wool tunics with plain leather corselets and leather caps, each with a sheathed short sword at his belt",
 'PRIESTS': "priests of the LORD: Israelite men of all ages with beards, all dressed alike in ankle-length long-sleeved robes of white linen, over them a plain white linen ephod, a sleeveless knee-length over-garment tied with a white linen sash, and plain wrapped white linen caps, their hands empty",
 'NOB': "Nob, a small hilltop village of low, flat-roofed houses of pale field stone among olive trees; no towers, no domes, no arches, no temple",
 'NODEAD': "No dead or wounded person and no dead animal is to be seen anywhere",
 'KEILAH': "Keilah, a small walled hill town of rough pale field stone in the Judean foothills, with low flat-roofed houses, a stout town wall and one gateway closed by two heavy wooden gates; no domes, no arches, no pointed roofs, no flags",
 'KEILAHMEN': "townspeople of Keilah, Israelite men, women and children in plain wool clothes of cream, brown, grey and dull red",
 'FLOOR': "a threshing floor: a wide, flat, round floor of bare rock on a hilltop with heaps of golden grain and piles of straw",
 'EPHOD': "a folded garment of plain white linen with long linen ties, an ephod",
 'ABED': "holding close to his chest a folded white linen garment",
 'GODLIGHT': "a soft, clear golden-white light that falls from above the picture",
 'ZIPH': "the Wilderness of Ziph: dry, rolling, stony hills of pale yellow-brown earth with scattered thorn bushes, cut by steep gullies",
 'HORESH': "Horesh, a thicket of low, dark-green oaks and thorn trees among pale boulders in dry, stony hills",
 'WOODBG': "Behind there are only the trunks and dark-green leaves of low oak trees, out of focus: no buildings, no tents, no animals",
 'ZIPHITES': "three Ziphites, lean, sharp-faced Israelite men of about forty with dark beards, in dusty sand-coloured and brown wool robes and brown head cloths",
 'MAON': "the Wilderness of Maon: a vast, bare, sun-scorched desert of tawny and white stony ridges and dry ravines without a single tree",
 'MOUNTAIN': "one long, high, sharp-backed mountain ridge of bare tawny rock",
 'ENGEDI': "the cliffs of En-gedi: sheer, high walls of tawny and rust-coloured rock with dark cave openings, above a narrow green oasis with a thin waterfall and palm trees, and far below the still, pale-blue water of the Salt Sea",
 'HOUSEIN': "inside a plain house with bare walls of rough field stone and a beamed ceiling",
})
DAY = " in clear daylight"
T = " Keep the oil-painting look and the same faces. No new people or objects appear."
ST = " Camera holds perfectly steady: no zoom, no push-in, no pull-back."
stills, clips = [], []
def S(i, v, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "verses": v, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})
def REF(i, k, extra=''):
    stills.append({"id": i, "verses": "ref", "tag": "REF", "refs": [], "prompt": "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, calm expression, plain warm-grey background. One person only, shown twice. Empty hands. %s{SHEETBG}. The skin is the same colour in both views." % (k, extra)})
LIPS = " The speaker's lips barely part: the mouth never opens wide and no teeth show."
SHUT = " All mouths stay closed."
AIR = " The air stays clear: no dust, no smoke, no mist."
SAME = " Everything else stays exactly as it is painted."
LIGHT = " The light stays exactly as it is painted: no sun disc, no rays, no beams, and no shape forms in it."
EYES = " The eyes stay natural dark brown and do not glow."
CLOAK = " The cloaks hang still and do not blow, lift or open."
SPEARM = " The spear stays upright where it is and nobody lifts or lowers a weapon."
REF('REF-ABIATHAR', 'ABIATHAR'); REF('REF-GAD', 'GAD', 'Barefoot in the full-body view. ')

# ==================== 22:1-5 Adullam, Moab, Hereth
S('U01a', '22:1', 'T', ['DAVID_M'], "Dusk in the Judean foothills: {DAVID_M}, alone, climbs a stony slope toward {CAVE}, and looks back over his shoulder. {ONE}. No buildings anywhere. Wide view.",
  "He stands on the slope, looks back over his shoulder and breathes hard, staying in the same place." + SHUT + AIR + SAME)
S('U01b', '22:1', 'T', ['DAVID_M'], "Seen from {CAVEIN}, looking out: {DAVID_M}, stands as a dark shape in the wide, low cave mouth against the pale evening sky, one hand on the rock. {ONE}. Wide view.",
  "He stands in the cave mouth, one hand on the rock, and his shoulders rise and fall with his breath." + SAME)
S('P142a', 'PSA 142:1', 'I', ['DAVID_M'], "Night, {CAVEIN}: {DAVID_M}, kneels alone on the earth floor beside {LAMP}, his face and open hands lifted, praying. {ONE}. {NOHALO}. Deep shadow all around. Medium-wide view.",
  "He kneels with lifted face and open hands and prays with a few quiet words. The small lamp flame stays small." + LIPS + SAME)
S('P142b', 'PSA 142:4', 'I', ['DAVID_M'], "Close view of {DAVID_M}, sitting against the cave wall in the weak light of a small lamp, looking to his right into empty darkness, lonely and tired. {ONE}. {NOHALO}. {CAVEBG}.",
  "He slowly turns his eyes to the dark on his right, then lowers them, and breathes." + SHUT + EYES + SAME)
S('P142c', 'PSA 142:5', 'I', ['DAVID_M'], "First light falls through the cave mouth: {DAVID_M}, sits on a stone just inside with {LYRE}, on his knee, his face lifted to the soft light, peaceful. {ONE}. {NOLIGHTFIG}. {CAVEBG}. Medium view.",
  "His fingers move slowly over the strings and he sings a few quiet words. The lyre keeps its shape." + LIPS + LIGHT)
S('U01c', '22:1', 'T', ['ELIAB', 'ABINADAB', 'SHAMMAH'], "In the yard of a stone farmhouse at Bethlehem, by night: three brothers put their heads together over urgent news. On the left {ELIAB}, in the middle {ABINADAB}, on the right {SHAMMAH}. {THREEP}: three men. Behind them there is only a low stone wall in the dark. Medium view.",
  "The man in the middle whispers a few words; the other two listen and look at each other." + LIPS + SAME)
S('U01d', '22:1', 'T', ['JESSE'], "At daybreak a family walks down a stony hillside path with bundles on their backs: in front {JESSE}, leaning on a plain stick, and at his side {MOTHER}; behind them follow about ten grown men and women of their household, {ISRAEL}, with bundles. {HILLSJ}. No animals. Medium-wide view from the side.",
  "The family walks slowly on in the direction they already face and stays in the picture." + SHUT + AIR + SAME)
S('U01e', '22:1', 'T', ['DAVID_M', 'JESSE'], "In front of {CAVE}: {DAVID_M}, on the left, embraces his old father, {JESSE}, on the right, and lays his forehead against the old man's; beside them stands {MOTHER}, with her hands folded. {THREEP}: two men and one woman. Medium view.",
  "The young man holds his father, both with closed eyes, breathing quietly; the mother looks at them." + SHUT + SAME)
S('U02a', '22:2', 'T', [], "From many sides, up stony paths in the dry foothills, ragged Israelite men come one by one and in small groups toward {CAVE}: {BAND}. No weapons, no flags, no animals. Very wide view from above in early light.",
  "The small figures walk slowly on along the paths in the direction they already face, toward the cave." + AIR + SAME)
S('U02b', '22:2', 'T', [], "Three men sit on stones by a rock wall, each with his own trouble: on the left a gaunt man with haunted eyes hugs his knees; in the middle a man turns an empty leather purse inside out in his hands; on the right a bitter, scarred man stares straight ahead with clenched jaw. All are bearded Israelites in worn wool tunics. {THREEP}: three men. {NOBLOOD}. {ROCKBG}. Medium view.",
  "The three men sit still and breathe; the man in the middle lets the empty purse hang from his hand. Nothing falls out of it." + SHUT + SAME)
S('U02c', '22:2', 'T', ['DAVID_M'], "In front of {CAVE}: {DAVID_M}, stands on a low rock on the left, with his open hand held out, and before him a crowd of men looks up at him: {BAND}. {ONLYD}. Hands empty, no weapons. Medium-wide view in warm light.",
  "He speaks a few quiet words with his open hand held out; the men listen and look up at him." + LIPS + SAME)
S('U02d', '22:2', 'T', ['DAVID_M'], "Evening at {CAVE}: several hundred men, far too many to count, sit and stand on the hillside round many small fires: {BAND}. In front, by the nearest fire, stands {DAVID_M}, and looks over them all. {ONLYD}. No tents, no buildings. Very wide view.",
  "The men sit quietly round the fires; the one standing in front turns his head slowly over the hillside. The fires stay small." + SAME)
S('U03a', '22:3', 'T', ['DAVID_M', 'JESSE'], "High on a road of the wide, bare, reddish-brown tableland of Moab: {DAVID_M}, walks in front, leading by its rope a small grey donkey on which rides {MOTHER}; beside the donkey walks {JESSE}, leaning on a plain stick. {THREEP}, and one donkey. Far below behind them lies a deep, hazy valley. No buildings. Wide side view.",
  "They walk slowly forward in the direction they already face. Exactly three people and one donkey." + SHUT + AIR + SAME)
S('U03b', '22:3', 'T', ['DAVID_M', 'JESSE'], "Scene in {MOABHALL}: on the right {KMOAB}, sits on a plain wooden chair; before him on the left stands {DAVID_M}, his open hand on his chest, asking; a step behind David wait {JESSE}, and {MOTHER}, side by side. Exactly three men and one woman. {ONLYD}. Medium-wide view.",
  "The young man speaks quietly and respectfully, his hand on his chest; the king listens, his mouth closed; the old couple wait." + LIPS + SAME)
S('U03c', '22:3', 'T', ['DAVID_M'], "Close view of {DAVID_M}, indoors, asking earnestly and humbly, his eyes on someone outside the picture on the right. {ONE}. {NOHALO}. Behind him there is only a dark-grey stone wall in shadow.",
  "He speaks a few quiet, earnest words." + LIPS + EYES + SAME)
S('U04a', '22:4', 'T', ['DAVID_M', 'JESSE'], "At the doorway of a plain house of dark-grey stone in Moab: {DAVID_M}, takes leave of his parents: he bends and holds the hands of {MOTHER}, while {JESSE}, lays a hand on his son's shoulder. {THREEP}: two men and one woman. Medium view.",
  "The son holds his mother's hands; the father's hand rests still on his shoulder. They look at one another." + SHUT + SAME)
S('U05a', '22:5', 'T', ['GAD', 'DAVID_M'], "On the bare rock of a hilltop: {GAD}, stands on the left, leaning toward David and pointing with his whole arm toward green hills far off on the right; {DAVID_M}, stands on the right and listens, his face serious. {TWO}. {ROCKBG}. Medium view.",
  "The gaunt man speaks urgently but quietly, his arm held out toward the hills; the young man listens, his mouth closed." + LIPS + SAME)
S('U05b', '22:5', 'T', ['GAD'], "Close view of {GAD}, out of doors, speaking with burning, certain eyes. {ONE}. {NOHALO}. {ROCKBG}.",
  "He speaks a few quiet, certain words and looks straight ahead." + LIPS + EYES + SAME)
S('U05c', '22:5', 'T', ['DAVID_M'], "Into {HERETH}: {DAVID_M}, walks in front with a plain wooden staff, and behind him in a long file follow {BAND}. {ONLYD}. No animals, no tents. Wide view from the side.",
  "The men walk slowly on between the trunks in the direction they already face." + SHUT + AIR + SAME)

# ==================== 22:6-10 Saul under the tamarisk
S('U06a', '22:6', 'T', ['SAUL'], "On the hill at Gibeah stands {TAMARISK}: under it on a flat rock sits {SAUL}, holding in his right hand {SPEAR}, and around him on all sides stand about fifteen of {SMEN}. {TALLS}. No houses near them: only far off in the valley, very small, a few flat stone roofs. Wide view.",
  "The king sits still and broods, his spear upright in his hand; the men around him stand and wait." + SPEARM + SHUT + SAME)
S('U06b', '22:6', 'T', ['SAUL'], "Close view of {SAUL}, sitting under tamarisk branches, his hand clenched round the shaft of his spear, his eyes dark with suspicion. {ONE}. {NOHALO}. {TREEBG}.",
  "He sits still, breathes heavily, and his eyes move slowly from left to right. The spear shaft stays upright." + SHUT + EYES + SAME)
S('U07a', '22:7', 'T', ['SAUL'], "Under {TAMARISK}: {SAUL}, has half risen from his rock, his left hand flung out toward the men who stand before him, his right hand on his upright spear; facing him, seen from behind and from the side, stand {SMEN}, with lowered heads. {TALLS}. Medium-wide view.",
  "The king speaks bitterly and moves his left hand from one man to the next; the men stand with lowered heads." + LIPS + SPEARM + SAME)
S('U07b', '22:7', 'I', [], "Fields and vineyards: green terraces of vines with dark grapes and strips of ripe golden barley on a sunny hillside in Judah. {EMPTY}. {IMAGINED}. {OPENBG}. Wide view.",
  "The barley sways very slightly. The vines and the hills stay as they are painted." + AIR + LIGHT)
S('U07c', '22:7', 'T', [], "Close view of a row of {SMEN}: five men side by side who look at the ground and avoid each other's eyes, uneasy. Exactly five men. {TREEBG}.",
  "The five men stand with lowered eyes; one swallows, one glances sideways. Exactly five men from beginning to end." + SHUT + SAME)
S('U08a', '22:8', 'T', ['SAUL'], "Close view from the side of {SAUL}, his head thrust forward, accusing, his face twisted with hurt and anger. {ONE}. {NOHALO}. {TREEBG}.",
  "He speaks through clenched jaws, low and bitter." + LIPS + EYES + SAME)
S('U08b', '22:8', 'T', ['JONATHAN', 'DAVID_M'], "A memory: in an open field at evening {JONATHAN}, on the left, and {DAVID_M}, on the right, clasp each other's forearms and look into each other's eyes like brothers. {TWO}. Painted as a memory, in soft, muted light with the edges of the picture fading into haze. {HILLBG}. Medium view.",
  "The two men hold each other's forearms still and look at each other." + SHUT + SAME)
S('U08c', '22:8', 'T', ['SAUL'], "Under {TAMARISK}: {SAUL}, stands alone in the middle, pressing one fist to his chest, his other hand on his upright spear, and round him in a wide, empty circle stand {SMEN}, silent. {TALLS}. Wide view from slightly above.",
  "The king stands with his fist on his chest and looks from man to man; nobody comes nearer." + SPEARM + SHUT + SAME)
S('U09a', '22:9', 'T', ['DOEG', 'SAUL'], "Under {TAMARISK}: {DOEG}, steps forward from among the servants on the left and speaks to {SAUL}, who sits on the right with his upright spear and turns sharply toward him. {TWO} near us; the other servants stand behind, out of focus. Medium view.",
  "The man on the left speaks quietly and points away with one hand; the king turns his eyes on him and listens, his mouth closed." + LIPS + SPEARM + SAME)
S('U09b', '22:9', 'T', ['DOEG'], "Close view of {DOEG}, speaking slyly, his eyes half closed. {ONE}. {NOHALO}. {TREEBG}.",
  "He speaks a few smooth, quiet words and watches the effect." + LIPS + EYES + SAME)
S('U09c', '22:9', 'T', ['DAVID_M', 'AHIMELECH'], "A memory: in the doorway of a plain tent of white and brown cloth stand {AHIMELECH}, on the right, and {DAVID_M}, on the left, talking, seen from a distance from behind a stone wall in the foreground, as if someone were spying on them. {TWO}. Painted as a memory, in soft, muted light with the edges of the picture fading into haze.",
  "The two far men stand and talk quietly; nobody comes out from behind the wall." + SHUT + SAME)
S('U10a', '22:10', 'T', ['AHIMELECH', 'DAVID_M'], "A memory: {AHIMELECH}, on the right, hands five round, flat, brown loaves of bread in a cloth to {DAVID_M}, on the left, who receives them with both hands. {TWO}. Painted as a memory, in soft, muted light with the edges of the picture fading into haze. Behind them only plain cloth. Medium view.",
  "Both men hold the cloth with the bread and stand still, looking at each other. The bread stays in the cloth." + SHUT + SAME)
S('U10b', '22:10', 'T', [], "A memory: two hands lift a large, broad bronze-hilted sword in a dark leather sheath, half unwrapped from a dark cloth, on a plain wooden table. {HANDS}. The blade stays in its sheath. Painted as a memory, in soft, muted light. Close view.",
  "The hands hold the sheathed sword still on the cloth and lift it very slightly. The blade never leaves the sheath.")

# ==================== 22:11-19 the priests of Nob
S('U11a', '22:11', 'T', [], "Two messengers of the king, bearded men in knee-length dark-grey wool tunics with sheathed short swords, come up a path between olive trees to {NOB}, where a priest in white linen stands waiting at the first house. Exactly three men. Wide view.",
  "The two messengers walk slowly up the path away from us; the man in white stands and waits." + SHUT + AIR + SAME)
S('U11b', '22:11', 'T', ['AHIMELECH'], "On a road between bare hills: {AHIMELECH}, walks in front, calm, and behind him in a long white procession walk the {PRIESTS}. Several dozen men, all in white. No weapons, no animals. {HILLSJ}. Wide view from the side.",
  "The white procession walks slowly on in the direction it already faces and stays in the picture." + SHUT + AIR + SAME)
S('U11c', '22:11', 'T', ['SAUL', 'AHIMELECH'], "On the hill at Gibeah under {TAMARISK}: on the right sits {SAUL}, on his rock with his upright spear; on the left stands {AHIMELECH}, and behind him, filling the hilltop, stand dozens of {PRIESTS}. {TALLS}. Wide view.",
  "The white-robed men stand quietly; the king sits and looks at them." + SPEARM + SHUT + SAME)
S('U12a', '22:12', 'T', ['SAUL', 'AHIMELECH'], "Under tamarisk branches: {SAUL}, sits on the right, leaning forward with his upright spear, and speaks harshly to {AHIMELECH}, who stands on the left and bows his head respectfully. {TWO}. {TREEBG}. Medium view.",
  "The king speaks a few cold words; the priest bows his head a little and answers quietly." + LIPS + SPEARM + SAME)
S('U12b', '22:12', 'T', ['AHIMELECH'], "Close view of {AHIMELECH}, out of doors, answering calmly, with honest, open eyes. {ONE}. {NOHALO}. {TREEBG}.",
  "He speaks a few calm words." + LIPS + EYES + SAME)
S('U13a', '22:13', 'T', ['SAUL'], "Close view of {SAUL}, leaning forward, one finger pointing at someone outside the picture on the left, his eyes burning with suspicion. {ONE}. {NOHALO}. {TREEBG}.",
  "He accuses in a low, hard voice, his pointing hand held still." + LIPS + EYES + SAME)
S('U14a', '22:14', 'T', ['AHIMELECH', 'SAUL'], "Under {TAMARISK}: {AHIMELECH}, on the left, stands upright and speaks boldly, both open hands held out, to {SAUL}, who sits on the right with his upright spear and glares at him. {TWO} near us; behind them, out of focus, white-robed priests. Medium view.",
  "The priest speaks earnestly with open hands; the king glares, his mouth closed." + LIPS + SPEARM + SAME)
S('U14b', '22:14', 'T', ['DAVID_M'], "A memory of honour: {DAVID_M}, walks at the head of a company of Israelite soldiers through a cheering village street, {ISR}, his face glad and modest. {ONLYD}. Painted as a memory, in soft, muted light with the edges of the picture fading into haze. Medium-wide view.",
  "The young man and the soldiers behind him walk slowly toward us and stay at almost the same distance. The spears stay upright." + SHUT + AIR)
S('U15a', '22:15', 'T', ['AHIMELECH'], "Close view of {AHIMELECH}, one hand laid flat on his chest, pleading for his family, his eyes full of concern. {ONE}. {NOHALO}. Behind him, out of focus, only white linen robes.",
  "He pleads quietly, his hand on his chest." + LIPS + EYES + SAME)
S('U15b', '22:15', 'I', ['AHIMELECH'], "A memory: before the closed curtain of a plain tent {AHIMELECH}, stands with bowed head and lifted hands in prayer, {GODLIGHT}. {ONE}. {NOLIGHTFIG}. Painted as a memory, in soft, muted light. Medium view.",
  "He stands with lifted hands and bowed head and breathes quietly." + SHUT + LIGHT)
S('U16a', '22:16', 'T', ['SAUL'], "From low down: {SAUL}, stands at his full height under the dark branches of the tamarisk, his arm stretched out toward someone outside the picture on the left, pronouncing death, his other hand on his upright spear. {ONE}. {NOHALO}. {TREEBG}.",
  "He stands with outstretched arm and speaks a few cold words." + LIPS + SPEARM + SAME)
S('U16b', '22:16', 'T', ['AHIMELECH'], "Close view: {AHIMELECH}, has heard his sentence: his face is pale and still, and behind him the white-robed {PRIESTS}, look at one another in dismay, out of focus.",
  "He stands still and slowly closes his eyes; behind him heads turn a little." + SHUT + SAME)
S('U17a', '22:17', 'T', ['SAUL'], "Under {TAMARISK}: {SAUL}, on the right, points with his whole arm at the priests outside the picture on the left and shouts at four of {GUARDS}, who stand before him, their swords in their sheaths. {TALLS}. Exactly five men. Medium-wide view.",
  "The king points and speaks harshly; the four guards stand stiffly and do not move." + LIPS + SPEARM + SAME)
S('U17b', '22:17', 'T', [], "Close view of {GUARDS}: four of them side by side stand with lowered eyes and arms hanging at their sides, refusing, their swords in their sheaths, their hands open and empty. Exactly four men. {TREEBG}.",
  "The four guards stand still; one slowly shakes his head. Their arms hang at their sides and their hands stay empty." + SHUT + SAME)
S('U17c', '22:17', 'T', [], "Between the guards and the priests lies empty ground: on the left a crowd of {PRIESTS}, on the right a row of {GUARDS}, who have taken a step back, hands empty. Nobody touches anyone. The hilltop at Gibeah. Wide view.",
  "The two groups stand and look at each other across the empty ground; nobody walks and nobody lifts a hand." + SHUT + SAME)
S('U18a', '22:18', 'T', ['SAUL', 'DOEG'], "Under tamarisk branches: {SAUL}, on the right, turns to {DOEG}, on the left, and points past him; Doeg's hand closes on the hilt of the sword at his belt, still in its sheath. {TWO}. {TREEBG}. Medium view.",
  "The king speaks one short command; the other man's hand rests on the hilt and he bows his head a little. The sword stays in its sheath." + LIPS + SAME)
S('U18b', '22:18', 'T', ['DOEG'], "Seen from behind, large and dark against a pale sky: {DOEG}, stands with a drawn bronze sword held low at his side; beyond him, far off and out of focus, stands a crowd of men in white linen. {NOBLOOD}. {NODEAD}. Medium view.",
  "He stands with his back to us; only his shoulders rise and fall. The sword stays low at his side. The far white figures stand still." + SAME)
S('U18c', '22:18', 'I', [], "Close view of the ground on a bare hilltop at dusk: one plain white linen cap and a white linen sash lie in the dry grass, and the long shadows of tamarisk branches fall over them. No people, no hands. {NOBLOOD}. {NODEAD}.",
  "The end of the linen sash and the dry grass stir very slightly. The cloth stays clean and white." + LIGHT)
S('U18d', '22:18', 'I', ['SAUL'], "At dusk: {SAUL}, sits alone under {TAMARISK}, bent over his upright spear, and turns his face away. The whole hilltop is empty. {ONE}. {NODEAD}. Dark red evening sky. Wide view.",
  "He sits bent and still; the feathery branches stir a little. The sky does not change." + SHUT + SAME)
S('U19a', '22:19', 'T', [], "{NOB}, at nightfall, empty and silent: doors stand open, a basket lies overturned in the street, and dark smoke stands over the roofs. {EMPTY}. {NOBLOOD}. {NODEAD}. No animals. Wide view.",
  "Almost nothing moves: the smoke stands over the roofs and drifts very slowly. No flames, no sparks. Everything else stays exactly as it is painted.")
S('U19b', '22:19', 'I', [], "Close view inside a dark, silent house of field stone: an empty wooden cradle with a small folded blanket stands by an open door, through which cold blue dusk falls. No people, no hands. {NOBLOOD}. {NODEAD}.",
  "Nothing moves but the edge of the small blanket. The cradle does not rock and nobody comes in.")

# ==================== 22:20-23 Abiathar; Psalm 52
S('U20a', '22:20', 'T', ['ABIATHAR'], "Night: {ABIATHAR}, alone, hurries down a dark, rocky hillside away from a far red glow behind the hills, {ABED}. {ONE}. {OPENBG}. {NOBLOOD}. Wide view.",
  "He stands on the slope, breathing hard, and looks back at the far glow, the white linen held close. The glow stays small." + SHUT + SAME)
S('U20b', '22:20', 'T', ['ABIATHAR'], "At first light in {HERETH}: {ABIATHAR}, exhausted and dusty, leans with one hand on a tree trunk; before him two of David's men in worn wool tunics have risen from beside a small fire and look at him. Exactly three men. Medium-wide view.",
  "The exhausted man leans on the tree and breathes hard; the two others stand and look at him." + SHUT + SAME)
S('U21a', '22:21', 'T', ['ABIATHAR', 'DAVID_M'], "Among old oak trunks: {ABIATHAR}, on the left, on his knees, tells his news with a stricken face to {DAVID_M}, on the right, who bends down and holds him by both arms. {TWO}. {WOODBG}. Medium view.",
  "The kneeling man speaks a few broken words; the other holds him by the arms and listens. The faces stay as they are painted." + LIPS + SAME)
S('U21b', '22:21', 'T', ['DAVID_M'], "Close view of {DAVID_M}, among trees, as he hears of the killing: his face drained, his eyes wide and dark. {ONE}. {NOHALO}. {WOODBG}.",
  "He stands quite still, then slowly closes his eyes and lowers his head. His face stays dry." + SHUT + EYES + SAME)
S('U22b', '22:22', 'T', ['DAVID_M', 'ABIATHAR'], "Among old oaks: {DAVID_M}, on the right, stands with one hand pressed to his own chest and confesses his guilt to {ABIATHAR}, on the left, who sits on a root and looks up at him. {TWO}. {WOODBG}. Medium view.",
  "The standing man speaks quietly, his hand on his chest; the other looks up at him, his mouth closed." + LIPS + SAME)
S('U23a', '22:23', 'T', ['DAVID_M', 'ABIATHAR'], "Close view: {DAVID_M}, on the right, lays his arm round the shoulders of {ABIATHAR}, on the left, and speaks to him firmly and kindly; both in the warm light of a small fire. {TWO}. {NOHALO}. {WOODBG}.",
  "The one on the right speaks a few quiet words, his arm resting still round the other's shoulders." + LIPS + SAME)
S('U23b', '22:23', 'T', ['ABIATHAR', 'DAVID_M'], "Evening in {HERETH}: round a small fire sit {DAVID_M}, and beside him {ABIATHAR}, wrapped in a blanket, and around them a ring of {BAND}. {ONLYD}. Medium-wide view.",
  "The men sit quietly round the fire; one hands on nothing and nobody stands up. The fire stays small." + SHUT + SAME)
S('P52a', 'PSA 52:1', 'I', ['DOEG'], "{DOEG}, stands alone at the top of a hill at dusk, his chin raised, boasting, his hand on the hilt of his sheathed sword, a dark shape against a heavy sky. {ONE}. {NOHALO}. {OPENBG}. View from low down.",
  "He stands still with raised chin and breathes. The sword stays in its sheath." + SHUT + SAME)
S('P52b', 'PSA 52:2', 'I', [], "Close view of an ancient bronze razor with a dull, curved blade lying on a dark, rough wooden table beside a small clay lamp. No people, no hands. {NOBLOOD}. The only things on the table are the razor and the lamp.",
  "The lamp flame trembles a little and stays small. The dull bronze blade does not move and does not flash.")
S('P52c', 'PSA 52:8', 'I', [], "One great, old, flourishing olive tree with a broad gnarled trunk and a full, shining silver-green crown stands in a quiet stone-walled courtyard in soft morning light. No people. {NOLIGHTFIG}. No temple, no columns. Wide view.",
  "The silver-green leaves stir gently in the morning light." + AIR + LIGHT)
S('P52d', 'PSA 52:8', 'I', ['DAVID_M'], "Under the branches of an old olive tree at sunrise: {DAVID_M}, sits against the trunk with {LYRE}, on his knee and sings quietly, his face at peace. {ONE}. {NOHALO}. {HILLBG}. Medium view.",
  "His fingers move slowly over the strings and he sings a few quiet words. The lyre keeps its shape." + LIPS + LIGHT)

# ==================== 23:1-6 Keilah
S('W01a', '23:1', 'T', [], "On {FLOOR}: {PHIL}, load sacks of grain onto donkeys, and Israelite farmers in plain wool tunics stand aside, held back by two soldiers with crossed spears. {NOBLOOD}. {NODEAD}. Below lies {KEILAH}. Wide view.",
  "The soldiers carry sacks slowly toward the donkeys; the farmers stand aside. Nobody strikes anyone and the spears stay as they are." + SHUT + AIR + SAME)
S('W01b', '23:1', 'T', ['DAVID_M'], "At the edge of a wood: a breathless young Israelite man in a dusty cream wool tunic, on the left, tells bad news, pointing back behind him, to {DAVID_M}, on the right, who listens with a frown. {TWO}. {WOODBG}. Medium view.",
  "The young man on the left speaks urgently but quietly, his arm held out behind him; the other listens, his mouth closed." + LIPS + SAME)
S('W02a', '23:2', 'T', ['DAVID_M'], "Alone in a clearing among old oaks: {DAVID_M}, kneels on both knees with lifted face and open hands, asking God, {GODLIGHT}. {ONE}. {NOLIGHTFIG}. {NOHALO}. {WOODBG}. Medium-wide view.",
  "He kneels still with open hands and speaks a few quiet words upward." + LIPS + LIGHT)
S('W03a', '23:3', 'T', ['DAVID_M'], "Among old oaks: a group of {BAND}, on the left, talk anxiously to {DAVID_M}, who stands on the right and listens; the foremost man, grey-bearded, spreads his empty hands. {ONLYD}. About eight men. {WOODBG}. Medium-wide view.",
  "The grey-bearded man speaks with spread hands; the others look worried; the one on the right listens, his mouth closed." + LIPS + SAME)
S('W03b', '23:3', 'I', [], "What the men fear: a long, dense line of {PHIL}, stands across a dry plain, spears upright. {IMAGINED}. No tents, no buildings. Wide view.",
  "The line of soldiers stands still; only the feathers of the headdresses stir a little." + AIR + SAME)
S('W04a', '23:4', 'T', ['DAVID_M'], "Night among the oaks, his men asleep on the ground far behind him: {DAVID_M}, stands with bowed head and one hand on a tree trunk, praying once more, {GODLIGHT}. {NOLIGHTFIG}. {NOHALO}. Medium-wide view.",
  "He stands with bowed head and prays quietly." + LIPS + LIGHT)
S('W04b', '23:4', 'T', ['DAVID_M'], "Close view of {DAVID_M}, looking up, sure now, his eyes bright with trust, soft golden light on his face. {ONE}. {NOHALO}. {WOODBG}.",
  "He looks up, breathes in slowly and nods once." + SHUT + EYES + LIGHT)
S('W05a', '23:5', 'T', ['DAVID_M'], "At daybreak: {DAVID_M}, strides downhill at the head of his men, a plain spear upright in his hand; behind him come {BAND}. {SPEARS}. {ONLYD}. {HILLSJ}. Wide view.",
  "The men stride slowly toward us and stay at almost the same distance. All spears stay upright." + SHUT + AIR)
S('W05b', '23:5', 'T', ['DAVID_M'], "In the foreground, seen from behind, {DAVID_M}, with a round leather shield on his left arm, runs down a dry slope away from us at the head of about ten Israelite men with bare heads of dark curly hair, in brown, grey and green wool tunics, also seen from behind, carrying wooden clubs. These Israelites wear nothing on their heads: no feathers. Far below, small, on the valley floor beside heaps of golden grain, stand the enemies: {PHIL}. {NOBLOOD}. {NODEAD}. Wide view.",
  "The men run on down the slope away from us; the far soldiers below turn. Nobody is struck and nobody falls." + AIR)
S('W05c', '23:5', 'T', [], "{PHIL}, flee away from us across a dry plain in disorder, seen from behind; dropped round shields and a few feathered headdresses lie on the ground in the foreground. {NOBLOOD}. {NODEAD}. Wide view.",
  "The far soldiers run on away from us and grow smaller; the things on the ground lie still." + AIR + SAME)
S('W05d', '23:5', 'T', [], "Driving captured livestock: {BAND}, walk beside a herd of brown cattle, sheep and goats up a dusty road toward the open gates of {KEILAH}. Wide view from the side.",
  "The men and the animals walk slowly on in the direction they already face." + SHUT + AIR + SAME)
S('W05e', '23:5', 'T', ['DAVID_M'], "Inside the open gateway of a small walled town of rough field stone: {DAVID_M}, stands in the middle, and round him press thankful {KEILAHMEN}; an old woman holds his hand in both of hers, and a father lifts his small son to see. {ONLYD}. No weapons. Medium-wide view.",
  "The old woman holds his hand; the people round him look at him gladly with closed lips. He bows his head a little." + SHUT + SAME)
S('W06a', '23:6', 'T', ['ABIATHAR'], "Close view of {ABIATHAR}, {ABED}, standing before a wall of rough field stone. {ONE}. {NOHALO}. The linen garment is plain and white, with long ties.",
  "He holds the folded linen close and looks down at it, breathing quietly." + SHUT + EYES + SAME)

# ==================== 23:7-13
S('W07a', '23:7', 'T', ['SAUL'], "Scene in {SHALL}: {SAUL}, sits forward on {SEAT}, on the right, his face lit with grim joy, one fist closed; before him on the left stands a messenger, a young bearded Israelite in a dusty brown tunic. {TWO}. {INDOORS}. Medium view.",
  "The king slowly closes his fist and speaks a few words with grim joy; the messenger stands still." + LIPS + SAME)
S('W07b', '23:7', 'I', [], "The heavy wooden gates of a small stone-walled town, seen from outside, shut tight and barred with thick bronze-bound beams, like a trap that has closed. No people. {IMAGINED}. No arches. Medium view.",
  "Nothing moves: the gates stay shut and only the light on the wood is seen." + LIGHT)
S('W08a', '23:8', 'T', ['SAUL'], "On the open ground before {GIBEAH}: {SAUL}, stands on a rock on the right with his upright spear, and before him gather hundreds of Israelite soldiers: {ISR}. {TALLS}. No flags. Wide view.",
  "The soldiers stand gathered with upright spears; the king on the rock looks over them." + SPEARM + SHUT + AIR + SAME)
S('W09a', '23:9', 'T', ['DAVID_M', 'ABIATHAR'], "Scene {HOUSEIN}, by lamplight: {DAVID_M}, on the left, turns with an urgent face and holds out his hand to {ABIATHAR}, on the right, who comes to him, {ABED}. {TWO}. {INDOORS}. Medium view.",
  "The one on the left speaks a few urgent words, his open hand held out; the priest takes one small step and holds the linen close." + LIPS + SAME)
S('W10a', '23:10', 'T', ['DAVID_M', 'ABIATHAR'], "Scene {HOUSEIN}, at night: {DAVID_M}, kneels on the left with lifted face and open hands; beside him on the right stands {ABIATHAR}, who has put a plain white linen ephod on over his robe, with bowed head, {GODLIGHT}. {TWO}. {NOLIGHTFIG}. {NOHALO}. Medium-wide view.",
  "The kneeling man prays with a few quiet words; the priest stands with bowed head." + LIPS + LIGHT)
S('W10b', '23:10', 'I', [], "What is feared: {KEILAH}, lies surrounded on all sides by the campfires and dark masses of a great army at night. {IMAGINED}. No flames on the houses. Very wide view from above.",
  "The many small campfires glimmer; nothing else moves." + SAME)
S('W11a', '23:11', 'T', ['DAVID_M'], "Close view of {DAVID_M}, praying at night, his eyes closed, his hands clasped before his mouth, a soft light on his face from above. {ONE}. {NOHALO}. Behind him there is only a dark wall of rough stone.",
  "He prays with closed eyes and barely moving lips." + LIPS + LIGHT)
S('W11b', '23:11', 'T', [], "Citizens of Keilah whisper together in a dark stone doorway and look anxiously over their shoulders: four Israelite townsmen with dark and grey beards in plain wool robes. Exactly four men. {IMAGINED}. Medium view.",
  "The four men whisper and one looks over his shoulder. Exactly four men from beginning to end." + LIPS + SAME)
S('W12a', '23:12', 'T', ['DAVID_M'], "Scene {HOUSEIN}: {DAVID_M}, has heard the answer: he sits back on his heels, his hands sunk on his knees, sobered, looking at the floor, soft light fading behind him. {ONE}. {NOLIGHTFIG}. {INDOORS}. Medium view.",
  "He sits still with lowered eyes, breathes out slowly and then lifts his head." + SHUT + LIGHT)
S('W13a', '23:13', 'T', ['DAVID_M'], "Before dawn: out of the open gates of {KEILAH}, {DAVID_M}, leads his men away in a long, silent column into the dark hills: {BAND}. {SPEARS}. {ONLYD}. Wide view.",
  "The column walks slowly and silently on in the direction it already faces." + SHUT + AIR + SAME)
S('W13b', '23:13', 'T', [], "Seen from high above: a long thin line of several hundred men winds between bare, stony hills, from one valley into the next. {HILLSJ}. No animals, no tents. Very wide view.",
  "The tiny line of men moves slowly on along the valley." + AIR + SAME)
S('W13c', '23:13', 'T', ['SAUL'], "Scene in {SHALL}: {SAUL}, sinks back on {SEAT}, and lets his spear lean against the wall, disappointed; a messenger stands with bowed head on the left. {TWO}. {INDOORS}. Medium view.",
  "The king leans back slowly, his jaw set, and stares ahead. The spear leans still against the wall." + SHUT + SAME)

# ==================== 23:14-18 Ziph; Psalm 63; Jonathan
S('W14a', '23:14', 'T', ['DAVID_M'], "In {ZIPH}: {DAVID_M}, lies flat behind a rock at the top of a ridge with two of his men and looks down into the valley. Exactly three men. {ONLYD}. {ROCKBG}. Medium-wide view.",
  "The three men lie still and watch; one slowly turns his head to the other." + SHUT + SAME)
S('W14b', '23:14', 'T', ['SAUL'], "In a deep, dry gully of {ZIPH}: {SAUL}, stands among his soldiers, {ISR}, shading his eyes with his hand and searching the empty cliffs above. {TALLS}. Wide view.",
  "The king turns his head slowly along the cliffs, his hand above his eyes; the soldiers stand and look. The spears stay upright." + SHUT + AIR + SAME)
S('P63a', 'PSA 63:1', 'I', ['DAVID_M'], "In a dry and weary land without water: {DAVID_M}, kneels on cracked, pale desert earth under a white-hot sky, his empty hands open, his cracked lips parted, his face turned up in longing. {ONE}. {NOHALO}. {OPENBG}. No plants, no animals. Medium-wide view.",
  "He kneels with open hands, looks up and speaks a few quiet words." + LIPS + AIR + LIGHT)
S('W15a', '23:15', 'T', ['DAVID_M'], "In {HORESH}: {DAVID_M}, stands half hidden behind an oak trunk and looks out anxiously; far off in the open valley a long column of soldiers moves, tiny. {ONE} near us. Medium-wide view.",
  "He stands still behind the trunk and watches; the tiny far column creeps slowly on." + SHUT + AIR + SAME)
S('W16a', '23:16', 'T', ['JONATHAN'], "Alone, {JONATHAN}, makes his way uphill between the trees of {HORESH}, pushing a branch aside with his hand, his face eager. {ONE}. Medium-wide view.",
  "He holds the branch aside, looks ahead and takes one slow step." + SHUT + SAME)
S('W16b', '23:16', 'T', ['JONATHAN', 'DAVID_M'], "Among low oaks: {JONATHAN}, on the left, and {DAVID_M}, on the right, embrace like brothers, faces on each other's shoulders. {TWO}. {WOODBG}. Medium view.",
  "The two friends stand in a firm embrace and breathe; their arms stay round each other's shoulders." + SHUT + SAME)
S('W16c', '23:16', 'T', ['JONATHAN', 'DAVID_M'], "Close view: {JONATHAN}, on the left, clasps the right hand of {DAVID_M}, on the right, in both his own and strengthens him, his face full of faith. {TWO}. {NOHALO}. {WOODBG}.",
  "The one on the left speaks quietly and holds the other's hand firmly; the hands stay clasped from start to finish." + LIPS + SAME)
S('W17a', '23:17', 'T', ['JONATHAN'], "Close view of {JONATHAN}, among trees, speaking warmly and with certainty, looking at someone outside the picture on the right. {ONE}. {NOHALO}. {WOODBG}.",
  "He speaks a few warm, quiet words." + LIPS + EYES + SAME)
S('W17b', '23:17', 'I', ['DAVID_M', 'JONATHAN'], "What is hoped for: {DAVID_M}, sits on a plain wooden throne with a simple gold circlet on his hair, calm and grave, and at his right hand stands {JONATHAN}, with a quiet, contented face, his lips closed. Both look into the distance to the right, not at us. {TWO}. {IMAGINED}. Behind them there is only golden haze.",
  "The two men look ahead calmly and breathe. The golden haze stays as it is." + SHUT + LIGHT)
S('W17c', '23:17', 'T', ['DAVID_M'], "Close view of {DAVID_M}, listening among trees, new courage coming into his tired face. {ONE}. {NOHALO}. {WOODBG}.",
  "He listens, breathes in, and slowly lifts his head." + SHUT + EYES + SAME)
S('W18a', '23:18', 'T', ['JONATHAN', 'DAVID_M'], "In a clearing among low oaks: {JONATHAN}, on the left, and {DAVID_M}, on the right, stand facing each other and swear an oath: each grips the other's right forearm firmly with his right hand, and each lifts his left hand high, open, toward the sky. {GODLIGHT}. {TWO}. {NOLIGHTFIG}. {NOHALO}. Medium-wide view.",
  "The two men stand still with clasped right hands and lifted left hands and look at each other." + SHUT + LIGHT)
S('W18b', '23:18', 'T', ['JONATHAN', 'DAVID_M'], "Evening at the edge of the wood: in the foreground on the right {DAVID_M}, stands under an oak, seen from behind, his hand lifted in farewell; far off, small on the stony path, {JONATHAN}, looks back once. {TWO}. {OPENBG}. Wide view.",
  "The far man stands and looks back; the one in front holds up his hand and lowers it slowly." + SHUT + AIR + SAME)

# ==================== 23:19-23 the Ziphites; Psalm 54
S('W19a', '23:19', 'T', ['SAUL'], "Scene in {SHALL}: before {SAUL}, who sits on {SEAT}, on the right, stand {ZIPHITES}, on the left; the foremost bends forward and speaks behind his hand. Exactly four men. {INDOORS}. Medium-wide view.",
  "The foremost man speaks quietly, bending forward; the king listens and slowly leans toward him, his mouth closed." + LIPS + SAME)
S('W19b', '23:19', 'T', [], "The hill of Hachilah: a single steep, dark, wooded hill rises out of {ZIPH}, under a hot sky, and a thin thread of campfire smoke betrays a hiding place among its trees. {EMPTY}. Very wide view.",
  "Nothing moves but the thin thread of smoke, which stays small and thin." + LIGHT)
S('W21a', '23:21', 'T', ['SAUL'], "Close view of {SAUL}, indoors, moved, one hand lifted in blessing toward someone outside the picture on the left, self-pity in his tired eyes. {ONE}. {NOHALO}. {SHALLBG}.",
  "He speaks a few warm, weary words, his hand held still." + LIPS + EYES + SAME)
S('W22a', '23:22', 'T', ['SAUL'], "Scene in {SHALL}, by lamplight: {SAUL}, stands and bends over a table on which a few pebbles and twigs are laid out like hills and paths on a sheet of plain cloth, and points to one pebble; {ZIPHITES}, stand round the table and look. {TALLS}. Exactly four men. {INDOORS}. No writing. Medium view.",
  "The king points to the pebble and speaks low; the three men look at the table." + LIPS + SAME)
S('W22b', '23:22', 'I', ['DAVID_M'], "As the king imagines him: {DAVID_M}, slips between two dark rocks at dusk, half seen, glancing back with quick, clever eyes. {ONE}. Painted as a shadowy vision with the edges of the picture fading into darkness. {OPENBG}. Medium view.",
  "He stands half hidden between the rocks and only his eyes move." + SHUT + SAME)
S('W23a', '23:23', 'T', [], "Spies: {ZIPHITES}, creep along a rocky ledge in {ZIPH}, and peer down at fresh footprints in the sand of a dry gully. {THREEP}: three men. Medium-wide view.",
  "The three men crouch still and look down at the footprints; one points at them." + SHUT + AIR + SAME)
S('P54a', 'PSA 54:1', 'I', ['DAVID_M'], "Among pale boulders at night, under a few stars: {DAVID_M}, kneels with both arms stretched upward, crying to God. {ONE}. {NOHALO}. {OPENBG}. Wide view.",
  "He kneels with lifted arms and prays quietly. Every star stays exactly where it is and no streak of light crosses the sky." + LIPS + SAME)
S('P54b', 'PSA 54:3', 'I', [], "Ruthless men seek him: a line of dark armed figures with spears stands along the crest of a stony ridge at dusk, faceless shapes against a dull red sky. No flags, no horses. Wide view from below.",
  "The dark figures stand still on the ridge; the spears stay upright." + SAME)
S('P54c', 'PSA 54:4', 'I', ['DAVID_M'], "Close view of {DAVID_M}, at daybreak among rocks, the fear gone from his face, his eyes lifted, calm trust in them. {ONE}. {NOHALO}. {ROCKBG}.",
  "He looks up, breathes out slowly and speaks a few quiet words." + LIPS + EYES + LIGHT)

# ==================== 23:24-29 Maon and the rock
S('W24b', '23:24', 'T', ['DAVID_M'], "{MAON}: very small in the vast landscape {DAVID_M}, and his men walk in a long file along a ridge: {BAND}. {ONLYD}. Very wide view under a burning sky.",
  "The tiny file of men walks slowly on along the ridge." + AIR + LIGHT)
S('W25a', '23:25', 'T', ['SAUL'], "Through a dry ravine of {MAON}: {SAUL}, strides at the head of his soldiers, {ISR}, his spear upright in his hand, his face set. {TALLS}. Wide view.",
  "The king and his soldiers stride slowly toward us and stay at almost the same distance. All spears stay upright." + SHUT + AIR)
S('W25b', '23:25', 'T', ['DAVID_M'], "{DAVID_M}, climbs down a steep, bare rock face into a shadowed desert ravine, and his men climb down after him: {BAND}. {ONLYD}. No ropes. Wide view.",
  "The men climb slowly down, hands on the rock. Nobody falls and no stones fall." + SHUT + AIR + SAME)
S('W25c', '23:25', 'T', ['DAVID_M'], "At the foot of a huge, lonely crag of tawny rock: {DAVID_M}, stands on the right with one hand on the stone and listens to a lookout, a lean man of about thirty with black hair and a short black beard in a dark-brown tunic, who stands on the left and points back along the ravine. Behind them wait three more dark-haired, bearded men in grey and green wool tunics. All hands are empty: no weapons, no tools, no jars. {ONLYD}. Exactly five men. Medium-wide view.",
  "The lookout speaks quietly and points back; the others turn their heads and look." + LIPS + SAME)
S('W26a', '23:26', 'T', [], "Seen from high above: {MOUNTAIN}, runs through the middle of the picture from the foreground to the horizon. On its left side a long column of soldiers with spears moves forward; on its right side, hidden from them by the ridge, a smaller band of men hurries the same way. {MAON}. No tents, no trees. Very wide view.",
  "Both tiny columns move slowly forward, each on its own side of the ridge; they never cross it and never meet." + AIR + SAME)
S('W26b', '23:26', 'T', ['DAVID_M'], "On one side of the mountain: {DAVID_M}, hurries along a narrow, stony slope and looks up at the ridge above him; behind him his men follow, bent and breathless: {BAND}. {ONLYD}. Medium-wide view.",
  "He stops, looks up at the ridge and breathes hard; the men behind him press close to the rock." + SHUT + AIR + SAME)
S('W26c', '23:26', 'T', ['SAUL'], "On the other side of the mountain: {SAUL}, hastens along a stony slope with his upright spear, waving his soldiers on with his left arm; behind him come {ISR}. {TALLS}. Medium-wide view.",
  "The king strides on, his left arm held out; the soldiers follow. All spears stay upright." + SHUT + AIR + SAME)
S('W26d', '23:26', 'T', ['DAVID_M'], "The ring closes: {DAVID_M}, presses his back against the rock wall in deep shadow with five of his men and looks up; on the skyline high above stand the dark shapes of soldiers with upright spears. {ONLYD}. View from low down.",
  "The men stand pressed to the rock and hold their breath; the dark shapes above stand still." + SHUT + SAME)
S('W27a', '23:27', 'T', [], "A messenger, a young bearded Israelite in a sweat-stained cream wool tunic, runs toward us up a desert ravine, one arm raised and waving. {ONE}. {OPENBG}. Wide view.",
  "He runs slowly on toward us, one arm raised, and stays fully in the picture." + SHUT + AIR)
S('W27b', '23:27', 'T', ['SAUL'], "On the mountainside: the breathless young messenger in a cream wool tunic, on the left, gasps his news to {SAUL}, on the right, who turns to him with an angry, startled face, his spear upright in his hand; two soldiers behind them stare. Exactly four men. {ROCKBG}. Medium view.",
  "The messenger speaks breathlessly and points back; the king turns his head to him, his mouth closed." + LIPS + SPEARM + SAME)
S('W27c', '23:27', 'T', [], "Raiders in the land: {PHIL}, march through ripe barley fields of Israel toward a small village of low stone houses, from which a thin column of smoke rises. {NOBLOOD}. {NODEAD}. Wide view.",
  "The soldiers march slowly on through the field in the direction they already face. The smoke stays thin and small.")
S('W28a', '23:28', 'T', ['SAUL'], "{SAUL}, turns away and leads his soldiers back down the desert ravine, looking back once over his shoulder at the mountain with a dark face: {ISR}. {TALLS}. Wide view.",
  "The king looks back over his shoulder, then turns his head away; the soldiers behind him walk on. All spears stay upright." + SHUT + AIR)
S('W28b', '23:28', 'T', ['DAVID_M'], "On the top of the rock: {DAVID_M}, stands among his men and looks down at the soldiers going away, tiny in the valley; some of the men sink to their knees with relief: {BAND}. {ONLYD}. Wide view.",
  "The men stand and kneel on the rock and look down; the far column creeps slowly away." + SHUT + AIR + SAME)
S('W28c', '23:28', 'T', [], "Sela-hammahlekoth: one huge crag of tawny rock split from top to bottom by a deep cleft, standing alone in the evening desert. {EMPTY}. {OPENBG}. No writing. Wide view.",
  "Nothing moves; the evening light lies still on the rock." + AIR + LIGHT)
S('W29a', '23:29', 'T', ['DAVID_M'], "{DAVID_M}, leads his men up a narrow path along {ENGEDI}: {BAND}. {ONLYD}. Very wide view in golden morning light.",
  "The tiny file of men climbs slowly on along the path; the thin waterfall stays thin." + AIR + LIGHT)
S('W29b', '23:29', 'T', ['DAVID_M'], "At the mouth of a dark cave high in a cliff: {DAVID_M}, sits on a rock, resting, and looks out over the still, pale-blue water of the Salt Sea far below at sunset. {ONE}. {OPENBG}. Wide view from behind and to one side.",
  "He sits quite still, breathes out and looks into the distance." + SHUT + AIR + LIGHT)

# ---- beats cut from the BSB text: narrator outside the double quotation marks, the listed speakers inside
SPK = {(22, 3): 'DA', (22, 5): 'GA', (22, 7): 'SL', (22, 8): 'SL', (22, 9): 'DO', (22, 10): 'DO', (22, 12): ['SL', 'AH'], (22, 13): 'SL', (22, 14): 'AH', (22, 15): 'AH', (22, 16): 'SL', (22, 17): 'SL', (22, 18): 'SL', (22, 22): 'DA', (22, 23): 'DA',
       (23, 1): 'MS', (23, 2): ['DA', 'G'], (23, 3): 'MN', (23, 4): 'G', (23, 7): 'SL', (23, 9): 'DA', (23, 10): 'DA', (23, 11): ['DA', 'G'], (23, 12): ['DA', 'G'], (23, 17): 'JO', (23, 19): 'ZI', (23, 20): 'ZI', (23, 21): 'SL', (23, 22): 'SL', (23, 23): 'SL', (23, 27): 'MS'}
beats, inq, nw = [], False, 0
def cut(ch, v):
    global inq, nw
    segs, n = [], 0; sp = SPK.get((ch, v), [])
    for part in re.split('([“”])', bsb.verse('1SA', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; n += 1
        elif part.strip():
            who = (sp if isinstance(sp, str) else sp[min(n, len(sp) - 1)]) if inq else 'N'
            segs.append({'sp': who, 'text': part.strip()})
    assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', bsb.verse('1SA', ch, v)).split(), (ch, v)
    nw += len(' '.join(s['text'] for s in segs).split())
    return segs
def B1(ch, v): beats.append({'id': f'b{ch}_{v:02d}', 'ref': {'book': '1SA', 'ch': ch, 'v': [v, v]}, 'segs': cut(ch, v)})
def PS(ch, v, *texts):
    global nw
    for t in texts: assert bsb.check(t, 'PSA', ch, v), t; nw += len(t.split())
    beats.append({'id': f'p{ch}_{v:02d}', 'ref': {'book': 'PSA', 'ch': ch, 'v': [v, v]}, 'segs': [{'sp': 'DA', 'text': t} for t in texts]})
s1 = cut(22, 1)[0]['text']; a, b = 'So David left Gath and took refuge in the cave of Adullam.', 'When his brothers and the rest of his father’s household heard about it, they went down to him there.'
assert s1 == a + ' ' + b
beats.append({'id': 'b22_01a', 'ref': {'book': '1SA', 'ch': 22, 'v': [1, 1]}, 'segs': [{'sp': 'N', 'text': a}]})
PS(142, 1, 'I cry aloud to the LORD; I lift my voice to the LORD for mercy.')
PS(142, 4, 'Look to my right and see; no one attends to me. There is no refuge for me; no one cares for my soul.')
PS(142, 5, 'I cry to You, O LORD: “You are my refuge, my portion in the land of the living.”')
PS(142, 7, 'The righteous will gather around me because of Your goodness to me.')
beats.append({'id': 'b22_01b', 'ref': {'book': '1SA', 'ch': 22, 'v': [1, 1]}, 'segs': [{'sp': 'N', 'text': b}]})
for v in range(2, 24): B1(22, v)
PS(52, 1, 'Why do you boast of evil, O mighty man? The loving devotion of God endures all day long.')
PS(52, 2, 'Your tongue devises destruction like a sharpened razor, O worker of deceit.')
PS(52, 8, 'But I am like an olive tree flourishing in the house of God; I trust in the loving devotion of God forever and ever.')
for v in range(1, 15): B1(23, v)
PS(63, 1, 'O God, You are my God. Earnestly I seek You; my soul thirsts for You. My body yearns for You in a dry and weary land without water.')
for v in range(15, 24): B1(23, v)
PS(54, 1, 'Save me, O God, by Your name, and vindicate me by Your might!')
PS(54, 2, 'Hear my prayer, O God; listen to the words of my mouth.')
PS(54, 3, 'For strangers rise up against me, and ruthless men seek my life— men with no regard for God.')
PS(54, 4, 'Surely God is my helper; the Lord is the sustainer of my soul.')
for v in range(24, 30): B1(23, v)
assert not inq

NOTES = [
 "Text: 1 Samuel 22:1-23 and 23:1-29 in full, no verse skipped or abridged (one beat per verse; 22:1 is split in two round the psalm). Beats are cut from the BSB text by program and the build checks that every word is spoken. Read verse by verse; no slips found.",
 "Psalms, by their titles (the unit's 'also'): Psalm 142 'when he was in the cave' (verses 1, 4, 5 and the end of 7) stands at Adullam; whether that cave is Adullam or the one of 1 Samuel 24 is not said by the title, and its last line leads into 22:1b-2. Psalm 52 (verses 1, 2, 8), 'after Doeg the Edomite went to Saul', stands after David has learned of it. Psalm 63 (verse 1), 'when he was in the Wilderness of Judah', stands at 23:14. Psalm 54 (verses 1-4), 'when the Ziphites went to Saul', stands after 23:23. 'Selah' at the end of 54:3 is not spoken. Psalms 34, 56, 57 and 59 are left to the neighbouring units.",
 "Speakers: N narrator, G God, DA David, SL Saul, JO Jonathan, AH Ahimelech, DO Doeg, GA Gad, MS messengers, MN David's men, ZI the Ziphites. David, Saul and Jonathan keep the voices of s05e02a and s05e01e.",
 "Still ids: U = chapter 22, W = chapter 23, P = psalm, then verse and letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized, REF character sheet (not used in the film, no clip).",
 "New sheets: REF-ABIATHAR (about twenty-six) and REF-GAD (about fifty); looks and ages are I. The king of Moab, David's mother, the Ziphites and the messengers are blocks only (the text gives none a name).",
 "22:6 Saul sits under the tamarisk with his spear in his hand and his servants standing round him, as written; the spear is never lowered at anyone.",
 "22:17-19 the killing of the priests and of Nob is not shown: the guards' empty hands, Doeg from behind with a drawn sword held low, then a linen cap and sash in the grass, the empty village and an empty cradle. No bodies, no blood, no count of the eighty-five.",
 "22:20 and 23:6: Abiathar carries the ephod from the start; the text mentions it only at Keilah. The ephod is a plain white linen garment (22:18 'the linen ephod'); how God answered through it is not shown. God is only soft light from above and a voice.",
 "23:5 the battle is a charge and a flight, no one struck. 23:26 the two columns on the two sides of one ridge. 23:28 the name Sela-hammahlekoth is spoken as written, its meaning (BSB footnote) is not explained.",
 "W17b (David crowned with Jonathan beside him) is Jonathan's hope as he speaks it in 23:17, painted as something imagined; the story does not turn out so for Jonathan."]
ep = {"id": "s05e02d", "title": "The Cave and the Rock", "passage": "1 Samuel 22-23", "translation": E2a['translation'], "takes": 3, "style": E2a['style'], "characters": C, "blocks": B,
      "voices": {"G": "bm_george -2", "DA": "am_puck", "SL": "bm_lewis", "JO": E1e['voices']['JO'], "AH": C['AHIMELECH'].get('voice') or "am_adam", "DO": C['DOEG'].get('voice') or "am_onyx -2", "GA": "am_adam", "MS": "am_echo", "MN": "am_eric", "ZI": "bm_fable"},
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": old.get('selects', {}), "cues": {},
      "card_title": "The Cave and the Rock", "card_notes": ["Every spoken word is Scripture: 1 Samuel 22:1–23:29, complete, with verses from Psalms 142, 52, 63 and 54.", "The imagery is artistic interpretation."], "notes": NOTES}
for s in stills:
    ks = re.findall(r'\{(\w+)\}', s['prompt']); left = [k for k in ks if k not in C and k not in B]; assert not left, (s['id'], left)
    inl = {k for k in ks if k in C}
    if s['tag'] != 'REF': assert inl == set(s['refs']), (s['id'], inl, s['refs'])
extra = 'episodes/s05e02d/retakes.json'      # clip retakes: {"old clip id": {"id": new, "prompt": ...}}
if os.path.exists(extra):
    R = json.load(open(extra))
    for c in clips:
        if c['id'] in R: c.update(R[c['id']])
json.dump(ep, open(P, 'w'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', nw, 'words', len(beats), 'beats')
