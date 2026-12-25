#!/usr/bin/env python3
"""Builds episodes/s03e05d/episode.json (Numbers 16-20, condensed). Run from the repo root. Lite unit: 720p clips. Shared people and blocks are read word for word from s03e04a, s03e04c, s03e04d, s03e05a and s03e05c."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e05d'; t = L('s03e04a'); p = L('s03e04c'); n5 = L('s03e05a'); w = L('s03e05c')
C = {k: w['characters'][k] for k in ['MOSES', 'AARON', 'MIRIAM', 'TABT']}
C['AARON_P'] = t['characters']['AARON_P']; C['BRA'] = t['characters']['BRA']; C['ARK'] = t['characters']['ARK']; C['ELEAZAR'] = p['characters']['ELEAZAR']
C['AARON_L'] = L('s03e04d')['characters']['AARON_L']
C['KORAH'] = {"name": "Korah", "ref": "refs/REF-KORAH.jpg", "voice": "bm_fable -1",
  "desc": "Korah, a Levite leader of about fifty-five, tall, handsome and proud, with warm olive-brown skin, a long, clever face with a high, smooth forehead, a thin, hooked nose, heavy-lidded dark eyes and a full lower lip, sleek, black hair with two broad grey streaks combed back to his neck and a long, carefully combed, black-and-grey beard cut straight at the bottom, wearing an ankle-length long-sleeved robe of fine cream wool with a broad dark-grey woven belt, a violet-blue wool mantle over both shoulders and leather sandals"}
C['DATHAN'] = {"name": "Dathan", "ref": "refs/REF-DATHAN.jpg", "voice": "am_liam -1",
  "desc": "Dathan, a Reubenite of about fifty, big, thick-necked and heavy, with sun-reddened olive skin, a broad, coarse, angry face with a flat nose and small dark eyes, a bald crown with short dark hair at the sides and a wide, bushy, rust-brown beard, wearing a knee-length tunic of dark-red wool with a wide leather belt and leather sandals"}
C['ABIRAM'] = {"name": "Abiram", "ref": "refs/REF-ABIRAM.jpg", "voice": "",
  "desc": "Abiram, a Reubenite of about forty-five, the brother of Dathan, lean and sinewy, with sun-reddened olive skin, a hollow-cheeked, bitter face with a flat, once-broken nose and small dark eyes, shaggy, rust-brown hair to his ears and a short, rough, rust-brown beard, wearing a knee-length tunic of moss-green wool with a rope belt and leather sandals"}
C['ELEAZAR_H'] = {"name": "Eleazar in the high priest's garments", "ref": "refs/REF-ELEAZAR-HIGH-PRIEST.jpg", "voice": "",
  "desc": C['ELEAZAR']['desc'].split(', wearing')[0] + ', now ' + C['AARON_P']['desc'][C['AARON_P']['desc'].index('in the holy garments'):]}
B = {k: w['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'HEBREWS', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'SHEETBG', 'NOSMILE', 'TENTM', 'LEV', 'LEADERS', 'MEN', 'CAMP', 'CAMPBG', 'PLAINBG', 'GLORY', 'ELDERS', 'GRAVE']}
B.update({k: t['blocks'][k] for k in ['MOSTHOLY', 'COURTBG']}); B['COURT'] = p['blocks']['COURT']
B.update({
 "PANS": "shallow bronze fire pans with straight handles, with glowing coals and thin smoke in them",
 "PAN": "one shallow bronze fire pan with a straight handle, with glowing coals and thin white smoke in it",
 "TENTR": "two large, low tents of dark-brown goat-hair cloth that stand alone on a flat, empty plain of pale, stony ground",
 "ZIN": "the Wilderness of Zin: a wide, burnt, yellow-grey desert of bare rock and cracked, dry ground without a tree or a bush, under a hazy, white-hot sky",
 "ROCK": "one single, huge, bare, rounded, grey-brown rock, as high as a house, alone on the dry ground",
 "EDOM": "a large army of Edom, dark-bearded men with red-brown skin in knee-length tunics of dark-red and brown wool, with bronze-headed spears and round hide shields, without helmets and without metal armour",
 "HOR": "Mount Hor, a high, bare, lonely mountain of red-brown rock above a wide desert",
 "TOP": "on the bare, flat, rocky top of a high mountain, with only sky and far, hazy desert all round; no trees, no buildings",
 "TENTBG": "Behind there is only the plain brown leather side of a large tent, out of focus",
})
VO = {"KO": C['KORAH']['voice'], "MO": "bm_daniel -1", "DA": C['DATHAN']['voice'], "G": "bm_george -2", "PE": "am_echo", "ME": "am_eric", "ED": "am_onyx -2"}
n = 0
def say(ch, v, who=None, open_=False):      # words inside the double quotation marks go to who; open_ = the quotation was opened in an earlier (perhaps left out) verse
    global n
    t_ = bsb.verse('NUM', ch, v); segs = []; inq = open_
    for part in re.split('([“”])', t_):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip():
            assert who or not inq, (ch, v); segs.append({"sp": who if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bnum{ch}_{v:02d}", "ref": {"book": 'NUM', "ch": ch, "v": [v, v]}, "segs": segs})
for a in [(16, 1), (16, 2), (16, 3, 'KO'), (16, 4), (16, 5, 'MO'), (16, 6, 'MO', 1), (16, 7, 'MO', 1), (16, 12, 'DA'), (16, 13, 'DA', 1), (16, 18), (16, 19), (16, 20), (16, 21, 'G'), (16, 22, 'MO'),
          (16, 23), (16, 24, 'G'), (16, 27), (16, 28, 'MO'), (16, 29, 'MO', 1), (16, 30, 'MO', 1), (16, 31), (16, 32), (16, 33), (16, 34, 'PE'), (16, 35), (16, 41, 'PE'), (16, 42), (16, 46, 'MO'), (16, 47), (16, 48),
          (17, 1), (17, 2, 'G'), (17, 5, 'G', 1), (17, 7), (17, 8), (17, 10, 'G'), (18, 20, 'G'), (19, 1), (19, 2, 'G'), (19, 9, 'G', 1),
          (20, 1), (20, 2), (20, 3, 'PE'), (20, 5, 'PE', 1), (20, 6), (20, 7), (20, 8, 'G'), (20, 10, 'MO'), (20, 11), (20, 12, 'G'), (20, 14, 'ME'), (20, 17, 'ME', 1), (20, 18, 'ED'), (20, 21), (20, 22),
          (20, 23), (20, 24, 'G'), (20, 25, 'G', 1), (20, 26, 'G', 1), (20, 27), (20, 28), (20, 29)]: say(*a)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people'}
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
SHUT = " All lips stay closed; nobody smiles."
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = [
 "Text: selected, whole verses of Numbers 16 to 20; every word verbatim BSB, one beat per verse. Left out: 16:8-11, 14-17, 25-26, 36-40, 43-45, 49-50; 17:3-4, 6, 9, 11-13; 18 except verse 20; 19 except 1, 2 and 9; 20:4, 9, 13, 15-16, 19-20. Nothing is summed up. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, KO Korah for those who came together against Moses and Aaron (16:3 says 'they'), MO Moses (also 16:22, said by both), DA Dathan for the two brothers (16:12-13), PE the people, G the LORD, ME the messengers to Edom, ED the king of Edom.",
 "Still ids: A = chapter 16, B = 17, C = 18, D = 19, E = 20, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-KORAH, REF-DATHAN, REF-ABIRAM (this chapter only) and REF-ELEAZAR-HIGH-PRIEST (Eleazar in his father's garments, from Numbers 20:28 on; Joshua 14-24 reuses him). Their looks are I.",
 "16:31-33 the earth opens: tents, goods and ground go down; no falling or dying person is shown, and no child in danger. 16:35 the fire is a great light; afterwards only the bronze censers lie on the ground. 16:47-48 the plague: people lie under blankets as if asleep; no bodies, no disease on the skin.",
 "The glory of the LORD (16:19, 42; 20:6) is cloud and light without a shape. 17:8 one staff blossoms among the dry ones; the twelve are not all shown in one picture.",
 "20:1 'In the first month': the text does not name the year; 33:38 dates Aaron's death to the fortieth year. The people of chapter 20 are painted with the same sheets as before (I). Miriam's burial is a heap of stones. 20:8-11 the LORD said to speak to the rock; Moses strikes it twice: painted so, and why this kept him out of the land is only said in the words of verse 12.",
 "20:26-28 Aaron's death: he sits and lies down in white linen (I); the last picture of him is a cloth-covered resting place of stones.",
]
finish(ID, "Korah's Rebellion, the Waters of Meribah", 'Numbers 16-20', C, B, VO, NOTES, ['Every spoken word is Scripture: selected verses of Numbers 16 to 20.', 'The imagery is artistic interpretation.'], w['style'], 2)
cnt = {}
for s in author._stills:
    m = re.fullmatch(r'([A-E])(\d+)[a-z]', s['id'])
    if m: k = f"bnum{'ABCDE'.index(m[1]) + 16}_{m[2]}"; cnt[k] = cnt.get(k, 0) + 1
bad = set(cnt) - {b['id'] for b in author._beats}; assert not bad, bad
run = 0; pics = 0
for b in author._beats:
    d = sum(len(s['text'].split()) for s in b['segs']) * .42 + .9
    if cnt.get(b['id']): run, pics = d, cnt[b['id']]
    else: run += d
    if run / max(pics, 1) > 14: print('LONG', b['id'], round(run / max(pics, 1), 1))
