#!/usr/bin/env python3
"""Small helper for writing episode files (used by episodes/<id>/build_episode.py from s08e05a on). Run the build script from the repo root.
  from author import *
  beats(ID, [('MRK',8,22,26), ...], {('MRK',8,23):'JS', ...}, skip={...})   one beat per verse, cut from the BSB; words inside the double quotation marks go to the speaker named for that verse (or a list of speakers, one per quotation)
  S(id, prompt, motion, tag='T', dur=6)     a still and its clip (motion '' = a still without a clip); refs are read from the {CHARACTER} tokens in the prompt
  REF(id, prompt)                           a character sheet (no clip)
  finish(...)                               checks every token, keeps selects.json and retakes.json, writes episode.json"""
import json, sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bsb
ST = " Camera holds perfectly steady: no zoom, no push-in, no pull-back. Keep the oil-painting look and the same faces. No new people or objects appear."
AIR = " The air stays clear: no dust, no smoke, no mist."
EYES = " Eyes stay natural and do not glow."
LIPS = " His lips barely part: his mouth never opens wide and no teeth show."
MANT = " The cream mantle hangs still; it does not blow, lift or spread."
SKY = " The sky is a still painting and does not change."
FROZEN = " Everything else in the picture is a still painting and stays exactly as it is painted."
_beats, _stills, _clips, _reuse = [], [], [], []
def R(i, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit; fetched by reuse.py when the film is made
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    _reuse.append({"id": i, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def L(u): return json.load(open(f'episodes/{u}/episode.json'))
def beats(passages, sp, skip=(), main='N'):      # main: who speaks the words outside quotation marks (the writer of a letter); a name, or {book: name}
    inq = False; words = 0
    for book, ch, x, y in passages:
        for v in range(x, y + 1):
            if (book, ch, v) in skip: continue
            t = bsb.verse(book, ch, v); segs = []; q = 0; who = sp.get((book, ch, v)); 
            for part in re.split('([“”])', t):
                if part == '“': inq = True
                elif part == '”': inq = False; q += 1
                elif part.strip():
                    if inq: assert who, ('no speaker for', book, ch, v, part)
                    s = ((main if isinstance(main, str) else main.get(book, 'N')) if not inq else who if isinstance(who, str) else who[min(q, len(who) - 1)])
                    segs.append({"sp": s, "text": part.strip()}); words += len(part.split())
            _beats.append({"id": f"b{book.lower()}{ch}_{v:02d}", "ref": {"book": book, "ch": ch, "v": [v, v]}, "segs": segs})
    print(len(_beats), 'beats', words, 'words, quotation open at the end:', inq); return words
def REF(i, prompt, refs=()): _stills.append({"id": i, "tag": 'REF', "refs": list(refs), "prompt": prompt})
def S(i, prompt, motion, tag='T', dur=6, refs=None):
    _stills.append({"id": i, "tag": tag, "refs": refs, "prompt": prompt})
    _clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST})      # always added, so build scripts that pop() the clip of a picture without motion stay right; finish() drops those with motion ''
def finish(ID, title, passage, C, B, VO, notes, card_notes, style, takes=3):
    D = f'episodes/{ID}'; J = lambda n: json.load(open(f'{D}/{n}')) if os.path.exists(f'{D}/{n}') else {}
    fx = J('stillfixes.json'); rt = J('retakes.json')           # stillfixes: still id -> new prompt; retakes: clip id -> new motion (new clip id gets the suffix r)
    _clips[:] = [c for c in _clips if c['prompt'] != "Animate this painting. " + ST]      # motion '' = a picture without a clip
    for s in _stills:
        if s['id'] in fx: s['prompt'] = fx[s['id']]
        tok = re.findall(r'\{(\w+)\}', s['prompt'])
        for k in tok: assert k in C or k in B, (s['id'], k)
        if s['refs'] is None: s['refs'] = [k for k in dict.fromkeys(tok) if k in C]
        assert len(s['refs']) <= 5, ('more than five sheets', s['id'])
        if 'JESUS' in s['refs'] and s['tag'] != 'REF' and '{NOHALO}' not in s['prompt']: s['prompt'] += ' {NOHALO}.'
    ids = [s['id'] for s in _stills + _reuse]; assert len(set(ids)) == len(ids), 'double id'
    for c in _clips:
        while c['id'] in rt: c['prompt'] = "Animate this painting. " + rt[c['id']] + ST; c['id'] += 'r'
    ep = {"id": ID, "title": title, "passage": passage, "translation": "BSB", "takes": takes, "style": style, "characters": C, "blocks": B, "voices": VO, "beats": _beats, "stills": _stills, "clips": _clips,
          "shots": [], "selects": J('selects.json'), "cues": {}, "card_title": title, "card_notes": card_notes, "notes": notes}
    if _reuse: ep['reuse'] = _reuse
    json.dump(ep, open(f'{D}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(_reuse), 'borrowed,', len(_stills), 'stills', len(_clips), 'clips', sum(c['duration'] for c in _clips), 's')
