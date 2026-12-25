#!/usr/bin/env python3
"""Builds episodes/s03e02b/episode.json (Exodus 13-14). Run from the repo root. Keeps `selects` of an existing file."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
ID = 's03e02b'; path = f'episodes/{ID}/episode.json'
f = json.load(open('episodes/s03e01f/episode.json')); jo = json.load(open('episodes/s02e05c/episode.json'))
old = json.load(open(path)) if os.path.exists(path) else {}

# ---------- characters: sheets and words of s03e01a, s03e01b, s03e01c and s02e05c, unchanged
C = {k: f['characters'][k] for k in ['MOSES', 'AARON', 'PHARAOH_X']}
C['JOSEPH_110'] = jo['characters']['JOSEPH_110']
B = {k: f['blocks'][k] for k in ['HANDS', 'EMPTY', 'HALL', 'INDOORS', 'THRONE', 'OFFICIALS', 'NOWRITE', 'IMAGINED', 'HALLBG', 'NOHALO', 'ONE', 'TWO', 'THREE', 'HEBREWS', 'STAFF', 'OPENBG', 'NOBLOOD', 'FORMLESS', 'HOUSE', 'PALACEH']}
B['COFFIN'] = jo['blocks']['COFFIN']
B.update({
 "WILD": "a wide, bare, stony desert of pale sand and gravel with a few low dry shrubs and bare brown hills far off",
 "RSEA": "the Red Sea: a broad, open, deep blue-green sea with a bare shore of pale sand and stones and bare, tawny desert mountains; no boats, no harbour, no buildings",
 "HOST": "an immense multitude of Israelites on foot, men, women, children and old people in simple wool clothes of cream, brown, grey and dull red, with loaded donkeys, sheep, goats and long-horned cattle among them",
 "PILLARC": "one single tall, upright pillar of dense white cloud, straight as a column, standing by itself on the ground and reaching high into a clear sky; it is not a tornado, not a funnel and not smoke",
 "PILLARF": "one single tall, upright pillar of golden fire, straight as a column, standing by itself on the ground and reaching high into the dark night sky, lighting the land around it with warm golden light; it is not a tower, not a tree and not a volcano",
 "CAMP": "a great camp of the Israelites: many people and animals resting on open ground among small, low shelters of plain cream and brown cloth on short poles",
 "CHARIOT": "a light two-wheeled Egyptian chariot with a low open body of painted wood and two six-spoked wheels, drawn by two brown horses in plain leather harness, with two men standing in it",
 "CHARIOTS": "light two-wheeled Egyptian chariots with low open bodies of painted wood and spoked wheels, each drawn by two brown horses in plain leather harness, with two men standing in each",
 "EARMY": "Egyptian soldiers, clean-shaven men with reddish-brown skin and short black hair, in knee-length belted white linen tunics with short sleeves that cover the chest, with bronze-headed spears held upright and tall shields of brown-and-white cowhide",
 "HORSEMEN": "Egyptian horsemen with reddish-brown skin and short black hair, in white linen tunics with short sleeves, riding brown horses bareback on plain woven blankets, with leather bridles and no stirrups",
 "WALLS": "two high, sheer walls of dark blue-green sea water that stand upright by themselves on the right and on the left like cliffs of glass, with a broad, dry, flat road of pale sandy sea floor between them",
 "SEABED": "the dry floor of the sea: pale, firm, rippled sand with scattered stones and shells, with no puddles and no mud",
 "NIGHTSHORE": "Deep night on the bare shore of the sea, under a dark, clouded sky without moon or stars",
 "WILDBG": "Behind there are only bare desert ground and open sky: no tents, no walls, no buildings, no animals",
 "SEABG": "Behind there are only the dark sea and the sky: no boats, no tents, no walls, no buildings",
 "NOROME": "Nobody wears metal armour, a crested helmet or a red cloak",
 "FLATB": "flat, thin, round, unleavened loaves of bread with dark scorched spots",
 "ELDERS": "elders of Israel, old bearded men with warm olive-brown skin in long wool robes of brown, cream and grey",
 "NODEAD": "No dead and no wounded people or animals are to be seen",
})
VO = {"G": "bm_george -2", "MO": "bm_daniel -1", "PH": "am_adam -2", "IS": "am_eric", "EG": "am_michael", "JO": "am_puck -2"}
VO['JO'] = json.load(open('episodes/s02e05c/episode.json'))['voices']['O']   # Joseph's voice in Genesis 50

# ---------- beats, cut from the BSB by program: outside the double quotes the narrator, inside the speaker
SP = {}
for v in (2, 17): SP[13, v] = 'G'
for v in range(3, 17): SP[13, v] = 'MO'
SP[13, 19] = 'JO'
for v in (2, 3, 4, 15, 16, 17, 18, 26): SP[14, v] = 'G'
SP[14, 5] = 'PH'; SP[14, 11] = SP[14, 12] = 'IS'; SP[14, 13] = SP[14, 14] = 'MO'; SP[14, 25] = 'EG'
beats = []; inq = False; said = 0
for ch, n in ((13, 22), (14, 31)):
    for v in range(1, n + 1):
        t = bsb.verse('EXO', ch, v); segs = []
        for part in re.split('([“”])', t):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif part.strip(): segs.append({"sp": SP[ch, v] if inq else 'N', "text": part.strip()}); said += len(part.split())
        assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', t).split(), (ch, v)
        beats.append({"id": f"b{ch}_{v:02d}", "ref": {"book": "EXO", "ch": ch, "v": [v, v]}, "segs": segs})
assert not inq
print(len(beats), 'beats', said, 'words')

# ---------- pictures
stills, clips = [], []
ST = " Camera holds perfectly steady."; T = " Keep the oil-painting look and the same faces. No new people or objects appear."
CAPE = " The grey mantle hangs still against his body; it does not blow, lift, spread or open like a cape."
LIPS = " His lips barely part: his mouth never opens wide and no teeth show."
LIGHT = " The light stays exactly as it is painted: no sun disc, no rays, no beams, no shape in it."
CLOUD = " The pillar of cloud stays one upright column of the same size in the same place; its surface drifts very slowly. It does not spin and does not spread."
FIRE = " The pillar of fire stays one upright column of the same size in the same place; its flames move softly upward inside it. No sparks, no explosion, nothing else catches fire."
AIR = " The air stays clear: no dust, no smoke, no mist."
WALL = " The two walls of water stay standing exactly where they are; only their surface shimmers and ripples a little. No water falls, no foam, and the sand stays dry."
def S(i, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})

# ===== Exodus 13
S('L01a', 'I', ['MOSES'], "{MOSES}, stands alone on open desert ground in early morning light, {STAFF}, in his hand, his face lifted, listening. {ONE}. {FORMLESS}. {WILDBG}. Medium view.",
  "The old man stands listening and breathes slowly; his mouth stays closed." + CAPE + LIGHT)
S('L02a', 'T', [], "An Israelite father with curly dark hair and a full dark beard, in a brown wool tunic, stands and holds his newborn son, wrapped in cream cloth, before him on both open palms with bowed head; the young mother in a dull-red wool dress and linen head scarf stands beside him. Exactly two adults and one baby. {FORMLESS}. {WILDBG}. Medium view.",
  "The father stands with bowed head and holds the wrapped baby quite still; the mother looks at the child and breathes. The baby stays wrapped and the same size.")
S('L02b', 'T', [], "On open pasture ground a ewe stands over her newborn white lamb, and beside them a brown cow with her newborn calf. Exactly two grown animals and two young ones. No people. {OPENBG}. Medium view.",
  "The ewe and the cow lower their heads a little toward their young and breathe. The young ones stay where they are. Exactly four animals.")
S('L03a', 'T', ['MOSES'], "{MOSES}, stands on a low rise and speaks with one open hand lifted to a great crowd of {HEBREWS}, who stand below him with bundles on their backs and listen. He is the only man with a grey mantle. {WILD}. Wide view.",
  "The old man on the rise speaks quietly and moves his open hand a little; the crowd stands still and listens." + CAPE)
S('L03b', 'T', [], "Seen from behind and far off, {HOST}, walks away from us out of a gap in a long mud-brick wall into the open desert in the light of early morning. No soldiers, no pyramids. Wide view.",
  "The people walk slowly away from us; nobody turns round. The wall and the sky stay as they are painted." + AIR)
S('L03c', 'T', [], "Close view of an old Israelite man's hands, coming from sleeves of rough brown wool, with old pale scars around the wrists, breaking one flat, thin, round loaf of unleavened bread in two. {HANDS}. Plain desert ground behind, out of focus.",
  "The hands hold the two halves of the flat bread and move them slowly a little apart. The bread stays flat bread. Two hands only.")
S('L04a', 'T', [], "The edge of a barley field in early spring, the ears still green and just turning gold, and beyond the field a long line of people with bundles, small and far off, walks away toward the desert. No buildings. Wide view.",
  "The ears of barley sway a little; the far people walk slowly on in the direction they already face and stay small." + AIR)
S('L05a', 'T', [], "Seen from a high ridge, a broad, fertile hill country: green terraced hills, vineyards, olive trees, streams and yellow wheat fields under a mild morning sky, with one small walled town far off on a hill. {EMPTY}. {IMAGINED}. Very wide view.",
  "Almost nothing moves: the leaves of the nearest trees stir a little. The hills and the sky stay exactly as they are painted.")
S('L05b', 'T', [], "Close view of a wooden bowl of white milk and beside it a golden-brown piece of honeycomb with a little honey, on a flat stone among green grass and small spring flowers. No people. {IMAGINED}. Close view.",
  "The grass stirs very slightly. The milk stays still in the bowl and the honeycomb stays exactly as it is painted; nothing pours and nothing drips.")
S('L05c', 'T', ['MOSES'], "Close view of the face of {MOSES}, speaking earnestly and warmly to people out of the picture. Head and shoulders only. {ONE}. {WILDBG}. {NOHALO}.",
  "The old man speaks a few quiet, earnest words." + LIPS + CAPE)
S('L06a', 'T', [], "Close view of an Israelite woman's hands, coming from sleeves of dull-red wool, pressing a round of plain dough flat on a wooden board. {HANDS}. {HOUSE}, out of focus.",
  "The hands press the dough gently and flatten it a little. Two hands only. The dough stays plain dough.")
S('L06b', 'T', [], "An Israelite family of six, {HEBREWS}, sits on mats around a low table with {FLATB}, and a bowl of green herbs, by the warm light of one clay oil lamp: a father, a mother, a grandmother and three children. Exactly six people. {HOUSE}. {IMAGINED}. Medium view.",
  "The family sits together; the father moves his hand toward the bread. Exactly six people. The small flame stays small. Mouths stay closed.")
S('L07a', 'T', [], "An Israelite woman in a grey-blue wool dress and linen head scarf sweeps the floor of an empty corner with a bundle of dry twigs, while a small girl holds a clay lamp and searches behind a clay jar for crumbs. {TWO}. {HOUSE}. Medium view.",
  "The woman sweeps slowly with the bundle of twigs; the girl holds the lamp still and looks behind the jar. Exactly two people. No dust rises.")
S('L07b', 'T', [], "A stack of {FLATB}, lies on a woven cloth in lamplight. No people. A dark mud-brick wall behind. Close view.",
  "Only the lamplight on the wall wavers very slightly. The bread stays exactly as it is painted." )
S('L08a', 'T', [], "An Israelite father with a full dark beard kneels on one knee before his son, a boy of about seven, lays one hand on the boy's shoulder and tells him something earnest, in warm lamplight. {TWO}. {HOUSE}. {IMAGINED}. Medium view.",
  "The father speaks quietly; the boy looks at him and listens. The father's hand stays on the boy's shoulder. Exactly two people." + LIPS)
S('L08b', 'T', [], "Close view of the face of an Israelite boy of about seven with curly dark hair, looking up with wide, serious dark eyes in warm lamplight. Head and shoulders only. {ONE}. A dark mud-brick wall behind.",
  "The boy listens, blinks and breathes. His mouth stays closed. His eyes stay dark and natural.")
S('L09a', 'I', [], "Close view of an Israelite man's strong right hand held open before him, coming from a sleeve of cream wool, the palm crossed by old scars of hard labour, in clear morning light. One hand only, and it holds nothing. Plain desert ground behind, out of focus.",
  "The open hand slowly closes a little and opens again. It stays empty. One hand with five fingers.")
S('L09b', 'I', [], "An old Israelite man with a long white beard and a brown wool mantle stands at sunrise with closed eyes and touches his own forehead with the fingertips of one hand, his lips speaking quietly. {ONE}. He wears nothing on his head and nothing on his arm. {WILDBG}. Medium-close view.",
  "The old man keeps his fingertips on his forehead and his eyes closed and murmurs quietly." + LIPS)
S('L09c', 'I', [], "The great open palace gateway of Egypt lies empty behind them, small and far off, while in front an Israelite man and woman with a child walk toward us in morning light with bundles on their backs. Exactly three people. {NOWRITE}. No pyramids. Medium-wide view.",
  "The man, the woman and the child walk slowly forward a few steps and stay fully in the picture. Exactly three people." + AIR)
S('L10a', 'I', [], "One and the same green barley field with a low stone wall in spring: an aged Israelite man with a white beard, his grown son and his young grandson stand side by side at the wall, seen from behind, and look out over it. {THREE}. {IMAGINED}. Wide view.",
  "The barley sways a little; the three stand still and look out. They never turn round. Exactly three people.")
S('L11a', 'T', [], "Seen from behind, {HOST}, comes over a green ridge and sees before it a wide, fertile hill country with vineyards and olive trees. {IMAGINED}. No buildings. Very wide view.",
  "The people walk slowly on over the ridge, away from us. Nobody turns round. The hills and the sky stay as they are painted.")
S('L12a', 'T', [], "An Israelite shepherd in a knee-length brown wool tunic carries a small white male lamb in his arms along a path toward us through green pasture, his flock of sheep behind him. {ONE}. {OPENBG}. Medium-wide view.",
  "The shepherd walks two slow steps and stops, fully in the picture; the lamb lies still in his arms. The sheep graze.")
S('L12b', 'T', [], "Close view of a small white lamb with soft wool in the crook of a shepherd's arm in brown wool, looking at us calmly. One lamb only. {OPENBG}. Close view.",
  "The lamb blinks and moves its ears a little. It stays the same size and stays in the arm.")
S('L13a', 'T', [], "An Israelite farmer in a cream wool tunic stands between a small grey donkey foal on his left and a white lamb on his right, one hand resting on the neck of each. Exactly one man, one donkey foal and one lamb. {OPENBG}. Green pasture. Medium view.",
  "The man strokes the neck of the donkey foal slowly; the lamb stands quietly. Exactly one man and two animals.")
S('L13b', 'T', [], "An Israelite father in a grey wool tunic stands with his firstborn son, a boy of about ten, in front of him, both hands on the boy's shoulders, and looks down at him with great love; at the boy's feet stands one white lamb. {TWO}. {OPENBG}. Medium view.",
  "The father looks at his son and his hands stay on the boy's shoulders; the boy breathes and looks ahead. The lamb stands still.")
S('L14a', 'T', [], "Years later, on a hillside with vines and an olive tree, a boy of about eight in a cream wool tunic points at a tethered white lamb and looks up with a question at his father, a bearded Israelite in a brown wool robe. Exactly two people and one lamb. {IMAGINED}. Medium view.",
  "The boy looks up at his father and asks something; the father bends his head toward him. Exactly two people and one lamb.")
S('L14b', 'I', [], "Israelite slaves, lean bearded men in worn, mud-stained brown and grey wool tunics that cover the chest, tread clay and carry baskets of mud bricks under a heavy grey sky, seen as a memory: dim colours, the edges of the picture fading into darkness. No blows, no whips. {NOWRITE}. Wide view.",
  "The men carry their baskets slowly on in the direction they already face and tread the clay with heavy steps. The sky stays as it is painted.")
S('L14c', 'I', [], "A crowd of {HEBREWS}, seen as a memory, walks out of a dark mud-brick gateway into clear light, their faces lifted and amazed. The light comes from the open sky. {FORMLESS}. {NOWRITE}. Medium-wide view.",
  "The people walk slowly forward out of the gateway." + LIGHT)
S('L15a', 'T', ['PHARAOH_X'], "{PHARAOH_X}, sits on {THRONE}, his jaw set and his arms folded, and turns his face away in refusal, seen as a memory with dim, dark edges. {ONE}. {HALL}. Medium view.",
  "The king sits with folded arms and breathes heavily, his face turned away. His arms stay folded. His mouth stays closed.")
S('L15b', 'I', [], "Night in a room of an Egyptian palace: a small, empty, neatly made bed of carved wood with white linen, and beside it an Egyptian mother in a long white linen dress kneels with her face hidden in the linen. {ONE}. Nobody lies in the bed. {INDOORS}. One small lamp. Medium view.",
  "The woman kneels and her shoulders rise and fall slowly; her face stays hidden in the linen. The bed stays empty. The small flame stays small.")
S('L15c', 'T', [], "An Israelite man in a brown wool mantle leads one white male lamb by a cord toward a low altar of rough, unhewn field stones on a bare hill at sunrise. No fire on the altar, no knife. Exactly one man and one lamb. {OPENBG}. Wide view.",
  "The man walks slowly toward the altar with the lamb beside him; both stay fully in the picture. No fire appears.")
S('L16a', 'I', ['MOSES'], "{MOSES}, stands on a low rise before the listening crowd and raises his open right hand, seen from behind the heads of {HEBREWS}. He is the only man with a grey mantle. {WILDBG}. Medium-wide view.",
  "The old man holds his open hand raised; the people in front of him, seen from behind, stand still and listen. They never turn round." + CAPE)
S('L16b', 'I', [], "Among a crowd of {HEBREWS}, an old woman with tears of joy on a wrinkled face and a young mother with a baby look up and listen; the light of the morning lies on their faces. Close group view. {WILDBG}.",
  "The women listen and breathe and look up; mouths stay closed. Their faces stay exactly as they are painted.")
S('L17a', 'T', [], "A straight, well-trodden coast road runs along a flat green shore beside a grey-blue sea toward a far-off mud-brick fortress with square towers. {EMPTY}. {NOWRITE}. Wide view.",
  "Small calm waves come to the shore. The road and the fortress stay exactly as they are painted.")
S('L17b', 'T', [], "On a coast road stand ranks of unfriendly soldiers, bearded men in knee-length brown and dark-red wool tunics with round leather shields and bronze-headed spears held upright, blocking the way from side to side. {IMAGINED}. {NOROME}. {NOBLOOD}. Wide view.",
  "The soldiers stand still and stare ahead; every spear stays upright. Nobody walks.")
S('L17c', 'T', [], "A frightened group of {HEBREWS}, has turned round on a road and looks back over their shoulders the way they came, clutching their bundles and children. {IMAGINED}. {OPENBG}. No soldiers. Medium view.",
  "The people clutch their bundles and look back; one mother draws her child closer. Everyone stays in place.")
S('L18a', 'T', [], "Seen from a height, {HOST}, turns in one long, wide column away from the green river land and winds into {WILD}. Very wide view.",
  "The long column moves very slowly on in the direction it already faces. The land and the sky stay as they are painted." + AIR)
S('L18b', 'T', [], "Israelite men, bearded, in belted knee-length wool tunics, march in orderly ranks of five abreast across the desert at the head of their people, some with plain wooden staffs and a few with bronze-headed spears held upright on their shoulders. {NOROME}. {WILD}. Medium-wide view.",
  "The men march slowly forward in their ranks and stay fully in the picture. Every spear stays upright." + AIR)
S('L19a', 'T', ['MOSES'], "{MOSES}, stands beside {COFFIN}, which rests on the ground, and lays his open hand on its closed lid with a bowed head. Exactly one person. {WILDBG}. Medium view.",
  "The old man stands with bowed head and his hand rests still on the lid. The lid stays closed." + CAPE)
S('L19b', 'T', ['JOSEPH_110'], "{JOSEPH_110}, lies propped up on a bed with cushions, seen as a memory of long ago with dim edges, and lifts one thin hand as he speaks to exactly three men who stand in a row on the far side of the bed with their right hands raised to swear: three grown Israelite men with full dark beards and curly dark hair, the first in a cream, the second in a brown and the third in a grey wool tunic. Exactly four people in the picture, all of them men; there is no woman. {INDOORS}. Medium view.",
  "The very old man speaks faintly with his hand lifted; the three men keep their right hands raised. Exactly four people." + LIPS)
S('L19c', 'T', [], "Six bearded Israelite men in wool tunics, three on each side, carry {COFFIN}, by two long poles on their shoulders across the desert, and a multitude of people walks behind them. {WILD}. Wide view.",
  "The men carry the closed coffin slowly forward in step and stay fully in the picture. The coffin stays level and closed." + AIR)
S('L20a', 'T', [], "Evening at the edge of the wilderness: {CAMP}, and behind it the last palms and green strips of the river land, before it nothing but {WILD}. Very wide view from a height.",
  "The people in the camp move only a little. The sky and the desert stay exactly as they are painted. No smoke rises.")
S('L20b', 'I', [], "An Israelite boy of about nine in a cream wool tunic, seen from behind, stands at the edge of a camp and looks out over the endless, empty desert in the last light. {ONE}. {OPENBG}. Wide view.",
  "The boy stands still and looks out; his tunic stirs a little. He never turns round.")
S('L21a', 'T', [], "Seen from behind, {HOST}, walks across {WILD}, and far ahead of them stands {PILLARC}. Only one pillar. Very wide view in clear daylight.",
  "The people walk slowly away from us toward the pillar. Nobody turns round." + CLOUD + AIR)
S('L21b', 'T', ['MOSES', 'AARON'], "{MOSES}, with {STAFF}, and {AARON}, walk side by side toward us at the head of a great crowd of {HEBREWS}, and lift their eyes to something high ahead of them, out of the picture; soft daylight falls on their faces. {WILD}. Medium view.",
  "The two old men walk slowly forward a few steps and look up; they stay fully in the picture." + CAPE + AIR)
S('L21c', 'T', [], "Night in the desert: {PILLARF}. Below it, small and dark against the glow, {HOST}, walks toward it, seen from behind. Only one pillar. Very wide view.",
  "The people walk slowly on toward the pillar; nobody turns round." + FIRE)
S('L21d', 'T', [], "Close view of an Israelite father with a full dark beard, his small daughter asleep on his shoulder, looking up in awe, warm golden light from outside the picture on both faces, the night dark behind them. {TWO}. {OPENBG}.",
  "The father looks up and breathes slowly; the child sleeps on. His eyes stay natural dark brown and do not glow. His mouth stays closed.")
S('L22a', 'T', [], "Early dawn: {CAMP}, sleeps on the desert plain, and before it stands {PILLARC}, softly lit by the coming day. Only one pillar. Very wide view.",
  "Nothing moves in the sleeping camp." + CLOUD + LIGHT)
S('L22b', 'T', [], "Deep night: {CAMP}, lies quiet and golden in the light of {PILLARF}. Only one pillar. Seen from a hill. Wide view.",
  "The camp lies quiet." + FIRE)

# ===== Exodus 14
S('M01a', 'I', ['MOSES'], "{MOSES}, stands alone at evening before the broad foot of a great column of pale cloud that rises out of the top of the picture, and listens with bowed head, {STAFF}, in his hand. {ONE}. No face and no figure in the cloud. {OPENBG}. Medium-wide view.",
  "The old man stands listening, his head bowed. The cloud drifts very slowly and keeps its shape; no face and no figure forms in it." + CAPE)
S('M02a', 'T', [], "Seen from a height, {HOST}, turns round in a wide curve in the desert and comes back toward a sea that shines on the right. {WILD}. {RSEA}. Very wide view.",
  "The long column moves slowly on along its curve in the direction it already faces. The sea glitters." + AIR)
S('M02b', 'T', [], "An open strip of flat shore, shut in by steep, bare, tawny mountains on the left and by the wide sea on the right, with one small square watchtower of mud brick far off on a height: {RSEA}. {EMPTY}. Very wide view.",
  "Small calm waves come to the shore. The mountains and the tower stay exactly as they are painted.")
S('M02c', 'T', [], "On a flat shore between bare mountains and the sea lies {CAMP}, with {PILLARC}, standing before it. {RSEA}. Only one pillar. Very wide view.",
  "The sea glitters and small calm waves come to the shore." + CLOUD)
S('M03a', 'T', ['PHARAOH_X'], "{PHARAOH_X}, leans over a wide clay tray of sand on a table in which a few stones and a line of small pebbles have been laid, and points at the pebbles with a scornful smile, lips closed. {ONE}. {HALL}. {IMAGINED}. {NOWRITE}. Medium view.",
  "The king looks down at the tray and his pointing finger moves slowly above the pebbles without touching them. His mouth stays closed.")
S('M03b', 'T', [], "Seen straight from above, tiny and lost, a long line of people winds back and forth over an endless, empty desert between dark ridges. {IMAGINED}. No buildings. Very wide view from high in the air.",
  "The tiny line of people creeps forward very slowly. The desert and the ridges stay exactly as they are painted: no clouds, no cloud shadows, no dust.")
S('M04a', 'T', ['PHARAOH_X'], "Close view of the face of {PHARAOH_X}, half in deep shadow, hard as stone, staring ahead with cold eyes. Head and shoulders only. {ONE}. {HALLBG}.",
  "The king stares ahead without a word; a muscle in his jaw tightens. His eyes stay dark and natural. His mouth stays closed.")
S('M04b', 'T', [], "Heavy daylight breaks through dark clouds over a vast empty desert plain and a far sea. {EMPTY}. {FORMLESS}. No buildings. Very wide view.",
  "The clouds drift very slowly." + LIGHT)
S('M04c', 'T', [], "On the shore of the sea a crowd of {HEBREWS}, sets up low shelters of plain cloth on short poles, unloads donkeys and fills water skins with nothing hurried or afraid. {RSEA}. Medium-wide view.",
  "The people work quietly on the spot. Small calm waves come to the shore behind them.")
S('M05a', 'T', ['PHARAOH_X'], "A messenger, a young Egyptian man in a knee-length white linen tunic with short sleeves, kneels breathless on the floor on the left, and {PHARAOH_X}, sits on {THRONE}, on the right, and stares at him. {TWO}. {HALL}. Medium-wide view.",
  "The kneeling messenger speaks quietly and breathes hard; the king sits on his throne and stares at him. Exactly two people.")
S('M05b', 'T', ['PHARAOH_X'], "{PHARAOH_X}, turns with a dark, angry frown to three {OFFICIALS}, who throw up their open, empty hands in dismay. Exactly four people. {HALL}. Medium view.",
  "The king speaks in a low, angry voice; the three men shake their heads. Exactly four people." + LIPS)
S('M05c', 'I', [], "An abandoned Egyptian brickyard: rows of half-finished mud bricks drying on the ground, empty baskets, a dropped wooden brick mould and a dry clay pit, with nobody left to work. {EMPTY}. {NOWRITE}. No pyramids. Wide view.",
  "Nothing moves but a few loose straws on the ground. Everything else stays exactly as it is painted." + AIR)
S('M06a', 'T', [], "In the courtyard before {PALACEH}, two Egyptian grooms in knee-length white linen tunics with short sleeves harness two brown horses to a light two-wheeled royal chariot of gilded wood with spoked wheels. The chariot is empty. Exactly two men and two horses. {NOWRITE}. Medium-wide view.",
  "The grooms pull the leather harness straight; the horses toss their heads a little and stay in place. Exactly two men and two horses.")
S('M06b', 'T', ['PHARAOH_X'], "{PHARAOH_X}, stands in a light two-wheeled chariot of gilded wood drawn by two brown horses, one hand on the front rail, and beside him a driver in a white linen tunic holds the reins. Exactly two men in the chariot. {EARMY}, stand in ranks behind. {NOWRITE}. {NOROME}. Medium view.",
  "The king stands upright and looks ahead; the driver holds the reins; the horses paw the ground a little and stay in place. Every spear stays upright.")
S('M07a', 'T', [], "Seen from a height, a vast number of {CHARIOTS}, stands drawn up in long, straight rows that reach back into the distance on a plain of bare brown earth. {NOWRITE}. {NOROME}. Very wide view.",
  "The horses move their heads and shift on the spot; the chariots stay in their rows. Nobody drives off." + AIR)
S('M07b', 'T', [], "Close view of the turning six-spoked wheel of an Egyptian war chariot of painted wood with a leather-bound rim, beside the hooves of a brown horse on hard ground. No faces. Low, close view.",
  "The wheel turns steadily and the hooves step forward; the camera moves along beside it so that the wheel stays the same size in the middle of the picture. The wheel stays wood." )
S('M07c', 'T', [], "An Egyptian officer, a clean-shaven man of about forty with reddish-brown skin and short black hair, in a knee-length white linen tunic with short sleeves and a broad leather belt, stands in a chariot in front of rows of other chariots and lifts one arm to give the signal. {NOROME}. {NOWRITE}. Medium view.",
  "The officer holds his arm lifted, then lowers it slowly forward. The horses behind him shift on the spot. His mouth stays closed.")
S('M08a', 'T', ['PHARAOH_X'], "{PHARAOH_X}, rides in a light two-wheeled chariot of gilded wood drawn by two galloping brown horses, seen from the side, and leans forward over the front rail with a hard face; a driver beside him holds the reins; behind them come many more {CHARIOTS}. Open desert. {NOROME}. Medium-wide view.",
  "The horses gallop from the side and the wheels turn; the camera moves along beside the chariot, so that the king stays the same size in the picture. The king looks ahead with closed lips." )
S('M08b', 'T', [], "{HOST}, marches forward toward us with heads held high and firm, bold faces, some of the men lifting their open hands high. {WILD}. Medium-wide view.",
  "The people walk slowly forward with high heads and stay fully in the picture." + AIR)
S('M09a', 'T', [], "Across {WILD}, streams a great Egyptian army: many {CHARIOTS}, {HORSEMEN}, and behind them {EARMY}. {NOROME}. No pyramids. Very wide view.",
  "The army moves steadily forward in the direction it already faces. The hills and the sky stay as they are painted.")
S('M09b', 'T', [], "Six {HORSEMEN}, gallop side by side across the desert toward the right. {NOROME}. {OPENBG}. Medium view.",
  "The horses gallop to the right; the camera moves along beside them so that the riders stay the same size. Each rider stays on his own horse.")
S('M09c', 'T', [], "Late afternoon: {CAMP}, lies crowded on a narrow shore, shut in between steep bare mountains and the sea. {RSEA}. Very wide view from a height.",
  "The sea glitters; the people move only a little. The mountains and the sky stay as they are painted. No smoke rises.")
S('M10a', 'T', [], "Seen from behind, a crowd of {HEBREWS}, on the shore stands and stares toward a far gap between the mountains, where a long, dark line of tiny chariots and marching men has appeared under a haze. {OPENBG}. Wide view.",
  "The people stare and draw closer together; they never turn round. The far dark line creeps very slowly nearer and stays far away and small.")
S('M10b', 'T', [], "Close view of three terrified Israelite faces side by side, an old bearded man, a young mother with a linen head scarf and a boy, staring at something out of the picture in late light. {THREE}. {WILDBG}.",
  "The three stare and breathe fast; the mother leans a little closer to the boy. Exactly three people. Their mouths stay as they are painted. Nobody picks anything up.")
S('M10c', 'T', [], "A great crowd of {HEBREWS}, on the shore by the sea lifts its open hands toward the evening sky and cries out; some have fallen on their knees. {FORMLESS}. {SEABG}. Medium-wide view.",
  "The people lift their open hands and sway; those on their knees stay on their knees." + LIGHT)
S('M11a', 'T', ['MOSES'], "{MOSES}, with {STAFF}, stands still and calm in the middle, and around him press angry, frightened Israelite men in brown and grey wool tunics with open, empty hands, accusing him. Nobody touches him. He is the only man with a grey mantle. {SEABG}. Medium view.",
  "The men around him speak and gesture with their open, empty hands; the old man in the middle stands still and looks at them. No one touches him." + CAPE)
S('M11b', 'T', [], "Close view of the face of an angry, frightened Israelite man of about forty with a full dark beard and a brown wool tunic, shouting an accusation. Head and shoulders only. {ONE}. {SEABG}.",
  "The man shouts one bitter word, then closes his mouth and glares, breathing hard. His head stays in the same place and the same size.")
S('M11c', 'I', [], "A field of simple, old graves in the sand at the edge of Egypt: many low, plain mounds with rough stones at their ends, under a grey sky. {EMPTY}. {NOWRITE}. No pyramids, no crosses, no temples. Wide view.",
  "Nothing moves. The mounds and the sky stay exactly as they are painted.")
S('M11d', 'I', [], "An Israelite woman in a grey-blue wool dress sits on the sand among bundles and holds two small children close to her with both arms, looking up in reproach. Exactly three people. {SEABG}. Medium view.",
  "The woman holds the children close and looks up; the children lean on her. Exactly three people. Her mouth stays closed.")
S('M12a', 'I', ['MOSES'], "Seen as a memory with dim, dark edges: Israelite slaves in worn, mud-stained wool tunics, with baskets of bricks, turn their backs on {MOSES}, who stands on the left with one open hand held out to them. A brickyard in Egypt. {NOWRITE}. No pyramids. Medium-wide view.",
  "The slaves walk slowly away with their baskets; the old man keeps his open hand held out." + CAPE)
S('M12b', 'I', [], "Old Israelite men sit bent on the sand at evening, their faces in their hands, in despair, while others stand beside them and look back toward the mountains. {SEABG}. Medium view.",
  "The seated men rock slowly a little, their faces in their hands. The others stand still.")
S('M13a', 'T', ['MOSES'], "{MOSES}, stands on a rock above the frightened crowd and stretches out his open right hand to quiet them, {STAFF}, upright in his left hand; below him many {HEBREWS}, look up at him. He is the only man with a grey mantle. {SEABG}. Medium-wide view.",
  "The old man speaks and holds out his open hand; the crowd looks up at him and grows still. The staff stays plain wood." + LIPS + CAPE)
S('M13b', 'T', ['MOSES'], "Close view of the face of {MOSES}, calm and certain in the last evening light, speaking with quiet power. Head and shoulders only. {ONE}. {SEABG}. {NOHALO}.",
  "The old man speaks a few calm, firm words and looks steadily at someone out of the picture." + LIPS + CAPE)
S('M13c', 'T', [], "Far off between dark mountains the Egyptian army comes on in the red evening light: a long, wide line of tiny {CHARIOTS}, and marching men. {NOROME}. Very wide view.",
  "The far line comes slowly nearer and stays far away and small. The mountains and the sky stay exactly as they are painted.")
S('M14a', 'T', [], "An Israelite father and mother and their two children stand quite still, close together, on the shore with their faces lifted, silent and waiting, in the last light. Exactly four people. {FORMLESS}. {SEABG}. Medium view.",
  "The family stands quite still and looks up, breathing slowly. Exactly four people. Mouths stay closed." + LIGHT)
S('M15a', 'I', ['MOSES'], "{MOSES}, kneels alone on the sand at the edge of the dark sea at nightfall, his hands clasped and his face lifted; nothing is in his hands and there is no staff in the picture; soft light from outside the picture falls on him. {ONE}. {FORMLESS}. {SEABG}. Medium view.",
  "The old man kneels with clasped hands and lifted face and breathes." + CAPE + LIGHT)
S('M15b', 'T', [], "Israelite men on a dark shore at nightfall, in wool tunics, lift bundles onto their backs and take down low shelters of plain cloth, facing toward the water. {SEABG}. Medium-wide view.",
  "The men lift the bundles to their shoulders and stand up straight. Everyone stays on the shore.")
S('M16a', 'T', [], "Close view of an old man's hand, coming from a long sleeve of undyed tan wool with a fold of charcoal-grey mantle behind it, closing firmly round a plain, crooked wooden shepherd's staff that lies on dark sand. {HANDS}. One hand only.",
  "The hand closes firmly round the wooden staff and lifts it slightly. The staff stays plain, straight-grained wood and does not glow. One hand only.")
S('M16b', 'T', [], "The sea stands open: a way of dry sand runs straight away from us through the middle of a wide sea, between {WALLS}. {IMAGINED}. {EMPTY}. No buildings. Very wide view.",
  "Almost nothing moves." + WALL)
S('M17a', 'T', ['PHARAOH_X'], "Egyptian camp at night between dark mountains: {PHARAOH_X}, stands in his gilded two-wheeled chariot, torchlight on his hard face, and looks out toward the sea; {EARMY}, stand in ranks behind him in the dark. {NOROME}. {NOWRITE}. Medium view.",
  "The king stands still and stares ahead; the torchlight on his face stays steady. Every spear stays upright. His mouth stays closed.")
S('M17b', 'T', [], "Close view of the heads of two brown chariot horses in plain leather harness, restless, with wide dark eyes, in dim torchlight. Exactly two horses. No people. No armour on the horses. Darkness behind.",
  "The two horses toss their heads a little and shift. Exactly two horses. They stay the same size.")
S('M18a', 'T', [], "Seen from high above at night: on one side of a narrow shore the many small torches of an army, on the other side the dark sea, and over everything a huge, heavy, dark sky with a dim light behind the clouds. {FORMLESS}. No buildings. Very wide view.",
  "The far torches flicker very slightly and stay tiny. The clouds drift very slowly." + LIGHT)
S('M19a', 'T', [], "A soft, formless golden-white light, wide and low like a glow of dawn, moves over the heads of a camp of sleeping and waking Israelites at night, who turn their faces after it. {FORMLESS}. {OPENBG}. Wide view.",
  "The people slowly turn their heads. The glow stays soft, wide and formless; no figure, no face, no wings and no bird appears in it.")
S('M19b', 'T', [], "Dusk on the shore: seen from behind, {HEBREWS}, look up in wonder at one single tall upright pillar of dense cloud, grey-white, that stands over the edge of their camp close beside them. Only one pillar. It is not a tornado and not smoke. Wide view.",
  "The people look up and step back a little; they never turn round." + CLOUD)
S('M19c', 'T', [], "Night: one vast, upright, dark wall-like pillar of dense cloud stands across the shore between the mountains and the sea, behind the camp of the Israelites. It is not a tornado. {RSEA}. {OPENBG}. Very wide view.",
  "The vast cloud stands in its place; its surface drifts very slowly and it keeps its shape. The dark sea moves a little.")
S('M20a', 'T', [], "Seen from high above at night, one great cloud stands across the shore between two camps: on its left side everything lies in thick darkness with a few tiny torches of the Egyptian army, on its right side it shines golden and lights the camp of Israel and the sea beyond. Very wide view.",
  "The cloud stays where it is, dark on the left and shining on the right; its surface drifts very slowly. The camps stay apart.")
S('M20b', 'T', [], "Four {EARMY}, stand in thick darkness before a black wall of dense cloud and hold up one torch, whose light goes no further than their own faces; they stare and do not dare to go on. Exactly four men. {NOROME}. Medium view.",
  "The four men stare into the dark and one takes half a step back. Exactly four men. The torch flame stays small. The cloud stays black and still.")
S('M20c', 'T', [], "Israelite families on the shore at night stand and sit in bright golden light that falls on them from a towering cloud out of the picture; a child holds up both hands in the light. {FORMLESS}. {SEABG}. Medium view.",
  "The people look up; the child holds its open hands in the light." + LIGHT)
S('M21a', 'T', ['MOSES'], "{NIGHTSHORE}: {MOSES}, stands on a rock at the water's edge, seen from the side, and stretches out his right hand over the dark sea, {STAFF}, raised in his left hand; golden light from behind him on the land falls on the water. {ONE}. {SEABG}. Wide view.",
  "The old man keeps his hand stretched out over the water and stands firm. The dark waves move." + CAPE)
S('M21b', 'T', ['MOSES'], "Close view of {MOSES}, at night from the side, his arm stretched out before him with open hand, wind in his grey hair and beard, his face set in trust, golden light on one side. {ONE}. {SEABG}. {NOHALO}.",
  "The wind moves his hair and beard; his arm and open hand stay stretched out. His eyes stay natural and dark." + CAPE)
S('M21c', 'T', [], "Night: a strong wind drives across a dark sea and presses a long, deep furrow into the water that runs away from us toward the far shore, dark waves piling up on both sides. {EMPTY}. No boats, no buildings, no lightning. Very wide view.",
  "The wind drives the dark water; the long furrow in the middle slowly grows deeper. No water comes toward the lens, no lightning.")
S('M21d', 'T', [], "Close view low over {SEABED}, freshly laid bare at night, with golden light lying across the ripples of the sand; far off on both sides the dark foot of standing water. No people. Low, close view.",
  "A few grains of dry sand run over the ripples in the wind. The sand stays dry; no water comes.")
S('M21e', 'T', [], "Night, lit by golden light from the near shore: the sea has parted, and between {WALLS}, the way runs through to the far side. {EMPTY}. No buildings. Very wide view from the shore.",
  "Almost nothing moves." + WALL)
S('M22a', 'T', [], "Seen from behind, {HOST}, goes down from the shore onto the dry sea floor, between {WALLS}, by night in golden light that comes from behind us. Very wide view.",
  "The people walk slowly away from us onto the sand; nobody turns round." + WALL)
S('M22b', 'T', [], "Seen from the side, an Israelite father with a child on his shoulders, a mother with a bundle and an old man with a stick walk over dry sand along a towering wall of dark blue-green water, and the child reaches out one hand toward it without touching it. Exactly four people. {SEABED}. Golden light by night. Medium view.",
  "The four walk slowly forward and stay fully in the picture; the child looks at the water. The wall of water stays standing; only its surface shimmers. The sand stays dry.")
S('M22c', 'T', [], "Close view of bare and sandalled feet of men, women and children and the hooves of a donkey walking over dry, rippled sand with a few shells. No faces, legs from the knee down only. The hems of wool clothes. Low, close view.",
  "The feet walk steadily forward over the dry sand. The sand stays dry. No water comes.")
S('M22d', 'T', ['MOSES', 'AARON'], "{MOSES}, with {STAFF}, and {AARON}, stand on the dry sand of the sea floor at night and look on as {HEBREWS}, stream past behind them between {WALLS}. Golden light. Medium-wide view.",
  "The two old men stand and watch; the people behind them walk slowly on in the direction they already face." + CAPE + WALL)
S('M22e', 'T', [], "Seen from high above at night, a wide, dark sea with a straight, pale road of sand through its middle, and on it a long stream of tiny people with their animals. No boats. Very wide view from the air.",
  "The tiny people move very slowly along the pale road. The sea on both sides shimmers and keeps its edges. No clouds, no cloud shadows.")
S('M23a', 'T', [], "Before dawn a stream of {CHARIOTS}, and {HORSEMEN}, drives down from the shore onto the sea floor, seen from behind, between {WALLS}. Dim grey light. {NOROME}. Wide view.",
  "The chariots roll slowly away from us onto the sand; nobody turns round." + WALL)
S('M23b', 'T', [], "Seen from the front, {CHARIOT}, comes at a gallop over the sand of the sea floor, more chariots close behind it, a dark wall of water on each side. Dim grey light. {NOROME}. {NOBLOOD}. Medium-wide view.",
  "The horses gallop forward and the wheels turn; the camera moves back before them so that the chariot stays the same size." + WALL)
S('M23c', 'T', [], "Close view of the face of an Egyptian charioteer, a clean-shaven young man with reddish-brown skin and short black hair, who holds the reins and glances up with fear at something high beside him, dark blue-green light on his face. Head and shoulders only. {ONE}. A dark wall of water behind, out of focus.",
  "The man glances up and to the side and breathes fast; his eyes stay natural. His mouth stays closed. The water behind stays still.")
S('M24a', 'T', [], "The last hour of the night: a road of dry sand runs between {WALLS}, and at its far end, high as the sky, stands one single tall, upright column made of soft billowing dark-grey cloud with golden fire glowing and burning inside it from top to bottom. It is made only of cloud and fire: not of stone, not a rock, not a tower, not a mushroom shape and not a tornado; it has the same width from the ground to the sky. {EMPTY}. Very wide view.",
  "The pillar stays one upright column in the same place; the fire in its upper part moves softly and the cloud drifts slowly. No lightning, no explosion. No face and no figure forms in it.")
S('M24b', 'T', [], "On the sea floor before dawn {EARMY}, and chariot drivers cover their eyes with their arms against a hard golden light that falls from above; the horses rear and turn in every direction. {NOROME}. {NOBLOOD}. {NODEAD}. Medium-wide view.",
  "The men shield their eyes and stagger back; the horses toss their heads and turn on the spot. No one falls." + LIGHT)
S('M24c', 'T', [], "Close view of two brown chariot horses, seen from the side, rearing in fright side by side with tossing manes, in plain leather harness, golden light from above. Exactly two horses. No armour on the horses. No people.",
  "The two horses toss their heads and strike out a little with their forelegs. Exactly two horses, the same size.")
S('M25a', 'T', [], "Close view of a six-spoked chariot wheel of painted wood sitting crooked on its axle, sunk to a third in soft, wet sand. No people. Low, close view.",
  "The crooked wheel rocks a little forward and back and stays stuck in the sand. It stays the same size and stays wood.")
S('M25b', 'T', [], "Two {EARMY}, push with their shoulders against the back of {CHARIOT}, whose wheels stand crooked and stuck in the sand of the sea floor. {NOROME}. {NOBLOOD}. A dark wall of water behind. Medium view.",
  "The two men push with all their strength; the chariot only rocks a little and stays stuck. The horses strain on the spot. The water behind stays standing.")
S('M25c', 'T', [], "An Egyptian officer with reddish-brown skin and short black hair, in a white linen tunic with short sleeves, stands on the dry sand of the sea floor between {WALLS}, and points back the way they came with a horrified face; behind him two {CHARIOTS}, turn round in confusion between the walls of water. Every man is clean-shaven and in white linen. The walls of water tower on both sides of the picture; no open sea and no beach. {NOROME}. {NOBLOOD}. {NODEAD}. Medium view.",
  "The officer calls out in fear and keeps his arm pointing back; the men behind him turn round." + LIPS)
S('M26a', 'T', ['MOSES'], "{MOSES}, stands on the far shore at the first grey light, {STAFF}, in his hand, and turns his head to listen; behind him the last {HEBREWS}, come up out of the sea bed onto the shore. {FORMLESS}. He is the only man with a grey mantle. No soldiers. Medium view.",
  "The old man listens, his face lifted a little; behind him the people walk slowly up onto the shore." + CAPE + LIGHT)
S('M27a', 'T', ['MOSES'], "Daybreak on the far shore: {MOSES}, seen from behind and a little to one side, stands on a rock on the shore and stretches out his right hand over the sea, {STAFF}, in his left hand. Below him the sea is still divided: a pale, empty road of sand runs away from the shore through the middle of the sea between {WALLS}. Pale golden sky. {ONE}. No buildings, no boats. Wide view.",
  "The old man keeps his hand stretched out over the sea and stands firm. He never turns round. The sky stays as it is painted: no sun disc, no rays. The walls of water stay standing." + CAPE)
S('M27b', 'T', [], "Daybreak: the two high walls of blue-green water on either side of the sandy way lean inward and begin to break, white foam along their tops. {EMPTY}. No boats, no buildings. Wide view.",
  "The walls of water lean in and pour down from both sides onto the empty sand with white foam and meet in the middle. The camera is far away and no water reaches the lens. Real sea water, painted in oil.")
S('M27c', 'T', [], "Seen from behind and far off, Egyptian chariots and men flee over the sand back toward the western shore, small under a rising wall of foaming water behind them. {NOBLOOD}. {NODEAD}. Dawn light. Very wide view.",
  "The small figures hurry away from us; the wall of water rises behind them. Nobody is struck. No water reaches the lens.")
S('M28a', 'T', [], "Daybreak: a wide, wild sea of dark blue-green water and white foam, where the way had been; the two sides have run together. {EMPTY}. No boats, no wreckage. Very wide view from the shore.",
  "The waves run together and surge, then slowly grow lower. No wave breaks toward the lens. No boats, no people.")
S('M28b', 'I', [], "Close view of calm green water over sand near the shore in which one broken, painted wooden chariot wheel sinks slowly, with a few air bubbles. No people. Seen under water. Close view.",
  "The wheel sinks slowly and turns a little. It stays the same size. No fish, no people.")
S('M28c', 'T', [], "Morning: the sea lies whole, broad and quiet from shore to shore, as if there had never been a way through it. {RSEA}. {EMPTY}. Very wide view.",
  "The calm water glitters; small waves come to the shore. The sky stays as it is painted.")
S('M29a', 'T', [], "Seen as a memory of the night, in golden light: {HOST}, walks toward us over the dry sand between {WALLS}. Wide view.",
  "The people walk slowly forward and stay fully in the picture." + WALL)
S('M29b', 'I', [], "Close view of an Israelite girl of about six with curly dark hair under a linen scarf and her grandfather with a white beard, hand in hand, looking up amazed at a wall of dark blue-green water that rises beside them, golden light on their faces. {TWO}. {SEABED}. Medium-close view.",
  "The girl and the old man look up in wonder, hand in hand. Exactly two people. The water shimmers and stays standing.")
S('M30a', 'T', [], "Morning on the eastern shore: {HEBREWS}, crowd together on the sand, weeping, laughing and embracing one another. {SEABG}. No soldiers. Medium view.",
  "The people embrace and hold one another close. Everyone stays in place.")
S('M30b', 'T', [], "Morning light on a long, empty shore: at the edge of the calm water lie a broken chariot body, a loose spoked wheel, a few cowhide shields and a dropped bronze-headed spear, washed up by the sea. {EMPTY}. {NODEAD}. {NOBLOOD}. Wide view.",
  "Small calm waves wash around the wreckage. Every piece stays where it lies.")
S('M30c', 'T', [], "Seen from behind, a long line of {HEBREWS}, stands silent on a rise and looks down along the shore, where far off, small and indistinct at the edge of the water, lie the wreckage and the fallen of an army. {NOBLOOD}. {OPENBG}. Wide view.",
  "The people stand silent and look down; a mother turns her child's face to her dress. They never turn round. The far shore stays as it is painted.")
S('M31a', 'T', [], "A great crowd of {HEBREWS}, kneels and bows low on the sand of the shore in the morning light, facing the wide, calm sea; seen from the side. {FORMLESS}. {SEABG}. Wide view.",
  "The people stay bowed low; a few slowly bow deeper. The sea glitters." + LIGHT)
S('M31b', 'T', ['MOSES'], "{MOSES}, stands on the shore with {STAFF}, tired and still, and the people around him, {HEBREWS}, look at him with trust and awe. He is the only man with a grey mantle. {SEABG}. {NOHALO}. Medium view.",
  "The old man breathes out slowly and looks over the sea; the people look at him in silence. Mouths stay closed." + CAPE)
S('M31c', 'I', ['MOSES'], "Seen from far behind: {MOSES}, stands small and alone at the edge of the wide, shining, quiet sea in the full light of morning, {STAFF}, in his hand. {ONE}. {RSEA}. Very wide view.",
  "The old man stands quite still and looks out over the water; he never turns round. The sea glitters. The sky stays as it is painted." + CAPE)

NOTES = [
 "Text: Exodus 13:1-22 and 14:1-31 in full, no verse skipped or abridged (53 verses, one beat per verse). Beats are cut from the BSB text by program and the build checks that every word is spoken. Speakers: N narrator, G God, MO Moses, JO Joseph (his oath of Genesis 50:25, quoted in 13:19, in Joseph's voice of s02e05c), PH the Pharaoh of the Exodus (14:5 'Pharaoh and his officials ... said': he speaks for them, I), IS the Israelites (one voice), EG the Egyptians. 14:3 'Pharaoh will say' stays in God's voice. Read verse by verse; no slips found.",
 "Still ids: L = chapter 13, M = chapter 14, then verse number and letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized. The film is built by build_episode.py.",
 "MOSES, AARON and PHARAOH_X are the sheets of s03e01a-c, JOSEPH_110 and the COFFIN those of s02e05c, word for word. No new sheets.",
 "13:3-16 are pictured partly as things to come (IMAGINED) and partly as memory. 13:9 and 13:16 'a sign on your hand and a reminder on your forehead': an open hand and a touched forehead; whether a worn object is meant is not decided. 13:13 the breaking of a donkey's neck is spoken but not pictured; the firstborn of 13:15 are an empty bed. 13:15 no slaughter is shown.",
 "13:17 the Philistine road is a coast road with a far fort (I). 13:18 'arrayed for battle': ordered ranks, staffs and a few spears. The route, Succoth, Etham, Pi-hahiroth, Migdol, Baal-zephon and the crossing place are disputed and not identified: the sea is an open sea between bare shores and mountains, called the Red Sea as in the BSB. Migdol is one far watchtower (the word means tower, I). The number of the people is not decided: always an uncounted multitude.",
 "13:21-22 one pillar, cloud by day and fire by night. 14:19 the angel of God is formless light only, never a figure. 14:20 follows the BSB: the cloud is dark toward Egypt and lights the night toward Israel. 14:24 the pillar of fire and cloud from below, no face.",
 "14:6-9 light two-wheeled chariots with two men each (I, archaeology); 600 is not pictured as a count. The horsemen ride bareback on blankets without stirrups (I). 14:8 the hardening of Pharaoh's heart is spoken as written and not explained. Whether Pharaoh himself died in the sea is not said in chapter 14 and not shown: he is last seen in the camp at 14:17.",
 "14:21-22 the crossing is by night in the light of the pillar behind (I from 14:20, 14:24); the sea floor is dry and the water stands as walls on both sides, as the text says; no natural explanation is suggested beyond the east wind it names. 14:25 wobbling wheels: a crooked wheel stuck in the sand.",
 "14:27-30 the drowning is not shown: men flee far off, then only water; the dead on the shore are far and indistinct, no blood. Fleeing Egyptians are seen before the water closes.",
]
ep = {"id": ID, "title": "Through the Sea", "passage": "Exodus 13-14", "translation": "BSB", "takes": 3, "style": f['style'], "characters": C, "blocks": B, "voices": VO,
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": json.load(open(f'episodes/{ID}/selects.json')), "cues": {}, "card_title": "Through the Sea",
      "card_notes": ["Every spoken word is Scripture: Exodus 13:1–14:31, complete.", "The imagery is artistic interpretation."], "notes": NOTES}
ids = [s['id'] for s in stills]; assert len(set(ids)) == len(ids)
for s in stills:
    left = re.sub(r'\{(\w+)\}', lambda m: '' if m.group(1) in C or m.group(1) in B else 'BAD' + m.group(1), s['prompt']); assert 'BAD' not in left, (s['id'], left)
    for c in C: assert (('{' + c + '}') in s['prompt']) == (c in s['refs']), (s['id'], c)
if os.path.exists(f'episodes/{ID}/fixes.py'): exec(open(f'episodes/{ID}/fixes.py').read())
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', sum(c['duration'] for c in clips), 'clip seconds')
