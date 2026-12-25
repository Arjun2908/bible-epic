#!/usr/bin/env python3
"""Builds episodes/s06e05b/episode.json (2 Kings 23-24, condensed; a paintings unit, no clips). Run from the repo root.
Borrowed pictures ("reuse"): lay the shots with pipeline/layreuse.sh, only after the last generate run."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e05b'; c6 = L('s05e06c'); a5 = L('s06e05a')
C = {'JOSIAH': a5['characters']['JOSIAH'], 'HILKIAH': a5['characters']['HILKIAH'], 'TEMPLE_P': c6['characters']['TEMPLE_P']}
def ch(k, name, ref, desc, voice=''): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
ch('NEBUCH', "Nebuchadnezzar king of Babylon", 'REF-NEBUCHADNEZZAR', "Nebuchadnezzar, the king of Babylon, a tall, massive, broad-shouldered Mesopotamian man of about thirty-five with light-brown skin, a square, hard face with a strong hooked nose, heavy black brows and cold, clever black eyes, thick black hair set in tight rows of curls down to his neck and a long, square-cut black beard in tight, even rows of curls, wearing a tall, plain, pointed cap of cream felt with one gold band, an ankle-length robe of deep blue wool covered with rows of small gold rosettes and edged with long dark-red fringes, a broad gold belt and leather sandals", "am_fenrir -2")
ch('JEHOIAKIM', "Jehoiakim king of Judah", 'REF-JEHOIAKIM', "Jehoiakim, a king of Judah, a heavy, soft-bodied man of about thirty with warm olive-brown skin, a round, fleshy face with full cheeks, a short, broad nose, narrow, scornful dark eyes and a thick lower lip, very short black hair and a short, thin, trimmed black beard along his heavy jaw, a broad gold band round his head, wearing an ankle-length robe of bright vermilion-red wool with a wide patterned yellow border, many rings and heavy gold arm bands", "am_adam -1")
ch('JEHOIACHIN', "Jehoiachin the young king of Judah", 'REF-JEHOIACHIN', "Jehoiachin, the king of Judah, a thin youth of eighteen with warm olive-brown skin, a narrow, still boyish face without any beard, frightened, large brown eyes, a small, straight nose and close-cropped black hair, a narrow gold band round his head that is a little too large for him, wearing an ankle-length robe of pale saffron-yellow linen with a dark-green border and a dark-green mantle", "am_puck 1")
ch('ZEDEK', "Zedekiah king of Judah", 'REF-ZEDEKIAH-KING', "Zedekiah, the last king of Judah, a short, slight man of twenty-one with narrow, hunched shoulders and warm olive-brown Near Eastern skin, a small, round face with a weak, receding chin, a large, curved nose, big ears and uneasy, very dark eyes, close-cropped, tightly curled black hair and only a thin black moustache and a little down on his chin, a narrow gold band round his head, wearing an ankle-length robe of dull violet wool with a grey border and a short grey shoulder cape", "am_echo")
ch('NECO', "Pharaoh Neco king of Egypt", 'REF-PHARAOH-NECO', "Pharaoh Neco, the king of Egypt, a lean, sinewy man of about forty-five with dark reddish-brown skin, a long, clean-shaven face with high cheekbones, thin lips and black-lined, watchful eyes, wearing the smooth, rounded blue war crown of Egypt with a small golden cobra at its front, a broad collar of blue and red beads, a pleated white linen kilt to the knees, a transparent white linen over-tunic and gold arm bands", "am_onyx")
B = {k: c6['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'PRIESTS', 'WALLED']}
B.update({k: L('s06e01f')['blocks'][k] for k in ['JERU', 'TCOURT', 'JUDAH']}); B['SHRINE'] = L('s06e01a')['blocks']['SHRINE']; B['HIGHP'] = a5['blocks']['HIGHP']; B['POLE'] = a5['blocks']['POLE']; B['BABYLON'] = L('s06e04a')['blocks']['BABYLON']
B.update({
 "ELDERSJ": "elders of Judah, bearded men between fifty and seventy with olive-brown skin in ankle-length wool robes of brown, ochre, dark green and grey-blue, with plain wound head cloths",
 "MENJ": "Judean workmen, strong bearded men with olive-brown skin in short, dusty wool tunics of cream, brown and grey",
 "GUARDJ": "soldiers of Judah, bearded men in knee-length brown wool tunics with plain leather corselets and simple, pointed bronze caps",
 "BABSOL": "Babylonian soldiers, men with light-brown skin and square, curled black beards in knee-length fringed tunics of dull red wool, wide leather belts, pointed bronze helmets and tall, plain, round-topped wicker shields, with spears",
 "BABOFF": "Babylonian officials, men with curled black beards in ankle-length fringed robes of dark blue and ochre with low round felt caps",
 "EGSOL": "Egyptian soldiers, lean, clean-shaven men with reddish-brown skin and short black hair in white linen kilts, with tall cowhide shields and spears",
 "EXILESJ": "captives of Judah, men, women and children with olive-brown skin in dusty wool clothes of brown, cream, grey-blue and dull red, with bundles on their backs",
 "CHARIOT": "a light, open war chariot with exactly two spoked wheels, drawn by two horses, in which one stands; not a wagon",
 "KIDRON": "the Kidron valley, a narrow, dry, stony valley with olive trees below the high city wall of pale golden limestone",
 "INNERP": "Indoors: smooth walls of dressed pale stone and dark cedar panels fill the whole background from edge to edge; no sky, no hills, no landscape",
 "ROOMBG": "Behind there is only a dark, plain wall, out of focus",

})
N, G, JO, MC = 'N', 'G', 'JO', 'MC'
VO = {"JO": C['JOSIAH'].get('voice') or a5['voices'].get('JO', 'am_michael -1'), "MC": "bm_lewis -1", "G": "bm_george -2"}
def beat(c, v, *sp):
    tx = bsb.verse('2KI', c, v); parts = [p.strip() for p in re.split('[“”]', tx) if p.strip()]; assert len(parts) == len(sp), (c, v, parts)
    author._beats.append({"id": f"b2ki{c}_{v:02d}", "ref": {"book": "2KI", "ch": c, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
PLAN = [(23, v, N) for v in (1, 2, 3, 4, 6, 10, 11, 14, 15, 16)] + [(23, 17, N, JO, N, MC), (23, 18, JO, N, JO, N), (23, 21, N, JO), (23, 22, N), (23, 23, N), (23, 25, N), (23, 26, N), (23, 27, N, G), (23, 29, N), (23, 30, N), (23, 34, N)] + [(24, v, N) for v in (1, 2, 3, 6, 10, 11, 12, 13, 14, 15, 17, 20)]
for c, v, *sp in PLAN: beat(c, v, *sp)
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
_reuse = []
def R(ref, unit, still, tag='I'):        # ref = chapter * 100 + verse
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still)
    k = sum(1 for r in _reuse if r['v'] == ref); _reuse.append({"id": f"R{ref}{'abcdef'[k]}", "v": ref, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": None, "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
exec(open(f'episodes/{ID}/pictures.py').read())
notes = ["Text (every verse whole, one beat per verse, cut from the BSB by program): 2 Kings " + '; '.join(f"{c}:" + ', '.join(str(p[1]) for p in PLAN if p[0] == c) for c in (23, 24)) + ". A condensed tier 2 unit without clips (paintings, moving camera).",
 "LEFT OUT: 23:5, 7-9, 12-13, 19-20 and 24 (more of the reform, among it the deaths of the priests of the high places, 23:20), 23:28, 31-33, 35-37 (regnal notices, the levy of Pharaoh Neco), 24:4-5, 7-9, 16, 18-19. 2 Chronicles 34-36 has more on Josiah's death (35:20-25) and is not told here.",
 "Speakers: N narrator, JO Josiah, MC the men of the city, G the LORD.",
 "Still ids: A = 2 Kings 23, B = 2 Kings 24, then verse and letter. BORROWED ART (ids R<chapter><verse><letter>) from s06e01a (the altar of Bethel and the man of God, 1 Kings 13). Tags: T from the text, I inferred, D dramatized.",
 "Sheets: JOSIAH and HILKIAH of s06e05a, TEMPLE_P of s05e06c. New: REF-NEBUCHADNEZZAR, REF-JEHOIAKIM, REF-JEHOIACHIN, REF-ZEDEKIAH-KING, REF-PHARAOH-NECO. Jehoahaz is seen only from behind. Looks are inferred; ages of the kings follow 23:36, 24:8 and 24:18.",
 "23:10 Topheth is shown only as a dead fire place that is being filled up, with no child in danger. 23:14 and 16: the bones are wrapped bundles, never seen. 23:29 the killing is spoken; the picture shows an empty chariot. The LORD (23:27) is voice only."]
finish(ID, "The Last Good King", "2 Kings 23–24 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from 2 Kings 23–24.", "The imagery is artistic interpretation."], c6['style'].replace('in the early Iron Age, about three thousand years ago', 'in the time of the kings, more than two thousand six hundred years ago'), takes=2)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
M = dict(A=23, B=24); bo = {r['id']: f"b2ki{r['v'] // 100}_{r['v'] % 100:02d}" for r in _reuse}
ids = {x['id'] for x in author._beats}; from collections import Counter
n = Counter(f"b2ki{M[s['id'][0]]}_{int(s['id'][1:3]):02d}" for s in J['stills'] if not s['id'].startswith('REF')) + Counter(bo.values())
print('no beat', set(n) - ids, '| no picture', sorted(ids - set(n)), '|', len(_reuse), 'borrowed')
print({x['id'][4:]: round(sum(len(s['text'].split()) for s in x['segs']) / max(n[x['id']], 1)) for x in author._beats})
lay = json.load(open(f'episodes/{ID}/layfix.json')) if os.path.exists(f'episodes/{ID}/layfix.json') else {}
json.dump({"letters": {k: f'b2ki{v}_' for k, v in M.items()}, "beat_of": bo, "cues": {"tension": ["B10a", "B12a"], "swell": ["A22a", "A23a"], "strike": "A29c", "resolve": "B20b"}, **lay}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
