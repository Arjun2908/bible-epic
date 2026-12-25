#!/usr/bin/env python3
"""Builds episodes/s06e03d/episode.json (Isaiah 1-12, selected oracles; a paintings unit: no clips). Run from the repo root. ISAIAH is read from s06e03c (cast.json), AHAZ from s06e03a."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e03d'; a = L('s06e03a'); C = {}
C['ISAIAH'] = json.load(open('episodes/s06e03c/cast.json'))['characters']['ISAIAH']; C['AHAZ'] = a['characters']['AHAZ']
C['ISAIAH_Y'] = {"name": "Isaiah as a young man", "ref": "refs/REF-ISAIAH-YOUNG.jpg", "voice": "bm_daniel -1",
  "desc": "the prophet Isaiah as a young man of about thirty, tall, broad-shouldered and noble, with olive skin, a long, powerful face with a high forehead, a strong straight nose, deep-set, piercing grey eyes under thick dark-brown eyebrows, short, thick, dark-brown hair and a full, square, short, dark-brown beard, wearing an ankle-length robe of coarse dark-grey wool with a rope belt and a wide, plain, wine-red mantle over both shoulders and leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'GRAVE', 'NOBLOOD', 'EMPTY', 'JERU', 'JUD']}
B.update({
 "HILLB": "Behind there is only a bare, brown hillside under a wide sky, out of focus",
 "WALLB": "Behind there is only a plain wall of pale golden limestone blocks, out of focus",
 "TEMPLEIN": "the inside of the temple in Jerusalem, one long, high, dim hall with straight walls of dark cedar wood overlaid with old gold and carved with palm branches; no windows, no arches, no round columns",
 "SMOKE": "thick, soft, white-golden smoke",
 "SERAPH": "one of the seraphim, a tall, shining, fiery being, burning in deep gold and red like a living flame, with exactly six long, feathered wings of fire: two are folded over its face, two are folded down over its feet, and with two it flies; no face can be seen",
 "VINE": "a vineyard on a green, fertile hill with a low wall of field stones round it",
 "RULERS": "rulers of Judah, well-fed bearded men of about fifty with olive-brown skin, in long, fine robes of purple, dark-red and green wool with fringes",
 "NATIONS": "people of many nations of the ancient world, dark-skinned, olive-skinned and fair, men and women, in robes and tunics of many colours",
 "ASOLD": "two ordinary bearded men of about forty, one dark-skinned in a sand-coloured tunic, one olive-skinned in a rust-red tunic",
 "PROMISE": "Painted as a promise, in clear, soft, golden morning light",
})
VO = {"IS": "bm_daniel -1", "G": "bm_george -2", "SE": "am_fenrir 1", "AH": "am_liam -1", "PE": "am_echo"}
n = 0
def say(ch, v, base='IS', quotes=(), open_=False):      # words outside the double quotation marks: base; the first quotation goes to quotes[0], the next to quotes[1] ...; open_ = the verse begins inside quotes[0]
    global n
    t = bsb.verse('ISA', ch, v); segs = []; inq = open_; q = 0; quotes = [quotes] if isinstance(quotes, str) else list(quotes)
    for part in re.split('([“”])', t):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert quotes or not inq, (ch, v); segs.append({"sp": quotes[min(q, len(quotes) - 1)] if inq else base, "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bisa{ch}_{v:02d}", "ref": {"book": 'ISA', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(1, 1, 'N'), (1, 2, 'IS', 'G'), (1, 3, 'IS', 'G', 1), (1, 4), (1, 11, 'IS', 'G'), (1, 16, 'IS', 'G', 1), (1, 17, 'IS', 'G', 1), (1, 18, 'IS', 'G'),
          (2, 1, 'N'), (2, 2), (2, 3, 'IS', 'PE'), (2, 4), (2, 5), (5, 1), (5, 2), (5, 3, 'IS', 'G'), (5, 4, 'IS', 'G', 1), (5, 5, 'IS', 'G', 1), (5, 6, 'IS', 'G', 1), (5, 7),
          (6, 1), (6, 2), (6, 3, 'IS', 'SE'), (6, 4), (6, 5, 'IS', 'IS'), (6, 6), (6, 7, 'IS', 'SE'), (6, 8, 'IS', ('G', 'IS')),
          (7, 1, 'N'), (7, 2, 'N'), (7, 3, 'N', 'G'), (7, 4, 'N', 'G', 1), (7, 10, 'N'), (7, 11, 'N', 'G'), (7, 12, 'N', 'AH'), (7, 13, 'N', 'IS'), (7, 14, 'N', 'IS', 1),
          (9, 1), (9, 2), (9, 6), (9, 7), (11, 1), (11, 2), (11, 3), (11, 4), (11, 5), (11, 6), (11, 7), (11, 8), (11, 9), (12, 1, 'IS', 'IS'), (12, 2, 'IS', 'IS', 1), (12, 3)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T', refs=None): S(i, prompt, '', tag, refs=refs)
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = [
 "Text: selected, whole verses of Isaiah 1 to 12; every word verbatim BSB, one beat per verse. Spoken: 1:1-4, 11, 16-18; 2:1-5; 5:1-7; 6:1-8; 7:1-4, 10-14; 9:1-2, 6-7; 11:1-9; 12:1-3. Left out, never summed up: the rest of chapters 1, 2, 5, 6 (6:9-13, the hardening of the people), 7, 9, 11 and 12, and chapters 3, 4, 8, 10, 13 and 14 whole (13 and 14 against Babylon). Micah 5-6 belongs to s06e03f, 2 Chronicles 26-32 to s06e03a to c.",
 "Speakers: N narrator (1:1, 2:1, and the story of chapter 7), IS Isaiah, G the LORD, SE the seraphim, AH Ahaz, PE the peoples of 2:3.",
 "Still ids: A = chapter 1, B = 2, C = 5, D = 6, E = 7, F = 9, G = 11, H = 12, then verse and letter. A paintings unit (art_mode): no clips. Tags: T from the text, I inferred, D dramatized.",
 "6:1 the Lord on the throne is never shown as a figure: a high throne of light, and the train of a robe of light that fills the hall. The seraphim have six wings as 6:2 counts them; two cover the face.",
 "7:14 the BSB reads 'the virgin'; the picture is a young woman and a child in a cradle cloth, seen from behind or at a distance, and no fulfilment is named here: Matthew 1:22-23 does so in s08e01b. 9:6 and 11:1-5: the child and the shoot are painted as the words say (a newborn child, a green shoot from a stump, a just judge seen only from behind); who he is, the film does not say here (I).",
 "11:8 the children play beside the snakes in peace: the snake lies quietly coiled in the sun at a distance (T), nobody in danger. 1:11 the sacrifices are living animals at a gate.",
 "New sheet: REF-ISAIAH-YOUNG (ISAIAH_Y, about thirty, chapters 6 and 7), derived from REF-ISAIAH of s06e03c. His ages are I: the text names only the kings of 1:1.",
]
finish(ID, "Here Am I. Send Me", 'Isaiah 1-12', C, B, VO, NOTES, ['Every spoken word is Scripture: selected verses of Isaiah 1 to 12.', 'The imagery is artistic interpretation.'], a['style'], 2)
cnt = {}
for s in author._stills:
    m = re.fullmatch(r'([A-H])(\d+)[a-z]', s['id'])
    if m: k = f"bisa{[1, 2, 5, 6, 7, 9, 11, 12]['ABCDEFGH'.index(m[1])]}_{m[2]}"; cnt[k] = cnt.get(k, 0) + 1
bad = set(cnt) - {b['id'] for b in author._beats}; assert not bad, bad
for b in author._beats:
    d = sum(len(s['text'].split()) for s in b['segs']) * .42 + .9
    if not cnt.get(b['id']) or d / cnt[b['id']] > 11.8: print('LONG', b['id'], round(d, 1), cnt.get(b['id'], 0))
