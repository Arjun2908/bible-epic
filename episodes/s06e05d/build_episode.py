#!/usr/bin/env python3
"""Builds episodes/s06e05d/episode.json and layout.json (Jeremiah 1-18, selected). Run from the repo root. PAINTINGS unit: no clips."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e05d'; a = L('s04e02a'); i2 = L('s06e02i')
C = {}
def CH(key, name, ref, voice, desc): C[key] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('JEREMIAH', 'Jeremiah', 'REF-JEREMIAH', 'am_echo -1', "Jeremiah the prophet, a lean, slightly stooping Judean man of about thirty-five with light olive-brown skin, a long, bony face with hollow cheeks, a narrow, slightly crooked nose, very deep-set, dark, sorrowful eyes under straight black brows and an early deep line between them, short, black, receding hair and a short, sparse, untrimmed black beard, wearing an ankle-length tunic of coarse, undyed grey-brown wool with a narrow rope belt, a threadbare, dull dark-blue mantle and worn leather sandals")
CH('JEREMIAH_Y', 'Jeremiah as a youth', 'REF-JEREMIAH-YOUNG', 'am_echo -1', "young Jeremiah, a thin, shy Judean youth of about eighteen with light olive-brown skin, a long, narrow, still beardless face with a narrow, slightly crooked nose, very deep-set, dark, thoughtful eyes under straight black brows and short, thick black hair, wearing an ankle-length tunic of undyed cream wool with a narrow rope belt and leather sandals")
B = {x: a['blocks'][x] for x in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOGORE', 'GRAVE', 'HEBREWS', 'HILLBG', 'VILL', 'SHEETBG', 'HILLS', 'NOWRITE', 'EMPTY', 'FORMLESS']}
B['GIDOL'] = i2['blocks']['GIDOL']
B.update({
 "ANATH": "Anathoth, a small village of low, flat-roofed fieldstone houses on a bare hill at the edge of the desert",
 "JERUSW": "Jerusalem, a walled city of pale stone on a narrow ridge between two deep valleys, low flat roofs; no arches, no domes, no spires, no columns",
 "TWALL": "one high, plain wall of huge, squared, pale stone blocks",
 "TGATE": "a high, square gateway with one straight stone beam in a wall of huge, squared, pale stone blocks; no arch, no columns, no writing",
 "JUDEANS": "people of Jerusalem, bearded men in ankle-length wool robes of dull red, ochre, green and brown and women in long-sleeved dresses with linen head scarves",
 "PRIESTS": "priests, bearded men in ankle-length white linen robes with plain, wound white linen caps",
 "BABS": "a dark army of horsemen with pointed bronze helmets and long lances",
 "PSHOP": "a potter's workshop, a half-open room of mud brick with shelves full of plain clay jars and a heap of wet clay",
 "POTTER": "an old, white-bearded potter with strong, clay-covered forearms in a brown, clay-spattered, knee-length tunic",
 "CLOTH": "a broad, plain band of white linen",
 "PLAIN": "Behind there is only one plain, rough, mud-plastered wall in soft shadow",
})
VO = {"JR": "am_echo -1", "G": "bm_george -2", "PE": "am_onyx"}
n = 0; J = 'JER'; ORDER = {}
def V(ch, x, y=None, out='JR', q=None, inq=False, pause=0):       # one beat per verse; out speaks outside the double quotation marks; q = {verse: speaker or list of speakers}, default G; inq = the passage starts inside a quotation
    global n; q = q or {}; cur = inq
    for v in range(x, (y or x) + 1):
        segs = []; k = 0; who = q.get(v, 'G'); who = who if isinstance(who, list) else [who]
        for part in re.split('([“”])', bsb.verse(J, ch, v)):
            if part == '“': cur = True
            elif part == '”': cur = False; k += 1
            elif part.strip(): segs.append({"sp": who[min(k, len(who) - 1)] if cur else out, "text": part.strip()}); n += len(part.split())
        b = {"id": f"bjer{ch}_{v:02d}", "ref": {"book": J, "ch": ch, "v": [v, v]}, "segs": segs}
        if pause and v == (y or x): b['pause'] = pause
        author._beats.append(b)
V(1, 1, 2, 'N'); V(1, 4, 14, q={6: 'JR', 11: ['G', 'JR'], 13: ['G', 'JR', 'JR']}); V(1, 17, 19, inq=True, pause=2.0)
V(2, 11, 13, inq=True, pause=1.8)
V(4, 23, 26, pause=1.8)
V(7, 1, 1, 'N'); V(7, 2, 2); V(7, 3, 11, 'JR', {v: 'JR' for v in range(3, 12)}, inq=True, pause=1.8)
V(8, 18, 22, q={19: ['PE', 'G'], 20: 'PE'}); V(9, 1, pause=1.8)
V(13, 1, 10, pause=1.8)
V(15, 16, 20, pause=1.8)
V(17, 5, 10, pause=1.8)
V(18, 1, 1, 'N'); V(18, 2, 6); V(18, 11, 12, inq=True); V(18, 18, 20, q={18: 'PE'})
print(len(author._beats), 'beats', n, 'words')
CH_ = {'A': 1, 'B': 2, 'C': 4, 'D': 7, 'E': 8, 'F': 9, 'G': 13, 'H': 15, 'I': 17, 'K': 18}
def P(i, prompt, tag='T'): ORDER.setdefault(f"bjer{CH_[i[0]]}_{int(i[1:3]):02d}", []).append(i); S(i, prompt, '', tag)
def SHEET(key, ref, extra, refs=()): REF(ref, "Character reference sheet of {" + key + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. His hands are empty, his lips are closed. " + extra + " No halo. {SHEETBG}.", refs)
SHEET('JEREMIAH', 'REF-JEREMIAH', 'A grave, sorrowful, honest face.')
SHEET('JEREMIAH_Y', 'REF-JEREMIAH-YOUNG', 'Seventeen years earlier than on the attached sheet: the same person, a beardless, shy youth of eighteen with full, thick hair and smooth skin.', ['JEREMIAH'])

# ===== A: the call
P('A01a', "Early morning over {ANATH}; far off behind the hills lies a pale, walled city. {NOPEOPLE}. Very wide view.")
P('A01b', "Before a small stone house an old priest in white linen and {JEREMIAH_Y}, sit together over an old leather scroll, and the youth listens with a lowered head. {TWO}. {NOWRITE}. {NOHALO}. Medium view.", 'I')
P('A02a', "In a hall of pale stone sits King Josiah, a grown, slender, still beardless young man of twenty-one, as tall as the men around him, in a sky-blue robe with a plain gold band round his short dark hair, on a plain cedar chair; bearded counsellors stand on both sides. {NOWRITE}. {NOHALO}. Medium-wide view.")
P('A04a', "{JEREMIAH_Y}, stands alone at dusk on a bare hill above the village and suddenly turns his face to a quiet, golden light that comes from everywhere. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('A05a', "Painted in deep, warm red-gold darkness: a tiny, unborn child sleeps curled up in soft, glowing light as in a shelter. No other person, no blood, only light and darkness. Tender and still.")
P('A05b', "Seen from very high above, as an eagle sees it: many lands, rivers, seas and walled cities to a far, curved horizon in the first light. {NOPEOPLE}. {NOWRITE}. Very wide view.")
P('A06a', "Close view of {JEREMIAH_Y}, frightened, both open hands lifted in front of him to ward it off. {ONE}. {NOHALO}. Dark evening sky behind him.")
P('A07a', "{JEREMIAH_Y}, very small, stands on a long, straight road, and at its end rises a huge, dark city wall. {ONE}. {NOHALO}. Seen from behind, very wide view.")
P('A08a', "{JEREMIAH_Y}, has sunk to his knees in the grass, and the soft, golden light lies round him like a shelter against the dark hills. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('A09a', "Very close view of the face of {JEREMIAH_Y}, eyes shut, his lips a little parted, a soft, warm glow of formless light resting on his mouth. {ONE}. No hand, no finger, no figure. {NOHALO}.")
P('A10a', "One wide landscape: on the left a proud stone tower breaks down in dust, on the right a farmer plants a young tree in fresh earth beside a new house wall. {ONE}. {NOGORE}. Wide view.")
P('A11a', "Close view: one bare branch of an almond tree full of white and pale-pink blossoms against a cold, grey winter sky. {NOPEOPLE}.")
P('A11b', "{JEREMIAH_Y}, holds a blossoming almond branch in his hand and looks at it in wonder. {ONE}. {NOHALO}. {HILLBG}. Medium view.")
P('A12a', "Night over {JERUSW}; one single, watchful, clear light stands in the dark sky above it. {FORMLESS}. {NOPEOPLE}. Very wide view.", 'I')
P('A13a', "A huge, black, round cooking pot over a fierce fire on a hilltop tips toward us, and boiling, steaming broth begins to run over its rim. {NOPEOPLE}. Medium view.")
P('A14a', "Over the northern mountains comes a dark flood of cloud, and under it, tiny and without number, {BABS}. {NOGORE}. {NOWRITE}. Very wide view.")
P('A17a', "{JEREMIAH_Y}, has stood up, ties his rope belt tight round his tunic and looks ahead, pale but resolved. {ONE}. {NOHALO}. {HILLBG}. Medium view.")
P('A18a', "{JEREMIAH_Y}, stands upright before a mighty wall of dull bronze plates that rises behind him over the whole width of the picture. {ONE}. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('A18b', "Close view of a hard, closed row of men, a king with a gold band, two officials in rich robes and a priest in white linen, who stare at us coldly. {FOUR}. {GRAVE}.")
P('A19a', "In the light of early morning {JEREMIAH_Y}, walks alone down the stony road toward {JERUSW}. {ONE}. Seen from behind, very wide view.")
# ===== B: 2:11-13 living water
P('B11a', "In a rich house a Judean family bows down before {GIDOL}, and behind them, forgotten, the open door is full of golden morning light. {NOWRITE}. {NOHALO}. Medium-wide view.")
P('B12a', "{EMPTY}. A vast sky over a dark land recoils in torn, stormy clouds of violet and grey. Very wide view.")
P('B13a', "Close view: a clear, strong spring bubbles up between mossy stones, full of light, and runs away unused. {NOPEOPLE}.")
P('B13b', "Two tired men with pickaxes stand in the burning sun beside a pit they have cut in the rock, and look down into it: it is cracked and quite dry, with only a dark damp stain at the bottom. {TWO}. {NOHALO}. Medium-wide view.")
# ===== C: 4:23-26 the undone world
P('C23a', "Only darkness: a formless, empty land of black rock and grey water under a sky without sun, moon or stars. {NOPEOPLE}. Very wide view.")
P('C24a', "{EMPTY}. A whole mountain range sways and breaks, rocks roll into the valleys, brown dust rises. Very wide view.")
P('C25a', "Dusk over a dead village: open doors, an overturned jar in the lane, and far off a last, thin flock of birds flies away over the horizon. {NOPEOPLE}. {NOGORE}. {VILL}. Wide view.")
P('C26a', "{EMPTY}. Withered vineyards and fields turned to desert sand, behind them the broken walls of a city in a red, dusty light. Very wide view.")
P('C26b', "Close view of {JEREMIAH}, who has seen it: his eyes wide, his hand on his chest. {ONE}. {NOHALO}. Dark background.", 'I')
# ===== D: 7 the temple gate
P('D01a', "{JEREMIAH}, on his way in the first grey light through an empty, stepped lane of Jerusalem has stopped and listens. {ONE}. {NOHALO}. {NOWRITE}. No arches. Medium-wide view.", 'I')
P('D02a', "A great stream of {JUDEANS}, in festive clothes with lambs and baskets climbs a broad flight of steps toward {TGATE}; in the middle of the gateway, alone and small, stands {JEREMIAH}, and does not move aside. {NOHALO}. Wide view.")
P('D03a', "In {TGATE}, stands {JEREMIAH}, and calls out with one lifted hand; {JUDEANS}, stop on the steps before him, seen from behind. {NOHALO}. Medium view.")
P('D04a', "Close view of three men and a woman in festive clothes singing with closed eyes, self-satisfied, their hands lifted. {FOUR}. {NOHALO}. Behind them {TWALL}.")
P('D05a', "Close view of {JEREMIAH}, pleading and urgent, his open hand stretched toward us. {ONE}. {NOHALO}. Pale stone wall behind him.")
P('D06a', "In the shadow beside the steps sit a ragged foreigner with a bundle, a widow in black and a thin boy; festive people walk past above them without a look. {NOHALO}. {GRAVE}. Medium view.")
P('D07a', "{EMPTY}. Terraced hills of Judah with vineyards, fig trees and small villages in peaceful evening light. Very wide view.")
P('D08a', "Close view of a stout, richly dressed merchant with an oiled beard, who smiles and shakes his head. {ONE}. {PLAIN}.")
P('D09a', "By night a hand with a ring lays grains of incense into a small fire bowl before a bronze bull; beside it lie stolen silver cups. Exactly one hand. {NOWRITE}. Close view.")
P('D10a', "The same stout merchant with the oiled beard stands next day among the worshippers before {TWALL}, his ringed hands piously lifted, his eyes on the woman beside him. {NOHALO}. Medium view.")
P('D11a', "In a dark rock cave robbers in ragged clothes sit laughing round a fire and divide jewels and silver; one of them wears a costly, stolen festive robe. {NOGORE}. {NOWRITE}. Medium-wide view.")
P('D11b', "{PRIESTS}, exactly three of them, push through the crowd on the steps with furious faces and point at {JEREMIAH}, who stands still in the gateway. {NOHALO}. {NOGORE}. Medium-wide view.", 'I')
# ===== E/F: 8:18-9:1 tears
P('E18a', "{JEREMIAH}, sits on the ground in a dark room with his back against the wall, one hand pressed on his heart, his eyes closed. {ONE}. {NOHALO}. {PLAIN}. Medium view.")
P('E19a', "In a far, flat foreign land by a broad brown river a small group of ragged Judean captives sits on the bank and looks toward the west. {GRAVE}. {NOHALO}. {NOGORE}. Wide view.")
P('E19b', "Close view: a carved wooden idol covered with beaten silver, with blank, blind eyes, in smoky light. {NOPEOPLE}. {NOWRITE}.")
P('E20a', "Late autumn: hungry people with empty baskets stand in a bare, harvested field under a cold, grey sky. {GRAVE}. {NOHALO}. Wide view.")
P('E21a', "Close view of {JEREMIAH}, his forehead laid on his folded hands, his shoulders bent with grief. {ONE}. {NOHALO}. Dark background.")
P('E22a', "Close view: on a rough table lies a small, overturned, empty clay ointment jar beside a dried-up lump of brown resin and an unused linen bandage. {NOPEOPLE}. {NOWRITE}.")
P('F01a', "Night: {JEREMIAH}, stands on a hill above the sleeping city with its few lamps and weeps, his face in both hands. {ONE}. {NOHALO}. {NOGORE}. Medium-wide view.")
# ===== G: 13 the linen cloth
P('G01a', "At a small market stall {JEREMIAH}, buys {CLOTH}, from an old woman weaver, who hands it to him with both hands. {TWO}. {NOHALO}. {NOWRITE}. Medium view.")
P('G02a', "{JEREMIAH}, ties {CLOTH}, round his waist over his grey-brown tunic. {ONE}. {NOHALO}. {PLAIN}. Medium view.")
P('G03a', "{JEREMIAH}, with the white linen band round his waist looks up from his work at a table into quiet, golden light. {ONE}. {FORMLESS}. {NOHALO}. {PLAIN}. Medium view.", 'I')
P('G04a', "{JEREMIAH}, a staff in his hand, the white linen band round his waist, walks down into a wild, rocky river gorge. {ONE}. {NOHALO}. Wide view.")
P('G05a', "Close view: two hands push a folded band of white linen into a dark crevice between wet rocks beside running water. {HANDS}: exactly two hands.")
P('G06a', "{EMPTY}. The same wild river gorge in another season, in cold, grey rain, the water high and brown. Wide view.")
P('G07a', "{JEREMIAH}, kneels between the rocks beside the river, digs in the mud with his hands and pulls out a dirty, dark strip of cloth. {ONE}. {NOHALO}. Medium view.")
P('G07b', "Close view: two hands hold up a rotten, brown, mouldy rag of linen, full of holes, that falls apart. {HANDS}: exactly two hands.")
P('G08a', "Close view of {JEREMIAH}, by the river, listening, with shaken eyes, rain on his face. {ONE}. {NOHALO}.", 'I')
P('G09a', "Proud Judean noblemen in splendid robes stride down a stairway before {TWALL}; the hems of their robes are already dark with rot and torn. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('G10a', "People of Jerusalem stop their ears with their hands and turn away on a street; behind them on a hill burn small fires before idols. {NOWRITE}. {NOHALO}. Medium-wide view.")
P('G10b', "{EMPTY}. A soiled, rotten strip of linen hangs torn on a thorn bush in the wind before a wide, grey land. {NOPEOPLE}. Medium view.", 'I')
# ===== H: 15 the lonely prophet
P('H16a', "{JEREMIAH}, sits by a small clay lamp over an open old leather scroll, seen from its blank back, and a rare, deep joy lies on his face. {ONE}. {NOWRITE}. {NOHALO}. {PLAIN}. Medium view.")
P('H17a', "Night in a lane: from an open door fall warm light, laughter and the shadows of dancers, and {JEREMIAH}, walks past alone on the other, dark side. {ONE}. {NOWRITE}. Medium-wide view.")
P('H18a', "A thirsty traveller has sunk to his knees in a yellow desert and stretches out his hand to a shining lake far off on the horizon that is only shimmering air. {ONE}. {NOHALO}. Wide view.")
P('H19a', "{JEREMIAH}, has lifted his head in the dark room, and the first light of morning falls through the door on his face. {ONE}. {FORMLESS}. {NOHALO}. {PLAIN}. Medium view.")
P('H19b', "{JEREMIAH}, steps out of a low, dark doorway into the bright morning lane, upright, and people who sat along the walls lift their heads and look at him. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('H20a', "In a storm of dust and flying sand one plain, high wall of dull bronze stands unshaken on a hill. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('H20b', "Close view: a prisoner's two bound wrists, and the rope that held them falls open in clear light. {HANDS}: exactly two hands. {NOGORE}.")
# ===== I: 17 the two trees
P('I05a', "A rich old man in a fine robe leans with his whole weight on the shoulder of a huge, strong servant in a plain, long-sleeved brown wool tunic, and the servant looks away and steps aside. No armour, no weapons. {TWO}. {NOGORE}. {HILLBG}. Medium view.")
P('I06a', "{EMPTY}. One single dry, grey shrub in a white salt desert under a merciless sun. Wide view.")
P('I07a', "{HEBREWS}: exactly one of them, an old farmer, stands in his field at sunrise and lifts his open hands with a peaceful face. {ONE}. {NOHALO}. Medium-wide view.")
P('I08a', "{EMPTY}. One great, green tree full of fruit on the bank of a clear river, its strong roots reaching into the water; the land all round is burnt yellow. Wide view.")
P('I08b', "Close view: big, ripe, golden-brown figs among fresh green leaves above glittering water; behind them, out of focus, a burnt, yellow land. {NOPEOPLE}.")
P('I09a', "Close view of a handsome, smiling man of about forty in a fine robe; behind his back he hides a bronze knife. {ONE}. {NOGORE}. {PLAIN}.")
P('I10a', "A lone man stands in a dark hall, and one clear, quiet ray of light falls from above exactly on his chest; he lays his hand on his heart. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
# ===== K: 18 the potter
P('K01a', "{JEREMIAH}, walks down a steep, stepped lane past stacks of plain clay jars toward {PSHOP}. {ONE}. {NOHALO}. {NOWRITE}. Medium-wide view.")
P('K03a', "In {PSHOP}, {POTTER}, sits at a stone potter's wheel and shapes a tall jar; {JEREMIAH}, stands in the doorway and watches. {TWO}. {NOHALO}. Medium view.")
P('K04a', "Close view: a wet clay jar on the turning wheel buckles and sinks to one side between two old, clay-covered hands. {HANDS}: exactly two hands.")
P('K04b', "Close view: the same two old hands press the clay together into a lump and draw up out of it a new, beautiful, wide bowl. {HANDS}: exactly two hands. Warm light.")
P('K05a', "Close view of {JEREMIAH}, in the doorway of the workshop, who suddenly understands. {ONE}. {NOHALO}. Shelves with plain jars behind him, out of focus.")
P('K06a', "Very close view: one lump of soft, brown clay lies in two big, open, clay-covered hands. {HANDS}: exactly two hands. Warm light, dark background.")
P('K11a', "On a square of Jerusalem {JEREMIAH}, holds up a plain clay jar before {JUDEANS}, and speaks imploringly. {NOHALO}. {NOWRITE}. No arches. Medium-wide view.", 'I')
P('K11b', "{EMPTY}. Black storm clouds gather over {JERUSW}, but in the west there is still a wide, open strip of golden light. {FORMLESS}. Very wide view.")
P('K12a', "Close view of three men of Jerusalem who shrug their shoulders and turn away, one with a scornful wave of his hand. {THREE}. {TWALL} behind them.")
P('K18a', "Night: a priest in white linen, a scribe and a richly dressed old man bend their heads together over one small clay lamp and whisper. {THREE}. {NOWRITE}. {PLAIN}. Medium view.")
P('K18b', "On a busy market three finely dressed men talk behind raised hands and look with narrowed eyes at {JEREMIAH}, who walks past alone. {FOUR}. {NOWRITE}. {VILL}. Medium view.")
P('K19a', "{JEREMIAH}, stands alone on a dark flat roof and cries to the night sky with open hands. {ONE}. {NOHALO}. Medium-wide view.")
P('K20a', "Low view from inside a deep, dark pit up toward its round, bright opening: on the rim stand three black figures and look down. {THREE}. {NOGORE}.")
P('K20b', "Painted as a memory in soft golden light: {JEREMIAH}, kneels with his forehead on the ground and his arms spread before {TWALL}, praying for the people. {ONE}. {NOHALO}. Wide view.")

NOTES = [
 "PAINTINGS unit. Text: Jeremiah 1-18, selected, every verse whole, cut from the BSB by program: 1:1-2, 4-14, 17-19; 2:11-13; 4:23-26; 7:1-11; 8:18-22; 9:1; 13:1-10; 15:16-20; 17:5-10; 18:1-6, 11-12, 18-20. All else in these chapters is left out.",
 "Speakers: N narrator (1:1-2, 7:1, 18:1), JR Jeremiah, who tells his own story in the first person and also speaks the temple sermon aloud (7:3-11), G the LORD, PE the people (8:19-20) and the plotters (18:18).",
 "1:5: the unborn child is a small sleeping shape in light, without anatomy. 1:9: the LORD's hand is not pictured; only a glow on the lips. Jeremiah's age at his call is not given ('only a child'): about eighteen (I).",
 "13:4-7: whether Perath is the Euphrates or a place near Anathoth is not decided; the river has no landmark. The loincloth is painted as a linen band worn over the tunic, for modesty (I).",
 "4:23-26 is a vision of the land undone and is painted without people. 18:20 'they have dug a pit for me' is pictured as his image; the cistern of Jeremiah 38 is told later.",
 "New sheets: REF-JEREMIAH (about thirty-five, Jeremiah 7-20) and REF-JEREMIAH-YOUNG (chapter 1). An older stage for Jeremiah 26-52 should be derived from REF-JEREMIAH.",
 "Still ids: A 1, B 2, C 4, D 7, E 8, F 9, G 13, H 15, I 17, K 18, then verse and letter.",
]
STYLE = a['style'].replace("The land of Canaan in the time of the judges, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time,", "The land of Judah in the days of King Josiah and his sons, about two thousand six hundred years ago: where people are described they are Judeans of that time,")
assert 'Josiah' in STYLE
finish(ID, "Like Clay in the Potter's Hand", "Jeremiah 1-18, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Jeremiah.", "The imagery is artistic interpretation."], STYLE, takes=2)
bt = {b['id']: sum(len(s['text'].split()) for s in b['segs']) for b in author._beats}; assert not set(ORDER) - set(bt), set(ORDER) - set(bt); print('no picture:', set(bt) - set(ORDER))
print('thin:', [(q, w, len(ORDER.get(q, []))) for q, w in bt.items() if w / max(1, len(ORDER.get(q, []))) > 26])
lp = f'episodes/{ID}/layout.json'; lay = json.load(open(lp)) if os.path.exists(lp) else {}
lay.update({"letters": {}, "beat_of": {i: q for q, o in ORDER.items() for i in o}}); lay.setdefault("cues", {"tension": ["C23a", "C26a"], "swell": ["K03a", "K06a"], "strike": None, "resolve": "K20b"})
json.dump(lay, open(lp, 'w'), indent=1)
