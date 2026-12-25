#!/usr/bin/env python3
"""Builds episodes/s07e01c/episode.json and layout.json (Ezekiel 27-37, selected). Run from the repo root. PAINTINGS unit: no clips."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e01c'; a = L('s04e02a'); a1 = L('s07e01a'); bb = L('s06e05b')
C = {'EZEKIEL': a1['characters']['EZEKIEL']}
B = {x: a['blocks'][x] for x in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HILLBG', 'SHEETBG', 'NOWRITE', 'EMPTY', 'FORMLESS']}
B.update({x: bb['blocks'][x] for x in ['BABYLON', 'BABSOL']}); B['RUIN'] = L('s06e05h')['blocks']['RUIN']
B.update({
 "EXILES": "Judean exiles in Babylonia, bearded men with olive-brown skin and dark, curly hair and women with linen head scarves, in worn ankle-length wool clothes of brown, ochre, grey-blue and dull red",
 "CANAL": "a flat, brown plain with a broad, straight irrigation canal, date palms and a village of low, box-shaped mud-brick houses with completely flat roofs",
 "EHOUSE": "a plain, low room of mud brick with a beaten-earth floor and one small, square window",
 "TSHIP": "one great Phoenician merchant ship of golden-brown cypress wood with a high, curved prow and stern, one tall cedar mast, one broad, square sail striped in purple and blue and a row of long oars",
 "TYRE": "Tyre, a rich, crowded city of tall, box-shaped, flat-roofed houses of pale stone on a rocky island in the sea, with a harbor full of ships; no domes, no arches, no round columns",
 "TYRIANS": "rich Phoenician merchants, men with olive skin, pointed, curled black beards and round, felt caps, in long, purple and saffron-yellow robes",
 "CROC": "one gigantic Nile crocodile with dark-green, stone-hard scales, as long as a ship",
 "NILE": "the broad, green-brown Nile with papyrus thickets, date palms and bare, yellow desert hills behind",
 "SHEP": "two fat, richly dressed shepherds with oiled, black beards, gold rings and thick robes of white wool",
 "FLOCK": "a flock of white and brown fat-tailed sheep",
 "BONES": "clean, bleached, very dry old bones",
 "VALLEY": "a wide, bare, grey-brown valley between low, dry hills under a pale sky",
 "ARMY": "a vast army of strong men with olive-brown skin and dark beards in knee-length tunics of undyed cream wool, with bare hands and without helmets",
 "PLAIN": "Behind there is only one plain, rough, mud-plastered wall in soft shadow",
})
ez = a1['voices']['EZ']; VO = {"EZ": ez, "G": "bm_george -2", "FU": "am_liam"}
n = 0; J = 'EZK'; ORDER = {}
def V(ch, x, y=None, out='EZ', q=None, inq=False, pause=0):       # one beat per verse; out speaks outside the double quotation marks; q = {verse: speaker or list}, default G; inq = the passage starts inside a quotation
    global n; q = q or {}; cur = inq
    for v in range(x, (y or x) + 1):
        segs = []; k = 0; who = q.get(v, 'G'); who = who if isinstance(who, list) else [who]
        for part in re.split('([“”])', bsb.verse(J, ch, v)):
            if part == '“': cur = True
            elif part == '”': cur = False; k += 1
            elif part.strip(): segs.append({"sp": who[min(k, len(who) - 1)] if cur else out, "text": part.strip()}); n += len(part.split())
        b = {"id": f"bezk{ch}_{v:02d}", "ref": {"book": J, "ch": ch, "v": [v, v]}, "segs": segs}
        if pause and v == (y or x): b['pause'] = pause
        author._beats.append(b)
V(27, 1, 5); V(27, 26, 27, inq=True, pause=2.0)
V(29, 1, 4, pause=2.0)
V(33, 1, 3); V(33, 7, inq=True); V(33, 11, inq=True, pause=1.6); V(33, 21, 22, q={21: 'FU'}, pause=1.6); V(33, 31, 33, inq=True, pause=1.8)
V(34, 1, 2); V(34, 5, 6, inq=True); V(34, 11, inq=True); V(34, 14, inq=True); V(34, 16, inq=True); V(34, 23, inq=True); V(34, 31, inq=True, pause=1.8)
V(36, 24, 28, inq=True); V(36, 35, inq=True, pause=2.0)
V(37, 1, 14, q={3: ['G', 'EZ', 'EZ']}, pause=1.8); V(37, 15, 17); V(37, 21, 22, inq=True); V(37, 27, inq=True, pause=1.5)
print(len(author._beats), 'beats', n, 'words')
CH_ = {'A': 27, 'B': 29, 'C': 33, 'D': 34, 'E': 36, 'F': 37}
def P(i, prompt, tag='T'): ORDER.setdefault(f"bezk{CH_[i[0]]}_{int(i[1:3]):02d}", []).append(i); S(i, prompt, '', tag)

# ===== A: 27 the ship of Tyre
P('A01a', "{EZEKIEL}, sits at dusk on the bank of a canal, lifts his face to a quiet, golden light that comes from everywhere, and listens. {ONE}. {FORMLESS}. {NOHALO}. Behind him {CANAL}. Medium-wide view.", 'I')
P('A02a', "Early morning over the sea: {TYRE}. Very wide view from high above.")
P('A03a', "At the harbor of Tyre {TYRIANS}, stand among bales of purple cloth, copper ingots and tall clay jars, while porters carry loads down from the ships. {NOWRITE}. {NOHALO}. Wide view.")
P('A03b', "Close view of one rich Phoenician merchant prince, a man of fifty with olive skin, a pointed, curled black beard and a round, purple felt cap, who looks at himself with satisfaction in a plain, flat disc of polished bronze. {ONE}. {NOWRITE}. Behind him a purple curtain.", 'I')
P('A03c', "{TSHIP}, lies splendid and new on calm, blue water before the rocky island city in golden light. {NOWRITE}. Wide view, seen from the side.")
P('A04a', "Phoenician shipwrights in short brown tunics with adzes and wooden mallets work on the high, curved, half-finished hull of a great wooden ship on a beach. {NOWRITE}. {NOHALO}. Wide view.")
P('A05a', "High on a snow-topped mountain woodcutters in short tunics fell one gigantic, dark-green cedar with bronze axes; the tree begins to lean. {NOHALO}. Wide view.")
P('A05b', "On a beach many men pull with ropes and raise one long, smooth cedar trunk as a mast in the middle of a wooden ship. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('A26a', "On the high, open sea {TSHIP}, heavily laden, drives with straining oarsmen toward a black wall of storm cloud in the east. {NOWRITE}. Wide view, seen from the side.")
P('A26b', "In a wild storm the tall mast of a great wooden ship breaks, and the striped purple and blue sail tears in two; a mountain of green water rises over the ship. {NOPEOPLE}. {NOWRITE}. Medium-wide view.")
P('A27a', "On the slanting deck of a sinking wooden ship sailors and {TYRIANS}, cling to ropes and to the broken mast, while bales and jars slide past them into the sea. {NOGORE}. {NOHALO}. Medium view.")
P('A27b', "Under water, in dim green light: bales of purple cloth, clay jars, ivory tusks and a broken cedar mast sink slowly down into the dark deep. {NOPEOPLE}. {NOWRITE}.")
# ===== B: 29 the monster of the Nile
P('B01a', "In {EHOUSE}, sits {EZEKIEL}, in the last light by the window and lifts his head, listening. {ONE}. {FORMLESS}. {NOHALO}. {NOWRITE}. Medium view.", 'I')
P('B02a', "A king of Egypt, a lean, clean-shaven man of forty with brown skin, in a blue-and-gold striped head cloth, a broad bead collar and a white pleated robe, stands on a stone terrace above {NILE}, his arms spread as if all belonged to him. {ONE}. {NOWRITE}. {NOHALO}. Medium-wide view.")
P('B03a', "{CROC}, lies stretched out in the middle of {NILE}. {NOPEOPLE}. Wide view.")
P('B03b', "Very close view of the head of a gigantic Nile crocodile, half out of the green water, with a cold, yellow eye and long teeth. {NOPEOPLE}.")
P('B04a', "Great bronze hooks on thick, taut ropes that come down from above, out of the picture, have caught the open jaws of {CROC}, which rears up in the foaming river. {NOPEOPLE}. {NOGORE}. Medium-wide view.")
P('B04b', "{CROC}, is pulled by taut ropes out of the river onto the yellow bank, and hundreds of small silver fish hang on its scales. {NOPEOPLE}. {NOGORE}. Wide view.")
# ===== C: 33 the watchman
P('C01a', "Close view of the face of {EZEKIEL}, listening, warm formless light on his forehead and cheek. {ONE}. {NOHALO}. Dark evening sky behind him.", 'I')
P('C02c', "Before a small Judean hill town with a low wall of rough stone, box-shaped, flat-roofed houses and one plain, squat, square watchtower a group of bearded elders lays hands on the shoulders of one young man with a ram's horn at his belt; one elder points up to the watchtower. {GRAVE}. {NOHALO}. {NOWRITE}. No gate, no arch, no battlements. Medium-wide view.")
P('C02b', "On the far horizon, tiny and dark under a cloud of red dust, a long line of riders with lances comes over the bare hills. {NOGORE}. {NOWRITE}. Very wide view.")
P('C03a', "On top of a stone watchtower the young watchman in a brown tunic blows with all his strength a long, curved ram's horn; far behind him rises red dust on the horizon. {ONE}. {NOHALO}. Medium view, seen from the side.")
P('C03b', "Below in the fields people drop their baskets and sickles and run with their children toward the open gate of a small walled hill town. {NOGORE}. {NOHALO}. Wide view.")
P('C07a', "{EZEKIEL}, stands alone upright on the flat roof of a mud-brick house at first light and looks out over the sleeping village of the exiles like a watchman. {ONE}. {NOHALO}. {CANAL}. Wide view.")
P('C07b', "In a dusty lane between mud-brick houses {EZEKIEL}, speaks urgently with one lifted hand to {EXILES}, who stop before him, seen from behind. {NOHALO}. {NOWRITE}. Medium view.")
P('C11a', "A man in a torn brown cloak walks with bent head along a dark, stony path toward a black gorge; behind his back lies warm, golden light over a green land. {ONE}. {NOHALO}. Wide view.")
P('C11b', "The same man in the torn brown cloak has turned round on the stony path, and the golden light falls full on his astonished, wet face. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('C11c', "Close view of {EZEKIEL}, pleading, both open hands stretched toward us, tears in his eyes. {ONE}. {NOHALO}. {PLAIN}.")
P('C21a', "An exhausted, dust-covered man with a torn cloak and cracked lips comes alone, leaning on a stick, along the canal toward the village in the morning light. {ONE}. {NOHALO}. {NOGORE}. {CANAL}. Medium-wide view.")
P('C21b', "In the doorway of a mud-brick house the dust-covered fugitive in the torn cloak has sunk to his knees and speaks with despairing hands to {EZEKIEL}, who stands before him, shaken. {TWO}. {NOHALO}. Medium view.")
P('C21c', "Painted as a dark memory: {RUIN}, under a red evening sky full of smoke. {NOPEOPLE}. {NOGORE}. Very wide view.")
P('C22a', "Night in {EHOUSE}: {EZEKIEL}, sits upright on his mat, one hand at his throat, his lips parted for the first time, and soft, formless light lies on his mouth. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('C22b', "First light of morning: {EZEKIEL}, stands in his open doorway and speaks, his face free and grave, one hand lifted. {ONE}. {NOHALO}. {NOWRITE}. Medium view, seen from outside.")
P('C31a', "In {EHOUSE}, {EXILES}, sit close together on the floor and listen politely to {EZEKIEL}, who sits before them and speaks. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('C31b', "Close view: under the edge of a fine cloak a man's hand secretly closes round a small heap of rough, broken lumps of raw silver. {HANDS}: exactly one hand. No coins, no round discs.")
P('C32a', "By the light of a fire a handsome, black-bearded singer in an ochre robe plays a small wooden lyre and sings with closed eyes, and people round him listen, enchanted. {NOHALO}. {NOWRITE}. Medium view.")
P('C32b', "{EXILES}, get up and go out of the door into the bright lane, chatting and laughing, and {EZEKIEL}, remains sitting alone in the dim room and looks after them. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('C33a', "{EZEKIEL}, stands alone, small and dark, on the canal bank before a huge, darkening evening sky. {ONE}. {NOHALO}. Seen from behind, very wide view.")
# ===== D: 34 the shepherds
P('D01a', "{EZEKIEL}, walks at the edge of the village past a small flock of sheep and stops, listening, a hand on the head of one ewe. {ONE}. {NOHALO}. {CANAL}. Medium view.", 'I')
P('D02a', "{SHEP}, sit on a carpet in the shade of a tent and eat roast meat with both hands; outside in the burning sun stand thin, hungry sheep and look at them. {TWO}. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('D02c', "Close view of three thin, dirty sheep with dull eyes on cracked, bare ground beside an empty stone trough. {NOPEOPLE}.")
P('D05a', "Dusk: scattered sheep flee in all directions over a rocky slope before two grey wolves. {NOPEOPLE}. {NOGORE}. Wide view.")
P('D06a', "One single, small, lost sheep stands on the top of a high, bare mountain before an endless land of dark ridges in cold fog. {NOPEOPLE}. Very wide view.")
P('D11a', "{EMPTY}. A broad, warm beam of golden light breaks through black clouds and moves searching over dark mountains and ravines. {FORMLESS}. Very wide view.")
P('D11b', "Close view: a lamb caught in a thorn bush lifts its head, and warm, golden light falls on it. {NOPEOPLE}. {FORMLESS}.")
P('D14a', "{FLOCK}, spreads over green, flowering mountain pastures with clear brooks under a wide, bright morning sky. {NOPEOPLE}. Very wide view.")
P('D14b', "Close view: a ewe and her lamb lie side by side at rest in deep, green grass with red anemones. {NOPEOPLE}.")
P('D16a', "Stray sheep come one after another out of a dark gorge on a path into golden light. {NOPEOPLE}. {FORMLESS}. Wide view.")
P('D16b', "Close view: a young, brown sheep, one foreleg wrapped in a clean strip of linen, stands up again on its feet in soft morning light. {NOPEOPLE}. {NOGORE}.")
P('D23a', "One shepherd in a plain brown cloak with a long staff goes ahead over a ridge at sunrise, and {FLOCK}, follows him in a long line. {ONE}. {NOHALO}. Seen from behind, his face not visible, wide view.")
P('D31a', "{EXILES}, about twenty men, women and children, sit close together at rest in tall, green grass on a hillside, like a flock, in warm evening light. {NOHALO}. {NOWRITE}. Wide view.")
# ===== E: 36 the new heart
P('E24a', "Seen from high above, long columns of {EXILES}, with bundles and donkeys come on many roads from all sides across wide plains toward far green hills in the morning light. {NOWRITE}. Very wide view.")
P('E25a', "Clear, sparkling drops of water fall like a fine shower from a bright sky on the lifted, dirty faces of a man and a woman, and clean streaks run through the dust. {TWO}. {NOHALO}. Close view.")
P('E25c', "A clear, foaming flood of water between rocks breaks and carries away small, toppled idols: a little calf overlaid with chipped gold, a carved wooden bird and a cracked clay bull. {NOPEOPLE}. No human statues. {NOWRITE}. Medium view.")
P('E26a', "Close view on dark ground: a heavy, grey, rough stone in the form of a fist has cracked open, and from the crack shines warm, red, living light. {NOPEOPLE}.")
P('E26b', "A hard, grey-bearded man of sixty lays both hands on his chest, and his stern face melts into tears and wonder. {ONE}. {NOHALO}. Warm light from the side, dark background. Close view.")
P('E27a', "A soft wind bends golden barley; along a straight, even path through the field walk a father, a mother and a boy side by side, upright and glad. {THREE}. {NOHALO}. Wide view.")
P('E28a', "In a village of new, box-shaped, flat-roofed stone houses on a green hill families sit in the evening under vines and fig trees and share bread. {NOHALO}. {NOWRITE}. Wide view.")
P('E35a', "{EMPTY}. One wide landscape: on the left dead, cracked desert with burnt stumps, and to the right it turns into a green garden with springs, palms and fruit trees. Very wide view.")
P('E35b', "Masons and carpenters in short tunics build up the wall and the gate of a ruined town on a hill with pale stone; behind them stand finished flat-roofed houses. {NOHALO}. {NOWRITE}. No arches. Wide view.")
# ===== F: 37 the valley of dry bones
P('F01a', "A strong wind full of light lifts the cloak of {EZEKIEL}, and carries him, his feet just above the ground, over a dark plain. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('F01b', "{EZEKIEL}, very small, stands in the middle of {VALLEY}; the whole floor of the valley is covered with {BONES}. {ONE}. {NOHALO}. Very wide view from high above.")
P('F02a', "{EZEKIEL}, walks slowly among {BONES}, that lie on all sides on cracked earth, and looks down at them with horror and pity. {ONE}. {NOHALO}. Medium-wide view.")
P('F02b', "Close view: {BONES}, ribs, arm bones and one old skull, half sunk in cracked, grey earth, dry grass between them. {NOPEOPLE}.")
P('F03a', "Close view of {EZEKIEL}, who looks up with humble, wide eyes, his hand on his chest. {ONE}. {NOHALO}. Pale sky behind him.")
P('F04a', "{EZEKIEL}, stands on a rock above the bones in {VALLEY}, and calls out over them with one lifted hand. {ONE}. {NOHALO}. Seen from the side, wide view.")
P('F05a', "A soft, golden breath of wind passes low over a field of {BONES}, and stirs the dust between them. {NOPEOPLE}. {FORMLESS}. Medium-wide view.")
P('F06a', "Very close view: the bones of one old, dry hand lie on cracked earth, and a warm light falls on them. {NOPEOPLE}. {NOGORE}.", 'I')
P('F06c', "A low, golden stream of wind bends the dry grass round two long, clean, bleached old arm bones and a few ribs on cracked earth, and the first green shoots stand between them. {NOPEOPLE}. {FORMLESS}. No skull. Close view.", 'I')
P('F07a', "In a cloud of dust countless {BONES}, fly together through the air over the valley floor, bone to its bone; {EZEKIEL}, steps back and shields his face with his arm. {ONE}. {NOHALO}. Wide view.")
P('F07b', "Whole skeletons, each complete, lie in long rows side by side on their backs on the grey valley floor in clearing dust. {NOPEOPLE}. Wide view.")
P('F08a', "Hundreds of bearded men in cream tunics lie motionless on their backs with closed eyes in long rows on the grey floor of the valley, as if in deep sleep. {NOGORE}. Pale, still, grey light. Very wide view.")
P('F08b', "Close view of one bearded man in a cream tunic, who lies on his back on grey earth with closed eyes, pale and quite still. {ONE}. {NOGORE}. {NOHALO}.")
P('F09a', "{EZEKIEL}, stands among the long rows of still, lying men in {VALLEY}, turns his face to the sky and spreads both arms wide to call the winds. {NOHALO}. {NOGORE}. Medium-wide view.")
P('F09b', "{EMPTY}. From all four sides of a vast sky long, bright streams of wind and cloud rush together over one grey valley. {FORMLESS}. Very wide view.")
P('F10a', "Very close view of the face of one bearded man, lying on grey earth, who opens his eyes and draws his first breath, warm color returning to his cheeks. {ONE}. {NOHALO}. His eyes are quite natural.")
P('F10b', "All over the valley floor bearded men in cream tunics raise themselves on their hands and knees and rise to their feet in golden light. {NOHALO}. {NOGORE}. Wide view.")
P('F10c', "{ARMY}, stands upright in endless rows in {VALLEY}, filled with golden morning light; in the foreground, small, seen from behind, stands {EZEKIEL}. {NOHALO}. {NOWRITE}. Very wide view.")
P('F11a', "{EXILES}, sit hopeless on the ground before a mud-brick wall in the evening, heads on their knees, empty hands. {GRAVE}. {NOHALO}. Medium view.")
P('F11b', "Close view of a hollow-cheeked man of the exiles with a grey-black beard, who stares ahead without hope, a withered twig in his hand. {ONE}. {GRAVE}. {PLAIN}.", 'I')
P('F12a', "In a hillside of pale rock the heavy, rough stone slabs before several dark tomb openings have fallen aside, and golden light streams in. {NOPEOPLE}. {FORMLESS}. Wide view.")
P('F12b', "Men, women and children of Israel in cream-colored clothes walk out of dark, rough rock openings into the morning light, with amazed faces. {NOHALO}. {NOGORE}. Medium-wide view.")
P('F13a', "Close view of an old woman with a linen head scarf, who lifts her face with closed eyes into the light and smiles through tears. {ONE}. {NOHALO}.", 'I')
P('F14a', "A warm wind goes over green hills of Israel, over barley, olive trees and a new, small village, and people stand upright in the fields with their faces to it. {NOHALO}. {NOWRITE}. Very wide view.")
P('F14b', "Fathers, mothers and children of Israel carry their bundles through the open doors of small, box-shaped, flat-roofed stone houses on a green hill. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('F15a', "{EZEKIEL}, sits before his mud-brick house and picks up two plain, straight, wooden sticks from the ground. {ONE}. {NOHALO}. {NOWRITE}. Medium view.")
P('F16a', "Close view: two hands hold one smooth, straight stick and cut into it with a small bronze knife; the carved side is turned away from us. {HANDS}: exactly two hands. {NOWRITE}.")
P('F16b', "{EZEKIEL}, sits on the ground with a second stick and a small bronze knife on his knees, bent over his work; the first stick lies beside him. {ONE}. {NOWRITE}. {NOHALO}. Medium view.")
P('F17a', "Close view: two hands hold two straight sticks end to end in one closed grip, so that they look like one single, long stick. {HANDS}: exactly two hands. {NOWRITE}. Golden light.")
P('F21a', "{EZEKIEL}, holds up one single, long, straight stick before {EXILES}, who crowd round him and look at it in amazement. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('F21b', "Two long columns of people with bundles, one from the left and one from the right, meet on a green plain, and the first men fall into each other's arms. {NOHALO}. {NOWRITE}. Wide view.")
P('F22a', "A great, united people stands on green mountains round one king, who is seen only from behind, small, in a plain cream cloak with a simple gold band on his head. {NOHALO}. {NOWRITE}. Very wide view.")
P('F22b', "Close view of four men from north and south of Israel, in different tunics of cream, ochre, brown and dull red, who stand arm in arm and look ahead with bright faces. {FOUR}. {NOHALO}. {HILLBG}.")
P('F27a', "Evening over the green hills of Israel: above a village with many small, lit windows rests one quiet, wide, golden cloud of light. {FORMLESS}. {NOPEOPLE}. Very wide view.")

NOTES = [
 "PAINTINGS unit. Text: Ezekiel 27-37, selected, every verse whole, cut from the BSB by program: 27:1-5, 26-27; 29:1-4; 33:1-3, 7, 11, 21-22, 31-33; 34:1-2, 5-6, 11, 14, 16, 23, 31; 36:24-28, 35; 37:1-17, 21-22, 27. All else is left out, among it the prince and king of Tyre and Sidon (28), the fall of Egypt (29:5-32), the cedar (31), Edom (35).",
 "Speakers: EZ Ezekiel, who tells his story in the first person (also his answer in 37:3), G the LORD, FU the fugitive from Jerusalem (33:21).",
 "God is never a figure: light, wind, voice. 34:11-16: the LORD who searches for the flock is pictured as light on the hills.",
 "34:23 and 37:22, 24: 'My servant David' and the 'one king' are seen only from behind; the film does not decide here how the promise is fulfilled. The restoration and the opened graves (37:12-14) are pictured as the text says it, without a claim about when.",
 "37:8: flesh and skin on the bones are pictured as men who lie still in tunics; the clothes are for modesty (D). 37:16: the writing on the sticks is turned away from the viewer.",
 "The look of Tyre's ship follows 27:4-7 (cypress planks, cedar mast, sail and awning in blue and purple), the rest is inferred (I).",
 "Still ids: A 27, B 29, C 33, D 34, E 36, F 37, then verse and letter.",
]
STYLE = a['style'].replace("The land of Canaan in the time of the judges, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time,", "The Near East in the days of the Babylonian exile, about two thousand six hundred years ago: where people are described they are people of that time,")
assert 'exile' in STYLE
finish(ID, "Can These Bones Live", "Ezekiel 27-37, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Ezekiel.", "The imagery is artistic interpretation."], STYLE, takes=2)
bt = {b['id']: sum(len(s['text'].split()) for s in b['segs']) for b in author._beats}; assert not set(ORDER) - set(bt), set(ORDER) - set(bt); print('no picture:', set(bt) - set(ORDER))
print('thin:', [(q, w, len(ORDER.get(q, []))) for q, w in bt.items() if w / max(1, len(ORDER.get(q, []))) > 24])
lp = f'episodes/{ID}/layout.json'; lay = json.load(open(lp)) if os.path.exists(lp) else {}
lay.update({"letters": {}, "beat_of": {i: q for q, o in ORDER.items() for i in o}}); lay.setdefault("cues", {"tension": ["C21a", "C21c"], "swell": ["F09a", "F10c"], "strike": "A26b", "resolve": "F27a"})
json.dump(lay, open(lp, 'w'), indent=1)
