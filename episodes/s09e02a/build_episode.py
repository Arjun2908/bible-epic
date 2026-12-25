#!/usr/bin/env python3
"""Builds episodes/s09e02a/episode.json (Acts 8-9). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's09e02a'; a = L('s08e01a'); q = L('s09e01b'); d = L('s09e01d'); p = L('s09e01a'); m = L('s09e01c')
C = {**{k: q['characters'][k] for k in ['PETER', 'JOHN_Z', 'JAMES_Z', 'BARNABAS', 'CAIAPHAS']}, 'PHILIP_E': d['characters']['PHILIP_E'], 'JAMES_B': p['characters']['JAMES_B']}
C['SAUL_T'] = {"name": "Saul of Tarsus", "ref": "refs/REF-SAUL-TARSUS.jpg", "voice": "am_fenrir",
  "desc": "Saul of Tarsus, a Jewish man of about thirty, rather short, compact and wiry, with olive-brown skin, a strong, intense, narrow face with a broad, high forehead, thick black brows close above burning dark brown eyes, a firm, curved nose and a determined mouth, black hair already receding at the temples and cut short, and a dense, pointed black beard, wearing an ankle-length tunic of dark madder-red wool with a black leather belt, a charcoal-grey mantle with tassels at its corners and leather sandals"}
C['SIMON_M'] = {"name": "Simon the sorcerer", "ref": "refs/REF-SIMON-SORCERER.jpg", "voice": "bm_fable 1",
  "desc": "Simon the sorcerer of Samaria, a tall, thin man of about fifty with olive skin, a long, clever face with hollow temples, a thin, arched nose, thin lips and pale, watchful grey eyes, sleek, dark hair with one broad white streak combed back to the nape and a narrow, oiled, dark forked beard, wearing an ankle-length robe of deep violet wool with a wide yellow border, many bronze rings on his fingers and a dark-blue shawl over one shoulder"}
C['ETHIOP'] = {"name": "the Ethiopian official", "ref": "refs/REF-ETHIOPIAN-OFFICIAL.jpg", "voice": "am_onyx -1",
  "desc": "the Ethiopian official, a tall, dignified African man from the kingdom on the upper Nile, about forty-five, with very dark brown skin, a smooth, full, clean-shaven face with high cheekbones, a broad nose, full lips and large, thoughtful dark eyes, very short, tightly curled black hair, wearing an ankle-length, long-sleeved robe of fine white linen with a broad border of green and gold, a wide flat collar of gold and blue beads and a leopard-brown wool mantle over the left shoulder"}
C['ANANIAS_D'] = {"name": "Ananias of Damascus", "ref": "refs/REF-ANANIAS-DAMASCUS.jpg", "voice": "bm_lewis -1",
  "desc": "Ananias of Damascus, a devout Jewish man of about sixty, small and round-shouldered, with light olive-brown skin, a round, mild, wrinkled face with full cheeks, a small, blunt nose and anxious, kind hazel eyes under bushy grey brows, a bald crown with a ring of grey curls and a short, full, woolly grey beard, wearing an ankle-length tunic of pale sand-coloured wool, a moss-green mantle with tassels at its corners and leather sandals"}
C['TABITHA'] = {"name": "Tabitha", "ref": "refs/REF-TABITHA.jpg", "voice": "af_sarah",
  "desc": "Tabitha of Joppa, also called Dorcas, a mature Jewish woman of about fifty with olive-brown skin, a broad, gentle, capable face with strong cheekbones, a firm chin, fine lines round her mouth and warm brown eyes, dark hair with much grey in it pinned up under a cream linen head shawl, wearing an ankle-length dress of soft rose-brown wool with a dark-blue woven belt"}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'CROWD', 'SHEETBG', 'EMPTY', 'ROOM', 'RBG', 'BELIEVERS', 'NOSMILE', 'GUARDS']}
B['EMPTYH'] = p['blocks']['EMPTYH']; B['ANGELM'] = m['blocks']['ANGELM']
B.update({k: d['blocks'][k] for k in ['LANE', 'SYNG', 'SYNBG', 'GRECIAN', 'WIDOWS']})
B.update({
 "GREYSKY": "Grey, overcast daylight",
 "HOUSEBG": "Behind there is only a plain limestone house wall in grey daylight, out of focus",
 "SAMCITY": "a hill town in Samaria with plain, square, flat-roofed houses of brown-grey stone behind a low wall, among green hills with olive trees; no temples, no columns, no towers",
 "SAMSQ": "an open, unpaved square between plain, flat-roofed stone houses in a town of Samaria, in clear daylight; no arches, no columns, no statues",
 "SAMBG": "Behind there is only a plain brown-grey stone house wall in daylight, out of focus",
 "SAMAR": "Samaritans, men and women of every age with olive-brown skin, the men bearded, in wool tunics and mantles of rust, brown, dull yellow and grey, the women with plain head shawls",
 "DROAD": "a pale, dusty desert road that runs down through bare, stony, sand-coloured hills with a few dry thorn bushes, in clear daylight under a pale blue sky; no buildings",
 "CHARIOT": "a sturdy, open, four-wheeled travelling carriage of dark wood with a cushioned bench under a plain cloth sunshade, drawn by two brown horses, with solid wooden wheels",
 "DRIVER": "a young, dark-skinned African driver in a short white tunic",
 "WATER": "a small, clear pool of still water between pale rocks and a few green reeds beside the road",
 "DAMROAD": "a wide, stony plain with low, dry scrub, and far ahead on the horizon the long, low, flat line of a walled city among green gardens; no towers, no domes",
 "MENT": "three bearded Jewish travelling companions in short brown, grey and dark-green travelling cloaks and wound head cloths",
 "LIGHT": "a sudden, immense, white-golden light from the sky, far brighter than the midday, that floods the road and washes out all colours round it. The light is only empty, formless light: no figure, no face, no hand, no wings, no bird, no rays and no shape in it",
 "DAMGATE": "a square gate of plain grey basalt and pale limestone in the high city wall of Damascus, with one straight stone beam over it; no arch, no towers, no domes",
 "DAMST": "a long, straight, paved street in Damascus between plain, flat-roofed houses of dark basalt and mud plaster; no arches, no columns, no domes, no signs",
 "DROOM": "a small, bare, plastered room with a mat and a low bed on the floor, lit by dim daylight from a doorway outside the picture; no windows, no pictures, no jars",
 "DROOMBG": "Behind there is only a bare, plastered wall in dim daylight, out of focus: no window, no picture",
 "BLINDS": "his eyes open but dull, unfocused and sightless",
 "UPJOP": "a clean, whitewashed upper room with a beamed ceiling and mats on the floor, in soft daylight from the left; no pictures, no curtains, no chairs",
 "JOPBG": "Behind there is only a bare, whitewashed wall in soft daylight, out of focus",
 "JOPPA": "Joppa, a small harbour town of plain, flat-roofed, sand-coloured houses on a rocky hill above a calm, blue-green sea; no towers, no domes, no large ships",
 "CLOTHES": "simple, beautifully sewn wool tunics in soft red, blue, cream and brown",
})
VO = {"JS": "am_adam 1", "G": "bm_george -2", "AN": "am_michael -1", "PE": "am_onyx 1", "SM": "bm_fable 1", "ET": "am_onyx -1", "PH": "am_fenrir 1", "SA": "am_fenrir", "AD": "bm_lewis -1", "CR": "am_eric"}
A = lambda c, v, w: (('ACT', c, v), w)
SP = dict([A(8, 10, 'CR'), A(8, 19, 'SM'), *[A(8, v, 'PE') for v in range(20, 24)], A(8, 24, 'SM'), A(8, 26, 'AN'), A(8, 29, 'G'), A(8, 30, 'PH'), A(8, 31, 'ET'), A(8, 32, 'ET'), A(8, 33, 'ET'), A(8, 34, 'ET'), A(8, 36, 'ET'),
  A(9, 4, 'JS'), A(9, 5, ['SA', 'JS']), A(9, 6, 'JS'), A(9, 10, ['JS', 'AD']), A(9, 11, 'JS'), A(9, 12, 'JS'), A(9, 13, 'AD'), A(9, 14, 'AD'), A(9, 15, 'JS'), A(9, 16, 'JS'), A(9, 17, 'AD'), A(9, 20, 'SA'), A(9, 21, 'CR'), A(9, 34, 'PE'), A(9, 38, 'CR'), A(9, 40, 'PE')])
beats([('ACT', 8, 1, 40), ('ACT', 9, 1, 43)], SP, skip={('ACT', 8, 37)})
for b in author._beats:      # 8:6 is misprinted in the BSB snapshot ('cloase'): the one misprinted word is left out, never corrected
    if b['id'] == 'bact8_06':
        t = b['segs'][0]['text']; x, y = t.split(' cloase '); b['segs'] = [{"sp": "N", "text": x}, {"sp": "N", "text": y}]
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN + " No one new enters from any side."

for k, r in [('SAUL_T', 'REF-SAUL-TARSUS'), ('SIMON_M', 'REF-SIMON-SORCERER'), ('ETHIOP', 'REF-ETHIOPIAN-OFFICIAL'), ('ANANIAS_D', 'REF-ANANIAS-DAMASCUS'), ('TABITHA', 'REF-TABITHA')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: 8:1-8 scattered; Philip in Samaria
S('A01a', "Close view of {SAUL_T}, standing upright and looking down at something outside the picture, hard-faced and satisfied, a heap of folded mantles at the lower edge before him. {ONE}. Behind him only a bare, stony slope and a grey sky.",
  "He stands quite still like a portrait and looks down; once he nods a very little. His lips stay closed. No one is seen beside him." + EYES + FR)
S('A01b', "Families of {BELIEVERS}, with bundles on their backs, children by the hand and one grey donkey, hurry away from us along a road out of a plain square city gate, all seen from behind. {GREYSKY}. Wide view.",
  "The families walk slowly on away from us, seen from behind the whole time. No one turns round." + AIR + SKY)
S('A02a', "Four bearded men in dark mantles, their heads covered, carry a bier with a body wholly wrapped in white linen along a stony path at dusk; behind them walk weeping men and women. {NOSMILE}. Medium-wide view.",
  "The four men stand still with the bier; the mourners behind them bow their heads. The wrapped body does not move. Everyone stays where he stands." + FR)
S('A03a', "In {LANE}: {SAUL_T}, stands before a house and points with a stretched-out arm at its door, while two {GUARDS}, push the plain wooden door open. {THREE}: three men. Medium view.",
  "He speaks one hard command, his arm still; the two guards stand at the half-open door. Exactly three men." + LIPS + FR)
S('A03b', "In {LANE}: two {GUARDS}, lead away a bearded man and a woman of about forty with a linen head shawl, their hands tied before them with cords, both calm and pale; in the background {SAUL_T}, watches with folded arms. Exactly five people. {NOSMILE}. Medium-wide view.",
  "The guards hold the two prisoners by the arms and all stand for a moment; the man in the background watches. No one strikes. Exactly five people." + FR)
P('A03c', "Close view: a child's wooden spoon, an overturned clay bowl and spilled lentils lie on the floor of an empty, silent room before a door that hangs open into grey daylight. {NOPEOPLE}.", 'I')
S('A04a', "On a country road between olive trees a poor bearded traveller with a bundle on his back has stopped and speaks with a lifted hand to two farmers and a farmer's wife, who listen. {FOUR}. Clear morning light. Medium view.",
  "The traveller speaks with quiet joy, his hand lifted; the three others listen with closed lips. Exactly four people." + LIPS + SKY + FR)
S('A05a', "Seen from behind, with his back to us, {PHILIP_E}, walks alone up a path toward {SAMCITY}. {ONE}. Clear morning light. Wide view.",
  "He walks slowly on up the path, away from us, seen from behind the whole time. Exactly one man." + AIR + SKY)
S('A06a', "In {SAMSQ}: {PHILIP_E}, stands on a stone step on the right and speaks with an open hand to a dense crowd of {SAMAR}, who listen intently. {EMPTYH}. Wide view.",
  "He speaks, his open hand still; the people stand quite still and look only at him." + LIPS + FR)
S('A06b', "Close view of {PHILIP_E}, speaking warmly and quickly, his eyes bright with joy. {ONE}. {SAMBG}.",
  "He speaks warmly. His head stays as it is painted." + LIPS + EYES + FR)
S('A07a', "In {SAMSQ}: a gaunt man with tangled hair, fully clothed in a torn brown tunic, has fallen on his knees, his hands pressed to his temples and his mouth open in a last cry; {PHILIP_E}, stands before him with one lifted hand; people shrink back behind them. Medium view.",
  "The kneeling man grows quiet, his hands sink a little and he breathes out; the man before him stands still with lifted hand. Nothing comes out of his mouth and no shape appears." + FR)
S('A07b', "In {SAMSQ}: a lame man of about fifty stands upright beside his empty mat and his fallen crutch and lifts one foot from the ground, looking down at it in wonder; his old wife beside him holds both his hands. {TWO}. {SAMBG}. Medium view.",
  "The man stands and moves his foot a little; his wife holds both his hands. The crutch stays on the ground. Exactly two people." + FR)
S('A08a', "Evening in {SAMSQ}: {SAMAR}, old and young, stand together in the golden light, embrace one another, and children sit on their fathers' shoulders. {EMPTYH}. Great, quiet joy. Wide view.",
  "The people hold one another; everyone stays where he stands. Their lips stay closed." + SKY + FR)

# ===== B: 8:9-25 Simon
S('B09a', "Painted as a memory in dim, amber light: in {SAMSQ}, at dusk, {SIMON_M}, stands high on a stone block with both arms spread and the wide sleeves of his robe hanging, while {SAMAR}, stare up at him, spellbound. No fire, no smoke, no magic light. Wide view.",
  "The man on the block holds his arms spread and looks down on the people; they stand spellbound. No light and no smoke appears." + FR)
S('B10a', "Close view of three {SAMAR}: a rich old man in a yellow mantle, a market woman and a boy of twelve, all looking up to the left with open awe. {THREE}. {SAMBG}. Dim, amber light.",
  "The old man speaks one low, awed sentence; the woman and the boy listen with closed lips. All look up to the left. Exactly three people." + LIPS + FR)
P('B11a', "Close view of the long, thin hands of a man, coming from deep violet sleeves with a yellow border, bronze rings on the fingers, held spread over a plain clay bowl of dark water. {HANDS}: exactly two hands. No fire, no smoke, no glow. Dark background.", 'I')
S('B12a', "At a broad, shallow stream below the hills of Samaria: {PHILIP_E}, stands waist-deep in the calm water and lays his hand on the shoulder of a grey-haired woman in a brown dress and head shawl, who has just come up with wet clothes and closed eyes; on the grassy bank {SAMAR}, fully dressed, wait in line. Medium-wide view.",
  "The two stand still in the water and she opens her eyes; the people on the bank wait. The water is a flat painted surface that does not move." + FR)
S('B13a', "In {SAMSQ}: {SIMON_M}, his hair and beard wet, stands close behind the shoulder of {PHILIP_E}, and stares past him, astounded, at a former cripple who walks. {THREE}: three men. Medium view.",
  "The tall man stares, astounded, his lips closed; the man before him looks kindly at the healed man, who stands upright. Exactly three men." + FR)
S('B14a', "In {ROOM}: {PETER}, and {JOHN_Z}, tie up small travelling bundles, while {JAMES_Z}, and {JAMES_B}, stand before them and give them their hands in farewell. {FOUR}: four men. Daylight from the left. Medium view.",
  "The four men stand together; two hold each other by the hand and keep holding. Exactly four men. Lips stay closed." + FR)
S('B15a', "In {SAMSQ}: {PETER}, and {JOHN_Z}, stand with lifted, open hands and closed eyes and pray in the midst of {SAMAR}, who bow their heads. {NOHALO}. Medium-wide view.",
  "The two men pray quietly, their hands still; the people keep their heads bowed as they are painted. No light grows." + FR)
S('B17a', "Close view: {JOHN_Z}, lays both hands gently on the head of a kneeling young Samaritan farmer with a short brown beard, whose lifted face is full of wonder. {TWO}. {NOHALO}. {SAMBG}.",
  "The standing man's hands rest quietly on the other's head and stay there; the kneeling man breathes deeply, his lips closed. No light comes from the hands. Exactly two men." + EYES + FR)
S('B17b', "In {SAMSQ}: a long row of kneeling {SAMAR}, and {PETER}, who bends over an old, weeping man and lays his hands on his grey head; the others look up with shining joy. {NOHALO}. Medium view.",
  "His hands rest on the old man's head and stay there; the others kneel still and look up. No light grows." + FR)
S('B18a', "Close view of {SIMON_M}, half hidden behind the corner of a house, watching with narrowed, greedy eyes something outside the picture on the left. {ONE}. {SAMBG}.",
  "Only his eyes move; he goes on looking to the left. His lips stay closed." + EYES + FR)
S('B18b', "{SIMON_M}, on the right, bows a little and holds out on both palms an open leather purse with weighed pieces of silver to {PETER}, on the left, who stands upright, his arms hanging at his sides. {TWO}. {SAMBG}. Medium view.",
  "The man on the right speaks softly and keeps the purse held out on his own palms from the first frame to the last; the man on the left does not take it, his arms hang at his sides. Nothing falls. Exactly two men." + LIPS + FR)
S('B20a', "Close view of {PETER}, stern, grieved and angry, his heavy brows drawn together, speaking straight at someone outside the picture on the right. {ONE}. {SAMBG}.",
  "He speaks sternly and slowly. His head stays as it is painted." + LIPS + EYES + FR)
S('B21a', "{PETER}, on the left, holds up one open hand in refusal between himself and {SIMON_M}, on the right, who draws the purse back against his own chest, frightened. {TWO}. {SAMBG}. Medium view.",
  "The man on the left speaks, his hand still; the other holds the purse against his chest and his lips stay closed. A clear gap stays between them. Exactly two men." + LIPS + FR)
P('B23a', "Close view: a few pieces of silver lie scattered in the dust beside a dropped leather purse, in cold, grey light. {NOPEOPLE}. {NOWRITE}.", 'D')
S('B24a', "Close view of {SIMON_M}, shaken and pale, his ringed hands clasped together before his chest, pleading. {ONE}. {SAMBG}.",
  "He speaks low and pleading, his hands clasped and still." + LIPS + EYES + FR)
S('B25a', "Outside a small village of plain stone houses among green hills {PETER}, and {JOHN_Z}, sit on a low field wall and speak with a circle of {SAMAR}, who sit in the grass before them. {EMPTYH}. Late golden light. Wide view.",
  "Peter speaks with an open hand; the people sit still and listen." + LIPS + SKY + FR)

# ===== C: 8:26-40 the Ethiopian
S('C26a', "Night in a small, plain house in Samaria: {PHILIP_E}, has sat up on his mat and looks up, startled and listening, to the left, where a soft, white-golden brightness falls on the wall from outside the picture. {ONE}. {FORMLESS}. Medium view.",
  "He sits still and listens; the brightness stays exactly the same size, shape and strength from the first frame to the last. Exactly one man, his lips closed." + EYES + FR)
P('C26b', "{EMPTY}. {DROAD}. The empty road winds away toward a far, flat, hazy coastal plain. Very wide view from above.")
S('C27a', "{PHILIP_E}, strides alone along {DROAD}, seen from the side, going from left to right, his cloak tied up for the journey. {ONE}. Wide view.",
  "He walks steadily on in side view, in the direction he already faces. Exactly one man." + AIR + SKY)
S('C27b', "On {DROAD}: {CHARIOT}, comes slowly along the road, driven by {DRIVER}; on the bench under the sunshade sits {ETHIOP}. {TWO}. Seen from the side. Wide view.",
  "The two horses walk slowly on in the direction they already face and the carriage rolls quietly. Exactly two people, exactly two horses." + AIR + SKY)
P('C27c', "Painted as a memory: a queen's treasury in a mud-brick palace on the upper Nile: {ETHIOP}, stands with a small wooden staff between low wooden chests and baskets of gold rings, ebony and ivory. {ONE}. {NOWRITE}. No statues, no paintings on the walls. Medium view.", 'I')
S('C28a', "Close view of {ETHIOP}, seated in the carriage under the sunshade, bent over an open parchment scroll on his knees, his lips just moving as he reads, his brow furrowed. {ONE}. The back of the scroll is turned to us, so that no writing is seen. Bare hills behind, out of focus.",
  "He reads half aloud, his eyes moving along the lines; the scroll lies still in his hands." + LIPS + EYES + FR)
S('C29a', "Close view of {PHILIP_E}, on the road, standing still with lifted head, listening inwardly, his eyes on something far to the right. {ONE}. Behind him only bare hills and pale sky. {NOHALO}.",
  "He stands quite still like a portrait and listens, looking to the right. His lips stay closed. No light appears." + EYES + SKY + FR)
S('C30a', "{PHILIP_E}, runs along the dusty road beside {CHARIOT}, seen from the side, one hand stretched out to its wooden side, and looks up at {ETHIOP}, who sits with his scroll and turns his head to him, surprised. {TWO}. Medium-wide view.",
  "The man on the road takes two light running steps beside the slowly rolling carriage and speaks; the seated man looks down at him, his scroll on his knees. Exactly two people." + LIPS + AIR + SKY)
S('C31a', "The carriage stands still. {ETHIOP}, leans down from the bench and holds out his open hand to {PHILIP_E}, who sets one foot on the step and takes it. {TWO}. Bare hills behind. Medium view.",
  "The seated man holds the other's hand and speaks kindly; the other stands with one foot on the step. Exactly two men." + LIPS + SKY + FR)
S('C32a', "{ETHIOP}, and {PHILIP_E}, sit side by side on the bench of the carriage, seen from the front; the Ethiopian reads aloud from the open scroll on his knees, whose writing we do not see, and Philip follows with bent head. {TWO}. Medium view.",
  "Only the man in white reads, his lips moving a little; the man beside him listens with closed lips. The scroll lies still. Exactly two men." + EYES + FR)
P('C32b', "Painted as a picture of the prophet's words: one single white sheep is led by a rope along a stony path toward a dark stone gateway under a heavy sky; of the man who leads it only the back is seen, in a grey cloak. Calm, sad. Wide view.")
P('C32c', "Close view of one young white lamb that lies quite still and silent on straw with folded legs, a pair of small iron shears with a single bent blade spring lying unused beside it. {NOPEOPLE}. Soft, dim light.")
P('C33a', "{EMPTY}. A bare, rocky hill outside a city wall, empty, under a black sky with one narrow, pale strip of light at the horizon. No crosses, no beams, no towers. Wide view.", 'I')
S('C34a', "Close view of {ETHIOP}, his hand resting on the scroll, looking at someone beside him on the left with a searching, earnest question. {ONE}. Pale hills behind, out of focus.",
  "He asks quietly and looks to the left; his hand rests on the scroll." + LIPS + EYES + FR)
S('C35a', "In the slowly rolling carriage {PHILIP_E}, speaks with great joy, one hand on the open scroll, the other open before him; {ETHIOP}, beside him, listens, moved, his eyes wet. {TWO}. Late, warm light. Medium-close view.",
  "Only the man in the olive cloak speaks; the other listens like a portrait with closed lips. His face stays exactly as it is painted. Exactly two men." + LIPS + FR)
S('C36a', "On {DROAD}: {ETHIOP}, stands up in {CHARIOT}, and points with a wide, joyful gesture to {WATER}, in the foreground on the right; {PHILIP_E}, beside him, follows his hand with his eyes. Wide view.",
  "The standing man points, his arm still, and speaks; the other looks at the water. The horses stand still. The water is a flat painted surface that does not move." + LIPS + SKY + FR)
S('C38a', "In {WATER}: {PHILIP_E}, and {ETHIOP}, now only in a plain, long white tunic without collar and mantle, stand waist-deep, seen from the side; Philip has one hand on the other's back and one on his folded hands. {TWO}. Quiet late light. Medium view.",
  "The two men stand still in the calm water; the man in white closes his eyes. The water is a flat painted surface that does not move. Exactly two men." + FR)
S('C38b', "Close view of {ETHIOP}, his face and short hair wet, just come up out of the water, his eyes closed, radiant with quiet happiness, the collar of a plain white tunic at his neck, no beads, no mantle. {ONE}. {NOHALO}. Pale rocks behind.",
  "He stands still like a portrait and breathes deeply; the drops on his face stay where they are painted. His lips stay closed." + EYES + FR)
S('C39a', "At the edge of {WATER}: {ETHIOP}, in his plain, wet white tunic, stands alone and looks round in amazement at the empty place beside him; wet footprints of two men lead out of the water, but only one man stands there. {ONE}. Wide view.",
  "He stands and looks at the empty place beside him, amazed. The dry grass bends once in the wind. No one else is seen and no light appears." + SKY)
S('C39b', "{CHARIOT}, seen from behind, rolls away from us down the road toward the south; {ETHIOP}, stands upright beside {DRIVER}, with both arms lifted in joy. {TWO}. Golden evening light, a clear sky. Wide view.",
  "The carriage rolls slowly on away from us; the standing man keeps his arms lifted. Exactly two people." + AIR + SKY)
P('C40a', "{EMPTY}. A long, straight coast in evening light: a sandy shore, small, plain, flat-roofed towns one after the other, green fields and a calm blue sea, seen from a great height. No towers, no large ships. Very wide view.")
S('C40b', "At the harbour wall of a small coast town {PHILIP_E}, sits among fishermen and their wives and speaks to them; calm sea behind. Exactly six people. Clear morning light. Medium view.",
  "He speaks with an open hand; the five others listen, sitting still. The sea is a still painting. Exactly six people." + LIPS + SKY + FR)

# ===== D: 9:1-9 the road to Damascus
S('D01a', "In a bare stone chamber: {SAUL_T}, stands leaning forward on the left, his fists on a plain wooden table, and speaks with burning anger to {CAIAPHAS}, who sits behind the table on the right and listens, unmoved. {TWO}. Grey daylight. {NOWRITE}. Medium view.",
  "Only the man on the left speaks, low and fierce, his fists on the table; the seated man listens with closed lips. Exactly two men." + LIPS + FR)
S('D02a', "Close view of two hands over a wooden table: the hand of an old man from a wide cream linen sleeve lays three folded, sealed papyrus letters into the hand of a younger man from a dark madder-red sleeve. {HANDS}: exactly two hands. {NOWRITE}.",
  "The younger hand closes round the three letters and keeps them; the old hand lets go. The letters stay closed. Exactly two hands.")
S('D02b', "Seen from the side, {SAUL_T}, walks fast from right to left at the head of {MENT}, along a stony road through bare hills, letters in his belt, his eyes fixed ahead. {FOUR}: four men, all on foot. Clear morning light. Wide view.",
  "The four men walk on in side view, in the direction they already face. No one turns to us. Exactly four men." + AIR + SKY)
S('D03a', "Noon on {DAMROAD}. {SAUL_T}, and behind him {MENT}, seen from behind, walk toward the far city. {FOUR}: four men, all on foot. Wide view.",
  "The four men walk slowly on, seen from behind the whole time. The far city stays as it is painted. Exactly four men." + AIR + SKY)
P('D03b', "The road before Damascus in the instant of {LIGHT}. Four small, dark figures of men on foot throw up their arms before their faces and stagger. Very wide view.")
S('D04a', "{SAUL_T}, has fallen to the ground on the stony road and lies on his side, propped on one elbow, one arm lifted before his blinded eyes, in {LIGHT}. {ONE}. No horse, no animal. Medium view.",
  "He lies on the ground and trembles, his arm before his eyes. The light stays exactly the same size, shape and strength from the first frame to the last; no figure and no ray appears in it. Exactly one man." + FR)
S('D05a', "Close view from above of {SAUL_T}, his face turned up toward a white-golden brightness, his eyes shut tight against it, his lips parted in a stammered question. {ONE}. Stony ground round him. {FORMLESS}.",
  "He speaks a few faint words with his eyes shut. The light on his face stays exactly as it is painted." + LIPS + FR)
P('D05b', "Very wide view: nothing but {LIGHT}, over a bare, dark plain, and in the middle, very small, one man lying on his face on a road. {ONE}.")
S('D06a', "Close view of the two hands of {SAUL_T}, dug into the dust of the road, three folded letters lying crumpled under one of them, in strong white-golden light. {HANDS}: exactly two hands. {NOWRITE}.",
  "The fingers slowly loosen in the dust and lie still. The letters stay where they are. Exactly two hands.", 'I')
S('D07a', "{MENT}, stand close together on the road, speechless, their mouths half open, one with a hand at his ear, one looking about with frightened eyes; nobody else is to be seen. {THREE}: three men. Bright, bare plain behind. Medium view.",
  "The three men stand frozen and listen; only their eyes move. No one speaks. Exactly three men." + SKY + FR)
S('D08a', "Close view of {SAUL_T}, on his knees on the road in ordinary daylight, dust in his beard, {BLINDS}, one hand feeling the empty air before him. {ONE}. Bare plain behind.",
  "He kneels and turns his empty hand slowly in the air before him; his eyes stay open, dull and fixed on nothing. Exactly one man." + SKY + FR)
S('D08b', "Seen from the side, {SAUL_T}, {BLINDS}, is led by the hand by one bearded companion in a grey travelling cloak toward {DAMGATE}, on the right; two more companions follow at a distance. {FOUR}: four men. Late afternoon. Medium-wide view.",
  "The companion holds the blind man's hand and both take one slow, careful step in the direction they already face. Exactly four men." + AIR + SKY)
S('D09a', "In {DROOM}: {SAUL_T}, sits on the floor against the wall, {BLINDS}, his hands open on his knees; a full cup and a whole loaf of bread stand untouched beside him. {ONE}. Medium-wide view.",
  "He sits quite still and breathes; the cup and the bread stay untouched. Exactly one man." + FR)
P('D09b', "The same small, bare, plastered room by night: a low bed that has not been slept in, a full cup and a whole, dry loaf on a mat, a faint blue night light on the wall. {NOPEOPLE}. {NOWRITE}.", 'I')

# ===== E: 9:10-19 Ananias
S('E10a', "In a plain, whitewashed room at first light {ANANIAS_D}, kneels on a mat in prayer and lifts his head, startled, toward a soft white-golden brightness that falls on him from outside the picture above. {ONE}. {FORMLESS}. {NOWRITE}. Medium view.",
  "He kneels still and looks up, one hand at his chest. The brightness stays exactly the same size, shape and strength. Exactly one man." + LIPS + EYES + FR)
P('E11a', "{DAMST}, long and straight, almost empty in the early morning; one plain, closed wooden door in the foreground on the right. {NOPEOPLE}. Wide view.")
S('E11b', "In {DROOM}: {SAUL_T}, kneels upright with closed eyes and folded hands and prays. {ONE}. {NOHALO}. Medium-close view.",
  "He kneels still, his lips moving a very little, his eyes closed the whole time. No light grows. Exactly one man." + FR)
P('E12a', "{ANANIAS_D}, seen faintly as in a dream in pale, misty light, bends down and stretches out both open hands toward us. {ONE}. No halo, no rays. Medium view.")
S('E13a', "Close view of {ANANIAS_D}, deeply worried, speaking up toward someone unseen above, both hands lifted a little in protest. {ONE}. A bare, whitewashed wall behind, soft light on his face.",
  "He speaks anxiously and quietly, his hands still. The light on his face stays exactly as it is painted." + LIPS + EYES + FR)
P('E13b', "Painted as a dark memory: a narrow street of limestone houses at night with doors torn open, a dropped shawl on the threshold; far off the backs of guards who lead people away. No faces are seen. Wide view.", 'I')
P('E14a', "Close view on a plain wooden table in grey light: three folded, sealed papyrus letters and beside them a coil of rough rope. {NOPEOPLE}. {NOWRITE}.", 'I')
S('E15a', "Painted as something still to come, in soft, pale golden light: {SAUL_T}, stands small, his open hand lifted, before a king on a plain stone seat, soldiers and people of many lands, all looking at him. The picture fades into haze at the edges. {NOWRITE}. Wide view.",
  "The small man stands and speaks, his hand still; all the others are a still painting." + LIPS + FR, 'I')
P('E16a', "Painted as something still to come: a lonely, stony road under a stormy sky, a broken chain and a worn pair of sandals lying at its edge. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')
S('E17a', "Before a plain wooden door in {DAMST}, {ANANIAS_D}, stands, his hand lifted to knock, and gathers his courage. {ONE}. Medium view, from the side.",
  "He stands before the closed door, his lifted hand still, and breathes in deeply. The door stays closed. Exactly one man." + FR, 'I')
S('E17b', "In {DROOM}: {ANANIAS_D}, bends down on the left and lays both hands on the head of {SAUL_T}, who sits on the low bed on the right, {BLINDS}. {TWO}. {NOHALO}. Medium view.",
  "The old man speaks gently, both hands resting on the other's head and staying there; the seated man does not move, his lips closed. No light comes from the hands. Exactly two men." + LIPS + FR)
S('E17c', "Close view of the kind, wrinkled face of {ANANIAS_D}, near and moved, his fear gone, saying a word of welcome. {ONE}. {DROOMBG}.",
  "He speaks one short, gentle sentence. His head stays as it is painted." + LIPS + EYES + FR)
S('E18a', "Very close view of the face of {SAUL_T}: his eyes are clear and seeing again, wide and wet with wonder; two or three small, dry, whitish flakes like thin scales lie on his cheek. {ONE}. {DROOMBG}.",
  "He stands still like a portrait and looks straight ahead with clear, living eyes. The small flakes stay where they are painted." + EYES + FR)
S('E18b', "At a quiet river between green gardens outside Damascus {ANANIAS_D}, stands to his waist in the water beside {SAUL_T}, whose hair and beard are dripping wet and whose eyes are closed; both are fully dressed. {TWO}. Morning light. Medium view.",
  "The two men stand still in the calm water. The water is a flat painted surface that does not move. Exactly two men." + FR)
S('E19a', "In {DROOM}: {SAUL_T}, sits at a low table, seen from the front, and eats a piece of bread hungrily, his eyes clear; {ANANIAS_D}, beside him, sets a bowl of olives before him. {TWO}. Medium view.",
  "He holds the bread in both hands and chews with closed lips; the old man's hands rest on the bowl. Exactly two men." + EYES + FR)
S('E19b', "In a plain house in Damascus {SAUL_T}, sits on a mat in a circle with six {BELIEVERS}, men and women, who look at him, still a little shy; a young woman of about thirty hands him bread. Exactly seven people. Warm evening light. Medium-wide view.",
  "The people sit still; he takes the bread and keeps it. Exactly seven people. Lips stay closed." + FR, 'I')

# ===== F: 9:20-31 Saul preaches
S('F20a', "In {SYNG}: {SAUL_T}, stands in the middle of the floor and speaks with fire, both hands open; on the benches along the walls Jewish men in tasselled mantles stare at him, dumbfounded. Wide view.",
  "He speaks with fire, his open hands still; the men on the benches sit frozen." + LIPS + FR)
S('F20b', "Close view of {SAUL_T}, clear-eyed and glad, speaking one short, certain sentence. {ONE}. {SYNBG}. {NOHALO}.",
  "He speaks one short sentence. His head stays as it is painted." + LIPS + EYES + FR)
S('F21a', "Close view of three astonished men on a stone bench: one grey-bearded man in a brown mantle whispers behind his hand to the next, the third shakes his head. {THREE}: three men. {SYNBG}.",
  "One whispers to his neighbour; the others look straight ahead, astonished. Exactly three men." + LIPS + FR)
S('F22a', "In {SYNG}: {SAUL_T}, on the left, bends over a closed scroll on a plain wooden table, one finger laid on it, and speaks to four bearded men on the right, who have no answer. Exactly five men. {NOWRITE}. Medium view.",
  "He speaks quickly and surely, his finger on the closed scroll; the four others stand silent with closed lips. Exactly five men." + LIPS + FR)
S('F23a', "Night: five men in dark mantles stand with their heads together in a corner of a street, lit from the side by one small clay lamp; only two faces are half seen. Exactly five men. {EMPTYH}. Medium view.",
  "One speaks low; the others listen and nod a very little. The lamp flame stays small and steady. Exactly five men." + LIPS + FR)
S('F24a', "Dusk at {DAMGATE}: three men in dark mantles stand in the shadow beside the open gate and watch everyone who goes out; an old woman with a donkey passes. {FOUR}. Medium-wide view.",
  "The three men stand and watch; the old woman stands beside her donkey. No one steps forward. Exactly four people." + SKY + FR)
S('F25a', "Deep night under a clear sky with a few small stars: the high, plain, dark city wall of Damascus, seen from below; from one small, square window opening near the top a large, round, woven basket with {SAUL_T}, crouching in it, hangs on two ropes halfway down the wall. {ONE}. Wide view.",
  "The basket hangs on its ropes and sinks very slowly a little way down the wall; the man in it holds on and keeps still. Every star stays exactly where it is. Exactly one man." + FR)
S('F25b', "Close view inside a dark room: the hands and faces of three bearded men, who lean over the sill of a small, square window opening and let a taut rope run slowly through their hands, tense and silent. {THREE}: three men. Dim blue night light.",
  "The three men hold the taut rope and let it slip a hand's breadth; they look down in silence. Exactly three men. Lips stay closed." + FR)
P('F26a', "Seen from behind and above, one man in a charcoal-grey mantle walks alone up the road toward Jerusalem, a walled city of pale limestone with flat-roofed houses and the plain, square white temple above them. {ONE}. No domes, no towers. Early morning. Very wide view.")
S('F26b', "In {ROOM}: {SAUL_T}, stands alone near the door on the left, his hand half lifted in greeting; on the right six {BELIEVERS}, draw back from him close together, a mother with her arm before her child. {NOSMILE}. Medium-wide view.",
  "The man on the left stands with half-lifted hand; the others stand close together and look at him with fear. A wide, empty space stays between them. No one takes a step." + FR)
S('F27a', "In {ROOM}: {BARNABAS}, tall and broad, in the middle, has one arm round the shoulders of {SAUL_T}, on his left, and speaks for him to {PETER}, and {JAMES_B}, who stand on the right and listen. {FOUR}: four men. Medium view.",
  "Only the tall man in sea-green speaks, his arm round the shorter man's shoulders and staying there; the three others keep their lips closed. Exactly four men." + LIPS + FR)
S('F27b', "Close view: {PETER}, on the right, takes the right hand of {SAUL_T}, on the left, in both of his and looks him in the face, moved. {TWO}. {RBG}.",
  "The two men hold each other's hands from the first frame to the last and look at one another; their lips stay closed. Exactly two men." + EYES + FR, 'I')
S('F28a', "On a street of pale limestone in Jerusalem {SAUL_T}, walks openly beside {PETER}, among the people, and both talk with a man who has stopped before them. {THREE}: three men in front. Clear morning light. Medium-wide view.",
  "The three men stand and talk; Saul speaks, the two others listen. Exactly three men in front." + LIPS + SKY + FR)
S('F29a', "In {SYNG}: {SAUL_T}, on the left, in debate with four {GRECIAN}, on the right, whose faces are dark with anger; one of them has clenched his fist at his side. Exactly five men. Medium-wide view.",
  "Saul speaks earnestly; the four others stand still, their lips pressed together. No one steps forward. Exactly five men." + LIPS + FR)
S('F30a', "At a stone quay in the early morning: {BARNABAS}, and two bearded brothers in brown mantles, take leave of {SAUL_T}, who stands with a bundle on his shoulder beside the side of a plain wooden trading ship with a furled sail. {FOUR}: four men. Calm water. Medium-wide view.",
  "The four men stand together; Saul lays his hand on the tall man's arm and keeps it there. The ship and the water are a still painting. Exactly four men." + SKY + FR)
P('F30b', "{EMPTY}. A single small trading ship with one square, plain sail, tiny on a wide, calm, blue-green sea, sails north along a far, mountainous coast in golden morning light. Very wide view from above.")
P('F31a', "{EMPTY}. The whole land from a great height in clear, peaceful morning light: green hills, a long blue lake far away in the north, small flat-roofed villages with thin fields and olive groves. No towers, no domes. Very wide view.")
S('F31b', "Evening in a village courtyard: {BELIEVERS}, of three generations sit together on mats and listen to an old man who speaks to them; a mother rocks a sleeping child. {EMPTYH}. Deep peace. Medium-wide view.",
  "The old man speaks quietly; the others sit still; the mother rocks the child a very little." + LIPS + FR)

# ===== G: 9:32-43 Peter at Lydda and Joppa
S('G32a', "{PETER}, seen from the side, walks alone with a staff along a road through a wide green plain toward a small town of flat-roofed houses among olive trees. {ONE}. Morning light. Wide view.",
  "He walks steadily on in side view, in the direction he already faces; the staff stays straight and plain. Exactly one man." + AIR + SKY)
S('G33a', "In a poor, dim room a thin, pale man of about fifty with a grey-brown beard lies on a worn mat on the floor under a brown blanket, his arms limp, his eyes turned to the doorway, where {PETER}, stands and looks at him. {TWO}. Medium view.",
  "The man on the mat only turns his eyes; the other stands still in the doorway. Exactly two men." + FR)
S('G34a', "In a poor, dim room {PETER}, on the right, bends forward with one open hand and speaks to a thin man of about fifty with a grey-brown beard in a long grey tunic, on the left, who has got up from his mat and stands on both feet, holding the rolled-up mat in his arms, amazed. {TWO}. Medium view.",
  "The thin man stands upright and holds the rolled mat in both arms, amazed; the other looks at him. Neither touches the other. Exactly two men." + LIPS + FR)
S('G35a', "In a village street in the plain of Sharon a crowd of men and women of every age has gathered round a thin, grey-brown-bearded man in a grey tunic, who stands among them with a rolled mat under his arm; {PETER}, beside him points upward with an open hand. {EMPTYH}. Wide view.",
  "Peter speaks, his hand still; the people look at the healed man and stay where they stand." + LIPS + SKY + FR)
S('G36a', "In {UPJOP}: {TABITHA}, alive and well, sits on a low stool by the light of the doorway and sews a small red wool tunic with a bone needle, content. {ONE}. Beside her lies a neat pile of {CLOTHES}. Medium view.",
  "She sits still and looks at the cloth in her hands; the needle rests. The cloth stays the same size and colour. Exactly one woman." + FR)
S('G36b', "At a poor doorway in Joppa {TABITHA}, lays a folded blue wool tunic round the shoulders of a shivering old widow in dark grey. {TWO}. A sand-coloured wall behind. Medium view.",
  "She holds the cloth round the old woman's shoulders with both hands and keeps it there; the old woman looks up at her. Exactly two women. Lips stay closed." + FR)
S('G37a', "In {UPJOP}: on a low bed lies {TABITHA}, dead, her eyes closed, her face pale and peaceful, covered to the chest with a clean white linen cloth, her hands folded on it; two old women in dark shawls kneel beside her with bowed heads. {THREE}. Medium-wide view.",
  "The two old women kneel still with bowed heads. The woman on the bed does not move at all. Exactly three women." + FR)
S('G38a', "On a road through a green plain two bearded men in dusty brown and blue tunics stand out of breath before {PETER}, on the right, one with his hand stretched out toward the way they came, urging him. {THREE}: three men. Medium view.",
  "The foremost of the two speaks urgently; Peter listens with closed lips. Exactly three men." + LIPS + SKY + FR)
P('G38b', "{EMPTY}. {JOPPA}. Seen from the road on the land side in late afternoon light. Wide view.")
S('G39a', "In {UPJOP}: four weeping {WIDOWS}, stand round {PETER}, and hold up to him {CLOTHES}, one of them pressing a small tunic to her heart; he looks at the clothes, moved. Exactly five people. Medium view.",
  "The widows hold the clothes up before him and keep them; he lays one hand on a sleeve. Exactly five people. Lips stay closed." + FR)
P('G39b', "Close view: the thin, wrinkled hands of an old woman spread a small, finely sewn blue tunic over her dark-grey lap, the fingertips on the neat seam. {HANDS}: exactly two hands.", 'I')
S('G40a', "In {UPJOP}: {PETER}, kneels alone on the floor in prayer, seen from the side, his head bowed over his folded hands; behind him, out of focus, a low bed with a still shape under white linen. {ONE}. {NOHALO}. The door is shut. Medium view.",
  "He kneels still and prays, his lips moving a very little. The shape on the bed does not move. No light grows." + FR)
S('G40b', "Close view of {TABITHA}, lying on a low bed with a plain white linen sheet, her eyes just opened, clear and quiet, the colour come back into her face; she looks to the right. {ONE}. {JOPBG}.",
  "She lies still, breathes, and her open eyes look to the right. Her lips stay closed. No light appears." + EYES + FR)
S('G41a', "In {UPJOP}: {PETER}, on the right, holds the hand of {TABITHA}, who sits upright on the edge of the low bed on the left, the white cloth about her shoulders over her dress, and is about to stand. {TWO}. Soft daylight. Medium view.",
  "The two hold each other by the hand from the first frame to the last; she straightens a very little and looks at him. Exactly two people. Lips stay closed." + FR)
S('G41b', "In {UPJOP}: {TABITHA}, stands alive in the middle of the room and holds out both hands; {WIDOWS}, four of them, press round her, laughing and weeping, and {PETER}, stands back on the right and looks on. Exactly six people. Medium-wide view.",
  "Two of the widows hold her hands; the others stand close, moved. Everyone stays where she stands. Exactly six people." + FR)
S('G42a', "On a steep street of sand-coloured houses in Joppa, above the sea, people stand in the doorways and at the corners and tell one another the news; a woman runs up the steps with one arm lifted. {EMPTYH}. Clear morning light. Wide view.",
  "The people talk to one another quietly; the woman on the steps stands with lifted arm. Everyone stays where he is." + LIPS + SKY + FR)
S('G43a', "At the edge of Joppa by the calm sea: {PETER}, sits in the evening on a stone bench before the plain house of a tanner beside a stout, bald, grey-bearded man in a stained leather apron over a brown tunic; stretched hides dry on wooden frames behind them. {TWO}. Golden light. Medium-wide view.",
  "The two men sit side by side and look out over the sea; one speaks a few quiet words. The hides and the sea are a still painting. Exactly two men." + LIPS + SKY + FR)

NOTES = [
 "Text: Acts 8:1-40 and 9:1-43, both chapters complete, one beat per verse, cut from the BSB by program (pipeline/author.py). 8:37 is not in the BSB main text (a footnote there) and is not spoken. 8:6: the local BSB snapshot misprints one word ('cloase'); that single word is left out (ellipsis on screen), restore it if the snapshot is corrected.",
 "Speakers: N narrator; JS the risen Jesus (9:4-6, and 'the Lord' of 9:10-16, whom 9:17 names as Jesus); G the Spirit (8:29, the voice used for God); AN the angel (8:26); PE Peter; SM Simon the sorcerer; ET the Ethiopian; PH Philip; SA Saul; AD Ananias; CR people.",
 "Still ids: A = 8:1-8, B = 8:9-25, C = 8:26-40, D = 9:1-9, E = 9:10-19, F = 9:20-31, G = 9:32-43, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. Lean unit (budget): pictures of things, places and foretold scenes have no clip.",
 "New sheets: SAUL_T (Saul, later Paul, about thirty; the 'young man' of 7:58 in Acts 7; Acts 11-13 may reuse him, an older stage for Acts 15 on should be derived from this sheet), SIMON_M, ETHIOP, ANANIAS_D (not the Ananias of Acts 5 or of Acts 23) and TABITHA. The New Testament describes none of them (I). PHILIP_E is the sheet of s09e01d, BARNABAS of s09e01b, JAMES_B of s09e01a.",
 "8:2 the body of Stephen is a wholly wrapped shape. 8:3 no blow is shown. 8:7 the unclean spirits are not pictured. 8:9-11 Simon's sorcery is shown only by its effect on people; no magic light is painted. 8:16-17 the coming of the Spirit is not explained or pictured, only faces and hands. 8:12, 8:38 and 9:18 baptism is painted as standing in water, fully clothed; the manner is not decided.",
 "8:26 the angel and 8:29 the Spirit are light outside the picture and a listening face. 8:27 'Ethiopian' is the kingdom on the upper Nile (Nubia, Meroe), so he is a dark-skinned African man (T/I); 'eunuch' is spoken as written and he is painted clean-shaven (I). His carriage has room for two seated men (I, from 8:31). 8:32-33 Isaiah's words are painted as a sheep, a lamb and an empty hill, because 8:35 applies them to Jesus. 8:39 Philip is simply gone; how is not shown.",
 "9:3-7 the light is formless and the risen Jesus is not pictured: 9:17 and 9:27 say Saul saw Him, 9:7 that the others saw no one; the film shows what the men beside him could see. No horse, because the text names none. 9:7 the men stand (26:14 has all fall; not harmonised). 9:12 and 9:15-16 are painted as foretold. 9:18 the scales are a few dry flakes (the text says 'something like scales').",
 "9:23-25 and 9:29: those who plot are a few men by night, not a people; the text's words are spoken as written. 9:36-41 Tabitha is a mature woman; her body is covered; the raising is shown by her opened eyes and Peter's hand, without any light.",
]
finish(ID, "Saul on the Damascus Road", "Acts 8-9", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 8 and 9, complete (8:37 is not in the BSB main text).", "The imagery is artistic interpretation."], a['style'])
