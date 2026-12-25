#!/usr/bin/env python3
"""Builds episodes/s06e03c/episode.json (2 Kings 19-20; a lite unit). Run from the repo root."""
import sys, json; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's06e03c'; j = L('s04e02c'); t = L('s05e06c'); K = json.load(open(f'episodes/{ID}/cast.json'))
h = L('s06e03b'); C = dict(K['characters']); C['TEMPLE_P'] = t['characters']['TEMPLE_P']
C.update(HEZEKIAH=h['characters']['HEZEKIAH'], RABSHAKEH=h['characters']['RABSH'], SENNACHERIB=h['characters']['SENN'], ELIAKIM=h['characters']['ELIAKIM'])
B = {k: j['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HILLS', 'HILLBG', 'NOWRITE', 'EMPTY', 'SHEETBG', 'FORMLESS']}
B.update({'ASSYR': h['blocks']['ASSYR'], 'ACAMP': h['blocks']['ACAMP'], 'SHEBNA': h['blocks']['SHEB'], 'JERUSW': h['blocks']['WALLJ']})
PLAIN = C['HEZEKIAH']['desc'].split(', wearing an ankle-length')[0]
B.update({
 "HEZSACK": PLAIN + ", bareheaded, barefoot, wearing one coarse, shapeless, dark-brown sackcloth tunic to the shins, grey with ash",
 "HOLYH": "the main hall of the temple by the light of a few small oil lamps: a deep, high room whose walls are panelled all over with plain dark cedar and gold, empty floor, a dark blue and purple curtain without figures at the far end",
 "PHALL": "a room of the king's palace with plain walls of smooth cream plaster and a floor of stone slabs",
 "PALBG": "Behind there is only one plain wall of smooth cream plaster with nothing hanging on it",
 "IROOM": "the prophet's small, bare, whitewashed room with a wooden stool, a low table and closed scrolls in a clay jar",
 "PRIESTSK": "leading priests, grey-bearded men in coarse dark-brown sackcloth tunics, their feet bare",
 "BEDR": "the king's bedroom: a low wooden bed with a woollen blanket against a plain cream plaster wall, dim light",
 "STAIR": "a broad outdoor stairway of pale stone steps in a palace courtyard, in bright sun",
 "BABYL": "envoys of Babylon, clean-robed men with bronze skin and long, wavy black beards in ankle-length white and blue fringed robes and tall, soft, pointed white caps",
 "TREAS": "the king's treasure house, a stone vault with shelves of silver bowls, golden cups, jars of oil and heaps of spices",
 "FOREST": "dark, giant cedars on the snowy slopes of Lebanon",
})
C['HEZSICK'] = {"name": "Hezekiah in his illness", "ref": "refs/REF-HEZEKIAH-SICK.jpg", "voice": "", "desc": PLAIN + ", now ill: bareheaded, his cheeks fallen in, his skin damp with fever, dark rings under his eyes, wearing only one plain, long-sleeved cream linen undertunic to below the knees, barefoot, no robe, no gold band and no belt"}
VO = {"HE": "am_michael 1", "IS": "bm_daniel -1", "SE": "bm_fable -2", "EK": "bm_lewis", "G": "bm_george -2"}
def b(ch, x, y, **sp): beats([('2KI', ch, x, y)], {('2KI', ch, int(k[1:])): v for k, v in sp.items()})
def say(ch, x, y, who):
    for v in range(x, y + 1):
        s = bsb.verse('2KI', ch, v).replace('“', '').replace('”', '').strip()
        author._beats.append({"id": f"b2ki{ch}_{v:02d}", "ref": {"book": '2KI', "ch": ch, "v": [v, v]}, "segs": [{"sp": who, "text": s}]})
