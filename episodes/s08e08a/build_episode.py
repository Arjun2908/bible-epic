#!/usr/bin/env python3
"""Builds episodes/s08e08a/episode.json (Matthew 28:1-10; John 20:1-18; Matthew 28:11-15; Luke 24:13-24). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's08e08a'; a = L('s08e01a'); b = L('s08e02b'); s7 = L('s08e07a'); s7d = L('s08e07d'); s6 = L('s08e06a')
C = {'JESUS': a['characters']['JESUS'], 'PETER': b['characters']['PETER'], 'CAIAPHAS': s6['characters']['CAIAPHAS']}
C['MAGD'] = {"name": "Mary Magdalene", "ref": "refs/REF-MARY-MAGDALENE.jpg", "voice": "af_sarah",
  "desc": "Mary Magdalene, a mature first-century Galilean Jewish woman of about thirty-eight with olive-brown skin, a strong, long, expressive face with high cheekbones, a firm jaw, a slightly hooked nose, fine lines round her deep-set dark-brown eyes, black hair with a few grey strands pinned up under a head shawl of plain rust-red wool that leaves her whole face seen, wearing an ankle-length long-sleeved dress of dull olive-green wool closed to the neck, a plain dark-brown woven belt and simple leather sandals; no jewelry"}
C['CLEO'] = {"name": "Cleopas", "ref": "refs/REF-CLEOPAS.jpg", "voice": "bm_daniel",
  "desc": "Cleopas, a first-century Judean Jewish man of about fifty-five, tall and stooped, with olive-brown skin, a long, gentle, wrinkled face with a big straight nose, sad hazel eyes under bushy grey brows, thin grey hair and a long, thin grey beard, wearing an ankle-length tunic of faded blue-grey wool with a rope belt, a dark-brown wool mantle, leather sandals and a small cloth bundle at his side"}
C['COMP'] = {"name": "the companion of Cleopas", "ref": "refs/REF-EMMAUS-COMPANION.jpg", "voice": "am_liam",
  "desc": "the companion of Cleopas, a first-century Judean Jewish man of about thirty-five, short and sturdy, with olive-brown skin, a round, earnest face with a short nose and dark-brown eyes, short curly dark-brown hair and a short, thick dark-brown beard, wearing a knee-length tunic of mustard-brown wool with a leather belt, a dark-green wool mantle and leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'MEMORY', 'NOWRITE', 'HILLTOWN']}
B.update({k: b['blocks'][k] for k in ['EMPTY', 'FOUR']}); B['SOLD'] = s7d['blocks']['SOLD']; B.update({k: s6['blocks'][k] for k in ['COUNCIL', 'CHALL']}); B.update({k: s7['blocks'][k] for k in ['STREETJ', 'BELOVED', 'CHBG']})
B.update({
 "TOMBX": "a tomb cut into a low face of pale limestone in a garden: one low, square, plain doorway, dark inside, a big, thick, round slab of solid stone, smooth and whole without any hole in it, beside it, old olive trees, low bushes and spring grass around; no cross, no writing, no pillars",
 "TOMBIN": "inside a small, bare burial chamber cut into pale limestone, with one long, low stone bench along the wall, lit only by grey daylight that falls through the low doorway; no writing, no pictures, no lamps",
 "LINEN": "long strips and folds of plain white linen cloth",
 "OTHERM": "the other Mary, a Jewish woman of about fifty-five with olive-brown skin, a broad, lined, motherly face and grey hair under a dark-grey head shawl, in an ankle-length dress of dull plum-brown wool",
 "ANGEL": "an angel in the form of a tall, beardless young man with short dark curly hair, his calm, grave face bright as lightning with a white radiance, yet its eyes, nose and mouth can clearly be seen, in a plain, long-sleeved, ankle-length robe as white as snow; no wings, no halo, no crown, no weapon",
 "ANGELSW": "two angels in the form of beardless young men with calm, grave faces, in plain, long-sleeved, ankle-length robes of pure white; no wings, no halos",
 "WATCH": "four guards, clean-shaven soldiers in knee-length rust-brown and off-white wool tunics, plain shirts of dull iron mail and simple round iron helmets without any crest or plume",
 "GARDENBG": "Behind there are only olive trees and bushes of a garden in early morning light, out of focus: no buildings",
 "DAWN": "at first dawn, under a grey-blue sky with one pale band of light over the hills; the sun is not yet up",
 "DARKM": "in the deep grey-blue dusk before dawn, a few last stars in the sky",
 "ROADE": "a stony road through dry hills with olive terraces under a pale blue sky in warm afternoon light; no buildings",
 "ROADBG": "Behind there are only dry hills with olive terraces in warm afternoon light, out of focus: no buildings",
 "HOUSE": "a simple room with bare, whitewashed walls in the grey light of early morning, an earth floor and woven mats; no pictures, no writing",
})
VO = {"JS": b['voices']['JS'], "AN": "am_michael -1", "MM": "af_sarah", "CP": "bm_fable -2", "CL": "bm_daniel"}
SP = {**{('MAT', 28, v): 'AN' for v in (5, 6, 7)}, ('MAT', 28, 9): 'JS', ('MAT', 28, 10): 'JS', ('MAT', 28, 13): 'CP', ('MAT', 28, 14): 'CP', ('JHN', 20, 2): 'MM', ('JHN', 20, 13): ['AN', 'MM'], ('JHN', 20, 15): ['JS', 'JS', 'MM'],
      ('JHN', 20, 16): ['JS', 'MM', 'N'], ('JHN', 20, 17): 'JS', ('JHN', 20, 18): 'MM', ('LUK', 24, 17): 'JS', ('LUK', 24, 18): 'CL', ('LUK', 24, 19): ['JS', 'CL'], **{('LUK', 24, v): 'CL' for v in range(20, 25)}}
beats([('MAT', 28, 1, 10), ('JHN', 20, 1, 18), ('MAT', 28, 11, 15), ('LUK', 24, 13, 24)], SP)
for x in author._beats:      # the evangelist's aside is one sentence of the narrator: (which means “Teacher”).
    if x['id'] == 'bjhn20_16': x['segs'] = x['segs'][:-3] + [{"sp": "N", "text": "(which means “Teacher”)."}]
KEEP = " Everything else in the picture is a still painting and stays exactly as it is painted, the sky too."
CS = "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, with empty hands. {SHEETBG}."
REF('REF-MARY-MAGDALENE', CS % 'MAGD'); REF('REF-CLEOPAS', CS % 'CLEO'); REF('REF-EMMAUS-COMPANION', CS % 'COMP')

# ===== Matthew 28:1-10
S('A01a', "Garden path {DAWN}: {MAGD}, on the left and {OTHERM}, on the right walk side by side toward us between old olive trees, grave and silent. {TWO}: two women. Empty hands. Medium-wide view.",
  "The two women walk slowly forward two steps, side by side, and stay fully in the picture. Exactly two women. Lips stay closed." + KEEP)
S('A02a', "{EMPTY}. {TOMBX}, seen {DAWN}. The big, solid round stone stands exactly in front of the doorway and covers it completely, so that no opening, no doorway and no darkness is visible at all, only rock face and stone. The ground is torn by a fresh crack, small stones have fallen. Wide view.",
  "The whole picture trembles very slightly, as in an earthquake, and a few small pebbles roll. The big stone stays closed before the doorway. No light appears.")
S('A02b', "{TOMBX}, {DAWN}: the big round stone has been rolled aside and leans beside the open, dark doorway, and on top of the stone sits {ANGEL}. {ONE}. The brightness lights up the rock and the grass. Medium-wide view.",
  "The bright figure sits quite still; his robe hangs still and the brightness stays the same from the first moment to the last. No wings, no rays and no other shape appear." + KEEP)
S('A03a', "Close view, from the chest up, of {ANGEL}. {ONE}. The background is plain, dark grey-blue rock. No rays, no ring of light.",
  "He looks calmly ahead. His face shines the whole time. His robe hangs still. No wings and no rays appear.")
S('A04a', "On the grass before a face of pale limestone {DAWN}, lit hard by a strong white light from the right: {WATCH}, two of them fallen to the ground as if dead, two sinking to their knees with their arms before their eyes. {FOUR}: four men. No blood, no wounds. Medium-wide view.",
  "The two kneeling men tremble and hold their arms before their eyes; the two on the ground lie motionless. Exactly four men. The light stays the same." + KEEP)
S('A05a', "Before the open tomb in the garden: {ANGEL}, stands on the right with one open hand held out in kindness; on the left {MAGD}, and {OTHERM}, cling to each other in fear and look at him. {THREE}. His brightness is even and soft like white cloth in strong light: no sparks, no flashes, no rays, no ring round his head. The tomb is a plain square opening in rough rock, no masonry, no arch. Medium view.",
  "The two women hold each other and look at him; the bright figure stands still, his open hand staying where it is. Exactly three people. No wings, no rays and no sparks appear." + KEEP)
S('A06a', "Seen from inside the tomb: {TOMBIN}. On the bench lie only {LINEN}, no body. In the low, bright doorway {MAGD}, and {OTHERM}, bend down and look in with great eyes. {TWO}: two women. Medium-wide view.",
  "The two women look in without moving; one slowly lays her hand on her breast. Nothing on the bench moves. Exactly two women." + KEEP)
S('A07a', "Close view of the faces of {MAGD}, on the left and {OTHERM}, on the right, side by side, listening, fear turning into wonder, lit softly from the front. {TWO}: two women. {GARDENBG}.",
  "The two women listen, their lips closed; one draws a deep breath. They keep looking out of the picture at the one who speaks. Exactly two women." + EYES)
S('A07b', "{IMAGINED}. {EMPTY}. The green hills of Galilee in spring and far below them the wide, calm blue lake in morning light; one narrow path leads toward it. Very wide view.", '', 'I')
S('A08a', "{MAGD}, and {OTHERM}, run toward us along the garden path in the first light of morning, holding up the hems of their long dresses a little, their faces full of fear and joy together. {TWO}: two women. Medium-wide view.",
  "The two women run toward us a few steps and stay fully in the picture. Their lips stay closed. Exactly two women." + AIR + KEEP)
S('A09a', "On the garden path in early morning light: {JESUS}, stands on the right, calm, his hands hidden in the folds of his mantle; on the left {MAGD}, and {OTHERM}, have stopped in the middle of a step, overwhelmed. {THREE}. Medium-wide view.",
  "The two women stand still and stare; he looks at them kindly and speaks one word. Exactly three people." + LIPS + MANT + KEEP)
S('A09b', "{MAGD}, and {OTHERM}, kneel on the path, bowed deep with their foreheads near the ground, and hold the sandalled feet of {JESUS}, who stands before them and looks down at them. {THREE}. {GARDENBG}. Medium view.",
  "The two women stay bowed and hold his feet; he looks down at them. No one stands up. Exactly three people." + MANT + KEEP)
S('A10a', "Close view, from the chest up, of {JESUS}, looking down with great kindness and speaking. {ONE}. {GARDENBG}. The sky behind his head is even and dull.",
  "He speaks a few kind words and looks down." + LIPS + EYES + MANT + KEEP)

# ===== John 20:1-18
S('B01a', "A garden {DARKM}: {MAGD}, alone, seen from behind, has stopped before {TOMBX}: the stone has been taken away from the doorway, and the black opening gapes before her. {ONE}. Wide view.",
  "She stands without moving, seen from behind the whole time, and slowly lifts one hand to her mouth. The doorway stays dark and empty. Exactly one woman." + KEEP)
S('B02a', "Grey morning twilight in {STREETJ}: {MAGD}, runs toward us up the steps, breathless, one hand on her shawl. {ONE}. Medium view.",
  "She runs toward us two steps and stays fully in the picture. Her shawl stays over her hair. Exactly one woman." + KEEP)
S('B02b', "In {HOUSE}: {MAGD}, on the left, speaks in despair with both open hands held out; {PETER}, on the right, stares at her, and beside him stands {BELOVED}. {THREE}. Medium view.",
  "The woman speaks a few desperate words; the two men stand still and listen. Exactly three people. Her lips barely part and no teeth show." + KEEP)
S('B03a', "Grey morning twilight: {PETER}, and {BELOVED}, hurry out of a plain low doorway into {STREETJ}, seen from the side. {TWO}: two men. Medium-wide view.",
  "The two men take two quick steps in the direction they already face. Exactly two men." + AIR + KEEP)
S('B04a', "On a path between olive trees in the first light, seen from behind: {BELOVED}, runs far ahead, slim and quick, and well behind him, nearer to us, runs {PETER}, heavily. {TWO}: two men, a wide gap between them. Wide view.",
  "The two men run on, away from us, seen from behind the whole time; the slim one stays ahead and the gap between them stays. Exactly two men." + AIR + KEEP)
S('B05a', "Before {TOMBX}, with the stone rolled aside: {BELOVED}, seen from behind, bends down low at the open doorway and looks in, one hand on the rock; he stays outside. {ONE}: one man. Medium view.",
  "He stays bent at the doorway, seen from behind the whole time, and does not go in. Exactly one man." + KEEP)
S('B05b', "{NOPEOPLE}. {TOMBIN}. On the bench lie {LINEN}, flat and empty, as if the body had gone out of them. Close view.", '')
S('B06a', "{TOMBIN}: {PETER}, bent under the low roof, has come in from the bright doorway behind him, stands two steps away from the stone bench with both arms hanging at his sides and stares at {LINEN}, that lie flat on the bench. He touches nothing: his hands are empty, nobody holds or lifts the cloths. {ONE}: one man. No body. Medium view.",
  "He stands bent and stares at the cloths, breathing heavily; his hands stay at his sides. The cloths lie still. Exactly one man." + KEEP)
S('B07a', "{NOPEOPLE}. {TOMBIN}. Close view: on the bare stone bench lies one small, white linen cloth, neatly rolled up, alone by itself at one end; the long linen strips lie apart from it at the other end.", '')
S('B08a', "{TOMBIN}: {BELOVED}, stands beside the bench, seen from behind, his head bowed, one hand on his breast; {PETER}, stands farther back in the shadow and looks at him. {TWO}: two men. On the bench {LINEN}. No body. Medium view.",
  "The two men stand in silence; the young one, seen from behind the whole time, slowly bows his head a little more. Exactly two men." + KEEP)
S('B09a', "Close view of the face of {PETER}, from the chest up, brooding and bewildered, his brows drawn together, his lips closed. {ONE}. Behind him only dark, pale-brown rock.",
  "He looks down and thinks; he breathes slowly. His lips stay closed." + EYES + KEEP)
S('B10a', "Seen from behind: {PETER}, and {BELOVED}, walk slowly away along the garden path between olive trees in early morning light, side by side. {TWO}: two men. Wide view.",
  "The two men walk slowly on, away from us, seen from behind the whole time. Exactly two men." + AIR + KEEP)
S('B11a', "Before {TOMBX}, with the stone rolled aside: {MAGD}, stands alone beside the open doorway, her face buried in both hands. {ONE}. Early morning light. Medium view.",
  "She stands with her face in her hands, and her shoulders shake a little. She does not lift her head. Exactly one woman." + KEEP)
S('B11b', "{MAGD}, seen from the side, bends down at the low, dark doorway of the tomb and looks in, one hand on the rock. {ONE}. {GARDENBG}. Medium view.",
  "She stays bent and looks in; she does not go in. Her lips stay closed. Exactly one woman." + KEEP)
S('B12a', "{TOMBIN}, now filled with soft white brightness: {ANGELSW}, sit on the stone bench, one at its left end and one at its right end, and between them lie only {LINEN}. {TWO}: two figures, a wide gap between them. No body. Medium-wide view.",
  "The two figures sit quite still and look toward us. The cloths between them lie still. The soft brightness stays the same. Exactly two figures. No wings appear." + KEEP)
S('B13a', "Close view, from the chest up, of {MAGD}, in the doorway of the tomb, lit softly from inside, speaking in grief toward someone out of the picture. Her face is dry. {ONE}. {GARDENBG}.",
  "She speaks a few quiet, sorrowful words; her face stays exactly as it is painted. Her lips barely part and no teeth show. She does not smile." + EYES + KEEP)
S('B14a', "In the garden in early morning light: {MAGD}, in front on the left, has turned round from the tomb and looks without recognition; a few steps behind her on the right stands {JESUS}, among the olive trees, his hands hidden in the folds of his mantle. {TWO}. The sky behind him is even and dull. Medium-wide view.",
  "The woman turns only her eyes toward him; he stands quite still. Exactly two people. Lips stay closed." + MANT + KEEP)
S('B15a', "{JESUS}, on the right, asks a gentle question; {MAGD}, on the left, holds the edge of her shawl to her cheek and looks at the ground, not at him. {TWO}. {GARDENBG}. Medium view.",
  "He speaks a few gentle words; she keeps looking at the ground. Exactly two people." + LIPS + MANT + KEEP)
S('B15b', "Close view, from the chest up, of {MAGD}, half turned away, pleading, one hand held out, her eyes lowered. {ONE}. {GARDENBG}. Her face is dry.",
  "She speaks pleading words, her eyes lowered, her hand staying where it is. Her lips barely part and no teeth show. She does not smile." + EYES + KEEP)
S('B16a', "Close view, from the chest up, of {JESUS}, looking at someone out of the picture with deep love, speaking one word. {ONE}. {GARDENBG}. The sky behind his head is even and dull.",
  "He speaks one single quiet word and waits; his look stays steady." + LIPS + EYES + MANT + KEEP)
S('B16b', "Close view of the face of {MAGD}, turned fully toward someone near us, her eyes wide open in sudden recognition, her lips parted. {ONE}. {GARDENBG}. {NOHALO}.",
  "Her eyes widen and she draws in her breath; she speaks one word. Her lips barely part and no teeth show." + EYES + KEEP)
S('B17a', "{MAGD}, on the left, has fallen on her knees and reaches out both hands toward {JESUS}, on the right, who stands before her and holds up one flat hand gently to stop her. There is a clear gap between their hands. {TWO}. {GARDENBG}. Medium view.",
  "He keeps his flat hand raised and speaks quietly; she kneels with outstretched hands. The gap between them stays from the first moment to the last: they do not touch. Exactly two people." + LIPS + MANT + KEEP)
S('B17b', "{EMPTY}. The open morning sky, wide and high over the dark tops of olive trees, soft white and pale-gold clouds drawn far upward. {FORMLESS}. No sun disc, no rays. Very wide view from below.", '', 'I')
S('B18a', "In {HOUSE}: {MAGD}, stands in the middle with a shining, certain face, one hand on her heart, and speaks; {PETER}, on the left and three other bearded men in brown, green and grey wool tunics on the right look at her, amazed. Exactly one woman and four men. Medium-wide view.",
  "The woman speaks a few firm, glad words; the men look at her without moving. Exactly five people. Her lips barely part and no teeth show." + KEEP)

# ===== Matthew 28:11-15 the guards
S('C11a', "Morning in {STREETJ}: three guards, clean-shaven soldiers in rust-brown and off-white wool tunics, plain shirts of dull iron mail and simple round iron helmets without any crest or plume, hurry up the steps, pale and dishevelled, looking back over their shoulders. {THREE}: three men. Medium-wide view.",
  "The three men hurry two steps toward us and stay fully in the picture. Exactly three men." + AIR + KEEP)
S('C11b', "{CHALL}: two guards, clean-shaven soldiers in rust-brown wool tunics and plain shirts of dull iron mail, bareheaded, stand on the left and report with frightened faces; {CAIAPHAS}, on the right, listens with narrowed eyes. {THREE}: three men. Medium view.",
  "One of the soldiers speaks a few hasty words; the man in the white turban listens and does not move. Exactly three men." + LIPS + KEEP)
S('C12a', "{CHALL}: {CAIAPHAS}, in the middle, and four {COUNCIL}, stand close together and take counsel with lowered voices. Exactly five men. Medium view.",
  "The men put their heads together; only the man with the purple mantle speaks. Exactly five men." + LIPS + KEEP)
S('C12b', "Close view on a plain wooden table: an old hand with a sleeve of cream-white linen pushes a heavy, open leather purse full of plain, dull silver coins toward the rough hand of a soldier with a rust-brown sleeve. {HANDS}. Exactly two hands. {NOWRITE}.",
  "The old hand draws slowly back and the soldier's hand closes on the purse. The purse stays on the table. No coin falls or rolls. Exactly two hands.")
S('C13a', "{CHALL}: {CAIAPHAS}, on the right, speaks insistently with one finger raised; two bareheaded, clean-shaven soldiers in rust-brown wool tunics and dull iron mail listen on the left with lowered eyes. {THREE}: three men. Medium view.",
  "The man in the white turban speaks slowly, his finger staying raised; the soldiers listen with closed lips. Exactly three men." + LIPS + KEEP)
S('C13b', "{IMAGINED}: a false story. By night, grey and shadowy, {WATCH}, lie asleep on the ground, while behind them two dark, hooded shapes carry away a long bundle wrapped in white linen. No faces of the two. Wide view.", '', 'I')
S('C15a', "In {STREETJ}, by day: two clean-shaven soldiers in rust-brown wool tunics and dull iron mail, bareheaded, stand at a street corner and tell something to three bearded townsmen in brown and grey wool, who listen doubtfully; one of the soldiers hides a leather purse under his arm. Exactly five men. Medium view.",
  "One soldier speaks quietly; the townsmen listen and one frowns. Exactly five men." + LIPS + KEEP)

# ===== Luke 24:13-24 the road to Emmaus
S('D13a', "{ROADE}: {CLEO}, and {COMP}, walk away from the city, small in the wide land, seen from the side, heads bowed; far behind them on its hill lies a walled city of pale stone. {TWO}: two men. Very wide view.",
  "The two men walk slowly on in the direction they already face and stay small. Exactly two men." + AIR + KEEP)
S('D14a', "{ROADE}: {CLEO}, on the left and {COMP}, on the right walk side by side toward us and talk with sad, tired faces. {TWO}: two men. Medium view.",
  "The two men walk slowly forward two steps and stay fully in the picture; the older one speaks a few words. Exactly two men." + LIPS + AIR + KEEP)
S('D15a', "{ROADE}: {CLEO}, and {COMP}, walk in front, deep in talk; a few steps behind them, coming nearer, walks {JESUS}, his mantle drawn over his head like a traveller, his hands hidden in its folds. {THREE}: three men. Medium-wide view.",
  "The three men walk slowly forward; the two in front do not look round. Exactly three men." + MANT + AIR + KEEP)
S('D16a', "On the road {JESUS}, his mantle drawn over his head like a traveller, walks in the middle between {CLEO}, on the left and {COMP}, on the right; the two look at him as one looks at a stranger. {THREE}: three men. {ROADBG}. Medium view.",
  "The three men walk slowly forward two steps and stay fully in the picture. Exactly three men. Lips stay closed." + MANT + AIR + KEEP)
S('D17a', "The three have stopped on the road: {CLEO}, and {COMP}, stand on the left with bowed heads and deep sadness on their faces; {JESUS}, his mantle drawn over his head like a traveller, stands on the right and looks at them, waiting. {THREE}: three men. {ROADBG}. Medium view.",
  "The two men on the left stand still with lowered eyes; the man on the right looks at them, his lips closed. Nobody takes a step. Exactly three men." + MANT + KEEP)
S('D18a', "Close view, from the chest up, of {CLEO}, looking up in astonishment and speaking. {ONE}. {ROADBG}. {NOHALO}.",
  "He speaks a few astonished, sorrowful words." + LIPS + EYES + KEEP)
S('D19a', "Close view, from the chest up, of {JESUS}, his mantle drawn over his head like a traveller, asking a short question with a calm, open face. {ONE}. {ROADBG}.",
  "He asks two quiet words and waits." + LIPS + EYES + MANT + KEEP)
S('D19b', "{MEMORY}. {JESUS}, sits on a hillside and teaches, one hand open; a dense crowd of Jewish men and women in plain wool clothes sits on the grass before him, seen from behind. Wide view.",
  "He speaks quietly with his open hand; the people sit still, seen from behind." + LIPS + MANT + KEEP)
S('D20a', "{EMPTY}. A bare, low, rounded hill under a black, heavy sky; on its top stand three tall, dark, rough wooden beams with crossbars, far away and empty. Very wide view.", '')
S('D21a', "Close view of the faces of {CLEO}, on the left and {COMP}, on the right, side by side, weighed down by a hope that has died; the older one shakes his head. {TWO}: two men. {ROADBG}. {NOHALO}.",
  "The older man speaks a few words and slowly lowers his eyes; the younger listens with closed lips. Exactly two men. Nobody smiles." + LIPS + EYES + KEEP)
S('D22a', "{MEMORY}. In {HOUSE}: {MAGD}, and {OTHERM}, stand before seated, bearded men in brown and grey wool and tell them something with lively hands; the men look at each other in disbelief. Medium view.",
  "The two women speak eagerly; the seated men look at one another without moving. Lips barely part and no teeth show." + KEEP)
S('D24a', "{COMP}, on the left, speaks and points back with one arm along the road; {JESUS}, his mantle drawn over his head like a traveller, on the right, listens in silence. {TWO}: two men. {ROADBG}. Medium view.",
  "The younger man speaks a few words, his arm staying where it is; the other listens with closed lips. Exactly two men." + LIPS + MANT + KEEP)
S('D24b', "{NOPEOPLE}. {TOMBX}, by day: the stone stands rolled aside, and through the low, open doorway sunlight falls on an empty stone bench. Medium-wide view.", '')

NOTES = [
 "Text: Matthew 28:1-10, John 20:1-18, Matthew 28:11-15 and Luke 24:13-24, every listed verse complete, one beat per verse, cut from the BSB by program (pipeline/author.py). The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology. The unit ends in the middle of what Cleopas says to Jesus (24:24); s08e08b continues with 24:25.",
 "The accounts are told one after the other, as written, and are not harmonised in the pictures: Matthew names Mary Magdalene and the other Mary, one angel on the stone and the feet that are held; John names Mary Magdalene alone, two angels inside and 'Do not cling to Me'. Neither is corrected by the other.",
 "Speakers: N narrator, JS Jesus, AN the angel / angels, MM Mary Magdalene, CP the chief priests (spoken by the voice of Caiaphas), CL Cleopas, who also speaks for both in 24:19-24.",
 "Still ids: A = Matthew 28:1-10, B = John 20, C = Matthew 28:11-15, D = Luke 24, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. A lean unit (budget): objects and landscapes have no clip.",
 "The moment of the resurrection is described by no Gospel and is not shown. Matthew 28:2 the stone closed, then rolled away. The angel shines like lightning in white (T) and has no wings (I).",
 "Jesus is REF-JESUS. The wounds of John 20:27 are not mentioned in these verses; his hands are hidden in his mantle until s08e08b shows them. B17a shows one flat hand raised: at assembly check that nothing in it contradicts the wounds (cut to B16a if it does). On the road his mantle is drawn over his head (I): the text says their eyes were kept from recognising him, not that he was disguised.",
 "The 'other disciple, the one whom Jesus loved' is seen only from behind and not identified (block BELOVED of s08e07a). Mary Magdalene is a mature woman and nothing more is said of her past. The companion of Cleopas is unnamed in the text; a man here (I).",
 "The guard is painted as soldiers without crests; whether they were Roman or of the temple is not decided. 28:13 the false story is a shadowy picture under the words that call it an instruction. 28:15 'among the Jews' is spoken as written; everyone in the film but the soldiers is Jewish, and the leaders are painted with natural faces.",
]
finish(ID, "He Is Risen", "Matthew 28:1-10; John 20:1-18; Matthew 28:11-15; Luke 24:13-24", C, B, VO, NOTES, ["Every spoken word is Scripture: Matthew 28:1-15; John 20:1-18; Luke 24:13-24, complete.", "The imagery is artistic interpretation."], a['style'])
