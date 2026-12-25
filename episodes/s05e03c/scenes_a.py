"""2 Samuel 4 and 5. S(id, verses, tag, refs, prompt, motion)"""
from kit import S, R
R('DAVID_E', ['DAVID_K'], "He is the same man as in the attached portrait, a few years older, now without the gold band, without the blue mantle and without the leather belt: only the white linen robe and the white linen ephod.")
R('RECHAB', [], "Fully dressed, his sword in its sheath, his hands empty.")
R('BAANAH', [], "Fully dressed, his dagger in its sheath, his hands empty.")
R('UZZAH', [], "His hands are empty.")
R('AHIO', [], "His hands are empty.")
R('OBED', [], "His hands are empty.")
R('ZADOK', [], "His hands are empty. No crown, no jewels, no breastpiece.")
R('ASAPH', [], "His hands are empty.")

V = '4:'
S('A01a', V+'1', 'T', ['ISHB'], "In {GHALL}: {ISHB}, sinks back in the high-backed chair with his arms fallen limp on its sides, his face grey with fear at the news he has just heard; before him on the left a dusty Israelite messenger in a brown wool tunic kneels with bowed head. {TWO}. {UNARMED}. Medium wide view.",
  "The seated man breathes shallowly and his eyes sink to the floor; his arms stay limp. The messenger stays kneeling with his head bowed.")
S('A01b', V+'1', 'T', ['ISHB'], "Close view, head and shoulders, of {ISHB}, his mouth slack, his eyes wide and lost, his courage gone. {ONE}. Behind him only a dim rough stone wall. {NOHALO}.",
  "He swallows, blinks slowly and lowers his eyes. His lips stay closed.")
S('A01c', V+'1', 'T', [], "In a street of {MAHANAIM}, under a grey sky: Israelite men and women in brown, grey and cream wool stand in small, silent groups with bowed heads and worried faces, some with a hand at the mouth. {UNARMED}. Wide view.",
  "The people stand almost still; a few turn their heads slowly to one another. No one smiles. No one walks.")
S('A02a', V+'2', 'T', ['RECHAB', 'BAANAH'], "On a stony track through dry hills: {RECHAB}, on the left, and {BAANAH}, on the right, stand side by side in front of a band of bearded Benjamite raiders in brown and ochre wool tunics with simple wooden spears held upright. The two captains look hard at us. Medium wide view.",
  "The two captains stand still and breathe; the men behind them stay where they are and every spear stays upright.")
S('A02b', V+'2', 'I', ['RECHAB'], "Close view from the chest up of {RECHAB}, out of doors in hard sunlight, his eyes narrowed, weighing something, his lips closed. {ONE}. {OPENBG}. {NOHALO}.",
  "He narrows his eyes a little and looks slowly to the side. His lips stay closed.")
S('A02c', V+'2', 'T', [], "Beeroth, a small old village of low flat-roofed houses of rough field stone around a stone-ringed well, on a bare limestone hill of Benjamin in evening light; it lies quiet and half empty, with one open doorway and dry grass growing before it. No towers, no domes, no arches. {EMPTY}. Wide view.",
  "Almost nothing moves: only a few dry grass stems in the foreground sway a little. The village and the sky stay exactly as they are painted.")
S('A03a', V+'3', 'T', [], "Seen from behind, a long line of families with bundles on their backs, children by the hand and two laden donkeys goes away from us down a stony road toward a distant low town on a plain, leaving their home. Men, women and children in brown, grey and cream wool: we see only their backs. Wide view, late light.",
  "The families walk slowly on, away from us, in the direction they already face. No one turns round and no one new comes in.")
S('A04a', V+'4', 'T', [], "In the doorway of a plain stone house: a dusty messenger in a torn brown tunic points back over his shoulder with a face of alarm, and {NURSE}, stands before him with both hands at her cheeks in horror; behind her skirt stands {MEPHI}, looking up. {THREE}. {UNARMED}. Medium view.",
  "The messenger speaks a few urgent words; the woman stands frozen with her hands at her cheeks; the little boy looks up at her.")
S('A04b', V+'4', 'T', [], "On a steep outdoor stairway of rough stones between house walls, in side view: {NURSE}, hurries down the steps from left to right with {MEPHI}, in her arms, looking back in fear, her dress gathered in one hand. Exactly two people, one woman and one boy. No one else. Medium wide view.",
  "The woman hurries down two steps in side view, holding the boy tightly against her. She stays fully in the picture.")
