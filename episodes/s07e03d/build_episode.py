#!/usr/bin/env python3
"""Builds episodes/s07e03d/episode.json (Zechariah 1-8, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e03d'; r = L('s07e03a')
def ch(name, ref, voice, desc): return {"name": name, "ref": f"refs/REF-{ref}.jpg", "voice": voice, "desc": desc}
C = {k: r['characters'][k] for k in ['ZERUB', 'JESHUA']}
C["ZECH"] = ch("Zechariah the prophet", "ZECHARIAH-PROPHET", "am_puck -1", "Zechariah son of Berechiah, a prophet, a young, sturdy, short Judean man of about twenty-eight with dark olive-brown skin, a round, open face with full cheeks, a broad, short nose, wide-set, very dark, wondering eyes and thick black brows, close-cropped, tightly curled black hair and a short, dense, round black beard, wearing a calf-length long-sleeved tunic of rust-red wool, a rope belt, a coarse dark-brown mantle over one shoulder and leather sandals")
C["ANGZ"] = ch("the angel who speaks with Zechariah", "ANGEL-ZECHARIAH", "bm_fable", "a tall messenger in the form of a grown man, with a calm, serious, beardless face, light-brown skin, straight, short, dark-blond hair and clear grey eyes, wearing an ankle-length, long-sleeved robe of plain, gleaming white linen with a pale grey sash, barefoot; no wings, no halo")
B = {k: r['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JUDEANS', 'PRIESTS', 'FOUND', 'RUIN']}
B.update({"TEMPTER": L('s08e02a')['blocks']['TEMPTER'], "FORMLESS": L('s08e02a')['blocks']['FORMLESS'],
 "ALORD": "a tall figure in a long, plain robe of shining white linen, seen only from behind, the head covered with a white cloth so that no face is seen; no wings, no halo",
 "NIGHT": "a deep blue night with small, clear stars",
 "NBG": "Behind there is only deep blue night, out of focus",
 "HOLLOW": "a dark green hollow full of low myrtle trees with small white blossoms",
 "HAZE": "Painted as a promise, in clear, soft, golden morning light",
 "RUBBLE": "Jerusalem in ruins: broken walls of pale golden limestone, heaps of rubble with grass growing on them, a few poor, flat-roofed huts between them; no arches, no domes",
 "NEWJ": "a wide, happy city of low, flat-roofed houses of pale golden limestone on green hills, without any wall round it; no arches, no domes, no towers",
 "LAMPZ": "one tall lampstand of solid, plain gold: on top of its single, straight stem a wide golden bowl, and round the rim of this bowl exactly seven small golden lamps with small flames, three on the left, one in the middle, three on the right",
 "OLIVES": "one old olive tree on its left and one old olive tree on its right",
 "NATIONS": "people of many nations: dark-skinned Nubians in white linen, Greeks in short pale tunics, Persians in long-sleeved robes with felt caps, Arabians in striped mantles"})
VO = {"ZE": C['ZECH']['voice'], "AG": C['ANGZ']['voice'], "MA": "bm_daniel", "RI": "am_eric", "G": "bm_george -2", "NT": "am_michael"}
n = 0
def say(c, v, base='ZE', quotes=(), open_=False):
    global n
    t = author.bsb.verse('ZEC', c, v); segs = []; inq = open_; q = 0; quotes = [quotes] if isinstance(quotes, str) else list(quotes)
    for p in re.split('([“”])', t):
        if p == '“': inq = True
        elif p == '”': inq = False; q += 1
        elif p.strip():
            assert quotes or not inq, (c, v); segs.append({"sp": quotes[min(q, len(quotes) - 1)] if inq else base, "text": p.strip()}); n += len(p.split())
    author._beats.append({"id": f"bzec{c}_{v:02d}", "ref": {"book": 'ZEC', "ch": c, "v": [v, v]}, "segs": segs})
for x in [(1, 1, 'N'), (1, 3, 'N', 'G', 1), (1, 8), (1, 9, 'ZE', ('ZE', 'AG')), (1, 10, 'ZE', 'MA'), (1, 11, 'ZE', 'RI'), (1, 12, 'ZE', 'MA'), (1, 13), (1, 14, 'ZE', 'AG'), (1, 16, 'ZE', 'AG', 1),
          (1, 18), (1, 19, 'ZE', ('ZE', 'AG')), (1, 20), (2, 1), (2, 2, 'ZE', ('ZE', 'NT')), (2, 3), (2, 4, 'ZE', 'AG'), (2, 5, 'ZE', 'AG', 1), (2, 10, 'ZE', 'G'),
          (3, 1), (3, 2, 'ZE', 'G'), (3, 3), (3, 4, 'ZE', 'MA'), (3, 5, 'ZE', 'ZE'),
          (4, 1), (4, 2, 'ZE', ('AG', 'ZE', 'ZE')), (4, 3, 'ZE', 'ZE', 1), (4, 6, 'ZE', 'AG'), (4, 7, 'ZE', 'AG', 1), (4, 8), (4, 9, 'ZE', 'G'), (4, 10, 'ZE', 'G', 1),
          (7, 8, 'N'), (7, 9, 'ZE', 'G'), (7, 10, 'ZE', 'G', 1), (8, 3, 'ZE', 'G'), (8, 4, 'ZE', 'G'), (8, 5, 'ZE', 'G', 1), (8, 7, 'ZE', 'G'), (8, 8, 'ZE', 'G', 1), (8, 12, 'ZE', 'G'), (8, 16, 'ZE', 'G', 1), (8, 22, 'ZE', 'G', 1), (8, 23, 'ZE', ('G',))]: say(*x)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
END = ": full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-ZECHARIAH-PROPHET', "Character reference sheet of {ZECH}" + END); REF('REF-ANGEL-ZECHARIAH', "Character reference sheet of {ANGZ}" + END)
# ===== A: chapter 1
P('A01a', "{RUBBLE}. Grey winter morning. A few {JUDEANS}, small, carry stones. Wide view.")
P('A01b', "{ZECH}, sits alone on a broken wall among ruins at dusk and lifts his head, listening. {ONE}. {NOHALO}. Medium view.")
P('A03a', "{ZECH}, stands on a heap of rubble and calls with open arms to a crowd of {JUDEANS}, who listen with bowed heads. {NOHALO}. Medium-wide view.")
P('A03b', "Close view: an old father of Judah holds his grown, weeping son tightly in both arms. {TWO}. Evening light, a rough stone wall behind. {NOHALO}.", 'I')
P('A08a', "Under {NIGHT}, {ZECH}, stands at an open doorway of a stone hut and looks out into the dark, amazed, soft light on his face. {ONE}. {NOHALO}. Medium view.")
P('A08b', "Night: {HOLLOW}, and in the middle of it one single rider on a red-brown horse, standing still, wrapped in a plain pale mantle, his face in shadow. {ONE}. {NOHALO}. Moonlight. Wide view.")
P('A08c', "Night: behind low, dark myrtle trees stand many quiet horses side by side, red-brown, chestnut and white, with riders in plain dark mantles, moonlight on their manes. {NOHALO}. Wide view.")
P('A09a', "{ZECH}, on the left turns to {ANGZ}, on the right and asks, one hand pointing out into the night. {TWO}. {NBG}. {NOHALO}. Medium view.")
P('A10a', "Close view of a quiet red-brown horse's head beside white myrtle blossoms in moonlight, a rider's hand on its neck. No face of a person is seen. {NBG}.")
P('A11a', "Seen from high above: a few tiny riders on red, chestnut and white horses ride far apart over a wide, sleeping land of hills, rivers and small towns under the moon. Very wide view.")
P('A12a', "{ALORD}, stands among dark myrtle trees and lifts both hands toward the night sky in pleading. {ONE}. Medium-wide view.")
P('A12b', "{RUBBLE}, at night, silent and empty under the moon, an owl on a broken gatepost. {NOPEOPLE}. Wide view.")
P('A13a', "{ANGZ}, listens with lifted face, soft, warm, golden light on him, and a glad peace comes over his face. {ONE}. {NBG}. {FORMLESS}. {NOHALO}. Medium-close view.")
P('A14a', "{ANGZ}, on the right, lays one hand on the shoulder of {ZECH}, on the left, and speaks to him with great earnestness. {TWO}. {NBG}. {NOHALO}. Medium view.")
P('A16a', "{HAZE}: builders lay the first new courses of a great, plain house of squared, pale golden stones on a hill above the ruins; a long, straight measuring cord is stretched between two pegs. Wide view.")
P('A18a', "A vision: against a dark sky stand four gigantic, dark, curved horns of a bull, two on the left and two on the right, huge like towers above a tiny, trembling land. Exactly four horns, no animal, no head. {NOPEOPLE}. Wide view.")
P('A19a', "A wind-driven stream of tiny people, men, women and children with bundles, is scattered in all directions over a bare plain under four dark, towering shadows. {NOBLOOD}. Seen from high above. Very wide view.")
P('A20a', "Four strong craftsmen of Judah in short tunics and leather aprons, bearded, stride side by side toward us, each with a heavy hammer or mallet on his shoulder. {FOUR}. Early light. {NOHALO}. Medium-wide view.")
P('A20b', "A vision: a huge, dark, curved horn, high as a tower, cracks and falls in splinters; before it, small, four men with hammers. {FOUR}. Dust and first light. Wide view.", 'I')
# ===== B: chapter 2
P('B01a', "A young man in a plain, light-brown tunic walks across a ruin field with a long, coiled measuring cord in his hand. {ONE}. {NOHALO}. Morning light. Medium-wide view.")
P('B02a', "{ZECH}, calls to a young, beardless man in a plain, light-brown tunic, who stops with a coiled measuring cord in his hand and turns round. {TWO}. Ruins behind. {NOHALO}. Medium view.")
P('B03a', "{ANGZ}, walks toward another tall messenger in a long, gleaming white robe, seen from behind, who comes to meet him over the ruins in the first light. {TWO}. No wings. {NOHALO}. Medium-wide view.")
P('B04a', "{HAZE}: {NEWJ}, full of people, with flocks of sheep and cattle in its open streets and on all the green slopes round it. Seen from a hill. Very wide view.")
P('B05a', "Night: round {NEWJ}, rises a high ring of clear, golden fire that burns nothing, and in the middle of the city lies soft, white-golden light. {FORMLESS}. {NOPEOPLE}. Seen from high above. Very wide view.")
P('B10a', "Women, men and children of Judah dance hand in hand among the ruins in golden light, singing, a girl with a small hand drum in front. {NOHALO}. Medium-wide view.")
P('B10b', "Soft, warm light breaks through clouds and comes to rest on a poor, ruined hill town, every broken stone shines. {FORMLESS}. {NOPEOPLE}. Wide view.")
# ===== C: chapter 3
P('C01a', "A vision in a dark, empty space: {JESHUA2}, stands in the middle with bowed head before {ALORD}, on the left; on the right behind him stands {TEMPTER}, who points at him with one covered arm. {THREE}. Medium-wide view.")
P('C02a', "Close view: {TEMPTER}, shrinks back and lifts one covered arm before the hood, white light falls on the grey cloak from the left. {ONE}. Dark background.")
P('C02b', "Close view: a hand draws a half-burnt, smouldering piece of wood out of a bright fire. {HANDS}: exactly one hand.")
P('C03a', "{JESHUA2}, stands alone with bowed head and hanging arms, deeply ashamed, in a cold beam of light. {ONE}. Dark background. {NOHALO}. Medium view.")
P('C04a', "Two messengers in long, gleaming white robes, without wings, take a filthy, torn, brown-stained robe from the shoulders of a tall, thin man with a long, thin, grey beard, who stands fully clothed in a clean, plain white linen tunic under it. {THREE}. Dark background, warm light. {NOHALO}. Medium view.")
P('C04b', "Close view: two hands hold out a folded, splendid robe of pure white linen with a border of blue, purple and scarlet, light shining on it. {HANDS}: exactly two hands.")
P('C05a', "{JESHUA}, stands upright in a splendid, clean white robe with a border of blue, purple and scarlet, while {ANGZ}, sets a clean white turban on his head. {TWO}. Dark background, warm golden light. {NOHALO}. Medium view.")
P('C05b', "Close view of {JESHUA}, with a clean white turban, his eyes closed, tears of relief on his hollow cheeks, warm light on his face. {ONE}. Dark background. {NOHALO}.", 'I')
# ===== D: chapter 4
P('D01a', "At night {ANGZ}, bends down and wakes {ZECH}, who lies asleep on a mat in a stone hut, with a hand on his shoulder. {TWO}. {NOHALO}. Soft light. Medium view.")
P('D02a', "A vision in the dark: {LAMPZ}. {NOPEOPLE}. No branches on the stem. Medium view, seen from the front.")
P('D02b', "{ZECH}, seen from the side, looks up with wide, dark eyes, golden light of many small flames on his round face. {ONE}. Dark background. {NOHALO}. Close view.")
P('D03a', "A vision in the dark: {LAMPZ}; {OLIVES}, their silver-green leaves shining in its light. {NOPEOPLE}. Wide view, seen from the front.")
P('D06a', "{ZERUB}, stands alone in the evening before a huge heap of rubble, a builder's mallet hanging in his tired hand. {ONE}. {NOHALO}. Medium-wide view.")
P('D06b', "Close view of {ANGZ}, speaking, calm and full of certainty, golden light on his face. {ONE}. Dark background. {NOHALO}.")
P('D06c', "A mild, strong wind bends a wide field of ripe grain and bushes on a hill in golden light. {EMPTY}. Wide view.", 'I')
P('D07a', "A mighty, dark mountain dissolves on one side into light and mist and becomes a wide, flat, green plain. {EMPTY}. Very wide view.")
P('D07b', "{ZERUB}, and workers set the last, great, bright capstone on top of a high wall of squared pale stones, the crowd below lifts its hands and shouts for joy. {NOHALO}. Low angle. Wide view.")
P('D09a', "Close view: two strong, dusty hands lay a squared, pale golden stone onto a row of new foundation stones. {HANDS}: exactly two hands.")
P('D09b', "{ZERUB}, kneels on {FOUND}, and presses both hands flat on a stone; {JUDEANS}, stand round and watch. {NOHALO}. Medium-wide view.")
P('D10a', "{ZERUB}, holds up a plumb line, a cord with a lead weight, before a new wall of pale squared stones and looks along it with one narrowed eye. {ONE}. {NOHALO}. Medium view.")
P('D10b', "A tiny, single green shoot grows between two huge, bare foundation stones, sunlight on it. {NOPEOPLE}. Close view.", 'I')
# ===== E: chapters 7 and 8
P('E08a', "{ZECH}, two years older, stands on the steps of a half-built great stone house and speaks to a gathered crowd of {JUDEANS}. {NOHALO}. Medium-wide view.")
P('E09a', "At a plain, square town gate an old judge with a white beard listens to a poor man in a patched tunic, who stands before him beside a rich man in a blue robe. {THREE}. {NOHALO}. Medium view.")
P('E10a', "A man of Judah breaks his bread and gives half of it to a widow in a dark dress with two small children, who sit beside the road. {FOUR}. {NOHALO}. Warm light. Medium view.")
P('E10b', "Before the open door of a small stone house a family of Judah welcomes a foreign, dark-skinned traveller with a staff and a bundle; the woman holds out a bowl of water. {FOUR}. {NOHALO}. Medium view.", 'I')
P('F03a', "{HAZE}: on a high, green hill stands a great, plain, flat-roofed house of pale golden stone, below it {NEWJ}. {FORMLESS}. {NOPEOPLE}. No columns, no gable. Wide view.")
P('F04a', "{HAZE}: a very old man and a very old woman with walking staffs sit side by side on a stone bench before their house and laugh together with their eyes. {TWO}. {NOHALO}. Medium view.")
P('F05a', "{HAZE}: a street between low, pale stone houses is full of playing boys and girls in simple wool tunics, some run, some throw a ball of cloth, two swing a rope. {NOHALO}. Medium-wide view.")
P('F07a', "From the left and from the right two long, thin lines of people with bundles, donkeys and children come over the hills toward one shining hill in the middle, seen from high above at sunrise. Very wide view.")
P('F08a', "An old couple with bundles kneels down at the edge of the ruined city and kisses its stones, their grown children behind them weep and laugh. {NOHALO}. Medium-wide view.")
P('F12a', "A sower walks over a brown field at daybreak and scatters seed; behind him a hillside of vines heavy with grapes, dew glitters on everything. {ONE}. {NOHALO}. Wide view.")
P('F12b', "Close view: a heavy, dark-blue bunch of grapes among green leaves, covered with clear drops of dew, early sun. {NOPEOPLE}.")
P('F16a', "Two men of Judah, one grey, one young, stand in a plain, square town gate and give each other the hand, looking honestly into each other's eyes. {TWO}. {NOHALO}. Medium-close view.")
P('F22a', "{HAZE}: endless lines of {NATIONS}, walk together up a broad road to a great, plain stone house on a green hill. {NOHALO}. No columns. Very wide view.")
P('F23a', "Ten men of many nations, dark and light, in robes of white, blue, ochre and striped wool, press close round one Judean man in a plain brown tunic and mantle and hold on to the hem of his robe, their faces eager and glad; he looks at them, astonished. {NOHALO}. Medium view.")
P('F23b', "{ZECH}, seen from behind, stands on a hill at sunrise and looks down on the half-built house and the city, small in a wide, golden land. {ONE}. {NOHALO}. Very wide view.", 'D')
B['JESHUA2'] = "a tall, thin Judean man of about fifty-five with a long, gentle, hollow-cheeked face and a long, thin, grey beard, bareheaded, in an ankle-length, filthy, torn, brown-stained linen robe"
notes = ["Text: Zechariah 1:1, 3, 8-14, 16, 18-20; 2:1-5, 10; 3:1-5; 4:1-3, 6-10; 7:8-10; 8:3-5, 7-8, 12, 16, 22-23; one beat per verse, every verse whole, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 1:2, 4-7, 15, 17, 21; 2:6-9, 11-13; 3:6-10 (the charge to Joshua, the Branch, the stone); 4:4-5, 11-14; chapter 5 (the flying scroll, the woman in the basket); chapter 6 (the four chariots, the crown and the Branch); the question about fasting (7:1-7, 11-14; 8:18-19) and the rest of chapter 8.",
 "Speakers: ZE Zechariah tells in the first person as in the text; N narrator (1:1, 7:8), AG the angel who speaks with him, MA the man among the myrtles, the angel of the LORD, RI the riders, NT the man with the measuring line, G the LORD. 3:2 is spoken by the LORD, 3:4 by the angel, as the text says. 3:5 'Then I said' is Zechariah.",
 "Still ids: A = Zechariah 1, B = 2, C = 3, D = 4, E = 7, F = 8, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-ZECHARIAH-PROPHET (ZECH; his age is I), REF-ANGEL-ZECHARIAH (ANGZ). Joshua the high priest is JESHUA of s07e03a, in chapter 3 first in filthy garments (block JESHUA2). Satan is the block TEMPTER of s08e02a. The angel of the LORD is only seen from behind; whether he and the man on the red horse are one is left as the text has it.",
 "The night visions are painted as visions. 4:2 the lampstand has a bowl on top and seven lamps on it: painted so and not like the lampstand of Exodus. 3:1-5: he is never shown unclothed. Chapter 8 is painted as a promise; when it is fulfilled is not decided.",
 "Shots are laid with autoshots.py (paintings mode: no view over 6 seconds)."]
finish(ID, "Not by Might", "Zechariah 1-8 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: from Zechariah 1 to 8.", "Verses are selected.", "The imagery is artistic interpretation."], r['style'].replace('Babylon and Judah under the first Persian kings', 'Judah under the first Persian kings'), takes=2)
