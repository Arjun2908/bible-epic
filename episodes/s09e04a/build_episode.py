#!/usr/bin/env python3
"""Builds episodes/s09e04a/episode.json (Acts 19-21). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e04a'; a = L('s08e01a'); p3 = L('s09e03a'); b3 = L('s09e03b')
C = {'PAUL': p3['characters']['PAUL'], 'PHILIP_E': L('s09e01d')['characters']['PHILIP_E'], 'AGABUS': L('s09e02c')['characters']['AGABUS'], 'JAMES_B': L('s09e01a')['characters']['JAMES_B']}
C['DEMET'] = {"name": "Demetrius the silversmith", "ref": "refs/REF-DEMETRIUS.jpg", "voice": "bm_lewis -1", "desc": "Demetrius, a Greek silversmith of about fifty, stout and broad-shouldered, with tanned skin, a red, full, clean-shaven face, a double chin, a broken nose and shrewd light-brown eyes, short, curly iron-grey hair, wearing a knee-length tunic of dark-red wool, a brown leather craftsman's apron and a wide bronze armlet on the right arm"}
C['LYSIAS'] = {"name": "the commander of the Roman regiment", "ref": "refs/REF-LYSIAS.jpg", "voice": "bm_daniel -1", "desc": "the commander of the Roman regiment in Jerusalem, a tall, sinewy, sober officer of about forty-five with a clean-shaven, angular, sun-browned face, a long straight nose, thin lips and cool grey eyes, short-cropped dark-blond hair, bareheaded, wearing a plain, dull bronze breastplate over a knee-length off-white wool tunic, a dark-red wool cloak fastened on the right shoulder, a sheathed short sword at his belt and leather boots"}
B = {k: p3['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE', 'EMPTYH', 'SHIP', 'SYNP', 'SYNPBG', 'LISTEN', 'GRAVE']}
B.update({"HALLJ": b3['blocks']['HALL'], "ELDERSJ": b3['blocks']['ELDERS'],
 "EPHESUS": "Ephesus in the first century, a great harbour city of white and pale stone houses with low tiled roofs between two green hills, one broad, straight, paved street leading to a blue harbour, and a huge open-air theatre cut into the hillside; no domes, no towers, no crosses",
 "ESTREET": "a paved street in Ephesus between plain, two-storey houses of pale stone with tiled roofs, in clear daylight; no statues, no signs, no arches",
 "EBG": "Behind there is only a plain, pale stone house wall in daylight, out of focus",
 "LHALL": "a plain lecture hall with whitewashed walls, rows of stone benches and one low platform, in daylight from high square openings; no pictures, no statues, no writing",
 "EROOM": "a plain upper room in a house of Ephesus with walls of smooth ochre plaster, wooden ceiling beams and mats on the floor, in soft daylight; no pictures, no statues",
 "ERBG": "Behind there is only a smooth wall of plain ochre plaster, out of focus",
 "EPHES": "men and women of Ephesus, the men clean-shaven or with short beards, the women with pinned-up hair, in tunics and mantles of cream, ochre, green, dull blue and rose wool",
 "BELIEV": "believers of Ephesus, Greek and Jewish men and women of all ages, in plain tunics and mantles of cream, brown, green, grey and dull blue wool",
 "SCEVA": "itinerant Jewish exorcists, bearded men between twenty and forty-five in ankle-length robes of black, brown and dark yellow wool with wide sashes",
 "WORKSHOP": "a silversmith's workshop with soot-darkened plaster walls, heavy wooden benches and a small, low charcoal hearth; no glass, no paper, no modern tools",
 "SHRINE": "a small model of a columned temple of dull silver, no taller than a hand",
 "CRAFTS": "Greek craftsmen, sturdy, tanned men in knee-length tunics of brown, grey and ochre wool and leather aprons, clean-shaven or with short beards",
 "ARTEMP": "the temple of Artemis at Ephesus: one immense, rectangular, white marble temple with a forest of tall columns all round it and a low, plain gable roof, on a broad flight of steps in a green plain; no statues in sight, no domes, no crosses",
 "THEATRE": "the great open-air theatre of Ephesus: steep, curved rows of stone seats cut into a hillside, seen under a bright sky, with a flat, half-round paved floor below; no statues, no banners",
 "CLERK": "the city clerk of Ephesus, a dignified, slim Greek man of about sixty with a clean-shaven, long face, short white hair and a white wool mantle with a narrow blue border over a long white tunic",
 "ALEX": "Alexander, a Jewish man of about forty with a square brown beard, in a long dark-green tunic and a grey mantle",
 "COMPANIONS": "seven travelling companions of Paul, men between twenty-five and fifty: one in ochre, one in grey, one in dark green, one in brown, one in dull blue, one in cream and one in rust-red tunics, all with plain travelling mantles",
 "TROAS": "a crowded upper room at night with plain plaster walls and a wooden beamed ceiling, lit by many small open clay oil lamps on ledges; one square window opening without shutters or glass, black night outside; no pictures, no candles, no glass",
 "EUTY": "Eutychus, a youth of about seventeen with a round, tired face and tousled dark-brown hair, in a plain, knee-length tunic of light-blue wool",
 "ELDERSE": "elders of the church at Ephesus, about ten men between forty and seventy, some Greek and some Jewish, most with short beards, in plain long tunics and mantles of cream, brown, green, grey and dull blue wool",
 "SHORE": "a wide, flat shore near Miletus with dry grass, a few low green trees and a calm, blue sea under a pale sky; no buildings",
 "SHOREBG": "Behind there are only dry grass and a calm blue sea under a pale sky, out of focus",
 "BEACH": "a long, pale sandy beach at Tyre beside a calm, green-blue sea, in clear morning light; no buildings, no towers",
 "FAMT": "about thirty disciples of Tyre, men, women and children, in plain tunics and mantles of brown, blue, ochre and cream wool",
 "PHOUSE": "the main room of a house in Caesarea with plain, whitewashed walls, a low table and mats on a stone floor, in soft daylight from an open doorway; no pictures, no writing",
 "PHBG": "Behind there is only a plain whitewashed wall in soft daylight, out of focus",
 "MNASON": "Mnason, an old Cypriot disciple with a wrinkled, friendly face, a bald head and a short white beard, in a long tunic of sand-coloured wool",
 "TCOURT": "a wide, paved outer court of the temple in Jerusalem, open to the sky, with long colonnades of plain square white limestone pillars; no statues, no domes, no crosses, no writing",
 "TCBG": "Behind there are only plain square pillars of white limestone in daylight, out of focus",
 "MOB": "an angry crowd of men in long tunics and mantles of brown, grey, ochre and dull blue wool",
 "FORT": "the fortress beside the temple in Jerusalem: a high, plain wall of huge pale stone blocks with a wide, open stone stairway leading up to one square gate; no flags, no towers with pointed roofs",
 "FORTBG": "Behind there is only a high, plain wall of huge pale stone blocks, out of focus",
 "RSOLD": "Roman soldiers, clean-shaven men in off-white wool tunics, plain shirts of dull iron mail and simple round iron helmets without any crest or plume, with plain oval brown shields; no eagles, no banners",
 "UNHURT": "No blood, no wounds and no blow is seen"})
VO = {"PL": "bm_george 1", "DI": "am_michael", "EX": "bm_fable 1", "ES": "bm_fable -4", "DE": "bm_lewis -1", "CR": "am_eric", "CL": "bm_lewis 1", "AG": "bm_daniel", "EL": "bm_daniel", "LY": "bm_daniel -1"}
A = lambda c, x, y, s: {('ACT', c, v): s for v in range(x, y + 1)}
SP = {('ACT', 19, 2): ['PL', 'DI', 'DI'], ('ACT', 19, 3): ['PL', 'DI'], ('ACT', 19, 4): 'PL', ('ACT', 19, 13): 'EX', ('ACT', 19, 15): 'ES', ('ACT', 19, 21): 'PL', **A(19, 25, 27, 'DE'), ('ACT', 19, 28): 'CR', ('ACT', 19, 34): 'CR', **A(19, 35, 40, 'CL'),
 ('ACT', 20, 10): 'PL', **A(20, 18, 35, 'PL'), ('ACT', 21, 11): 'AG', ('ACT', 21, 13): 'PL', ('ACT', 21, 14): 'DI', **A(21, 20, 25, 'EL'), ('ACT', 21, 28): 'CR', ('ACT', 21, 36): 'CR', ('ACT', 21, 37): ['PL', 'LY'], ('ACT', 21, 38): 'LY', ('ACT', 21, 39): 'PL'}
beats([('ACT', 19, 1, 41), ('ACT', 20, 1, 38), ('ACT', 21, 1, 40)], SP)
for b in author._beats:      # 19:15 is misprinted in the BSB snapshot ('responded them'): the word 'them' is left out, never corrected
    if b['id'] == 'bact19_15': s = b['segs'][0]; assert s['text'].endswith(' them,'), s; s['text'] = s['text'][:-len(' them,')]
_reuse = []
def R(v, unit, still, tag='T'):       # a picture (and its clip) already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['v'] == v); _reuse.append({"id": f"R{v}{'abcdef'[n]}", "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
SHUT = " Lips stay closed; the faces stay as they are painted, no one smiles."
FR = FROZEN + " No one new enters from any side and no new thing appears."
def V(i, prompt, motion, tag='T'): S(i, prompt, motion + FR, tag)
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = ["Text: Acts 19, 20 and 21 complete, one beat per verse, cut from the BSB by program, every word spoken except one: 19:15 prints 'responded them' in the local snapshot, a misprint; the word 'them' is left out there. 21:40 ends with a colon: Paul's speech follows in the next unit. Speakers: N narrator (also for 'we'), PL Paul, DI disciples, EX the exorcists, ES the evil spirit, DE Demetrius, CR the crowd, CL the city clerk, AG Agabus, EL the elders in Jerusalem, LY the commander.",
 "Still ids: A = Acts 19, B = Acts 20, C = Acts 21, then verse and letter; clips are V-<still id>. Pictures without a clip are held with a slow move at assembly. Entries in 'reuse' are borrowed from banked units. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-DEMETRIUS (this unit only) and REF-LYSIAS (the commander, named Claudius Lysias in 23:26; reuse in Acts 22-24). The companions of 20:4 are described, not named in the picture. The 'we' of 20:5 is not explained and no Luke is shown; Timothy is not singled out because his sheet belongs to s09e03c.",
 "19:6 tongues and prophecy are open hands and lifted faces, no light and no flame. 19:12 only cloths laid on a sick woman. 19:13-16 the possessed man is an ordinary man, no figure of a spirit; the fight is an overturned bench and running men far off; 'naked and wounded' is spoken, not shown: they run wrapped in torn cloaks, no wounds. 19:19 the burned books are scrolls without visible writing.",
 "19:24-35 the goddess is not pictured: only little silver temples and the great temple outside. 19:33 what Alexander wanted to say is not told. 20:9-12 the fall is an empty window and lamps; whether Eutychus was dead or only seemed so follows the text word for word (20:9 'picked up dead', 20:10 'still alive'). 20:28 'His own blood' is spoken as printed, with no picture of blood.",
 "20:3, 20:19, 21:27-36: the people who oppose Paul are 'some Jews from the province of Asia' and an excited crowd; Paul, James, the elders and thousands of believers in the same chapter are Jews too (21:20), and the pictures give no one a mark or a caricature. 21:30-32 the beating is a closing ring of backs and raised empty fists, no blow and no wound. 21:33 two chains (T).",
 "21:9 the four daughters are grown women. 21:11 Agabus binds his own feet and hands (T). 21:24 the shaving of heads is shown as hair on the floor and four men with head cloths (I).",
 "BUDGET: written 25 Dec 2026 while the $20,000 stop was nearly reached; nothing is generated yet. Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "Ephesus, Miletus, Jerusalem", "Acts 19-21", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 19 to 21, complete except one word of 19:15.", "The imagery is artistic interpretation."], a['style'])
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(_reuse), 'reused pictures')
