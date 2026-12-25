#!/usr/bin/env python3
"""Builds episodes/s08e04b/episode.json (Mark 4:35-41 and 5:1-43). Run from the repo root. selects.json holds the chosen takes, retakes.json {still: [suffix, motion]}."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); sys.dont_write_bytecode = True
import bsb
D = 'episodes/s08e04b/'
def L(u): return json.load(open(f'episodes/{u}/episode.json', encoding='utf-8'))
def J(f): return json.load(open(D + f)) if os.path.exists(D + f) else {}
a, b2 = L('s08e01a'), L('s08e02b')
C = {'JESUS': a['characters']['JESUS'], **{k: b2['characters'][k] for k in ('PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z')}}
C.update({
 'LEGION': {"name": "the man among the tombs", "ref": "refs/REF-LEGION.jpg", "voice": "am_fenrir -3",
  "desc": "the man among the tombs, a tall, gaunt, big-boned man of about thirty-five with weather-burnt olive-brown skin, a broad bony face with hollow cheeks and wide, staring dark-brown eyes, a great tangled mane of matted dark-brown hair and a long, matted dark-brown beard, wearing only the dirty, torn remains of a grey-brown sackcloth garment that still covers him from shoulders to knees, barefoot, with a broken iron ring on each wrist from which a few links of chain hang"},
 'LEGION_H': {"name": "the healed man", "ref": "refs/REF-LEGION-HEALED.jpg", "voice": "am_echo",
  "desc": "the healed man, a tall, big-boned man of about thirty-five with weather-burnt olive-brown skin, a broad bony face with hollow cheeks and calm, clear dark-brown eyes, clean dark-brown hair combed back to the nape of his neck and a combed dark-brown beard, wearing a clean ankle-length tunic of plain oat-coloured wool with a cloth belt and a dark-green wool mantle, barefoot, with nothing on his wrists"},
 'JAIRUS': {"name": "Jairus", "ref": "refs/REF-JAIRUS.jpg", "voice": "bm_daniel",
  "desc": "Jairus, a synagogue leader, a dignified Galilean Jewish man of about forty-five with olive-brown skin, a long, fine, careworn face with a high forehead, a straight nose and gentle dark-brown eyes, neat black hair with grey at the temples under a small dark-blue cloth cap, and a full, well-combed black beard with a grey streak on each side of the chin, wearing an ankle-length tunic of fine dark-grey wool with a woven belt, a long dark-blue mantle with tassels at its corners and leather sandals"},
 'JAIRUS_W': {"name": "the wife of Jairus", "ref": "refs/REF-JAIRUS-WIFE.jpg", "voice": "",
  "desc": "the wife of Jairus, a mature Galilean Jewish woman of about thirty-eight with olive-brown skin, a soft oval face with strong cheekbones and fine lines round her dark-brown eyes, black hair pinned up under a cream linen head shawl, wearing an ankle-length long-sleeved dress of plum-brown wool closed to the neck with a woven cream belt"},
 'WOMAN_H': {"name": "the woman in the crowd", "ref": "refs/REF-WOMAN-HEALED.jpg", "voice": "af_sarah",
  "desc": "the woman in the crowd, a mature Galilean Jewish woman of about forty-five, thin and worn, with pale olive-brown skin, a narrow, tired face with hollow cheeks, deep lines beside her mouth and large, earnest dark eyes, dark hair with grey in it under a faded brown linen head shawl, wearing an ankle-length long-sleeved dress of patched, faded blue-grey wool closed to the neck, and worn sandals"},
})
B = {
 'SHEETBG': "The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other people anywhere",
 'HANDS': "Only hands and forearms are in the frame, no faces",
 'ONE': "Exactly one person in the picture, no one else", 'TWO': "Exactly two people in the picture, no one else", 'THREE': "Exactly three people in the picture, no one else",
 'EMPTY': "A pure landscape with no human being in it: not one person, figure or silhouette anywhere, near or far",
 'NOHALO': "No halo, no rays and no glow around any person",
 'MEMORY': "Painted as a memory: soft, dim and amber, the edges of the picture lost in darkness",
 'NOBLOOD': "No blood and no wounds",
 'BOAT': "a plain, heavy, open wooden fishing boat about eight paces long, with one short mast without a sail and four oars",
 'LAKE': "the Sea of Galilee: a wide lake with a pebble shore, green and tawny hills round it",
 'NIGHTSEA': "a wide lake at night under a black, torn sky, lit only by a dim blue-grey light",
 'STORM': "high, steep, dark waves with torn white foam round the boat, rain and spray driving sideways in the wind",
 'JFOLL': "disciples of Jesus, bearded Galilean men in plain knee-length wool tunics and mantles of rust, dull green, wine-red, slate-blue and ochre",
 'ONLYJ': "Jesus is the only man in a cream mantle",
 'CROWD': "a crowd of first-century Galilean men and women with olive-brown skin, the men bearded, in plain wool tunics and mantles of brown, grey, ochre and dull blue, the women with linen head shawls",
 'SHORE': "a stony shore at the foot of steep, dry, tawny hills, with dark mouths of old rock-cut tombs in a low cliff of pale limestone behind it",
 'TOMBS': "a lonely slope of pale limestone with the dark, square, open mouths of old rock-cut tombs in a low cliff, thorn bushes and loose stones; no buildings, no crosses, no writing",
 'PIGS': "a large herd of dark-brown and black, bristly, lean pigs, far too many to count",
 'HERDSMEN': "swineherds, bearded men in short, rough brown and grey wool tunics with plain wooden staffs",
 'GERAS': "people of the region of the Gerasenes, bearded men in good knee-length tunics of white, ochre and dull red wool and women in ankle-length dresses with head scarves",
 'GERAS2': "strong bearded men of the region in knee-length tunics of brown and grey wool",
 'MOURN2': "mourners in dark wool clothes",
 'EMPTY2': "No people anywhere",
 'CAPER': "a small lake town of low, flat-roofed houses of black basalt stone; no domes, no towers, no church",
 'STREET': "a narrow street between low, flat-roofed houses of black basalt stone",
 'JHOUSE': "a well-to-do house of black basalt stone, one storey, with a plain wooden door and a small open courtyard",
 'JROOM': "a quiet, simple inner room with walls of whitewashed basalt stone, a low wooden bed, a woven mat and one small clay oil lamp on a stone shelf; indoors, no pictures, no writing, no window",
 'GIRL': "the daughter of Jairus, a girl of twelve with olive-brown skin, a small oval face, dark-brown eyes and black hair in one plain braid, in an ankle-length, long-sleeved, loose tunic of plain cream wool closed to the neck",
 'MOURN': "mourners, neighbours of the house in dark, plain wool clothes, women with their hands lifted to their heads and flute players with plain wooden flutes lowered in their hands",
}
T = " Keep the oil-painting look and the same faces. No new people or objects appear."
ST = " Camera holds perfectly steady, no zoom."
stills, clips = [], []
def S(i, v, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "verses": v, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})
def sheet(i, k, extra, refs=()):
    stills.append({"id": i, "verses": "ref", "tag": "REF", "refs": list(refs), "prompt": "Character reference sheet of {%s}: a full-body front view standing and a head-and-shoulders portrait, side by side, plain warm-grey background. One person only, shown twice. %s {SHEETBG}. The skin is the same colour in both views." % (k, extra)})
sheet('REF-LEGION', 'LEGION', "He is fully covered from the shoulders to the knees. Empty hands. No blood, no wounds, no scars. A haunted, exhausted look, not a monster.")
sheet('REF-LEGION-HEALED', 'LEGION_H', "He is the same man as in the attached portrait, now washed, combed, clothed and at peace: the same bones and the same nose and brow. No chains and no iron rings. Empty hands.", ['LEGION'])
sheet('REF-JAIRUS', 'JAIRUS', "Calm, grave expression. Empty hands.")
sheet('REF-JAIRUS-WIFE', 'JAIRUS_W', "Calm, grave expression. Empty hands. Clearly a grown woman of nearly forty.")
sheet('REF-WOMAN-HEALED', 'WOMAN_H', "Calm, tired expression. Empty hands. Clearly a woman in her middle forties. No blood, no stains.")
LIPS = "His lips barely part: his mouth never opens wide and no teeth show."
CALMJ = "Jesus's mantle hangs still and keeps its colour, and no light or glow appears around him."
NC = lambda n: f"Exactly {n} people from beginning to end."
AIR = "The air stays clear: no dust, no smoke, no mist."
exec(open(D + 'scenes.py', encoding='utf-8').read())

SPK = {(4,35):['JS'],(4,38):['DI'],(4,39):['JS','JS'],(4,40):['JS','JS'],(4,41):['DI'],(5,7):['US'],(5,8):['JS'],(5,9):['JS','US','US'],(5,12):['US'],(5,19):['JS','JS'],
 (5,23):['JA'],(5,28):['WO'],(5,30):['JS'],(5,31):['DI'],(5,34):['JS','JS'],(5,35):['MS'],(5,36):['JS'],(5,39):['JS'],(5,41):['JS','JS']}
beats = []; cur = None; words = 0; buf = ''
for ch, first, last in ((4, 35, 41), (5, 1, 43)):
    for v in range(first, last + 1):
        text = bsb.verse('MRK', ch, v); q = list(SPK.get((ch, v), [])); segs = []; buf = ''
        def flush(who):
            global buf
            t = buf.strip(); buf = ''
            if t: segs.append({'sp': who, 'text': t})
        for c in text:
            if c == '\u201c': flush('N'); cur = q.pop(0)
            elif c == '\u201d': flush(cur); cur = None
            else: buf += c
        flush(cur or 'N'); assert not q, (ch, v, q)
        plain = re.sub(r'\s+', ' ', text.replace('\u201c', '').replace('\u201d', '')).strip()
        assert re.sub(r'\s+', '', ''.join(s['text'] for s in segs)) == re.sub(r'\s+', '', plain), (ch, v)
        b = {'id': 'b%d_%02d' % (ch, v), 'ref': {'book': 'MRK', 'ch': ch, 'v': [v, v]}, 'segs': segs}
        if text.rstrip('\u201d\u2019')[-1] in ',:' or (ch, v) == (5, 22): b['pause'] = 0.15
        beats.append(b); words += len(plain.split())
assert cur is None
notes = [
 "Text: Mark 4:35-41 and 5:1-43 in full, exactly the verses of the spine (50 verses, one beat per verse, %d words, nothing skipped or abridged), cut from the BSB text by program with a check that every word is spoken. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology. Every verse was read; no slips found." % words,
 "Speakers: N narrator, JS Jesus, DI the disciples (one voice), US the unclean spirits through the man (the voice of Mark 1:24 in s08e02d), JA Jairus, WO the woman (5:28, her own thought), MS the messengers.",
 "Still ids: A = Mark 4, B = Mark 5, then verse and letter; clips are V-<still id> (letters after that = retake). Tags: T from the text, I inferred, D dramatized, REF character sheet (no clip).",
 "Jesus and the disciples are the sheets of s08e01a and s08e02b, word for word; the text describes no one, so all looks are I. New sheets: LEGION and LEGION_H (the same man before and after), JAIRUS, JAIRUS_W, WOMAN_H. The girl is a block (twelve years old, T 5:42), always fully clothed.",
 "4:35-41: evening, then night. The Twelve are not counted in the boat (the text only says 'they'). Jesus sleeps in the stern on a cushion (T). At his word the sea is simply flat in the next picture; the change itself is not shown as an effect. 4:36 the other boats are shown once.",
 "5:1-20: which place 'the region of the Gerasenes' was is disputed and is left open: a steep, dry shore with rock tombs. The man wears torn sackcloth; Mark says only that he was clothed afterwards (5:15). 5:5 'cutting himself with stones' is spoken as written and not pictured: we see him far off, crying out, with empty hands. The spirits are never pictured, only the man. 5:13 the herd is a crowd too large to count, running down the bank; the drowning is not shown, only the empty, quiet water.",
 "5:25-34: the woman's illness is not pictured (a dim room, empty purse, physicians leaving). She is painted at about forty-five, which is I. Healing is never shown as an effect: no light and no glow. 5:28 she speaks to herself with closed lips.",
 "5:35-43: the girl lies as if asleep, covered to the shoulders. Only the five named or listed people and Jesus are in the room with her: Peter, James, John, father and mother (T 5:37, 5:40). 5:40 the people laugh at him (T). 5:43 the food is bread and a bowl (I).",
 "Clips that end in a letter after the still id are retakes; the rejected mp4s stay in the release zips. Narration is not generated in this unit; shots are laid at assembly.",
]
retakes = J('retakes.json')
for n, c in enumerate(clips):
    if c['from'] in retakes:
        r = retakes[c['from']]; clips[n] = dict(c, id='V-' + c['from'] + r[0], prompt="Animate this painting. " + r[1] + ST + T)
clips = [c for c in clips if c['from'] not in ('B13c', 'B43c')]      # nothing moves in these two pictures: used as stills, no clip (budget)
ep = {"id": "s08e04b", "title": "Parables and Wonders, part 2 of 4: The storm, Legion, the woman and the daughter of Jairus", "passage": "Mark 4:35-41; 5:1-43", "translation": "Berean Standard Bible", "takes": 3,
      "style": a['style'], "characters": C, "blocks": B,
      "voices": {"JS": "am_adam 1", "DI": "am_eric", "US": "am_fenrir -3", "JA": "bm_daniel", "WO": "af_sarah", "MS": "am_liam"},
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": J('selects.json'), "cues": {},
      "card_title": "Who Is This?", "card_notes": ["Every spoken word is Scripture: Mark 4:35\u201341 and 5:1\u201343, complete.", "The imagery is artistic interpretation."], "notes": notes}
tok = set(C) | set(B)
for s in stills:
    for t in re.findall(r'\{([A-Z0-9_]+)\}', s['prompt']): assert t in tok, (s['id'], t)
    for r in s['refs']: assert r in C, (s['id'], r)
    for k in C:
        if '{' + k + '}' in s['prompt'] and s['tag'] != 'REF': assert k in s['refs'], (s['id'], k)
assert len({s['id'] for s in stills}) == len(stills)
json.dump(ep, open(D + 'episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', len(clips), 'clips', len(beats), 'beats', words, 'words')