S('A04c', V+'4', 'T', [], "At the foot of rough stone steps: {MEPHI}, sits on the ground with his face twisted in pain, both hands holding his shins, his feet turned inward; {NURSE}, kneels beside him and reaches out to him, dismayed. Exactly two people. {NOBLOOD}. Medium view.",
  "The woman bends over the boy and lays one hand on his back; the boy holds his legs. His face stays dry. Neither stands up.")
S('A04d', V+'4', 'I', [], "Months later in a sunny village yard: in the foreground on the right {MEPHI}, sits on a low stone wall with his thin legs hanging and a small wooden crutch beside him, watching quietly; far off on the left three other small boys run after a ball of rags. Medium wide view.",
  "The boy on the wall sits still and watches; the far boys run a few steps, staying small and far away.")
S('A05a', V+'5', 'T', ['RECHAB', 'BAANAH'], "In blazing white noon light on an empty street of rough brown stone houses: {RECHAB}, and beside him {BAANAH}, walk toward the plain wooden door of {IHOUSE}, seen from the side, walking from left to right, their shadows short under their feet. {TWO}. {NOSWORD}. Wide view.",
  "The two men walk on a few steps toward the door in side view, without turning toward us. The street stays empty.")
S('A05b', V+'5', 'T', ['ISHB'], "In a dim bedchamber with a closed shutter and one thin line of noon sun on the wall: {ISHB}, fully dressed in his long robe, lies asleep on his back on a low wooden bed, one hand on his chest, his face peaceful. {ONE}. Plain stone walls, a clay water jug by the bed. Medium view.",
  "The sleeping man's chest rises and falls slowly. He does not wake or move.")
S('A06a', V+'6', 'T', ['RECHAB', 'BAANAH'], "Inside a storeroom with rough stone walls, heaps of golden wheat and full grain sacks: {RECHAB}, bends over an open sack with a basket in his hands and glances sideways; {BAANAH}, stands behind him and looks back toward the inner door. {TWO}. {NOSWORD}. Medium view.",
  "The bending man turns only his eyes to the side; the other keeps looking at the inner door. The wheat lies still and the basket stays in his hands.")
S('A06b', V+'6', 'T', ['RECHAB', 'BAANAH'], "Seen from inside a dim room: in the half-open wooden doorway stand {RECHAB}, and close behind him {BAANAH}, dark against the bright light behind them, looking into the room at something outside the picture, each with a hand on the hilt of his sheathed weapon. {TWO}. {NOSWORD}. {NOBODY}. Medium view.",
  "The two men stand in the doorway, breathing slowly, their hands resting on the hilts. No weapon is drawn and no one steps forward.")
S('A06c', V+'6', 'T', ['BAANAH'], "Seen from behind and from the side in a narrow, shadowed alley between brown stone walls: two bearded men in dark wool cloaks hurry away from us, close to the wall, the nearer one looking back over his shoulder: {BAANAH}. {TWO}. {NOSWORD}. Medium wide view.",
  "The two men hurry on a few steps away from us down the alley. The nearer one turns his face forward again.")
S('A07a', V+'7', 'I', [], "A silent, dim bedchamber: a low wooden bed with a crumpled wool blanket hanging half to the floor, a clay water jug lying overturned on its side, the wooden door standing wide open to white noon light. {NOMAN}. {NOBLOOD}. Medium wide view.",
  "Nothing moves. The bed, the blanket, the jug and the door stay exactly as they are painted.")
S('A07b', V+'7', 'T', [], "Deep night in the Arabah, a wide, barren valley between black mountains under a clear starry sky with a thin moon: two small men in dark cloaks walk fast along a pale track from left to right, the first with {SACK}, slung over his shoulder. {TWO}. {OPENBG}. Very wide view.",
  "The two small men walk steadily on along the track in side view, staying small. The stars and the moon stay fixed: no streak of light crosses the sky.")
S('A07c', V+'7', 'T', ['RECHAB', 'BAANAH'], "Night, close view from the chest up of two men walking in cold blue moonlight: {RECHAB}, with a coarse dark wool sack over his shoulder, eager and grim, and at his shoulder {BAANAH}, uneasy. {TWO}. Behind them only dark desert hills. {NOBLOOD}. {NOHALO}.",
  "The two men breathe hard and look straight ahead; the thin man glances once at his brother. Their lips stay closed.")
S('A08a', V+'8', 'T', ['DAVID_K', 'RECHAB', 'BAANAH'], "In {HHALL}: on the right {DAVID_K}, stands before his chair; on the left, facing him, {RECHAB}, and {BAANAH}, kneel on one knee, and on the floor before them lies {SACK}. {THREE}. {NOSWORD}. {NOBLOOD}. Medium wide view.",
  "The two kneeling men look up at the king; the king looks down at the sack and does not move. The sack stays tied and still.")
