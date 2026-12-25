#!/usr/bin/env python3
"""Builds episodes/s07e03e/episode.json (Zechariah 9-14, selected verses). Run from the repo root. Paintings unit: no clips, no character sheets."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e03e'; w = L('s07e03c'); C = {}
B = {k: w['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JUDEANS', 'PRIESTS', 'FORMLESS', 'HOUSE2', 'WALLBG']}
B.update({
 "CITYZ": "Jerusalem, a small, walled city of pale golden stone on its hill, low flat roofs and one plain, flat-roofed temple above them; no domes, no arches, no towers, no spires",
 "SHEP": "a shepherd in a long, coarse brown cloak with a brown head cloth, seen only from behind, his face never visible",
 "KING": "a man in a plain, undyed wool cloak and head cloth, seen only from behind, his face never visible",
 "COLT": "one young grey-brown donkey colt with long ears, without a saddle",
 "FLOCK": "a large flock of thin, dusty, cream and brown sheep",
 "HILLJ": "bare, stony hills of Judah with a few olive trees",
 "NATIONS": "a vast army of many nations on foot and on horses, in tunics and cloaks of many colours, with spears and round shields; no banners",
 "OLIV": "the Mount of Olives, a long, rounded hill with silver-green olive trees east of the city",
})
VO = {"ZC": "am_liam 1", "G": "bm_george -2"}
WHO = {(9, v): 'G' for v in (8, 10, 11, 12)}; WHO.update({(10, v): 'G' for v in (6, 8, 9)}); WHO.update({(12, v): 'G' for v in (2, 3, 9, 10)}); WHO.update({(13, v): 'G' for v in (1, 7, 8, 9)})
INNER = {(11, 4), (11, 13)}      # the prophet speaks and quotes the LORD inside double quotation marks
n = 0
def say(ch, x, y):
    global n
    for v in range(x, y + 1):
        t = bsb.verse('ZEC', ch, v); segs = []; inq = False
        if (ch, v) in INNER:
            for part in re.split('([“”])', t):
                if part and part in '“”': inq = part == '“'
                elif part.strip(): segs.append({"sp": 'G' if inq else 'ZC', "text": part.strip()})
        else: segs = [{"sp": WHO.get((ch, v), 'ZC'), "text": p.strip()} for p in re.split('[“”]', t) if p.strip()]
        n += sum(len(s['text'].split()) for s in segs); author._beats.append({"id": f"bzec{ch}_{v:02d}", "ref": {"book": 'ZEC', "ch": ch, "v": [v, v]}, "segs": segs})
for a in [(9, 8, 12), (9, 16, 17), (10, 1, 2), (10, 6, 6), (10, 8, 9), (11, 4, 4), (11, 7, 7), (11, 10, 10), (11, 12, 14), (12, 1, 3), (12, 9, 11), (13, 1, 1), (13, 7, 9), (14, 1, 1), (14, 3, 4), (14, 6, 9), (14, 16, 16), (14, 20, 21)]: say(*a)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

# ===== A: chapter 9
P('A08a', "Night over {CITYZ}; a soft, calm, golden brightness lies round it like a quiet ring, while far off on the dark plain the camp fires of an army burn. {FORMLESS}. {NOPEOPLE} near us. Very wide view.")
P('A08b', "Close view: a young mother of Judah in an ochre dress sleeps peacefully with her small child in her arm on a mat, moonlight on both. {TWO}. A plain stone wall behind.", 'I')
P('A09a', "In a narrow street of pale stone houses women and girls of Jerusalem in long dresses run out of their doors, laugh for joy and look to the right, where something is coming. {NOWRITE}. Medium-wide view.")
P('A09b', "{KING}, rides slowly on {COLT}, down a stony road between olive trees toward {CITYZ}, ahead in clear morning light. {ONE}. {NOHALO}. Wide view.")
P('A09c', "Close view of the calm head of {COLT}, with large, dark eyes, and on its neck the quiet, work-worn hand of the rider in a plain wool sleeve. No face is seen.")
P('A10a', "Close view: a broken war bow and the broken wheel of a chariot lie in green grass, poppies growing through the spokes. {NOPEOPLE}. {NOWRITE}.")
P('A10b', "{EMPTY}. A wide, peaceful land from one shining sea on the left to another far on the right, a great river between green fields, seen from a great height in morning light. Very wide view.")
P('A11a', "Seen from the bottom of a deep, dry stone cistern: four prisoners in torn wool tunics look up toward a round opening, through which bright daylight falls and a rope is let down. {FOUR}. {NOBLOOD}.")
P('A12a', "Six freed people of Judah, men and women in torn tunics, climb hand in hand up a steep path toward the open gate of a strong stone wall in golden light. Exactly six people. Seen from behind. Wide view.")
P('A12b', "Close view of a thin, grey-bearded man of Judah, blinking in bright sunlight, tears of relief on his cheeks. {ONE}. {NOHALO}. A sunlit stone wall behind.")
P('A16a', "In golden evening light a great flock of clean, white sheep rests on a green hill, their wool shining. {NOPEOPLE}. Wide view.")
P('A16b', "Close view: clear red, blue and green stones shine in a plain golden circlet that lies on dark cloth. {NOPEOPLE}. {NOWRITE}.")
P('A17a', "Young men and women of Judah carry sheaves of ripe grain and baskets of grapes home together, laughing, healthy and beautiful, in late sunlight. About ten people. Medium-wide view.")

# ===== B: chapter 10
P('B01a', "{EMPTY}. Great, dark spring clouds pour soft rain over young, green fields and brown furrows. Wide view.")
P('B01b', "A farmer of Judah in a brown tunic stands in his field in the first rain, his face and open hands lifted, seen from the side. {ONE}. {NOHALO}. Medium view.")
P('B02a', "Close view: a row of small, crude household idols of clay and wood with blank eyes stands on a dusty shelf, a bowl of smoking herbs before them. {NOPEOPLE}. {NOWRITE}.")
P('B02b', "{FLOCK}, scattered over {HILLJ}, in all directions, without a shepherd, under a grey sky. {NOPEOPLE}. Wide view.")
P('B06a', "Two brothers of Judah and Ephraim, one bearded man in a brown tunic and one in a faded blue one, embrace each other firmly at a meeting of two roads. {TWO}. {HILLJ} behind. Medium view.", 'I')
P('B06b', "An old man of Judah at the door of his house lays his arm round the shoulders of a ragged, weeping young man who has come home. {TWO}. {WALLBG}. Medium view.", 'I')
P('B08a', "{SHEP}, stands on a high rock and calls over a wide valley with a hand at his mouth; from everywhere small groups of sheep lift their heads and come. {ONE}. Wide view.")
P('B09a', "Close view: a sower's hand throws seed in a wide arc over dark earth in low sunlight. {HANDS}: exactly one hand.")
P('B09b', "In a strange, flat land by a broad brown river a family of Judah, father, mother and two children, stands under palm trees and looks toward far hills at sunset. {FOUR}. Seen from behind. Wide view.")

# ===== C: chapter 11
P('C04a', "{FLOCK}, crowds into a narrow stone pen, and two hard-faced dealers in good striped robes stand at the gate and count silver into each other's hands. {TWO}. {NOWRITE}. Medium-wide view.")
P('C04b', "Close view of the face of one thin ewe with dull, patient eyes, looking at us between the bars of a wooden gate. {NOPEOPLE}.")
P('C07a', "{SHEP}, walks ahead of {FLOCK}, over {HILLJ}, holding one plain, long wooden staff in each hand, exactly two staffs. {ONE}. Wide view.")
P('C07b', "Close view: the strong hands of a man in coarse brown sleeves lift a small, lame, dirty lamb from the thorns. {HANDS}: exactly two hands.")
P('C10a', "Close view: two hands in coarse brown sleeves break a long wooden staff in two over a rock; splinters fly. {HANDS}: exactly two hands. {NOWRITE}.")
P('C12a', "{SHEP}, stands on the left with one empty, open hand stretched out before three cold-faced rich men in good robes, who sit at a plain wooden table on the right. {FOUR}: four men. {WALLBG}. Medium view.")
P('C12b', "Close view from above: thirty small, rough, uncoined pieces of silver lie in three rows of ten on a dark wooden table beside a simple pair of hand scales. {NOPEOPLE}. {NOWRITE}.")
P('C13a', "{SHEP}, flings a handful of silver pieces across the stone floor of a bare hall; the pieces roll and glitter. {ONE}. {NOWRITE}. Medium view.")
P('C13b', "A potter in a clay-spattered brown tunic sits at his wheel in the corner of a stone court, his wet hands on a jar, and stares in surprise at pieces of silver that lie on the ground before him. {ONE}. {NOWRITE}. Medium view.")
P('C13c', "Close view: one small, rough piece of silver lies on pale stone paving beside a broken clay jar, in cold morning light. {NOPEOPLE}. {NOWRITE}.")
P('C14a', "Close view: two broken wooden staffs, four pieces in all, lie on stony ground, and sheep walk away on both sides, out of focus. {NOPEOPLE}.")

# ===== D: chapters 12 and 13
P('D01a', "{EMPTY}. An immense night sky with countless small stars arches over the dark, round edge of the earth and a still sea. Very wide view.")
P('D01b', "Close view of a newborn child's face at the very first breath, wrapped in plain linen, lit softly from the side. Only the child is seen.", 'I')
P('D02a', "Close view: a large, plain clay cup, filled to the brim with dark wine, stands on a stone wall; behind it, out of focus, {CITYZ}. {NOPEOPLE}. {NOWRITE}.")
P('D02b', "Four mighty warriors of different nations in helmets and dark cloaks stagger and hold on to one another like drunken men before a high stone wall. {FOUR}: four men. {NOBLOOD}. Medium-wide view.")
P('D03a', "Many soldiers of different nations strain with ropes and wooden beams at one huge, dark block of stone on a hilltop, which does not move; some have fallen down beside it, exhausted. {NOBLOOD}. Wide view.")
P('D09a', "{NATIONS}, fills the valleys round {CITYZ}, under a black storm sky, in which one single bright gap has opened. {FORMLESS}. Very wide view.")
P('D10a', "In a quiet street of Jerusalem at evening {JUDEANS}, about ten of them, have fallen on their knees, some with their hands before their faces, soft rain-like golden light over them. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('D10b', "Close view of three faces of Judah, an old man, a woman of about forty and a youth, all looking up at the same place outside the picture on the right, shaken, tears running down. {THREE}. {GRAVE}.")
P('D10c', "A father and a mother of Judah in dark cloaks sit side by side beside a small, empty wooden bed, the mother's head on the father's shoulder, in deep grief. {TWO}. {GRAVE}. Dim light. Medium view.")
P('D11a', "Dusk on a wide, green plain below hills: a very long procession of mourners in dark cloaks, their heads covered, walks slowly from left to right. {GRAVE}. Very wide view.")
P('E01a', "At the foot of a stone wall in Jerusalem a strong, clear spring has broken out of the rock and fills a wide, shallow basin; morning light sparkles in it. {NOPEOPLE}. {NOWRITE}. Medium-wide view.")
P('E01b', "Close view: the dirty hands of a man are held into clear, running spring water, and the dirt flows away from them. {HANDS}: exactly two hands.")
P('E07a', "Close view: a plain shepherd's staff has fallen on stony ground in the dark; a cold, thin gleam like that of a blade lies across it. No blade and no person is seen. {NOBLOOD}.")
P('E07b', "Night: {FLOCK}, breaks apart in panic and flees in all directions over {HILLJ}, under a stormy sky. {NOPEOPLE}. Wide view.")
P('E07c', "Close view: one small, wet lamb stands all alone among dark rocks at night and calls. {NOPEOPLE}.")
P('E08a', "{EMPTY}. A wide field after the harvest: two thirds of it are burnt black, one third still stands with golden ears. Seen from above. Very wide view.")
P('E09a', "Close view: glowing, liquid silver lies in a small clay crucible in a bed of red coals, its surface as smooth as a mirror. {NOPEOPLE}. {NOWRITE}.")
P('E09b', "An old silversmith of Judah with a leather apron bends patiently over his small furnace and looks into the crucible, the red glow on his face. {ONE}. {NOWRITE}. Medium view.")
P('E09c', "At dawn a small remnant of {JUDEANS}, about twelve men, women and children in singed, dusty clothes, stand together, lift their open hands to chest height and look up with clear, purified faces. {NOHALO}. Medium-wide view.")

# ===== F: chapter 14
P('F01a', "{EMPTY}. A dark, red dawn over {CITYZ}, before a storm; not a soul in sight. Very wide view.")
P('F01b', "Foreign soldiers in many-coloured cloaks sit on the ground in a looted courtyard and divide a heap of cloths and vessels among themselves. {NOBLOOD}. Medium view.")
P('F03a', "Over {NATIONS}, a gigantic storm front with inner, white-golden light rolls down from the sky; horses rear, men stop. {FORMLESS}. Very wide view.")
P('F04a', "{EMPTY}. {OLIV}, seen from the west in clear, unearthly morning light, great silence over it. {FORMLESS}. Wide view.")
P('F04b', "{EMPTY}. {OLIV}, is split in two from top to bottom: a huge, new valley opens straight through the middle of the hill from east to west, the two halves leaning away to the left and to the right, dust and light in the gap. Very wide view.")
P('F06a', "{EMPTY}. A strange, even twilight without sun, moon or stars over a still, grey land. Very wide view.")
P('F07a', "{EMPTY}. Evening, and yet a soft, clear, golden light spreads over the whole land and drives the shadows away. {FORMLESS}. No sun disc. Very wide view.")
P('F08a', "{EMPTY}. Seen from a great height: out of {CITYZ}, flow two clear, bright rivers, one to the left toward a far western sea and one to the right down into a deep valley with a blue lake; green trees along both. Very wide view.")
P('F08b', "Close view: living, clear water runs over dry, cracked desert ground, and green shoots spring up at its edges. {NOPEOPLE}.")
P('F09a', "{EMPTY}. The whole round earth's edge from a great height, seas, deserts, mountains and green lands under one single, immense, golden morning sky. {FORMLESS}. Very wide view.")
P('F16a', "People of every nation, dark brown, light, olive-skinned and East Asian, in the clothes of many lands, go up together to {CITYZ}, on a wide road, with palm branches and children on their shoulders. {NOWRITE}. Wide view.")
P('F16b', "Close view inside a green hut of leafy branches: an old Judean, a dark-skinned man and a light-skinned woman with a child sit together at bread and fruit and laugh. {FOUR}. {NOWRITE}. Warm lamplight.")
P('F20a', "Close view of the head and neck of a brown horse with a simple leather harness on which small, round, plain bronze bells hang. {NOWRITE}: the bells are quite plain. Golden light.")
P('F20b', "Close view: simple black cooking pots of clay stand side by side with golden bowls on one stone step in the same golden light. {NOPEOPLE}. {NOWRITE}.")
P('F21a', "A mother of Judah lifts a plain clay pot from the hearth of her small house; her husband and three children wait round the mat; soft morning light fills the whole room. Exactly five people. {NOHALO}. Medium view.")
P('F21b', "{HOUSE2}, in its court in clear morning light, its doors wide open, {JUDEANS}, going in and out in peace. Wide view.")

NOTES = [
 "Text: selected whole verses of Zechariah 9-14, one beat per verse, cut from the BSB by program: 9:8-12, 9:16-17, 10:1-2, 10:6, 10:8-9, 11:4, 11:7, 11:10, 11:12-14, 12:1-3, 12:9-11, 13:1, 13:7-9, 14:1, 14:3-4, 14:6-9, 14:16, 14:20-21. All other verses are left out, among them the oracles on Tyre and the Philistines, the worthless shepherd, the clans of 12:12-14, 13:2-6 and the plague of 14:12-15.",
 "Speakers: ZC the prophet; G the LORD, where He speaks in the first person (9:8, 9:10-12, 10:6, 10:8-9, 11:4, 11:13, 12:2-3, 12:9-10, 13:1, 13:7-9). The quotation marks round whole passages are left out in the source cut.",
 "The New Testament reads several of these verses of Jesus (Matthew 21:5, 26:31, 27:9; John 12:15, 19:37). The film keeps the prophet's own time: the king on the colt and the shepherd are seen only from behind and are not named; 12:10 is painted on the faces of those who look. Nothing is explained.",
 "Chapters 9-14 are painted as the prophet's words and images (I), not as dated events; no interpretive school is chosen for chapter 14. God is never pictured: light, cloud, storm. 14:4 'His feet' are spoken and only the mountain is painted. 14:20 the words on the bells are spoken and not lettered.",
 "11:12-13 the shepherd is the prophet acting on the LORD's command; the thirty pieces are uncoined silver by weight. Still ids: A = chapter 9, B = 10, C = 11, D = 12, E = 13, F = 14, then verse and letter. Paintings unit: no clips, no character sheets.",
]
finish(ID, "Your King Comes to You", "Zechariah 9-14", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Zechariah 9 to 14.", "The imagery is artistic interpretation."], w['style'], takes=2)
