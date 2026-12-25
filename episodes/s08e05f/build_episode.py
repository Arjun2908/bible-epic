#!/usr/bin/env python3
"""Builds episodes/s08e05f/episode.json (Luke 16:19-31; 17:11-19; 18:9-17; Matthew 19:16-26; 20:1-16). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's08e05f'; a = L('s08e01a'); m = L('s08e05b'); d = L('s08e03d')
C = {k: m['characters'][k] for k in ['JESUS', 'PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z']}
C['ABRAHAM'] = d['characters']['ABRAHAM']
C['RICH'] = {"name": "the rich man", "ref": "refs/REF-RICH-MAN-PARABLE.jpg", "desc": "the rich man of the story, a stout Jewish man of about fifty-five with olive-brown skin, a full, smooth, well-fed face with heavy eyelids and a small mouth, oiled, curled black-grey hair and a short, square, curled black-grey beard, wearing an ankle-length robe of fine white linen under a heavy mantle of deep purple wool with a broad gold-embroidered border, a gold ring on his right hand and soft leather shoes"}
C['BEGGAR'] = {"name": "Lazarus the beggar", "ref": "refs/REF-LAZARUS-BEGGAR.jpg", "desc": "Lazarus the beggar, a very thin Jewish man of about forty-five with olive-brown skin, a long, hollow, patient face with sunken cheeks and gentle dark eyes, long, thin, matted grey-brown hair and a sparse grey-brown beard, wearing a ragged, ankle-length tunic of dirty grey sackcloth, with strips of old linen wound round his forearms, hands and shins, barefoot"}
C['TENTH'] = {"name": "the Samaritan who came back", "ref": "refs/REF-SAMARITAN-LEPER.jpg", "desc": "the Samaritan, a tall, bony man of about fifty with light-brown, lined skin, a narrow face with a high-bridged nose, wide-set light-brown eyes, a high, bare forehead, very short, cropped, straight sandy-grey hair and a short, scanty, pointed sandy-grey beard, wearing a torn, ankle-length tunic of faded mustard-yellow wool with a rope belt, with a long strip of grey linen hanging loose round his neck, barefoot"}
C['RYM'] = {"name": "the rich young man", "ref": "refs/REF-RICH-YOUNG-MAN.jpg", "desc": "the rich young man, a well-groomed Jewish man of about twenty-six with olive-brown skin, a handsome, earnest, oval face with straight brows, bright dark eyes, smoothly combed, wavy black hair to his ears and a neat, short black beard, wearing an ankle-length tunic of fine sea-green linen, a long mantle of soft white wool with a wide wine-red border and tassels, a woven silver-grey belt and good leather sandals"}
C['OWNERV'] = {"name": "the landowner", "ref": "refs/REF-LANDOWNER.jpg", "desc": "the landowner, a vigorous Jewish man of about sixty with sun-browned olive skin, a broad, open, good-humoured face with bushy white eyebrows and deep laugh lines, a bald crown with a ring of short white hair and a full, round, white beard, wearing an ankle-length tunic of undyed oatmeal wool, a wide brown leather belt and a plain moss-green mantle over his left shoulder, with leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'NOWRITE', 'TEMPLE']}
B.update({k: m['blocks'][k] for k in ['FOUR', 'TASSEL', 'EMPTY', 'GRAVE', 'IMAGINED']})
B.update({
 "PORCH": "the high gate of a rich man's house: a wall of smooth, pale limestone with one wide, heavy wooden door in a square stone frame, on a paved street",
 "FEASTR": "a rich man's dining room with walls of smooth plaster painted plain dark red, a floor of polished pale stone and a low table loaded with roast lamb, white bread, grapes, figs and silver cups, lit by small open clay oil lamps on tall bronze stands; no windows, no pictures, no glass",
 "HADES": "a vast, dark, barren hollow of black rock under a black ceiling of smoke, with a dull, deep-red glow of fire low along the ground far behind; no demons, no monsters, no other people",
 "HADESBG": "Behind there is only darkness, black rock and a dull, deep-red glow far off, out of focus",
 "REST": "a wide, quiet, green height with soft grass and one great oak in calm, clear morning light",
 "RESTBG": "Behind there are only soft green grass and clear morning light, out of focus: no buildings",
 "CHASM": "one immense, black, bottomless chasm with sheer walls of dark rock cuts straight across the whole picture",
 "BROTHERS": "five well-dressed Jewish brothers between thirty and fifty, all with their dead brother's heavy eyelids, small mouth and curled black hair and beards, in ankle-length robes of wine-red, dark blue, ochre, green and white",
 "VILLAGE": "a small village of low, flat-roofed houses of grey field stone on a green hillside with olive trees, in clear forenoon light under a pale blue sky; no domes, no towers, no arches",
 "VBG": "Behind there are only a green hillside and olive trees in clear forenoon light, out of focus: no buildings, no other people",
 "ROADG": "a stony country road through green hills in clear forenoon light under a pale blue sky; no buildings",
 "LEPERS": "lepers, bearded men in ragged, ankle-length tunics, with strips of old linen wound round their hands, forearms and brows and a cloth drawn over the mouth; no wounds and no sores are seen",
 "DISC": "the disciples: bearded Galilean Jewish men between twenty and forty with olive-brown skin, in knee-length wool tunics of brown, green, ochre, wine-red and slate-blue with plain wool mantles and leather sandals",
 "PHARI": "a Pharisee, a dignified, upright Jewish man of about fifty with olive-brown skin, a lean, composed face, a long, well-combed dark beard with two grey streaks, in an ankle-length white tunic and a long dark-blue mantle with broad borders and long tassels, a plain white cloth wound round his head",
 "TAXC": "a tax collector, a heavy, round-shouldered Jewish man of about forty-five with olive-brown skin, a broad, unhappy face, short, thinning brown hair and a short brown beard, bareheaded, in a good but plain ankle-length tunic of rust-red wool with a leather belt and an empty leather purse",
 "COURT": "a wide, open court of the temple in Jerusalem, paved with pale limestone slabs, with one long, plain wall of huge smooth pale stone blocks behind, in soft evening light under a pale sky; no statues, no pictures, no writing",
 "COURTB": "Behind there is only one plain wall of huge smooth pale limestone blocks in soft evening light, out of focus: no windows, no people",
 "MOTHERS": "young Jewish mothers and grandmothers in plain ankle-length wool dresses of blue-grey, brown, ochre and dull green with linen head shawls, each carrying a baby wrapped in cream wool or leading a small child in a plain wool tunic by the hand",
 "TREEBG": "Behind there are only the trunk of an old olive tree and a green slope in warm afternoon light, out of focus: no buildings",
 "KIDS": "small Jewish children between two and six, boys and girls with dark curly hair, in plain knee-length wool tunics of brown, ochre, blue-grey and cream",
 "RHOUSE": "the store room of a rich house with smooth cream-plastered walls: open wooden chests full of folded purple, blue and white cloth, rows of tall sealed clay oil jars and a table with silver bowls; no windows, no writing",
 "MARKET": "the open marketplace of a small town, a wide square of beaten earth between low, flat-roofed houses of pale limestone; no arches, no columns, no signs",
 "MARKBG": "Behind there are only low, plain limestone house walls in daylight, out of focus: no arches, no signs",
 "VINEYARD": "a vineyard on a sunny hillside: long rows of low, gnarled vines with broad green leaves and heavy clusters of dark-blue grapes, a low wall of field stones round it",
 "VINEBG": "Behind there are only green vine rows, out of focus: no buildings",
 "FIRSTM": "the first workers, sturdy, sunburnt Jewish labourers with black beards and plain head cloths, in short, sweat-stained tunics of brown, dull green and dark ochre wool",
 "GRUMB": "a broad, sunburnt labourer of about forty with a thick black beard, a flat, broken nose and a plain cream head cloth, in a sweat-stained, knee-length brown tunic",
 "LASTM": "a slight, stooped old labourer of about sixty-five with a thin white beard, bareheaded, in a patched, knee-length tunic of light-grey wool, clean and dry",
 "LASTS": "poor, unhired labourers whom nobody wanted: a slight, stooped old man with a thin white beard in a patched light-grey tunic, a small, thin man of about thirty with a crooked shoulder in a faded blue tunic, and a lame, grey-haired man with a crutch in a dull-red tunic",
 "FOREM": "the foreman, a tidy, thin Jewish man of about fifty with a short, pointed grey beard and a dark-brown cap, in an ankle-length tunic of dark-grey wool with a leather money bag at his belt",
 "LISTENERS": "well-dressed, serious Jewish men with full, combed beards, in ankle-length tunics and tasselled mantles of dark blue, grey, brown and dark green",
 "COIN": "one small, thin, worn silver coin, its face rubbed quite smooth",
})
VO = {"JS": "am_adam 1", "LE": "am_echo", "RY": "am_puck", "DI": "am_eric"}
JV = [('LUK', 16, 19, 31), ('LUK', 17, 14, 19), ('LUK', 18, 10, 17), ('MAT', 19, 17, 26), ('MAT', 20, 1, 16)]
SP = {(b, c, v): 'JS' for b, c, x, y in JV for v in range(x, y + 1)}
SP.update({('LUK', 17, 13): 'LE', ('MAT', 19, 16): 'RY', ('MAT', 19, 18): ['RY', 'JS'], ('MAT', 19, 20): 'RY', ('MAT', 19, 25): 'DI'})
_v = bsb.verse      # the parable of Luke 16:19-31 stands inside a speech whose opening quotation mark is in an unlisted verse: open it here (the mark itself is never spoken)
bsb.verse = lambda b, c, v: ('“' if (b, c, v) == ('LUK', 16, 19) else '') + _v(b, c, v)
beats([('LUK', 16, 19, 31), ('LUK', 17, 11, 19), ('LUK', 18, 9, 17), ('MAT', 19, 16, 26), ('MAT', 20, 1, 16)], SP)
def P(i, prompt, tag='I'): S(i, prompt, '', tag); author._clips.pop()       # a picture without a clip
REST = " Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted."
def K(i, prompt, motion, tag='T', dur=6): S(i, prompt, motion + REST, tag, dur)
F = " His lips barely part: his mouth never opens wide and no teeth show."
G = " His lips stay closed and he does not smile."
SH = "Character reference sheet of {%s}: a full-body front view standing and a head-and-shoulders portrait, side by side, calm expression, plain warm-grey background. One person only, shown twice. Empty hands. No halo. %s {SHEETBG}. The skin is the same colour in both views."
REF('REF-RICH-MAN-PARABLE', SH % ('RICH', 'No crown.')); REF('REF-LAZARUS-BEGGAR', SH % ('BEGGAR', 'No wounds and no sores.')); REF('REF-SAMARITAN-LEPER', SH % ('TENTH', 'Clear, healthy skin.')); REF('REF-RICH-YOUNG-MAN', SH % ('RYM', '')); REF('REF-LANDOWNER', SH % ('OWNERV', ''))
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = ["Text: Luke 16:19-31, 17:11-19 and 18:9-17, Matthew 19:16-26 and 20:1-16, exactly the verses of the season 8 spine, one beat per verse, every word spoken, cut from the BSB by program. The order between the Gospels is a choice of the harmony, not a claim about chronology. Read verse by verse; no slips found. Speakers: N narrator, JS Jesus (also every word spoken by a figure inside his parables), LE the ten lepers, RY the young man, DI the disciples.",
 "Still ids: R = Luke 16, T = Luke 17, F = Luke 18, Y = Matthew 19, W = Matthew 20, then verse and letter; clips are V-<still id>. Pictures without a clip are held with a slow move at assembly. Tags: T from the text, I inferred, D dramatized.",
 "New sheets, all for this unit only: REF-RICH-MAN-PARABLE, REF-LAZARUS-BEGGAR (the beggar of the parable: not Lazarus of Bethany, John 11), REF-SAMARITAN-LEPER, REF-RICH-YOUNG-MAN, REF-LANDOWNER. Abraham is REF-ABRAHAM of Genesis.",
 "Luke 16: the sores are spoken and shown only as linen strips. Whether this is a parable or an account, and how Hades is to be understood, is not decided; the place is painted as darkness with a distant red glow, without demons and without the man's body harmed. 'Carried by the angels' is soft, formless light over an empty mat, no figures. 'Abraham's side' is a green height in morning light (I). 'Moses and the Prophets' are closed scrolls.",
 "Luke 17: the disease is shown only as wrapped hands and brows; the healing without light effects. The ten are counted once at a distance; that the other nine were Jews is not said in the text and not claimed. The village is not identified.",
 "Luke 18: the Pharisee is a dignified man, not a caricature; Jesus and all the people in the scene are Jews. The place of prayer is an open court of the temple. The children are ordinary village children with their mothers.",
 "Matthew 19: 'young man' and 'great wealth' are T; Luke calls him a ruler, which is not shown. The camel and the needle are painted as a real needle in a hand with a real camel far behind it; no 'needle gate' is suggested, because the text knows none.",
 "Matthew 20: hours are shown by the height of the light (first light, forenoon, noon, late sun, dusk). The denarius is a worn coin without a readable face. What the parable means is left to its last sentence.",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, 'The Last Will Be First', 'Luke 16:19-31; 17:11-19; 18:9-17; Matthew 19:16-26; 20:1-16', C, B, VO, NOTES,
  ['Every spoken word is Scripture: Luke 16:19–31; 17:11–19; 18:9–17; Matthew 19:16–26; 20:1–16.', 'The imagery is artistic interpretation.'], m['style'])