S('A08b', V+'8', 'T', ['RECHAB'], "Close view from the chest up of {RECHAB}, kneeling and looking up to the right, speaking eagerly with one open hand held out, sure of a reward. {ONE}. {HHALLBG}. {NOHALO}.",
  "He speaks eagerly in a low voice, his open hand moving a little.", 'L')
S('A08c', V+'8', 'I', [], "Close view of a floor of flat stones: {SACK}, lies there, and at the edge of the picture are seen only the laced sandals and cloak hems of men who kneel. No faces. {NOBLOOD}. Low, cold light from the side.",
  "Nothing moves. The sack stays closed, dry and still.")
S('A08d', V+'8', 'T', ['DAVID_K'], "Close view from the chest up of {DAVID_K}, looking down at something outside the frame, his face stiff with horror and rising anger. {ONE}. {HHALLBG}. {NOHALO}.",
  "He draws a slow breath and his jaw tightens; he lifts his eyes from the floor and looks straight to the left. He does not smile. His lips stay closed.")
S('A09a', V+'9', 'T', ['DAVID_K', 'RECHAB', 'BAANAH'], "In {HHALL}: {DAVID_K}, stands on the right with his right hand raised as in an oath and speaks sternly; before him on the left {RECHAB}, and {BAANAH}, have risen and stand with uncertain faces. {THREE}. {NOSWORD}. Medium view.",
  "The king speaks a few stern words, his raised hand steady; the two other men listen with closed lips and do not move.", 'L')
S('A09b', V+'9', 'I', ['DAVID_C'], "{DAVID_C}, stands alone on a high desert rock at first light with his face turned up and both hands open, a man who has escaped. Far below lies a maze of bare, dark gullies. {MEMORY}. {ONE}. {OPENBG}. Wide view.",
  "He stands still and breathes deeply, his face turned up. The dawn light stays as it is painted.")
S('A10a', V+'10', 'T', ['AMAL'], "{MEMORY}: before a low, blackened mud-brick wall {AMAL}, kneels and holds out in both hands a plain narrow gold crown band, looking up with a sly, hopeful smile. {ONE}. {ZIKBG}. Medium view.",
  "The kneeling man holds the gold band out in both hands and looks up; it stays the same size and shape in his hands.")
S('A10b', V+'10', 'T', ['DAVID_K'], "Close view, head and shoulders in three-quarter profile, of {DAVID_K}, speaking low and bitterly, his eyes hard. {ONE}. {HHALLBG}. {NOHALO}.",
  "He speaks low and bitterly, looking to the left.", 'L')
S('A10c', V+'10', 'I', [], "{MEMORY}: on the dusty ground among burnt mud bricks lie a scrap of torn black-and-ochre striped wool cloth and one worn sandal. {NOMAN}. {NOBLOOD}. Close view, low evening light.",
  "Nothing moves. The cloth and the sandal stay exactly as they are painted.")
S('A11a', V+'11', 'T', ['DAVID_K', 'RECHAB', 'BAANAH'], "Seen from beside the king: {DAVID_K}, on the right, points straight at the two brothers with his outstretched arm, his face burning with anger; {RECHAB}, and {BAANAH}, on the left, shrink back with fear in their eyes. In {HHALL}. {THREE}. {NOSWORD}. Medium view.",
  "The king keeps his arm outstretched and speaks; the two brothers stand frozen in fear. No one walks.", 'L')
S('A11b', V+'11', 'T', ['BAANAH'], "Close view from the chest up of {BAANAH}, pale and sweating with fear, his eyes wide, his hands half raised and empty. {ONE}. {HHALLBG}. {NOHALO}.",
  "He breathes fast through his nose and his eyes dart to the side. His lips stay closed; his hands stay empty.")
S('A11c', V+'11', 'I', ['DAVID_K'], "Close view from the chest up of {DAVID_K}, full of grief and anger for a murdered man, one closed fist at his chest. {ONE}. {HHALLBG}. {NOHALO}.",
  "He speaks slowly and gravely, his fist resting on his chest.", 'L')
S('A12a', V+'12', 'T', [], "Seen from behind in {HHALL}: six {DMEN}, lead two bearded men in dark cloaks, their hands tied behind their backs, away from us toward a bright doorway. We see only backs. {NOSWORD}. {NOBLOOD}. Medium wide view.",
  "The men walk slowly on toward the doorway, away from us. No one turns round.")
S('A12b', V+'12', 'I', [], "The pool in Hebron at dusk: a wide, square, still pool of dark water with a low rim of rough stones below a hill town of flat-roofed stone houses; far on the other side a small, silent crowd in brown and grey wool stands with their backs to us and looks at something beyond them that cannot be seen. {NOBODY}. {NOBLOOD}. Very wide view, heavy evening sky.",
  "Almost nothing moves. The water is a still, painted surface that does not change; the far crowd stands still with their backs to us.")
