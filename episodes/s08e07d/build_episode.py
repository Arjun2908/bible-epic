#!/usr/bin/env python3
"""Builds episodes/s08e07d/episode.json (Matthew 27:1-10; John 18:28-40; Luke 23:6-12; John 19:1-16). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e07d'; a = L('s08e07c'); s = L('s08e07a'); h = L('s08e04c'); c = L('s08e06a')
C = {k: a['characters'][k] for k in ['JESUS', 'JUDAS_I', 'CAIAPHAS']}; C['HEROD_A'] = h['characters']['HEROD_A']
C['PILATE'] = {"name": "Pontius Pilate", "ref": "refs/REF-PILATE.jpg", "voice": "bm_george -1", "desc": "Pontius Pilate, the Roman governor, a lean, upright man of about fifty with light olive skin, a clean-shaven, angular, tired face with a high forehead, a straight nose, thin lips, deep lines beside the mouth and cool grey eyes, very short iron-grey hair combed forward, wearing a knee-length white wool tunic with one narrow purple stripe down each side, over it a large, heavy, off-white toga draped over the left shoulder, a plain iron ring and closed leather shoes; no armour, no wreath, no crown"}
C['JESUS_M'] = {"name": "Jesus mocked as a king", "ref": "refs/REF-JESUS-MOCKED.jpg", "voice": "am_adam 1", "desc": "Jesus after the mocking: the same first-century Galilean Jewish man of about thirty with the same olive-brown face, dark brown eyes, short black hair and short trimmed black beard, very tired and pale, but calm, his face clean and unhurt, with a rough ring of twisted thorn twigs round his head and a worn purple wool robe hanging from both shoulders to his ankles, closed in front over his undyed tunic"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'TASSEL', 'GRAVE', 'EMPTYH', 'JERUS', 'EMPTY', 'COUNCIL', 'BOUND']}
B['SHEETBG'] = c['blocks']['SHEETBG']; B['SILVER'] = s['blocks']['SILVER']
B.update({
 "SOLD": "two or three Roman auxiliary soldiers, clean-shaven men in knee-length rust-brown and off-white wool tunics, plain shirts of dull iron mail, simple round iron helmets without any crest or plume and wide leather belts",
 "DAWN": "in grey early morning light under a pale sky",
 "PRAET": "the front of the governor's headquarters in Jerusalem: a plain, high wall of large pale limestone blocks with one tall, square, flat-topped doorway at the top of four broad stone steps, before it a wide paved yard; no arches, no statues, no banners, no eagles",
 "PHALL": "a plain, high, severe hall inside the governor's headquarters: smooth cream-plastered walls, a floor of large grey stone slabs, one plain square doorway with grey daylight; no statues, no pictures, no banners, no eagles",
 "PHBG": "Behind there is only a smooth, plain cream-plastered wall in grey daylight, out of focus: no windows, no pictures",
 "YBG": "Behind there is only a plain wall of large pale limestone blocks in daylight, out of focus: no arches, no statues",
 "LEADERS": "leading priests and elders of Jerusalem, grave Jewish men between forty and seventy with natural faces and full beards, in cream linen robes with wound white turbans and in dark brown and charcoal tunics with long tasselled mantles",
 "SANCT": "a paved court before the high white steps of the temple sanctuary, plain walls of white limestone blocks; no statues, no columns",
 "PFIELD": "a small, bare, stony field of reddish clay on a slope outside a city wall, with a few broken clay pots lying in it, under a dull grey sky",
 "HHALL": "a richly furnished hall in Jerusalem with smooth walls painted plain dark red and ochre, a floor of coloured stone slabs and one raised seat with cushions, lit by clay oil lamps on tall stands; no statues, no pictures, no windows",
 "HBGR": "Behind there is only a smooth wall painted plain dark red, out of focus: no windows, no pictures",
 "FINE": "a long, shining, very fine robe of bright white linen",
 "SEAT": "a plain, heavy, high-backed stone seat on a low platform of two steps",
 "PAVE": "a wide yard paved with large, worn, pale stone slabs before a high plain wall of limestone blocks, in clear forenoon light",
 "NOHARM": "Nobody touches him; no blood, no wounds, no weapon is raised",
})
VO = {"JS": a['voices']['JS'], "JU": "am_michael", "CP": "bm_daniel -1", "PI": "bm_george -1", "SO": "am_eric", "PR": "am_onyx -1"}
SP = {('MAT', 27, 4): ['JU', 'CP', 'CP'], ('MAT', 27, 6): 'CP', ('MAT', 27, 9): 'PR', ('MAT', 27, 10): 'PR',
 ('JHN', 18, 29): 'PI', ('JHN', 18, 30): 'CP', ('JHN', 18, 31): ['PI', 'CP'], ('JHN', 18, 33): 'PI', ('JHN', 18, 34): 'JS', ('JHN', 18, 35): 'PI', ('JHN', 18, 36): 'JS', ('JHN', 18, 37): ['PI', 'JS'], ('JHN', 18, 38): 'PI', ('JHN', 18, 39): 'PI', ('JHN', 18, 40): 'CP',
 ('JHN', 19, 3): 'SO', ('JHN', 19, 4): 'PI', ('JHN', 19, 5): 'PI', ('JHN', 19, 6): ['CP', 'PI', 'PI'], ('JHN', 19, 7): 'CP', ('JHN', 19, 9): 'PI', ('JHN', 19, 10): 'PI', ('JHN', 19, 11): 'JS', ('JHN', 19, 12): 'CP', ('JHN', 19, 14): 'PI', ('JHN', 19, 15): ['CP', 'PI', 'CP']}
SP[('JHN', 18, 37)] = ['PI', 'JS', 'JS']
beats([('MAT', 27, 1, 10), ('JHN', 18, 28, 40), ('LUK', 23, 6, 12), ('JHN', 19, 1, 16)], SP)
def P(i, prompt, tag='I'): S(i, prompt, '', tag)       # a picture without a clip (author.S makes none for an empty motion)
STAY = " Everyone else stays exactly in place."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."; SHUT = " Lips stay closed; the face stays as serious as it is painted."
REF('REF-PILATE', "Character reference sheet of {PILATE}: full-body front view standing and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, empty hands. {SHEETBG}.")
REF('REF-JESUS-MOCKED', "Character reference sheet of {JESUS_M}: full-body front view standing and a head-and-shoulders portrait side by side, plain dark-grey background. The attached portrait shows the same man; keep his face, his hair and his beard exactly. One person only, shown twice, empty hands. No blood, no wounds. {NOHALO}. {SHEETBG}.", ['JESUS'])
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = ["Text: Matthew 27:1-10, John 18:28-40, Luke 23:6-12, John 19:1-16 exactly as listed in the spine, every word spoken, one beat per verse, cut from the BSB by program. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology: Luke's hearing before Herod is set after John 18:40 (Luke places it before the release of Barabbas is asked for). 'When Pilate heard this' (Luke 23:6) refers in Luke to the mention of Galilee, which is not spoken here. John's 'about the sixth hour' is spoken as written and not harmonised. Speakers: N narrator, JS Jesus, JU Judas, CP the chief priests and leaders, PI Pilate, SO the soldiers, PR the prophet's words.",
 "Still ids: M = Matthew 27, J = John 18, L = Luke 23, K = John 19, then verse and letter; clips are V-<still id>. Pictures without a clip are held at assembly. Tags: T from the text, I inferred.",
 "Judas's death (27:5) is spoken as written and not pictured in any way: the picture shows the silver on the paving, and he is last seen walking away from the temple. Assembly must not add anything to it.",
 "19:1 the flogging is spoken and only implied (a closed door, the faces of men outside); no whip, no blow, no blood. 19:2-3 the crown of thorns is shown being twisted and then on his head; the slaps are spoken, not shown. His face is painted unhurt.",
 "The men who accuse Jesus are leading priests and officers, a group of named office-holders; they are painted as dignified men with natural faces, never as caricatures, and never as 'the Jewish people'. Jesus, Judas and the disciples are Jews like them. The sentence is Pilate's and the soldiers are Rome's.",
 "New sheets: REF-PILATE (PILATE) and REF-JESUS-MOCKED (JESUS_M, John 19:2-16 only). CAIAPHAS (s08e06a), HEROD_A (s08e04c), JUDAS_I (s08e03b) and JESUS word for word. The Praetorium, the Stone Pavement and Herod's house are not identified with any site; no eagles, standards or statues. Luke 23:11 'a fine robe' is painted as bright white linen (I: the word means shining or splendid).",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "Here Is Your King", "Matthew 27:1-10; John 18:28-40; Luke 23:6-12; John 19:1-16", C, B, VO, NOTES, ["Every spoken word is Scripture: Matthew 27:1–10; John 18:28–40; Luke 23:6–12; John 19:1–16.", "The imagery is artistic interpretation."], json.load(open('episodes/s08e04d/episode.json'))['style'])
