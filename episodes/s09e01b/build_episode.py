#!/usr/bin/env python3
"""Builds episodes/s09e01b/episode.json (Acts 3-4). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e01b'; a = L('s08e01a'); b = L('s08e02b'); c6 = L('s08e06a'); p7 = L('s08e07d'); u7 = L('s08e07a')
C = {'JESUS': a['characters']['JESUS'], **{k: b['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'MARY_M']}, 'CAIAPHAS': c6['characters']['CAIAPHAS'], 'PILATE': p7['characters']['PILATE'],
     'MOSES': L('s03e01a')['characters']['MOSES'], 'ABRAHAM': L('s02e01e')['characters']['ABRAHAM'], 'SAMUEL_OLD': L('s05e01c')['characters']['SAMUEL_OLD'], 'DAVID_K': L('s05e03a')['characters']['DAVID_K']}
C['LAME'] = {"name": "the man lame from birth", "ref": "refs/REF-LAME-MAN-ACTS3.jpg", "voice": "am_echo -1",
  "desc": "the man lame from birth, a Jewish man of about forty-five with olive-brown skin, a lean, lined, expressive face with hollow cheeks, wide-set light-brown eyes and a high forehead, tangled, chin-length dark hair with grey in it and an uneven dark beard with a grey streak on the chin, wearing a patched, ankle-length tunic of faded ochre-yellow wool with a rope belt, barefoot"}
C['BARNABAS'] = {"name": "Barnabas", "ref": "refs/REF-BARNABAS.jpg", "voice": "bm_lewis",
  "desc": "Joseph called Barnabas, a Jewish Levite from Cyprus of about forty, tall, broad and big-boned, with sun-warmed olive-brown skin, a large, kind, open face with a wide forehead, a strong rounded nose, laugh lines and warm hazel eyes, thick, wavy chestnut-brown hair cut short and a full, rounded chestnut-brown beard, wearing an ankle-length tunic of sea-green wool with a plain leather belt, a mantle of light-brown wool and leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'CROWD', 'SHEETBG']}
B.update({k: b['blocks'][k] for k in ['EMPTY', 'FOUR', 'COURTB', 'COURTBG']}); B.update({k: c6['blocks'][k] for k in ['COUNCIL', 'CHALL']})
B.update({
 "GATE": "the gate called Beautiful, one very high, plain, square doorway in a wall of white limestone with two tall, open door leaves covered with gleaming, plain golden-brown bronze, and a few broad steps before it; no arch, no statues, no figures on the doors",
 "GATEBG": "Behind there is only a gleaming golden-brown bronze door leaf and white limestone wall, out of focus",
 "SOLCOL": "Solomon's Colonnade, a long, wide covered walkway along the edge of the temple court with rows of tall, plain, round white stone pillars and a flat roof of cedar beams",
 "LATE": "Warm light of mid-afternoon under a pale blue sky with a few thin clouds",
 "PLISTEN": "All of them look only at the speaker, and their hands are empty",
 "GUARDS": "temple guards, sturdy bearded Jewish men in knee-length brown tunics, plain dark leather jerkins and wound head cloths, with short wooden staffs; no helmets, no armour, no swords",
 "CAPT": "the captain of the temple guard, a stern, bearded Jewish man of about fifty in a long, dark-red tunic with a broad leather belt and a wound white turban",
 "SADD": "priests and Sadducees, dignified bearded Jewish men, some in plain white linen robes with wound white turbans, some in fine, long mantles of dark purple-brown and dark green with wound head cloths",
 "ANNAS": "Annas, a thin, bent, white-bearded Jewish man of about seventy-five with sharp dark eyes under heavy lids, in a cream linen robe, a long dark-grey tasselled mantle and a wound white turban",
 "CHBG": "Behind there is only a plain wall of large pale limestone blocks in dim lamplight, out of focus: no windows, no pictures",
 "PRISON": "a small, bare prison cell with rough stone walls and a floor with straw, dark, with one small, square, barred opening high up",
 "ROOM": "a large, plain room with bare, smooth, whitewashed walls, a flat ceiling of wooden beams and woven mats on the floor; no windows, no chairs, no pictures, no curtains",
 "RBG": "Behind there is only a bare, whitewashed wall in warm, dim light, out of focus: no windows, no pictures, no writing",
 "BELIEVERS": "believers, first-century Jewish men and women of every age with olive-brown skin, the men bearded, in plain tunics and mantles of brown, grey, ochre and dull blue wool, the women with linen head shawls",
 "NOSMILE": "Their faces are grave and their lips are closed",
})
VO = {"PE": "am_onyx 1", "RU": "bm_fable -2", "BE": "am_michael 1"}
SP = {('ACT', 3, v): 'PE' for v in range(4, 27)}; SP.update({('ACT', 4, v): 'PE' for v in range(8, 13)}); SP.update({('ACT', 4, 7): 'RU', ('ACT', 4, 16): 'RU', ('ACT', 4, 17): 'RU', ('ACT', 4, 19): 'PE', ('ACT', 4, 20): 'PE'}); SP.update({('ACT', 4, v): 'BE' for v in range(24, 31)})
beats([('ACT', 3, 1, 26), ('ACT', 4, 1, 37)], SP)
def P(i, prompt, tag='T'): author._stills.append({"id": i, "tag": tag, "refs": None, "prompt": prompt})     # a picture that stays a picture: no clip (budget)
FR = FROZEN + " No one new enters from any side."

REF('REF-LAME-MAN-ACTS3', "Character reference sheet of {LAME}: full-body front view, standing upright, and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.")
REF('REF-BARNABAS', "Character reference sheet of {BARNABAS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.")

# ===== A: Acts 3:1-11 the lame man
S('A01a', "Seen from behind, both with their backs to us: {PETER}, and {JOHN_Z}, walk up broad steps toward {GATE}, among a few other worshippers in brown and grey. {LATE}. Medium-wide view.",
  "The two men walk slowly on up the steps, away from us, side by side. No one turns round." + AIR + SKY)
S('A02a', "Two bearded men in plain grey and brown tunics carry {LAME}, on a woven mat between them toward {GATE}; he half sits on the mat and his thin legs lie limp. {THREE}: three men. {LATE}. Medium-wide view.",
  "The two men carry the mat one slow, careful step in the direction they already face; the man on it holds on to the edge, his legs lie still. Exactly three men." + AIR + SKY)
S('A02b', "{LAME}, sits on a mat on the pavement beside {GATE}, his thin legs folded under him, and holds out an empty wooden bowl while the feet and robes of people pass by. Medium view, low.",
  "He holds out the bowl and looks up slowly; his legs do not move. The people passing are seen only as robes and feet." + LIPS + FR)
S('A03a', "At {GATE}: {LAME}, seated on his mat on the left, reaches up one open hand to {PETER}, and {JOHN_Z}, who have stopped before him on the right. {THREE}: three men. {LATE}. Medium view.",
  "The seated man keeps his hand held out and speaks a few pleading words; the two men stand still and look down at him. Exactly three men." + LIPS + FR)
S('A04a', "Close view of {PETER}, on the left, and {JOHN_Z}, on the right, standing side by side and looking down intently at someone below them outside the picture. {TWO}. {NOSMILE}. {GATEBG}.",
  "Peter speaks one short sentence; John's lips stay closed. Both keep their eyes on the same place below. Exactly two men." + LIPS + FR)
S('A05a', "Close view from above of {LAME}, his face lifted, expectant, his eyes on someone above him outside the picture. {ONE}. White stone paving behind.",
  "He looks up and waits; his eyes widen a very little. His head stays as it is painted. His lips stay closed." + EYES + FR)
S('A06a', "{PETER}, bends down to someone below him at the lower left and holds out his empty right hand, open, palm up, with great earnestness. {ONE}. {GATEBG}. Medium-close view.",
  "He speaks with earnest warmth, his open, empty hand held out and still." + LIPS + FR)
S('A07a', "{PETER}, on the right, grips the right hand of {LAME}, on the left, who is just rising from his mat, one bare foot already firm on the stone, amazed. {TWO}. {GATEBG}. Medium view.",
  "The two hold each other firmly by the hand; the rising man straightens a very little and looks down at his own feet. Exactly two men." + LIPS + FR)
S('A07b', "Close view, low over white paving: two bare, strong brown feet and ankles of one man stand firm and upright on the stone, the hem of a faded ochre-yellow tunic above them; an empty mat and an overturned wooden bowl lie beside them. {NOPEOPLE} except this one man's feet.",
  "The toes press once against the stone and the feet stand firm. Exactly two feet. Nothing else moves.")
S('A08a', "In {COURTB}: {LAME}, leaps for joy with both arms thrown up and both bare feet off the ground; behind him {PETER}, and {JOHN_Z}, follow, moved. {THREE}: three men. {LATE}. Medium-wide view.",
  "The man in the ochre tunic comes down from his leap onto both feet and lifts his open hands; the two behind him walk one slow step. Exactly three men." + AIR + SKY)
S('A10a', "Close view of four people in {CROWD}: an old woman, a young father, a grey-bearded man and a girl of twelve, who stare to the left in wonder and amazement, one with a hand before the mouth. {FOUR}: four people. {COURTBG}.",
  "The four look to the left with wide, natural eyes and breathe; no one turns to the viewer. Exactly four people." + FR)
S('A11a', "In {SOLCOL}: {LAME}, stands between {PETER}, and {JOHN_Z}, and holds them both tightly by the arms, while from both sides {CROWD}, press toward them, astonished. {LATE}. Medium-wide view.",
  "The man in the middle holds the two others fast; the people look at him and stay where they stand." + FR)

# ===== B: Acts 3:12-26 Peter's speech
S('B12a', "In {SOLCOL}: {PETER}, stands on a low stone step on the left and speaks with one open hand to {CROWD}, who fill the walkway before him. {PLISTEN}. {LATE}. Wide view.",
  "He speaks and moves his open hand a very little; the people stand quite still and look only at him." + FR)
S('B12b', "Close view of {PETER}, speaking earnestly and shaking his head a little, both open hands laid on his own chest: not we ourselves. {ONE}. {COURTBG}.",
  "He speaks earnestly, both hands resting on his chest. His head stays as it is painted." + LIPS + EYES + FR)
P('B13a', "{EMPTY}. Three simple old graves of piled field stones lie side by side under one great oak on a green hill in the first light of morning, for the fathers of long ago. A clear, pale golden sky without a sun. Wide view.", 'I')
S('B13b', "In a wide paved yard before a high plain limestone wall: {PILATE}, stands on the right on a low stone platform and holds out one hand as if to let someone go; on the left stands {JESUS}, his hands bound before him with a cord, silent, his eyes lowered. {TWO}. Grey forenoon light. Medium-wide view.",
  "The man on the platform holds his hand out; the bound man stands quite still with closed lips. Exactly two men." + MANT + FR)
S('B14a', "A dense crowd seen from behind, dark backs and raised empty hands, before a high plain limestone wall under a heavy grey sky; nobody's face is seen. Wide view.",
  "The raised empty hands stay raised and tremble a little. No face is seen and no one turns round." + FR, 'I')
P('B15a', "A garden in the first morning light: a low, square doorway cut into a face of pale limestone, a big round stone rolled aside, and inside on a stone bench folded linen cloths. {NOPEOPLE}. {FORMLESS}. Medium view.")
S('B16a', "{PETER}, on the left, lays his hand on the shoulder of {LAME}, who stands upright beside him before the people, tears of joy in his eyes. {TWO}. {COURTBG}. Medium view.",
  "Peter speaks quietly, his hand resting on the man's shoulder; the man looks at him and breathes deeply with closed lips. Exactly two men." + FR)
S('B17a', "Close view of three listeners in {CROWD}: a bearded labourer with lowered eyes, a woman with a hand on her heart, an old man in tears. {THREE}: three people. {COURTBG}.",
  "The three listen, moved, their lips closed; the woman's hand stays on her heart. Exactly three people." + FR)
P('B18a', "On a plain wooden table in warm lamplight lie five closed old scrolls of parchment, tied with plain cords, beside one small clay oil lamp. {NOPEOPLE}. {NOWRITE}. Close view.")
S('B19a', "{PETER}, stretches out both open hands toward the people, inviting and moved. {ONE}. {COURTBG}. Medium-close view.",
  "He speaks warmly, his open hands held out and still." + LIPS + FR)
P('B19b', "Very close view: clear water has just washed a smooth, dark clay tablet clean; one last faint grey smear runs off its edge. {NOPEOPLE}. No marks, no writing. Soft daylight.", 'I')
P('B20a', "{EMPTY}. After long drought, soft rain falls on dry, cracked brown hills, and the first fresh green comes up between the stones; the far sky opens pale and bright. {FORMLESS}. Wide view.", 'I')
P('B21a', "{EMPTY}. A wide, high morning sky with soft, bright white clouds over the bare top of the Mount of Olives with a few old olive trees. {FORMLESS}. No sun disc, no buildings. Wide view.", 'I')
S('B22a', "{MOSES}, stands on a rocky height above a wide desert plain and speaks solemnly, one hand raised, to people far below outside the picture. {ONE}. Pale morning sky. Medium view.",
  "The old man speaks solemnly, his raised hand still. His mantle hangs still." + LIPS + SKY + FR)
S('B24a', "{SAMUEL_OLD}, stands alone at evening before a plain, whitewashed wall, an old prophet with one hand raised, his eyes on something far away. {ONE}. Medium-close view.",
  "The old man speaks quietly and looks into the distance; his hand stays raised." + LIPS + EYES + FR)
S('B25a', "Night: {ABRAHAM}, stands on a hill, seen from the side, and looks up in wonder at a sky full of countless small stars. {ONE}. No moon. Wide view.",
  "The old man stands like a portrait and only breathes. Every star stays exactly where it is and as small as it is painted." + FR)
S('B26a', "In {SOLCOL}: people in {CROWD}, reach out their hands to {PETER}, and {JOHN_Z}, who bend to them and take the hands held out to them. {LATE}. Medium view.",
  "The two men hold the hands of those before them and speak quietly with them. Everyone stays where he stands." + LIPS + FR, 'I')

# ===== C: Acts 4:1-22 the council
S('C01a', "In {SOLCOL}, late in the day: from the right {CAPT}, and four {SADD}, come toward {PETER}, and {JOHN_Z}, who stand on the left among a few listeners and turn to look at them. Medium-wide view.",
  "The captain and the men behind him take one slow step and stop; Peter and John stand calmly and look at them. No one touches anyone." + FR)
S('C02a', "Close view of three {SADD}, indignant and disturbed, talking to one another; the one in the middle, with a grey beard, lifts a warning finger. {THREE}: three men. {COURTBG}.",
  "The man in the middle speaks sharply; the two others frown with closed lips. Exactly three men." + LIPS + FR)
S('C03a', "Dusk under a deep orange and grey sky: four {GUARDS}, lead {PETER}, and {JOHN_Z}, by the arms along a high limestone wall. Exactly six men. {NOSMILE}. Medium-wide view.",
  "The guards hold the two men by the arms and all walk one slow step in the direction they already face. No one strikes. Exactly six men." + AIR + SKY)
S('C03b', "Night in {PRISON}: {PETER}, and {JOHN_Z}, sit side by side on the straw with their backs against the wall, wrapped in their mantles, awake and at peace; a little blue night light falls from the opening. {TWO}. Medium view.",
  "The two men sit quietly and breathe; John turns his eyes to Peter. The light stays exactly as it is painted. Exactly two men." + FR)
S('C04a', "By evening light in a court between plain limestone houses a very great number of {BELIEVERS}, men above all, stand close together as far as one can see, quiet and glad. {NOWRITE}. Very wide view from above.",
  "The people stand together; here and there one lays a hand on another's shoulder. Everyone stays where he stands." + SKY + FR)
S('C05a', "In {CHALL}: about twenty {COUNCIL}, sit close together on the stone bench in a half circle; in the middle sits {CAIAPHAS}, and beside him on his right {ANNAS}. {NOSMILE}. Wide view.",
  "The seated men sit still; one bends to his neighbour and speaks low. The small lamp flames stay as they are painted." + FR)
S('C07a', "In {CHALL}: {PETER}, and {JOHN_Z}, stand side by side in the middle of the floor, seen from behind, before the half circle of seated {COUNCIL}, with {CAIAPHAS}, in the centre facing us. Wide view.",
  "The seated high priest speaks a stern question; the two men stand upright and still with their backs to us. No one gets up." + FR)
S('C07b', "Close view of {CAIAPHAS}, seated, his face hard and searching, one hand on his knee, asking a question; beside him the sharp old face of {ANNAS}. {TWO}. {CHBG}.",
  "The high priest speaks coldly; the old man beside him watches with closed lips. Exactly two men." + LIPS + FR)
S('C08a', "Close view of {PETER}, lifted up by a quiet, fearless joy, speaking openly. {ONE}. {CHBG}. {FORMLESS}: warm lamplight on his face and nothing else.",
  "He speaks clearly and without fear. His head stays as it is painted and the light stays exactly as it is." + LIPS + EYES + FR)
S('C09a', "In {CHALL}: {PETER}, on the left, points with his open hand to {LAME}, who stands upright on both feet on the right. {TWO}. Behind them, out of focus, seated councillors. Medium view.",
  "Peter speaks, his open hand held toward the man, who stands upright and still. Neither touches the other." + LIPS + FR)
P('C10a', "Evening after a storm: a bare, rocky hill outside a city wall, quite empty, under a dark grey sky with one pale strip of light at the horizon. {EMPTY}. No crosses, no beams, no towers. Wide view.", 'I')
P('C11a', "Close view, low: the lowest corner of a great new wall of pale limestone; one huge, rough-edged block with a chipped side carries both walls that rise from it. {NOPEOPLE}. {NOWRITE}. Clear side light.")
S('C12a', "{PETER}, and {JOHN_Z}, stand shoulder to shoulder before the council; Peter speaks with one hand lifted, palm up, John looks straight ahead, resolute. {TWO}. {CHBG}. Medium view.",
  "Peter speaks firmly, his lifted hand still; John stands quite still with closed lips. Exactly two men." + LIPS + FR)
S('C13a', "Close view of four seated {COUNCIL}, who look at each other in astonishment, one with his hand in his beard, one leaning over to whisper. {FOUR}: four men. {CHBG}.",
  "One whispers to his neighbour; the others look at each other. Everyone stays seated. Exactly four men." + LIPS + FR)
P('C13b', "Close view of the rough, scarred, sun-browned hands of two fishermen hanging at their sides next to each other, one coming from a rust-brown sleeve, one from a dull wine-red sleeve. {HANDS}: exactly two hands. {CHBG}.", 'I')
S('C14a', "{LAME}, stands upright between {PETER}, and {JOHN_Z}, before the council, his bare feet firm on the stone floor, his face calm and glad. {THREE}: three men. {CHBG}. Medium-wide view.",
  "The three men stand still, side by side, and breathe. The man in the middle looks down at his feet and up again. Exactly three men." + FR)
S('C15a', "In {CHALL}, seen from the side: two {GUARDS}, lead {PETER}, and {JOHN_Z}, out to the left through a plain square doorway, while the seated {COUNCIL}, on the right already put their heads together. Medium-wide view.",
  "The two guards and the two men walk one slow step toward the doorway; the seated men whisper. The doorway stays as dark as it is painted." + FR)
S('C16a', "{CAIAPHAS}, in the middle of five {COUNCIL}, who bend close to him and argue in low voices with troubled faces; he spreads his hands. Exactly six men. {CHBG}. Medium view.",
  "The high priest speaks low, at a loss; the others listen or shake their heads a very little. Exactly six men." + LIPS + FR)
S('C18a', "In {CHALL}: {CAIAPHAS}, has risen and stands on the right with one arm stretched out in a stern command toward {PETER}, and {JOHN_Z}, who stand on the left and look at him calmly. {THREE}: three men in front. Medium view.",
  "The high priest speaks sternly, his arm still; the two men stand upright and do not lower their eyes. No one touches anyone." + LIPS + FR)
S('C19a', "Close view of {PETER}, and {JOHN_Z}, side by side; Peter answers, open and steady, John nods beside him with closed lips. {TWO}. {CHBG}.",
  "Peter answers steadily; John keeps his eyes on the same place and his lips closed. Exactly two men." + LIPS + EYES + FR)
S('C20a', "Remembered in soft golden light on the shore of a wide blue lake: {JESUS}, seen from the side, walks along the water's edge, and behind him walk {PETER}, and {JOHN_Z}. {THREE}: three men. Early morning, pale golden sky without a sun. Wide view.",
  "The three men walk slowly on in the direction they already face. The water is a flat painted surface that does not move." + MANT + AIR + SKY, 'I')
S('C21a', "Bright forenoon on a street of pale limestone: {PETER}, and {JOHN_Z}, come out of a plain square doorway on the left, and {CROWD}, in the street lift their open, empty hands and faces and praise God. {NOWRITE}. Medium-wide view.",
  "The two men stand in the doorway and look at the people, who hold up their open hands. Each keeps the posture he is painted in." + SKY + FR)

# ===== D: Acts 4:23-31 the prayer
S('D23a', "In {ROOM}: {PETER}, and {JOHN_Z}, stand in the middle and tell what happened to {JAMES_Z}, {ANDREW}, {MARY_M}, and other {BELIEVERS}, who sit and stand close round them and listen gravely. Daylight from the left. Medium-wide view.",
  "Peter speaks and John stands beside him; the others listen without moving, their lips closed." + LIPS + FR)
S('D24a', "In {ROOM}: about twenty {BELIEVERS}, stand together in prayer with open, lifted hands and raised faces, in the front {PETER}, and {JOHN_Z}. {NOHALO}. Warm lamplight. Wide view.",
  "They pray with open hands; each keeps the posture he is painted in. No light grows." + FR)
P('D24b', "{EMPTY}. One wide view of the made world: high sky with great bright clouds, green mountains, a broad blue sea, and a flight of small white birds over the shore. {FORMLESS}. No sun disc, no ships, no buildings. Very wide view.")
S('D25a', "By lamplight at night: {DAVID_K}, sits on a low cedar stool in a plain stone chamber with a small wooden lyre on his knee and looks up, listening inwardly. {ONE}. {NOWRITE}. Medium view.",
  "He lets his fingers rest on the strings and looks quietly ahead. His head stays as it is painted. The strings do not move." + EYES + FR)
P('D26a', "Under a dark, stormy sky the tents and tiny, far-off dark figures of many armies cover a wide plain to the horizon, seen from a high ridge; above them, over the clouds, a great calm light. {FORMLESS}. No banners, no crests. Very wide view.", 'I')
P('D27a', "Night: the high, plain limestone walls and low, flat roofs of Jerusalem under heavy clouds, one square window of a great house lit from inside. {EMPTY}. No towers, no spires, no domes. Wide view.", 'I')
S('D29a', "Close view of {MARY_M}, between a young bearded man and an old woman with a grey head shawl, praying with closed eyes and open hands. {THREE}: three people. {NOHALO}. {RBG}.",
  "The three pray quietly; their hands stay open and still, their heads as they are painted. Exactly three people." + FR)
S('D30a', "Close view: the strong, scarred brown hand of a fisherman, coming from a rust-brown sleeve, rests gently on the thin, bent hand of a sick old man on a woollen blanket. {HANDS}: exactly two hands. {RBG}.",
  "The strong hand rests quietly on the thin one; the thumb moves a very little. No light comes from the hands. Exactly two hands.", 'I')
S('D31a', "In {ROOM}: the house shakes; dust trickles from the ceiling beams, a clay lamp swings on its cord, and {PETER}, {JOHN_Z}, and other {BELIEVERS}, hold on to one another and look up in awe, unhurt. Medium-wide view.",
  "The picture trembles very slightly once and comes to rest; the people hold each other and look up. A thin trickle of dust falls. Nothing breaks and nothing falls down.")
S('D31b', "In a street of Jerusalem in clear morning light {JOHN_Z}, speaks openly and gladly with lifted hand to passers-by who have stopped, and farther back {PETER}, speaks to another small group. {NOWRITE}. Medium-wide view.",
  "John speaks to the people before him, his hand lifted; the listeners stand still. The group farther back is a still painting." + LIPS + SKY + FR)

# ===== E: Acts 4:32-37 everything in common
S('E32a', "In a courtyard in warm evening light {BELIEVERS}, of every age sit together on mats round shared flat loaves and bowls; a well-dressed man breaks his bread for a poor widow beside him. {NOWRITE}. Medium-wide view.",
  "The people pass bread to one another slowly; the man holds out half a loaf to the widow, who takes it. Everyone stays seated." + FR)
S('E33a', "{PETER}, {JAMES_Z}, {JOHN_Z}, and {ANDREW}, stand side by side on the steps of {SOLCOL}, and Peter speaks with an open, lifted hand and joy in his face, his lips just parted. {FOUR}: four men. Morning light. Medium view.",
  "Peter speaks, his hand lifted; the three others stand beside him with closed lips. Exactly four men." + LIPS + FR)
P('E34a', "Close view on a plain wooden floor: before the sandalled feet of two men lie several small, full leather purses and a little heap of plain silver coins. {NOWRITE}. Only the feet and hems of two men are seen.")
S('E35a', "In {ROOM}: {ANDREW}, puts a folded blanket and bread into the arms of a poor widow with two small children. {FOUR}: one man, one woman, two children. Daylight from the left. Medium view.",
  "He lays the blanket in her arms and she looks up at him; the children stand still beside her. Exactly four people. Mouths stay closed." + FR)
S('E36a', "Close view of {BARNABAS}, on a bright morning, looking kindly at someone outside the picture on the right, his lips closed in the beginning of a smile. {ONE}. A plain limestone wall behind.",
  "He looks kindly to the right and breathes; his lips stay closed." + EYES + FR)
S('E37a', "In {ROOM}: {BARNABAS}, kneels on the left and lays one full leather purse at the feet of {PETER}, and {JOHN_Z}, who stand on the right and look at him, moved. {THREE}: three men. Daylight from the left. Medium-wide view.",
  "The kneeling man lets go of the purse and slowly draws back his hands; the two men stand still. The purse stays closed. Exactly three men." + FR)

NOTES = [
 "Text: Acts 3:1-26 and 4:1-37, both chapters complete, one beat per verse, cut from the BSB by program (pipeline/author.py). Read verse by verse; no slips found.",
 "Speakers: N narrator, PE Peter (also 4:19-20, which Peter and John say together), RU the rulers (4:7, 4:16-17), BE the believers at prayer (4:24-30).",
 "Still ids: A = 3:1-11, B = 3:12-26, C = 4:1-22, D = 4:23-31, E = 4:32-37, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. Lean unit (budget): pictures of things and places have no clip.",
 "New sheets: LAME (the man lame from birth, 'over forty years old', 4:22; this unit only) and BARNABAS (Joseph, a Levite from Cyprus; Acts 9, 11, 13-15 must reuse him word for word). Peter, John, James, Andrew and Mary are the sheets of s08e02b; Caiaphas of s08e06a; Pilate of s08e07d; Moses, Abraham, Samuel and David those of the Old Testament units.",
 "3:2 which gate was called Beautiful is not certain; it is painted as a high bronze-covered doorway (I). 3:8 the leap is shown (T). 3:13-15 are words to people in Jerusalem spoken by a fellow Jew: the crowd before Pilate is seen only from behind and stands for no people as a whole; the death is an empty hill and the resurrection an empty tomb (I). 3:21 the restoration is not pictured beyond an open sky and no reading of it is chosen. 3:25 is Abraham under the stars.",
 "4:1-3 temple guards carry staffs and strike nobody. 4:6 Annas is called high priest by the text although Caiaphas held the office; both sit side by side and this is not explained. The council are painted as dignified men. 4:20 'seen and heard' is a memory of the lake.",
 "4:25-26 David with the lyre; the nations are far-off camps. 4:31 the shaking room follows the text; the Spirit is not pictured, no flames (those belong to Acts 2). 4:36-37 the field itself is not shown, only the money laid down (T).",
]
finish(ID, "Pentecost and the First Church", "Acts 3-4", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 3 and 4, complete.", "The imagery is artistic interpretation."], a['style'])