S('A12c', V+'12', 'T', ['DAVID_K'], "Before {TOMB}: {DAVID_K}, stands with bowed head on the left while two bearded men in grey wool tunics kneel at the dark opening and lay inside it, with care, a small bundle wrapped in clean white linen, its contents not seen. {THREE}. {NOBLOOD}. Soft grey light. Medium wide view.",
  "The two kneeling men hold the white bundle still at the opening; the king stands with bowed head. The bundle stays wrapped.")

V = '5:'
S('B01a', V+'1', 'T', [], "Seen from the walls of an old hill town: from every side long lines of people come over the green hills of Judah along the roads toward the gate, men, women, elders with staffs, laden donkeys, too many to count. Morning light. No flags. {UNARMED}. Very wide view from above.",
  "The long lines move slowly on toward the town in the direction they already face, staying small and far away.")
S('B01b', V+'1', 'T', ['DAVID_K'], "In front of the stone gate of {HEBRON}: on the right {DAVID_K}, stands and listens; on the left an old white-bearded elder in a brown robe speaks for the many, his open hand on his own forearm, and behind him stand close together {JELDERS}, and other Israelite men of all the tribes. {UNARMED}. Medium wide view.",
  "The old elder speaks a few warm words, his hand on his own forearm; the king and the others listen with closed lips.", 'L')
S('B02a', V+'2', 'T', ['DAVID_C'], "{MEMORY}: {DAVID_C}, walks at the head of a column of bearded Israelite soldiers in wool tunics {ARMS}, leading them out of a small stone gate toward us, his face eager, a sheathed sword at his belt. Medium wide view.",
  "The young commander takes a few slow steps toward us at the head of his men, staying the same size; every spear stays upright.")
S('B02b', V+'2', 'T', ['DAVID'], "{MEMORY}: {DAVID}, stands on a green hillside among his grazing white sheep with a plain straight staff in his hand, his face lifted. {GODLIGHT} rests on him and on the flock. {FORMLESS}. {ONE}. No buildings. Wide view.",
  "The shepherd stands still with lifted face; the sheep go on grazing. The light stays exactly as it is painted: no rays and no shape in it.")
S('B02c', V+'2', 'I', ['DAVID_K'], "Seen from behind a crowd: over the heads and shoulders of many Israelite men and women who stand with their backs to us, {DAVID_K}, is seen on a low stone step before a town gate, looking out over them kindly as a shepherd looks over his flock. {UNARMED}. Wide view.",
  "The king looks slowly over the people. The crowd stands still with their backs to us the whole time.")
S('B03a', V+'3', 'T', ['DAVID_K'], "In {HHALL}: {DAVID_K}, on the right, and an old white-bearded elder in a brown robe, on the left, stand face to face and clasp each other's right forearm over a low table with bread and one plain clay cup; a half circle of {JELDERS}, stands behind them. {UNARMED}. Medium wide view.",
  "The king and the elder hold each other's forearm firmly and look each other in the eye. The others stand still.")
S('B03b', V+'3', 'T', ['DAVID_K'], "{DAVID_K}, but bareheaded, without the gold band, kneels on both knees in the middle of the picture with bowed head and closed eyes; an old white-bearded elder in a cream robe stands beside him and holds a ram's horn just above his head, from which a thin thread of golden oil runs onto his dark auburn hair. Elders stand close behind in shadow. Medium view. {NOHALO}.",
  "The kneeling man stays bowed with closed eyes; one thin, still thread of oil runs from the horn onto his hair, nothing drips and nothing falls beside him.")
S('B03c', V+'3', 'T', [], "A great crowd of Israelites before the stone gate of a hill town lift their right hands and rejoice, men and women in cream, brown, dull red and grey-blue wool, their faces bright. No flags, no crowns. {UNARMED}. Wide view in clear morning light.",
  "The people rejoice, each keeping his own posture; hands sway a little. No one new comes in.")
S('B04a', V+'4', 'T', ['DAVID_K'], "In {HHALL}: {DAVID_K}, sits upright on the high-backed wooden chair with his hands on its arms, looking calmly at us, soft daylight on his face. {ONE}. Medium view. {NOHALO}.",
  "He sits upright and breathes calmly, looking at us. His lips stay closed.")
S('B05a', V+'5', 'T', [], "{HEBRON}, seen from the vineyards below at sunset, with smoke-free clear air and long shadows. {EMPTY}. Very wide view.",
  "Almost nothing moves: only a few vine leaves in the foreground stir. The town and the sky stay exactly as they are painted.")
