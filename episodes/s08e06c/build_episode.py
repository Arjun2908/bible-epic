#!/usr/bin/env python3
"""Builds episodes/s08e06c/episode.json (Mark 11:12-19; Matthew 21:33-46; 22:15-22, 34-40; Mark 12:41-44; Matthew 23:1-12, 37-39). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e06c'; a = L('s08e01a'); b = L('s08e02b'); p = L('s08e04a')
C = {'JESUS': a['characters']['JESUS'], **{k: b['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z']}}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'CROWD']}
B.update({k: b['blocks'][k] for k in ['EMPTY', 'FOUR', 'TASSEL', 'COURTB', 'COURTBG', 'CHANGERS', 'SELLERS', 'LEADERS', 'NOHURT', 'JERUS']}); B['PHARISEES'] = p['blocks']['PHARISEES']
B.update({
 "FIG": "one single wild-grown fig tree with a short, thick, pale-grey trunk, wide, low branches and large, deeply lobed green leaves",
 "SPRINGBG": "Behind there are only a dry, stony hillside and a pale morning sky, out of focus: no buildings",
 "NOFIGS": "Among the leaves there is no fruit at all, not one fig and not one flower: only green leaves",
 "VINEYARD": "a terraced vineyard on a sunny hillside, rows of low vines with broad green leaves, a wall of rough field stones all round it and one small, square, flat-roofed watchtower of field stones; no other buildings",
 "VINEBG": "Behind there are only rows of low green vines and a wall of rough field stones in clear daylight, out of focus: no other buildings",
 "OWNERV": "a dignified Jewish landowner of about sixty-five with olive-brown skin, a broad, kind, deeply lined face, thick white hair and a full, short-trimmed white beard, in an ankle-length tunic of deep olive-green wool with a wide woven belt and a dark-brown mantle",
 "SONV": "his son, a slender Jewish man of about twenty-five with olive-brown skin, an open, gentle face, short brown hair and a short brown beard, in an ankle-length tunic of fine light-blue wool and a mantle of pale saffron-yellow wool",
 "TENANTS": "tenant farmers, strong, sun-browned bearded men between thirty and fifty in sleeved knee-length tunics of dull red-brown, dark grey and mud-brown wool with rope belts",
 "SERVANTV": "a servant, a bearded man of about thirty in a knee-length sleeved tunic of plain cream-grey wool with a leather belt, an empty basket on his arm",
 "HERODIANS": "Herodians, short-bearded wealthy Jewish men of about forty in fine white tunics and wine-red mantles with short, oiled black hair",
 "STUDENTS": "young disciples of the Pharisees, bearded Jewish men of about twenty-five in pale wool tunics and dark-blue tasselled mantles",
 "LAWYERJ": "an expert in the law, a thoughtful Jewish man of about fifty with olive-brown skin, a long, clever face, a neat black beard with two grey streaks, a head cloth of dark-grey linen, an ankle-length brown wool tunic and a long, dark-green mantle with white tassels",
 "WIDOWT": "a poor Jewish widow of about sixty with olive-brown skin, a small, thin, wrinkled face with calm dark eyes, in a patched, ankle-length, long-sleeved dress of faded black wool and a worn dark-grey head shawl",
 "CHEST": "a row of plain, heavy wooden offering chests, each with a wide bronze funnel in its lid, along a white limestone wall",
 "DAY": "Clear forenoon light under a pale blue sky with a few thin clouds",
 "INDOOR": "The picture is wholly indoors, in a plain room with walls of smooth pale limestone and one small clay oil lamp: no window, no sky, no pictures, no writing",
 "CLOSED": "His hands hold nothing",
 "NOSHOW": "No blow falls, no wound, no blood and no weapon is seen",
})
VO = {"JS": b['voices']['JS'], "CP": "bm_george -1", "PD": "am_puck", "AE": "bm_daniel"}
JSV = {('MAT', 21, v): 'JS' for v in range(33, 45)}; JSV.update({('MAT', 22, v): 'JS' for v in (18, 19, 20, 37, 38, 39, 40)}); JSV.update({('MAT', 23, v): 'JS' for v in range(2, 40)})
SP = {('MRK', 11, 14): 'JS', ('MRK', 11, 17): 'JS', **JSV, ('MAT', 21, 41): 'CP', ('MAT', 22, 16): 'PD', ('MAT', 22, 17): 'PD', ('MAT', 22, 21): ['PD', 'JS'], ('MAT', 22, 36): 'AE', ('MRK', 12, 43): 'JS', ('MRK', 12, 44): 'JS'}
_v = author.bsb.verse                                            # Matthew 21:33 stands inside a speech opened in an earlier verse: mark it as open for the speaker split (the spoken text is unchanged and the gate checks it)
author.bsb.verse = lambda bk, ch, v: ('“' if (bk, ch, v) == ('MAT', 21, 33) else '') + _v(bk, ch, v)
beats([('MRK', 11, 12, 19), ('MAT', 21, 33, 46), ('MAT', 22, 15, 22), ('MAT', 22, 34, 40), ('MRK', 12, 41, 44), ('MAT', 23, 1, 12), ('MAT', 23, 37, 39)], SP)
author.bsb.verse = _v
def P(i, prompt, tag='T'): author._stills.append({"id": i, "tag": tag, "refs": None, "prompt": prompt})     # a picture that stays a picture: no clip (budget)

# ===== A: Mark 11:12-19 the fig tree and the temple
S('A12a', "On a stony country road in the early morning: {JESUS}, walks in front, and behind him walk {PETER}, {ANDREW}, and {JOHN_Z}. They come toward us, away from a small village of flat-roofed pale stone houses. {FOUR}: four men. {TASSEL}. {CLOSED}. Pale morning sky. Medium-wide view.",
  "The four men walk two slow steps in the direction they already face and stay the same size and fully in the picture. Exactly four men." + MANT + AIR + SKY)
S('A13a', "Seen from behind: {JESUS}, walks alone up a stony roadside slope toward {FIG}, which stands some way off, the only green thing on the dry hillside. {ONE}. Pale morning sky. Wide view.",
  "He walks slowly on toward the tree, seen from behind the whole time. The tree stays exactly as it is painted." + MANT + AIR + SKY)
S('A13b', "Close view: two strong olive-brown hands, coming from sleeves of undyed wool, part the large, lobed green leaves of a fig tree and find nothing. {HANDS}: exactly two hands. {NOFIGS}.",
  "The two hands hold the leaves apart and stay where they are; one finger moves a very little. No fruit is there and none appears. Exactly two hands.")
S('A14a', "{JESUS}, stands on the left before {FIG}, on the right, and speaks to it gravely, one open hand held out toward it. {ONE}. {NOFIGS}. Pale morning sky over a dry hillside. Medium view.",
  "He speaks a few grave words to the tree; his arm stays where it is. The tree and its leaves are a still painting." + LIPS + MANT + SKY)
S('A14b', "{PETER}, and {JOHN_Z}, stand on the road side by side and listen, astonished and grave, looking to the left at someone outside the picture. {TWO}. {SPRINGBG}. Medium-close view.",
  "The two men listen; Peter frowns slowly. Their mouths stay closed. Exactly two men." + SKY)
S('A15a', "{JESUS}, stands in the foreground on the left, seen half from behind, and looks at {COURTB}, crowded like a market: {CHANGERS}, {SELLERS}, with willow cages of grey-brown doves, and a crowd of buyers. {TASSEL}. {DAY}. Wide view.",
  "The man in the cream mantle stands still and looks. In the court people bend over the tables a little; everyone keeps his place." + MANT + SKY)
S('A15b', "In the colonnade: {JESUS}, on the left, has both hands on the edge of a low wooden table that he has just tipped over; plain coins lie scattered on the paving, and two of {CHANGERS}, on the right, have sprung back from their stools. {THREE}: three men. {NOHURT}. {COURTBG}. Medium view.",
  "He holds the tipped table by its edge and looks at the two men, who draw back half a step with raised empty hands. The coins on the ground lie still. Exactly three men." + MANT)
P('A15c', "Close view of the paved floor of a temple court in sunlight: two low wooden stools lie overturned beside an empty, open willow cage and a few grey feathers. {NOPEOPLE}. {NOWRITE}. {COURTBG}.")
S('A16a', "{JESUS}, stands on the left with one arm stretched out and bars the way between two square white pillars to a porter in a grey-brown tunic on the right, who carries a big tied bundle on his shoulder and has stopped. {TWO}. {COURTBG}. Medium view.",
  "The man in the cream mantle keeps his arm stretched out and slowly shakes his head; the porter stands still with his bundle. Exactly two men." + MANT)
S('A17a', "{JESUS}, stands on a low white step and teaches with one open hand raised, before {CROWD}, who stand close round him and listen. {TASSEL}. {COURTB}, behind. {DAY}. Medium-wide view.",
  "He speaks earnestly and moves his open hand a very little; the people stand quite still and look only at him from start to finish." + LIPS + MANT + SKY)
S('A17b', "In {COURTB}, at sunrise, men and women of many nations stand side by side in quiet prayer with open lifted hands: a dark-skinned Ethiopian man, a woman in a Persian robe, a fair northern man, an Egyptian in white linen, a Jewish family. No idols, no animals, no tables. Pale golden sky. Medium-wide view.",
  "The people stand in prayer and breathe quietly; each keeps the posture he is painted in. No one walks." + SKY, 'I')
S('A18a', "In the shadow of a white colonnade four {LEADERS}, stand close together, and one of them speaks low to the others, all looking to the left past us with worried, hostile faces. {FOUR}: four men. {COURTBG}. Medium view.",
  "One man speaks low; the others listen and keep their eyes on something on the left. Everyone stays where he stands. Exactly four men." + LIPS)
S('A18b', "Close view of five faces in {CROWD}: an old man, a young woman, a labourer, a boy of ten and a grey-haired woman, all listening in astonishment and looking to the left. {COURTBG}.",
  "The five people listen with wide, natural eyes and breathe; no one turns to the viewer. Their mouths stay closed.")
S('A19a', "Evening. Seen from behind, all with their backs to us: {JESUS}, in the middle, and round him five disciples in plain brown, green, grey and wine-red mantles walk away from us down a road between olive trees, leaving behind on the right the high pale city wall. {TASSEL}. A clear, darkening evening sky, orange at the horizon, no sun. Wide view.",
  "The men walk slowly on, away from us, and become a very little smaller. No one turns round." + MANT + AIR + SKY)

# ===== B: Matthew 21:33-46 the tenants
S('B33a', "{OWNERV}, kneels in freshly dug red-brown earth on a hillside and presses the soil with both hands round a small young vine with a few green leaves; more young vines stand in rows behind him. {ONE}. {DAY}. Medium view.",
  "The old man presses the earth gently round the vine with both hands. The vine stays the same size. Exactly one man." + SKY)
P('B33b', "{EMPTY}. {VINEYARD}, and in the foreground a square winepress cut into the flat living rock with a channel to a small round basin. {DAY}. Wide view.")
S('B33c', "At the gate of {VINEYARD}: {OWNERV}, with a travelling staff in his hand, takes leave of three {TENANTS}, who stand on the right and nod. {FOUR}: four men. {DAY}. Medium-wide view.",
  "The old man speaks a few friendly words; the three others nod. Everyone stays where he stands. Exactly four men." + LIPS + SKY)
S('B34a', "Harvest time: three servants, bearded men in knee-length tunics of cream-grey wool with empty baskets on their arms, come on foot along the wall of {VINEYARD}, where heavy dark-purple grapes hang on the vines. {THREE}: three men. Golden autumn light, pale blue sky. Medium-wide view.",
  "The three men walk slowly on in the direction they already face with their baskets on their arms. Exactly three men. The grapes hang still." + AIR + SKY)
S('B35a', "Two {TENANTS}, with hard faces hold {SERVANTV}, by both arms among the vines; his basket has fallen to the ground and he looks at them in fear. {THREE}: three men. {NOSHOW}. {VINEBG}. Medium view.",
  "The two men hold him fast by the arms; he breathes hard and looks from one to the other. No one strikes. Exactly three men. Mouths stay closed.")
S('B36a', "A larger group of eight servants in plain cream-grey tunics stands on the road outside the closed wooden gate of a vineyard wall; on the wall above them stand four {TENANTS}, dark against the sky, with folded arms, looking down. {NOSHOW}. A heavy, grey sky. Wide view.",
  "The servants look up at the wall and wait; the men on the wall stand still with folded arms. The gate stays shut. No one enters from any side." + SKY)
P('B36b', "At the foot of a wall of rough field stones lie several empty overturned baskets, a torn cream-grey cloth and trampled vine leaves in the dust. {NOPEOPLE}. {NOSHOW}. Dull evening light. Close, low view.", 'I')
S('B37a', "In the doorway of a stone house: {OWNERV}, lays both hands on the shoulders of {SONV}, and looks at him with love and trust. {TWO}. A plain pale limestone wall behind, in daylight. Medium view.",
  "The father speaks a few quiet words, his hands resting on the young man's shoulders; the son nods slowly. Exactly two men." + LIPS)
S('B38a', "Behind a row of vines four {TENANTS}, crouch and put their heads together, whispering, while far behind them, small on the road, a single young man in a light-blue tunic and a pale yellow mantle comes walking. Exactly five people: four men in front and one tiny figure far away. {DAY}. Medium-wide view.",
  "One of the four whispers and the others listen with narrowed eyes. The far figure on the road is a still painting and stays tiny and far away." + SKY)
S('B39a', "Seen from outside the vineyard wall: three {TENANTS}, drag {SONV}, by the arms out through the open gate; his pale yellow mantle slips from his shoulder. {FOUR}: four men. {NOSHOW}. A heavy, grey sky. Medium-wide view.",
  "The three men hold the young man by the arms and pull him one step forward; he looks back. No one strikes and no one falls. Exactly four men." + SKY)
P('B39b', "Outside a vineyard wall of rough field stones a pale saffron-yellow mantle lies alone in the dust of an empty road. {EMPTY}. No blood. The last grey light of evening. Low, wide view.", 'I')
S('B40a', "Seen from the side: {OWNERV}, stands on a hilltop, wrapped in his mantle, a staff in his hand, and looks down with grief and firm resolve on a walled vineyard with a small tower far below in the valley. {ONE}. A dark, clouded morning sky. Medium-wide view.",
  "He stands like a portrait and only breathes, his eyes on the far vineyard. His head stays as it is painted and his mantle hangs still." + SKY)
S('B41a', "Three {LEADERS}: the man in the middle, with a long grey beard, answers firmly with one hand raised, and the two others nod. {THREE}: three men. {COURTBG}. Medium-close view.",
  "The man in the middle speaks firmly; the two others nod slowly. Exactly three men." + LIPS)
S('B41b', "Harvest in {VINEYARD}: a farmer and his wife, plain, glad Jewish people of about forty in brown and dull blue wool, hold out a big basket of dark-purple grapes to {OWNERV}. {THREE}. Golden light, pale blue sky. Medium view.",
  "The two hold out the basket and the old man lays one hand on its rim and nods. The grapes lie still. Exactly three people, one basket." + SKY)
S('B42a', "Close view of {JESUS}, in the temple court, speaking earnestly and looking straight at someone out of the picture on the right. {ONE}. {COURTBG}.",
  "He speaks quietly and firmly and keeps his eyes on the same place. His head stays as it is painted." + LIPS + EYES + MANT)
S('B42b', "Four builders, bearded Jewish men in dusty knee-length tunics of brown and grey wool, set one huge, rough-edged pale limestone block with their hands and wooden levers into the lowest corner of a great new wall. {FOUR}: four men. {DAY}. {NOWRITE}. Medium-wide view.",
  "The four men press their hands against the great stone and hold it; the stone lies firmly in its place and does not move. Exactly four men." + AIR + SKY)
S('B43a', "In a sunlit vineyard {CROWD}, of all ages carry baskets full of dark-purple grapes and golden figs on their arms and walk together toward the light on the left, quiet and glad. Clear morning sky. Medium-wide view.",
  "The people walk two slow steps in the direction they already face with their baskets on their arms. The fruit lies still. No one new enters." + AIR + SKY, 'I')
P('B44a', "Close view: the corner of a wall with one huge, unbroken pale limestone block at its foot, and on the stone floor before it the scattered shards of one broken clay jar. {NOPEOPLE}. {NOWRITE}. Hard side light.", 'I')
S('B45a', "Close view of two of {LEADERS}: they look at each other in anger and sudden understanding; one lays his hand on his own breast. {TWO}. {COURTBG}.",
  "The two men look at each other; one slowly closes the hand on his breast. Mouths stay closed. Exactly two men.")
S('B46a', "On the right, at the edge of {COURTB}, three {LEADERS}, have stopped and hold one another back; between them and {JESUS}, who stands far on the left, stands a dense, attentive {CROWD}, like a wall. {TASSEL}. {DAY}. Wide view.",
  "The three men in front stand still and look across the people; one tightens his hold on the other's sleeve. The crowd and the tiny man far away are a still painting." + SKY)

# ===== C: Matthew 22:15-22 the tax for Caesar
S('C15a', "At night five {PHARISEES}, sit close together round a low table and plan in whispers; one of them raises a finger. Exactly five men. {INDOOR}. Medium view.",
  "One man whispers and the four others bend a very little toward him. The small flame stays small. Exactly five men." + LIPS)
S('C16a', "In {COURTB}: on the left stands {JESUS}, and before him on the right two {STUDENTS}, and two {HERODIANS}, who bow slightly to him with polite smiles and closed lips. Exactly five men. {TASSEL}. {DAY}. Medium-wide view.",
  "The two foremost men bow their heads a very little; the man in the cream mantle stands still and looks at them. Everyone stays where he stands. Exactly five men." + MANT + SKY)
S('C16b', "Close view of one of the {STUDENTS}: a young man with a smooth, flattering face, speaking with one hand laid on his own chest; beside him, half in shadow, one of the {HERODIANS}, watches with narrowed eyes. {TWO}. {COURTBG}.",
  "The young man speaks smoothly, his hand on his chest; the other man watches with closed lips. Exactly two men." + LIPS)
S('C18a', "Close view of {JESUS}, his face grave and unmoved, seeing through the men before him, his brows drawn together. {ONE}. {COURTBG}.",
  "He looks steadily at the same place and speaks a few firm words. His head stays as it is painted." + LIPS + EYES + MANT)
S('C19a', "One of the {HERODIANS}, on the right, holds out one small silver coin on his open palm to {JESUS}, on the left. {TWO}. {COURTBG}. Medium view.",
  "The man on the right holds out his open palm with the one coin; the man in the cream mantle looks down at it. Exactly two men, exactly one coin." + MANT)
S('C20a', "{JESUS}, holds up one small silver coin between finger and thumb and looks past it questioningly at the men before him, of whom only two dark shoulders are seen at the right edge. {COURTBG}. Medium-close view.",
  "He holds the coin up, quite still, and asks a quiet question. The coin keeps its size and does not sparkle." + LIPS + MANT)
P('C21a', "Very close view of one worn silver denarius lying in an open olive-brown palm: on it, in low relief, the head of a Roman emperor in profile with a laurel wreath, and round the rim a ring of tiny raised marks worn quite smooth, which cannot be read. {HANDS}: exactly one hand, exactly one coin. No real letters.")
S('C21b', "{JESUS}, gives the small silver coin back into the hand of one of the {HERODIANS}, on the right, and with his other hand points upward to the open sky. {TWO}. {COURTBG}. Medium view.",
  "He lets the coin rest in the other man's palm and speaks quietly; his other hand stays raised where it is. Exactly two men." + LIPS + MANT)
S('C22a', "Seen from behind: two {STUDENTS}, and two {HERODIANS}, walk away from us through a long white colonnade; one of them shakes his head in wonder. {FOUR}: four men. Daylight. Medium-wide view.",
  "The four men walk slowly on, away from us, and become a very little smaller. No one turns round. Exactly four men.")

# ===== D: Matthew 22:34-40 the greatest commandment
S('D34a', "Six {PHARISEES}, stand together in a circle in the shade of a white colonnade and talk quietly and seriously. Exactly six men. {COURTBG}. Medium-wide view.",
  "One man speaks and the others listen; everyone stays where he stands. Exactly six men." + LIPS)
S('D35a', "{LAWYERJ}, on the right, has stepped forward and asks {JESUS}, on the left, a question, one hand open before him. {TWO}. {COURTBG}. Medium view.",
  "The man on the right asks a serious question; the man in the cream mantle listens with closed lips, his arms hanging at his sides. Exactly two men." + LIPS + MANT)
S('D37a', "Close view of {JESUS}, answering with deep warmth, one hand laid on his own heart. {ONE}. {COURTBG}.",
  "He speaks quietly, his hand resting on his heart. His head stays as it is painted." + LIPS + EYES + MANT)
S('D37b', "A Jewish father of about thirty-five in a brown mantle stands with his small son on a flat roof at dawn; both have covered their eyes with the right hand in prayer. {TWO}. A pale rose and blue morning sky without a sun. Medium view.",
  "The father and the boy stand in quiet prayer and breathe; their hands stay before their eyes. Exactly two people." + SKY, 'I')
S('D39a', "A Jewish woman of about forty in a dull-red dress and a cream head shawl kneels beside an old, sick neighbour on a mat and holds a clay cup to his lips, supporting his head. {TWO}. A plain mud-brick wall behind, warm daylight. Medium view.",
  "She holds the cup quite still at his lips and supports his head; he drinks quietly. Nothing spills. Exactly two people.", 'I')
P('D40a', "Two thick, closed scrolls of parchment, rolled on plain wooden rods and wrapped in cloths of deep blue and wine-red, lie side by side on a plain wooden table in warm light. Exactly two scrolls. {NOPEOPLE}. {NOWRITE}. Close view.")

# ===== E: Mark 12:41-44 the widow
S('E41a', "{JESUS}, sits on a low stone bench on the left and quietly watches the people who pass along {CHEST}, on the right: well-dressed Jewish men and women in line. {TASSEL}. {COURTBG}. Medium-wide view.",
  "He sits still and watches; the people in the line move forward one small step. The chests stay as they are painted." + MANT)
S('E41b', "A rich Jewish man of about fifty with a neat black beard, in a dark-purple mantle with a wide border and a white tunic, pours a stream of silver coins from a full leather purse into the bronze funnel of a wooden offering chest and glances round to see who is watching. {ONE}. {COURTBG}. Medium view.",
  "The man holds the purse over the funnel and looks slowly to one side. Only a few last coins slide down. Exactly one man. His mouth stays closed.")
S('E42a', "{WIDOWT}, stands alone and small before one big wooden offering chest with a bronze funnel and stretches out her hand over it. {ONE}. {COURTBG}. Medium view.",
  "The old woman holds her hand over the funnel, opens her fingers a little and slowly bows her head. Exactly one person.")
P('E42b', "Very close view: on the wrinkled open palm of an old woman's hand lie exactly two tiny, thin, dark copper coins, no bigger than lentils. {HANDS}: exactly one hand, exactly two coins. A sleeve of faded black wool. A dark background.")
S('E43a', "{JESUS}, seated on a low stone bench, turns to {PETER}, {JOHN_Z}, and {ANDREW}, who bend toward him, and points with his open hand to the right. {FOUR}: four men. {TASSEL}. {COURTBG}. Medium view.",
  "He speaks quietly, moved, his open hand held out to the right; the three others follow it with their eyes. Exactly four men." + LIPS + MANT)
S('E44a', "Seen from the side: {WIDOWT}, walks away alone along a sunlit white colonnade, her empty hands folded before her, upright and at peace. {ONE}. {COURTBG}. Medium-wide view.",
  "The old woman walks two slow steps in the direction she already faces and stays the same size. Her hands stay folded. Exactly one person.")

# ===== F: Matthew 23:1-12
S('F01a', "{JESUS}, stands on broad white steps and speaks to {CROWD}, who fill the court below him; close beside him stand {PETER}, and {JAMES_Z}. {TASSEL}. {COURTB}. {DAY}. Wide view.",
  "He speaks to the people and moves one open hand a very little. Everyone keeps the posture and the place he is painted with." + MANT + SKY)
P('F02a', "One plain, heavy seat of pale limestone with a high back and armrests stands empty on a low step at the front of a plain synagogue hall with stone benches along the walls. {NOPEOPLE}. {NOWRITE}. Quiet daylight. Medium view.")
S('F03a', "Close view of {JESUS}, warning the people, serious, one finger of his raised hand lifted. {ONE}. {COURTBG}.",
  "He speaks seriously; his raised hand stays where it is. His head stays as it is painted." + LIPS + EYES + MANT)
S('F04a', "Two poor labourers, bent low, walk under huge tied bundles on their backs, while beside the path one of the {PHARISEES}, stands upright with his hands hidden in his sleeves and looks on. {THREE}: three men. A stony road under a hot, pale sky. Medium-wide view.",
  "The two bent men take one slow, heavy step in the direction they already face; the standing man does not move at all. Exactly three men." + AIR + SKY, 'I')
S('F05a', "Close view of a dignified, bearded Jewish man of about fifty at prayer in a street, a rather large, plain black leather box tied with a black strap on his forehead, very long white tassels hanging from the corners of his dark-blue mantle, which he spreads with one hand while his eyes glance sideways. {ONE}. A plain pale stone wall behind. {NOWRITE}.",
  "He holds the edge of his mantle with one hand and glances slowly to one side. The box on his forehead stays as it is painted. His lips stay closed. Exactly one man.")
S('F06a', "At an evening banquet guests recline on cushions round a low table with bread and bowls; one of the {PHARISEES}, takes the highest cushion in the middle, while an old man in plain grey makes room for him. Warm lamplight, {INDOOR}. Medium-wide view.",
  "The man in the middle settles on his cushion and nods; the guests look at him. Everyone stays reclining. The small flame stays small.", 'I')
S('F07a', "In a market street of pale stone two plain townsmen bow low with a hand on the breast before one of the {PHARISEES}, who receives the greeting with a satisfied face and closed lips. {THREE}: three men. No stalls, {NOWRITE}. {DAY}. Medium view.",
  "The two men hold their bow; the third nods slowly with closed lips. Exactly three men." + SKY, 'I')
S('F08a', "{PETER}, {ANDREW}, {JAMES_Z}, and {JOHN_Z}, sit side by side on a white stone step, all at the same height, and listen, looking to the left. {FOUR}: four men. {COURTBG}. Medium view.",
  "The four men listen; two of them look at each other and back. Mouths stay closed. Exactly four men.")
S('F09a', "{JESUS}, seen from the side, looks up quietly to the open sky, one hand open before him. {ONE}. Above him only a wide, bright, pale blue sky with soft clouds. {FORMLESS}. Medium view.",
  "He stands like a portrait and speaks quietly; his head stays exactly as it is painted." + LIPS + MANT + SKY)
S('F11a', "A dignified old Jewish householder of about seventy with a white beard, a linen cloth tied over his fine dark-blue tunic, kneels and sets a bowl of food before a ragged young beggar who sits on a bench at his table. {TWO}. A plain plastered wall behind, warm daylight. Medium view.",
  "The old man holds the bowl on the table with both hands and looks up kindly; the young man looks at him in wonder. Exactly two people. Mouths stay closed.", 'I')

# ===== G: Matthew 23:37-39
S('G37a', "{JESUS}, stands on the left on the steps of the temple court and looks out over the flat roofs of {JERUS}, on the right, his face full of grief, tears in his eyes, one hand stretched out toward the city. {ONE}. A heavy grey and golden evening sky, no sun. Medium-wide view.",
  "He stands like a portrait and speaks quietly in grief; his outstretched hand stays where it is. The city and the hills are a still painting and nothing new appears on them." + LIPS + MANT + SKY)
S('G37b', "Close view: a brown hen sits on straw beside a mud-brick wall and gathers her small yellow-brown chicks under her spread wings; some chicks look out from under the feathers. No people. Warm light.",
  "The hen settles her wings a very little and the chicks press close to her. No chick runs away and none appears. The hen stays sitting.")
P('G38a', "{COURTB}, wholly empty at nightfall: bare paving, long shadows, one dry leaf on the stone. {NOPEOPLE}: the whole court is deserted. A dark blue evening sky. Very wide view.", 'I')
S('G39a', "Close view of {JESUS}, his eyes wet, his face full of sorrowful love and quiet certainty, evening light on one side of his face. {ONE}. {COURTBG}.",
  "He speaks the last words very quietly and then closes his lips. His head stays as it is painted. No tear grows or runs." + LIPS + EYES + MANT)
P('G39b', "The great open gate in the pale stone wall of a city at daybreak, seen from inside along an empty paved street; beyond the gate a road leads into soft, clear morning light. {NOPEOPLE}. {FORMLESS}. {NOWRITE}. Wide view.", 'I')

NOTES = [
 "Text: Mark 11:12-19, Matthew 21:33-46, 22:15-22, 22:34-40, Mark 12:41-44, Matthew 23:1-12 and 23:37-39, every listed verse complete, one beat per verse, cut from the BSB by program (pipeline/author.py). Read verse by verse; no slips found. The order between Mark and Matthew is a choice of the season 8 harmony, not a claim about chronology.",
 "Speakers: N narrator, JS Jesus, CP the chief priests and elders (21:41), PD the disciples of the Pharisees with the Herodians, AE the expert in the law. What people say inside the parable stays in the voice of Jesus.",
 "Still ids: A = Mark 11, B = Matthew 21, C = Matthew 22:15-22, D = Matthew 22:34-40, E = Mark 12, F = Matthew 23:1-12, G = Matthew 23:37-39, then verse and letter. Tags: T from the text, I inferred, D dramatized. Budget: 11 pictures of things and places have no clip; the assembler moves slowly over the painting.",
 "Mark 11:12-14 the tree has leaves and no fruit; that it withered is told in 11:20, which is not in this unit, so it stays green here. 11:15-17: John 2 tells a cleansing of the temple earlier (s08e02b); whether there were one or two is not decided, each is shown where its text puts it. Mark names no whip and no cattle here, so none is shown; nobody is hurt.",
 "Matthew 21:33-41: beating, stoning and killing are spoken and never shown: held arms, empty baskets, a mantle on the road. Whom the landowner, the servants and the son stand for is not pictured; Jesus is never painted as the son. 21:43-44 follow the words with fruit, a cornerstone and a broken jar (I) and choose no reading of 'a people'. The leaders are painted as grave men of their time; Jesus, his disciples and the crowds are Jews like them.",
 "22:19-21 the denarius shows an emperor's head with a wreath (I, from coins of Tiberius); its inscription is painted as worn marks, because no letters may appear in the art. 22:37 the covered eyes at prayer are the Jewish custom for the Shema (I; attested later).",
 "Mark 12:41 the chests with bronze funnels follow the Mishnah's description of the treasury (I). The two coins are counted (T).",
 "Matthew 23:2-7 are painted as single men, not as a people or a type. 23:9 the Father is only the open sky. 23:37 the hen is painted as spoken. 23:38 'your house' is an empty court; no destruction is shown and no interpretation chosen. 23:39 is an open gate in morning light, without a figure.",
]
finish(ID, "Lazarus and the Road to Jerusalem", "Mark 11:12-19; Matthew 21:33-46; 22:15-22, 34-40; Mark 12:41-44; Matthew 23:1-12, 37-39", C, B, VO, NOTES, ["Every spoken word is Scripture: Mark 11:12-19; 12:41-44; Matthew 21:33-46; 22:15-22, 34-40; 23:1-12, 37-39, complete.", "The imagery is artistic interpretation."], a['style'])
