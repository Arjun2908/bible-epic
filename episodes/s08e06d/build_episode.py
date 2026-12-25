#!/usr/bin/env python3
"""Builds episodes/s08e06d/episode.json (Matthew 24:1-14, 29-42; 25:1-13, 31-46). Run from the repo root.
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e06d'; a = L('s08e01a'); t = L('s08e03b'); c = L('s08e06c'); m = L('s08e05b'); b = L('s08e02b'); n = L('s01e02c'); g = L('s08e04d')
C = {k: t['characters'][k] for k in ['JESUS', 'PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z']}; C['NOAH'] = n['characters']['NOAH']
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'CROWD']}
B.update({k: c['blocks'][k] for k in ['JERUS', 'COURTB', 'COURTBG']}); B.update({k: m['blocks'][k] for k in ['FOUR', 'EMPTY', 'TASSEL']}); B.update({k: g['blocks'][k] for k in ['GRAVE', 'EMPTYH']})
B['ANGELS'] = b['blocks']['ANGELS']; B['ARK'] = n['blocks']['ARK'] if 'ARK' in n['blocks'] else L('s01e02b')['blocks']['ARK']; B['ARKFLOAT'] = n['blocks']['ARKFLOAT']; B['NOLAND'] = n['blocks']['NOLAND']
B.update({
 "OLIVES": "the stony slope of the Mount of Olives with a few old, gnarled olive trees, in late afternoon light under a clear, pale-gold sky",
 "OLIVEBG": "Behind there are only old olive trees and a clear, pale-gold late-afternoon sky, out of focus: no buildings, no other people",
 "NATIONS": "people of many different lands, brown, black, olive and pale of skin, grown men and women in plain long robes, tunics and mantles of many earth colours",
 "FOOLISH": "five grown women of about twenty-five in long, bright festive dresses with long sleeves and light veils laid back over pinned-up dark hair: the first in yellow, the second in red, the third in orange, the fourth in violet, the fifth in bright blue",
 "WISE": "five grown women of about twenty-five in long, plain festive dresses with long sleeves and light veils laid back over pinned-up dark hair: the first in cream, the second in brown, the third in dark green, the fourth in grey, the fifth in dark blue",
 "FWOMAN": "a grown woman of about twenty-five in a long, bright-red festive dress with long sleeves, a light veil laid back over pinned-up dark hair",
 "WWOMAN": "a grown woman of about twenty-five in a long, dark-green festive dress with long sleeves, a light veil laid back over pinned-up dark hair",
 "LAMP": "a small, open, flat clay oil lamp that fits in the palm of a hand, with one little flame at its spout",
 "FLASK": "a small, round clay flask with a wooden stopper",
 "GROOM": "a bridegroom, a grown man of about thirty with a short black beard, in a long festive cream robe with a broad crimson sash and a wreath of green leaves on his black hair",
 "FEASTDOOR": "the tall double door of a large stone house at night, of plain, heavy vertical wooden planks without any cross-pieces",
 "DARKWALL": "Behind there is only a plain, dark stone wall at night, out of focus: no windows, no arches",
 "GLORYFAR": "far away in the sky, very small, one single man's figure in shining white stands upright on bright clouds, too far away for his face to be seen",
 "THRONEFAR": "far away, high above everything, one single man's figure in shining white sits on a plain, high throne of light, too far away for his face to be seen",
 "HUNGRY": "a thin, ragged man of about fifty with a hollow face, a matted grey beard and a torn grey-brown tunic that covers his shoulders and chest",
 "STRANGER": "a tired traveller of about forty with dark brown skin, a short black beard, a dusty ochre mantle and a bundle on his back",
 "RIGHTEOUS": "three plain, humble people: on the left an old, white-haired widow in a grey shawl, in the middle a broad-shouldered dark-skinned labourer of about forty in a brown tunic, on the right a woman of about thirty-five with a cream head shawl and a dull-blue dress",
 "LEFTONES": "three well-dressed people: on the left a stout grey-bearded man in a purple mantle, in the middle a tall woman of about forty-five in a fine green dress and shawl, on the right a lean black-bearded man in a wine-red robe",
 "RICH": "a stout grey-bearded man of about sixty in a purple mantle over a fine cream robe",
 "CELL": "a dark prison room of rough stone with an earth floor, lit only by grey daylight from one small, barred opening high in the wall",
 "LANE": "a narrow lane between plain limestone house walls; no arches, no signs",
})
VO = {"JS": "am_adam 1", "DI": "am_onyx 1"}
SP = {('MAT', ch, v): 'JS' for ch in (24, 25) for v in range(1, 47)}; SP[('MAT', 24, 3)] = 'DI'
beats([('MAT', 24, 1, 14), ('MAT', 24, 29, 42), ('MAT', 25, 1, 13), ('MAT', 25, 31, 46)], SP)
def P(i, prompt, tag='I'): S(i, prompt, '', tag); author._clips.pop()       # a picture without a clip
STAY = " Everyone else stays exactly in place."; SHUT = " Lips stay closed; the face stays as serious as it is painted."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."
E1 = " Exactly one person from beginning to end."; E2 = " Exactly two people from beginning to end."; E3 = " Exactly three people from beginning to end."
HOLD = " No one takes a step, no one new enters from any side."

# ===== Matthew 24:1-14
S('A01a', "In {COURTB}, in late afternoon light: {JESUS}, walks away toward us on the left, grave; beside him on the right {PETER}, and {JOHN_Z}, turn back and point with admiring faces at the huge white buildings behind them. {THREE}. {NOHALO}. Medium-wide view.",
  "The two disciples keep pointing at the buildings behind them; the man in the cream mantle stands still and listens." + E3 + THEIR + MANT + FROZEN)
P('A01b', "The tall, plain, square white front of the temple in Jerusalem with its gold trim and the giant, smoothly cut white stones of its walls, seen from below in late afternoon light, two tiny men at its foot show how immense it is. No domes, no arches, no crosses. {NOWRITE}. Wide view from a low angle.", 'T')
S('A02a', "Close view of {JESUS}, turned toward us, his face sorrowful and certain. {ONE}. {COURTBG}. {NOHALO}. Head and shoulders.",
  "He speaks slowly and sadly." + E1 + LIPS + EYES + MANT + FROZEN)
P('A02b', "A great heap of giant, smoothly cut white limestone blocks lies thrown down, one across another, broken at the edges, on a bare, dusty hill under a heavy, dull grey sky. {EMPTY}. No standing wall, no pillar, no fire. Wide view.")
S('A03a', "On {OLIVES}: {JESUS}, sits on a low rock in the middle; round him on the ground sit {PETER}, {JAMES_Z}, {JOHN_Z}, and {ANDREW}. Far below and behind them, across a valley, lies {JERUS}. Exactly five men. {TASSEL}. {GRAVE}. {NOHALO}. Wide view.",
  "The seated men lean a little toward the man in the cream mantle. Exactly five men from beginning to end." + SHUT + MANT + FROZEN, 'T')
S('A03b', "Close view of {PETER}, on the left, asking an urgent question in a low voice, and {ANDREW}, on the right, who listens with closed lips. {TWO}. {OLIVEBG}. Nobody smiles.",
  "The man on the left speaks low and urgently; the other only listens, his lips stay closed." + E2 + THEIR + FROZEN)
S('A04a', "Close view of {JESUS}, seated, looking earnestly at someone out of the picture, one hand slightly raised in warning. {ONE}. {OLIVEBG}. {NOHALO}.",
  "He speaks earnestly; the raised hand stays where it is." + E1 + LIPS + EYES + MANT + FROZEN)
S('A05a', "On the steps of a public square a proud man of about fifty with a long, forked grey beard, in a splendid scarlet robe with a gold-coloured border, spreads his arms over a packed crowd; the people in front of him, seen from behind, stretch their empty hands toward him. Harsh yellow light. {NOWRITE}. {NOHALO}. Medium-wide view.",
  "The man in scarlet stands with spread arms and slowly turns his head over the crowd; the people keep the posture they are painted in." + SHUT + FROZEN)
S('A06a', "At the edge of a village a dusty, breathless messenger with a brown beard points back over his shoulder; three frightened villagers, two men and a woman with a shawl, listen. On the far horizon behind them stand thin, dark columns of smoke. Exactly four people. {EMPTYH}. {GRAVE}. Medium view.",
  "The messenger speaks breathlessly and keeps pointing back; the villagers listen. Exactly four people from beginning to end." + THEIR + FROZEN)
S('A06b', "{JESUS}, seated on a low rock on the left, holds one open hand low in a calming gesture toward {JOHN_Z}, and {JAMES_Z}, who sit on the ground on the right, troubled. {THREE}. {OLIVEBG}. {NOHALO}. {GRAVE}. Medium view.",
  "The man in the cream mantle speaks quietly with his hand held low; the other two only listen, their lips stay closed." + E3 + LIPS + MANT + FROZEN)
S('A07a', "Two dark, massed armies of foot soldiers, very far away and tiny, stand facing each other on a wide, bare plain under a heavy, reddish-brown sky, countless upright spears like thin grass. No flags, no horses, no faces to be seen. Very wide view from a high hill.",
  "Only the tall dry grass on the hill in the foreground sways a little. The two far armies stay tiny and far away.", 'T')
S('A07b', "A gaunt mother of about forty in a torn brown dress and grey shawl sits on cracked, dry earth and holds her thin little son against her side; before them stands an empty wooden bowl. {TWO}. A withered field and a pale, hot sky behind. {GRAVE}. Medium view.",
  "She draws a slow, tired breath and looks at the empty bowl." + E2 + SHUT + FROZEN)
P('A07c', "{EMPTY}. A deep, jagged crack runs through the dry ground toward a small village of flat-roofed stone houses, several of them fallen into heaps of stones, dust still hanging in the air under a dim brown sky. Wide view.", 'T')
S('A08a', "Close view of {JAMES_Z}, and {JOHN_Z}, side by side, sitting, listening with deep unease. {TWO}. {OLIVEBG}. {GRAVE}.",
  "They sit still; the older one slowly swallows and lowers his eyes." + E2 + SHUT + FROZEN)
S('A09a', "Two bearded men and an old woman in plain wool clothes, their wrists tied in front of them with rope, stand upright and calm in a stone hall before a cold-faced magistrate in a dark-red robe on a raised chair; one guard in a plain brown tunic stands beside them. Exactly five people. No blood, no weapons. {GRAVE}. {NOWRITE}. Medium-wide view.",
  "The magistrate slowly lifts his chin; the prisoners stand calm and still. Exactly five people from beginning to end." + SHUT + FROZEN)
S('A09b', "A crowd of angry people of several lands, seen from the front, shout and point toward a single plain man in a grey mantle who stands in the foreground with his back to us, alone, his head unbowed. {EMPTYH}. {LANE}. Medium view.",
  "The angry people glare and keep pointing; the man in the foreground stands perfectly still with his back to us." + THEIR + HOLD + FROZEN)
S('A10a', "Night in {LANE}: a nervous man in a brown hooded mantle, on the left, secretly points out a house door to two bearded guards in dark cloaks on the right; behind the half-open door an unsuspecting man sits by lamplight. Exactly four people. No weapons. {GRAVE}. Medium view.",
  "The hooded man keeps pointing and glances over his shoulder; the guards look at the door." + SHUT + HOLD + FROZEN)
S('A11a', "On a rocky height a gaunt man of about sixty with wild white hair and a long white beard, in a shaggy dark hair cloak, lifts one arm to a stormy sky and preaches; a throng of people kneels below him, spellbound, seen from behind. {NOHALO}. {EMPTYH}. Wide view.",
  "The preacher keeps his arm raised and speaks; the kneeling people stay exactly as they are painted." + THEIR + FROZEN)
S('A12a', "On a cold, grey evening in {LANE}: {HUNGRY}, sits against the wall with an open, empty hand held out; two well-dressed men walk past him with hard, turned-away faces, drawing their mantles close. {THREE}. {GRAVE}. Medium-wide view.",
  "The sitting man keeps his hand held out and looks up; the two men stand with their faces turned away." + E3 + SHUT + HOLD + FROZEN)
S('A13a', "A lone old man in a brown mantle, seen from behind and a little below, climbs a steep, stony path against the wind, leaning on a plain straight staff, going up and away from us toward a thin strip of golden light under heavy dark clouds. {ONE}. Wide view.",
  "He leans into the wind on his staff and breathes; he stays on the same spot, always seen from behind." + E1 + FROZEN)
S('A14a', "On a sunny harbour quay a bearded Jewish man in a plain grey tunic and a brown mantle speaks with one open hand to {NATIONS}, who stand close together in a half circle and listen. A strip of deep-blue sea behind. {EMPTYH}. {NOWRITE}. Medium-wide view.",
  "The man speaks warmly; the listeners look at him from start to finish." + THEIR + HOLD + FROZEN)
S('A14b', "A lone traveller in a brown mantle with a plain straight staff, seen from behind, stands on a high ridge, and before him an immense land of rivers, plains, cities like tiny specks and range after range of mountains reaches to a bright horizon. {ONE}. No sun disc. Very wide view.",
  "The traveller stands and looks out over the land; the edge of his mantle stirs a very little." + E1 + FROZEN)

# ===== Matthew 24:29-42
S('B29a', "{EMPTY}. Midday turns to darkness over a wide, bare land: high in a dim, dark-brown sky stands the sun as a dull, black disc with only a thin, faint, copper-coloured rim. No rays, no flames. Very wide view.",
  "The land grows a very little darker. The dark disc stays exactly the same size and shape; no rays and no light appear.", 'T')
S('B29b', "{EMPTY}. A black night sky over dark mountains: the moon is only a dull, ash-grey disc that gives no light, and many small, pale stars fall in thin, short streaks toward the earth. Very wide view.",
  "The small pale streaks sink slowly toward the horizon. The grey moon stays exactly the same; nothing flares or explodes.", 'T')
P('B29c', "{EMPTY}. The whole night sky is torn and shaken: huge, dark banks of cloud are heaved up like mountains and split apart, with a dim, cold light deep in the cracks between them, above a tiny black strip of land. No lightning bolts. Very wide view.", 'T')
S('B30a', "Over a dark, silent land with tiny flat-roofed villages, one clear, white-golden brightness opens in the middle of the black sky. {FORMLESS}. No cross, no star shape, no rays. {EMPTY}. Very wide view.",
  "Only the few thin clouds round the brightness drift a very little. The brightness stays exactly the same size, shape and strength.", 'T')
S('B30b', "Close together stand {NATIONS}, all gazing upward past us with grief and dread, some with a hand on the breast; a pale light from above lies on their faces. About ten people. {GRAVE}. {EMPTYH}. Medium view.",
  "They gaze upward and breathe heavily; one man slowly presses his hand to his breast. Their faces stay dry." + SHUT + EYES + HOLD + FROZEN, 'T')
S('B30c', "Immense, towering banks of radiant golden-white cloud fill the sky above a dark earth, and {GLORYFAR}. {ONE}. No wings, no cross, no crown. Very wide view.",
  "The great clouds drift very slowly. The far, small figure stands perfectly still and stays just as small and far away.", 'T')
S('B31a', "High among bright clouds stand seven of the {ANGELS}, in one open row; the one in the middle blows a long, straight, plain silver trumpet, the others look out in all directions. Exactly seven figures, exactly one trumpet. {NOHALO}. Medium-wide view from below.",
  "The figure in the middle holds the trumpet to his lips from start to finish; the others stand still. No wings appear. Only their white robes stir a very little.", 'T')
P('B31b', "Seen from high in the air at first light: across a wide, dim land four long, thin streams of tiny walking people come together from the four sides of the picture toward one bright, open hill in the middle. {FORMLESS}. No buildings. Very wide view.")
S('B32a', "On {OLIVES}: {JESUS}, stands on the left beside a fig tree and bends down one thin branch with soft, bright-green young leaves to show it to {PETER}, and {JOHN_Z}, on the right. {THREE}. {TASSEL}. {NOHALO}. {GRAVE}. Medium view.",
  "He holds the branch gently and speaks; the other two look at the leaves, their lips stay closed." + E3 + LIPS + MANT + FROZEN, 'T')
P('B32b', "Very close view of the tip of one smooth, grey fig twig from which two or three small, tender, folded, bright-green fig leaves are just opening, against a soft, pale-gold sky. {NOPEOPLE}.", 'T')
P('B33a', "Inside a dark, empty stone room at dawn: a plain, closed door of vertical wooden planks without cross-pieces, and all round its edges and under it shines a thin line of warm golden light from outside. {NOPEOPLE}. {NOWRITE}. Medium view.")
S('B34a', "Close view of {JESUS}, looking straight and solemnly at his listeners, who are out of the picture. {ONE}. {OLIVEBG}. {NOHALO}. Head and shoulders, seen in three-quarter view.",
  "He speaks firmly and slowly." + E1 + LIPS + EYES + MANT + FROZEN)
P('B35a', "{EMPTY}. Heaven and earth at evening: an immense sky of slowly fading gold and violet over endless, darkening mountains and a far, dull strip of sea. No sun disc. Very wide view.")
S('B36a', "{JESUS}, seen in profile from the side, sits on a low rock and looks up in silence into the evening sky, reverent and quiet, his hands resting on his knees. {ONE}. {OLIVEBG}. {NOHALO}. Medium view.",
  "He sits still and breathes quietly, looking up." + E1 + SHUT + EYES + MANT + FROZEN)
P('B36b', "{EMPTY}. A quiet, deep-blue evening sky with the first few small stars above one calm bank of cloud, lit from behind by an even, golden light. {FORMLESS}. Very wide view.")
S('B37a', "On dry, open land under a clear sky stands {ARK}. In front of it, small, {NOAH}, carries a plank on his shoulder. {ONE}. Wide view.",
  "The man shifts the plank on his shoulder and looks up at the great wall of planks; he stays on the same spot." + E1 + FROZEN, 'T')
S('B38a', "A noisy wedding feast in the open air long ago: men and women in bright wool clothes sit round low tables with bread, meat and clay cups, eat and drink and laugh; in the middle a bridegroom and a bride with wreaths of flowers. Far behind on the plain, small, stands the long, black, box-shaped ark, and no one looks at it. Dark clouds rise at the horizon. Wide view.",
  "The guests lift their cups and talk to one another; no one stands up." + HOLD + " The ark and the clouds are a still painting and do not change." , 'T')
S('B38b', "Seen from behind, {NOAH}, walks up a broad wooden ramp, going away from us, toward the one large, dark, open doorway in {ARK}. The first drops of rain darken the planks; the sky is nearly black. {ONE}. Medium-wide view.",
  "He stands on the ramp with his back to us and looks up at the doorway." + E1 + " We see only his back, never his face." + FROZEN, 'T')
S('B39a', "In grey, slanting rain under a black sky: {ARKFLOAT}. {NOLAND}. {NOPEOPLE}. Very wide view.",
  "Only the rain falls. The dark water and the great box-shaped vessel are a still painting and stay exactly as they are painted.", 'T')
S('B40a', "In a wide, brown field in morning light two bearded farmers in plain knee-length tunics work side by side, bent over short wooden hoes: on the left one in a brown tunic, on the right one in a grey tunic. {TWO}. Low hills behind, no buildings. Medium-wide view.",
  "Both men hoe the earth with small, slow strokes on the spot. The hoes stay plain and dull." + E2 + FROZEN, 'T')
S('B40b', "In the same wide, brown field in morning light a bearded farmer in a grey tunic stands alone on the right, his wooden hoe in his hand, and stares in shock at the empty place on the left, where a second wooden hoe lies on the ground. {ONE}. Low hills behind, no buildings. {GRAVE}. Medium-wide view.",
  "He stands still and stares at the empty place." + E1 + SHUT + FROZEN, 'T')
S('B41a', "In a courtyard before a plain stone wall two grown women of about forty in wool dresses and head shawls, on the left one in dull red, on the right one in blue-grey, sit on the ground on either side of a round, flat stone hand mill and turn it together by one short wooden handle. {TWO}. Morning light. Medium view.",
  "Both women turn the upper stone slowly together." + E2 + THEIR + FROZEN, 'T')
S('B41b', "In a courtyard before a plain stone wall a grown woman of about forty in a blue-grey dress and head shawl sits alone on the right beside a round, flat stone hand mill, one hand still on its short wooden handle, and looks in shock at the empty place on the left. {ONE}. Morning light. {GRAVE}. Medium view.",
  "She sits still, her hand on the handle; the stone does not turn." + E1 + SHUT + FROZEN, 'T')
S('B42a', "Close view of {JESUS}, leaning forward, urgent and wide awake, looking at his listeners, who are out of the picture. {ONE}. {OLIVEBG}. {NOHALO}.",
  "He speaks urgently but quietly." + E1 + LIPS + EYES + MANT + FROZEN)

# ===== Matthew 25:1-13 the ten virgins
S('C01a', "Dusk on a country road: ten women, seen from the side, walk in one long, loose line from left to right, each with a small burning clay lamp in her hand: in front {FOOLISH}; after them {WISE}. Exactly ten women. A dark-blue evening sky, dim hills behind, no buildings. Wide view.",
  "The women stand in their line and shield the little flames with their hands. Exactly ten women from beginning to end; each keeps exactly the clothes, the colours and the place she is painted with." + FROZEN, 'T')
S('C02a', "Exactly ten women stand side by side in one single row, facing us, none hidden behind another, before a plain stone wall at dusk: on the left side {FOOLISH}; on the right side {WISE}. The five on the left laugh among themselves, the five on the right are calm and thoughtful. Each holds {LAMP}. Wide view.",
  "The women on the left glance at one another; the women on the right stand quietly. Exactly ten women from beginning to end." + SHUT + HOLD + FROZEN, 'T')
S('C03a', "{FWOMAN}, holds {LAMP}, in one hand and carelessly adjusts her veil with the other. She carries nothing else: no flask, no jug, no bag. {ONE}. {DARKWALL}. Medium view.",
  "She smooths her veil with her free hand, the lamp in the other hand stays level." + E1 + " Her lips stay closed." + FROZEN, 'T')
S('C04a', "{WWOMAN}, holds {LAMP}, in her right hand and carefully holds {FLASK}, against her breast with her left. {ONE}. {DARKWALL}. Medium view.",
  "She looks down at the flask and presses it a little closer." + E1 + " Her lips stay closed." + FROZEN, 'T')
S('C05a', "Late night by a plain stone wall at the roadside: ten women in festive dresses of many colours have fallen asleep sitting on the ground, leaning on one another and on the wall; their small clay lamps stand on the ground before them with very low flames. Dim, blue night light. Wide view.",
  "The women sleep and breathe slowly; the little flames stay very low. No one wakes.", 'T')
S('C06a', "Midnight on a dark road: a man in a short brown tunic holds a burning wooden torch high and calls out with one hand beside his mouth; far behind him in the darkness comes a small procession of tiny lights. {ONE}. Medium-wide view.",
  "He calls and keeps the torch held high; the tiny lights far behind stay small and far away." + E1 + FROZEN, 'T')
S('C07a', "Night, by a plain stone wall: four startled grown women in festive dresses of red, yellow, dark green and cream kneel on the ground over their small clay lamps and trim the wicks with their fingertips. {FOUR}. Warm, low lamplight on their faces. Medium view.",
  "They bend over their lamps and pick at the wicks with small movements. Exactly four women from beginning to end." + SHUT + FROZEN, 'T')
S('C08a', "{FWOMAN}, on the left, holds out a small clay lamp whose flame has shrunk to a tiny, dying spark, and pleads with {WWOMAN}, on the right, whose own lamp burns clear and who holds {FLASK}. {TWO}. {DARKWALL}. Medium view.",
  "The woman in red pleads, holding her dim lamp out; the woman in green only listens, her lips stay closed." + E2 + THEIR + FROZEN, 'T')
S('C09a', "{WWOMAN}, on the right, gently shakes her head, holds {FLASK}, close to herself with one hand and points with the other past {FWOMAN}, on the left, toward a dark road that leads to a few dim lights of a town. {TWO}. Night. {GRAVE}. Medium-wide view.",
  "The woman in green speaks kindly but firmly and keeps pointing toward the town; the woman in red turns only her head to look." + E2 + THEIR + FROZEN, 'T')
S('C10a', "Night: {FOOLISH}, hurry along a dark road, seen from behind, going away from us toward a few dim lights of a town, holding their dresses up a little, their lamps dark. Exactly five women. Wide view.",
  "The women stay on the same spot, always seen from behind; only the hems of their dresses stir. Exactly five women from beginning to end." + FROZEN, 'T')
S('C10b', "Before {FEASTDOOR}, wide open, with golden light pouring out: {GROOM}, stands in the doorway on the right and welcomes with an open hand {WISE}, who come in from the left one behind another with burning lamps. Exactly one man and five women. Medium-wide view.",
  "The bridegroom holds out his open hand; the women bow their heads slightly in joy. Exactly six people from beginning to end." + SHUT + HOLD + FROZEN, 'T')
P('C10c', "{FEASTDOOR}, now shut tight, both leaves closed without any gap, seen straight from the front in the cold blue darkness; only under it lies one very thin line of golden light on the empty stone step. {NOPEOPLE}. {NOWRITE}.", 'T')
S('C11a', "In cold blue darkness {FOOLISH}, stand close together before {FEASTDOOR}, which is shut tight; the one in red beats on it with her palm, the others plead with raised faces. Exactly five women, seen from the side. Their lamps are dark. Medium view.",
  "The woman in red lays her palm against the wood again and pleads; the others look at the door. The door stays shut, without any gap, from first to last. Exactly five women." + THEIR + FROZEN, 'T')
S('C12a', "Inside a bright, lamplit entrance hall: {GROOM}, stands on the inner side of a closed, plank door, one hand resting on its heavy wooden bar, his face turned to the wood, grave and final. {ONE}. {GRAVE}. No windows. Medium view.",
  "He speaks quietly toward the closed door; his hand rests on the bar. The door stays shut." + E1 + LIPS + FROZEN, 'T')
S('C13a', "On the slope of the Mount of Olives in the last light of dusk, under a deep-blue sky: {JESUS}, sits and speaks to {PETER}, {ANDREW}, and {JAMES_Z}, who sit close round him on the ground, wide awake. {FOUR}. {TASSEL}. {GRAVE}. {NOHALO}. No fire, no lamps. Medium-wide view.",
  "He speaks quietly; the three look at him from start to finish, their lips stay closed. Exactly four men from beginning to end." + LIPS + MANT + FROZEN)

# ===== Matthew 25:31-46 the nations before the throne
S('D31a', "In a sky filled with radiant golden-white cloud {THRONEFAR}; on both sides of him, in long, far rows, stand countless tiny {ANGELS}. No crown, no cross, no wings. Very wide, solemn view from far below.",
  "The great clouds drift very slowly. The throne, the far figure and the rows stay just as small and far away and perfectly still.", 'T')
S('D32a', "An endless multitude of {NATIONS}, seen from behind and a little above, stands on a vast, bare plain before one immense, even brightness at the horizon. {FORMLESS}. {EMPTYH}. {NOWRITE}. Very wide view.",
  "The multitude stands perfectly still with their backs to us; only a few mantles in the foreground stir a very little. The brightness stays exactly as it is painted." + HOLD, 'T')
S('D32b', "Evening on a dry pasture: a bearded shepherd in a brown tunic with a plain straight staff stands in the middle, facing us; on the left side of the picture stand only white, woolly sheep, on the right side of the picture only black, long-haired, horned goats, with a clear strip of bare ground between them. {ONE}. Wide view.",
  "The shepherd stands in the gap with his staff held still and looks from one side to the other. The sheep stay on the left and the goats stay on the right; no animal crosses the gap." + E1 + FROZEN, 'T')
P('D33a', "Seen from the front, close to the ground: on the left half of the picture a calm group of white, woolly sheep lies and stands in warm evening light; on the right half, across a clear strip of bare earth, a group of black, horned goats stands in cool shadow. {NOPEOPLE}.", 'T')
S('D34a', "{RIGHTEOUS}, stand close together and look up in wonder, a warm, soft light on their faces. {THREE}. {NOHALO}. Behind them, out of focus, many more quiet people. {EMPTYH}. Medium view.",
  "They look up in wonder; the woman slowly lays a hand on her breast. Their lips stay closed and their faces stay dry." + EYES + FROZEN, 'T')
P('D34b', "{EMPTY}. A wide, peaceful, unspoiled land at the first light of morning: a clear river, blossoming trees, ripe fields and green hills to a bright, golden horizon. No buildings, no sun disc. Very wide view.")
S('D35a', "At the door of a poor stone house an old, white-haired widow in a grey shawl puts a flat, round loaf of bread into the hands of {HUNGRY}. The widow stands on the left, the hungry man on the right. {TWO}. Soft daylight. Medium view.",
  "The man holds the bread with both hands and looks at it; the widow draws her empty hands back. The bread stays in his hands." + E2 + SHUT + FROZEN, 'T')
S('D35b', "By a low stone well-ring in hot daylight a broad-shouldered dark-skinned labourer of about forty in a brown tunic, kneeling on the left, holds a clay cup to the lips of an exhausted old man in dusty clothes who sits on the ground on the right. {TWO}. Medium view.",
  "The old man drinks slowly from the cup that the labourer holds for him; no water spills." + E2 + FROZEN, 'T')
S('D35c', "Evening rain: a woman of about thirty-five with a cream head shawl and a dull-blue dress and her bearded husband stand in the lamplit doorway of their small stone house and beckon in {STRANGER}, who stands outside on the left, wet and unsure. {THREE}. Medium view.",
  "The woman keeps her open hand held out in welcome; the traveller bows his head in thanks. Only a little rain falls." + E3 + SHUT + HOLD + FROZEN, 'T')
S('D36a', "In {LANE}, on a cold morning, a bearded man in an undertunic of plain linen, on the left, has taken off his own thick brown wool cloak and lays it round the shoulders of a shivering old man who is wrapped only in a torn, grey blanket, on the right. {TWO}. Medium view.",
  "The old man draws the brown cloak close round himself; the other rests a hand on his shoulder." + E2 + SHUT + FROZEN, 'T')
S('D36b', "In a dim, plain room a woman of about fifty in a brown dress and a grey shawl kneels beside a sick, feverish man of about thirty who lies on a mat under a blanket, and lays a damp folded cloth on his forehead. {TWO}. Soft light from an open doorway outside the picture. Medium view.",
  "She holds the cloth gently on his forehead; he breathes heavily and looks at her. No water drips." + E2 + SHUT + FROZEN, 'T')
S('D36c', "In {CELL}: a gaunt, bearded prisoner in a ragged tunic sits on the ground on the right, a rope round his ankle, and a grey-haired visitor in a brown mantle sits beside him on the left and holds his hand in both of his own. {TWO}. {GRAVE}. Medium view.",
  "The two men sit still and look at each other; the visitor keeps holding the prisoner's hand." + E2 + SHUT + FROZEN, 'T')
S('D37a', "Close view of an old, white-haired widow in a grey shawl and, beside her on the right, a broad-shouldered dark-skinned labourer of about forty in a brown tunic, looking upward, puzzled and humble; she asks a question. {TWO}. {NOHALO}. Behind them only soft, pale-gold haze.",
  "The old woman speaks softly, looking up; the man beside her only listens, his lips stay closed." + E2 + THEIR + EYES + FROZEN, 'T')
S('D38a', "Round a low wooden table by lamplight sit {STRANGER}, without his bundle now, a woman of about thirty-five with a cream head shawl and a dull-blue dress, and her bearded husband in a green tunic, and share bread and lentils from clay bowls. {THREE}. A plain stone wall behind, no windows. Medium view.",
  "The traveller slowly breaks a piece of bread; the other two look at him kindly." + E3 + " Lips stay closed." + FROZEN, 'T')
S('D39a', "Very close view: through a small opening in a rough stone wall, between two thick wooden bars, a thin, dirty hand reaches out, and the clean, wrinkled hands of a visitor press a small loaf of bread into it. {HANDS}. Exactly three hands.",
  "The thin hand closes round the bread and keeps it; the wrinkled hands draw back a little and are empty. Exactly three hands." + FROZEN, 'T')
S('D40a', "Close view of {JESUS}, in the last light of dusk, speaking with deep tenderness, his eyes warm and grave. {ONE}. Behind him only dark olive trees and a deep-blue evening sky. {NOHALO}. Head and shoulders.",
  "He speaks slowly and tenderly." + E1 + LIPS + EYES + MANT + FROZEN)
S('D40b', "Close together against a plain wall in soft daylight sit three of the least of all people: {HUNGRY}, on the left, a thin little boy of about six in a patched tunic in the middle, and an old, blind woman with closed eyes and a torn shawl on the right. {THREE}. {NOHALO}. {GRAVE}. Medium view.",
  "They sit quietly; the hungry man slowly lifts his eyes and looks at us." + E3 + SHUT + FROZEN)
S('D41a', "{LEFTONES}, stand close together in cold, grey light and look up, struck with dread. {THREE}. Behind them, out of focus, many more dark figures. {EMPTYH}. {GRAVE}. Medium view.",
  "They stare upward; the man in the purple mantle slowly shrinks a little into himself." + SHUT + EYES + HOLD + FROZEN, 'T')
P('D41b', "{EMPTY}. A black, barren, stony land under a black sky, and along the whole far horizon a deep, sullen, dark-red glow of fire. No flames close by, no lava, no volcano. Very wide view.")
S('D42a', "Behind an open gate {RICH}, sits at a table heaped with bread, meat and fruit and turns his face and shoulder away; in the foreground, outside the gate, {HUNGRY}, sits on the ground with an empty wooden bowl and looks at him. {TWO}. {GRAVE}. Medium-wide view.",
  "The rich man keeps his face turned away; the hungry man lowers his eyes to the empty bowl." + E2 + SHUT + FROZEN, 'T')
S('D43a', "Evening rain in {LANE}: {STRANGER}, stands alone before a house door of plain vertical planks that is shut tight, his hand still lifted from knocking, water on his mantle. {ONE}. {GRAVE}. Medium view.",
  "He stands before the shut door and slowly lowers his hand. The door stays shut. Only a little rain falls." + E1 + SHUT + FROZEN, 'T')
S('D43b', "In {CELL}: a gaunt, bearded prisoner in a ragged tunic lies sick on straw, alone, his face toward the small, barred light, waiting. {ONE}. {GRAVE}. Wide view, the room large and empty round him.",
  "He breathes weakly and looks toward the light; nobody comes." + E1 + SHUT + FROZEN, 'T')
S('D44a', "Close view of a stout grey-bearded man of about sixty in a purple mantle, on the left, protesting with open, empty hands and an offended, frightened face, and a tall woman of about forty-five in a fine green dress and shawl, on the right, who listens with closed lips. {TWO}. Cold, grey haze behind.",
  "The man speaks and holds out his empty hands; the woman only listens, her lips stay closed." + E2 + THEIR + EYES + FROZEN, 'T')
S('D45a', "Close view of {JESUS}, in the last light of dusk, his face full of grief and severe truth, looking straight ahead past us. {ONE}. Behind him only dark olive trees and a deep-blue evening sky. {NOHALO}. Head and shoulders.",
  "He speaks slowly, with grief." + E1 + LIPS + EYES + MANT + FROZEN)
P('D45b', "Very close view, in cold, grey light: one thin, dirty, open and empty hand of a poor man lies on the stone step of a shut door. {HANDS}. Exactly one hand. Nothing lies in it.")
S('D46a', "A long, silent crowd of dark figures in fine mantles, all seen from behind, all with their backs to us, goes away into a black, barren land, toward a dull, dark-red glow at the far horizon. No flames, no faces. Wide view.",
  "The figures stand with their backs to us and their heads bowed; nobody turns round. The glow stays exactly as it is painted." + HOLD, 'T')
S('D46b', "A great, quiet crowd of {NATIONS}, all seen from behind, all with their backs to us, goes up a green hill into a wide, soft, golden-white morning brightness. {FORMLESS}. In front an old widow in a grey shawl holds the hand of a little boy. No sun disc. Wide view.",
  "The people stand with their backs to us and look into the brightness; it stays exactly the same. Only the grass stirs a very little." + HOLD, 'T')
P('D46c', "Night on the Mount of Olives: {JESUS}, sits among {PETER}, {ANDREW}, {JAMES_Z}, and {JOHN_Z}, small, silent dark figures under an old olive tree, all looking across the valley to {JERUS}, a few tiny lights in its houses, under a deep-blue sky with small stars. Exactly five men. {NOHALO}. Very wide view.")

STILLONLY = {'V-' + i for i in 'A07a A08a B29a B29b B30a B40b B41b C02a C05a D32a D43b D46a'.split()}      # budget: nothing in these pictures needs to move (their unused motion text is kept above)
author._clips[:] = [c for c in author._clips if c['id'] not in STILLONLY]

NOTES = ["Text: Matthew 24:1-14, 24:29-42, 25:1-13 and 25:31-46 exactly as listed in the spine, every listed verse complete, one beat per verse, cut from the BSB by program (pipeline/author.py). Not spoken here: 24:15-28, 24:43-51 and 25:14-30. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology. Speakers: N narrator, JS Jesus (also everything he quotes), DI the disciples.",
 "Still ids: A = 24:1-14, B = 24:29-42, C = 25:1-13, D = 25:31-46, then verse and letter; clips are V-<still id>. Pictures without a clip (landscapes, objects) are held with a slow move at assembly. Tags: T from the text, I inferred, D dramatized.",
 "No new character sheets. The four disciples on the Mount of Olives are Peter, James, John and Andrew (I, from Mark 13:3). The hour (late afternoon to nightfall) is I. In A01a two disciples stand for all.",
 "No school of interpretation is chosen. The fallen stones of 24:2 have no soldiers, date or named event; the wars, famines and persecutions have no nation's marks; 'this generation' (24:34) is spoken over the face of Jesus and not explained; 24:40-41 show the two, then the one who is left, and not where the other went; no order of events beyond the text's own.",
 "The deceivers of 24:5 and 24:11 are painted so that no one can take them for Jesus. The angels have no wings (the text names none); one trumpet, a plain silver one (I).",
 "The Son of Man in glory (24:30, 25:31) is a far figure in white on clouds and on a throne, too far for a face; the King's words are spoken over Jesus teaching and over the people he speaks of. 'The sign of the Son of Man' is formless light, not explained.",
 "The King's right hand is the left side of the picture, because the shepherd faces us (D32b, D33a).",
 "The ten virgins are grown women; the foolish wear bright colours and the wise plain ones (D), so that the eye can count five and five. The small clay lamps are I. Who the bridegroom is, is not said in the picture (he does not have the face of Jesus).",
 "'Naked' (25:36) is an old man wrapped in a torn blanket. 'Eternal fire' (25:41) is only a far red glow, and 25:46 is people seen from behind: no torment is shown.",
 "At assembly: cut V-A10a, V-B30b, V-C04a and V-D40b at about 4 s and V-C11a at about 2 s. Use only the clips listed here: V-B29b (the moon began to shine), V-B30a (a white line across the sky) and V-C01a (the women lifted their arms together) were rejected and stay in the release zips; B29b and B30a are held as pictures.",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "Keep Watch", "Matthew 24:1-14, 29-42; 25:1-13, 31-46", C, B, VO, NOTES, ["Every spoken word is Scripture: Matthew 24:1–14, 29–42; 25:1–13, 31–46.", "The imagery is artistic interpretation."], g['style'])