S('B05b', V+'5', 'T', [], "At first light, seen from a hill to the south across a deep valley: {JEBUS}. {EMPTY}. Very wide view.",
  "Almost nothing moves. The town and the valleys stay exactly as they are painted; the light does not change.")
S('B06a', V+'6', 'T', ['DAVID_K', 'JOAB'], "At the bottom of a deep, rocky valley: {DAVID_K}, walks at the head of his men from left to right, beside him {JOAB}, and behind them a long column of {DMEN}, {ARMS}. High above them on a steep ridge stands a town with a wall of huge pale boulders. Wide view.",
  "The king and his men walk slowly on in side view in the direction they already face. The town above stays as it is painted.")
S('B06b', V+'6', 'T', [], "Seen from below: {WALLTOP}, a row of {JEBMEN}, lean over the edge and look down laughing scornfully, some pointing downward with one empty hand. Behind them only sky. {NOSWORD}. Medium wide view.",
  "The men on the wall laugh scornfully with closed or barely open lips and shake their heads; the pointing hands stay as they are. No one throws anything.")
S('B06c', V+'6', 'T', [], "Seen from below: {WALLTOP}, stand exactly two men side by side: on the left an old blind Jebusite with closed eyes and a white beard, his hand on a plain straight stick, on the right a lame man leaning on a wooden crutch, both in worn striped robes, dignified and sad. {TWO}. Behind them only sky. Medium view.",
  "The two men stand quietly; the blind man turns his face a little into the wind, his eyes always closed. The lips stay closed.")
S('B06d', V+'6', 'T', ['DAVID_K', 'JOAB'], "Seen from the front at the foot of a rocky slope: {DAVID_K}, stands with his head tilted back, looking up at something high above outside the picture, calm and determined; at his left shoulder {JOAB}, looks up too, scowling. {TWO}. Behind them only bare rock. Medium view.",
  "The two men look up without moving; the king's eyes travel slowly along the height above. Their lips stay closed.")
S('B06e', V+'6', 'T', [], "Close view from the chest up of one Jebusite guard, a man of about forty with olive-brown skin, a short pointed black beard and a tall, plain, round felt cap, in a tunic striped in dull purple and yellow-ochre, looking down over the edge of a wall of huge pale boulders with a mocking smile. {ONE}. Behind only sky.",
  "He looks down and speaks a few mocking words, one eyebrow raised.", 'L')
S('B07a', V+'7', 'T', ['DAVID_K'], "At sunrise {WALLTOP}: {DAVID_K}, stands and looks out over the hills, and along the wall on both sides of him stand {DMEN}, {ARMS}, tired and glad. No flags. {NOBODY}. Wide view from slightly below.",
  "The king stands still and looks out; his men stand still along the wall and every spear stays upright.")
S('B07b', V+'7', 'T', [], "The gate in a high wall of huge, rough boulders stands wide open: a square opening under one great flat stone beam, no arch, its two heavy wooden doors swung inward; {DMEN}, walk in, seen from behind, with spears upright on their shoulders. {NOBODY}. Morning light. Wide view.",
  "The men walk slowly on through the gate, away from us. The doors stay open.")
S('B08a', V+'8', 'T', ['DAVID_K', 'JOAB'], "Night in a rocky valley, lit by one low torch: {DAVID_K}, crouches on the left and points toward a narrow black cleft in the rock beside a small spring; {JOAB}, and three {DMEN}, crouch beside him and look where he points. {NOSWORD}. Medium view.",
  "The king speaks low and keeps pointing at the cleft; the others look there and do not move. The torch burns small and steady.", 'L')
S('B08b', V+'8', 'I', ['JOAB'], "Inside {SHAFT}: {JOAB}, climbs upward toward us with his hands and feet braced against the wet rock, his face straining, and below him in the dark two bearded men climb after him. {NOSWORD}. Exactly three people. Dim light from above. Seen from above.",
  "The climbing man strains and shifts one hand a little higher on the rock; he stays the same size. The water below lies still.")
S('B08c', V+'8', 'T', [], "In a street of pale stone: an old blind man with closed eyes and a white beard, one hand on a plain stick, is led by the arm by a lame man on a wooden crutch past a large closed cedar-wood door in a smooth stone wall. {TWO}. Quiet, sad evening light. Medium wide view.",
  "The two men stand before the closed door; the lame man turns his head toward it. The door stays closed.")
