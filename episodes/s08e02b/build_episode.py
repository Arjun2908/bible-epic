#!/usr/bin/env python3
"""Builds episodes/s08e02b/episode.json (John 1:35-51 and 2:1-22). Run from the repo root."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
L = lambda u: json.load(open(f'episodes/{u}/episode.json'))
a1, c1, d1 = L('s08e01a'), L('s08e01c'), L('s08e01d')
U = 's08e02b'; P = f'episodes/{U}/episode.json'
old = json.load(open(P)) if os.path.exists(P) else {}
C = {'JESUS': a1['characters']['JESUS'], 'MARY': a1['characters']['MARY']}
BAP = 'episodes/s08e02a/episode.json'; _b = json.load(open(BAP))['characters'] if os.path.exists(BAP) else {}
C['BAPTIST'] = next((c for k, c in _b.items() if 'BAPT' in k or 'BAPT' in c['ref']), {"name": "John the Baptist", "ref": "refs/REF-JOHN-BAPTIST.jpg", "voice": "", "desc": "John the Baptist (description follows from s08e02a)"})
def ch(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
ch('PETER', 'Simon Peter', 'REF-PETER', 'am_onyx 1', "Simon Peter, a first-century Galilean Jewish fisherman of about thirty-five, broad, thickset and strong, with olive-brown, wind-burnt skin, a wide, open, impulsive face with a heavy brow, a short broad nose and lively dark brown eyes, thick, curly dark-brown hair and a full, curly dark-brown beard, wearing a knee-length tunic of rust-brown wool with a wide leather belt, a dark-grey wool mantle over one shoulder and leather sandals")
ch('ANDREW', 'Andrew', 'REF-ANDREW', 'am_eric', "Andrew, a first-century Galilean Jewish fisherman of about thirty, tall and lean, with olive-brown, wind-burnt skin, a long, friendly face with a wide mouth, a slightly crooked nose and warm, eager brown eyes, straight, reddish-brown hair to his ears and a short, thin reddish-brown beard, wearing a knee-length tunic of dull green wool with a rope belt, a light-brown wool mantle and leather sandals")
ch('JOHN_Z', 'John the son of Zebedee', 'REF-JOHN-ZEBEDEE', 'am_liam', "John the son of Zebedee, a first-century Galilean Jewish fisherman of about twenty-two, slender and wiry, with olive-brown skin, a narrow, keen, thoughtful face with a pointed chin, a fine straight nose and large, intent dark eyes, wavy black hair to his ears and a first thin black beard, wearing a knee-length tunic of dull wine-red wool with a leather belt, a plain oatmeal-coloured mantle and leather sandals")
ch('JAMES_Z', 'James the son of Zebedee', 'REF-JAMES-ZEBEDEE', 'am_michael 1', "James the son of Zebedee, a first-century Galilean Jewish fisherman of about twenty-eight, square-shouldered and muscular, with olive-brown skin, a square, stern face with a strong jaw, thick straight black brows and fierce dark eyes, short, wavy black hair and a dense, short black beard, wearing a knee-length tunic of dark slate-blue wool with a leather belt, a brown wool mantle and leather sandals")
ch('PHILIP', 'Philip', 'REF-PHILIP', 'am_puck 1', "Philip, a first-century Galilean Jewish man of about twenty-seven, of middle height and slight build, with olive-brown skin, a round, frank, boyish face with full cheeks, a small nose and quick, bright hazel eyes, short, curly light-brown hair and a short, curly light-brown beard, wearing a knee-length tunic of ochre-yellow wool with a cloth belt, a dark-brown wool mantle and leather sandals")
ch('NATHANAEL', 'Nathanael', 'REF-NATHANAEL', 'bm_lewis 1', "Nathanael of Cana, a first-century Galilean Jewish man of about forty, tall and spare, with olive-brown skin, a long, candid, thoughtful face with a high, lined forehead, an arched nose and calm grey-brown eyes, receding straight black hair with grey at the temples and a neat, pointed black beard with a little grey in it, wearing an ankle-length tunic of cream-and-brown striped wool with a dark leather belt, a plain dark-olive mantle and leather sandals")
ch('MARY_M', 'Mary', 'REF-MARY-MOTHER', 'af_heart -1', "Mary, the mother of Jesus, a Galilean Jewish woman of about forty-eight with olive-brown skin, a calm oval face with a firm chin, a straight nose, dark straight brows and large, clear, serious dark brown eyes with fine lines at their corners and lines round her mouth, dark hair with grey in it pinned up under a plain head shawl of undyed oatmeal-coloured linen that leaves her whole face seen, wearing an ankle-length long-sleeved dress of dull madder-red wool closed to the neck, with a plain dark-brown woven belt, and simple leather sandals; no blue robe, no veil, no jewelry")

B = {k: a1['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'MEMORY', 'NOWRITE', 'CROWD']}
B.update({k: c1['blocks'][k] for k in ['EMPTY', 'COURT', 'DOVES']}); B.update({k: d1['blocks'][k] for k in ['FOUR', 'JERUS', 'PILGRIMS', 'OPENBG']})
B.update({
 'RIVER': "the bank of the Jordan: a narrow, slow, brown-green river between thick reeds, willows and tamarisks in a wide, hot, pale valley, with bare hills far off",
 'RIVBG': "Behind there are only reeds, willow leaves and pale hills, out of focus: no buildings",
 'OTHER': "a second disciple, a young bearded man with black hair in a plain grey tunic and a brown mantle, who is seen only from behind so that his face is not shown",
 'LODGE': "a small, low guest house of rough field stone and mud brick with a flat roof of reeds, standing alone near the river",
 'ROOM': "inside a small, bare room with rough stone walls and a low roof of branches, a woven mat on the floor, one clay jar and one small clay oil lamp; no pictures, no writing",
 'ROOMBG': "Behind there is only a plain rough stone wall in lamplight: indoors, no windows, no pictures, no writing",
 'GALILEE': "the green hills of Galilee in spring, with grass, red and yellow wild flowers, olive trees and grey field stones, and far off the blue of a lake",
 'GBG': "Behind there is only a green hillside with olive trees, out of focus: no buildings",
 'FIG': "one old, wide, spreading fig tree with a smooth, pale-grey, twisted trunk and very large, dark-green, deeply lobed leaves",
 'BETHSAIDA': "Bethsaida, a small fishing village of low, flat-roofed houses of black basalt stone on the shore of a wide blue lake, with a few plain wooden fishing boats drawn up on the beach; no domes, no towers",
 'ANGELS': "tall, calm, grave figures of men in long, plain, softly shining white robes, without wings and without halos",
 'CANA': "Cana, a small Galilean hill village of low, flat-roofed houses of rough limestone among olive and fig trees; no domes, no arches, no towers",
 'YARD': "the open courtyard of a well-to-do village house of rough limestone, in the evening, hung with a few small clay oil lamps and green branches, with low wooden tables and woven mats on the ground; no arches, no columns",
 'YARDBG': "Behind there is only a rough limestone wall with green branches in warm lamplight, out of focus: no pictures, no writing",
 'GUESTS': "wedding guests, first-century Jewish villagers with olive-brown skin, bearded men in tunics and tasselled mantles of cream, brown, ochre and dull blue wool, and women in long-sleeved wool dresses with linen head shawls",
 'BRIDEGROOM': "the bridegroom, a cheerful Jewish man of about twenty-five with a short black beard, in a fine cream linen tunic with a wide red woven sash and a wreath of green leaves on his black hair",
 'BRIDE': "the bride, a mature woman of about twenty-five with olive-brown skin and strong cheekbones, in an ankle-length long-sleeved dress of dark-red wool closed to the neck, with a cream linen head shawl and a wreath of small white flowers",
 'SERVANTS': "servants of the house, Jewish men of about thirty with short dark beards, in plain knee-length tunics of undyed grey-brown wool with rope belts",
 'JARS': "exactly six big, wide, waist-high water jars carved from pale limestone, thick-walled and plain, standing side by side in one single straight row against a wall, each fully visible",
 'MASTER': "the master of the banquet, a stout, dignified Jewish man of about sixty with a round, ruddy face and a well-combed short white beard, in an ankle-length dark-green wool tunic with a wide yellow sash and a cream mantle",
 'WINE': "deep, dark-red wine",
 'CAPER': "Capernaum, a small fishing town of low, flat-roofed houses of black basalt stone on the shore of a wide blue lake with green hills round it; no domes, no towers, no church",
 'BROTHERS': "his brothers, four bearded Galilean men between twenty and thirty in plain brown, grey and dull green tunics and mantles",
 'SELLERS': "sellers, ordinary bearded Jewish men in brown, grey and dull red wool tunics and head cloths",
 'CHANGERS': "money changers, ordinary bearded Jewish men in ankle-length tunics of dull blue and brown wool with plain turbans, seated behind low wooden tables with small heaps of plain silver and bronze coins",
 'COURTB': "a wide paved court of the temple in Jerusalem, open to the sky, with long colonnades of plain square white limestone pillars; no domes, no statues, no crosses",
 'COURTBG': "Behind there are only plain square pillars of white limestone in daylight, out of focus: no statues, no writing",
 'LEADERS': "leaders of the temple, grave Jewish men with full beards, some in plain white linen robes and wound white turbans, some in ankle-length brown and grey tunics with tasselled cream mantles",
 'WHIP': "a short whip of a few plain twisted rush cords knotted together",
 'NOHURT': "Nobody is struck and no animal is struck",
 'TOMB': "an empty tomb cut into a pale limestone rock face at dawn: a low, square, open doorway, a big round flat stone rolled to one side, and inside on a stone bench folded white linen cloths",
 'UPROOM': "inside a plain upper room with whitewashed walls and a beamed ceiling, at night, lit by small clay oil lamps; no pictures, no writing",
 'TASSEL': "Jesus is the only man in a cream mantle",
})
DISC = "{ANDREW}, {PETER}, {PHILIP}, and {NATHANAEL}"
T = " Keep the oil-painting look and the same faces. No new people or objects appear."
ST = " Camera holds perfectly steady: no zoom, no push-in, no pull-back."
stills, clips = [], []
def S(i, v, tag, refs, prompt, motion, dur=6):
    prompt = prompt.replace('{DISC}', DISC)
    stills.append({"id": i, "verses": v, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})
def REF(i, k, refs=[], extra=''):
    stills.append({"id": i, "verses": "ref", "tag": "REF", "refs": refs, "prompt": "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, calm expression, plain warm-grey background. One person only, shown twice. Empty hands. %s{SHEETBG}. The skin is the same colour in both views." % (k, extra)})
LIPS = " The speaker's lips barely part: the mouth never opens wide and no teeth show."
SHUT = " All mouths stay closed."
AIR = " The air stays clear: no dust, no smoke, no mist."
SAME = " Everything else stays exactly as it is painted."
LIGHT = " The light stays exactly as it is painted: no sun disc, no rays, no beams, no halo, and no shape forms in it."
EYES = " He never lifts, tilts or turns his head, and his eyes stay natural dark brown and do not glow."
MANT = " All mantles hang still and do not blow, lift or open."
for i, k in [('REF-PETER', 'PETER'), ('REF-ANDREW', 'ANDREW'), ('REF-JOHN-ZEBEDEE', 'JOHN_Z'), ('REF-JAMES-ZEBEDEE', 'JAMES_Z'), ('REF-PHILIP', 'PHILIP'), ('REF-NATHANAEL', 'NATHANAEL')]: REF(i, k)
REF('REF-MARY-MOTHER', 'MARY_M', ['MARY'], 'She is the same woman as in the attached portrait about twenty-five years later, clearly a mature woman of forty-eight with lines in her face and grey in her hair; the same clothes. ')

# ============ John 1:35-42 at the Jordan
S('C35a', '1:35', 'T', ['BAPTIST', 'ANDREW'], "On {RIVER}, in early morning light: {BAPTIST}, stands on the left on the stony bank; beside him stand {ANDREW}, and {OTHER}. {THREE}: three men. Wide view.",
  "The three men stand by the river and look along the bank; the reeds stir a little. The water stays calm and flat." + SHUT + SAME)
S('C36a', '1:36', 'T', ['JESUS'], "Along {RIVER}: {JESUS}, walks by alone on a path, seen from the side at some distance, looking ahead, quiet and unhurried. {ONE}. {NOHALO}. Wide view.",
  "He walks slowly on along the path in the direction he already faces and stays in the picture." + SHUT + MANT + AIR + SAME)
S('C36b', '1:36', 'T', ['BAPTIST'], "Close view of {BAPTIST}, looking intently past us to the right, one arm stretched out pointing, his face full of awe. {ONE}. {NOHALO}. {RIVBG}.",
  "He speaks a few quiet words and keeps pointing, his arm quite still." + LIPS + SAME)
S('C36c', '1:36', 'I', [], "A single spotless white lamb stands alone on bare stony ground in clear morning light and looks toward us. {NOPEOPLE}. No altar, no fire, no knife. {OPENBG}. Medium view.",
  "The lamb stands still, breathes and moves one ear." + SAME)
S('C37a', '1:37', 'T', ['ANDREW', 'JESUS'], "On a path among reeds: far ahead, small, walks {JESUS}, seen from behind; nearer to us {ANDREW}, and {OTHER}, set out after him. {THREE}: three men. Medium-wide view.",
  "The two nearer men take slow steps along the path after the man far ahead, who walks on; nobody turns round." + MANT + AIR + SAME)
S('C38a', '1:38', 'T', ['JESUS'], "On a path among reeds and willows: {JESUS}, has stopped and turned round toward us, looking at those who follow him with a calm, open, questioning face, one hand slightly held out. {ONE}. {NOHALO}. {RIVBG}. Medium view.",
  "He stands facing us and speaks a few quiet words." + LIPS + MANT + EYES + SAME)
S('C38b', '1:38', 'T', ['ANDREW', 'JESUS'], "On a path among reeds: {JESUS}, stands on the right, and before him on the left stands {ANDREW}, a little shy, asking; at the left edge {OTHER}. {THREE}: three men. {RIVBG}. Medium view.",
  "Andrew, the man in green, asks quietly; the man in the cream mantle listens, his mouth closed." + LIPS + MANT + SAME)
S('C39a', '1:39', 'T', ['JESUS', 'ANDREW'], "Late afternoon: {JESUS}, in front on the right, beckons with his open hand toward {LODGE}, and looks back at {ANDREW}, and {OTHER}, who follow him. {THREE}: three men. Wide view.",
  "The man in the cream mantle holds out his open hand toward the house; the two others take a slow step after him." + SHUT + MANT + AIR + SAME)
S('C39b', '1:39', 'T', ['JESUS', 'ANDREW'], "Scene {ROOM}, toward evening: {JESUS}, sits cross-legged on the mat on the right and speaks; facing him on the left sit {ANDREW}, who leans forward and listens with wonder, and {OTHER}. {THREE}: three men. {NOHALO}. Medium view.",
  "The man in the cream mantle speaks quietly, moving one hand a little; the two others sit still and listen. The lamp flame stays small." + LIPS + SAME)
S('C39c', '1:39', 'T', [], "Afternoon light over {RIVER}, with {LODGE}: long shadows of willow trees lie over the ground, and the pale sun stands well down in the western sky. {EMPTY}. Wide view.",
  "The willow leaves stir gently; the water is calm and flat." + AIR + LIGHT)
S('C40a', '1:40', 'T', ['ANDREW'], "Close view of {ANDREW}, by lamplight, his eyes wide with a joy he can hardly believe. {ONE}. {NOHALO}. {ROOMBG}.",
  "He breathes in slowly and a quiet joy comes into his face; his lips stay closed." + EYES + SAME)
S('C41a', '1:41', 'T', ['ANDREW', 'PETER'], "On a village path at dusk: {ANDREW}, on the left, has hurried up to {PETER}, on the right, holds him by the arm and tells him great news. {TWO}. Behind them there is only a low stone wall and olive trees, out of focus. Medium view.",
  "The man in green speaks eagerly and quietly, holding the other's arm; the broad man listens, astonished, his mouth closed." + LIPS + MANT + SAME)
S('C41b', '1:41', 'T', ['PETER'], "Close view of {PETER}, listening, startled and full of doubt and hope at once. {ONE}. {NOHALO}. Behind him there are only olive leaves in dusk, out of focus.",
  "He listens, his brow lifts a little and he breathes in." + SHUT + EYES + SAME)
S('C42a', '1:42', 'T', ['ANDREW', 'PETER', 'JESUS'], "In front of {LODGE}: {ANDREW}, on the left, brings his brother {PETER}, in the middle, by the arm to {JESUS}, who stands on the right and looks at Peter steadily. {THREE}: three men. {NOHALO}. Medium view.",
  "The man in the cream mantle looks steadily at the broad man in the middle; the two brothers stand still before him." + SHUT + MANT + SAME)
S('C42b', '1:42', 'T', ['JESUS'], "Close view, head and shoulders, of {JESUS}, looking straight at someone just beside us with a deep, kind, knowing look, speaking. {ONE}. {NOHALO}. Behind him there is only a rough stone wall, out of focus.",
  "He speaks a few quiet words and looks steadily ahead." + LIPS + EYES + SAME)
S('C42c', '1:42', 'I', ['PETER'], "{PETER}, stands with one hand on a great, solid boulder of pale rock and looks down at it, thinking. {ONE}. {RIVBG}. Medium view.",
  "He rests his hand on the rock and looks at it, breathing slowly." + SHUT + MANT + SAME)
# ============ 1:43-51 Philip and Nathanael
S('C43a', '1:43', 'T', ['JESUS', 'ANDREW', 'PETER'], "In clear morning light on a road that climbs out of the pale Jordan valley toward green hills: {JESUS}, walks in front, and behind him walk {ANDREW}, and {PETER}. {THREE}: three men. {OPENBG}. Wide side view.",
  "The three men walk slowly on in the direction they already face and stay in the picture." + SHUT + MANT + AIR + SAME)
S('C43b', '1:43', 'T', ['JESUS', 'PHILIP'], "On a country road: {JESUS}, on the left, stands before {PHILIP}, on the right, and holds out his open hand to him, calling him; Philip has just stopped in his tracks. {TWO}. {NOHALO}. {GBG}. Medium view.",
  "The man in the cream mantle speaks two quiet words, his open hand held out; the other looks at him, his mouth closed." + LIPS + MANT + SAME)
S('C44a', '1:44', 'T', [], "{BETHSAIDA}, in the morning, with nets hung up to dry on poles. {EMPTY}. Wide view.",
  "The lake is calm and flat; the hanging nets stir a little." + AIR + LIGHT)
S('C45a', '1:45', 'T', ['PHILIP', 'NATHANAEL'], "Under {FIG}, {NATHANAEL}, sits on a stone on the right, and {PHILIP}, runs up to him from the left, out of breath, his arm stretched back toward the road. {TWO}. {GBG}. Medium-wide view.",
  "The man in yellow stands and speaks eagerly but quietly, his arm held out behind him; the seated man looks up, his mouth closed." + LIPS + MANT + SAME)
S('C45b', '1:45', 'I', [], "Old closed parchment scrolls, tied with cords, lie on a plain wooden shelf in soft light from the side. No people, no hands. {NOWRITE}. Close view.",
  "Nothing moves; the soft light lies still on the scrolls." + LIGHT)
S('C45c', '1:45', 'T', ['PHILIP'], "Close view of {PHILIP}, speaking eagerly, his bright eyes shining with the news. {ONE}. {NOHALO}. Behind him there are only big green fig leaves, out of focus.",
  "He speaks a few eager, quiet words." + LIPS + SAME)
S('C46a', '1:46', 'T', ['NATHANAEL'], "Close view of {NATHANAEL}, sitting under big green fig leaves, one eyebrow raised, doubtful but honest. {ONE}. {NOHALO}. Behind him there are only fig leaves, out of focus.",
  "He asks a short question quietly and raises one eyebrow a little." + LIPS + SAME)
S('C46b', '1:46', 'I', [], "Nazareth, a very small, poor farming village of a few dozen low, flat-roofed houses of rough limestone on the slope of a green Galilean hill with olive trees and low field-stone walls; no domes, no arches, no towers, no church. {EMPTY}. Plain grey midday light. Wide view.",
  "The olive leaves stir a little." + AIR + LIGHT)
S('C46c', '1:46', 'T', ['PHILIP', 'NATHANAEL'], "{PHILIP}, on the left, has taken {NATHANAEL}, on the right, by the wrist and draws him up from his stone under {FIG}, nodding toward the road. {TWO}. Medium view.",
  "The man in yellow holds the other's wrist and nods toward the road; the other rises slowly." + SHUT + MANT + SAME)
S('C47a', '1:47', 'T', ['JESUS', 'PHILIP', 'NATHANAEL'], "On a country road: {JESUS}, stands on the right and looks with open pleasure at {NATHANAEL}, who comes toward him from the left, with {PHILIP}, a step behind. {THREE}: three men. {NOHALO}. {GBG}. Medium-wide view.",
  "The man in the cream mantle speaks quietly and looks at the tall man; the two others come one slow step nearer." + LIPS + MANT + AIR + SAME)
S('C47b', '1:47', 'T', ['JESUS'], "Close view of {JESUS}, out of doors, with a warm, glad look in his dark eyes, his lips closed in a slight smile. {ONE}. {NOHALO}. {GBG}.",
  "He speaks a few quiet words with a warm look." + LIPS + EYES + SAME)
S('C48a', '1:48', 'T', ['NATHANAEL'], "Close view of {NATHANAEL}, standing on a road, astonished, his eyes fixed on someone outside the picture on the right, his hand halfway to his chest. {ONE}. {NOHALO}. {GBG}.",
  "He stands astonished and asks a short, quiet question, his hand held still." + LIPS + SAME)
S('C48b', '1:48', 'T', ['NATHANAEL'], "Seen from far away and from above: {NATHANAEL}, sits alone and small in the deep shade of {FIG}, his head bowed, on a sunny green hillside. {ONE}. {OPENBG}. Wide view.",
  "He sits quite still in the shade; the big leaves stir a little." + LIGHT)
S('C49a', '1:49', 'T', ['NATHANAEL', 'JESUS'], "On a country road: {NATHANAEL}, on the left, stands with bowed head and open hands before {JESUS}, on the right, and confesses his faith. {TWO}. {NOHALO}. {GBG}. Medium view.",
  "The tall man speaks quietly with open hands; the man in the cream mantle looks at him, his mouth closed." + LIPS + MANT + SAME)
S('C49b', '1:49', 'T', ['NATHANAEL'], "Close view of {NATHANAEL}, all doubt gone, his candid face full of awe. {ONE}. {NOHALO}. {GBG}.",
  "He speaks a few quiet words, full of awe." + LIPS + EYES + SAME)
S('C50a', '1:50', 'T', ['JESUS', 'NATHANAEL'], "Close view of two men facing each other: {JESUS}, on the right, has laid his hand on the shoulder of {NATHANAEL}, on the left, and speaks to him. {TWO}. {NOHALO}. {GBG}.",
  "The man in the cream mantle speaks quietly, his hand resting still on the other's shoulder; the other listens, his mouth closed." + LIPS + MANT + SAME)
S('C51a', '1:51', 'T', ['JESUS', 'NATHANAEL', 'PHILIP', 'ANDREW', 'PETER'], "On a green hillside: {JESUS}, stands on the right, one hand lifted toward the sky, and speaks to four men who stand before him on the left and look up: {NATHANAEL}, {PHILIP}, {ANDREW}, and {PETER}. Exactly five men. {NOHALO}. {OPENBG}. Medium-wide view.",
  "The man in the cream mantle speaks quietly, one hand lifted; the four others look up. Exactly five men from beginning to end." + LIPS + MANT + SAME)
S('C51b', '1:51', 'T', [], "Heaven opened: through a wide, quiet opening in high clouds falls soft white-gold light like a broad path down to one small, distant man in a cream mantle who stands on a dark hilltop, seen from behind; on the path of light {ANGELS}, some going up and some coming down. {IMAGINED}. No ladder, no stairs, no buildings. Very wide view.",
  "Almost nothing moves: only the high clouds drift very slowly. All the figures stay exactly as they are painted. No wings, no bird and no new shape appears.")
# ============ John 2:1-12 Cana
S('D01a', '2:1', 'T', [], "{CANA}, on a spring evening: lamps shine in the doorway of one large house, and people in their best clothes walk up the lane toward it. Wide view.",
  "The people walk slowly on up the lane toward the house." + AIR + LIGHT)
S('D01b', '2:1', 'T', [], "In {YARD}: {BRIDEGROOM}, and {BRIDE}, sit side by side in the middle behind a low table with bread, olives and figs; round them sit and stand {GUESTS}, glad, with clay cups. Wide view.",
  "The guests turn to one another gladly with closed lips; the bride and the bridegroom look at each other. The lamps burn quietly." + SAME)
S('D01c', '2:1', 'T', ['MARY_M'], "In {YARD}: {MARY_M}, stands among a few women guests in the background and watches over the feast with attentive eyes, her hands folded. Medium view, she is nearest to us.",
  "She stands with folded hands and her eyes move over the feast; the women behind her talk quietly." + SHUT + SAME)
S('D02a', '2:2', 'T', ['JESUS', 'ANDREW', 'PETER', 'PHILIP', 'NATHANAEL'], "In {YARD}: at a low table sit on mats, from left to right, {ANDREW}, {PETER}, then {JESUS}, in the middle, then {PHILIP}, and {NATHANAEL}, with bread and clay cups before them. Exactly five men. {NOHALO}. {YARDBG}. Medium-wide view.",
  "The five men sit at the table; the man in the middle breaks his bread quietly; the others look at him gladly with closed lips. Exactly five men from beginning to end." + SAME)
S('D03a', '2:3', 'T', [], "Close view: two hands of a servant in grey-brown wool sleeves hold a big clay wine jug quite upside down over a clay cup, and not a drop comes out: it is empty. {HANDS}. {YARDBG}.",
  "The hands hold the jug still, upside down; nothing comes out of it, not a drop." + SAME)
S('D03b', '2:3', 'T', [], "At the edge of the feast two of {SERVANTS}, stand by empty wine jugs lying on their sides and look at each other in dismay. {TWO}. {YARDBG}. Medium view.",
  "The two servants look at each other in dismay; one slowly shakes his head." + SHUT + SAME)
S('D03c', '2:3', 'T', ['MARY_M', 'JESUS'], "{MARY_M}, bends down on the left to {JESUS}, who sits at a low table on the right, and speaks quietly close to his ear. {TWO}. {NOHALO}. {YARDBG}. Medium view.",
  "The woman says a few quiet words; the man in the cream mantle listens, his mouth closed." + LIPS + SAME)
S('D04a', '2:4', 'T', ['JESUS'], "Close view of {JESUS}, by warm lamplight, looking up at someone standing outside the picture on the left, grave and gentle. {ONE}. {NOHALO}. {YARDBG}.",
  "He speaks a few grave, gentle words." + LIPS + EYES + SAME)
S('D04b', '2:4', 'T', ['MARY_M'], "Close view of {MARY_M}, by warm lamplight, listening, her calm face thoughtful and trusting, looking down at someone outside the picture on the right. {ONE} . {NOHALO}. {YARDBG}.",
  "She listens and slowly nods once." + SHUT + SAME)
S('D05a', '2:5', 'T', ['MARY_M'], "{MARY_M}, stands on the left and speaks to three of {SERVANTS}, who stand before her on the right, and points with her open hand toward someone outside the picture on the left. {FOUR}: one woman and three men. {YARDBG}. Medium view.",
  "The woman speaks quietly, her open hand held out; the three servants listen and look where she points." + LIPS + SAME)
S('D06a', '2:6', 'T', [], "By the wall of a courtyard stand {JARS}: count them from left to right, one, two, three, four, five, six, and no more. {NOPEOPLE}. {NOWRITE}. Lamplight. Wide view straight from the front.",
  "Nothing moves; the lamplight lies still on the six stone jars.")
S('D06b', '2:6', 'I', [], "Close view: an old Jewish man's hands are held over a clay basin and a second pair of hands holds a small stone cup above them, washing before the meal; clear water lies in the basin. {HANDS}. {YARDBG}.",
  "The hands hold still over the basin; nothing pours and nothing splashes.")
S('D07a', '2:7', 'T', ['JESUS'], "By a limestone wall in the courtyard: {JESUS}, stands on the left beside the first of a row of big stone water jars and speaks to two of {SERVANTS}, who stand on the right with empty wooden buckets. {THREE}: three men. {NOHALO}. Medium-wide view.",
  "The man in the cream mantle speaks quietly and holds one open hand toward the jars; the two servants listen." + LIPS + MANT + SAME)
S('D07b', '2:7', 'T', [], "At a village well at dusk three of {SERVANTS}, lift dripping wooden buckets and set off with full buckets toward a house with lamps. {THREE}: three men. Medium-wide view.",
  "The three men stand with the full buckets and take one slow step toward the house. The water stays in the buckets." + SHUT + SAME)
S('D07c', '2:7', 'T', [], "Close view from above into a big, wide jar of pale limestone, filled to the very brim with clear water in which lamplight is reflected. No people, no hands.",
  "The clear water lies still and full to the brim, trembling only very slightly. Its colour does not change.")
S('D08a', '2:8', 'T', ['JESUS'], "By the row of big stone jars: {JESUS}, stands on the left, calm, and points with his open hand to the nearest jar; one of {SERVANTS}, bends over it on the right with a clay jug in his hand. {TWO}. {NOHALO}. Medium view.",
  "The man in the cream mantle speaks a few quiet words, his open hand held still; the servant dips the jug into the jar and holds it there." + LIPS + MANT + SAME)
S('D08b', '2:8', 'T', [], "Close view: the hands of a servant in grey-brown wool sleeves lift a clay jug out of a big stone jar, and the jug is brim-full of {WINE}. {HANDS}. Lamplight.",
  "The hands hold the full jug still above the stone jar. The dark-red wine trembles a little and nothing pours or drips.")
S('D09a', '2:9', 'T', [], "At the head table: {MASTER}, sits in the middle with a clay cup of dark wine at his lips, tasting it, his eyebrows raised in surprise; at his side stands one of {SERVANTS}, with the clay jug, watching him. {TWO}. {YARDBG}. Medium view.",
  "The stout man tastes, slowly lowers the cup a little and looks into it, surprised; the servant watches." + SHUT + SAME)
S('D09b', '2:9', 'T', [], "Close view of two of {SERVANTS}, side by side by the stone jars, staring at each other wide-eyed: they alone know. {TWO}. {YARDBG}.",
  "The two servants look at each other, astonished; one slowly looks down at the jug in his hands." + SHUT + SAME)
S('D10a', '2:10', 'T', [], "A little aside from the tables: {MASTER}, on the left, with a clay cup in one hand and his other hand on the arm of {BRIDEGROOM}, on the right, praises him; the bridegroom looks at him, puzzled. {TWO}. {YARDBG}. Medium view.",
  "The stout man speaks warmly and quietly, the cup held still; the bridegroom listens, puzzled, his mouth closed." + LIPS + SAME)
S('D10b', '2:10', 'T', [], "In {YARD}: {GUESTS}, hold out clay cups to a servant who carries a jug of {WINE}, and the feast is glad again. Wide view in warm lamplight.",
  "The guests hold their cups and turn to one another gladly with closed lips; the servant stands holding the jug upright. Nothing pours." + SAME)
S('D11a', '2:11', 'T', ['JESUS'], "At the quiet edge of the feast: {JESUS}, stands alone by the row of big stone jars, in the shadow, and looks toward the lamplit guests, unnoticed. {ONE} near us. {NOHALO}. Medium-wide view.",
  "He stands still in the shadow and looks toward the lights; the far guests move a little." + SHUT + MANT + SAME)
S('D11b', '2:11', 'T', ['PETER', 'ANDREW', 'PHILIP', 'NATHANAEL'], "Close group by lamplight: {PETER}, holds a clay cup and stares past us at someone outside the picture, and beside him {ANDREW}, {PHILIP}, and {NATHANAEL}, look the same way, awed, beginning to believe. {FOUR}: four men. {NOHALO}. {YARDBG}.",
  "The four men gaze the same way, awed, and breathe slowly. Exactly four men from beginning to end." + SHUT + SAME)
S('D12a', '2:12', 'T', ['JESUS', 'MARY_M'], "On a path down through green hills to a wide blue lake: {JESUS}, and beside him {MARY_M}, walk in front, and behind them follow {BROTHERS}, and a few disciples with staffs and bundles. By the lake lies {CAPER}. {TASSEL}. Wide view.",
  "They walk slowly on along the path in the direction they already face." + SHUT + MANT + AIR + SAME)
# ============ 2:13-22 the temple
S('D13a', '2:13', 'T', ['JESUS'], "On a road that climbs toward {JERUS}: {JESUS}, walks among {PILGRIMS}, in clear spring light. {TASSEL}. Wide view.",
  "The pilgrims walk slowly on up the road in the direction they already face." + SHUT + MANT + AIR + SAME)
S('D14a', '2:14', 'T', [], "{COURTB}, crowded like a market: brown cattle and white sheep in rope pens, {SELLERS}, with cages of doves, {CHANGERS}, and a crowd of buyers. Very wide view from above.",
  "The crowd and the animals move a little in their places." + AIR + SAME)
S('D14b', '2:14', 'T', [], "In the colonnade: two of {CHANGERS}, count coins into the hand of a poor Jewish pilgrim in a brown mantle who stands before the table. {THREE}: three men. {COURTBG}. {NOWRITE}. Medium view.",
  "The money changer lays one coin on the table and looks up; the pilgrim waits. The heaps of coins stay as they are." + SHUT + SAME)
S('D14c', '2:14', 'T', ['JESUS'], "{JESUS}, stands still in the middle of {COURTB}, and looks round at the noisy trade on every side, his face full of grief and rising anger. {TASSEL}. {NOHALO}. Medium view, the crowd behind him out of focus.",
  "He stands quite still and only his eyes move over the market; the crowd behind him moves a little." + SHUT + MANT + SAME)
S('D15a', '2:15', 'T', [], "Close view: a working man's strong olive-brown hands coming from undyed wool sleeves knot a few plain twisted rush cords together. {HANDS}. {COURTBG}.",
  "The hands draw the knot tight and hold the cords. Two hands only.")
S('D15b', '2:15', 'T', ['JESUS'], "In {COURTB}: {JESUS}, strides forward from the left, {WHIP}, raised in his right hand, his left arm stretched out; before him cattle and sheep hurry away to the right and {SELLERS}, draw back with raised hands. {TASSEL}. {NOHURT}. {NOHALO}. Wide view.",
  "The sheep and cattle hurry on to the right in the direction they already face; the man in the cream mantle stands with his arm stretched out and points the way. The cords hang still. Nobody is struck." + MANT + AIR)
S('D15c', '2:15', 'T', [], "Sheep and brown cattle run out through a wide, plain, square stone gateway of the temple courts into the daylight, a few men hurrying after them. {NOHURT}. No arches. Medium-wide view.",
  "The animals run on out through the gateway, away from us." + AIR + SAME)
S('D15d', '2:15', 'T', ['JESUS'], "In the colonnade: {JESUS}, on the left, with both hands on the edge of a low wooden table that he has just tipped over; coins lie scattered over the paving, and two of {CHANGERS}, on the right, have started back from their stools. {THREE}: three men. {NOHALO}. {COURTBG}. Medium view.",
  "The man in the cream mantle holds the edge of the tipped table; the two men on the right shrink back. The coins lie still on the ground and none flies through the air." + SHUT + MANT + SAME)
S('D15e', '2:15', 'T', [], "Close view of the paved floor of a temple court: overturned low wooden tables, fallen stools and a great many plain silver and bronze coins scattered over pale stone in sunlight. {NOPEOPLE}. {NOWRITE}.",
  "Nothing moves; the coins lie still on the stones in the sunlight.")
S('D16a', '2:16', 'T', ['JESUS'], "{JESUS}, stands on the left and points with outstretched arm toward the way out; before him on the right two of {SELLERS}, pick up their willow cages of living grey-brown doves. {THREE}: three men. {NOHALO}. {COURTBG}. Medium view.",
  "The man in the cream mantle speaks firmly, his arm held out; the two sellers lift their cages. The doves stay in the cages." + LIPS + MANT + SAME)
S('D16b', '2:16', 'T', ['JESUS'], "Close view of {JESUS}, in the temple court, his face burning with holy zeal and grief, speaking. {ONE}. {NOHALO}. {COURTBG}.",
  "He speaks a few firm words, low and burning." + LIPS + EYES + SAME)
S('D17a', '2:17', 'T', ['PETER', 'ANDREW', 'PHILIP', 'NATHANAEL'], "By a square white pillar: {NATHANAEL}, in the middle, speaks low to {PETER}, {ANDREW}, and {PHILIP}, as something written comes back to them; all look toward someone outside the picture on the left. {FOUR}: four men. {COURTBG}. Medium view.",
  "The man in the striped tunic says a few low words; the three others look past us and listen. Exactly four men from beginning to end." + LIPS + SAME)
S('D18a', '2:18', 'T', ['JESUS'], "In {COURTB}: {LEADERS}, about six of them, stand on the right and question {JESUS}, who stands alone on the left among overturned tables; the foremost, a tall man with a grey beard, holds out his open hand, demanding. {TASSEL}. {NOHALO}. Medium-wide view.",
  "The foremost leader speaks sternly, his open hand held out; the man in the cream mantle stands still and listens, his mouth closed." + LIPS + MANT + SAME)
S('D19a', '2:19', 'T', ['JESUS'], "{JESUS}, stands upright in the temple court, his hand laid on his own chest, and speaks quietly; far behind him, out of focus, rises the tall, plain, square white front of the sanctuary. {ONE}. {NOHALO}. Medium view.",
  "He speaks a few quiet words, his hand resting still on his chest." + LIPS + MANT + EYES + SAME)
S('D20a', '2:20', 'T', [], "Close view of {LEADERS}: three of them side by side, the one in the middle, with a grey beard, speaking in scornful disbelief one open hand held out behind him; the others exchange glances. {THREE}: three men. {COURTBG}.",
  "The man in the middle speaks with raised eyebrows; the two others look at each other." + LIPS + SAME)
S('D20b', '2:20', 'T', [], "The temple of Jerusalem in the time of Herod seen from below: huge blocks of white limestone, wooden scaffolding and ladders on one unfinished colonnade, and Jewish stonemasons in plain brown tunics dressing a great stone; the tall, plain, square white sanctuary with gold trim rises beyond. No domes, no crosses, no statues. {NOWRITE}. Wide view.",
  "The masons work slowly in their places." + AIR + SAME)
S('D21a', '2:21', 'T', ['JESUS'], "Close view of {JESUS}, in quiet light, looking down, his open hand on his chest; behind him, faint and out of focus, the square white front of the temple. {ONE}. {NOHALO}.",
  "He stands still with his hand on his chest and breathes slowly." + SHUT + EYES + SAME)
S('D22a', '2:22', 'T', [], "{TOMB}. {NOPEOPLE}. {FORMLESS}. {IMAGINED}. No cross anywhere. Medium-wide view.",
  "Nothing moves; the soft dawn light lies still on the stone and on the folded linen." + LIGHT)
S('D22b', '2:22', 'T', ['PETER', 'ANDREW', 'PHILIP', 'NATHANAEL'], "Scene {UPROOM}: round a low table sit {PETER}, {ANDREW}, {PHILIP}, and {NATHANAEL}, and Peter, leaning forward with one hand lifted, has just remembered a word; the others look at him with dawning understanding. {FOUR}: four men. {IMAGINED}. Medium view.",
  "The broad man speaks quietly with one hand lifted; the three others look at him and one slowly nods. Exactly four men from beginning to end." + LIPS + SAME)
S('D22c', '2:22', 'I', ['PETER'], "Close view of {PETER}, by lamplight, his eyes wet and shining with faith, one hand on a closed parchment scroll. {ONE}. {NOHALO}. {NOWRITE}. Behind him there is only a whitewashed wall in shadow.",
  "He looks ahead, breathes in slowly and lays his hand flat on the scroll. His face stays exactly as it is painted." + SHUT + EYES + SAME)

SPK = {(1, 36): 'JB', (1, 38): ['JS', 'DI', 'DI'], (1, 39): 'JS', (1, 41): 'AD', (1, 42): 'JS', (1, 43): 'JS', (1, 45): 'PH', (1, 46): ['NA', 'PH'], (1, 47): 'JS', (1, 48): ['NA', 'JS'], (1, 49): 'NA', (1, 50): 'JS', (1, 51): 'JS',
       (2, 3): 'M', (2, 4): 'JS', (2, 5): 'M', (2, 7): 'JS', (2, 8): 'JS', (2, 10): 'MB', (2, 16): 'JS', (2, 17): 'N', (2, 18): 'LE', (2, 19): 'JS', (2, 20): 'LE'}
beats, nw = [], 0
for c, rng in ((1, range(35, 52)), (2, range(1, 23))):
    for v in rng:
        txt = bsb.verse('JHN', c, v); segs, n, inq = [], 0, False; sp = SPK.get((c, v), [])
        for part in re.split('([“”])', txt):
            if part == '“': inq = True
            elif part == '”': inq = False; n += 1
            elif part.strip():
                who = (sp if isinstance(sp, str) else sp[min(n, len(sp) - 1)]) if inq else 'N'
                segs.append({'sp': who, 'text': part.strip()})
        assert not inq, (c, v)
        assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', txt).split(), (c, v)
        nw += len(' '.join(s['text'] for s in segs).split())
        beats.append({'id': f'b{c}_{v:02d}', 'ref': {'book': 'JHN', 'ch': c, 'v': [v, v]}, 'segs': segs})
NOTES = [
 "Text: John 1:35-51 and 2:1-22 in full as listed in the spine, one beat per verse, cut from the BSB text by program with a check that every word is spoken. Read verse by verse in the local snapshot; no slips found. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology.",
 "2:13-22: John places a cleansing of the temple at this first Passover; Matthew, Mark and Luke tell one in the last week (s08e06c). Both are shown where the text puts them; whether it is one event or two is not decided.",
 "Speakers: N narrator, JS Jesus, JB John the Baptist, DI the two disciples, AD Andrew, PH Philip, NA Nathanael, M the mother of Jesus, MB the master of the banquet, LE the leaders (BSB 'the Jews', 2:18 and 2:20). The written word in 2:17 stays with the narrator.",
 "Still ids: C = John 1, D = John 2, then verse and letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized, REF character sheet (not used in the film, no clip).",
 "New sheets for the season: PETER, ANDREW, JOHN_Z, JAMES_Z, PHILIP, NATHANAEL, MARY_M. The Gospels describe none of them: faces, ages and clothes are I. James and John, the sons of Zebedee, are not named in this passage and are not shown.",
 "1:35-40 the second disciple is not named by the text: he is painted only from behind and is not identified with John.",
 "1:36 the lamb is a picture of the words 'Lamb of God', nothing more. 1:42 Simon and the rock (Cephas, Peter). 1:51 the angels are men in shining robes without wings, as in the other units.",
 "2:4 is spoken as written and not softened or explained; Jesus's face is grave and gentle (I). 2:6 exactly six stone jars. 2:9 the change itself is not shown: clear water to the brim, then a jug of wine.",
 "2:12 'His mother and brothers': four brothers as in Mark 6:3 (I); how they were related is not discussed. 2:15 the whip of cords is held, nobody and no animal is struck.",
 "2:18, 2:20 'the Jews' are the leaders of the temple; Jesus, his disciples, the sellers and the crowd are Jews as well and are painted so. 2:20 scaffolding on the temple is I from 'forty-six years'.",
 "2:19-22 'the temple of His body': hand on his chest, then an open, empty tomb and the disciples remembering later (told in 2:22 itself)."]
ep = {"id": U, "title": "Come and See", "passage": "John 1:35-51; 2:1-22", "translation": a1['translation'], "takes": 3, "style": a1['style'], "characters": C, "blocks": B,
      "voices": {"JS": C['JESUS']['voice'], "JB": C['BAPTIST'].get('voice') or "am_fenrir", "DI": "am_eric", "AD": "am_eric", "PH": "am_puck 1", "NA": "bm_lewis 1", "M": "af_heart -1", "MB": "bm_fable", "LE": "bm_daniel"},
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": old.get('selects', {}), "cues": {},
      "card_title": "Come and See", "card_notes": ["Every spoken word is Scripture: John 1:35–2:22, complete.", "The imagery is artistic interpretation."], "notes": NOTES}
for s in stills:
    ks = re.findall(r'\{(\w+)\}', s['prompt']); left = [k for k in ks if k not in C and k not in B]; assert not left, (s['id'], left)
    if s['tag'] != 'REF': assert {k for k in ks if k in C} == set(s['refs']), (s['id'], s['refs'])
extra = f'episodes/{U}/retakes.json'      # clip retakes: {"old clip id": {"id": new, "prompt": ...}}
if os.path.exists(extra):
    R = json.load(open(extra))
    for c in clips:
        if c['id'] in R: c.update(R[c['id']])
json.dump(ep, open(P, 'w'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', nw, 'words', len(beats), 'beats')
