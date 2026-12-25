#!/usr/bin/env python3
"""Builds episodes/s10e01d/episode.json (Revelation 15-19). Run from the repo root. Shared blocks come from s10e01a and s10e01b word for word; the dragon, the beast of chapter 13 and the false prophet are read from s10e01c as soon as that file holds them (a WAITING line is printed until then)."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's10e01d'; r = L('s10e01a'); q = L('s10e01b')
C = {'JOHN_OLD': r['characters']['JOHN_OLD'], 'JESUS_R': r['characters']['JESUS_R'], 'LAMB': q['characters']['LAMB']}
C['BABYLON'] = {"name": "the woman called Babylon", "ref": "refs/REF-BABYLON-WOMAN.jpg", "voice": "",
  "desc": "a proud, splendid, cold woman of about forty-five with olive skin, a long, hard, handsome face with arched black brows and heavy-lidded dark eyes, black hair pinned up high under a net of gold threads, a broad, plain golden band across her forehead, wearing a high-necked, long-sleeved, floor-length dress of deep purple under a heavy scarlet mantle, both covered with gold ornaments, big precious stones and long strings of pearls, and holding a large golden goblet in her right hand"}
C['SBEAST'] = {"name": "the scarlet beast", "ref": "refs/REF-SCARLET-BEAST.jpg", "voice": "",
  "desc": "the beast with seven heads, now fiery scarlet-red all over: one huge animal with the lean body of a leopard, the broad, heavy, clawed feet of a bear, and exactly seven heads side by side on seven short necks, every head with the wide mouth of a lion, with ten long, dark, curved horns in all and no crowns"}
C['JESUS_K'] = {"name": "Jesus, the rider on the white horse", "ref": "refs/REF-JESUS-RIDER.jpg", "voice": "am_adam 1",
  "desc": "the risen Jesus as king: the same olive-brown face with short beard as before, his short hair and beard white as wool, his eyes like small, clear, blazing flames, on his head four plain, narrow golden circlets one above another, wearing one long, plain, wide-sleeved robe of deep, dark red with a broad golden sash around his chest"}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE', 'DARKV', 'THRONE', 'SEA', 'ELDERSR', 'LION', 'CALF', 'MANF', 'EAGLE', 'SOLEMN', 'ROCKBG', 'NOBLOOD', 'ANGELH', 'PEOPLEW', 'ROBESW', 'EARTHLY', 'LANDH', 'ASHSKY', 'ALTAR']}
try: c = L('s10e01c')
except OSError: c = {'characters': {}, 'blocks': {}, 'selects': {}, 'stills': [], 'clips': []}; print('WAITING for s10e01c (dragon, beast, false prophet)')
def frc(keys, name, text):       # the text (and sheet) of s10e01c if it exists, else a stand-in
    for k in keys:
        if k in c['characters']: C[name] = c['characters'][k]; return
        if k in c['blocks']: B[name] = c['blocks'][k]; return
    B[name] = text; print('WAITING: no', name, 'in s10e01c yet')
frc(['DRAGON'], 'DRAGON', "one huge, fiery-red dragon with seven heads")
frc(['SEAB'], 'BEAST', "the great beast from the sea")
frc(['EARTHB'], 'FALSEP', "the false prophet")
B.update({
 "AG7": "a tall, strong, calm man without age, with short dark hair and a clean-shaven, serious face, in one long, plain, long-sleeved robe of clean, bright white linen with a broad golden sash around his chest, without wings and without a halo",
 "SEVENA": "exactly seven angels, tall, strong, calm men without age with short dark hair and clean-shaven, serious faces, all in long, plain robes of clean, bright white linen with broad golden sashes around their chests, without wings and without haloes, seven in all",
 "BOWL": "one wide, shallow, plain golden bowl",
 "WRATH": "a heavy, dark-red, dimly glowing smoke",
 "TEMPLEH": "a high, plain, square house of pure white-golden stone with one tall, wide doorway, standing on white cloud; no columns, no gable, no dome, no cross",
 "CITYB": "Babylon, a vast, splendid, ancient city of pale gold and rose-coloured stone, with broad stepped terraces, hanging gardens, wide gates and high, thick walls on both sides of a great river; no domes, no spires, no crosses, no modern things",
 "MERCH": "merchants of the ancient world, bearded and clean-shaven men of about fifty, light and dark-skinned, in rich, long robes of green, ochre, blue and brown silk and wool with soft, wound head cloths",
 "KINGSE": "kings of the earth, proud men of about fifty, light and dark-skinned, in long robes of blue, green, ochre and brown with plain golden crowns of different shapes",
 "SAILORS": "shipmasters and sailors, weather-beaten, sunburnt men, bearded and clean-shaven, in short, faded tunics of brown, grey and dull blue",
 "BURNING": "on the far horizon, small and dim, a great city burns, and one immense, black-brown column of smoke rises from it into the sky",
 "WHORSE": "one strong, noble, snow-white horse with a plain leather bridle",
 "ARMYW": "a vast host of riders on white horses, men and women of every nation, bareheaded, in long, plain, pure white linen robes, with empty hands and no weapons",
 "OBG": "Behind there is only a plain, dark, smoky brown background, out of focus",
 "GOLDBG": "Behind there is only plain, soft, formless golden light",
 "EMPTYH": "Every hand is open and empty",
})
VO = {"JN": "bm_lewis -2", "JS": "am_adam 1", "G": "bm_george -2", "EL": "bm_daniel -1", "MU": "af_heart", "MA": "am_fenrir -1", "SG": "bm_fable -1", "AW": "am_echo", "AL": "am_onyx -3", "A7": "am_michael -1", "AB": "am_eric -1", "HV": "bm_george", "KG": "am_puck -2", "MC": "bm_daniel 1", "SM": "am_liam -1", "VT": "am_onyx", "AN": "bm_fable 1"}
R_ = 'REV'
SP = {(R_, 15, 3): 'SG', (R_, 15, 4): 'SG', (R_, 16, 1): 'G', (R_, 16, 5): 'AW', (R_, 16, 6): 'AW', (R_, 16, 7): 'AL', (R_, 16, 15): 'JS', (R_, 16, 17): 'G', (R_, 17, 1): 'A7', (R_, 17, 2): 'A7', **{(R_, 17, v): 'A7' for v in range(7, 19)},
 (R_, 18, 2): 'AB', (R_, 18, 3): 'AB', **{(R_, 18, v): 'HV' for v in range(4, 9)}, (R_, 18, 10): 'KG', (R_, 18, 14): 'MC', (R_, 18, 16): 'MC', (R_, 18, 17): 'MC', (R_, 18, 18): 'SM', (R_, 18, 19): 'SM', **{(R_, 18, v): 'MA' for v in range(21, 24)},
 **{(R_, 19, v): 'MU' for v in (1, 2, 3, 6, 7, 8)}, (R_, 19, 4): 'EL', (R_, 19, 5): 'VT', (R_, 19, 9): 'A7', (R_, 19, 10): 'A7', (R_, 19, 17): 'AN', (R_, 19, 18): 'AN'}
beats([(R_, 15, 1, 8), (R_, 16, 1, 21), (R_, 17, 1, 18), (R_, 18, 1, 24), (R_, 19, 1, 21)], SP)
for b in author._beats:
    for s in b['segs']: s['sp'] = 'JN' if s['sp'] == 'N' else s['sp']          # John himself tells the whole book (s10e01a)
    if b['id'] == 'brev18_15':      # misprint in the BSB snapshot ('grew gaimed wealth from her'): the clause is left out, never corrected
        x, y = b['segs'][0]['text'].split(' and grew gaimed wealth from her '); b['segs'] = [{"sp": "JN", "text": x}, {"sp": "JN", "text": y}]
_reuse = []
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) of another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [k['id'] for k in e['clips'] if k['from'] == still][-1:] or [None]
    n = sum(1 for k in _reuse if (k['ch'], k['v']) == (ch, v)); _reuse.append({"id": f"R{ch}{v:02d}{'abcdef'[n]}", "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = " Nobody turns to look at the viewer. Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted. No one new enters from any side."
KEEP = " The light stays exactly as it is painted: no rays and no figure appear in it."
CLOSED = " All lips stay closed."
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = [
 "Text: Revelation 15:1 to 19:21, complete, one beat per verse, cut from the BSB by program (pipeline/author.py). 18:15: the local BSB snapshot misprints one clause ('grew gaimed wealth from her'); it is left out (ellipsis on screen), restore it if the snapshot is corrected.",
 "Speakers: JN John, who tells the book in the first person (voice of s10e01a); SG the conquerors by the sea of glass; G the voice from the temple (16:1, 16:17); AW the angel of the waters; AL the altar; JS Jesus (16:15); A7 one of the seven angels (17:1 to 18, 19:9-10; that 'he' of 19:9 is this angel is the BSB's own wording, 'the angel'); AB the angel of 18:1-3; HV the voice from heaven (18:4-8); KG the kings; MC the merchants; SM the seamen; MA the mighty angel (18:21-23); MU the multitude; EL the elders and living creatures; VT the voice from the throne; AN the angel in the sun. The voices are guesses at character (D).",
 "Still ids: A = chapter 15, B = 16, C = 17, D = 18, E = 19, then verse and letter; clips V-<still id>. R ids are borrowed pictures ('reuse', fetched at assembly by pipeline/reuse.py). Tags: T from the text, I inferred, D dramatized. Lean unit (budget): things and places have no clip.",
 "RULE of the unit notes: John's visions are painted as he describes them and no interpretive school is chosen. Babylon is painted as an ancient city that is no known city; the seven mountains (17:9) are seven plain mountains; the kings are nobody known from history; Armageddon (16:16) is a wide plain under a ridge, not a named battle.",
 "New sheets: BABYLON (the woman of 17:3-6: fully dressed in purple and scarlet with gold, stones and pearls; the name on her forehead is spoken and not painted, because the painter cannot write it: a plain golden band covers the forehead, I), SBEAST (the scarlet beast of 17:3 with seven heads and ten horns, derived from the beast from the sea of s10e01c, whose form 13:1-2 gives; that both are one beast is the usual reading, I; the blasphemous names are spoken and not painted), JESUS_K (the rider of 19:11-16: white hair and face from 1:14 as in JESUS_R, I; eyes like fire, many crowns, a robe dipped in blood, painted as one deep dark-red robe without any stain or drop). The name on robe and thigh is spoken and not painted.",
 "The false prophet of 16:13 and 19:20 is painted as the second beast of chapter 13, because 19:20 names the same deeds (I). God is only light, voice, smoke and brightness (15:8, 16:1, 16:17, 19:4-5). The Lamb's marriage (19:7-9) is a table and a robe of linen; the bride is not identified.",
 "Violence: the sores are covered arms and bandages, the sea and rivers turn dark red without bodies, 16:6 and 18:24 are clothes, sandals and shadows, 17:16 is an empty throne, a torn mantle and a burning city, 18:13 slaves are people with bound hands and dignity, 19:17-21 birds in the sky, dropped weapons and an empty field: no corpse, no wound, no feeding birds. 16:15 'naked' is a man who keeps his cloak beside him. The immorality of chapters 17 and 18 is spoken and pictured only as cups, feasting and luxury.",
]
finish(ID, "Babylon Falls, the Rider on the White Horse", "Revelation 15-19", C, B, VO, NOTES, ["Every spoken word is Scripture: Revelation 15 to 19, complete except one clause of 18:15.", "The imagery is artistic interpretation."], q['style'])
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(_reuse), 'reused pictures')
n = {}
for s in author._stills:
    m = re.fullmatch(r'([A-E])(\d+)[a-z]', s['id'])
    if m: k = f"brev{'ABCDE'.index(m[1]) + 15}_{m[2]}"; n[k] = n.get(k, 0) + 1
for k in _reuse: x = f"brev{k['ch']}_{k['v']:02d}"; n[x] = n.get(x, 0) + 1
run = 0; pics = 0
for b in author._beats:
    t = sum(len(s['text'].split()) for s in b['segs']) * .42 + .9
    if n.get(b['id'], 0): run, pics = t, n[b['id']]
    else: run += t
    if run / max(pics, 1) > 14.5: print('LONG', b['id'], round(run / max(pics, 1), 1), 's a picture')
