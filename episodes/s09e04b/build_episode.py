#!/usr/bin/env python3
"""Builds episodes/s09e04b/episode.json (Acts 22-23). Run from the repo root.
Paul's speech in 22:3-21 retells Acts 7-9: it is carried mostly by pictures of s09e01e and s09e02a (list "reuse", fetched at assembly by pipeline/reuse.py)."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e04b'; a3 = L('s09e03a'); e7 = L('s09e01e'); c4 = L('s09e04c'); g5 = L('s09e01c'); sa = L('s09e02a')
C = {'PAUL': a3['characters']['PAUL'], 'SAUL_T': e7['characters']['SAUL_T'], 'GAMALIEL': g5['characters']['GAMALIEL'], 'ANANIAS_H': c4['characters']['ANANIAS_H'], 'FELIX': c4['characters']['FELIX'], 'JESUS': L('s08e01a')['characters']['JESUS']}
F4 = 'episodes/s09e04a/episode.json'
C['LYSIAS'] = L('s09e04a')['characters']['LYSIAS'] if os.path.exists(F4) and 'LYSIAS' in L('s09e04a')['characters'] else {"name": "Claudius Lysias the commander", "ref": "refs/REF-LYSIAS.jpg", "voice": "am_michael -1", "desc": "TEXT OF s09e04a: rebuild when that unit is pushed"}
C['NEPHEW'] = {"name": "the son of Paul's sister", "ref": "refs/REF-PAULS-NEPHEW.jpg", "voice": "am_liam 1",
 "desc": "the son of Paul's sister, a Jewish youth of about nineteen, slim and rather short, with olive skin, a narrow, eager face with joined black brows, a long, straight nose and quick dark-brown eyes, thick, short, straight black hair and the first thin black down on his upper lip and chin, wearing a knee-length tunic of dull sky-blue wool with a rope belt, a short brown mantle and leather sandals"}
B = {k: a3['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE', 'EMPTYH', 'GRAVE']}
B.update({"CHALL": e7['blocks']['CHALL'], "COUNCIL": e7['blocks']['COUNCIL'], "CHBG": e7['blocks']['CHBG'], "CAES": c4['blocks']['CAES'], "HALLC": c4['blocks']['HALLC'], "HBG": c4['blocks']['HBG'],
 "STAIRS": "the top of a broad flight of plain stone steps that leads up from the wide paved court of the temple in Jerusalem to one square doorway in a very high, plain wall of huge pale limestone blocks; no arches, no statues, no banners, no eagles",
 "STBG": "Behind there is only a very high, plain wall of huge pale limestone blocks in clear daylight, out of focus",
 "ROM": "Roman auxiliary soldiers, clean-shaven men in knee-length rust-brown and off-white wool tunics, plain shirts of dull iron mail, simple round iron helmets without any crest or plume and wide leather belts",
 "CENT": "a Roman centurion of about forty, a clean-shaven, broad-faced, bareheaded man with cropped black hair, a broken nose and a scar on his chin, in a knee-length off-white wool tunic, a shirt of dull iron mail and a dark-red cloak",
 "CROWDJ": "a dense crowd of Jewish men of every age, bearded, in tunics and tasselled mantles of brown, grey, ochre, dull green and dark blue, some with wound head cloths",
 "BROOM": "a high, bare room in the barracks with plain walls of large grey limestone blocks and a floor of stone slabs, in cold grey daylight; no windows, no statues, no banners, no pictures",
 "BRBG": "Behind there is only a plain wall of large grey limestone blocks in dim daylight, out of focus",
 "CELLN": "a small, bare cell in the barracks at night with plain walls of grey limestone blocks, a straw mat and a folded grey blanket on the floor, in deep blue shadow; no windows, no bars, no furniture",
 "CELLBG": "Behind there is only a plain wall of grey limestone blocks in deep blue shadow, out of focus",
 "LROOM": "the commander's room in the barracks, plain cream-plastered walls, a floor of stone slabs, one heavy wooden table and one plain wooden chair, in daylight from the left; no statues, no banners, no pictures, no writing",
 "LRBG": "Behind there is only a plain cream-plastered wall in soft daylight, out of focus",
 "CHAINS": "two plain iron chains hang from his wrists",
 "PHAR": "Pharisees, bearded Jewish men in dark brown, charcoal and dark-green tunics with long tasselled mantles and wound head cloths",
 "SADD": "Sadducees, bearded Jewish men in fine cream linen robes with coloured sashes and wound white turbans",
 "PLOT": "bearded, hard-faced Jewish men between twenty-five and forty in short brown, grey and black tunics and dark mantles",
 "PLAIN": "a wide, dark plain at night with a pale road running through it, low hills behind, under a deep blue sky with a few tiny stars; no buildings",
 "RIDERS": "Roman auxiliary horsemen in plain mail shirts, simple round iron helmets without crests and grey cloaks, on brown and black horses, without stirrups"})
VO = {"PL": "bm_george 1", "CR": "am_fenrir -1", "CE": "am_echo", "LY": C['LYSIAS'].get('voice') or "am_michael -1", "BY": "am_eric", "SC": "bm_lewis", "JS": "am_adam 1", "PT": "am_onyx -1", "NE": "am_liam 1", "FX": "bm_daniel"}
SP = {**{('ACT', 22, v): 'PL' for v in range(1, 22)}, ('ACT', 22, 22): 'CR', ('ACT', 22, 25): 'PL', ('ACT', 22, 26): 'CE', ('ACT', 22, 27): ['LY', 'PL'], ('ACT', 22, 28): ['LY', 'PL'],
      ('ACT', 23, 1): 'PL', ('ACT', 23, 3): 'PL', ('ACT', 23, 4): 'BY', ('ACT', 23, 5): 'PL', ('ACT', 23, 6): 'PL', ('ACT', 23, 9): 'SC', ('ACT', 23, 11): 'JS', ('ACT', 23, 14): 'PT', ('ACT', 23, 15): 'PT',
      ('ACT', 23, 17): 'PL', ('ACT', 23, 18): 'CE', ('ACT', 23, 19): 'LY', ('ACT', 23, 20): 'NE', ('ACT', 23, 21): 'NE', ('ACT', 23, 22): 'LY', ('ACT', 23, 23): 'LY', ('ACT', 23, 24): 'LY', ('ACT', 23, 35): 'FX'}
beats([('ACT', 22, 1, 30), ('ACT', 23, 1, 35)], SP)
for b in author._beats:                       # the letter (23:26-30) has no quotation marks in the BSB: it is read by the man who wrote it
    if b['id'] in [f'bact23_{v}' for v in range(26, 31)]:
        for s in b['segs']: s['sp'] = 'LY'
_reuse = []
def R(ch, v, unit, still, tag='T'):          # a picture (and its clip) of another unit; the take is read from that unit's selects on every rebuild
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if (r['ch'], r['v']) == (ch, v)); _reuse.append({"id": f"R{ch}x{v:02d}{'abcdef'[n]}", "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN.replace('exactly as it is painted.', 'exactly as it is painted, the sky too.') + " No one new enters from any side."; SHUT = " Lips stay closed; the faces stay as serious as they are painted, no one smiles."
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = ["Text: Acts 22:1-30 and 23:1-35, both chapters complete, one beat per verse, cut from the BSB by program (pipeline/author.py).",
 "Speakers: N narrator; PL Paul (also all he quotes in 22:7-21, the voice of Jesus and of Ananias included, because he is telling it); CR the crowd; CE the centurion; LY Claudius Lysias (also his letter, 23:26-30, which the BSB prints without quotation marks); BY those standing nearby (23:4); SC the scribes; JS the Lord (23:11); PT the men of the plot; NE Paul's nephew; FX Felix.",
 "REUSED ART: 22:4-21 retells Acts 7-9 and is carried mostly by pictures of s09e01e and s09e02a, and 23:6 borrows the open tomb of s08e08a ('reuse', id R<chapter>x<verse><letter>). Before generating and again before assembly run `python episodes/s09e04b/build_episode.py` once more (LYSIAS is read from s09e04a, ANANIAS_H and FELIX from s09e04c, the takes from the source units' selects), then `python pipeline/reuse.py episodes/s09e04b/episode.json` for assembly.",
 "Still ids: A = chapter 22, B = chapter 23, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred. Lean unit (budget): things and places have no clip.",
 "New sheet: REF-PAULS-NEPHEW (this unit only). His age is not given; 'young man' and 'took him by the hand' are painted as about nineteen (I).",
 "How 22:9 (the companions did not understand the voice) and 9:7 (they heard a sound) fit together is not discussed: both are spoken as written. 22:17-21 the trance: Jesus is painted as He looked after the resurrection, standing in pale light, without a halo. 23:11 the Lord stands beside Paul in the cell in the same way.",
 "22:24-25 no whip is raised and no blow is shown: Paul's hands are tied, then untied. 23:2 the hand is lifted, and Paul holds his cheek afterwards; the blow is not shown. 23:5 whether Paul spoke in irony or did not recognise the high priest is not decided.",
 "The opponents are told as written: the crowd, some members of the council and more than forty men of a plot, never a people as a whole; Paul, his nephew and the scribes who defend him (23:9) are Jews too. Pharisees and Sadducees are told apart only by dress (I).",
 "23:23 the numbers (200, 70, 200) are spoken and painted as one long, uncounted column. 23:24 'mounts': Paul rides a brown horse (I). Romans wear plain round helmets without crests; horses have no stirrups.",
 "The Hebrew speech of 22:2 is told and heard in English. Narration is not generated in this unit; shots are laid at assembly."]
STYLE = e7['style'].replace('olive and deep blue', 'olive and cream'); assert 'deep blue' not in STYLE      # 'deep blue' in the palette paints blue panels and sleeves into plain rooms
finish(ID, "Take Courage", "Acts 22-23", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 22 and 23, complete.", "The imagery is artistic interpretation."], STYLE)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(_reuse), 'reused pictures,', sum(1 for r in _reuse if r['clip']), 'with a clip', '| LYSIAS from s09e04a:', not C['LYSIAS']['desc'].startswith('TEXT OF'))