S('D06a', '1CH 11:6', 'T', ['JOAB'], "Inside a dark cellar of rough boulders: {JOAB}, is first to climb out of a black, square opening in the floor, both hands on its stone rim, looking up with fierce eyes, a small patch of moonlight on his face. {ONE}. {NOSWORD}. Medium view.",
  "He stays braced on his arms at the rim and looks slowly from side to side, breathing hard.")
S('D06b', '1CH 11:6', 'T', ['DAVID_K', 'JOAB'], "In early light before {WALLTOP}: on the right {DAVID_K}, lays his right hand on the shoulder of {JOAB}, who kneels on one knee before him on the left with his head up; behind them stand {DMEN}. {NOSWORD}. Medium view.",
  "The king's hand rests on the kneeling man's shoulder the whole time; the kneeling man looks up at him. No one else moves.")
S('B09a', V+'9', 'T', ['DAVID_K'], "In a street inside {CITY}: {DAVID_K}, walks toward us between low stone houses, looking about him like a man who has come home, two {DMEN}, behind him. {UNARMED}. Medium wide view.",
  "The king takes a few slow steps and stops, staying the same size, and looks along the houses.")
S('B09b', V+'9', 'T', [], "On the slope of a steep ridge: many {BUILDERS}, build great stepped terraces of rough pale stones, some carrying baskets of earth on their shoulders, some setting a big stone in place with their hands. Above them the high boulder wall of a town. No metal tools. Wide view.",
  "The builders work slowly on the spot; the men with the big stone hold it where it is. No new people come in.")
S('B09c', V+'9', 'I', ['DAVID_K'], "On a half-built stone terrace: {DAVID_K}, stands beside an old bearded master builder in a grey wool tunic, and both look along a line of cord stretched over the stones; the king points along it. {TWO}. {WALLBG}. Medium view.",
  "The king points along the cord; the old builder nods once. The cord stays straight and still.")
S('B10a', V+'10', 'T', ['DAVID_K'], "Night on the flat roof of a stone house: {DAVID_K}, seen from behind, stands and looks out over the dark roofs of {CITY}, and up to a deep blue sky full of stars. {ONE}. Wide view.",
  "He stands still with his back to us the whole time. Every star stays exactly where it is: no streak of light crosses the sky.")
S('B10b', V+'10', 'I', ['DAVID_K'], "Close view, head and shoulders in three-quarter profile, of {DAVID_K}, looking up in thankful wonder, soft, even evening light on his face. {ONE}. Behind him only a darkening blue sky. {NOHALO}.",
  "He breathes slowly and looks up in quiet wonder. His lips stay closed.")
S('B11a', V+'11', 'T', [], "On a road through green hills: a long train of men from Tyre in white and purple tunics walks beside pairs of oxen that drag huge red-brown cedar logs along the ground; in front walk two {TYRE}. No wagons. Wide view from the side, going from left to right.",
  "The oxen and the men walk slowly on in the direction they already face; the logs slide along the ground behind them. No dust.")
S('B11b', V+'11', 'T', ['DAVID_K'], "In {HHALL}: on the left two {TYRE}, bow slightly and hold out a piece of fragrant red-brown cedar wood; on the right {DAVID_K}, lays his hand on the wood and looks at them in friendship. {THREE}. Medium view.",
  "The envoys keep holding the cedar wood out in their hands; the king's hand rests on it. The king does not bow.")
S('B11c', V+'11', 'T', [], "On a sunny building site inside a town: Phoenician carpenters with neat black beards and white tunics smooth a long red-brown cedar beam that lies on two trestles, while masons beside them fit one squared pale stone onto a wall. Behind them rises {PALACE}, still without a roof. Medium wide view.",
  "The carpenters slowly pass their hands along the beam; the masons press the stone into place with their hands. No chips fly and nothing falls.")
S('B12a', V+'12', 'T', ['DAVID_K'], "In {PALROOM}, new and empty: {DAVID_K}, stands alone in the middle of the floor with one hand on a cedar post and looks up, humbled by all he has been given. {ONE}. Wide view, calm daylight from a doorway.",
  "He stands with his hand on the post, looks up slowly and breathes. The room stays exactly as it is painted.")
S('B12b', V+'12', 'T', ['DAVID_K'], "From an open doorway of a stone house: in the foreground {DAVID_K}, seen from behind, looks down on a busy, peaceful town street where families, water carriers, an old man and playing children go about their day. {UNARMED}. Medium wide view.",
  "The king stands still with his back to us; the people below move quietly in their places, staying small.")
S('B13a', V+'13', 'T', [], "In the courtyard of a stone house: a group of seven grown women of about thirty with warm olive-brown skin, calm, mature faces and hair covered by linen shawls, in ankle-length long-sleeved wool dresses of dull red, ochre, green, blue-grey and brown, sit and stand together, two of them with a wrapped newborn in their arms. Medium wide view.",
  "The women rock the wrapped babies gently and look at them; the others sit quietly. No one stands up.")
