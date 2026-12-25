#!/usr/bin/env python3
"""Builds episodes/s09e03a/episode.json (Acts 13-14). Run from the repo root.
Paul's speech in 13:16-41 retells the story of Israel and of Jesus: it is carried mostly by pictures already banked (list "reuse", fetched at assembly by pipeline/reuse.py)."""
import sys; sys.path.insert(0, 'pipeline')
import author, os; from author import *
ID = 's09e03a'; a = L('s08e01a'); q = L('s09e01b'); d = L('s09e01d'); p = L('s09e01a'); e7 = L('s09e01e')
g = L('s09e02c')
C = {'MARK': L('s09e02d')['characters']['MARK'], 'BARNABAS': q['characters']['BARNABAS'], 'SAUL_T': e7['characters']['SAUL_T']}
C['PAUL'] = {"name": "Paul", "ref": "refs/REF-PAUL.jpg", "voice": "bm_george 1",
  "desc": "Paul, a Jewish man of about forty-five, rather short and compact, with weathered olive skin, a strong, narrow, lined face with a high forehead, joined thick black brows, a long, slightly hooked nose and piercing dark-brown eyes, short, straight black hair greying at the sides and receded far back from the forehead, and a full, pointed black beard with grey in it, wearing an ankle-length tunic of plain dark-grey wool with a brown leather belt, a worn travelling mantle of deep plum-brown wool and leather sandals"}
C['ELYMAS'] = {"name": "Elymas the sorcerer", "ref": "refs/REF-ELYMAS.jpg", "voice": "bm_fable",
  "desc": "Elymas, a sorcerer of about fifty-five, a stout, soft-bodied man with sallow olive skin, a broad, fleshy face with drooping cheeks, a small, pinched mouth, a flat nose and small, black, darting eyes, a shaved head under a tall, wound cap of dark-green cloth and a long, thin grey beard, wearing a wide, ankle-length robe of dark bottle-green wool with a black-and-yellow sash and a small leather pouch on a cord round his neck"}
C['SERGIUS'] = {"name": "Sergius Paulus the proconsul", "ref": "refs/REF-SERGIUS-PAULUS.jpg", "voice": "bm_daniel 1",
  "desc": "Sergius Paulus, the Roman proconsul of Cyprus, a tall, spare, thoughtful man of about fifty with fair, slightly tanned skin, a clean-shaven, fine-boned, oblong face with a broad brow, a straight nose and attentive grey-blue eyes, short, neatly combed light-brown hair greying at the temples, wearing a long white wool tunic with two narrow purple stripes and a large, plain white wool toga folded over his left shoulder"}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE']}
B['EMPTYH'] = p['blocks']['EMPTYH']
B.update({
 "ANTROOM": g['blocks']['AHOUSE'],
 "ANTBG": "Behind there is only a smooth, plain wall of pale ochre plaster, out of focus",
 "CHURCHA": g['blocks']['CHURCHA'],
 "SIMEON_N": "Simeon called Niger, a dark-skinned African man of about fifty with a short, grizzled beard in a sand-coloured tunic",
 "LUCIUS": "Lucius of Cyrene, a slim, brown-skinned North African man of about forty with short, curly hair and a thin moustache and beard in a blue tunic",
 "MANAEN": "Manaen, a well-groomed Jewish man of about sixty with a trimmed white beard in a fine, dark-red mantle",
 "SHIP": "a sturdy wooden trading ship of the ancient world with one mast, one big, square, plain cream sail and two steering oars at the stern; no rows of oars, no flags, no figures on the sail",
 "SYNP": "the main room of a synagogue in a Greek-speaking city, with plain whitewashed walls, stone benches along three sides and four plain wooden posts under a beamed ceiling, in soft daylight; no pictures, no statues, no signs",
 "SYNPBG": "Behind there is only a plain whitewashed wall in soft daylight, out of focus",
 "LISTEN": "Jewish men with trimmed beards in long tunics and tasselled mantles, and behind them Greek men, clean-shaven, in white and light-coloured mantles, with women in head shawls at the side",
 "PHALLC": "a reception hall in the governor's house at Paphos, with plain, smooth walls in dull red and cream, a floor of plain stone slabs and one high-backed wooden chair on a low step; no statues, no pictures, no writing",
 "PHCBG": "Behind there is only a plain wall in dull red plaster, out of focus",
 "CITYP": "the city of Antioch in Pisidia on a high, green plain below a long range of snowy blue mountains, with straight streets of plain, flat- and low-tiled-roofed stone houses inside a plain wall; no domes, no towers",
 "MROAD": "a steep, stony mountain road between grey limestone cliffs and dark pine trees, under a wide, cloudy sky; no buildings",
 "SQUARE": "an open, paved square between plain, two-storey houses of pale stone with tiled roofs, in clear daylight; no statues, no arches, no signs",
 "SQBG": "Behind there is only a plain, pale stone house wall in daylight, out of focus",
 "GREEKS": "townspeople of Asia Minor, men clean-shaven or with short beards, women with their hair pinned up, in tunics and mantles of cream, ochre, green, blue and rose wool",
 "OPPA": "four well-dressed, angry Jewish elders with trimmed grey beards in long brown, blue and grey tasselled mantles",
 "LYSTRA": "Lystra, a small country town of plain mud-brick and rough stone houses with flat roofs on a wide, treeless, grassy plateau, with one lonely, dark mountain far behind; no towers",
 "LYSQ": "the open, unpaved market place of Lystra between plain, low houses of mud brick and rough stone, in clear daylight; no arches, no statues",
 "LYSBG": "Behind there is only a plain mud-brick house wall in daylight, out of focus",
 "LYCA": "Lycaonian country people of the Anatolian highlands, men, women and children with light olive, sun-tanned skin and straight brown or black hair, in rough wool tunics, shaggy brown and grey cloaks and felt caps",
 "LAMEL": "a thin man of about thirty with short, straw-brown hair and a sparse beard in a patched, grey-green tunic that reaches to his shins",
 "PRIESTZ": "the priest of Zeus, a tall old man with long white hair and a white beard in a long white robe with a green wreath of leaves on his head",
 "BULLS": "exactly two big, white, living bulls with garlands of green leaves and white flowers round their necks",
 "GRAVE": "Every face is serious; every mouth is closed; nobody smiles and nobody looks at the viewer",
})
VO = {"G": "bm_george -2", "PL": "bm_george 1", "SR": "bm_daniel", "CR": "am_eric"}
SP = {('ACT', 13, 2): 'G', ('ACT', 13, 10): 'PL', ('ACT', 13, 11): 'PL', ('ACT', 13, 15): 'SR', **{('ACT', 13, v): 'PL' for v in range(16, 42)}, ('ACT', 13, 46): 'PL', ('ACT', 13, 47): 'PL',
      ('ACT', 14, 10): 'PL', ('ACT', 14, 11): 'CR', **{('ACT', 14, v): 'PL' for v in (15, 16, 17, 22)}}
