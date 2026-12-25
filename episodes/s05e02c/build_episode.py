#!/usr/bin/env python3
"""Builds episodes/s05e02c/episode.json (1 Samuel 20-21 with Psalms 56 and 34). Run from the repo root.
retakes.json (optional): {"STILL": "motion text"} -> the clip becomes V-<still>r; selects.json: {"STILL": take}."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
HERE = 'episodes/s05e02c/'
def load(p, d): return json.load(open(p)) if os.path.exists(p) else d
A = load('episodes/s05e02a/episode.json', None); 

C = {'SAUL': A['characters']['SAUL'], 'ABNER': A['characters']['ABNER'], 'GOLIATH': A['characters']['GOLIATH']}
NB = load('episodes/s05e02b/episode.json', None)      # David as a grown, bearded man and Jonathan, copied word for word
for k in ('DAVID_C', 'JONATHAN'): C[k] = NB['characters'][k]
C['AHIM'] = {"name": "Ahimelech", "ref": "refs/REF-AHIMELECH.jpg", "voice": "bm_daniel",
 "desc": "Ahimelech the priest, a slight, narrow-shouldered man of about fifty-five with light olive-brown skin, a thin, kindly, worried face with a high forehead, a long straight nose and gentle grey-brown eyes, and a neat, short grey beard, wearing an ankle-length long-sleeved robe of plain white linen, a wide sash woven in blue, purple and scarlet, a simple wound turban of white linen, and bare feet"}
C['DOEG'] = {"name": "Doeg", "ref": "refs/REF-DOEG.jpg",
 "desc": "Doeg the Edomite, a thickset, powerful man of about forty with ruddy, sunburnt red-brown skin, a heavy, square face with a low brow, a crooked nose and narrow, watchful light-brown eyes, coarse dark-red hair cropped short and a thick, blunt dark-red beard, wearing a knee-length tunic of dark-brown wool, a wide leather belt, a rough grey-and-black striped wool cloak and heavy leather sandals"}
C['ACHISH'] = {"name": "Achish", "ref": "refs/REF-ACHISH.jpg", "voice": "am_onyx",
 "desc": "Achish, king of Gath, a stout, clean-shaven Philistine king of about fifty with olive-brown skin, a round, shrewd face with a double chin, heavy eyelids and a small dry mouth, short straight iron-grey hair under a gold head band that carries one row of short, stiff, upright dark-red feathers, wearing an ankle-length robe of deep-blue wool with a dark-red tasselled hem, a broad collar of flat gold plates and soft leather shoes"}
C['BOY'] = {"name": "the arrow boy", "ref": "refs/REF-ARROW-BOY.jpg",
 "desc": "the arrow boy, a small, quick Israelite boy of about nine with warm brown skin, a round, eager face with a snub nose and big dark eyes, and a mop of short curly black hair, wearing a knee-length short-sleeved tunic of faded mustard-yellow wool with a rope belt and small sandals"}

B = {k: A['blocks'][k] for k in ['HANDS', 'EMPTY', 'SHEETBG', 'NOHALO', 'ONE', 'TWO', 'THREEP', 'NOBLOOD', 'IMAGINED', 'HILLSJ', 'GIBEAH', 'BETHLEHEM', 'SHALL', 'SHALLBG', 'SEAT', 'SERVANTS', 'LAMP', 'ISRAEL', 'PHIL', 'VALLEY', 'GIANT', 'ARMED', 'BEARER', 'SLING']}
B.update({
 'MEMORY': "Painted as a memory: in soft, slightly faded colours, with the edges of the picture fading into haze",
 'FIELD': "a wide, open field of dry golden grass and low thorn bushes between bare, rounded limestone hills",
 'FIELDBG': "Behind there is only dry golden grass, low bare hills and sky, out of focus: no tents, no walls, no buildings, no animals, no jars",
 'EZEL': "one huge, rough, grey limestone boulder, higher than a man and as wide as an ox cart, standing alone in the dry grass",
 'NEWMOON': "the thinnest possible sliver of a new moon, a fine curved thread of light low in the evening sky",
 'FEAST': "a long, low wooden table spread with round loaves of bread, a clay dish of roast meat, clay bowls of olives and figs and plain clay cups: no knives, no tools, no candles",
 'EMPTYSEAT': "one empty wooden stool with a folded sheepskin on it, and before it on the table a clean, empty clay bowl and an untouched loaf",
 'SPEAR': "a long spear with a plain, dark wooden shaft and a leaf-shaped bronze head",
 'BOW': "a strong, simply curved wooden bow",
 'QUIVER': "a leather quiver of arrows",
 'ARROW': "a slender wooden arrow with grey feathers and a small bronze head",
 'CALM': "His mouth is closed",
 'NOWEAP': "He carries no weapon, no bag and no staff",
 'NOBH': "Nob: a small, quiet hill village of low flat-roofed houses of rough pale field stone on a bare ridge among a few cypress and olive trees; no towers, no domes, no arches",
 'SANCT': "the priests' holy place at Nob, a plain, high room with bare walls of pale field stone, a floor of flat stones and, across its far end, one great heavy curtain woven in broad bands of blue, purple and scarlet; no altar, no statues, no pictures, no arches",
 'SANCTBG': "Behind there are only a bare pale stone wall and the edge of a blue, purple and scarlet curtain in shadow: indoors, no windows, no animals",
 'HOLYBREAD': "large, round, flat loaves of golden-brown bread",
 'GOLDTABLE': "a small, solid, low table covered with smooth plates of beaten gold, bare metal, with no cloth on it",
 'EPHOD': "a priest's ephod, a sleeveless over-garment woven in stripes of gold, blue, purple, scarlet and white, lies folded over a waist-high wooden rail between two posts, with no hanger and no hook",
 'GSWORD': "a giant's sword, far bigger than an ordinary sword: a very long, broad, straight blade of dull grey metal with a heavy bronze hilt",
 'WRAPPED': "a very long, heavy sword-shaped bundle wrapped from end to end in thick dark-brown cloth",
 'GATH': "Gath: a large Philistine city on a broad, pale hill above a green plain, with a high wall of tawny mud brick on a base of big stones and flat-roofed houses behind it; no towers with domes, no arches",
 'GGATE': "the city gate of Gath: a square opening in a high mud-brick wall under one straight wooden beam, no arch, with two tall, heavy doors of rough, dark planks",
 'GHALL': "the hall of the king of Gath, a long room with two round, dark-red wooden pillars on stone bases, a low round hearth of clay in the middle and white plastered walls with one plain red band painted along them; no arches, no statues, no pictures, no writing",
 'GHALLBG': "Behind there are only a plain white plastered wall with one red band and a dark-red wooden pillar, out of focus: indoors, no animals",
 'PMEN': "the servants of Achish, clean-shaven Philistine men with olive-brown skin and short dark hair under rolled red cloth bands, in knee-length tunics of deep red and dark blue with tasselled hems, without weapons",
 'MAD': "his curly hair is tangled and wild and full of dust, his clothes are dirty and pulled crooked, his eyes are wide and rolling and stare at nothing, and saliva shines wet on his short beard",
 'KEEPBG': "a dry, stony track winding down through the low foothills toward a wide green plain",
 'WOMEN': "Israelite women, grown women in ankle-length long-sleeved wool dresses of cream, rust, blue and green with plain head scarves, dancing in a line with small hide hand drums",
 'ROYAL': "He is the only one with a gold circlet and the only one in a deep red robe",
 'SHEPH': "Israelite herdsmen in short brown wool tunics",
})

stills = []; clips = []
MAN = " The blue mantle hangs still: it does not blow, lift, spread or open like a cape."
GRAVE = " His face stays grave: no smile and no teeth show."
ST = " Camera holds perfectly steady: no zoom, no pan, no pull-back. Keep the oil-painting look and the same faces and clothes. No new people or objects appear."
RET = load(HERE + 'retakes.json', {}); FIX = load(HERE + 'prompts.json', {}); SEL = load(HERE + 'selects.json', {})
def S(i, v, tag, refs, prompt, motion, dur=6):
    refs = refs.split() if refs else []
    stills.append({"id": i, "verses": v, "tag": tag, "refs": refs, "prompt": FIX.get(i, prompt)})
    if i in RET and RET[i] is None: return
    r = RET.get(i); n = 'r' if r else ''
    if isinstance(r, list): n = 'r' * len(r); r = r[-1]
    clips.append({"id": 'V-' + i + n, "from": i, "duration": dur, "prompt": "Animate this painting. " + (r or motion) + (MAN if 'DAVID_C' in refs else '') + (GRAVE if {'DAVID_C', 'JONATHAN'} & set(refs) and i not in ('A21b', 'B11d') else '') + ST})
def REF(i, k):
    c = C[k]; stills.append({"id": i, "verses": "", "tag": "REF", "refs": [], "prompt": "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, the same person twice, plain warm-grey background, standing calmly with empty hands. {SHEETBG}." % k})

REF('REF-AHIMELECH', 'AHIM'); REF('REF-DOEG', 'DOEG'); REF('REF-ACHISH', 'ACHISH'); REF('REF-ARROW-BOY', 'BOY')
exec(open(HERE + 'stills.py', encoding='utf-8').read())

# ---------- beats, cut from the BSB text itself: narrator outside double quotation marks, the named speaker inside
SPK = {(20,1):'D', (20,2):'JJ', (20,3):'D', (20,4):'J', (20,5):'D', (20,9):'JJ', (20,10):'D', (20,11):'JJ', (20,12):'J', (20,16):'J', (20,18):'J',
       (20,26):'S', (20,27):'S', (20,28):'J', (20,30):'S', (20,32):'JJ', (20,36):'J', (20,37):'J', (20,38):'J', (20,40):'J', (20,42):'J',
       (21,1):'H', (21,2):'DD', (21,4):'HH', (21,5):'D', (21,8):'D', (21,9):'HD', (21,11):'P', (21,14):'A'}
NAME = {'D': 'DA', 'J': 'JO', 'S': 'SL', 'H': 'AH', 'P': 'PS', 'A': 'AC'}
beats = []; cur = None; words = 0
def psalm(ps, v, part=None, pause=None):
    global words
    t = part or bsb.verse('PSA', ps, v); b = {'id': 'p%d_%02d' % (ps, v), 'ref': {'book': 'PSA', 'ch': ps, 'v': [v, v]}, 'segs': [{'sp': 'DA', 'text': t}]}
    beats.append(b); words += len(t.split())
for ch, last in ((20, 42), (21, 15)):
    for v in range(1, last + 1):
        text = bsb.verse('1SA', ch, v); q = list(SPK.get((ch, v), '')); segs = []; buf = ''
        def flush(sp):
            global buf
            t = buf.strip(); buf = ''
            if t: segs.append({'sp': sp, 'text': t})
        for c in text:
            if c == '\u201c': flush('N'); cur = NAME[q.pop(0)]
            elif c == '\u201d': flush(cur); cur = None
            else: buf += c
        flush(cur or 'N')
        assert not q, (ch, v, q)
        plain = re.sub(r'\s+', ' ', text.replace('\u201c', '').replace('\u201d', '')).strip()
        assert re.sub(r'\s+', '', ''.join(s['text'] for s in segs)) == re.sub(r'\s+', '', plain), (ch, v)      # every word of the verse is spoken
        b = {'id': 'b%d_%02d' % (ch, v), 'ref': {'book': '1SA', 'ch': ch, 'v': [v, v]}, 'segs': segs}
        if text.rstrip('\u201d\u2019')[-1] in ',:': b['pause'] = 0.15
        beats.append(b); words += len(plain.split())
        if (ch, v) == (21, 12):
            psalm(56, 3); psalm(56, 4)
psalm(34, 4); psalm(34, 6); psalm(34, 18)
assert cur is None

notes = [
 "Text: 1 Samuel 20:1-42 and 21:1-15 in full, one beat per verse, no verse skipped or abridged, with Psalm 56:3-4 after 21:12 and Psalm 34:4, 6 and 18 after 21:15 (%d words). The beats are cut from the BSB text by program and the build checks every word. The two Psalms are used because their own titles place them here: Psalm 56 'when the Philistines seized him in Gath', Psalm 34 'when he pretended to be insane before Abimelech, so that the king drove him away'. The title of Psalm 34 says Abimelech and 1 Samuel says Achish; the film does not show or resolve that. Speakers: N narrator, DA David, JO Jonathan, SL Saul, AH Ahimelech, PS the servants of Achish, AC Achish. Words quoted inside a speech stay in the speaker's voice." % words,
 "Still ids: A = chapter 20, B = chapter 21, P = Psalms, then the verse number and a letter; clips are V-<still id> (r at the end marks a retake). Tags: T from the text, I inferred, D dramatized, REF character sheet (not used in the film, no clip).",
 "Sheets: SAUL and GOLIATH are the pilot's, ABNER is s05e02a's, DAVID_C (grown and bearded: 21:13 names his beard) is s05e02b's, JONATHAN is s05e01e's, all with their description text word for word. New here: AHIM (Ahimelech, who returns in 22:9-19), DOEG (22:9-22), ACHISH (returns in chapters 27-29) and BOY (the arrow boy, only here). Their looks and ages are I.",
 "20:1-23 the talk begins at a house in Gibeah and moves to the field, as 20:11 says. Things spoken of but not yet done (the feast at Bethlehem, the arrows, David's enemies cut off) are painted as IMAGINED; the family sacrifice is only David's message and is shown as spoken, not as something that took place. 20:3 'but a step' is one foot at the edge of a drop (D). 20:16 the covenant is a clasp of forearms; no animals are cut.",
 "20:19 Ezel is one great boulder; its place is not known. 20:25 the seats follow the BSB: Saul by the wall, Jonathan opposite him, Abner beside him, David's place empty. 20:26 and 27 the two days are told by the same empty seat in different light. 20:30-31 Saul's insult is spoken as written and Jonathan's mother is not pictured. 20:33 the spear is thrown and misses; nobody is hurt (the text only says he hurled it to kill him).",
 "20:35-40 the boy is about nine (the text says a small boy, and then calls him a young man). 20:41 David comes out from the south side of the stone, facedown; three bows are spoken, not counted. The kiss is on the cheek, in farewell (I).",
 "21:1-9 Nob: whether the old tabernacle stood there is not said in the text and not decided: a plain stone room with a curtain (I, from 'before the LORD', the Bread of the Presence and the ephod). The number of loaves given is not stated, so it is not countable. David's story of a mission is spoken as written and not judged on screen; the 'young men' he mentions are not shown as present. 21:7 Doeg is only seen watching. 21:9 Goliath's sword is first a wrapped bundle behind the ephod, then unwrapped.",
 "21:10-15 what became of the sword at Gath is not told, so David is shown there with nothing in his hands. 'Seized' in the title of Psalm 56 and 'in their hands' in 21:13 are shown as servants holding his arms, no blows. 21:13 the scratching leaves marks on the planks, never letters. God is never pictured in the Psalm verses, only morning light on the land.",
 "Cut short at assembly: V-B13c after 3.5 s (then a hole opens in the door), V-A36ar after 4 s (the pointing finger comes down on the boy's hair), V-A23ar after 3 s (the mantle lifts). Rejected first takes, and V-B13cr, stay in the release zips: use only the clips listed here. 20:25: A25a and A27c put Saul in the middle with his back to the wall, the empty stool nearest to us, Jonathan and Abner at the two ends; the text's 'opposite Jonathan' is only approximate there.",
 "Narration is not generated in this unit; shots are laid at assembly."]

ep = {"id": "s05e02c", "title": "David Rises, part 3 of 7: Jonathan's arrows, the holy bread and the madman of Gath", "passage": "1 Samuel 20-21; Psalms 56:3-4; 34:4, 6, 18", "translation": "BSB", "takes": 3,
      "style": A['style'], "characters": C, "blocks": B,
      "voices": {"DA": "am_puck", "JO": C['JONATHAN']['voice'], "SL": "bm_lewis", "AH": "bm_daniel", "PS": "am_echo", "AC": "am_onyx"},
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": SEL, "cues": {},
      "card_title": "The Arrows Beyond", "card_notes": ["Every spoken word is Scripture: 1 Samuel 20:1\u201321:15; Psalms 56:3\u20134 and 34:4, 6, 18.", "The imagery is artistic interpretation."], "notes": notes}
tok = set(C) | set(B)
ids = [s['id'] for s in stills]; assert len(ids) == len(set(ids))
for s in stills:
    for t in re.findall(r'\{([A-Z0-9_]+)\}', s['prompt']): assert t in tok, (s['id'], t)
    if s['tag'] != 'REF':
        for t in re.findall(r'\{([A-Z0-9_]+)\}', s['prompt']):
            if t in C: assert t in s['refs'], (s['id'], 'desc without ref', t)
json.dump(ep, open(HERE + 'episode.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(stills), 'stills', len(clips), 'clips', words, 'words')
