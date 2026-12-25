#!/usr/bin/env python3
"""Builds episodes/s08e05e/episode.json (Luke 13:10-17; 14:15-24; 15:1-32). Run from the repo root.
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py."""
import sys, re; sys.path.insert(0, 'pipeline')
import author
from author import *
ID = 's08e05e'; a = L('s08e01a'); b = L('s08e02b'); d = L('s08e02d'); p = L('s08e03d'); m = L('s08e03a')
C = {'JESUS': a['characters']['JESUS'], 'LEVI': m['characters']['LEVI']}
C['PFATHER'] = {"name": "the father of the parable", "ref": "refs/REF-PARABLE-FATHER.jpg", "voice": "am_adam 1",
  "desc": "the father, a tall, warm-hearted Jewish landowner of about sixty-five with olive-brown skin, a long, kind, deeply lined face with a high forehead and gentle dark-brown eyes, thick white hair to his ears and a full white beard, wearing an ankle-length tunic of fine cream wool with a broad brown-and-gold woven sash, a long dark-red mantle and leather sandals"}
C['YSON'] = {"name": "the younger son", "ref": "refs/REF-PARABLE-YOUNGER-SON.jpg", "voice": "am_adam 1",
  "desc": "the younger son, a slim Jewish man of about twenty-two with olive-brown skin, a narrow, starved face with hollow cheeks and large dark-brown eyes, unkempt, matted dark-brown curly hair and a thin, ragged young beard, wearing only a torn, dirty, knee-length tunic of faded grey-brown wool that covers his chest and shoulders, a rope belt, and bare, dusty feet"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG']}
B.update({k: b['blocks'][k] for k in ['FOUR', 'EMPTY', 'TASSEL', 'ANGELS']}); B.update({k: d['blocks'][k] for k in ['SYNA', 'SYNMEN']}); B.update({k: p['blocks'][k] for k in ['PROOM', 'TABLE', 'GUESTS']})
B.update({
 "SYNABG": "Behind there is only a plain, rough whitewashed limestone wall, out of focus: indoors, nothing hangs on it",
 "PROOMBG": "Behind there is only a plain cream-plastered wall in warm lamplight, out of focus, with nothing hanging on it",
 "BENT": "a thin Jewish woman of about fifty-five with olive-brown skin, a worn, patient face and grey hair under a cream linen head shawl, in an ankle-length long-sleeved dress of dull violet-brown wool, her back bent double so far that her upper body is level with the ground and her face looks at the floor, leaning on a short plain stick",
 "UPRIGHT": "a thin Jewish woman of about fifty-five with olive-brown skin, a worn face and grey hair under a cream linen head shawl, in an ankle-length long-sleeved dress of dull violet-brown wool, standing perfectly straight and tall",
 "RULER": "the synagogue leader, a stout Jewish man of about sixty with a broad, heavy face, a square iron-grey beard, a dark-green tasselled mantle over a grey ankle-length tunic and a grey cloth wound round his head",
 "HOST": "the host, a heavy, richly dressed man of about fifty-five with a round face and a trimmed grey beard, in an ankle-length ochre tunic and a wine-red mantle",
 "SERVANT": "his servant, a lean young man of about twenty-five with short black hair and a short black beard, in a plain knee-length tunic of slate-blue wool with a rope belt",
 "BHALL": "a wide, bright hall of a rich country house with plain cream-plastered walls and dark roof beams, with long low tables covered with bread, roast meat, bowls of fruit and clay jugs, and empty cushioned couches round them; no pictures, no statues, no writing",
 "POOR": "poor people of the city in patched, faded brown and grey wool clothes: a blind man with closed eyes and a stick, a lame man leaning on a wooden crutch, an old widow, and a thin father with a small child",
 "SHEPHERD": "a Jewish shepherd of about forty-five with a weather-burnt face, a short curly brown beard, a knee-length tunic of undyed brown wool, a grey mantle tied over one shoulder and a plain straight staff",
 "HILLS": "bare, stony hills and deep ravines with thorn bushes in the last light of evening; no buildings",
 "COINWIFE": "a Jewish woman of about forty with olive-brown skin, a lively, square face, dark hair pinned up under a plain cream linen head shawl, in an ankle-length long-sleeved dress of dull blue-green wool",
 "HUT": "a small, dark village house of rough field stone with an earth floor and no window; nothing hangs on the walls",
 "HOMESTEAD": "a large, flat-roofed farmhouse of pale limestone on a low green hill, with a walled courtyard, olive trees and ripe barley fields round it and one straight, pale road leading to its gate",
 "YSONRICH": "the younger son, a slim, handsome Jewish man of about twenty-two with olive-brown skin, a narrow face, large dark-brown eyes, well-combed dark-brown curly hair and a thin, neat young beard, in a fine ankle-length tunic of bright blue-green wool with a yellow sash",
 "OSON": "the older son, a sturdy, sunburnt Jewish man of about thirty-two with a broad, stern face, thick black brows, short black hair and a full, square black beard, in a sweat-stained, knee-length tunic of dark-brown wool with a leather belt",
 "FARCITY": "a crowded city street in a distant country, with plain plastered houses in warm evening light; no statues, no signs",
 "PIGFIELD": "a bare, muddy, trampled field under a dull grey sky, with dark, bristly pigs round a rough wooden trough; no buildings",
 "PIGBG": "Behind him there is only a bare, muddy field and a dull grey sky, out of focus",
 "ROADBG": "Behind there are only a pale road and green fields in clear daylight, out of focus: no buildings, no people",
 "HSERV": "servants of the house, men and women in plain, clean tunics of cream, brown and slate-blue wool",
 "DUSKYARD": "the walled stone courtyard of the farmhouse at dusk, with warm light from an open door on the pale paving stones",
})
VO = {"JS": b['voices']['JS'], "SL": "bm_george", "GU": "am_eric", "PS": "bm_fable"}
# ----- beats: one per verse. Everything from the first word of a parable to its last stays in the voice of Jesus (nested quotation in 15:18-19).
SPK = {(13, 12): ['JS'], (13, 14): ['SL', 'SL'], (13, 15): ['JS', 'JS'], (14, 15): ['GU'], (14, 16): ['JS'], (15, 2): ['PS'], (15, 4): ['JS'], (15, 11): ['JS']}
words = 0
for ch, x, y in ((13, 10, 17), (14, 15, 24), (15, 1, 32)):
    cur = 'N'
    for v in range(x, y + 1):
        t = bsb.verse('LUK', ch, v); q = list(SPK.get((ch, v), [])); segs = []; buf = ''; nested = (ch == 15 and v in (18, 19))
        for part in re.split('([“”])', t):
            if part == '“' and not nested: assert cur == 'N' and q, (ch, v); cur = q.pop(0)
            elif part == '”' and not nested: assert cur != 'N', (ch, v); cur = 'N'
            elif part in '“”' and part: continue
            elif part.strip() and not re.search(r'\w', part): continue      # a lone closing quotation mark holds no words: it is not a spoken segment
            elif part.strip(): segs.append({"sp": cur, "text": part.strip()})
        assert not q, (ch, v)
        assert re.sub(r'\W', '', ''.join(s['text'] for s in segs)) == re.sub(r'\W', '', t), (ch, v); words += len(t.split())
        author._beats.append({"id": f"bluk{ch}_{v:02d}", "ref": {"book": 'LUK', "ch": ch, "v": [v, v]}, "segs": segs})
    assert cur == 'N', ch
print(len(author._beats), 'beats', words, 'words')
STILL = "A still life: nothing moves. Everything is a still painting and stays exactly as it is painted from the first frame to the last. Only the light dims very slightly."
E2 = " Exactly two people from beginning to end."; E3 = " Exactly three people from beginning to end."

REF('REF-PARABLE-FATHER', "Character reference sheet of {PFATHER}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty. {SHEETBG}.")
REF('REF-PARABLE-YOUNGER-SON', "Character reference sheet of {YSON}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty. A tired, sorrowful look. No blood, no wounds. {SHEETBG}.")

# ===== Luke 13:10-17 the bent woman
S('A10a', "In {SYNA}: {JESUS}, sits on a stone bench and teaches; {SYNMEN}, and a few women with head shawls sit along the walls and listen. {TASSEL}. Bright forenoon light from the high windows. Wide view.",
  "The seated teacher speaks quietly and moves one open hand; the listeners sit still." + LIPS + MANT + FROZEN)
S('A11a', "In {SYNA}: {BENT}, stands alone near the back wall by a square pillar. {ONE}. Medium view from the side, her whole figure is seen.",
  "She stands bent double and breathes heavily, her face toward the floor; she does not straighten up. Exactly one person." + FROZEN)
S('A11b', "Close view, low, near the floor: the lined, patient face of an old woman of about fifty-five with a cream linen head shawl, seen from below because she is bent double, her eyes turned sideways and upward with great effort. {ONE}. {SYNABG}.",
  "She tries to lift her eyes a little higher and lets them sink again. Her lips stay closed. Exactly one person.", 'I')
S('A12a', "In {SYNA}: {JESUS}, has risen on the left and holds out one open hand toward {BENT}, who stands on the right, bent double. {TWO}. {SYNABG}. Medium view.",
  "He speaks a few kind words with his hand held out; she stays bent and turns her face toward his voice." + E2 + LIPS + MANT)
S('A13a', "Close view: {JESUS}, on the left, has laid both hands gently on the bowed shoulders of {BENT}, on the right. {TWO}. {SYNABG}.",
  "His hands rest quietly on her shoulders; she breathes in deeply. No light comes from the hands." + E2 + MANT)
S('A13b', "In {SYNA}: {UPRIGHT}, with her face and both open hands lifted in praise, her lips closed in a quiet smile; her short stick lies on the floor. {ONE}. {SYNABG}. Medium view.",
  "She stands straight and slowly lifts her open hands a little higher. Her lips stay closed and no teeth show. Exactly one person." + FROZEN)
S('A14a', "In {SYNA}: {RULER}, stands before the seated people with an angry, reddened face and one raised hand. In front of him, seen from behind, sit several listeners. Medium view.",
  "He speaks sternly and shakes his raised hand once; the listeners stay seated with their backs to us." + LIPS + FROZEN)
S('A15a', "Early morning before a small stable of field stone: a bearded Jewish farmer in a brown tunic unties a brown ox and a grey donkey from a wooden rail; a stone water trough stands beside them. {ONE}. Medium view.",
  "The farmer loosens the rope at the rail; the ox and the donkey stand still. Exactly one person and two animals from beginning to end." + FROZEN)
S('A15b', "Close view of the face of {JESUS}, stern and grieved, answering someone out of the picture. {ONE}. {SYNABG}.", "He speaks firmly and does not look away. Exactly one person." + LIPS + EYES + MANT)
S('A16a', "On the floor of beaten earth in slanting daylight lie a cut, thick old rope and beside it a short plain walking stick that nobody needs any more. {NOPEOPLE}. Close view.", STILL, 'D')
S('A17a', "In {SYNA}: in the middle stands {UPRIGHT}, and round her {SYNMEN}, and women with head shawls rejoice with lifted open hands; at the right edge three men in fine dark mantles look down, ashamed. {NOHALO}. Wide view.",
  "The people look at the woman with joy; the three men at the edge lower their eyes. Everyone keeps his place and his own posture; no mouth opens wide." + FROZEN)

# ===== Luke 14:15-24 the great banquet
S('B15a', "Evening in {PROOM}: {TABLE}; the guests are {GUESTS}, and {JESUS}, is one of them; a stout man with a combed black beard and a brown mantle raises his clay cup to him with a satisfied face. {TASSEL}. Medium-wide view.",
  "The stout man speaks and holds his cup up; the others listen and nod." + MANT + FROZEN)
S('B15b', "Close view of {JESUS}, leaning on his left elbow at a low table by lamplight, turning to the man beside him, who is out of the picture, and beginning a story. {ONE}. {PROOMBG}.",
  "He speaks calmly and thoughtfully. Exactly one person." + LIPS + EYES + MANT)
S('B16a', "In {BHALL}: {HOST}, stands with folded hands and looks proudly over the laid tables, and {SERVANT}, sets down a last jug. {TWO}. All the couches are empty. Wide view.",
  "The host nods slowly; the servant lets go of the jug and stands up straight." + E2 + FROZEN)
S('B17a', "At the open door of a town house in late daylight: {SERVANT}, bows slightly with one hand held out in invitation. {ONE}. Medium view from inside the house.",
  "He speaks politely and waits with his hand held out. Exactly one person." + LIPS + FROZEN)
S('B18a', "A bearded man in a good green mantle stands on the threshold of his house, points over his shoulder at a brown ploughed field and lifts his other hand in apology to {SERVANT}. {TWO}. Bright daylight. Medium view.",
  "The man in green talks and shrugs a little; the servant listens and lowers his eyes." + E2 + FROZEN)
S('B19a', "In a farmyard a red-bearded farmer in an ochre tunic stands proudly beside a yoke of two strong brown oxen, lays his hand on one ox's neck and waves the invitation away; four more pairs of oxen stand in a row behind him. {ONE}. Bright daylight. Medium-wide view.",
  "The farmer pats the ox and shakes his head with a smile, his lips closed; the oxen stand still. Exactly one person." + FROZEN)
S('B20a', "A young bridegroom of about twenty-five with a green wreath on his black hair and his bride, a mature woman of about twenty-five in a dark-red dress and a cream veil laid back over her hair, stand together in a doorway; he half closes the door. {TWO}. Warm light behind them. Medium view.",
  "The bridegroom shakes his head and draws the door a little closer; the bride stays beside him." + E2 + FROZEN)
S('B21a', "In {BHALL}: {HOST}, his face dark with anger, points with a stretched arm to the open door; {SERVANT}, stands before him with bowed head. {TWO}. The couches behind them are still empty. Medium view.",
  "The host speaks sharply and keeps pointing to the door; the servant nods." + E2 + LIPS + FROZEN)
S('B21b', "In a narrow alley of a stone town in evening light: {SERVANT}, beckons, and {POOR}, look up at him in surprise. Medium-wide view.",
  "The servant beckons with one hand; the poor people look at him and one after another begin to smile with closed lips. No one walks." + FROZEN)
S('B22a', "In {BHALL}: {POOR}, now sit and lie on the cushioned couches round the long tables and eat with wonder in their faces; several couches at the far end are still empty. Warm lamplight. Wide view.",
  "The guests eat slowly and look about them in wonder. Their number stays the same." + FROZEN)
S('B23a', "On a country road between hedges at dusk: {SERVANT}, takes a ragged wanderer with a grey beard and a bundle by the arm and points with his other hand to a brightly lit house on a hill. {TWO}. Medium-wide view.",
  "The servant speaks kindly and keeps pointing to the house; the wanderer looks that way, doubtful." + E2 + FROZEN)
S('B24a', "A carved wooden door of a rich house, closed, seen from outside in the blue of evening, with a line of warm light under it; on the step before it lies one dropped festive garland. {NOPEOPLE}. {NOWRITE}. Medium view.", STILL, 'D')

# ===== Luke 15:1-7 the lost sheep
S('C01a', "On a sunny village square in clear forenoon light under a pale blue sky: {JESUS}, sits on a low wall, and round him press {LEVI}, two other tax collectors in good coloured tunics, a rough labourer, a woman of about forty-five with a bright shawl and other poor people, all listening eagerly. {TASSEL}. Wide view.",
  "He speaks to them kindly; they lean on one another and listen. No one stands up." + MANT + FROZEN)
S('C02a', "Three grave Jewish teachers with long grey and black beards, in long dark-brown and dark-blue tasselled mantles, stand apart in the shade of a wall and mutter to one another with disapproving faces. {THREE}. Medium view.",
  "One mutters behind his hand; the other two frown and shake their heads slightly." + E3 + FROZEN)
S('C03a', "Close view of {JESUS}, looking up with friendly, searching eyes at men standing out of the picture, beginning a story. {ONE}. A sunlit limestone wall behind, out of focus.",
  "He speaks quietly, one eyebrow a little raised. Exactly one person." + LIPS + EYES + MANT)
S('C04a', "On a wide green pasture in evening light: {SHEPHERD}, stands at the edge of a large flock of cream-white sheep and counts them with a pointing finger, his face suddenly worried. {ONE}. Wide view.",
  "He stops counting and looks up toward the hills; the sheep graze quietly." + FROZEN)
S('C04b', "Night is falling in {HILLS}: {SHEPHERD}, small, climbs along a steep, rocky slope and holds one hand to his mouth, calling. {ONE}. Very wide view.",
  "He stands on the slope and turns his head slowly, listening. Exactly one person." + FROZEN)
S('C04c', "Close view: one single cream-white sheep is caught in a thorn bush among grey rocks at dusk and looks up, frightened. No people. Exactly one sheep.",
  "The sheep lifts its head a very little and listens. It stays in the bush. Exactly one sheep." + FROZEN)
S('C05a', "{SHEPHERD}, carries one cream-white sheep across both his shoulders, holding its legs before his chest with both hands, and laughs quietly with closed lips, dawn light on the hills behind him. {ONE}. Exactly one sheep. Medium view.",
  "He stands and turns his face to the sheep on his shoulders; the sheep lies quiet. Exactly one person and one sheep." + FROZEN)
S('C06a', "Before a small stone house in the morning: {SHEPHERD}, with the sheep on his shoulders, tells his news to four neighbours, two men and two women in plain wool clothes, who lift their hands and rejoice with him. Medium-wide view.",
  "He speaks happily and the neighbours look at the sheep and nod. No one new comes. No mouth opens wide." + FROZEN)
S('C07a', "High above the dark earth the whole sky is filled with one soft, even, golden-white brightness. {FORMLESS}. {EMPTY}. Far below lies a single small dark hill. No sun disc. Very wide view.", STILL, 'I')
S('C07b', "A rough man of about fifty with a scarred, sun-browned face and a grey-black beard kneels alone on a bare floor, his forehead on his folded hands, weeping without tears. {ONE}. Soft plain daylight from the side. Medium view.",
  "He breathes deeply and slowly lifts his face, relieved. His face stays dry. Exactly one person." + FROZEN, 'I')

# ===== Luke 15:8-10 the lost coin
S('D08a', "In {HUT}: {COINWIFE}, sits at a low wooden table by one small, open clay oil lamp and looks at a row of silver coins, her hand at her mouth in dismay. {ONE}. Exactly nine silver coins lie in one straight row on the bare table, side by side with a little space between them. Medium-close view.",
  "Only the woman moves: she draws her hand slowly from her mouth. The nine coins are a still painting and do not move. Exactly one person.")
S('D08b', "In {HUT}: {COINWIFE}, bends low, holds a small open clay oil lamp in one hand and sweeps the earth floor with a short twig broom in the other, searching every corner. {ONE}. Medium view.",
  "She sweeps slowly once and holds the lamp lower. The flame stays small. The air stays clear: no dust. Exactly one person." + FROZEN)
S('D09a', "Close view of the face and hand of {COINWIFE}, who holds one single small silver coin up in the lamplight between two fingers, her eyes shining, her lips closed in a smile. {ONE}. Dark wall behind.",
  "She turns her eyes from the coin upward in joy; the coin stays the same small size and does not flash. Exactly one person.")
S('D09b', "At the door of a village house in morning light: {COINWIFE}, shows the small coin in her open palm to three neighbour women of about fifty in brown and grey shawls, who rejoice with her. {FOUR}. Medium view.",
  "The women bend their heads over the open palm and nod happily with closed lips. Exactly four people from beginning to end." + FROZEN)
S('D10a', "A quiet row of {ANGELS}, stand close together in even, golden-white light and look down with deep joy, their lips closed. Exactly five figures. No wings. {NOHALO}. Medium view from slightly below.",
  "They stand quietly and look down; one slowly bows his head. No wings appear and the light stays exactly as it is painted. Exactly five figures." , 'I')

# ===== Luke 15:11-32 the two sons
S('E11a', "In the evening sun before {HOMESTEAD}: {PFATHER}, stands in the middle at the gate; on his left {YSONRICH}, looks away down the road, and on his right {OSON}, stands with folded arms. {THREE}. Medium-wide view.",
  "The father looks from one son to the other; the younger keeps looking down the road." + E3 + FROZEN)
S('E12a', "In a plain, spacious room of a farmhouse: {YSONRICH}, stands on the right with one demanding open hand stretched out before {PFATHER}, who sits on a wooden chair on the left and looks up at him, wounded. {TWO}. Medium view.",
  "The young man speaks impatiently with his hand held out; the father sits still and looks at him with sorrow." + E2 + FROZEN)
S('E12b', "Close view on a wooden table: the old hands of a man in cream sleeves push one of two equal heaps of rough silver pieces across the table. {HANDS}. Exactly two hands and two heaps.",
  "The old hands rest beside the heap and draw back slowly. The silver does not move and does not spill. Exactly two hands.")
S('E13a', "On the straight road that leads away from {HOMESTEAD}: {YSONRICH}, seen from behind, goes away with a laden brown donkey and does not look back; far behind at the gate, very small, stands his father. {TWO}. Wide view.",
  "He takes one or two slow steps and stays the same size, fully in the picture; he does not look back. The house and the tiny figure behind him are a still painting." + E2 + FROZEN)
S('E13b', "Night in a distant country: at a table in a lamplit hall {YSONRICH}, lifts a cup among six laughing men in bright foreign robes and pours out silver from a purse with the other hand. Everyone is fully dressed. Medium-wide view.",
  "The men lift their cups and lean toward him; he holds his cup up. The silver lies still. No mouth opens wide. No one new comes." + FROZEN)
S('E14a', "Morning in the same hall: the table is bare, cups lie overturned, the lamps are out, and an empty leather purse lies open in the grey light. {NOPEOPLE}. Medium view.", STILL, 'D')
S('E14b', "In {FARCITY}: the market stalls are empty, thin people sit along the wall, and {YSON}, stands among them with an empty clay bowl in his hands. Medium-wide view.",
  "He looks down into the empty bowl. The people by the wall sit still. No one gives him anything." + FROZEN)
S('E15a', "Before a country house a fat, clean-shaven landowner in a yellow foreign robe points with his whole arm to a muddy field, and {YSON}, stands before him with bowed head. {TWO}. Medium view.",
  "The landowner keeps his arm stretched toward the field; the young man nods without lifting his head." + E2 + FROZEN)
S('E15b', "In {PIGFIELD}: {YSON}, walks among the pigs with a wooden bucket. {ONE}. Wide view.",
  "He stands among the pigs, his shoulders low, the bucket hanging still from his hand; the pigs nose slowly at the trough. Exactly one person." + FROZEN)
S('E16a', "Close view: {YSON}, crouches by a rough wooden trough and looks with hunger at one long, dry, brown carob pod in his hand; the dark snouts of two pigs feed beside it. {ONE}. {PIGBG}.",
  "He looks at the pod in his hand and swallows; he does not eat. The pigs feed on. Exactly one person." + FROZEN)
S('E17a', "Close view of the face of {YSON}, in cold daylight, lifting his head as a thought strikes him. {ONE}. {PIGBG}.",
  "His eyes open wider and he looks into the distance; he speaks a few low words to himself. Exactly one person." + LIPS + EYES)
S('E17b', "In the sunny courtyard of a farmhouse: five hired servants in plain brown tunics sit round a cloth in the shade of an olive tree with a great heap of round loaves, more than they can eat. Clear daylight. Medium view.",
  "The men break bread and eat at their ease. Exactly five men from beginning to end." + FROZEN, 'I')
S('E18a', "{YSON}, has got up and stands with a straight back among the pigs in the first morning light, his face turned to the far horizon. {ONE}. {PIGBG}. Medium view.",
  "He breathes in deeply and nods to himself; his empty hands hang at his sides. Exactly one person." + FROZEN)
S('E19a', "On a long, empty road through dry hills: {YSON}, walks barefoot, seen from the side, his head low, practising words under his breath. {ONE}. Clear daylight. Medium view.",
  "He walks slowly on in the direction he already faces and stays in side view, his lips moving a little. Exactly one person." + AIR + SKY)
S('E20a', "On the flat roof of the farmhouse in late daylight: {PFATHER}, leans on the low parapet, shades his eyes with one hand and looks down a long pale road. {ONE}. Medium view from the side.",
  "He lowers the hand from his eyes and leans forward; he has seen someone. Exactly one person." + FROZEN, 'I')
S('E20b', "Seen from a height: on the long, straight, pale road between green barley fields, very small and far away, comes one lonely, ragged figure. Exactly one tiny figure. Very wide view.",
  "The tiny figure stays small and far away and hardly moves. " + "The fields and the sky are a still painting and stay exactly as they are painted.")
S('E20c', "On the pale road {PFATHER}, runs toward us with open arms, his dark-red mantle gathered up in one hand, his white hair blown back, his face full of longing. {ONE}. {ROADBG}. Medium-wide view.",
  "He runs with open arms and stays the same size, fully in the picture. Exactly one person." + AIR)
S('E20d', "On the pale road: {PFATHER}, on the left, holds {YSON}, on the right, tightly in both arms and kisses his cheek; the young man's face is hidden against his father's shoulder. {TWO}. {ROADBG}. Medium-close view.",
  "They stand in the embrace and hardly move; the father's hand presses the young man's back. Both of the father's hands stay where they are painted." + E2)
S('E21a', "On the road: {YSON}, has sunk to his knees on the right and looks up at {PFATHER}, who bends over him on the left with both hands on his shoulders. {TWO}. {ROADBG}. Medium view.",
  "The young man speaks haltingly; the father shakes his head a little and holds his shoulders." + E2 + FROZEN)
S('E22a', "At the gate of {HOMESTEAD}: {PFATHER}, his arm round the shoulders of {YSON}, calls to {HSERV}, who come out with folded cloths in their arms. Medium-wide view.",
  "The father speaks and points to the house with his free hand; the servants stand still and listen." + LIPS + FROZEN)
S('E22b', "Close view: two servants' hands lay a long, splendid robe of deep blue wool with a gold woven border over the shoulders of a young man in a torn grey-brown tunic, seen from the chest down. No faces.",
  "The hands settle the robe on the shoulders and stay there. The robe keeps its colour and shape.")
S('E22c', "Very close view: the wrinkled hand of an old man in a cream sleeve pushes a plain gold signet ring onto the finger of a thin, dirty young hand. {HANDS}. Exactly two hands and one ring.",
  "The old fingers hold the ring on the young finger and stay there. The ring stays small and dull and does not flash. Exactly two hands.")
S('E22d', "Close view, low: a servant's hands tie a new leather sandal on a young man's dusty foot; the second sandal stands beside it on the pale paving stones. No faces.",
  "The hands draw the strap tight and rest. Exactly two feet and two sandals.")
S('E23a', "In {DUSKYARD}: a long table is laid for a feast, with a great dish of roast meat, bread and fruit, and {HSERV}, carry in jugs and garlands. Medium-wide view.",
  "The servants set their jugs down on the table and stand back. No one new comes." + FROZEN)
S('E24a', "In {DUSKYARD}: at the head of the feast table stands {PFATHER}, with one arm round a young man with washed and combed curly dark-brown hair and a deep-blue robe with a gold border; round the table neighbours and servants lift their clay cups to them. Warm lamplight. Medium-wide view.",
  "The father holds the young man close and looks at him; the guests hold up their cups. No mouth opens wide." + FROZEN, refs=['PFATHER'])
S('E25a', "At dusk on a field path: {OSON}, comes home alone with a wooden hoe on his shoulder and stops short, listening; far behind him on the hill the windows and the courtyard of a farmhouse glow with light. {ONE}. Medium-wide view.",
  "He stands still and turns his head toward the house, frowning. Exactly one person." + FROZEN)
S('E26a', "Outside the lit gate: a young servant in a cream tunic points joyfully back into the courtyard, and {OSON}, stares at him with a hardening face. {TWO}. Dusk. Medium view.",
  "The servant speaks eagerly; the older son's jaw tightens and he does not smile." + E2 + FROZEN)
S('E28a', "In the dark outside the courtyard wall: {OSON}, stands with folded arms and his back to the lit gate, his face turned away in anger. {ONE}. Medium view.",
  "He stands stiffly, breathing hard, and does not turn round. Exactly one person." + FROZEN)
S('E28b', "Outside the lit gate at dusk: {PFATHER}, has come out to {OSON}, and lays one hand on his crossed arm, pleading; the older son looks past him. {TWO}. Medium view.",
  "The father speaks gently, his hand on his son's arm; the son keeps his face turned away." + E2 + LIPS + FROZEN)
S('E29a', "Close view of the face of {OSON}, bitter and hurt, speaking hard words, lamplight on one side of his face. {ONE}. Dark wall behind.",
  "He speaks bitterly and strikes his own chest once with his fist. Exactly one person." + LIPS + EYES)
S('E30a', "Seen from the dark outside through the open gate of the courtyard: a warm, lit feast with small figures round a table; in the foreground, black against the light, the outline of a man with folded arms. Wide view.",
  "The dark figure in the foreground stands quite still. The small figures at the table are a still painting.")
S('E31a', "Close view of {PFATHER}, looking at someone out of the picture with great tenderness and pain, one hand held out. {ONE}. Warm light behind him from an open gate, out of focus.",
  "He speaks softly, his hand held out and open. His face stays dry. Exactly one person." + LIPS + EYES)
S('E32a', "Seen from behind, standing between darkness and light: {PFATHER}, has turned to the open, lit gate and holds out his hand to {OSON}, who still stands in the dark an arm's length away and has not taken it. {TWO}. Medium-wide view.",
  "The father keeps his hand stretched out and waits; the older son looks at the hand and does not move." + E2 + FROZEN)
S('E32b', "Close view of {JESUS}, in clear daylight, his story ended, looking quietly from one listener to another, waiting for an answer. {ONE}. A sunlit limestone wall behind, out of focus.",
  "He says nothing more; only his eyes move slowly from one side to the other. His lips stay closed. Exactly one person." + EYES + MANT)

notes = [
 "Text: Luke 13:10-17, 14:15-24 and 15:1-32, exactly the verses chosen in story-spine.json, each in full, one beat per verse (1,094 words), cut from the BSB text by program with a check that every word is spoken. Every verse was read in the local snapshot; no slips found.",
 "Speakers: N narrator, JS Jesus, SL the synagogue leader, GU the guest at table, PS the Pharisees and scribes. Everything the people in the parables say is inside Jesus' story and stays in his voice, also the quotation within the quotation in 15:18-19. Luke 14:15 is set in the house of a Pharisee (14:1), whose earlier table talk is not in this unit's verse list.",
 "Still ids: A = Luke 13, B = Luke 14, C, D and E = Luke 15 (the sheep, the coin, the two sons), then verse number and letter; clips are V-<still id> (r = retake). Tags: T from the text, I inferred, D dramatized, REF character sheet (no clip).",
 "JESUS and LEVI are the sheets of s08e01a and s08e03a, word for word (all looks are I). Levi stands for the tax collectors of 15:1 (I). New sheets for this unit only: PFATHER and YSON (the younger son in rags); the son before his journey, the older son and all others are description blocks.",
 "13:11, 13:16: the spirit that disabled her and Satan's binding are spoken as written and not pictured: she is only a bent woman, and a cut rope on the floor stands for being set free (D). Healing is shown by the hands and then by her standing straight, without light. The synagogue leader and the critics are Jews among Jews and not caricatures.",
 "14:15-24: who is meant by the invited and by those brought in is not decided on screen. 14:23 'compel' is an urgent arm and a pointing hand, no force. 14:19 five yoke are painted as pairs; 15:4 a hundred sheep is a large flock, not counted; 15:8 nine coins lie on the table while the tenth is lost.",
 "15:7 and 15:10: joy in heaven is formless light and a row of grave figures in white without wings (I). God is not pictured. That the father watches from the roof (15:20) is I; the text says only that he saw him while he was still in the distance. 15:13 'wild living' is a drinking table with everyone dressed; 15:30 is spoken as written and not pictured. 15:23 the calf is only a dish on a table. 15:32 leaves the older son outside with the hand still held out, because Luke does not say what he did.",
 "For assembly. Use the PAINTING, not the clip: E16a (in the clip he eats the pod, against 15:16), E22b (the robe slides over his head), E20d after the first 1.5 s (the hands lose their owner). Cut: V-A12a after 2 s (she straightens before she is healed), V-D09a after 2.5 s (grin), V-D10a after 2 s, V-E17b after 2.5 s. A15a: crop the left fifth, the post of the rail looks like a cross.",
 "Narration is not generated in this unit; shots are laid at assembly."]
author._clips[:] = [c for c in author._clips if STILL not in c['prompt']]      # budget: a picture in which nothing moves needs no clip
finish(ID, "Who Do You Say I Am, part 5 of 6: Lost and found", "Luke 13:10-17; 14:15-24; 15:1-32", C, B, VO, notes,
       ["Every spoken word is Scripture: Luke 13:10\u201317, 14:15\u201324 and 15:1\u201332.", "The imagery is artistic interpretation."], a['style'])
