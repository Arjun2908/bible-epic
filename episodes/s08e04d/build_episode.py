"""Builds episodes/s08e04d/episode.json (John 5:1-18, 6:24-40, 6:60-69; Matthew 15:21-31). Run from the repo root. Keeps `selects` of an existing file."""
import json, os, re, sys
sys.path.insert(0, 'pipeline'); import bsb
ID = 's08e04d'; path = f'episodes/{ID}/episode.json'; old = json.load(open(path)) if os.path.exists(path) else {}
def ep(i): return json.load(open(f'episodes/{i}/episode.json'))
F3, F2, F1 = ep('s08e03b'), ep('s08e02d'), ep('s08e01a')
C = {k: F3['characters'][k] for k in ('JESUS', 'PETER', 'ANDREW', 'JOHN_Z', 'JAMES_Z', 'PHILIP', 'THOMAS', 'JUDAS_I')}
C['INVALID'] = {"name": "the healed man of Bethesda", "ref": "refs/REF-MAN-BETHESDA.jpg", "desc": "a Jewish man of about fifty-five with olive-brown, weathered skin, gaunt and thin, with a long, hollow-cheeked, tired face, a large nose, deep-set brown eyes, a bald forehead with long, thin grey hair at the sides and a rough, uneven grey beard, wearing a shabby, patched, knee-length tunic of faded rust-red wool with a frayed rope belt, barefoot"}
C['CANAAN'] = {"name": "the Canaanite woman", "ref": "refs/REF-CANAANITE-WOMAN.jpg", "desc": "a mature Canaanite woman of about thirty-eight with light olive skin, a strong, broad face with high cheekbones, a firm jaw, fine lines round tired dark-brown eyes and thick dark brows, black hair pinned up under a head shawl of tan-yellow wool, wearing an ankle-length long-sleeved dress of dull plum-coloured wool with a plain grey woven belt and simple leather sandals"}
B = {k: F2['blocks'][k] for k in ('HANDS', 'ONE', 'TWO', 'THREE', 'NOHALO', 'IMAGINED', 'MEMORY', 'NOWRITE', 'CAPER', 'SYNC', 'SYNCBG', 'SYNMEN', 'CROWDG', 'LAKE', 'LAKEBG', 'BOAT', 'EMPTY', 'JFOLL')}
B['TEMPLE'] = F1['blocks']['TEMPLE']; B['COURTBG'] = F1['blocks']['COURTBG']; B['SHEETBG'] = F1['blocks']['SHEETBG']
B.update({
 "ONLYJ": "Jesus is the only man in a cream mantle",
 "POOL": "the pool of Bethesda in Jerusalem: a large, deep, square-cut pool of dark, still water sunk in stone, with broad stone steps going down to it, and round it long, roofed walkways, open toward the water, with rows of plain, square, pale limestone pillars; no arches, no domes, no statues",
 "POOLBG": "Behind there are only plain square pillars of pale limestone in shade, out of focus: no arches, no statues, no writing",
 "SICK": "poor, sick and lame Jewish men and women of all ages in worn brown and grey wool clothes, lying and sitting on thin straw mats",
 "MAT": "a thin, narrow, worn mat of woven straw",
 "ELDERS": "three Jewish leaders of Jerusalem, dignified, serious men of about sixty with natural faces and long, well-combed grey beards, in long tunics of dark grey and brown wool and dark-blue tasselled mantles",
 "JERUS": "Jerusalem in the first century: a walled city of pale limestone with crowded flat-roofed houses on hills, and above them the tall, plain, square white temple with gold trim in its wide walled courts; no domes, no towers with pointed roofs, no crosses",
 "MANNA": "tiny white flakes like frost lying thinly on the bare ground",
 "TYRE": "the hill country behind the coast of Tyre: rocky green hills with pine trees and terraced olive groves, and far below a deep-blue sea",
 "TYREBG": "Behind there are only rocky green hills and a strip of deep-blue sea far off, out of focus: no buildings, no other people",
 "GIRL": "a Canaanite girl of about ten with light olive skin and dark plaited hair, in an ankle-length, long-sleeved dress of undyed cream wool",
 "CROOM": "inside a small, plain house of rough field stone: an earth floor, a low ceiling of wooden beams, one small clay oil lamp and a woven mat; no pictures, no writing",
 "MBG": "Behind there is only a green hillside and a strip of pale-blue lake far off, out of focus: no buildings",
 "HILL": "the high, bare, grassy top of a hill above the Sea of Galilee, the wide blue lake far below",
 "GRAVE": "Every face is serious; every mouth is closed; nobody smiles and nobody looks at the viewer",
 "EMPTYH": "Every person has empty hands: no sticks, no tools, no jars, no stones"})
