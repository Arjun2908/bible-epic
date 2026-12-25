#!/usr/bin/env python3
"""Builds episodes/s02e06d/episode.json (Job 34-42, a paintings unit: no clips). Run from the repo root. JOB, JOB_A, ELIPHAZ, BILDAD, ZOPHAR and ELIHU are read from s02e06c word for word."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's02e06d'; 
try: c = L('s02e06c')
except OSError:
    c = L('s02e06a'); c['characters']['ELIHU'] = {"name": "Elihu", "ref": "refs/REF-ELIHU.jpg", "voice": "am_puck", "desc": "Elihu"}; print('WAITING for s02e06c (ELIHU): rebuild before generating him')
C = {k: c['characters'][k] for k in ['JOB', 'JOB_A', 'ELIPHAZ', 'BILDAD', 'ZOPHAR', 'ELIHU']}
C['JOB_OLD'] = {"name": "Job, old and full of years", "ref": "refs/REF-JOB-OLD.jpg", "voice": "",
  "desc": "Job as a very old man, the same man many years later, still tall but bent and thin, with a deeply wrinkled, calm, kind face, a strong hooked nose, deep-set dark-brown eyes and bushy white eyebrows, thick, curly snow-white hair to the ears and a full, square, snow-white beard, wearing an ankle-length robe of fine cream wool, a long sleeveless over-robe of deep russet wool with a woven ochre border, a wide leather belt and sandals"}
C['BEHEMOTH'] = {"name": "Behemoth", "ref": "refs/REF-BEHEMOTH.jpg", "voice": "",
  "desc": "Behemoth, one gigantic grass-eating beast with an immense, barrel-shaped body, a smooth, thick, wrinkled, grey-brown hide, a broad, heavy, blunt head without horns or tusks, small, calm, dark eyes, four short legs like pillars, and a very long, thick, stiff tail, as strong as the trunk of a cedar tree"}
C['LEVIATHAN'] = {"name": "Leviathan", "ref": "refs/REF-LEVIATHAN.jpg", "voice": "",
  "desc": "Leviathan, one gigantic creature of the sea with a very long, mighty body covered with rows of large, tightly closed, dark bronze-green scales like shields, a thick, strong neck, one long, broad head with great jaws ringed by terrible teeth, and eyes that shine red-gold like the first light of dawn, without wings and without horns"}
_a = L('s02e06a')['blocks']
B = {k: c['blocks'].get(k) or _a[k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE', 'ASHBG', 'WALLBG', 'UZ', 'ESTATE']}
B.update({
 "WHIRL": "one immense, towering whirlwind of dark blue-grey and golden cloud that turns from the earth up into the sky, lit from deep within by a calm, white-golden brightness; only cloud, wind and light: no figure, no face, no eye and no hand in it",
 "STORMBG": "Behind there is only a dark, blue-grey wall of storm cloud over an empty plain; no buildings, no other people",
 "FRIENDS": "three men in long robes",
 "BEFORE": "Painted as a vision of the beginning of the world",
})
VO = {"J": c['characters']['JOB']['voice'], "G": "bm_george -2", "EH": c['characters']['ELIHU']['voice']}
n = 0
def say(ch, x, y, who):      # selected verses of a speech: the opening quotation mark may stand in a verse that is left out
    global n
    for v in range(x, y + 1):
        t = bsb.verse('JOB', ch, v); n += len(t.split()); segs = []
        if isinstance(who, tuple):
            a, b = t.split(' “', 1); segs = [{"sp": who[0], "text": a}, {"sp": who[1], "text": b.replace('”', '').strip()}]
        else: segs = [{"sp": who, "text": t.replace('“', '').replace('”', '').strip()}]
        author._beats.append({"id": f"bjob{ch}_{v:02d}", "ref": {"book": 'JOB', "ch": ch, "v": [v, v]}, "segs": segs})
for a in [(34, 1, 1, 'N'), (34, 10, 10, 'EH'), (34, 12, 12, 'EH'), (36, 26, 30, 'EH'), (37, 5, 6, 'EH'), (37, 14, 14, 'EH'), (37, 22, 23, 'EH'),
          (38, 1, 1, 'N'), (38, 2, 12, 'G'), (38, 16, 17, 'G'), (38, 25, 27, 'G'), (38, 31, 32, 'G'), (38, 39, 41, 'G'), (39, 1, 1, 'G'), (39, 3, 4, 'G'), (39, 19, 22, 'G'), (39, 26, 28, 'G'),
          (40, 1, 1, 'N'), (40, 2, 2, 'G'), (40, 3, 3, 'N'), (40, 4, 5, 'J'), (40, 6, 6, 'N'), (40, 7, 8, 'G'), (40, 15, 19, 'G'), (40, 23, 23, 'G'), (41, 1, 1, 'G'), (41, 10, 11, 'G'), (41, 18, 20, 'G'), (41, 31, 34, 'G'),
          (42, 1, 1, 'N'), (42, 2, 6, 'J'), (42, 7, 7, ('N', 'G')), (42, 8, 8, 'G'), (42, 9, 17, 'N')]: say(*a)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = [
 "Text: selected, whole verses of Job 34 to 42; every word verbatim BSB, one beat per verse. Spoken: 34:1, 10, 12; 36:26-30; 37:5-6, 14, 22-23; 38:1-12, 16-17, 25-27, 31-32, 39-41; 39:1, 3-4, 19-22, 26-28; 40:1-8, 15-19, 23; 41:1, 10-11, 18-20, 31-34; 42:1-17 (complete). Left out: the rest of Elihu's speeches (34:2-9, 11, 13-37; 35; 36:1-25, 31-33; 37:1-4, 7-13, 15-21, 24), and of the LORD's (38:13-15, 18-24, 28-30, 33-38; 39:2, 5-18, 23-25, 29-30; 40:9-14, 20-22, 24; 41:2-9, 12-17, 21-30). Left-out verses are not shortened or summed up.",
 "Speakers: N narrator, EH Elihu, G the LORD (the voice of Genesis and Exodus), J Job.",
 "Still ids: A = 34, B = 36, C = 37, D = 38, E = 39, F = 40, G = 41, H = 42, then verse and letter. A paintings unit (art_mode): no clips; the camera moves carry the picture. Tags: T from the text, I inferred, D dramatized.",
 "The LORD answers out of the whirlwind (38:1): only storm, cloud and light, never a figure. The pictures of chapters 38 to 41 show what He speaks of.",
 "Behemoth and Leviathan are painted as the text describes them, without deciding whether a known animal is meant (I): Behemoth eats grass, is massive and has a tail like a cedar; Leviathan has closed rows of scales, eyes like dawn, fire and smoke from mouth and nostrils (41:18-20).",
 "42:7 only Eliphaz, Bildad and Zophar are rebuked; Elihu is not named there and is not shown after chapter 37. 42:6 'I despise myself' is spoken as written; the picture is a man bowed in the ashes in peace. 42:13 the text gives new children, and says nothing about their mother: she is not pictured. 42:16 the 140 years: Job as a very old man (sheet JOB_OLD, derived from REF-JOB). When Job lived is not given in the text; the placement is a logged decision.",
]
finish(ID, "Out of the Whirlwind", "Job 34-42", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Job 34 to 42.", "The imagery is artistic interpretation."], c['style'], 2)
cnt = {}
for s in author._stills:
    m = re.fullmatch(r'([A-H])(\d+)[a-z]', s['id'])
    if m: k = f"bjob{[34, 36, 37, 38, 39, 40, 41, 42]['ABCDEFGH'.index(m[1])]}_{m[2]}"; cnt[k] = cnt.get(k, 0) + 1
bad = set(cnt) - {b['id'] for b in author._beats}; assert not bad, bad
run = 0; pics = 0
for b in author._beats:
    t = sum(len(s['text'].split()) for s in b['segs']) * .42 + .9
    if cnt.get(b['id']): run, pics = t, cnt[b['id']]
    else: run += t
    if run / max(pics, 1) > 11.5: print('LONG', b['id'], round(run / max(pics, 1), 1))