beats([('ACT', 13, 1, 52), ('ACT', 14, 1, 28)], SP)
for b in author._beats:      # 13:21 is misprinted in the BSB snapshot ('who rules forty years'): the clause is left out, never corrected
    if b['id'] == 'bact13_21': s = b['segs'][-1]; assert s['text'].endswith(', who rules forty years.'), s; s['text'] = s['text'][:-len(' who rules forty years.')]
_reuse = []
def R(v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit; the take is read from that unit's selects
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['v'] == v); _reuse.append({"id": f"R{v:02d}{'abcdef'[n]}", "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN + " No one new enters from any side. Nobody smiles and no teeth show."

REF('REF-PAUL', "Character reference sheet of the same man seventeen years older, {PAUL}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. Clearly middle-aged: deep lines on his forehead and beside his mouth, grey in his hair and beard. One person only, shown twice. His hands are empty, his lips are closed. {SHEETBG}.", ['SAUL_T'])
REF('REF-ELYMAS', "Character reference sheet of {ELYMAS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty, his lips are closed. {SHEETBG}.")
REF('REF-SERGIUS-PAULUS', "Character reference sheet of {SERGIUS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty, his lips are closed. {SHEETBG}.")

# ===== A: 13:1-12 sent out; Cyprus
S('A01a', "In {ANTROOM}: exactly five men sit side by side on mats and face us, from left to right {BARNABAS}, then {SIMEON_N}, then {LUCIUS}, then {MANAEN}, and at the right end {PAUL}. {NOSMILE}. {EMPTYH}. Medium-wide view.",
  "The five men sit still and breathe; one turns his eyes to his neighbour. Exactly five men from beginning to end." + FR)
S('A02a', "In {ANTROOM}: about twenty men and women of Antioch, bearded Jews, clean-shaven Greeks and dark-skinned North Africans, kneel close together in prayer with open hands and lifted faces; an empty table with an empty bowl stands at the wall. Dim early daylight. {FORMLESS}. {NOHALO}. Wide view.",
  "The people kneel still and pray, each in the posture he is painted in. The light stays exactly as it is painted." + FR)
S('A02b', "Close view of {SIMEON_N}, his eyes lifted, listening inwardly, deeply stirred, his lips closed. {ONE}. {ANTBG}.",
  "He stands quite still like a portrait and listens. No light appears." + EYES + FR, 'I')
S('A03a', "In {ANTROOM}: {BARNABAS}, on the left, and {PAUL}, on the right, kneel side by side with bowed heads; behind them stand {SIMEON_N}, {LUCIUS}, and {MANAEN}, and lay their hands on their heads and shoulders. Exactly five men. {NOHALO}. Medium view.",
  "The three standing men keep their hands where they are painted and pray quietly; the kneeling men do not move. No light grows. Exactly five men." + FR)
S('A04a', "At a stone quay of a harbour in Syria {BARNABAS}, {PAUL}, and {MARK}, seen from behind, go up a plank onto {SHIP}. {THREE}. Clear morning light. Wide view.",
  "The three walk one slow step up the plank, seen from behind. The ship and the water are a still painting. Exactly three people." + SKY)
P('A04b', "{EMPTY}. {SHIP}, small and alone on a wide, dark-blue sea; ahead on the horizon lies the long, blue, mountainous line of an island. Very wide view from above.")
S('A05a', "In {SYNP}: {PAUL}, stands in the middle and speaks, {BARNABAS}, stands beside him, and {MARK}, sits at the side with a closed scroll on his knees; {LISTEN}, listen on the benches. Wide view.",
  "Paul speaks with one open hand; the others sit still and listen." + LIPS + FR)
S('A06a', "Seen from the side, {PAUL}, {BARNABAS}, and {MARK}, walk along a coast road above a bright blue sea, between low green shrubs. {THREE}. {NOSMILE}. Warm daylight. Wide view.",
  "The three walk steadily on in side view, in the direction they already face. The sea is a still painting. Exactly three people." + AIR + SKY)
S('A06b', "In {PHALLC}: {ELYMAS}, stands beside the high-backed chair and bends down to the ear of {SERGIUS}, who sits in it and listens doubtfully. {TWO}. Medium view.",
  "The man in green speaks low and holds his hands folded before him; the seated man listens with closed lips. Their faces stay a hand's breadth apart. Exactly two men." + LIPS + FR)
S('A07a', "Close view of {SERGIUS}, seated, attentive and open-minded, his chin resting on his hand, looking to the left at someone outside the picture. {ONE}. {PHCBG}.",
  "He sits quite still like a portrait and listens, looking to the left. His lips stay closed." + EYES + FR)
S('A07b', "In {PHALLC}: {PAUL}, and {BARNABAS}, stand on the left and speak to {SERGIUS}, who sits on the right in the high-backed chair and leans forward to them. {THREE}: three men. Medium-wide view.",
  "Paul speaks with one open hand; the other two keep their lips closed. Exactly three men." + LIPS + FR)
S('A08a', "In {PHALLC}: {ELYMAS}, has stepped between, both arms spread, his back to {SERGIUS}, on the right, and hisses at {PAUL}, on the left. {THREE}: three men. Medium view.",
  "The man in green speaks angrily, his arms still; the two others keep their lips closed. A clear gap stays between him and Paul. Exactly three men." + LIPS + FR)
S('A09a', "Very close view of the face of {PAUL}, his piercing eyes fixed on someone just left of us, unmoved and strong. {ONE}. {PHCBG}. {NOHALO}.",
  "He looks steadily at the same place and does not blink. His lips stay closed." + EYES + FR)
S('A10a', "{PAUL}, on the left, speaks with a stern, stretched-out hand to {ELYMAS}, on the right, who draws back his head, his hands at his chest. {TWO}. {PHCBG}. Medium view.",
  "Paul speaks sternly, his hand still; the other man's lips stay closed. A clear gap stays between them. Exactly two men." + LIPS + EYES + FR)
S('A11a', "In {PHALLC}: {ELYMAS}, alone in the middle of the floor, his eyes open but clouded a dull milky grey and sightless, his face full of fear, gropes with both outstretched hands before him in the empty air. The room is dim. The air is clear: no smoke, no mist, no glasses. {ONE}. Medium view.",
  "He stands on the same spot and feels the air before him with both hands, his eyes open and fixed on nothing. Exactly one man." + FR)
S('A11b', "In {PHALLC}: a frightened young servant in a plain cream tunic takes {ELYMAS}, by the hand, whose eyes are dull and sightless, and leads him toward a plain doorway on the right. {TWO}. Medium-wide view.",
  "The servant holds his hand and both take one slow, unsure step to the right. Exactly two men." + FR)
S('A12a', "In {PHALLC}: {SERGIUS}, has risen from his chair and stands, deeply astonished, one hand on his breast, looking at {PAUL}, and {BARNABAS}, who stand before him. {THREE}: three men. Medium view.",
  "The three men stand still; the tall man in white breathes deeply, his hand on his breast. Lips stay closed. Exactly three men." + FR)

# ===== B: 13:13-16 to Antioch in Pisidia
S('B13a', "At a small harbour below green mountains {MARK}, on the left, turns away with his bundle and looks back with a troubled face; on the right {PAUL}, and {BARNABAS}, stand and look after him, sad. {THREE}. Medium-wide view.",
  "The young man stands half turned away and looks back; the two others stand still. A wide gap stays between them. Exactly three people. Lips stay closed." + SKY + FR)
S('B14a', "{PAUL}, and {BARNABAS}, seen from behind and below, climb {MROAD}, going up and away from us, small below the cliffs. {TWO}. Wide view.",
  "The two climb slowly on, away from us, seen from behind the whole time. Exactly two men." + AIR + SKY)
P('B14b', "{EMPTY}. {CITYP}. Seen from a pass in clear morning light. Very wide view.")
S('B14c', "In {SYNP}: {PAUL}, and {BARNABAS}, dusty from the road, sit quietly side by side at the end of a bench among {LISTEN}, a head shawl over their shoulders. Medium view.",
  "All sit still and listen to someone outside the picture on the right. No one moves from his seat." + FR)
S('B15a', "In {SYNP}: an old, white-bearded leader of the synagogue, a big, closed scroll in his arms, stands on the right and speaks kindly toward someone on the left. {ONE}. {SYNPBG}. {NOWRITE}. Medium view.",
  "The old man speaks kindly, the closed scroll still in his arms. Exactly one man." + LIPS + FR)
S('B16a', "In {SYNP}: {PAUL}, has stood up in the middle of the room and lifts one hand for silence; {LISTEN}, on the benches turn their eyes to him. Wide view.",
  "He stands with lifted hand and begins to speak; the people look at him and sit still." + LIPS + FR)
S('B16b', "Close view of {PAUL}, speaking with calm fire. {ONE}. {SYNPBG}. {NOHALO}.",
  "He speaks steadily. His head stays as it is painted." + LIPS + EYES + FR)
# 13:17-37 the story so far: borrowed pictures
R(17, 's02e01c', 'E4'); R(17, 's03e01a', 'A07a'); R(17, 's03e02a', 'L37a')
R(18, 's03e02b', 'L21a'); R(18, 's03e02d', 'P01c')
R(19, 's03e02b', 'L11a')
R(20, 's05e01c', 'A03b'); R(20, 's05e01c', 'B10a')
R(21, 's05e01c', 'B05a'); R(21, 's05e01d', 'A08b')
R(22, 's05e02a', 'S11c'); R(22, 's05e02a', 'S13c'); R(22, 's05e03d', 'A09c')
R(23, 's08e01c', 'A07b')
R(24, 's08e02a', 'A01b'); R(24, 's08e02a', 'A06a')
R(25, 's08e02a', 'A02a'); R(25, 's08e02a', 'A14b')
S('B26a', "Close view of four listeners in {SYNP}: an old, white-bearded Jewish man, a Jewish woman in a brown head shawl, a clean-shaven Greek man of about forty in a white mantle and a young Greek woman of about thirty with pinned-up hair, all listening intently to someone on the left. {FOUR}. {SYNPBG}.",
  "The four listen and look only to the left; one breathes in deeply. Exactly four people. Lips stay closed." + FR)
R(27, 's08e07d', 'M01a'); R(28, 's08e07d', 'J39a'); R(28, 's08e07d', 'K05a')
R(29, 's08e07e', 'L46b'); R(29, 's08e08a', 'A02a')
R(30, 's08e08a', 'B05b')
R(31, 's08e08b', 'A36a'); R(31, 's08e08c', 'J15a')
S('B32a', "In {SYNP}: {PAUL}, speaks with both hands open toward the people on the benches, joy breaking through on his face, his lips just parted; {BARNABAS}, sits behind him and looks up at him. {TWO}. {SYNPBG}. Medium view.",
  "Paul speaks with joy, both hands held open and still; the man behind him listens with closed lips. Exactly two men." + LIPS + EYES + FR)
R(33, 's08e02a', 'A17a')
R(34, 's05e03d', 'A03b', 'I'); R(35, 's08e08a', 'B07a')
R(36, 's05e04f', 'A39b', 'I')
P('B36b', "{EMPTY}. A row of old, closed rock-cut tombs in a silent limestone hillside at dusk, dry grass before their sealed stone doors. {NOWRITE}. No crosses. Wide view.", 'I')
R(37, 's08e08a', 'A10a')
S('B38a', "Close view of {PAUL}, one hand on his own breast, speaking of what he himself has received, his eyes wet. {ONE}. {SYNPBG}. {NOHALO}.",
  "He speaks quietly, his hand resting on his breast; his face stays exactly as it is painted." + LIPS + EYES + FR)
P('B39a', "Close view: a heavy, rusty iron shackle lies open and broken on a stone floor in a patch of clear daylight. {NOPEOPLE}. {NOWRITE}.", 'I')
S('B40a', "In {SYNP}: {PAUL}, lifts one finger in warning, grave and pleading; in the foreground, seen from behind, heads of listeners. Medium view.",
  "He speaks gravely, his finger still; the listeners in the foreground do not move." + LIPS + EYES + FR)
S('B41a', "Close view of two finely dressed, bearded men on a bench who exchange a scornful look, one with raised brows. {TWO}. {SYNPBG}.",
  "The two exchange a look and sit still. Their lips stay closed. Exactly two men." + FR, 'I')

# ===== C: 13:42-52
S('C42a', "Before the plain door of the synagogue in {SQUARE}: people in light-coloured mantles surround {PAUL}, and {BARNABAS}, and speak to them eagerly with open hands. Medium-wide view.",
  "One of the people speaks eagerly; Paul listens, his lips closed. Everyone stays where he stands." + LIPS + FR)
S('C43a', "In a street of pale stone houses {PAUL}, and {BARNABAS}, walk toward us in the middle of about twelve men and women, Jews and Greeks, and talk with them. {EMPTYH}. Late golden light. Medium-wide view.",
  "The group stands and talks; Barnabas speaks with one open hand and the others listen. No one comes nearer." + LIPS + SKY + FR)
S('C44a', "{SQUARE}, filled from wall to wall with an immense crowd of {GREEKS}, more on the roofs and steps, all looking toward {PAUL}, small on a flight of steps at the far end. {EMPTYH}. Very wide view from above.",
  "The great crowd stands still and listens; the small man on the steps speaks." + SKY + FR)
S('C45a', "{OPPA}, stand together at the edge of the crowd and look at it, their faces dark with jealousy, one speaking behind his hand. {FOUR}: four men. {SQBG}. Medium view.",
  "One speaks low behind his hand; the three others look on with pressed lips. Exactly four men." + LIPS + FR)
S('C45b', "On the steps in {SQUARE}: one of {OPPA}, breaks in with a stretched-out arm and a loud contradiction; {PAUL}, stands on the right and waits, his hands at his sides. The three other elders stand behind the first. Medium view.",
  "The foremost elder speaks angrily, his arm still; Paul stands quietly with closed lips. A clear gap stays between them." + LIPS + FR)
S('C46a', "{PAUL}, and {BARNABAS}, stand side by side on the steps, upright and sad, and answer boldly; Paul's open hand points over the heads toward the crowd. {TWO}. {SQBG}. Medium view.",
  "Paul speaks boldly, his hand still; Barnabas stands beside him with closed lips. Exactly two men." + LIPS + EYES + FR)
P('C47a', "{EMPTY}. Night over a wide sea and far, dark coasts; along the horizon the first clear, pale golden light of morning. {FORMLESS}. No sun disc. Very wide view.", 'I')
S('C48a', "In {SQUARE}: {GREEKS}, of every age rejoice, some with hands lifted to the sky, some embracing, an old man on his knees with folded hands. {EMPTYH}. Medium-wide view.",
  "Each keeps the posture he is painted in; two hold each other close. Lips stay closed, no teeth show." + SKY + FR)
S('C49a', "On a country road between fields a clean-shaven young Greek man in a green tunic speaks with a lifted hand to four farm workers and their wives, who have put down their baskets. Exactly six people. Clear daylight. Medium view.",
  "The young man speaks, his hand lifted; the five others listen, standing still. Exactly six people." + LIPS + SKY + FR, 'I')
S('C50a', "In a rich, plain-walled room three elegant women of about fifty with pinned-up grey hair and fine, long mantles and two leading men of the city in white mantles listen with alarm to one of the elders, a grey-bearded man in a long blue tasselled mantle. Exactly six people. {GRAVE}. Medium view.",
  "The elder speaks low and urgently; the five others listen with closed lips. Exactly six people." + LIPS + FR)
S('C50b', "Before the gate of the city an angry group of men with raised, empty hands stands in the gateway; in front {PAUL}, and {BARNABAS}, with their bundles, their mantles torn, walk away from them toward us, calm. Medium-wide view.",
  "The men in the gateway stand and shout; Paul and Barnabas stand still in front with their bundles and look ahead. No one throws anything and no one touches them." + FR)
S('C51a', "Close view, low, at the side of a stony road: two pairs of a man's hands knock two worn leather sandals against each other over the ground, and a little pale dust falls from them. {HANDS}: exactly four hands, four sandals.",
  "The hands hold the sandals still against each other; a very little dust falls straight down. Exactly four hands.")
S('C52a', "In a plain house at evening {CHURCHA}, about ten of them, sit close together in lamplight round a low table with bread, and their faces are full of quiet joy, lips closed. {EMPTYH}. Medium view.",
  "They sit still and look at one another; one lays a hand on another's arm. The small lamp flame stays small." + FR)

# ===== D: 14:1-7 Iconium
S('D01a', "In a different, darker synagogue room with walls of brown stone: {PAUL}, speaks, {BARNABAS}, stands beside him, and a crowd of Jews and Greeks, sitting and standing close together, listens spellbound. Wide view.",
  "Paul speaks with one open hand; the people do not move." + LIPS + FR)
S('D02a', "In a narrow street two of {OPPA}, talk insistently, their heads close, with three clean-shaven Greek workmen, whose faces grow hard. Exactly five men. {GRAVE}. Medium view.",
  "One of the elders speaks low; the workmen listen with closed lips and frown. Exactly five men." + LIPS + FR)
S('D03a', "In a street of Iconium {BARNABAS}, kneels beside a blind old woman in a grey shawl, who has just opened her eyes and touches his face with her fingertips, seeing him; {PAUL}, stands behind them. {THREE}. Medium view.",
  "The old woman looks at the kneeling man, her fingertips resting on his cheek and staying there. Exactly three people. No light appears." + EYES + FR, 'I')
S('D04a', "A street seen from above, split by a wide, empty strip in the middle: on the left a crowd with angry faces, on the right a crowd that stands protectively before {PAUL}, and {BARNABAS}. {EMPTYH}. Wide view.",
  "The two crowds stand and call to one another; the empty strip between them stays empty. No one crosses it." + FR)
S('D05a', "At dusk behind a wall a group of men, among them one finely dressed ruler of the city, gathers fist-sized stones from the ground into the folds of their cloaks. Exactly six men. {GRAVE}. Medium view.",
  "The men hold the stones in their cloaks and look at one another. No one throws anything. Exactly six men." + FR)
S('D06a', "Night: a young bearded man in a brown tunic stands in a doorway, out of breath, and warns {PAUL}, and {BARNABAS}, who already take up their bundles. {THREE}: three men. One small lamp. Medium view.",
  "The young man speaks urgently; the two others hold their bundles and listen with closed lips. Exactly three men." + LIPS + FR)
S('D06b', "Seen from behind, {PAUL}, and {BARNABAS}, walk quickly away from us at daybreak over a wide, treeless, grassy plateau toward one lonely, dark mountain. {TWO}. Very wide view.",
  "The two walk on away from us, seen from behind the whole time. Exactly two men." + AIR + SKY)
S('D07a', "On the grassy plateau {PAUL}, sits on a stone among {LYCA}, shepherds with their families, about eight of them, and speaks to them, while their sheep graze far behind. Medium-wide view.",
  "Paul speaks with one open hand; the shepherds sit still and listen. The far sheep stay small and far away." + LIPS + SKY + FR)

# ===== E: 14:8-20 Lystra
S('E08a', "In {LYSQ}: {LAMEL}, sits on the ground against a mud-brick wall, his thin, crooked bare feet turned inward before him, his hands in his lap. {ONE}. Medium view.",
  "He sits still and looks up at someone outside the picture on the left. His feet do not move. Exactly one man." + FR)
S('E09a', "Close view of {LAMEL}, listening with parted lips and growing hope, his eyes on someone above him on the left. {ONE}. {LYSBG}.",
  "He listens without moving, his eyes on the same place." + EYES + FR)
S('E09b', "Close view of {PAUL}, who has stopped in the middle of his speech and looks intently down to the right. {ONE}. {LYSBG}. {NOHALO}.",
  "He looks steadily down to the right and does not move. His lips stay closed." + EYES + FR)
S('E10a', "In {LYSQ}: {PAUL}, on the left, calls out loudly with one arm raised; {LAMEL}, on the right, stands bolt upright on two straight, sound bare feet, his arms spread, astounded. {TWO} in front; {LYCA}, start back behind them. Medium-wide view.",
  "The man on the right stands upright on both feet with spread arms; Paul's arm stays raised. No one touches him." + LIPS + FR)
S('E11a', "In {LYSQ}: a crowd of {LYCA}, throws up its arms, points and shouts in wonder, their faces turned to the left. {EMPTYH}. Medium-wide view.",
  "The people call out and point to the left, each in the posture he is painted in. Everyone stays where he stands." + FR)
S('E12a', "In {LYSQ}: seen past the kneeling backs of the crowd {BARNABAS}, tall and broad, and {PAUL}, shorter, stand side by side and look at each other, bewildered. {TWO} stand. Medium view.",
  "The two standing men look at each other, not understanding; the kneeling people stay on their knees with their backs to us. Lips stay closed." + FR)
S('E13a', "Before the plain gate of Lystra: {PRIESTZ}, comes along with {BULLS}, led on ropes by two young men in white tunics with wreaths of leaves in their hands; people crowd behind them. Wide view.",
  "The priest and the two bulls stand before the gate; the bulls breathe quietly and do not lower their heads. Exactly two bulls." + SKY + FR)
P('E13b', "{EMPTY}. Just outside a small country town of mud-brick houses stands one small, plain, square stone temple with four smooth, simple pillars in front and an altar of stone blocks before it, on a wide grassy plain under a bright sky. {NOWRITE}. No statues. Wide view.", 'I')
S('E14a', "Close view of {BARNABAS}, horrified, tearing the neck of his sea-green tunic with both hands. {ONE}. {LYSBG}. His chest stays covered by a cream undertunic.",
  "He holds the torn edge of his tunic in both fists and breathes hard. The cloth tears no further. Exactly one man." + LIPS + FR)
S('E14b', "{PAUL}, on the left, and {BARNABAS}, on the right, both with torn tunic necks over cream undertunics, rush forward with both their own arms stretched out wide to the sides, palms open, to hold the people back; both cry out in horror, brows drawn up. It is these two men who stretch out their arms. Around them stand {LYCA}, startled, silent, every arm of the crowd hanging down at the side. Medium view.",
  "The two men call out with spread arms; the people round them stand still and stare. No one falls." + LIPS + FR)
S('E15a', "Close view of {PAUL}, the neck of his tunic torn over a cream undertunic, striking his own breast with his open hand: only a man. {ONE}. {LYSBG}.",
  "He speaks passionately, his open hand resting on his breast." + LIPS + EYES + FR)
R(65, 's01e01a', 'E8')
S('E15b', "{BARNABAS}, his tunic torn at the neck over a cream undertunic, points with one arm up to the open sky and speaks earnestly, without a smile, to an old Anatolian man with light olive skin and a grey beard and his old wife with light olive skin and a grey head shawl, both in shaggy cloaks. {THREE}. Medium view.",
  "He speaks and points upward, his arm still; the old couple look up. Exactly three people." + LIPS + SKY + FR)
P('E16a', "{EMPTY}. Many roads and paths run apart in all directions over a wide, dim, rolling land under evening clouds. Very wide view from above.", 'I')
P('E17a', "{EMPTY}. A soft grey curtain of rain moves over a broad plain of green young wheat; beyond it the sky is already bright. No rainbow-coloured light, only grey and pale gold. Very wide view.")
S('E17b', "At harvest time a Lycaonian farmer's family of five sits in a golden wheat field round a cloth with bread, cheese and grapes and eats together, glad. Exactly five people. No tools. Medium view.",
  "The family sits and eats quietly with closed lips; the mother breaks a piece of bread and holds it. Exactly five people." + SKY + FR)
S('E18a', "Before the gate of Lystra: {PRIESTZ}, stands with hanging arms beside {BULLS}, disappointed, while {PAUL}, stands in his way with both open hands held out before him. Medium-wide view.",
  "The two men face each other and stand still, a clear gap between them; the bulls stand quietly. Exactly two bulls." + FR)
S('E19a', "In {LYSQ}: three of {OPPA}, dusty from a journey, speak to a crowd of {LYCA}, whose faces have turned hostile, and point to the right, out of the picture. {EMPTYH}. Medium-wide view.",
  "One of the elders speaks loudly and points to the right; the people look to the right with hard faces and stay where they stand." + LIPS + FR)
S('E19b', "In {LYSQ}: {PAUL}, stands alone in the open middle with one arm lifted before his face; all round him at a distance stand angry men seen from behind, each with one arm drawn back behind his shoulder and a stone in his fist. No stone is in the air. Wide view.",
  "He stands with his arm before his face; the figures round him are a still painting. Nothing flies through the air and no one steps forward." + FR)
S('E19c', "Outside the town wall on bare, stony ground {PAUL}, lies on his side, still, with closed eyes, dust on his clothes and hair, stones lying round him; far behind men walk away toward the gate. No blood, no wounds. Wide view.",
  "He lies quite still on the ground. The small men far behind stay small and far away. Nothing else moves." + SKY + FR)
S('E20a', "On bare, stony ground outside the town: {BARNABAS}, a grey-haired woman in a brown shawl, and three young men and a girl of twelve kneel in a circle round {PAUL}, who lies on his side with closed eyes. Exactly seven people. {GRAVE}. Medium view.",
  "The people kneel still round the lying man; Barnabas holds his hand. Exactly seven people." + FR)
S('E20b', "On bare, stony ground outside the town: {PAUL}, dusty, one arm round the shoulders of {BARNABAS}, stands on his feet again and looks toward the town gate, exhausted and determined; the others look up at him in amazement. No blood. Medium view.",
  "He stands, leaning on the other's shoulders, and looks at the gate; he breathes deeply. The others stay on their knees. Lips stay closed." + FR)
S('E20c', "Early next morning {PAUL}, leaning on a plain, straight stick, and {BARNABAS}, who carries both bundles, walk away from us along a road over the plateau, seen from behind. {TWO}. Wide view.",
  "The two walk slowly on away from us, seen from behind the whole time. Exactly two men." + AIR + SKY)

# ===== F: 14:21-28 the way home
S('F21a', "In a courtyard in Derbe {PAUL}, on a low bench, teaches some twenty men, women and children, who sit on the ground before him. {EMPTYH}. Warm morning light. Medium-wide view.",
  "Paul speaks quietly; the people sit still and listen." + LIPS + FR)
S('F22a', "In a plain house at night {PAUL}, a healed scar on his brow, sits between {LAMEL}, and a grey-haired woman in a brown shawl and holds both their hands, speaking earnestly. {THREE}. Soft warm light comes from outside the picture: no lamp, no candle and no glass is seen. Behind them only a plain, dark wall. Medium view.",
  "He speaks earnestly and holds their hands from the first frame to the last; the two others listen with closed lips. Exactly three people." + LIPS + EYES + FR)
P('F22b', "{EMPTY}. A narrow, stony path climbs between thorn bushes, steep and hard, toward a wide, bright, open height in clear golden morning light. {FORMLESS}. No buildings. Wide view.", 'I')
S('F23a', "In a plain house {PAUL}, and {BARNABAS}, stand and lay their hands on the shoulders of three kneeling, grey-bearded men in brown, green and grey mantles, the elders of a church; men and women kneel behind them. {NOHALO}. Medium-wide view.",
  "Paul and Barnabas pray quietly, their hands resting where they are painted; all the others kneel still. No light grows." + FR)
S('F24a', "{PAUL}, and {BARNABAS}, small, come down {MROAD}, toward a hazy green coastal plain and the sea far below, seen from behind. {TWO}. Very wide view.",
  "The two walk slowly on downhill, away from us, seen from behind the whole time. Exactly two men." + AIR + SKY)
P('F26a', "{EMPTY}. {SHIP}, sails out of a small harbour below steep green cliffs into a wide, golden evening sea. Very wide view from above.")
S('F27a', "In {ANTROOM}: {CHURCHA}, about thirty of them, sit and stand close together round {PAUL}, and {BARNABAS}, who stand in the middle and tell their story, Barnabas with both arms wide open. {EMPTYH}. Warm light. Wide view.",
  "Barnabas speaks with open arms, held still; the people listen with shining eyes and stay where they are." + LIPS + FR)
P('F27b', "A plain wooden double door in a wall of pale ochre plaster stands wide open; through it bright, clear morning light falls into a dim room, and outside a road leads away over green country to the horizon. {NOPEOPLE}. {FORMLESS}. Medium view.")
S('F28a', "Evening on a flat house roof in Antioch: {PAUL}, {BARNABAS}, {SIMEON_N}, and {LUCIUS}, sit together on mats over bread and olives and talk quietly. {FOUR}: four men. Golden light over plain tiled roofs. Medium view.",
  "The four men sit and talk quietly; one breaks a piece of bread and holds it. Exactly four men." + LIPS + SKY + FR)

NOTES = [
 "Text: Acts 13:1-52 and 14:1-28, both chapters complete, one beat per verse, cut from the BSB by program (pipeline/author.py). 13:21: the local BSB snapshot misprints the last clause ('who rules forty years'); the clause is left out (ellipsis on screen), restore it if the snapshot is corrected.",
 "Speakers: N narrator; G the Holy Spirit (13:2, the voice used for God); PL Paul (also what he quotes in 13:22-41; also 13:46-47, spoken by both, and 14:15-17, 14:22); SR the synagogue leaders; CR the crowd at Lystra.",
 "REUSED ART: Paul retells the exodus, Samuel, Saul, David, John the Baptist and the Passion, so 13:17-37 is carried mostly by pictures and clips banked in earlier units. They are listed in 'reuse' (id R<verse>, R65a belongs to 14:15) and cost nothing. Before assembly run `python episodes/s09e03a/build_episode.py` once more (the takes are read from the source units' selects) and then `python pipeline/reuse.py episodes/s09e03a/episode.json`.",
 "Still ids: A = 13:1-12, B = 13:13-41, C = 13:42-52, D = 14:1-7, E = 14:8-20, F = 14:21-28, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. Lean unit (budget): things and places have no clip.",
 "New sheets: PAUL (Paul at about forty-five, derived from REF-SAUL-TARSUS; use him from Acts 13 to the end of Acts 21, an older stage for the last journeys can be derived), ELYMAS and SERGIUS (this unit only). The name changes in 13:9, the sheet from 13:1 on. John called Mark is the sheet of s09e02d; the house and the church of Antioch are the blocks of s09e02c.",
 "13:2 the Holy Spirit is not pictured. 13:11 the blindness is dull eyes and a grey dimness, no wound. 13:19 the conquest is only a view of the land. 13:29 'the tree' is the far view of the cross, black against the sky. 13:33 the voice at the Jordan stands for 'You are My Son', a choice; the Psalm is spoken without explanation. 13:48 'appointed for eternal life' is spoken as written.",
 "13:45, 13:50, 14:2 and 14:19 are told as written; the opponents are a few named kinds of men, always beside Jews who believe (13:43, 14:1), never a people as a whole: Paul, Barnabas and most of their first hearers are Jews too.",
 "14:3 one sign is painted (I). 14:12-13 the temple of Zeus is a small country temple without a statue; no animal is killed. 14:19 no stone is seen in the air, no blow, no blood; whether Paul had died is left as the text puts it ('presuming he was dead'). 14:23 how elders were appointed is not decided.",
]
finish(ID, "To the Ends of the Earth", "Acts 13-14", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 13 and 14, complete except one clause of 13:21.", "The imagery is artistic interpretation."], a['style'])
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(_reuse), 'reused pictures,', sum(1 for r in _reuse if r['clip']), 'with a clip')