STYLE = F1['style']; assert 'no person and no thing is added' in STYLE
VO = {"JS": "am_adam 1", "IV": "am_echo -2", "JW": "bm_daniel -1", "CR": "am_eric", "DI": "am_liam", "PT": "am_onyx 1", "CW": "af_sarah"}
# ---------- text: narrator outside the double quotation marks, speakers inside, every word spoken
SP = {('JHN',5,6):'JS',('JHN',5,7):'IV IV',('JHN',5,8):'JS',('JHN',5,10):'JW',('JHN',5,11):'IV',('JHN',5,12):'JW',('JHN',5,14):'JS',('JHN',5,17):'JS',
 ('JHN',6,25):'CR',('JHN',6,26):'JS',('JHN',6,28):'CR',('JHN',6,29):'JS',('JHN',6,30):'CR',('JHN',6,32):'JS',('JHN',6,34):'CR CR',('JHN',6,35):'JS',
 ('JHN',6,60):'DI',('JHN',6,61):'JS',('JHN',6,65):'JS',('JHN',6,67):'JS',('JHN',6,68):'PT',
 ('MAT',15,22):'CW',('MAT',15,23):'DI',('MAT',15,24):'JS',('MAT',15,25):'CW',('MAT',15,26):'JS',('MAT',15,27):'CW CW',('MAT',15,28):'JS JS'}
beats, cur, said = [], None, 0
for bk, ch, a, z in (('JHN',5,1,18),('JHN',6,24,40),('JHN',6,60,69),('MAT',15,21,31)):
    for v in range(a, z + 1):
        if (bk, ch, v) == ('JHN', 5, 4): continue      # not in the BSB main text
        t = bsb.verse(bk, ch, v); segs = []; q = SP.get((bk, ch, v), '').split()
        for part in re.split('([“”])', t):
            if part == '“': assert cur is None, (ch, v); cur = q.pop(0)
            elif part == '”': assert cur, (ch, v); cur = None
            elif part.strip(): segs.append({"sp": cur or 'N', "text": part.strip()}); said += len(part.split())
        assert not q, (ch, v, q); assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', t).split(), (ch, v)
        beats.append({"id": f"{bk.lower()}{ch}_{v:02d}", "ref": {"book": bk, "ch": ch, "v": [v, v]}, "segs": segs})
    assert cur is None
print(len(beats), 'beats', said, 'words')
# ---------- pictures
stills, clips = [], []
T = " Camera holds perfectly steady: no zoom, no push-in, no pull-back. Keep the oil-painting look and the same faces. No new people or objects appear."
CAPE = " His cream mantle hangs still against his body."
LIPS = " The lips barely part: no mouth opens wide and no teeth show."
SHUT = " Lips stay closed; the face stays as serious as it is painted, with no smile."
KEEP = " Everyone else stays exactly in place."
STILL = "A still life: nothing moves. The whole picture is a still painting and does not change at all from the first frame to the last."
REST = " Everything else in the picture is a still painting and stays exactly as it is painted."
def S(i, tag, prompt, motion, dur=6):
    refs = [k for k in C if '{' + k + '}' in prompt]
    stills.append({"id": i, "tag": tag, "refs": refs, "prompt": prompt}); clips.append({"id": 'V-' + i, "from": i, "duration": dur, "prompt": 'Animate this painting. ' + motion + T})
