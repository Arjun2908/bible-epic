#!/usr/bin/env python3
"""Builds episodes/s08e07a/episode.json (Matthew 26:3-5, 14-16; Luke 22:7-20; John 13:1-30). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e07a'; b = L('s08e03b'); j = L('s08e06b'); z = L('s08e06a')
C = {k: b['characters'][k] for k in ['JESUS', 'PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'THOMAS', 'JAMES_A', 'SIMON_Z', 'JUDAS_J', 'JUDAS_I', 'MATTHEW']}
C['PHILIP'] = L('s08e02b')['characters']['PHILIP']; C['NATHANAEL'] = L('s08e02b')['characters']['NATHANAEL']; C['CAIAPHAS'] = z['characters']['CAIAPHAS']
B = {k: j['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'TASSEL', 'GRAVE', 'EMPTYH', 'JERUS', 'EMPTY']}
B.update({"COUNCIL": z['blocks']['COUNCIL'], "CHALL": z['blocks']['CHALL'],
 "YARD": "a walled, paved courtyard of a great house in Jerusalem by night, with plain walls of large pale limestone blocks and one flat-topped doorway, lit by a small charcoal fire in a low clay brazier; no statues, no arches, no columns",
 "CHBG": "Behind there is only a plain wall of large pale limestone blocks in dim warm light, out of focus: no windows, no pictures, no writing",
 "STREETJ": "a narrow, stepped street in Jerusalem between plain, flat-roofed houses of pale limestone, in warm forenoon light under a pale blue sky; no arches, no domes, no signs",
 "STREETBG": "Behind there are only plain walls of pale limestone in warm forenoon light, out of focus",
 "UPPER": "a large, plain upper room by evening: bare, smooth, whitewashed walls, a flat ceiling of wooden beams, a floor covered with woven mats, lit by a few small open clay oil lamps on a stone ledge; no windows, no chairs, no pictures, no curtains",
 "UBG": "Behind there is only a bare, whitewashed wall in warm, dim lamplight, out of focus: no windows, no pictures, no writing, no cross",
 "RECLINE": "round one long, low wooden table, no higher than a man's knee, with flat round unleavened bread, clay bowls and clay cups, bearded men recline on mats and cushions on the floor, each leaning on his left elbow toward the table with his legs stretched out behind him; no chairs, no benches, no high table, no tablecloth",
 "FLATBREAD": "a thin, flat, round sheet of unleavened bread no thicker than a finger, light brown with a few dark spots, not raised, not a loaf",
 "CUP": "a plain, wide, shallow cup of grey limestone without a stem, half full of dark red wine",
 "BASIN": "a wide, plain clay basin with still, dark water in it",
 "JTOWEL": "Jesus, a first-century Galilean Jewish man of about thirty with olive-brown skin, dark brown eyes, black hair cut fairly short, a short trimmed beard and an ordinary face, who has taken off his mantle: he wears only a plain, knee-length, short-sleeved undyed wool tunic and round his waist a long, plain linen towel, tied like an apron; there is no mantle, shawl or cloth on his shoulders",
 "OWNER": "the owner of the house, a dignified Jewish man of about sixty with a square, kind face, a short white beard and a wound grey head cloth, in an ankle-length tunic of dark-blue wool with a brown sash",
 "JUGMAN": "a sturdy bearded man of about forty in a knee-length ochre tunic and a brown head cloth, carrying a big, brown clay water jug on his shoulder",
 "BELOVED": "a young disciple, seen only from behind and from the side so that his face is turned away, with wavy black hair to his ears, in a dull wine-red tunic and an oatmeal-coloured mantle",
 "SILVER": "a small heap of thick, dull, irregular silver coins without any clear picture on them",
 "IMAG": j["blocks"]["IMAGINED"] if "IMAGINED" in j["blocks"] else b["blocks"]["IMAGINED"],
 "NIGHTST": "a dark, narrow street in Jerusalem at night between plain, flat-roofed stone houses, deep blue shadow and faint moonlight, no lamps, no arches, no people"})
VO = {"JS": "am_adam 1", "PT": "am_onyx 1", "JU": "am_michael", "CP": "bm_fable -2", "TW": "am_liam", "BD": "am_liam -1"}
SP = {('MAT', 26, 5): 'CP', ('MAT', 26, 15): 'JU', ('LUK', 22, 9): 'TW'}
SP.update({('LUK', 22, v): 'JS' for v in [8] + list(range(10, 21))}); SP.update({('JHN', 13, v): 'JS' for v in range(7, 28)})
SP.update({('JHN', 13, 6): 'PT', ('JHN', 13, 8): ['PT', 'JS'], ('JHN', 13, 9): 'PT', ('JHN', 13, 25): 'BD'})
for p in [('MAT', 26, 3, 5), ('MAT', 26, 14, 16), ('LUK', 22, 7, 20), ('JHN', 13, 1, 30)]: beats([p], SP)       # one call each: Luke 22:20 leaves the quotation open
END = " Everything else in the picture is a still painting and stays exactly as it is painted. No one new enters and no new thing appears."
def P(i, prompt, tag='I'): S(i, prompt, '', tag); author._clips.pop()       # a picture without a clip
def V(i, prompt, motion, tag='T', dur=6, refs=None): S(i, prompt, motion + END, tag, dur, refs)
SPEAK = " His lips barely part: his mouth never opens wide and no teeth show."; SHUT = " Lips stay closed; the faces stay as serious as they are painted, no one smiles."
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = ["Text: Matthew 26:3-5 and 14-16, Luke 22:7-20 and John 13:1-30 exactly as listed in the spine, every word spoken, one beat per verse, cut from the BSB by program. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology. Speakers: N narrator, JS Jesus, PT Peter, JU Judas, CP the chief priests, TW Peter and John, BD the disciple at his side.",
 "Luke calls the meal the Passover (22:15); John 13:1 speaks of 'just before the Passover Feast'. How the two datings fit is not resolved: both are spoken as written and the pictures show one evening meal. Luke 22:17-20 has a cup before and a cup after the bread, as printed in the BSB; both are shown. What 'This is My body' and 'the new covenant in My blood' mean is not interpreted: plain bread and wine, no glow.",
 "Still ids: A = Matthew 26, B = Luke 22, D = John 13, then verse and letter; clips are V-<still id>. Pictures without a clip (objects, places) are held with a slow move at assembly. Tags: T from the text, I inferred.",
 "No new sheets. Judas Iscariot is an ordinary man like the others; the chief priests are dignified men; everyone in the unit is Jewish and nothing sets Judas apart by his looks. John 13:2 and 13:27 (the devil, Satan) are pictured only by Judas's own face: no figure and no shadow.",
 "Matthew 26:15 thirty pieces of silver: the heap is not counted on screen. Luke 22:8 the lamb is spoken of and not shown being killed. Luke 22:7-13 the man with the jug is T; the look of the house is I.",
 "The table is low and all recline (Luke 22:14, John 13:12, 13:23 T). Not every one of the Twelve is counted in each picture. John 13:4-5 Jesus lays aside his mantle and keeps his tunic. John 13:23-25 the disciple whom Jesus loved is not named in the text: he is seen only from behind and the side, so that the question who he is stays open. John 13:30 'it was night' is spoken as the BSB has it: 'into the night'.",
 "Assembly: use only the clips listed. Cut V-D17a after about 1.5 s (a pointing finger appears), V-D20a after about 4 s (the couple turns to the viewer).",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "The Night He Was Betrayed", "Matthew 26:3-5, 14-16; Luke 22:7-20; John 13:1-30", C, B, VO, NOTES, ["Every spoken word is Scripture: Matthew 26:3–5, 14–16; Luke 22:7–20; John 13:1–30.", "The imagery is artistic interpretation."], j['style'])