S('B13b', V+'13', 'T', ['DAVID_K'], "Close view from the chest up of {DAVID_K}, holding a newborn child wrapped in cream linen against his chest and looking down at it tenderly. {ONE} but the newborn. {PALBG}. {NOHALO}.",
  "The father looks down at the child and rocks it very slightly. The child sleeps.")
S('B14a', V+'14', 'T', [], "On a rug in {PALROOM}: exactly four little boys, from left to right about seven, six, four and two years old, with curly dark hair and knee-length wool tunics of red, green, cream and blue, sit in one row and look at us. No one else. Medium view.",
  "The four boys sit in their row and blink; the smallest swings a hand. There are four boys from beginning to end.")
S('B15a', V+'15', 'T', [], "In a sunny courtyard of pale stone: exactly four boys, from left to right about ten, nine, seven and six years old, with dark hair and knee-length wool tunics of brown, yellow, grey-blue and white, stand side by side in one row, laughing softly. No one else. Medium wide view.",
  "The four boys stand in their row, lips closed in a small smile, and one nudges the next with his elbow. There are four boys from beginning to end.")
S('B16a', V+'16', 'T', ['DAVID_K'], "In {PALROOM}: {DAVID_K}, sits on a rug on the floor with exactly three small boys: one on each side of him leaning against his arms and the smallest on his lap, in tunics of green, red and cream. Exactly four people. Medium view.",
  "The father sits still and looks from one child to the other; the smallest leans his head against him.")
S('B17a', V+'17', 'T', [], "In a hall of tawny mud brick: five {PRULERS}, bend over a low table and speak together with angry faces, one striking the table with his flat hand; a messenger kneels before them. {NOSWORD}. Medium wide view.",
  "The rulers speak low and angrily together; the hand stays flat on the table. No one leaves his place.")
S('B17b', V+'17', 'T', [], "Over a ridge of dry grass a long, dense host of {PHIL}, comes marching from left to right, spears upright, under a hard bright sky. Wide view from the side.",
  "The host marches slowly on in side view in the direction it already faces; every spear stays upright.")
S('B17c', V+'17', 'T', ['DAVID_K', 'JOAB'], "On a steep, rocky path between boulders: {DAVID_K}, goes down in front of {JOAB}, and a line of {DMEN}, {ARMS}, all in side view going downhill from left to right toward a dark rock fortress below. Medium wide view.",
  "The men go carefully down a few steps in side view. No stones fall.")
S('B18a', V+'18', 'T', [], "Seen from a height at evening: {REPHAIM}, filled from side to side with {PCAMP}. No towns. Very wide view.",
  "Almost nothing moves; the tiny figures stay small and far away. No smoke, no dust.")
S('B19a', V+'19', 'T', ['DAVID_K'], "In the shelter of a great overhanging rock at dusk: {DAVID_K}, kneels on both knees on the bare ground with open hands resting on his thighs and lifted face, asking. {ONE}. Behind him only dark rock. Medium view. {NOHALO}.",
  "He speaks a few quiet words with lifted face; his open hands stay still.", 'L')
S('B19b', V+'19', 'T', ['DAVID_K'], "{DAVID_K}, seen from behind, kneels small on a bare rocky height at night, and {GODLIGHT} rests on the rock around him. {FORMLESS}. {ONE}. {OPENBG}. Wide view.",
  "He kneels still with his back to us. The light stays exactly as it is painted: no rays, no beams, no bird and no shape in it.")
S('B20a', V+'20', 'T', ['DAVID_K'], "Down a dry hillside a dense mass of {DMEN}, {ARMS}, runs from left to right, and at their head {DAVID_K}, with one arm stretched forward and his sword still in its sheath; far below on the right small Philistine figures turn and flee. {NOBODY}. Wide view.",
  "The men run on downhill in the direction they already face. No one is struck and no one falls.")
S('B20b', V+'20', 'T', [], "A sudden flood in a dry desert ravine: a mass of brown water has burst through a wall of stones and earth and pours between the rocks toward us. Dark, thickly painted oil-paint water. {NOMAN}. Wide view.",
  "The brown water pours on through the broken wall, heavy and dark, staying thickly painted oil paint; no white surf and no spray.")
S('B20c', V+'20', 'T', ['DAVID_K'], "Close view from the chest up of {DAVID_K}, on an open hillside in windy light, breathing hard, speaking with shining joy after the battle. {ONE}. {OPENBG}. {NOBLOOD}. {NOHALO}.",
  "He speaks a few glad words, breathing hard.", 'L')
