#!/usr/bin/env python3
"""Builds episodes/s08e06b/episode.json (Matthew 20:17-28; Luke 18:35-19:10; John 12:1-8; Luke 19:28-44). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e06b'; a = L('s08e01a'); b = L('s08e03b'); m = L('s08e05b'); d = L('s08e03d'); g = L('s08e04d')
C = {k: b['characters'][k] for k in ['JESUS', 'PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'PHILIP', 'JUDAS_I']}
C.update({k: m['characters'][k] for k in ['MARTHA', 'MARY_B']})
if os.path.exists('episodes/s08e06a/episode.json'): C['LAZARUS'] = L('s08e06a')['characters']['LAZARUS']
else: C['LAZARUS'] = {"name": "Lazarus", "ref": "refs/REF-LAZARUS.jpg", "desc": "Lazarus of Bethany"}      # replaced as soon as s08e06a has pushed his text
C['BLINDJ'] = {"name": "the blind man of Jericho", "ref": "refs/REF-BLIND-JERICHO.jpg", "desc": "a Judean Jewish man of about forty with olive-brown, sun-darkened skin, a gaunt, long face with sunken cheeks and a high forehead, matted, dark-brown hair to his ears and a ragged dark-brown beard, wearing a torn, patched, knee-length tunic of dirty ochre-brown wool, and a frayed grey-brown cloak, barefoot"}
C['ZACCH'] = {"name": "Zacchaeus", "ref": "refs/REF-ZACCHAEUS.jpg", "desc": "Zacchaeus, a grown Jewish man of about forty-five who is very short of stature, a full head and shoulders shorter than other men, but a normally proportioned adult, slightly plump, with olive-brown skin, a round, lively, clever face with raised, arched brows, a small, turned-up nose and quick dark eyes, thinning, neatly combed black-grey hair and a trimmed, pointed black-grey beard, wearing an ankle-length tunic of fine plum-red wool with a woven yellow sash, a dark-green mantle with a border, and good leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'IMAGINED', 'NOWRITE', 'CROWD', 'COURTBG']}
B.update({"TASSEL": m['blocks']['TASSEL'], "GRAVE": g['blocks']['GRAVE'], "EMPTYH": g['blocks']['EMPTYH'], "JERUS": g['blocks']['JERUS'], "EMPTY": b['blocks'].get('EMPTY') or g['blocks']['EMPTY'],
 "ROAD": "a stony road through dry, tawny, bare hills under a pale blue sky in clear forenoon light; no buildings, no trees",
 "ROADBG": "Behind there are only dry, tawny hills and a pale blue sky in clear forenoon light, out of focus: no buildings, no other people",
 "MOTHERZ": "a sturdy Galilean Jewish woman of about fifty with olive-brown skin, a square, determined face with strong dark brows like her sons', grey-streaked black hair under a head shawl of oatmeal-coloured linen, in an ankle-length long-sleeved dress of slate-grey wool",
 "BLINDEYES": "his eyelids closed: he is blind and never opens them",
 "JERICHO": "Jericho, a green oasis town of low, flat-roofed houses of pale mud brick and stone among tall date palms and gardens, in warm noon light under a pale blue sky, bare tawny mountains behind; no domes, no towers",
 "JERBG": "Behind there are only pale mud-brick walls and date palms in warm daylight, out of focus: no arches, no columns, no writing",
 "SYCAMORE": "a big, old sycamore-fig tree with a short, thick, grey trunk, very low, wide-spreading branches and broad green leaves, beside a road",
 "ZHOUSE": "the reception room of a rich man's house: smooth, plain cream-plastered walls with one simple dark-red band, a floor of flat limestone slabs with a woven rug and cushions, daylight from an open doorway on the left; no pictures, no statues, no writing",
 "ZBG": "Behind there is only a smooth, plain cream-plastered wall in daylight, out of focus: no windows, no pictures, no writing",
 "DROOM": "the plain main room of a village house in Bethany with whitewashed, rough stone walls and a low beamed ceiling, by evening, lit by small clay oil lamps on a stone ledge; no windows, no chairs, no pictures",
 "DBG": "Behind there is only a plain, whitewashed, rough stone wall in warm lamplight, out of focus: no windows, no pictures",
 "RECLINE": "round a low wooden table with flat round bread, clay bowls and clay cups the guests recline on mats and cushions on the floor, each man leaning on his left elbow toward the table, his bare feet stretched out behind him",
 "ONEFOOT": "exactly two bare feet of one man, the hem of a cream wool mantle above them",
 "VILLAGE": "a small village of low, flat-roofed houses of pale limestone among olive and fig trees on a hillside, in clear morning light under a pale blue sky; no domes, no towers, no arches",
 "COLT": "a young grey-brown donkey colt, half grown, slender-legged, with long ears and a soft pale muzzle, without saddle and without bridle, only a plain rope round its neck",
 "OLIVET": "the stony, green slope of the Mount of Olives with old, gnarled olive trees, in clear morning light under a pale blue sky",
 "OLBG": "Behind there are only olive trees and a pale blue sky in clear morning light, out of focus: no buildings",
 "PHAR": "Pharisees, dignified, serious Jewish men of about sixty with natural faces and long, well-combed grey beards, in long tunics of dark grey and brown wool and dark-blue tasselled mantles",
 "CLOAKS": "worn wool cloaks of brown, grey, ochre and dull blue",
})
VO = {"JS": "am_adam 1", "MZ": "bf_isabella -1", "BR": "am_liam", "BM": "am_echo -1", "CR": "am_eric", "ZA": "am_puck -1", "JU": "am_michael", "OW": "bm_daniel", "DI": "am_onyx 1", "PH": "bm_daniel -1"}
JSALL = {('MAT', 20, v): 'JS' for v in range(18, 29)}; JSALL.update({('LUK', 19, v): 'JS' for v in list(range(30, 32)) + list(range(40, 45))})
SP = {**JSALL, ('MAT', 20, 21): ['JS', 'MZ'], ('MAT', 20, 22): ['JS', 'JS', 'BR'], ('LUK', 18, 37): 'CR', ('LUK', 18, 38): 'BM', ('LUK', 18, 39): 'BM', ('LUK', 18, 41): ['JS', 'BM'], ('LUK', 18, 42): 'JS',
 ('LUK', 19, 5): 'JS', ('LUK', 19, 7): 'CR', ('LUK', 19, 8): 'ZA', ('LUK', 19, 9): 'JS', ('LUK', 19, 10): 'JS', ('JHN', 12, 5): 'JU', ('JHN', 12, 7): 'JS', ('JHN', 12, 8): 'JS', ('LUK', 19, 33): 'OW', ('LUK', 19, 34): 'DI', ('LUK', 19, 38): 'CR', ('LUK', 19, 39): 'PH'}
SP[('LUK', 18, 41)] = ['JS', 'BM', 'BM']; SP[('LUK', 18, 42)] = ['JS', 'JS']; SP[('MAT', 20, 23)] = ['JS', 'JS']
beats([('MAT', 20, 17, 28), ('LUK', 18, 35, 43), ('LUK', 19, 1, 10), ('JHN', 12, 1, 8), ('LUK', 19, 28, 44)], SP)
def P(i, prompt, tag='I'): S(i, prompt, '', tag)       # a picture without a clip (author.S makes none for an empty motion)
STAY = " Everyone else stays exactly in place."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."; SHUT = " Lips stay closed; the face stays as serious as it is painted."
REF('REF-BLIND-JERICHO', "Character reference sheet of {BLINDJ}: full-body front view standing and a head-and-shoulders portrait side by side, plain warm-grey background. His eyes are open, plain dark brown. One person only, shown twice, empty hands. {SHEETBG}.")
REF('REF-ZACCHAEUS', "Character reference sheet of {ZACCH}: full-body front view standing and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, empty hands. {SHEETBG}.")
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = ["Text: Matthew 20:17-28, Luke 18:35-43 and 19:1-10, John 12:1-8, Luke 19:28-44 exactly as listed in the spine, every word spoken, one beat per verse, cut from the BSB by program. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology (Luke places the blind man before Jericho, Matthew and Mark after it; Luke's wording is followed). Speakers: N narrator, JS Jesus, MZ the mother of Zebedee's sons, BR the two brothers, BM the blind man, CR people in the crowd, ZA Zacchaeus, JU Judas, OW the owners of the colt, DI the disciples sent, PH a Pharisee.",
 "Still ids: M = Matthew 20, L = Luke 18, Z = Luke 19:1-10, J = John 12, E = Luke 19:28-44, then verse and letter; clips are V-<still id>. Pictures without a clip (objects, landscapes) are held with a slow move at assembly. Tags: T from the text, I inferred.",
 "New sheets: REF-BLIND-JERICHO (Luke does not name him; Mark 10:46 calls him Bartimaeus) and REF-ZACCHAEUS (short of stature is T, the rest I). Everyone else is reused word for word: MARTHA, MARY_B (s08e05b), LAZARUS (s08e06a), the disciples (s08e02b, s08e03b).",
 "Matthew 20:18-19 is spoken as written; nothing of the Passion is pictured here, only the road and the faces. 'The Gentiles' and 'rulers' are a seated ruler and bowed servants without any nation's marks.",
 "John 12:3 follows John: the feet are anointed. This Mary is not the woman of Luke 7 and not Mary Magdalene. The hair is loosened, she is fully dressed. 12:6 Judas is an ordinary man with a money bag; nothing sinister is added.",
 "Luke 19:30-35 one colt, as Luke says. Luke names no palm branches, so none are shown: the people spread cloaks. 19:41 the weeping is a quiet, still face. 19:43-44 is spoken as written and pictured only as the city in shadow, a wall and fallen stones without people; it is not explained. 'The Pharisees' are dignified men; Jesus, his disciples and the crowds are Jews like them.",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "The King Who Comes", "Matthew 20:17-28; Luke 18:35-43; 19:1-10, 28-44; John 12:1-8", C, B, VO, NOTES, ["Every spoken word is Scripture: Matthew 20:17–28; Luke 18:35–43; 19:1–10, 28–44; John 12:1–8.", "The imagery is artistic interpretation."], json.load(open('episodes/s08e04d/episode.json'))['style'])
