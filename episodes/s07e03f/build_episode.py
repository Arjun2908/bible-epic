#!/usr/bin/env python3
"""Builds episodes/s07e03f/episode.json (Esther 1-3, condensed). Run from the repo root. Lite unit: 720p clips."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e03f'; w = L('s03e05d'); C = {}
C['XERXES'] = {"name": "King Xerxes", "ref": "refs/REF-XERXES.jpg", "voice": "bm_fable",
  "desc": "Xerxes king of Persia, a tall, handsome, heavy-shouldered man of about thirty-eight with light-brown skin, a long, proud face with a high-bridged, curved nose, large, heavy-lidded dark eyes and thick arched brows, black hair in rows of tight curls to his neck and a long, square-cut black beard in rows of tight curls, wearing a tall, plain, cylindrical golden crown, an ankle-length robe of deep purple wool with very wide, pleated sleeves and a broad golden-yellow border, a golden belt and soft saffron-yellow shoes"}
C['VASHTI'] = {"name": "Queen Vashti", "ref": "refs/REF-VASHTI.jpg", "voice": "",
  "desc": "Queen Vashti, a stately, beautiful Persian woman of about thirty-five with light-brown skin, a long, noble face with a straight nose, a strong chin and calm, proud, dark-green eyes, black hair in many thin plaits under a long, sheer white veil, wearing a high, narrow golden crown with small points, and a high-necked, long-sleeved, floor-length robe of emerald-green silk with a golden belt"}
C['ESTHER'] = {"name": "Esther", "ref": "refs/REF-ESTHER.jpg", "voice": "af_heart",
  "desc": "Esther, a grown Jewish woman of about twenty-three, graceful and upright, with warm olive skin, a softly rounded, heart-shaped, unmistakably adult face, a small straight nose, large, clear, dark-brown eyes with a thoughtful, steady look and long, wavy, dark-brown hair, wearing a high-necked, long-sleeved, ankle-length dress of plain soft-blue wool with a white woven belt and a cream linen head scarf lying loosely over her hair"}
C['ESTHER_Q'] = {"name": "Queen Esther", "ref": "refs/REF-ESTHER-QUEEN.jpg", "voice": "af_heart",
  "desc": "Queen Esther, a grown Jewish woman of about twenty-four, graceful and upright, with warm olive skin, a softly rounded, heart-shaped, unmistakably adult face, a small straight nose, large, clear, dark-brown eyes with a thoughtful, steady look and long, wavy, dark-brown hair, wearing a narrow golden crown with small, round pearls over a long white veil, and a high-necked, long-sleeved, floor-length robe of deep blue silk with a silver-embroidered border and a wide silver belt"}
C['MORDECAI'] = {"name": "Mordecai", "ref": "refs/REF-MORDECAI.jpg", "voice": "am_michael",
  "desc": "Mordecai, a Jewish man of about fifty-five, lean, straight-backed and dignified, with warm olive-brown skin, a narrow, intelligent face with a high, lined forehead, a long, straight nose and kind, watchful brown eyes, short, wavy grey hair under a small, plain, wound cream head cloth and a full, neat, grey beard, wearing an ankle-length robe of plain brown wool with a dark-blue woven sash, a grey wool mantle with tassels at its corners and leather sandals"}
C['HAMAN'] = {"name": "Haman the Agagite", "ref": "refs/REF-HAMAN.jpg", "voice": "am_echo -2",
  "desc": "Haman the Agagite, a vain, richly dressed man of about forty-eight, of middle height and well-fed, with sallow light-brown skin, a broad, smooth face with a short, thick nose, small, cold, light-brown eyes set close together under thin plucked brows, a thin mouth, oiled black hair to his collar and a short, pointed, perfumed black beard, wearing a round, stiff, dark-red felt cap, an ankle-length robe of crimson silk with a pattern of plain golden dots, a heavy golden chain and a black, fur-edged mantle"}
B = {k: w['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'SHEETBG', 'NOSMILE', 'GRAVE']}
B.update({
 "PPAL": "a vast hall in the Persian royal palace of Susa with tall, very slender, fluted, pale stone columns that carry a flat ceiling of dark cedar beams, walls of plain glazed bricks in blue and ochre, and a floor of polished red stone; no arches, no domes, no figures on the walls",
 "PBG": "Behind there is only a plain wall of glazed blue and ochre bricks, out of focus",
 "SUSA": "Susa, a great Persian city of flat-roofed mud-brick houses at a river in a wide plain, above it on a high, straight terrace the long, flat-roofed royal palace with tall, slender columns; no domes, no arches, no towers",
 "KGATE": "the king's gate in Susa: a high, broad, square gate building of glazed ochre and blue brick with a flat lintel of cedar wood and a paved square before it; no arch, no statues",
 "GUARDP": "Persian guards, bearded men in ankle-length, pleated robes of yellow and brown with plain round felt caps, each with one tall, upright spear",
 "NOBLESP": "Persian and Median nobles, bearded men between thirty and sixty with curled black or grey hair and round felt caps, in long, pleated robes of blue, ochre, white, green and dark red",
 "EUN": "palace officials, clean-shaven men of about forty with short black hair and plain white caps, in long, straight, pale-yellow robes with brown sashes",
 "WOMENP": "Persian noblewomen between twenty-five and sixty in high-necked, long-sleeved, floor-length robes of many colours with light veils over their hair",
 "HAREMC": "a quiet inner courtyard of the palace with a rectangular pool, pomegranate trees and plain, straight wooden pillars round it, in warm light; no arches",
 "HEGAI": "a clean-shaven, friendly, grey-haired palace official of about sixty with a round face, in a long pale-yellow robe with a brown sash and a plain white cap",
 "YOUNGW": "grown women in their twenties from many provinces, light and dark-skinned, in high-necked, long-sleeved, ankle-length dresses of many colours with veils over their hair",
 "COURIER": "a Persian royal courier, a lean, short-bearded man in a knee-length brown riding coat, loose trousers and a soft felt cap, a leather bag at his side",
 "JEWS": "Jewish families in the Persian empire, men with beards and head cloths, women with head scarves and children, in plain wool clothes of brown, cream, grey and blue",
})
VO = {"X": "bm_fable", "ME": "bm_lewis", "AT": "am_liam", "KS": "am_eric", "HA": C['HAMAN']['voice']}
n = 0
def say(ch, v, quotes=(), open_=False):      # words outside the double quotation marks: narrator; the first quotation goes to quotes[0], the next to quotes[1] ...
    global n
    t = bsb.verse('EST', ch, v); segs = []; inq = open_; q = 0; quotes = [quotes] if isinstance(quotes, str) else list(quotes)
    for part in re.split('([“”])', t):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert quotes or not inq, (ch, v); segs.append({"sp": quotes[min(q, len(quotes) - 1)] if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"best{ch}_{v:02d}", "ref": {"book": 'EST', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(1, 1), (1, 2), (1, 3), (1, 5), (1, 6), (1, 7), (1, 9), (1, 10), (1, 11), (1, 12), (1, 13), (1, 15, 'X'), (1, 16, 'ME'), (1, 19, 'ME', 1), (1, 21), (1, 22),
          (2, 1), (2, 2, 'AT'), (2, 4, 'AT', 1), (2, 5), (2, 7), (2, 8), (2, 9), (2, 10), (2, 11), (2, 15), (2, 16), (2, 17), (2, 18), (2, 21), (2, 22), (2, 23),
          (3, 1), (3, 2), (3, 3, 'KS'), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8, 'HA'), (3, 9, 'HA', 1), (3, 10), (3, 11, 'X'), (3, 12), (3, 13), (3, 15)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people', 6: 'six people'}
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
SHUT = " All lips stay closed; nobody smiles."
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = [
 "Text: selected, whole verses of Esther 1 to 3; every word verbatim BSB, one beat per verse. Left out, never summed up: 1:4, 8, 14, 17-18, 20; 2:3, 6, 12-14, 19-20; 3:14. Read verse by verse; no slips found. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, X Xerxes, ME Memucan, AT the king's attendants, KS the royal servants at the gate, HA Haman.",
 "Still ids: A = chapter 1, B = 2, C = 3, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: XERXES, VASHTI, ESTHER, ESTHER_Q (the queen, from 2:17 on; also for Esther 4-10), MORDECAI, HAMAN. Their looks are I. The text gives no ages; Esther is painted as a grown woman of about twenty-three. The palace follows what is known of Persian halls (slender columns, flat cedar ceilings, glazed brick: I).",
 "Why Vashti refused (1:12) the text does not say, and the film does not say it; she is painted with dignity. The gathering of the women (2:8) and the nights with the king (2:12-14) are handled without any picture that would suggest them; 2:14 is not spoken. Neither the search nor the decree of 1:22 is approved by the pictures.",
 "2:23 the hanging of the two conspirators is spoken; the picture is a closed door with guards and a scroll. 3:13 the planned killing is spoken; the pictures are riders and frightened families, no violence.",
 "3:2 why Mordecai did not bow is not explained beyond verse 4 ('he had told them he was a Jew'). 3:7 the lot: small clay cubes thrown on a table (I). God is not named in the book; no light from heaven is painted.",
]
finish(ID, "Esther Becomes Queen, Haman's Decree", 'Esther 1-3', C, B, VO, NOTES, ['Every spoken word is Scripture: selected verses of Esther 1 to 3.', 'The imagery is artistic interpretation.'], w['style'].replace('The time of Moses in the desert, more than three thousand years ago', 'Susa in the Persian Empire in the days of King Xerxes, almost two thousand five hundred years ago').replace('simple garments of wool or linen; tools of wood, stone, clay and bronze;', 'long garments of wool, linen or silk;'), 2)
cnt = {}
for s in author._stills:
    m = re.fullmatch(r'([A-C])(\d+)[a-z]', s['id'])
    if m: k = f"best{'ABC'.index(m[1]) + 1}_{m[2]}"; cnt[k] = cnt.get(k, 0) + 1
bad = set(cnt) - {b['id'] for b in author._beats}; assert not bad, bad
for b in author._beats:
    d = sum(len(s['text'].split()) for s in b['segs']) * .42 + .9
    if d / max(cnt.get(b['id'], 0), .5) > 13: print('LONG', b['id'], round(d, 1), cnt.get(b['id'], 0))
assert 'King Xerxes' in json.load(open(f'episodes/{ID}/episode.json'))['style']