def SHEET(i, key, extra):
    stills.append({"id": i, "tag": "REF", "refs": [], "prompt": "Character reference sheet of {" + key + "}: full-body front view standing and a head-and-shoulders portrait side by side, plain warm-grey background. " + extra + " One person only, shown twice, empty hands. {SHEETBG}."})
SHEET('REF-MAN-BETHESDA', 'INVALID', 'He is clearly an ageing man, thin and worn by long illness.')
SHEET('REF-CANAANITE-WOMAN', 'CANAAN', 'She is clearly a mature adult woman, not a girl.')
exec(open(f'episodes/{ID}/pictures.py').read())
if os.path.exists(f'episodes/{ID}/fixes.py'): exec(open(f'episodes/{ID}/fixes.py').read())
NOTES = [
 "Text: John 5:1-18, 6:24-40, 6:60-69 and Matthew 15:21-31 exactly as listed in the spine, every word spoken, one beat per verse, cut from the BSB text by program with a check. John 5:4 (the angel stirring the water) is not in the BSB main text and is not spoken or pictured; 5:7 'when the water is stirred' is spoken as written. Not in this unit: 6:41-59 and 6:70-71; the end card names the verses. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology; the feast of 5:1 is unnamed in the text and stays unnamed. Speakers: N narrator, JS Jesus, IV the healed man, JW the leaders of 5:10-12, CR the crowd, DI disciples, PT Peter, CW the Canaanite woman.",
 "Still ids: A = John 5, B = John 6, C = Matthew 15, then verse and letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized. The file is built by build_episode.py and pictures.py.",
 "New sheets: REF-MAN-BETHESDA (INVALID) and REF-CANAANITE-WOMAN (CANAAN), both only in this unit; their looks are I. JESUS (s08e01a) and the disciples (s08e02b, s08e03b) word for word. The Gospels describe none of them.",
 "John's 'the Jews' in 5:10-18 are leaders in Jerusalem disputing with a fellow Jew: they are painted as dignified men with natural faces, never as caricatures, and Jesus, his disciples, the healed man and the crowds are Jews like them. 5:16-18: no violence is shown.",
 "5:2 the pool has five covered colonnades: four sides and one across the middle is the reading of the excavated site (I); not every picture shows all five. 5:14 Jesus's warning is spoken as written; whether the illness came from a sin is not decided.",
 "6:26-40 are set in the synagogue at Capernaum (6:59, not spoken here). 6:31 the manna is painted as white flakes. 6:33, 6:38, 6:62: coming down from and ascending to heaven are shown only as sky and light, no figure. 6:39-40 the last day is people standing in dawn light, no graves and no judgment scene. 6:64 Judas is one ordinary man among the others.",
 "Matthew 15:21-28: the silence and the hard sentence are spoken as written and not explained; Jesus's face is grave, not harsh. The house dogs are small household dogs (I). The daughter is a girl of about ten (I: no age is given), always clothed, shown restless and then calm; no demon is pictured. 15:29-31 the mountain is not identified.",
 "Narration is not generated in this unit; shots are laid at assembly."]
ids = [s['id'] for s in stills]; assert len(set(ids)) == len(ids)
for s in stills:
    left = re.sub(r'\{(\w+)\}', lambda m: '' if m.group(1) in C or m.group(1) in B else 'BAD' + m.group(1), s['prompt']); assert 'BAD' not in left, (s['id'], left)
json.dump({"id": ID, "title": "The Bread of Life", "passage": "John 5:1-18; 6:24-40, 60-69; Matthew 15:21-31", "translation": "Berean Standard Bible", "takes": 3, "style": STYLE, "characters": C, "blocks": B, "voices": VO,
  "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": old.get('selects', {}), "cues": [], "card_title": "The Bread of Life",
  "card_notes": ["Every spoken word is Scripture: John 5:1–18; 6:24–40, 60–69; Matthew 15:21–31.", "The imagery is artistic interpretation."], "notes": NOTES}, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', sum(c['duration'] for c in clips), 'clip seconds')
