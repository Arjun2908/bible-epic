#!/usr/bin/env python3
"""Builds episodes/s06e05a/episode.json (2 Kings 21-22 with 2 Chronicles 33-34, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e05a'; a = L('s06e03a')
def ch(name, ref, voice, desc): return {"name": name, "ref": f"refs/REF-{ref}.jpg", "voice": voice, "desc": desc}
C = {'TEMPLE_P': a['characters']['TEMPLE_P'],
 "MANASSEH_K": ch("Manasseh king of Judah", "MANASSEH-KING", "", "Manasseh, the king of Judah, a heavy, thick-necked man of about forty with olive-brown skin, a wide, fleshy face with a low forehead, small, hard, dark eyes, a flat, broad nose and thick lips, oiled black hair combed straight back and a short, wide, black beard with a shaven upper lip, wearing an ankle-length long-sleeved robe of dark crimson wool with a black fringed border, a wide black leather belt with bronze studs, several gold rings and a heavy gold circlet with square points"),
 "JOSIAH_BOY": ch("Josiah at eight", "JOSIAH-BOY", "", "Josiah at eight years old, a slender Judean boy with light olive-brown skin, a narrow, earnest face with a pointed chin, big, honest, light-brown eyes, freckles on his nose and smooth, chin-length reddish-brown hair, wearing an ankle-length long-sleeved tunic of sky-blue wool with a red woven belt, small leather sandals and a plain, narrow gold circlet that is a little too wide for him"),
 "JOSIAH": ch("Josiah king of Judah", "JOSIAH", "am_puck", "Josiah, the king of Judah, a slim, quick man of twenty-six with light olive-brown skin, a narrow, earnest, beardless face with a pointed chin, only a shadow of stubble, big, honest, light-brown eyes, freckles on his nose and smooth reddish-brown hair cut straight at the jaw, wearing an ankle-length long-sleeved robe of sky-blue wool with a red woven belt and a red border, leather sandals and a plain, narrow gold circlet"),
 "HILKIAH": ch("Hilkiah the high priest", "HILKIAH", "bm_lewis", "Hilkiah the high priest, a stout, broad man of about sixty with ruddy olive skin, a round, kindly face with a bulbous nose, crinkled eyes and a full, round, snow-white beard, wearing an ankle-length, long-sleeved tunic of white linen, over it a plain sleeveless robe of blue cloth to the knees with a woven waistband, and on his head a wound turban of white linen with one narrow plate of plain gold tied across its front; barefoot"),
 "SHAPHAN": ch("Shaphan the scribe", "SHAPHAN", "am_eric", "Shaphan the scribe, a thin, neat, stooping man of about fifty with pale olive skin, a long face with a thin nose, high arched eyebrows and tired, clever eyes, a bald head and a short, pointed grey beard, wearing an ankle-length robe of grey-green wool with a dark-brown shoulder cloth, a leather belt with a small wooden pen case hanging from it, and sandals"),
 "HULDAH": ch("Huldah the prophetess", "HULDAH", "bf_emma -2", "Huldah the prophetess, a tall, bony, upright Judean woman of about sixty-five with dark olive-brown, deeply lined skin, a strong, stern face with a high-bridged nose, a wide mouth and calm, very dark eyes, white hair in one thick braid under a plain deep-indigo head shawl, wearing an ankle-length, long-sleeved, high-necked dress of undyed brown wool with an indigo belt; no jewellery")}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'GRAVE', 'GOLDHALL', 'COURT', 'NOBLOOD', 'EMPTY', 'JERU', 'THRONEJ', 'HALLBG', 'PRIESTS', 'JUD', 'HILLBG', 'ASSY', 'IDOLS', 'JSOLD']}
B.update({"POLE": "a tall, thick wooden pole, roughly carved like a slim tree with short cut-off branches, taller than two men; no face, no human figure on it",
 "SMALLALT": "small, square altars of rough grey stone, each with a smoking fire on top",
 "HIGHP": "a hilltop shrine: a low platform of rough stones with a smoking altar, standing stones and one huge green oak",
 "SCROLL": "one thick, old, dark-brown leather scroll, rolled round two plain wooden rods, dusty and cracked at its edges",
 "WORKM": "carpenters, builders and masons in short wool tunics",
 "FIVE": "HILK, SHAPH and three other grave, bearded officials of Judah in long robes of brown, dark red and ochre"})
B['FIVE'] = "three grave, bearded officials of Judah in long robes of brown, dark red and ochre"
VO = {"G": "bm_george -2", "JS": C['JOSIAH']['voice'], "HI": C['HILKIAH']['voice'], "SH": C['SHAPHAN']['voice'], "HU": C['HULDAH']['voice']}
def run(book, c, vs, sp={}):
    for v in vs: beats([(book, c, v, v)], {(book, c, v): sp[v]} if v in sp else {})
def span(book, c, x, y, sp): beats([(book, c, x, y)], {(book, c, v): sp for v in range(x, y + 1)})
run('2KI', 21, [1, 2, 3, 4], {4: 'G'}); run('2KI', 21, [9]); span('2KI', 21, 10, 13, 'G'); run('2KI', 21, [16])
run('2CH', 33, [11, 12, 13, 15, 16]); run('2KI', 21, [19, 20, 23, 24]); run('2KI', 22, [1, 2]); run('2CH', 34, [3, 4])
span('2KI', 22, 3, 4, 'JS'); run('2KI', 22, [8, 10, 11], {8: 'HI', 10: 'SH'}); span('2KI', 22, 12, 13, 'JS'); run('2KI', 22, [14]); span('2KI', 22, 15, 20, 'HU')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
for k in ['MANASSEH_K', 'JOSIAH_BOY', 'HILKIAH', 'SHAPHAN', 'HULDAH']:
    REF(C[k]['ref'][5:-4], "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}.")
REF('REF-JOSIAH', "Character reference sheet of {JOSIAH}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}.")
# ===== A: 2 Kings 21, Manasseh
P('A01a', "In {THRONEJ}: a stocky boy of twelve with oiled black hair, in a dark crimson robe and a heavy gold circlet that is too big for him, sits on the seat with his feet not quite on the ground and looks at us coldly. {ONE}. {NOHALO}. Medium-wide view.")
P('A02a', "Close view of {MANASSEH_K}, his face half lit by the flames of an altar fire below him, unmoved. {ONE}. Behind him only dark night. {NOHALO}.")
P('A03a', "{HIGHP}, being rebuilt: workmen in short tunics lift standing stones upright with ropes; {MANASSEH_K}, stands beside them and points. {NOHALO}. Wide view.")
P('A03b', "At night on a palace roof in Jerusalem {MANASSEH_K}, and several men in dark robes bow with their foreheads to the floor under an immense sky full of stars. {NOHALO}. Wide view from behind and above.")
P('A04a', "In {COURT}, before {TEMPLE_P}, stand six {SMALLALT}, their dark smoke drifts across the front of the temple; a few men in dark robes throw incense on the fires. {NOHALO}. Wide view.")
P('A04b', "Morning light falls on {TEMPLE_P}, quiet and clean, the court before it empty. {FORMLESS}. {NOPEOPLE}. Wide view.")
P('A09a', "{MANASSEH_K}, walks at the head of a singing crowd of {JUD}, with drums and branches up a hill toward {HIGHP}; {IDOLS}, are carried on men's shoulders. {NOHALO}. Wide view.")
P('A10a', "Three prophets, bearded men of different ages in rough mantles of brown, grey and sand colour, stand side by side in a street of Jerusalem and call out with lifted hands; people turn their backs. {NOHALO}. Medium-wide view.")
P('A11a', "Close view of an old prophet with a wild grey beard and a rough brown mantle, speaking with pain in his eyes. {ONE}. Behind him only a rough stone wall, out of focus. {NOHALO}.")
P('A12a', "{JERU}, under a black, towering storm cloud that rises behind it like a wall; the last light lies on the roofs. {NOPEOPLE}. Very wide view.")
P('A13a', "Close view: a builder's plumb line, a cord with a lead weight, hangs straight down before a cracked, leaning wall of pale stone. {NOPEOPLE}. {NOWRITE}.")
P('A13b', "Close view: a woman's two hands wipe an empty, wide clay bowl with a cloth and turn it upside down on a stone table. {HANDS}: exactly two hands.")
P('A16a', "Night in a narrow street of Jerusalem: soldiers with torches drag a bearded man in a rough mantle out of the door of his house; his wife stands in the doorway with her hands before her mouth. {NOBLOOD}. {NOHALO}. Medium-wide view.")
P('A16b', "Grey morning: a row of closed doors in an empty stone street, before one of them lies a single sandal and an overturned lamp. {EMPTY}. Wide view.", 'I')
# ===== B: 2 Chronicles 33, Manasseh in chains
P('B11a', "A long line of {ASSY}, marches up a valley toward {JERU}, dust, spears in the sun. Very wide view.")
P('B11b', "{ASSY}, about six, lead a heavy man of about forty-five with dishevelled black hair, a wide black beard and a torn crimson robe, without a crown, by a rope along a desert road; his wrists and ankles are in thick bronze shackles, his head is bowed. {NOBLOOD}. {NOHALO}. Medium-wide view.")
P('B12a', "In a dark dungeon with walls of tawny mud brick a heavy man of about forty-five with dishevelled, greying black hair, a wide beard and a torn crimson robe kneels with his shackled hands lifted, tears on his face, one thin beam of light on him. {ONE}. {NOBLOOD}. {NOHALO}. Medium view.")
P('B12b', "Close view: two thick wrists in heavy bronze shackles, the hands folded in prayer on a floor of beaten earth, a beam of light on them. {HANDS}: exactly two hands. {NOBLOOD}.")
P('B13a', "A small, bent man in a plain grey cloak, seen from behind, stands on a hill at sunrise with a staff and sees {JERU}, before him in golden light. {ONE}. Very wide view.")
P('B13b', "Close view of an ageing, heavy man with a wide, grey-streaked black beard and cropped greying hair, in a plain grey cloak, his small dark eyes wet and humble, lifted to the light. {ONE}. {SKYB}. {NOHALO}.")
P('B15a', "Men of Judah in short tunics carry {IDOLS}, and broken altar stones out through a plain square city gate and throw them down a rubbish slope; the ageing king in a plain dark-red robe and a narrow gold band stands by and watches. {NOHALO}. Medium-wide view.")
P('B16a', "Before {TEMPLE_P}, priests in white linen lay new stones and light a clean fire on one great square altar of the court; an ageing king in a plain dark-red robe kneels before it. {NOHALO}. {NOBLOOD}. Wide view.")
# ===== C: 2 Kings 21, Amon; 22, Josiah the boy
P('C19a', "In {THRONEJ}: a young, stout king of twenty-two with a round, puffy, bored face, a double chin, only a thin moustache and no beard, and very short, oiled black hair, in a yellow-ochre robe and a gold circlet, lies back on the seat with a plain clay cup in his hand. {ONE}. {NOHALO}. Medium-wide view.")
P('C20a', "The same young king with oiled black hair in a yellow-ochre robe, seen from behind, kneels at night before a stone shelf with {IDOLS}, small lamps burning before them. {ONE}. {NOHALO}. Medium view.")
P('C23a', "Night in a palace corridor of pale stone: four servants in plain tunics with grim faces stand pressed against the wall beside a half-open door from which lamplight falls, short knives in their hands. {FOUR}. {NOBLOOD}. {NOHALO}. Medium view.")
P('C24a', "A great crowd of {JUD}, fills a wide court before a plain wall of smooth, pale golden stone, their hands lifted in joy; on a broad stone step an old man with a white beard holds up on his arm a boy of eight with chin-length reddish-brown hair in an ankle-length sky-blue tunic, so that all can see him. No columns, no porch, no arches. {NOHALO}. Wide view.")
P('D01a', "In {THRONEJ}: {JOSIAH_BOY}, sits very small on the big seat, his hands on his knees, serious and a little afraid. {ONE}. {NOHALO}. Medium-wide view.")
P('D01b', "Close view of {JOSIAH_BOY}, looking up with big, honest eyes. {ONE}. {HALLBG}. {NOHALO}.")
P('D02a', "{JOSIAH_BOY}, walks along a straight, sunlit path between two low walls, holding the hand of his mother, a woman of about thirty in a grey-blue dress and a cream head scarf; far ahead stands the temple hill. {TWO}. {NOHALO}. Medium-wide view.", 'I')
# ===== E: 2 Chronicles 34, the cleansing
P('E03a', "At night a boy of sixteen with chin-length reddish-brown hair, in a sky-blue robe, kneels by an open window of a stone room, his face lifted to the stars, in prayer. {ONE}. {NOHALO}. Medium view.")
P('E03b', "A young king of twenty with jaw-length reddish-brown hair and no beard, in a sky-blue robe and a narrow gold circlet, rides on a grey horse at the head of {JSOLD}, and workmen with hammers up toward {HIGHP}. No stirrups. {NOHALO}. Wide view.")
P('E04a', "{JSOLD}, and workmen pull down {POLE}, with ropes on a hilltop; it is falling, dust rises. {NOBLOOD}. Medium-wide view.")
P('E04b', "Close view: a heavy hammer strikes a grey stone altar, splinters fly, cracks run through it. A man's two strong hands hold the handle. {HANDS}: exactly two hands.")
P('E04c', "A strong wind carries grey dust out of the open hands of several men over a hillside at sunset; behind them lies a heap of broken stones. {NOHALO}. Wide view.")
# ===== F: 2 Kings 22, the book
P('F03a', "In {THRONEJ}: {JOSIAH}, stands beside his seat and gives an order with an open hand to {SHAPHAN}, who bows slightly. {TWO}. {NOHALO}. Medium-wide view.")
P('F04a', "Two doorkeepers in plain tunics empty a wooden chest full of small, rough lumps of silver onto a stone table; {HILKIAH}, counts them. {THREE}. {NOHALO}. {NOWRITE}. {HALLBG}. Medium view.")
P('F04b', "In {COURT}, {WORKM}, saw cedar beams and dress stones beside the damaged side wall of {TEMPLE_P}; a wooden scaffold leans against it. Wide view.")
P('F08a', "In a dark, dusty storeroom with stone walls {HILKIAH}, kneels before an old, open wooden chest and lifts out {SCROLL}, light from a small oil lamp on his astonished face. {ONE}. {NOHALO}. {NOWRITE}. Medium view.")
P('F08b', "Close view: two old hands blow and wipe grey dust from {SCROLL}. {HANDS}: exactly two hands. {NOWRITE}.")
P('F08c', "{HILKIAH}, holds {SCROLL}, out in both hands to {SHAPHAN}, whose eyes grow wide. {TWO}. {NOHALO}. {NOWRITE}. {HALLBG}. Medium view.")
P('F10a', "In {THRONEJ}: {SHAPHAN}, stands on the left and reads aloud from the open old leather scroll; {JOSIAH}, sits on the seat on the right, leaning forward, listening. {TWO}. {NOHALO}. The writing is not visible to us. Medium-wide view.")
P('F10b', "Close view of {JOSIAH}, listening, his lips parted, dread growing in his big light-brown eyes. {ONE}. {HALLBG}. {NOHALO}.")
P('F11a', "{JOSIAH}, has sprung up from his seat and tears his sky-blue robe open at the neck with both fists, over a white undertunic, his face full of grief. {ONE}. {NOBLOOD}. {NOHALO}. {HALLBG}. Medium view.")
P('F12a', "{JOSIAH}, in a torn sky-blue robe, stands before {HILKIAH}, {SHAPHAN}, and {FIVE}, and speaks to them urgently. Exactly six people. {NOHALO}. {HALLBG}. Medium-wide view.")
P('F13a', "Close view of {JOSIAH}, with tears on his cheeks, speaking, the neck of his sky-blue robe torn. {ONE}. {HALLBG}. {NOHALO}.")
P('F13b', "{JOSIAH}, seen from behind and from the side, in a torn robe, kneels alone on the floor of an empty hall with bowed head, the open old leather scroll on the floor beside him. {ONE}. {NOHALO}. {NOWRITE}. Late light. Wide view.", 'I')
# ===== G: Huldah
P('G14a', "{HILKIAH}, {SHAPHAN}, and {FIVE}, walk quickly down a narrow, stepped street of Jerusalem between flat-roofed stone houses. Exactly five people. {NOHALO}. No arches. Medium-wide view.")
P('G14b', "Before the door of a small stone house {HULDAH}, sits on a low bench with a heap of folded robes and a needle in her hand and looks up at the visitors, who stand before her, seen from behind. {NOHALO}. Medium view.", 'I')
P('G15a', "{HULDAH}, has risen and stands very upright in her doorway, one hand lifted, and speaks; {HILKIAH}, and {SHAPHAN}, stand before her with bowed heads. {THREE}. {NOHALO}. Medium view.")
P('G16a', "Close view of {HULDAH}, speaking, grave and without fear, her dark eyes looking far away. {ONE}. Behind her only a rough stone wall, out of focus. {NOHALO}.")
P('G16b', "A vision: {JERU}, burns at night, flames above the walls and roofs, thick black smoke under a red sky. {NOPEOPLE}. Very wide view.")
P('G17a', "On many hilltops round Jerusalem, one behind another, thin smoke rises at dusk from {SMALLALT}, under dark trees. {NOPEOPLE}. Very wide view.")
P('G18a', "Close view of {SHAPHAN}, listening with lowered eyes, his lips pressed together. {ONE}. Behind him only a rough stone wall, out of focus. {NOHALO}.")
P('G19a', "{JOSIAH}, in a torn sky-blue robe, sits on the lowest step before his empty seat, his face wet with tears turned up toward a soft light that falls through a high window. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('G19b', "Close view: two tears have fallen on an open, blank, old sheet of dark-brown leather, beside the hand of a young man on its edge. {HANDS}: exactly one hand. {NOWRITE}.", 'I')
P('G20a', "A quiet garden with rock tombs, cypresses and white flowers in soft evening light, a closed, square stone door in the pale rock. {EMPTY}. No crosses. Wide view.")
P('G20b', "{HILKIAH}, {SHAPHAN}, and {FIVE}, come through a high door into {THRONEJ}, where {JOSIAH}, rises from his seat and waits for their answer. Exactly six people. {NOHALO}. Medium-wide view.")
P('G20c', "{JOSIAH}, seen from behind, stands at evening on the palace roof with the closed old leather scroll in his arms and looks out over {JERU}, in the last golden light. {ONE}. {NOHALO}. Wide view.", 'D')
B['SKYB'] = "Behind him there is only a wide, soft morning sky, out of focus"
notes = ["Text: 2 Kings 21:1-4, 9-13, 16; 2 Chronicles 33:11-13, 15-16; 2 Kings 21:19-20, 23-24; 22:1-2; 2 Chronicles 34:3-4; 2 Kings 22:3-4, 8, 10-20; one beat per verse, every verse whole, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 2 Kings 21:5-8 (altars to the stars in both courts, the sacrifice of his son, the Asherah pole in the temple), 21:14-15, the closing formulas, 2 Chronicles 33:14 and 17-25, 34:5-7, 2 Kings 22:5-7 and 9 (the accounts of the repair).",
 "Kings and Chronicles are put side by side: Manasseh's captivity and prayer (2 Chronicles 33:11-16) stand after the word of the prophets in 2 Kings 21; Josiah's cleansing before the eighteenth year (2 Chronicles 34:3-4) stands before the finding of the book. The order of these events in Kings is not discussed.",
 "Speakers: N narrator, G the LORD (21:4 and through the prophets, 21:10-13), JS Josiah, HI Hilkiah, SH Shaphan, HU Huldah.",
 "Still ids: A = 2 Kings 21:1-16, B = 2 Chronicles 33, C = 2 Kings 21:19-24, D = 22:1-2, E = 2 Chronicles 34, F = 2 Kings 22:3-13, G = 22:14-20, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-MANASSEH-KING, REF-JOSIAH-BOY, REF-JOSIAH (twenty-six), REF-HILKIAH, REF-SHAPHAN, REF-HULDAH (faces and ages are I). Amon and the older Manasseh are described in words.",
 "33:11: the hook in the nose is spoken and not shown; bronze shackles are shown. 21:16 and 21:23: no killing is shown. The Asherah pole is painted as a rough pole without a figure (its form is not known). Huldah's work with robes is I, from her husband's office (22:14). No writing is shown on the scroll."]
finish(ID, "The Book in the Temple", "2 Kings 21-22 with 2 Chronicles 33-34 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: from 2 Kings 21 and 22 and 2 Chronicles 33 and 34.", "Verses are selected.", "The imagery is artistic interpretation."], a['style'].replace('two thousand seven hundred and fifty years ago', 'two thousand six hundred and fifty years ago').replace('Israel, Judah and Assyria', 'Judah'), takes=2)
