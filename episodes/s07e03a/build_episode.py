#!/usr/bin/env python3
"""Builds episodes/s07e03a/episode.json (Ezra 1-4, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e03a'; i4 = L('s06e04a'); d = L('s07e02d')
C = {'CYRUS': i4['characters']['CYRUS']}
def ch(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
ch('ZERUB', "Zerubbabel", 'REF-ZERUBBABEL', "am_michael", "Zerubbabel son of Shealtiel, the leader of the returning Judeans, a strong, upright Judean man of about forty-five with olive-brown skin, a square, resolute face with a broad forehead, a straight nose and steady dark-brown eyes under thick straight brows, short, wavy black hair with grey at the temples and a full, squared black beard with a little grey, a plain narrow blue cloth band round his head, wearing a calf-length tunic of dark-blue wool with a wide brown leather belt, a sand-coloured wool mantle over one shoulder and sturdy leather sandals; no crown")
ch('JESHUA', "Jeshua the priest", 'REF-JESHUA-PRIEST', "bm_lewis", "Jeshua son of Jozadak, the high priest of the return, a tall, thin Judean man of about fifty-five with olive-brown skin, a long, gentle, hollow-cheeked face with a high forehead, a narrow, slightly bent nose and deep-set grey-brown eyes, a long, thin, grey beard, wearing an ankle-length long-sleeved tunic of plain white linen with a woven sash of blue, purple and scarlet, a wound turban of white linen, barefoot; no breastpiece, no ephod, no gold")
B = {k: d['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'RUIN']}
B.update({
 "BABYLON": "Babylon, an immense city of tan mud brick with straight, high, crenellated walls, one great square stepped tower and a broad brown river with date palms; no domes, no arches, no round columns",
 "BHALL": "a wide, cool palace hall with plain walls of glazed dark-blue and tan brick and square wooden pillars painted dull red; no arches, no writing, no pictures",
 "JUDEANS": "Judean exiles, men with olive-brown skin and dark or grey beards in calf-length wool tunics and mantles of brown, cream, ochre and faded blue, and women in ankle-length long-sleeved dresses of the same colours with plain head scarves",
 "PRIESTS": "Judean priests, bearded men in ankle-length tunics of plain white linen with woven sashes and white linen caps, barefoot",
 "VESSELS": "plain bowls, dishes and jugs of beaten gold and silver",
 "TRAIN": "a long caravan of Judean families with donkeys, camels and mules loaded with bundles, jars and rolled blankets",
 "RBG": "Behind there are only fallen blocks of pale grey-beige limestone and green weeds, out of focus",
 "ALTARE": "a large, square altar of rough, unhewn, newly set pale field stones with a clear, quiet fire on it",
 "FOUND": "a long, low, rectangular foundation of new, huge, squared, pale limestone blocks laid on bare ground among old ruins",
 "NEIGH": "four leaders of the neighbouring peoples, men between forty and sixty with light-brown skin, in ankle-length striped robes of dark green, rust and ochre with fringed hems and pointed felt caps",
 "OLDP": "very old Judean priests and family heads of about eighty with wrinkled olive-brown skin and long white beards, in plain white and grey robes, leaning on sticks",
})
N = 'N'; VO = {"CY": "bm_daniel -1", "PE": "am_echo", "EN": "bm_fable -1", "ZE": "am_michael"}
def beat(c, v, *sp):
    t = bsb.verse('EZR', c, v); parts = [p.strip() for p in re.split('[“”]', t) if p.strip()]; assert len(parts) == len(sp), (c, v, parts)
    author._beats.append({"id": f"bezr{c}_{v:02d}", "ref": {"book": "EZR", "ch": c, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
for c, v, *sp in [(1,1,N),(1,2,'CY'),(1,3,'CY'),(1,4,'CY'),(1,5,N),(1,6,N),(1,7,N),(1,8,N),(1,11,N),(2,1,N),(2,64,N),(2,68,N),(2,70,N),(3,1,N),(3,2,N),(3,3,N),(3,4,N),(3,7,N),(3,8,N),(3,10,N),(3,11,N,'PE',N),(3,12,N),(3,13,N),(4,1,N),(4,2,N,'EN'),(4,3,N,'ZE'),(4,4,N),(4,5,N),(4,24,N)]:
    beat(c, v, *sp)
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
exec(open(f'episodes/{ID}/pictures.py').read())
notes = ["Text (every verse whole, one beat per verse, cut from the BSB by program): Ezra 1:1-8, 11; 2:1, 64, 68, 70; 3:1-4, 7-8, 10-13; 4:1-5, 24. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 1:9-10 (the inventory), 2:2-63, 65-67 and 69 (the names, the servants, animals and gifts in numbers), 3:5-6 and 9, and 4:6-23: the letters under Xerxes and Artaxerxes tell later opposition, long after Darius; 4:24 takes up the thread of 4:5 again. The choice only shortens; it does not decide how the chapter orders its events.",
 "Speakers: N narrator, CY the proclamation of Cyrus, PE the singers, EN the neighbours, ZE Zerubbabel and the heads of the families.",
 "Still ids: A = Ezra 1, B = 2, D = 3, E = 4, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-ZERUBBABEL (ZERUB) and REF-JESHUA-PRIEST (JESHUA, in plain priest's linen, no breastpiece), both for Ezra 5-6, Haggai and Zechariah 3-4. CYRUS is the sheet of s06e04a. Sheshbazzar (1:8, 11) is only a man seen from behind: whether he is Zerubbabel is not decided.",
 "1:1 how the LORD stirred the spirit of Cyrus is not pictured as a figure or a light. 1:7 the vessels are plain gold and silver without pictures. 3:3 no slaughter is shown. 4:2 the neighbours are painted with dignity.",
 "Shots with autoshots.py (paintings mode)."]
finish(ID, "The Foundation Is Laid", "Ezra 1-4 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from Ezra 1–4.", "The imagery is artistic interpretation."], d['style'].replace('Babylon under the Medes and Persians', 'Babylon and Judah under the first Persian kings'), takes=2)
M = dict(A=1, B=2, D=3, E=4); ids = {x['id'] for x in author._beats}; have = {f"bezr{M[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in author._stills if not s['id'].startswith('REF')}
print('no beat', have - ids, '| no picture', sorted(ids - have))
json.dump({"letters": {k: f'bezr{v}_' for k, v in M.items()}, "cues": {"swell": ["D10a", "D11a"], "strike": None, "resolve": "D11a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