S('B20d', V+'20', 'I', [], "Baal-perazim after the battle: an empty, trampled hillside of dry grass with a few round bronze-faced shields, two feather crowns and broken spear shafts lying on the ground. {NOMAN}. {NOBLOOD}. Wide view, evening light.",
  "Almost nothing moves: only the grass in the foreground sways a little. The shields and the feather crowns lie still.")
S('B21a', V+'21', 'T', [], "Close view of trampled dry grass: {IDOLS}, lie there thrown down and left behind, some on their faces, one half out of a torn cloth bundle. {NOMAN}. Low evening light.",
  "Nothing moves. The little figures lie still.")
S('B21b', V+'21', 'T', ['DAVID_K'], "On a hillside: {DAVID_K}, stands and directs three {DMEN}, who carry away armfuls and baskets of {IDOLS}. The men look at the figures without respect. {NOSWORD}. Medium wide view.",
  "The men stand holding their loads; the king points down the hill with one hand. Nothing falls.")
S('D12a', '1CH 14:12', 'T', ['DAVID_K'], "At dusk on open ground: a big, steady wood fire in which {IDOLS}, lie blackening; on the left {DAVID_K}, stands at a distance and watches with a stern, calm face. {ONE}. {OPENBG}. Medium wide view.",
  "The fire burns steadily and stays the same size; the king stands still and watches. No smoke puffs and no sparks.")
S('B22a', V+'22', 'T', [], "Another year, under a heavy grey sky: over the low hills into {REPHAIM}, now green with young grain, pours again a dense host of {PHIL}, seen from the front and from far off. Very wide view.",
  "The far host comes slowly on, staying small and far away. No dust.")
S('B23a', V+'23', 'T', ['DAVID_K'], "Before dawn in a plain stone chamber: {DAVID_K}, lies face down on the floor with his arms stretched out before him in prayer. {GODLIGHT} rests on the floor in front of him. {FORMLESS}. {ONE}. Medium view.",
  "He lies still and breathes. The light stays exactly as it is painted: no rays and no shape in it.")
S('B23b', V+'23', 'T', ['DAVID_K', 'JOAB'], "By night in a dark, stony gully: {DAVID_K}, and behind him {JOAB}, and a long line of {DMEN}, {ARMS}, creep bent low in side view from left to right, the king with one hand raised for silence. Moonlight. Medium wide view.",
  "The men creep slowly on a few steps in side view, bent low. The king's hand stays raised.")
S('B23c', V+'23', 'T', [], "Moonlight on {BALSAM}, along the edge of a wide valley; beyond the trees, far off, lie the low cloth shelters of a sleeping army camp. {NOMAN}. Wide view.",
  "Only the thin upper twigs of the trees stir a little. The camp stays still and far away.")
S('B24a', V+'24', 'T', [], "Seen from below, looking up into the tops of balsam trees at night: slender pale twisting branches and small grey-green leaves all bend in one direction under a strong unseen wind, silvery moonlight on them, a dark blue sky behind. {NOMAN}. No birds. Close view.",
  "The tops of the trees sway and bend strongly in one direction, again and again. No leaf flies away, no bird and no shape appears.")
S('B24b', V+'24', 'T', ['DAVID_K'], "Close view of {DAVID_K}, crouching in the dark among pale, slender tree trunks, his head tilted, one finger lifted, listening with wide eyes to a sound above him. {ONE}. {NOHALO}.",
  "He listens without moving; only his eyes turn slowly upward. His lips stay closed.")
S('B24c', V+'24', 'T', [], "Over the tops of a dark grove of low trees {GODLIGHT} moves toward the far, sleeping camp in the valley, and all the tree tops bend that way. {FORMLESS}. {NOMAN}. Very wide view at night.",
  "The tree tops sway toward the valley. The glow stays soft and formless, exactly as it is painted: no rays, no beams, no figure and no bird.")
S('B25a', V+'25', 'T', ['DAVID_K'], "At first light out of the trees: {DAVID_K}, runs forward from left to right at the head of a dense crowd of {DMEN}, {ARMS}, who shout. His sword is in its sheath. {NOBODY}. Medium wide view.",
  "The men run on in the direction they already face; every spear points upward. No one is struck.")
S('B25b', V+'25', 'T', [], "Seen from a high ridge: far below on a long road that runs from the hills down to a wide green plain, a scattered, broken host of tiny figures flees toward a distant town, and a line of other tiny figures follows them. {NOBODY}. Very wide view, golden morning.",
  "The tiny figures move slowly on along the road toward the plain, staying tiny. No dust.")