b(19, 1, 7, v3='EK', v4='EK', v6='IS', v7='IS'); b(19, 9, 10, v9='SE', v10='SE'); b(19, 14, 16, v15='HE', v16='HE'); say(19, 18, 19, 'HE'); b(19, 20, 20, v20='IS'); say(19, 22, 22, 'IS'); say(19, 28, 28, 'IS'); say(19, 32, 34, 'IS'); b(19, 35, 37)
b(20, 1, 7, v1='IS', v3='HE', v5='G', v6='G', v7='IS'); b(20, 9, 13, v9='IS', v10='HE'); b(20, 15, 17, v15=['IS', 'HE', 'HE'], v16='IS', v17='IS'); b(20, 19, 21, v19='HE')
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people', 6: 'six people'}
def M(i, prompt, motion='', k=None, tag='T'):
    end = '' if motion == '' else (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + FROZEN
    S(i, prompt, motion + end if motion else '', tag, 5)
F = " Their mouths stay closed."; LP = " The lips barely part."
for k in K['characters']:
    REF(C[k]['ref'][5:-4], "Character reference sheet of {" + k + "}. On the left the whole figure from the top of his head down to his feet stands completely inside the picture, small enough that there is empty background above his head and below his feet; on the right the head-and-shoulders portrait of the same man. Plain warm-grey background. One person only, shown twice. The lips are closed. {SHEETBG}.")

REF('REF-HEZEKIAH-SICK', "Character reference sheet of " + C['HEZSICK']['desc'] + ". On the left the whole standing figure from head to feet, on the right the head-and-shoulders portrait of the same man. Plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", ['HEZEKIAH'])

# ===== A: 19
M('A01a', "{HEZEKIAH}, tears his dark wine-red robe from the neck downward with both hands, his face full of horror. {ONE}. {PALBG}. Medium view.", "He grips the torn edges of the robe with both fists and trembles; his head sinks a little." + F, 1)
M('A01b', "Seen from behind, a barefoot, bareheaded man with very short, curly black hair in a dark-brown sackcloth tunic goes up alone toward {TEMPLE_P}. {ONE}. Grey morning light. Wide view.", "He walks slowly on toward the porch, away from us, always seen from behind.", 1)
M('A02a', "{ELIAKIM}, in the middle, {SHEBNA}, on the left and two {PRIESTSK}, on the right walk through a street of plain stone houses, all four in coarse dark-brown sackcloth instead of their robes. {FOUR}: four men. {GRAVE}. Medium-wide view.", "The four men come slowly toward us." + F, 4)
M('A03a', "In {IROOM}: {ELIAKIM}, in dark sackcloth, on the left, speaks with folded hands to {ISAIAH}, who sits on the stool on the right and listens. {TWO}: two men. Medium view.", "The man in sackcloth speaks; the prophet listens and does not move." + LP, 2)
M('A03b', "In a dim room an exhausted woman in a grey shawl lies on a mat with closed eyes, covered by a blanket to the chin, and two midwives in brown shawls kneel beside her and look at one another helplessly. {THREE}: three women. Medium view.", '', tag='I')
M('A04a', "Outside the wall of Jerusalem {RABSHAKEH}, stands before the ranks of his soldiers and shouts up to the wall with an open, mocking mouth, one arm lifted. {JERUSW}, seen on the left. Medium-wide view.", "He calls out mockingly, his arm lifted and still; the soldiers behind him stand still.")
M('A04b', "On top of the wall of Jerusalem frightened men, women and children of the city sit close together and look down in silence. {GRAVE}. Medium view.", "They sit close together and look down; a mother draws her child nearer." + F)
M('A05a', "In {IROOM}: {ISAIAH}, has risen from his stool and stands tall and calm before four men in dark sackcloth who look at him with hope. Exactly five men. Medium view.", "He stands calm and looks at them; the others wait." + F, 5)
M('A06a', "Close view of {ISAIAH}, speaking with great calm and certainty. {ONE}. A whitewashed wall behind him. {NOHALO}.", "He speaks calmly, his head still. His eyes stay natural and do not glow." + LP, 1)
M('A07a', "At night in {ACAMP}, a dusty messenger kneels before {SENNACHERIB}, who has sprung up from his ivory-coloured chair, alarmed. {TWO}: two men. Torchlight. Medium view.", "The kneeling man speaks; the king stands and stares at him.", 2)
M('A09a', "Far in the south, a great army of dark-skinned warriors of Cush in white kilts with leopard skins, long bows and tall feathers marches out of a desert valley beside a wide river. Wide view.", "The front rows march slowly on toward us.")
M('A10a', "{SENNACHERIB}, seated on his chair before his tent, dictates with a pointing finger to a bearded scribe in a brown robe who writes on a clay tablet; the tablet is seen from behind. {TWO}: two men. {NOWRITE}. Medium view.", "The king speaks, his finger still; the scribe bends over the tablet." + LP, 2)
M('A10b', "Close view of {SENNACHERIB}, contemptuous and cold, looking down on us. {ONE}. Dark crimson tent cloth behind him.", "He speaks with contempt; his head stays still." + LP, 1)
M('A14a', "{HEZEKIAH}, stands and reads a long, unrolled letter of pale leather that he holds with both hands, its back turned to us; two dusty Assyrian messengers in red tunics wait behind him. {THREE}: three men. {NOWRITE}. {PALBG}. Medium view.", "He reads, his eyes moving over the letter; his hands tremble a little." + F, 3)
M('A14b', "In {HOLYH}: {HEZEKIAH}, kneels and spreads the long, pale leather letter out on the floor before him with both hands. {ONE}. {NOWRITE}: the letter shows only its blank back. {NOHALO}. Medium-wide view.", "He smooths the letter on the floor with both hands and then holds still.", 1)
M('A15a', "In {HOLYH}: {HEZEKIAH}, kneels before the letter with both arms lifted and his face raised in prayer. {ONE}. {NOHALO}. Medium view.", "He prays with lifted arms, his lips barely moving. The small lamp flames stay the same.", 1)
M('A15b', "The whole wide earth seen from a great height at dawn, with sea, mountains, rivers and deserts, under a sky with the last stars. {EMPTY}. Very wide view.")
M('A16a', "Close view of {HEZEKIAH}, praying, tears in his lifted eyes, his face lit by small lamps outside the picture. {ONE}. Dark cedar wall behind him. {NOHALO}.", "He prays quietly. His face stays exactly as wet as it is painted." + LP, 1)
M('A18a', "{ASSYR}, throw crude wooden and stone idols, short figures with round eyes, into a great fire before a burning city. Night. Medium-wide view.", "The soldiers stand before the fire; the fire stays the same size.")
M('A19a', "Seen from high above: Jerusalem, a small walled city of pale golden stone with flat roofs, lonely on its hill in the first light, and all round it in the dark valleys hundreds of watch fires. Very wide view.")
M('A20a', "{HEZEKIAH}, stands up from a bench, holding his breath, while {ELIAKIM}, who has come in, speaks to him with a shining face. {TWO}: two men. {PALBG}. Medium view.", "The older man speaks; the king listens, his hand on his breast." + LP, 2)
M('A22a', "{ISAIAH}, stands on a flat roof under a stormy evening sky and stretches out his arm toward the far camp fires in the valley. {ONE}. {NOHALO}. Medium view, from slightly below.", "He speaks with outstretched arm; the arm does not move. His mantle hangs still." + LP, 1)
M('A28a', "Close view of the head of a mighty black bull, held by a bronze ring through its nose with a taut rope that leads out of the picture; its angry eye rolls. {NOPEOPLE}.", "The bull snorts and pulls back a very little; the rope stays taut.", 0, 'I')
M('A32a', "Before the city wall in the empty morning field lie an unused wooden siege ladder and one bundle of arrows in the grass, and the gate behind stands firmly shut. {JERUSW}. {NOPEOPLE}. Wide view.")
M('A33a', "Close view of {ISAIAH}, his piercing eyes looking far away, a wind in his grey hair. {ONE}. Dark, stormy sky behind him. {NOHALO}.", "He looks into the distance and speaks; his hair stirs." + LP, 1)
M('A34a', "Jerusalem, a small walled city of pale golden stone with flat roofs, on its hill under a dark, heavy cloud, and one broad, soft patch of golden light rests only on the city. {EMPTY}. {FORMLESS}. Very wide view.")
M('A35a', "Deep night over {ACAMP}: a pale, wide, soft light without form moves over the sleeping tents like a silent mist. No figure, no wings. {FORMLESS}. {EMPTY}. Very wide view.")
M('A35b', "Grey dawn in {ACAMP}: absolute silence; among the tents lie countless shields, spears and cone-shaped helmets and, far off and indistinct, still shapes under cloaks. No blood, no faces. Very wide view.")
M('A35c', "On the wall of Jerusalem at sunrise a watchman in a brown cloak has let his spear sink and points with a wide-open mouth into the valley; others run up to him. {FOUR}: four men. Medium view.", "The watchman points into the valley; the others stare." , 4)
M('A36a', "{SENNACHERIB}, rides away in a chariot with bowed head, seen from the side; behind him only a small, broken remnant of his army trudges through a vast plain. Wide view.", "The chariot rolls slowly on; the few soldiers walk behind it.")
M('A36b', "Nineveh, a huge city of brown mud brick with thick walls and square towers beside a broad river, at evening. {EMPTY}. {NOWRITE}. Very wide view.")
M('A37a', "In a dark temple hall with walls of brown brick {SENNACHERIB}, kneels, seen from behind, before the huge stone statue of a god with an eagle's head; at the edge, two shadows of men with swords fall on the floor. {ONE}. Medium-wide view.", "The kneeling king bows a little deeper; the shadows on the floor stay as they are.", 1)
M('A37b', "Two men in dark cloaks ride at full gallop on black horses toward wild, snow-covered mountains, one looks back. {TWO}. Wide view.", "The horses gallop on away from us; one rider looks back.", 2)

# ===== B: 20
M('B01a', "In {BEDR}: {HEZSICK}, lies on the bed under the blanket, his eyes sunken; {ISAIAH}, stands at the foot of the bed, grave and sorrowful. {TWO}: two men. Medium view.", "The sick man breathes heavily; the prophet speaks, his hands folded." + LP, 2)
M('B02a', "In {BEDR}: {HEZSICK}, has turned on his side with his face close to the wall, his back to us, one hand flat on the plaster. {ONE}. Medium view.", "He lies with his face to the wall; his shoulders tremble.", 1)
M('B03a', "Close view of {HEZSICK}, his face against a cream plaster wall, weeping bitterly. {ONE}. {NOHALO}.", "He weeps quietly with closed eyes. His face stays exactly as wet as it is painted.", 1)
M('B03b', "Painted as a memory in warm light: {HEZEKIAH}, breaks a standing stone idol pillar with a heavy hammer, and behind him the people rejoice. Medium-wide view.", '')
M('B04a', "{ISAIAH}, stops in the middle of a paved palace courtyard and lifts his head, listening. {ONE}. Evening light. {NOHALO}. Medium-wide view.", "He stands still and lifts his head a little, listening." + F, 1)
M('B05a', "Seen from behind, {ISAIAH}, hurries back over the courtyard to the lit door of the palace. {ONE}. Wide view.", "He walks quickly toward the door, always seen from behind.", 1)
M('B05b', "Close view of a hollow-cheeked hand that wipes a tear from a closed eyelid; only the eye, the cheek and the fingers are seen. {ONE}. Dim light.")
M('B06a', "In {BEDR}: {HEZSICK}, has half sat up in bed and stares at {ISAIAH}, who bends to him and holds his hand; first hope lights the sick face. {TWO}: two men. {NOHALO}. Medium view.", "The prophet speaks gently; the sick man looks at him and breathes deeply." + LP, 2)
M('B06b', "The sun stands over {JERUSW}, and in the fields before the wall farmers sow and shepherds lead their flocks, in deep peace. Wide view.", '', tag='I')
M('B07a', "Close view of a woman's hands that press soft, dark, mashed figs from a clay bowl onto a clean linen cloth. {HANDS}: exactly two hands.")
M('B07b', "In {BEDR}: a grey-bearded servant lays a folded linen cloth on the side of the neck of {HEZSICK}, who closes his eyes in relief; {ISAIAH}, looks on. {THREE}: three men. Medium view.", "The servant holds the cloth in place; the sick man breathes calmly." + F, 3)
M('B09a', "{ISAIAH}, on the left points through a wide window opening to {STAIR}, and {HEZSICK}, on the right, wrapped in a blanket, looks out. {TWO}: two men. Medium view.", "The prophet speaks and points, his arm still; the king looks out." + LP, 2)
M('B10a', "Close view of {HEZSICK}, wrapped in a brown blanket, who thinks and then speaks with a spark in his eyes. {ONE}. {PALBG}.", "He speaks quietly." + LP, 1)
M('B11a', "{ISAIAH}, stands beside {STAIR}, his face and both arms lifted to heaven, and cries out. {ONE}. {NOHALO}. Medium view.", "He prays with lifted arms, quite still." + LP, 1)
M('B11b', "{STAIR}, seen from the front: the lower half of the stairway lies in deep, sharp shadow, the upper half in bright sun. {NOPEOPLE}. Medium-wide view.")
M('B11c', "{STAIR}, seen from the front: almost the whole stairway lies in bright sun, and only the two lowest steps are still in deep, sharp shadow. {NOPEOPLE}. Medium-wide view.")
M('B12a', "{BABYL}, ride on camels loaded with chests up the road to {JERUSW}. Wide view.", "The camels walk slowly on toward the gate.")
M('B13a', "In {PHALL}: {HEZEKIAH}, healthy and proud, receives three {BABYL}, who bow and offer him a golden bowl. {FOUR}: four men. Medium-wide view.", "The envoys bow and hold out the bowl; the king looks at it, flattered." + F, 4)
M('B13b', "In {TREAS}: {HEZEKIAH}, with a sweeping arm shows two amazed {BABYL}, his silver and gold by torchlight. {THREE}: three men. Medium view.", "The king holds out his arm; the envoys look round with greedy eyes." + F, 3)
M('B13c', "In the armory: rows of round bronze shields, bundles of spears and swords along a stone wall, and three men in tall, soft, pointed white caps, seen from behind, walk past them. {THREE}. Medium-wide view.")
M('B15a', "In {PHALL}: {ISAIAH}, on the left, stern, questions {HEZEKIAH}, on the right, who smiles uncertainly. {TWO}: two men. Medium view.", "The prophet speaks; the king answers with a small gesture." + LP, 2)
M('B16a', "Close view of {ISAIAH}, grief and sternness in his eyes. {ONE}. {PALBG}. {NOHALO}.", "He speaks gravely, his head still." + LP, 1)
M('B17a', "Painted as a dark vision: foreign soldiers with torches carry golden bowls, chests and lampstands out of a burning palace at night. {NOWRITE}. Medium-wide view.", '')
M('B17b', "Painted as a dark vision: an empty stone vault with bare shelves; on the dusty floor lies one single broken cup. {NOPEOPLE}. Medium view.")
M('B19a', "{HEZEKIAH}, stands alone at a window opening and looks out over the peaceful evening city, relieved and yet thoughtful. {ONE}. Medium view.", "He looks out and breathes slowly; his eyes sink." + F, 1)
M('B20a', "In a narrow, dark tunnel hewn through the rock two gangs of workmen with picks and small oil lamps meet and reach out their hands to one another through a hole in the last rock wall. Medium view.", "The men stretch their hands through the hole and clasp them." , None)
M('B20b', "Clear water runs out of a rock tunnel into a long stone pool inside the city, and women fill clay jars there. Medium-wide view.", "The women hold their jars at the water; the pool is a flat painted surface.")
M('B21a', "Many people of the city stand in mourning before the closed stone slab of a rock tomb on a hillside at evening; in front stands a boy of twelve with a thin gold band on his dark hair. Wide view.", "The people stand with bowed heads; the boy looks at the stone." + F)

NOTES = [
 "Text: 2 Kings 19:1-7, 9-10, 14-16, 18-20, 22, 28, 32-37; 20:1-7, 9-13, 15-17, 19-21, whole verses. Left out: 19:8, 11-13, 17, 21, 23-27, 29-31; 20:8, 14, 18. Isaiah 36-39 tells the same events and can borrow these pictures.",
 "A lite unit (tier 2): 5 s clips from the Lite model for the scenes with action.",
 "Speakers: N narrator; EK Eliakim for the messengers; IS Isaiah; SE Sennacherib; HE Hezekiah; G the LORD (20:5-6).",
 "Still ids: A = chapter 19, B = chapter 20, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Hezekiah, Sennacherib, the Rabshakeh and Eliakim are the sheets of s06e03b. Hezekiah is about thirty-nine here: he became king at twenty-five (18:2), reigned twenty-nine years, and fifteen of them were added here. Isaiah's age is not given (I).",
 "19:35: the angel of the LORD is a formless light, no blow and no face of the dead is shown. 19:37: the murder is only two shadows. 19:21 is left out with 19:23-27 for length.",
 "20:7 the boil is covered by the cloth. 20:9-11: the BSB has 'steps on the stairway of Ahaz': a stairway, no sundial; the shadow goes back between two pictures.",
 "20:20: the tunnel is the one whose two gangs met in the rock (I, from the inscription found in Jerusalem); no writing is shown. 20:21: Manasseh was twelve (21:1).",
 "Whether the campaign of chapter 18-19 came before the illness is not decided; the order of the text is kept.",
]
finish(ID, "I Have Heard Your Prayer", "2 Kings 19-20, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: 2 Kings 19-20, shortened by whole verses.", "The imagery is artistic interpretation."],
 L('s06e01a')['style'], takes=2)
e = json.load(open(f'episodes/{ID}/episode.json'))
for s in e['stills']:
    if s['tag'] != 'REF' and ('{EMPTY}' in s['prompt'] or '{NOPEOPLE}' in s['prompt']): s['takes'] = 1
json.dump(e, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
