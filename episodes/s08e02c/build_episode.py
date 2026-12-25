#!/usr/bin/env python3
"""Builds episodes/s08e02c/episode.json (John 3:1-21, 3:26-30, 4:3-26). Run from the repo root.
retakes.json: {"STILL": "motion text"} -> clip V-<still>r; selects.json: {"STILL": take}."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
HERE = 'episodes/s08e02c/'
def load(p, d=None): return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else d
A = load('episodes/s08e02a/episode.json'); P = load('episodes/s08e02b/episode.json')
C = {'JESUS': A['characters']['JESUS'], 'JOHN_B': A['characters']['JOHN_B'],
     'MOSES': load('episodes/s03e01a/episode.json')['characters']['MOSES'], 'JACOB_M': load('episodes/s02e03c/episode.json')['characters']['JACOB_M']}
C['NICO'] = {"name": "Nicodemus", "ref": "refs/REF-NICODEMUS.jpg", "voice": "bm_lewis -1",
 "desc": "Nicodemus, a dignified first-century Judean Jewish teacher of about sixty-five, tall and a little stooped, with olive-brown, finely lined skin, a long, learned, thoughtful face with a high forehead, a thin arched nose, deep-set hazel eyes and bushy grey eyebrows, a full, well-kept grey beard with a white streak at the chin, and grey hair under a plain dark-grey head cloth, wearing an ankle-length tunic of fine pale-grey wool with a wide wine-red sash, a long mantle of dark-green wool with tassels at its corners, and good leather sandals"}
C['SAMW'] = {"name": "the Samaritan woman", "ref": "refs/REF-SAMARITAN-WOMAN.jpg", "voice": "af_nicole",
 "desc": "the Samaritan woman, a mature adult woman of about thirty-eight with sun-browned olive skin, a strong, weary, intelligent face with high cheekbones, a firm jaw, fine lines at her mouth and beside her sharp dark-brown eyes, thick dark brows, and black hair with a first few grey threads pinned up under a head shawl of faded ochre-yellow linen, wearing an ankle-length long-sleeved dress of dull brick-red wool closed to the neck, with a dark-blue woven belt, and worn leather sandals; no jewelry"}
B = {k: A['blocks'][k] for k in ['NOHALO', 'FORMLESS', 'CROWD', 'JERUS', 'TEMPLE', 'ONE', 'TWO', 'THREE', 'HANDS', 'EMPTY', 'SHEETBG', 'JORDAN', 'VISION']}
B.update({k: P['blocks'][k] for k in ['NOPEOPLE', 'IMAGINED', 'MEMORY', 'GALILEE']})
B.update({
 'NIGHTST': "a narrow, steep lane of Jerusalem at night between plain walls of pale limestone, with a clear dark-blue sky above; no arches, no street lamps",
 'ROOF': "the flat, open roof of a plain limestone house in Jerusalem at night, with a low parapet wall round it, a woven mat on the floor and one small clay oil lamp; beyond the parapet only dark flat roofs and a clear night sky",
 'ROOFBG': "Behind there are only a low limestone parapet and the dark night sky, out of focus: no buildings, no moon, no writing",
 'LAMP': "one small clay oil lamp with a small steady flame",
 'ONLYJ': "Jesus is the only man in a cream mantle and the only one with short black hair",
 'JDIS': "disciples of John the Baptist, bearded young Jewish men in plain knee-length tunics of brown and grey wool with rope belts, their hair long and rough",
 'JFOLL': "the disciples of Jesus, bearded Galilean men in plain knee-length wool tunics and mantles of rust, dull green, wine-red and ochre",
 'WELL': "Jacob's well: a very old, low, round curb of worn grey stones, knee high, round a dark, narrow shaft hardly wider than a man's shoulders, standing in the open at a crossing of paths; no wooden frame, no posts, no beam, no windlass, no roof, no steps",
 'SITS': "He sits on the front of the low stone curb the way a man sits on a bench: his back to the dark opening, his knees toward us and both feet flat on the dusty ground OUTSIDE the well, never inside it",
 'VALLEY': "a wide, bright, green valley with fields of young grain between two high, bare, rounded mountains",
 'WELLBG': "Behind there are only pale fields and the foot of a bare mountain in hard noon light, out of focus: no buildings, no people, no trees",
 'SYCHAR': "Sychar, a small Samaritan village of low, flat-roofed houses of grey field stone and mud brick at the foot of a mountain; no domes, no arches, no towers",
 'GERIZIM': "Mount Gerizim: one high, broad, bare, rounded mountain of grey limestone with thin grass and nothing built on its top",
 'JAR': "a tall, plain, unglazed clay water jar with two handles",
 'ROPE': "a small folded leather bucket on a long coil of rope",
 'DISTANCE': "There is a respectful open space between the two of them and they do not touch",
 'SAMAR': "Samaritan villagers, bearded men and grown women with olive-brown skin in ankle-length tunics and dresses of ochre, brown, dull red and cream wool, the women with linen head shawls",
 'SERPENT': "one single snake made of dull bronze, fixed in two loose coils round the top of one tall, straight, plain wooden pole without any crosspiece",
 'NOCROSS': "No crosspiece, no cross shape and no writing anywhere",
 'NOONL': "hard, white noon sunlight with short, dark shadows",
})
stills = []; clips = []
ST = " Camera holds perfectly steady: no zoom, no pan, no pull-back. Keep the oil-painting look and the same faces and clothes. No new people or objects appear."
CALM = " Mantles and head cloths hang still. Mouths open only a little and no teeth show."
RET = load(HERE + 'retakes.json', {}); SEL = load(HERE + 'selects.json', {})
def S(i, v, tag, refs, prompt, motion, dur=6):
    refs = refs.split() if refs else []
    stills.append({"id": i, "verses": v, "tag": tag, "refs": refs, "prompt": prompt})
    if i in RET and RET[i] is None: return
    r = RET.get(i); n = 'r' if r else ''
    if isinstance(r, list): n = 'r' * len(r); r = r[-1]
    clips.append({"id": 'V-' + i + n, "from": i, "duration": dur, "prompt": "Animate this painting. " + (r or motion) + (CALM if refs else '') + ST})
def REF(i, k):
    stills.append({"id": i, "verses": "", "tag": "REF", "refs": [], "prompt": "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, the same person twice, plain warm-grey background, standing calmly with empty hands. {SHEETBG}." % k})
REF('REF-NICODEMUS', 'NICO'); REF('REF-SAMARITAN-WOMAN', 'SAMW')
exec(open(HERE + 'stills.py', encoding='utf-8').read())

SPK = {(3,2):'N', (3,3):'J', (3,4):'NN', (3,5):'J', (3,9):'N', (3,10):'JJ', (3,26):'D', (3,27):'B', (4,7):'J', (4,9):'WW', (4,10):'J', (4,11):'WW', (4,13):'J', (4,15):'W',
       (4,16):'J', (4,17):'WJ', (4,19):'WW', (4,21):'JJ', (4,25):'WW', (4,26):'J'}
NAME = {'N': 'NI', 'J': 'JS', 'D': 'DB', 'B': 'JB', 'W': 'SW'}
beats = []; cur = None; words = 0
for ch, a, z in ((3, 1, 21), (3, 26, 30), (4, 3, 26)):
    for v in range(a, z + 1):
        text = bsb.verse('JHN', ch, v); q = list(SPK.get((ch, v), '')); segs = []; buf = ''
        def flush(sp):
            global buf
            t = buf.strip(); buf = ''
            if t: segs.append({'sp': sp, 'text': t})
        for c in text:
            if c == '\u201c': flush('N'); assert q, (ch, v); cur = NAME[q.pop(0)]
            elif c == '\u201d': flush(cur); cur = None
            else: buf += c
        flush(cur or 'N'); assert not q, (ch, v, q)
        plain = re.sub(r'\s+', ' ', text.replace('\u201c', '').replace('\u201d', '')).strip()
        assert re.sub(r'\s+', '', ''.join(s['text'] for s in segs)) == re.sub(r'\s+', '', plain), (ch, v)
        b = {'id': 'b%d_%02d' % (ch, v), 'ref': {'book': 'JHN', 'ch': ch, 'v': [v, v]}, 'segs': segs}
        if text.rstrip('\u201d\u2019')[-1] in ',:': b['pause'] = 0.15
        beats.append(b); words += len(plain.split())
    assert cur is None or (ch, z) == (3, 30), (ch, z); cur = None      # John goes on speaking to 3:36, which is not in this unit
notes = [
 "Text: John 3:1-21, 3:26-30 and 4:3-26, exactly the verses listed in the spine, one beat per verse, every word spoken (%d words), cut from the BSB text by program with a check. Read verse by verse in the local snapshot; no slips found. John 3:22-25, 3:31-36 and 4:1-2 are not in this unit. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology." % words,
 "Speakers: N narrator, NI Nicodemus, JS Jesus, DB the disciples of John, JB John the Baptist (voice of s08e02a), SW the Samaritan woman. 3:10-21: whether Jesus's words to Nicodemus end at verse 15 or verse 21 is disputed; the BSB's quotation marks are followed, so he speaks to the end of verse 21.",
 "Still ids: E = John 3, F = John 4, then the verse number and a letter; clips are V-<still id> (r = retake). Tags: T from the text, I inferred, D dramatized, REF character sheet (not used in the film, no clip).",
 "Sheets: JESUS (s08e01a; the Gospels do not describe him: I), JOHN_B (s08e02a), MOSES (s03e01a) and JACOB_M (s02e03c), word for word. New: NICO and SAMW; their faces, ages and clothes are I. The woman is painted as a mature adult and always at a respectful distance from Jesus.",
 "3:2 the meeting place is not named: a roof at night is I (from 'at night' and the wind of 3:8). 3:4-5 birth is pictured by an old man's hand and a newborn's hand, water and formless light; what 'water and the Spirit' refers to is not decided. 3:8 the wind is seen only in what it moves. 3:13 no ascent or descent is pictured, only the open night sky. 3:14 the bronze snake on one plain pole (T, Numbers 21:9); 'lifted up' is not explained by a cross in the picture: nothing after this night has happened yet. 3:16-18 people of every kind in one light; nobody is shown condemned. 3:19-21 the light is formless; no face in it.",
 "3:26-30 'He is baptizing': John 4:2 says that his disciples did it, not Jesus himself, so the picture shows the crowd going to him and the disciples in the water. 3:29 bride and bridegroom are a village wedding at dusk.",
 "4:5-6 Jacob's well is a low stone curb in the open; the place is painted from the two mountains of the valley (I). 'About the sixth hour' is shown as noon (I: the usual Jewish count). 4:9 the hostility is only averted looks. 4:12 Jacob drinks from his well with sons and livestock (T). 4:14 the spring is a picture of the words. 4:18 the text does not say how five marriages ended (death or divorce) and the film does not judge: five men's shapes from behind in a fading memory, and her face. 4:20 Mount Gerizim is bare on top; its destroyed Samaritan temple is not mentioned in the text and not shown. 4:21-24 the Father is never pictured: only sky and light. 4:26 the unit ends on his words, before the disciples return (4:27, s08e02d).",
 "Narration is not generated in this unit; shots are laid at assembly."]
ep = {"id": "s08e02c", "title": "Baptism, Temptation, First Disciples, part 3 of 4: Nicodemus and the woman at the well", "passage": "John 3:1-21, 3:26-30, 4:3-26", "translation": "BSB", "takes": 3,
      "style": A['style'], "characters": C, "blocks": B, "voices": {"NI": "bm_lewis -1", "JS": "am_adam 1", "DB": "am_eric", "JB": "am_onyx", "SW": "af_nicole"},
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": SEL, "cues": {}, "card_title": "Living Water",
      "card_notes": ["Every spoken word is Scripture: John 3:1\u201321, 26\u201330 and 4:3\u201326.", "The imagery is artistic interpretation."], "notes": notes}
_r = {c['from'] for c in clips if c['id'].endswith('r')}; ep['clips'] = clips = [c for c in clips if c['id'].endswith('r') or c['from'] not in _r]      # a checked retake replaces the first take
tok = set(C) | set(B); ids = [s['id'] for s in stills]; assert len(ids) == len(set(ids))
for s in stills:
    for t in re.findall(r'\{([A-Z0-9_]+)\}', s['prompt']):
        assert t in tok, (s['id'], t)
        if s['tag'] != 'REF' and t in C: assert t in s['refs'], (s['id'], t)
    for r in s['refs']: assert '{%s}' % r in s['prompt'], (s['id'], r)
json.dump(ep, open(HERE + 'episode.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(stills), 'stills', len(clips), 'clips', words, 'words')
