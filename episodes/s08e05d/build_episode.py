#!/usr/bin/env python3
"""Builds episodes/s08e05d/episode.json (John 10:1-18, 27-30; Luke 11:1-13; 12:13-31). Run from the repo root.
fixes.json: {"stills": {ID: new prompt}, "clips": {ID: new motion -> clip id V-<ID>r; a list = later retakes, rr}}; selects.json: {ID: take}."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
HERE = 'episodes/s08e05d/'
def load(p, d=None): return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else d
E5 = load('episodes/s08e05b/episode.json'); E3 = load('episodes/s08e03c/episode.json'); E2 = load('episodes/s08e02a/episode.json')
C = {k: E5['characters'][k] for k in ('JESUS', 'PETER', 'JOHN_Z')}; C['JOHN_B'] = E2['characters']['JOHN_B']
B = {k: E5['blocks'][k] for k in ('HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'EMPTY', 'DISC')}
B['MEMORY'] = E3['blocks']['MEMORY']; B['LILIES'] = E3['blocks']['LILIES']; B['SOLOMON'] = E3['blocks']['SOLOMONB']
B.update({
 'ONLYJ': "Jesus is the only man in a cream mantle and the only one with short black hair",
 'PHAR': "Pharisees, grave, dignified, bearded Jewish men in ankle-length pale wool tunics and long dark-brown and grey mantles with tassels at the corners, cloth wound round their heads",
 'COURTBG': "Behind there is only a plain wall of large, smooth, pale limestone blocks in daylight, out of focus: no arches, no windows, no writing",
 'COLON': "a long, covered walk of tall, plain, round pillars of pale limestone with a flat wooden roof, open on one side to grey winter daylight; no arches, no statues, no writing",
 'FOLD': "a sheepfold in open hills: a ring of rough field stones piled as high as a man's chest, with thorn branches laid along the top and one single gateway closed by a plain gate of wooden poles; no roof, no house",
 'HILLBG': "Behind there are only green, stony hills and a wide sky, out of focus: no buildings, no fences, no trees",
 'SHEP': "a shepherd, a lean, sun-browned Jewish man of about forty with a short dark-brown beard and a plain brown head cloth, in a knee-length tunic of undyed grey-brown wool with a rope belt and sandals, with one long, plain, straight staff cut off flat at the top, without any crook or hook",
 'GATEK': "the gatekeeper, an old Jewish man with a short white beard, wrapped in a thick dark-brown wool mantle",
 'THIEF': "a man in a dark, hooded cloak, seen only from behind so that his face is never seen,",
 'STRANGER': "a stranger, a bearded man of about fifty with a black-and-grey beard, in a long dark-red tunic and a black head cloth, without a staff,",
 'HIRED': "the hired hand, a gangling Jewish man of about twenty-five with a thin reddish-brown beard and untidy hair, bareheaded, in a knee-length tunic of dull yellow wool with a rope belt",
 'WOLF': "one single large, lean, grey wolf with a dark back",
 'GROVE': "a quiet grove of old olive trees on a grassy hillside in soft evening light; no buildings, no walls",
 'GROVEBG': "Behind there are only the grey-green leaves and old trunks of olive trees, out of focus: no buildings",
 'ASKER': "one of his disciples, a bearded Galilean man of about thirty with short brown hair and an open, eager face, in a knee-length dull-green wool tunic and a brown mantle",
 'ROOMBG': "Behind there is only a bare wall of rough, pale-brown field stone in shadow, indoors: no windows, nothing hanging on it",
 'LANEBG': "Behind there is only a plain wall of rough field stone in soft daylight, out of focus: no arches, no signs",
 'VILLBG': "Behind there are only a green slope and two low, flat-roofed stone houses, far off and out of focus",
 'NIGHTV': "a small village of low, flat-roofed houses of rough field stone at night; no domes, no towers, no arches, no moon",
 'LAMP': "The only light is one small, open clay oil lamp with one small, steady flame",
 'NEEDY': "a Galilean Jewish man of about thirty-five with a lean, honest face, curly black hair and a short black beard, in a knee-length tunic of russet-brown wool with a rope belt",
 'SLEEPER': "his neighbor, a stout Jewish man of about fifty with a round face, ruffled grey-black hair and a thick grey-black beard, in a long, loose, cream linen night tunic",
 'FATHER': "a father, a Galilean Jewish fisherman of about thirty-five with a broad, kind face, short dark hair and a full dark beard, in a knee-length tunic of dull blue wool",
 'MOTHER': "a Galilean Jewish mother, a mature woman of about thirty-five with olive-brown skin, strong cheekbones and fine lines at her eyes, in an ankle-length, long-sleeved dress of dull rust-red wool and a cream linen head shawl",
 'CROWD': "a dense crowd of first-century Jewish men and women with olive-brown skin, the men bearded, in ankle-length tunics and mantles of undyed brown, grey, ochre and dull blue wool, the women with linen head shawls, every person with empty hands hanging at the sides",
 'FBG': "Behind there are only open fields and low green hills under a pale sky, out of focus: no buildings",
 'HEIR': "a thin, tense Jewish man of about twenty-eight with a narrow face, wavy black hair and a short black beard, in an ankle-length tunic of faded ochre wool with a dark-grey mantle",
 'RICH': "the rich man, a stout, well-fed Jewish landowner of about fifty-five with a full, smooth face, a neat, oiled grey beard and thinning grey hair, in an ankle-length tunic of deep plum-red wool with a broad ochre sash, a heavy dark-green mantle and one gold ring",
 'RROOM': "The place is a rich man's room with smooth, plain, dark-ochre plastered walls, indoors: no windows, no pictures, no writing",
 'GRASSBG': "Behind there is only a green, flowering hillside, out of focus: no buildings, no other people",
 'WORRIER': "a tired Jewish man of about sixty with hollow cheeks, thin grey hair and a grey beard, in a long grey wool tunic,",
})
FIX = load(HERE + 'fixes.json', {'stills': {}, 'clips': {}}); SEL = load(HERE + 'selects.json', {})
END = (' Everything else in the picture is a still painting and stays exactly as it is painted, the sky too. Camera holds perfectly steady: no zoom, no push-in, no pull-back. '
       'Keep the oil-painting look, the same faces, the same clothes and the same colours. No one new enters and no new thing appears.')
stills = []; clips = []
def S(i, v, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "verses": v, "tag": tag, "refs": refs.split(), "prompt": FIX['stills'].get(i, prompt)})
    r = FIX['clips'].get(i)
    clips.append({"id": 'V-' + i + ('r' * (len(r) if isinstance(r, list) else 1) if r else ''), "from": i, "duration": dur, "prompt": "Animate this painting. " + ((r[-1] if isinstance(r, list) else r) or motion) + END})
exec(open(HERE + 'stills.py', encoding='utf-8').read())
for s in stills: s['prompt'] = s['prompt'].replace('}, ,', '},')
SPK = {('LUK', 11, 1): ['DI'], ('LUK', 12, 13): ['CR']}
beats = []; words = 0
for bk, ch, a, z, cur in (('JHN', 10, 1, 18, None), ('JHN', 10, 27, 30, 'JS'), ('LUK', 11, 1, 13, None), ('LUK', 12, 13, 31, None)):
    for v in range(a, z + 1):
        text = bsb.verse(bk, ch, v); q = list(SPK.get((bk, ch, v), [])); segs = []; buf = ''; nest = 0
        def flush(sp):
            global buf
            t = buf.strip(); buf = ''
            if t: segs.append({'sp': sp, 'text': t})
        for c in text:
            if c == '\u201c' and cur: nest += 1; buf += c                      # a quotation inside Jesus's own words
            elif c == '\u201d' and nest: nest -= 1; buf += c
            elif c == '\u201c': flush('N'); cur = q.pop(0) if q else 'JS'
            elif c == '\u201d': flush(cur); cur = None
            else: buf += c
        flush(cur or 'N'); assert not q, (bk, ch, v)
        st = lambda t: re.sub(r'[\s\u201c\u201d]+', '', t)
        assert st(''.join(s['text'] for s in segs)) == st(text), (bk, ch, v)
        beats.append({'id': 'b%s%d_%02d' % (bk[0], ch, v), 'ref': {'book': bk, 'ch': ch, 'v': [v, v]}, 'segs': segs}); words += len(text.split())
        if text.rstrip('\u201d\u2019')[-1] in ',:': beats[-1]['pause'] = 0.15
notes = [
 "Text: John 10:1-18 and 10:27-30, Luke 11:1-13 and 12:13-31, exactly the verses listed in the spine, one beat per verse, every word spoken (%d words), cut from the BSB text by program with a check. Read verse by verse in the local snapshot; no slips found. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology." % words,
 "Speakers: N narrator, JS Jesus (who also speaks the people inside his parables and God's words in 12:20), DI one of his disciples, CR the man in the crowd.",
 "Still ids: J = John 10, K = Luke 11, L = Luke 12, then the verse number and a letter; clips are V-<still id> (r = retake). Tags: T from the text, I inferred.",
 "Sheets: JESUS (s08e01a; the Gospels do not describe him: I), PETER and JOHN_Z (s08e02b), JOHN_B (s08e02a), word for word. No new sheets: the people of the parables are description blocks.",
 "John 10: the hearers of 10:1-18 are painted as Pharisees in a stone court because 9:40 names them just before (I). 10:27-30 is set in a colonnade in winter light (10:22-23, not spoken here). In 10:2-5, 10:11 and 10:16 the shepherd of the illustration is an unnamed shepherd; in 10:11 and 10:14, where Jesus says 'I am the good shepherd', he himself is painted with the sheep as a picture of his words. 'Lays down his life' is a shepherd standing between the wolf and the flock, then a staff laid down and taken up again: nothing of the crucifixion or resurrection is shown ahead of time and no wounds. Who the 'thieves and robbers' (10:8) and the 'other sheep' (10:16) are is not decided. The Father (10:15, 10:29) is never pictured, only sky.",
 "Luke 11: the place is not named by the text; an olive grove is I. The disciple is unnamed. The Holy Spirit (11:13) is pictured only as even light without a shape. The snake is never shown in a child's hand and the scorpion is only spoken.",
 "Luke 12: whether the man in the crowd was wronged is not said and not shown. God's word in 12:20 is only a pale light; the rich man's death is not shown, only an empty bed. 'Lilies' are painted as wild anemones and other field flowers (I); the ravens as ravens. Solomon is the block of s08e03c. 12:30 'the Gentiles' are a busy foreign market, without mockery.",
 "Narration is not generated in this unit; shots are laid at assembly."]
ep = {"id": "s08e05d", "title": "Who Do You Say I Am, part 4 of 6: The good shepherd, the friend at midnight, the ravens and the lilies", "passage": "John 10:1-18, 27-30; Luke 11:1-13; 12:13-31", "translation": "BSB", "takes": 3,
      "style": E5['style'], "characters": C, "blocks": B, "voices": {"JS": "am_adam 1", "DI": "am_eric", "CR": "am_michael"},
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": SEL, "cues": {}, "card_title": "The Good Shepherd",
      "card_notes": ["Every spoken word is Scripture: John 10:1\u201318, 27\u201330; Luke 11:1\u201313; 12:13\u201331.", "The imagery is artistic interpretation."], "notes": notes}
tok = set(C) | set(B); ids = [s['id'] for s in stills]; assert len(ids) == len(set(ids))
used = set()
for s in stills:
    for t in re.findall(r'\{([A-Z0-9_]+)\}', s['prompt']):
        assert t in tok, (s['id'], t); used.add(t)
        if t in C: assert t in s['refs'], (s['id'], t)
    for r in s['refs']: assert '{%s}' % r in s['prompt'], (s['id'], r)
print('unused', tok - used)
json.dump(ep, open(HERE + 'episode.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(stills), 'stills', len(clips), 'clips', words, 'words')
