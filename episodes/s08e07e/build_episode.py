#!/usr/bin/env python3
"""Builds episodes/s08e07e/episode.json (Luke 23:26-49; John 19:23-30, 38-42; Matthew 27:46-54, 62-66, interleaved). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e07e'; a = L('s08e07c'); d = L('s08e07d'); m2 = L('s08e02b'); n = L('s08e02c')
C = {'JESUS': a['characters']['JESUS'], 'CAIAPHAS': a['characters']['CAIAPHAS'], 'PILATE': d['characters']['PILATE'], 'MARY_M': m2['characters']['MARY_M'], 'NICO': n['characters']['NICO']}
def ch(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
ch('JESUS_X', "Jesus on the cross", 'REF-JESUS-CROSS', "am_adam 1", "Jesus, the same first-century Galilean Jewish man of about thirty with the same olive-brown face, dark brown eyes, black hair cut fairly short and short trimmed black beard, exhausted and pale but full of dignity, his face clean and unhurt, a rough ring of twisted thorn twigs round his head, his shoulders bare")
ch('MAGD', "Mary Magdalene", 'REF-MARY-MAGDALENE', "af_bella", "Mary Magdalene, a Galilean Jewish woman of about thirty-five with olive-brown skin, a strong, narrow face with high cheekbones, a slightly curved nose, a wide, firm mouth and large, deep-set dark eyes under straight black brows, black hair pinned up under a plain ochre-yellow head shawl that leaves her whole face seen, wearing an ankle-length long-sleeved dress of dull olive-green wool closed to the neck, with a brown woven belt, and simple leather sandals; no veil, no jewelry, no red clothes")
ch('SIMON_C', "Simon of Cyrene", 'REF-SIMON-CYRENE', "", "Simon of Cyrene, a strong Jewish man of about forty from Cyrene in North Africa, with dark-brown skin, a broad, honest face with a wide nose and full lips, short, tightly curled black hair and a short, dense black beard, wearing a knee-length tunic of faded indigo-blue wool with a rope belt, bare arms, and worn, dusty leather sandals")
ch('CENTG', "the centurion at the cross", 'REF-CENTURION-CROSS', "bm_lewis 0", "a Roman centurion, a weathered, clean-shaven soldier of about forty-five with light olive skin, a square, hard face with a scar through the left eyebrow, a broken nose, grey eyes and cropped dark-grey hair, bareheaded, wearing a knee-length off-white wool tunic, a plain shirt of dull iron mail, a wide leather belt and a plain, short, dark-red wool cloak; no crest, no plume, no medals")
ch('CRIMA', "the first criminal", 'REF-CRIMINAL-MOCKING', "am_fenrir 1", "a robber, a burly, bull-necked man of about thirty with a wide, coarse face, heavy jaw, small, narrow, pale-brown eyes, a crooked, broken nose, a long old scar down his left cheek, hair cropped to dark stubble on a round head and only rough black stubble on his chin, no long hair and no beard, his shoulders bare")
ch('CRIMB', "the second criminal", 'REF-CRIMINAL-REPENTANT', "am_eric -1", "another robber, a broad-faced man of about forty-five with a flat nose, heavy brow, tired, sorrowful light-brown eyes, short, thinning grey-black hair and a short grey-black beard, his shoulders bare")
ch('JOSEPH_A', "Joseph of Arimathea", 'REF-JOSEPH-ARIMATHEA', "", "Joseph of Arimathea, a rich and respected Judean Jewish member of the council of about fifty-five, of middle height, upright, with olive-brown skin, a round, kind, worried face with full cheeks, warm dark-brown eyes and a short, well-trimmed black beard streaked with grey, wearing a wound cream head cloth, an ankle-length tunic of fine dark-blue wool with a broad ochre sash, a long brown mantle with tassels at its corners, and good leather sandals")
B = {k: d['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'TASSEL', 'GRAVE', 'EMPTYH', 'JERUS', 'EMPTY', 'SHEETBG', 'LEADERS', 'PHALL', 'PHBG']}
for k in ('STREETJ', 'BELOVED'): B[k] = L('s08e07a')['blocks'][k]
B.update({
 "SOLDX": "Roman auxiliary soldiers, clean-shaven men in knee-length rust-brown and off-white wool tunics, plain shirts of dull iron mail, simple round iron helmets without any crest or plume and wide leather belts",
 "THORN": "with a rough ring of twisted thorn twigs round his head",
 "BEAM": "one long, thick, heavy, rough-hewn wooden beam, the crossbeam of a cross",
 "CROSSX": "a tall, plain cross of two rough, grey-brown wooden beams",
 "HANGS": "a plain, undyed linen cloth wrapped round his waist, his arms stretched out along the beam; no blood, no wounds and no nails are seen",
 "GOLG": "a low, bare, rounded rise of pale rock and thin dry grass outside the walls of Jerusalem",
 "FORE": "in pale, hazy forenoon light under an even, pale grey-blue sky",
 "DARK": "at midday, but in deep, brown-grey darkness as at late dusk; the whole sky is one heavy, even, dark cover without sun, moon, stars or lightning",
 "SKYBG": "Behind there is only an even, pale, hazy sky, out of focus: no people, no buildings",
 "DARKBG": "Behind there is only an even, dark, brown-grey sky, out of focus: no people, no light, no moon",
 "WOMEN": "women of Jerusalem and Galilee, grown Jewish women in ankle-length long-sleeved dresses of brown, ochre, dull green and grey wool with plain head shawls, their faces full of grief",
 "FOLK": "ordinary Jewish men and women of Jerusalem in plain wool tunics, dresses and mantles of brown, ochre, grey and dull green, with sorrowful, troubled faces",
 "CLOPAS": "an older woman of about fifty-five with a round, lined face in a grey dress and a white head shawl",
 "SISTER": "a woman of about forty-five with a thin, tired face in a brown dress and a dark-blue head shawl",
 "TOMBG": "a quiet, walled garden with a few olive trees, low green plants and pale limestone rock at the foot of a low cliff; in the cliff one low, square, dark doorway cut into the rock, and beside it a great, thick, round, flat stone, standing upright on its edge in a groove, as high as a man's chest",
 "TOMBIN": "the inside of a small new tomb cut out of pale limestone: smooth, bare rock walls with chisel marks, a low flat ceiling, one long stone bench along the wall; no paintings, no writing, no other bodies",
 "BODY": "the body of a man, wrapped from head to foot in clean white linen cloths, so that no face, no skin and no hand is seen",
 "EVE": "in soft, clear, golden-grey evening light before sunset under a calm pale sky",
 "MORN": "in cool, clear morning light under a pale blue sky",
 "SEALED": "the doorway in the rock is closed: the great, round, flat stone stands upright directly in front of it, taller than a kneeling man, and covers it completely, so that no opening, no gap and no darkness beside it is seen",
 "SEALM": "a flat cord stretched across the edge of the stone, held to the rock at each end by a small lump of reddish clay",
})
VO = {"JS": "am_adam 1", "RU": "bm_daniel -1", "SO": "am_eric", "CA": "am_fenrir 1", "CB": "am_eric -1", "SC": "am_onyx -1", "BY": "am_liam", "B2": "am_echo", "CE": "bm_lewis", "CP": "bm_fable -2", "PI": "bm_george -1"}
l = lambda v: ('LUK', 23, v); j = lambda v: ('JHN', 19, v); m = lambda v: ('MAT', 27, v)
SP = {l(v): 'JS' for v in (28, 29, 30, 31, 34, 43, 46)}
SP.update({l(35): 'RU', l(37): 'SO', l(39): 'CA', l(40): 'CB', l(41): 'CB', l(42): 'CB', l(47): 'CE', j(24): ['SO', 'SC'], j(26): 'JS', j(27): 'JS', j(28): 'JS', j(30): 'JS',
 m(46): 'JS', m(47): 'BY', m(49): 'B2', m(54): 'CE', m(63): 'CP', m(64): 'CP', m(65): 'PI'})
beats([('LUK', 23, 26, 34), ('JHN', 19, 23, 24), ('LUK', 23, 35, 43), ('JHN', 19, 25, 27), ('LUK', 23, 44, 45), ('MAT', 27, 46, 47), ('JHN', 19, 28, 29), ('MAT', 27, 49, 49), ('JHN', 19, 30, 30), ('LUK', 23, 46, 46),
 ('MAT', 27, 51, 54), ('LUK', 23, 47, 49), ('JHN', 19, 38, 42), ('MAT', 27, 62, 66)], SP)
# Three verses are spoken in part, so that no event is told twice (verbatim excerpts, shown with an ellipsis)
def cut(bid, keep):
    b = next(x for x in author._beats if x['id'] == bid); b['segs'] = keep(b['segs'])
cut('bluk23_34', lambda s: s[:2])                                             # without 'And they divided up His garments by casting lots.' (John 19:23-24 tells it)
cut('bluk23_45', lambda s: [{"sp": "N", "text": "The sun was darkened"}])      # without the veil (Matthew 27:51 tells it)
cut('bjhn19_30', lambda s: s[:2])                                             # without 'And bowing His head, He yielded up His spirit.' (Luke 23:46 tells it)
# Luke 23:30-31 quotes words inside the words of Jesus: the nested quotation marks confuse the splitter, he speaks both verses whole
import bsb
for v in (30, 31): cut(f'bluk23_{v}', lambda s: [{"sp": "JS", "text": bsb.verse('LUK', 23, v).rstrip('\u201d')}])
def P(i, prompt, tag='I'): S(i, prompt, '', tag); author._clips.pop()         # a picture without a clip
E1 = " Exactly one person."; E2 = " Exactly two people."; E3 = " Exactly three people."; F = FROZEN
SHUT = " Lips stay closed; the face stays as serious as it is painted."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."
exec(open(f'episodes/{ID}/pictures.py').read())
notes = ["Text: Luke 23:26-49, John 19:23-30 and 38-42, Matthew 27:46-54 and 62-66. The five passages of the spine are interleaved so that each event is told once (as in s08e07c): Luke 23:26-34a; John 19:23-24; Luke 23:35-43; John 19:25-27; Luke 23:44-45a; Matthew 27:46-47; John 19:28-29; Matthew 27:49; John 19:30a; Luke 23:46; Matthew 27:51-54; Luke 23:47-49; John 19:38-42; Matthew 27:62-66. This order is a choice of the season 8 harmony, not a claim about chronology.",
 "NOT SPOKEN, because a parallel verse already tells it: Matthew 27:45 (Luke 23:44), Matthew 27:48 (John 19:29), Matthew 27:50 (Luke 23:46), the end of Luke 23:34 (John 19:23-24), the end of Luke 23:45 (Matthew 27:51: the veil; Luke names it before the death, Matthew after it) and the end of John 19:30 (Luke 23:46). The three partial verses are verbatim excerpts and need an ellipsis on screen. Everything else is complete, one beat per verse, cut from the BSB by program.",
 "Speakers: N narrator, JS Jesus, RU the rulers, SO the soldiers, CA and CB the two criminals, SC the Scripture quoted in John 19:24, BY and B2 bystanders, CE the centurion, CP the chief priests and Pharisees, PI Pilate.",
 "Still ids: L = Luke 23, J = John 19, M = Matthew 27, then verse and letter; clips are V-<still id> (r = retake). Pictures without a clip are held at assembly. Tags: T from the text, I inferred, D dramatized.",
 "The crucifixion is shown with restraint: the nailing is spoken and not pictured in any way (the picture is the empty hill and the faces of those who watch); on the cross no blood, wounds or nails are seen, he wears a linen cloth, and the distance or the framing keeps the body in the background. Assembly must not add anything to it. The ring of thorns is kept on (I: Matthew 27:31 names only the robe as taken off).",
 "The cross that is carried is painted as its heavy crossbeam, like those of the two criminals (I: the custom of the time; the text says 'the cross').",
 "The inscription (Luke 23:38) is spoken; its board is painted without readable letters, because every written word on screen must be exact. Matthew 27:46: the Father does not answer in the text and nothing is shown. 27:52-53: opened tombs without bodies, and people seen from behind entering the city (I); how and when is left as the text has it.",
 "Those who mock are rulers, soldiers, a robber: named groups, painted without caricature. The mourners, the women, the disciples, Joseph, Nicodemus and Jesus himself are Jews; the sentence and the execution are Rome's. John 19:38 is spoken as written.",
 "John 19:25 is read as four women (I); her sister and Mary the wife of Clopas have description blocks only. The disciple whom Jesus loved is seen only from behind or turned away (block BELOVED of s08e07a), because the text does not name him. The two criminals: which one hung on which side is not told; the penitent is painted on Jesus's right.",
 "New sheets: REF-JESUS-CROSS (JESUS_X, this unit only), REF-MARY-MAGDALENE (MAGD, for s08e08 word for word), REF-JOSEPH-ARIMATHEA, REF-SIMON-CYRENE, REF-CENTURION-CROSS (not the centurion of Capernaum), REF-CRIMINAL-MOCKING, REF-CRIMINAL-REPENTANT. Blocks for s08e08: TOMBG, TOMBIN, SEALED, SOLDX. The style line is that of season 8 without the words 'no crosses'.",
 "Narration is not generated in this unit; shots are laid at assembly."]
style = d['style']; assert ', no crosses' in style
finish(ID, "It Is Finished", "Luke 23:26-49; John 19:23-30, 38-42; Matthew 27:46-54, 62-66", C, B, VO, notes,
       ["Every spoken word is Scripture: Luke 23:26\u201349; John 19:23\u201330, 38\u201342; Matthew 27:46\u201354, 62\u201366 (selected verses).", "The imagery is artistic interpretation."], style.replace(', no crosses', ''))
