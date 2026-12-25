#!/usr/bin/env python3
"""Builds episodes/s05e04b/episode.json (2 Samuel 14-15, Psalm 3). Run from the repo root. Keeps `selects` of an existing file."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
ID = 's05e04b'; path = f'episodes/{ID}/episode.json'
a = lambda i: json.load(open(f'episodes/{i}/episode.json'))
f = a('s05e04a'); cc = a('s05e03c'); dd = a('s05e03d'); aa = a('s05e03a'); g = a('s05e02d')
old = json.load(open(path)) if os.path.exists(path) else {}

# ---------- characters
C = {k: f['characters'][k] for k in ['DAVID_50', 'JOAB_50', 'ABSALOM']}
C['ARK'] = cc['characters']['ARK']; C['ZADOK'] = cc['characters']['ZADOK']; C['ABIATHAR'] = g['characters']['ABIATHAR']
def N(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
N('TEKOA', 'the wise woman of Tekoa', 'REF-WOMAN-TEKOA', 'bf_emma', "the wise woman of Tekoa, an unmistakably mature Israelite woman of about fifty-five with weathered olive-brown skin, a long, clever, deeply lined face with high cheekbones, a strong nose and keen, watchful dark-brown eyes, grey-streaked black hair partly seen under a frayed black wool head shawl, wearing an ankle-length long-sleeved mourning dress of coarse, faded black wool with a rope belt, barefoot, without any jewelry")
N('HUSHAI', 'Hushai the Archite', 'REF-HUSHAI', 'bm_daniel', "Hushai the Archite, the king's friend, a stout, short-necked Israelite man of about sixty with warm olive-brown skin, a round, wrinkled, good-humoured face with a broad nose, bushy grey brows and shrewd, kind brown eyes, a bald crown with a ring of curly grey hair and a wide, curly grey beard, wearing an ankle-length long-sleeved robe of dull brick-red wool with a cream sash, a grey-brown wool mantle and leather sandals")
C['HUSHAI_T'] = dict(C['HUSHAI'], desc="Hushai the Archite, the king's friend, a stout, short-necked Israelite man of about sixty with warm olive-brown skin, a round, wrinkled face with a broad nose, bushy grey brows and kind brown eyes, a bald crown with a ring of curly grey hair and a wide, curly grey beard; he is in mourning: his ankle-length brick-red wool robe is torn open at the neck down to the breast over a cream undertunic, and grey dust and earth lie on his bald head, his hair and his shoulders; no mantle")
N('AHITHOPHEL', 'Ahithophel the Gilonite', 'REF-AHITHOPHEL', 'bm_lewis', "Ahithophel the Gilonite, the king's counselor, a tall, thin, stooping Israelite man of about sixty-five with pale olive skin, a long, cold, intelligent face with hollow cheeks, a thin high-bridged nose, thin lips and heavy-lidded, piercing grey eyes, straight iron-grey hair to his collar and a long, thin, pointed grey beard, wearing an ankle-length long-sleeved robe of very dark green wool with a black sash, a black wool mantle and leather sandals")
N('ITTAI', 'Ittai the Gittite', 'REF-ITTAI', 'am_onyx', "Ittai the Gittite, a Philistine captain of about forty-five, tall and heavy-boned, clean-shaven, with sun-browned olive skin, a broad, frank face with a flat, once-broken nose, a pale scar through his left brow and steady light-brown eyes, short straight grey-brown hair, bareheaded, wearing a knee-length tunic of dull red wool, a plain brown leather corselet, bronze armlets, a wide leather belt with a short bronze sword in a plain sheath, and leather sandals laced to the shin")
N('ZADOK_50', 'Zadok', 'REF-ZADOK-FIFTY', 'bm_fable', "Zadok the priest at about fifty-five, a tall, upright, broad-browed Israelite man with warm olive-brown skin, a calm, lined face, steady dark eyes, a straight nose, short grey hair and a full, neatly trimmed beard that is mostly grey, wearing an ankle-length long-sleeved robe of white linen, over it a plain white linen ephod tied with a white linen sash, and a plain wrapped white linen cap, barefoot")
N('ABIATHAR_50', 'Abiathar the priest', 'REF-ABIATHAR-FIFTY', 'am_liam 1', "Abiathar the priest at about fifty, a slight, fine-boned Israelite man with light olive-brown skin, a narrow, sensitive, careworn face with large, dark, grieving eyes under thin arched brows, thinning curly hair and a short, soft beard, both black mixed with much grey, wearing an ankle-length long-sleeved robe of white linen with a white linen sash, and a plain brown wool cloak over his shoulders, bareheaded, and simple leather sandals")
N('AHIMAAZ', 'Ahimaaz', 'REF-AHIMAAZ', 'am_michael', "Ahimaaz the son of Zadok, a tall, long-legged, lean Israelite man of about twenty-five, a runner, with warm olive-brown skin, a broad brow, an eager, open face with bright dark eyes and a straight nose, short black hair and a short, thin black beard, wearing a knee-length long-sleeved tunic of white linen with a blue cord belt, bareheaded, and leather sandals")
N('JONATHAN_A', 'Jonathan son of Abiathar', 'REF-JONATHAN-PRIEST', 'am_echo 1', "Jonathan the son of Abiathar, a slight, wiry Israelite man of about twenty-five with light olive-brown skin, a narrow, watchful face with large dark eyes under thin arched brows, thick curly black hair and a short, soft black beard, wearing a knee-length long-sleeved tunic of cream wool with a brown leather belt, a short brown cloak, bareheaded, and leather sandals")
N('DAVID_F', 'David', 'REF-DAVID-FLIGHT', 'am_puck', "King David in flight, a man of about fifty with a ruddy, weathered, deeply lined face, clear eyes red with weeping and a short, full auburn beard streaked with much grey, his head covered with the fold of his long dark-blue wool mantle drawn over his curly half-grey hair like a hood, without the gold band and without any gold, wearing an ankle-length long-sleeved robe of undyed cream wool with a dark-blue woven border and a wide brown leather belt, barefoot, his feet dusty")
B = {k: f['blocks'][k] for k in ['HANDS', 'NOHALO', 'ONE', 'TWO', 'THREE', 'NOBLOOD', 'EMPTY', 'SHEETBG', 'MEMORY', 'IMAGINED', 'OPENBG', 'CITY', 'PALACE', 'PALROOM', 'PALBG', 'WINDOW', 'TENT', 'NOSWORD', 'COURT', 'STREETBG', 'MIGHTY', 'NODEAD', 'SERVK', 'CHAMBERBG']}
B.update({k: cc['blocks'][k] for k in ['FORMLESS', 'ALTAR', 'LEVITES', 'NOHANDS', 'ARKSMALL', 'GODLIGHT', 'MAIDS']})
B.update({k: dd['blocks'][k] for k in ['THRONE', 'GUARDSD', 'NOROME', 'ISRAEL', 'FARM', 'TENTIN']})
B['HEBRON'] = aa['blocks']['HEBRON']
B.update({
 "UNARMED": "No one holds a weapon or a pole",
 "THRONEB": "Behind there are only a smooth pale stone wall and a plain, high-backed chair of red-brown cedar wood: indoors, no windows, no animals, no pictures",
 "CLAN": "angry Israelite kinsmen, bearded men of thirty to sixty with warm olive-brown skin, in knee-length wool tunics of brown, grey and ochre",
 "SONB": "her only remaining son, a frightened young man of about twenty with warm olive-brown skin, curly black hair and a thin short beard, in a torn knee-length tunic of grey wool",
 "SHELTER": "Behind there is only a dim, bare wall of rough field stone: indoors, no windows, no pictures",
 "AHOUSE": "Absalom's house: a large, plain, flat-roofed two-storey house of pale stone with a wide cedar-wood door; no arches, no domes, no columns",
 "AROOM": "a plain, rich room with walls of smooth pale stone, a crimson woven rug and low cushions; no carving, no pictures, no writing",
 "AROOMBG": "Behind there is only a smooth pale stone wall with a crimson woven cloth hanging on it: indoors, no windows, no pictures, no writing",
 "BARLEY": "a wide field of ripe, pale-gold barley with a low wall of field stones along one side, on a hillside under the open sky",
 "YMEN": f['blocks']['YMEN'],
 "GATE": "the gate of the city: one plain, heavy timber gate standing open in a high wall of huge, rough, pale boulders, without arch and without towers",
 "ROADBG": "Behind there are only a high wall of huge, rough, pale boulders and a dusty road, out of focus: no arches, no columns",
 "CHARIOT": "one light two-wheeled chariot of dark wood with spoked wheels, drawn by two brown horses in plain leather harness",
 "RUNNERS": "a long, close double line of strong, short-bearded Israelite men in knee-length crimson-brown tunics with leather belts, bareheaded, without spears and without shields",
 "PETIT": "an Israelite countryman of about forty with warm olive-brown skin and a full dark beard, in a patched knee-length tunic of brown wool with a cloth bundle over his shoulder",
 "FOLK": "the king's household and people in flight: Israelite men, women, children and old people with warm olive-brown skin, in plain wool clothes of cream, brown, grey, ochre and grey-blue, many with bundles on their backs, a few loaded donkeys among them",
 "GITT": "warriors from Gath, clean-shaven men with olive-brown skin, each wearing a feather crown: a plain bronze head band from which one dense, even ring of short, stiff, upright reddish-brown feathers rises straight up all round the head like a tall brush with a flat top; no metal helmet, no crest, no plume, no loose long feathers; short dull-red kilts and plain brown leather corselets, with long spears held upright and round hide shields",
 "KIDRON": "the Kidron Valley: a deep, narrow, stony valley with a thin, shallow brook at its bottom, between the city on its steep ridge and a long hill with olive trees",
 "OLIVES": "the Mount of Olives: a long, high, pale limestone hill covered with old, grey-green olive trees, with a stony path winding up its side",
 "OLIVEBG": "Behind there are only old grey-green olive trees and a pale stony hillside: no walls, no buildings, no animals",
 "LASTHOUSE": "one small, plain, flat-roofed house of pale field stone, the last house of the town, beside a road that leads down into a valley; no other building near it",
 "DESERTD": "the wilderness of Judah: bare, folded, tawny hills and deep dry gullies falling away toward a far, hazy river valley; no trees, no buildings",
 "CARRY": "Seen from the front: four bearded Israelite men in ankle-length long-sleeved white linen robes come toward us, two in front and two behind, upright, and carry on top of their shoulders, close beside their necks, two long gold-covered poles, their raised hands steadying the poles at the height of their ears. On these poles, high between them, rides {ARK}: the whole golden chest is above the men's shoulders, its lid higher than their heads. Nobody carries a pole at the hip or in lowered hands, and there are no other poles. Exactly four men in white",
 "ONLYD": "Only David wears a dark-blue mantle",
 "HORN": "a plain, curved ram's horn",
 "GRAVE": "Every face is grave and nobody smiles",
})
VO = {"D": "am_puck", "J": f['voices']['J'], "AB": f['voices']['AB'], "W": "bf_emma", "IS": "am_michael", "MS": "am_liam", "SV": "am_echo", "IT": "am_onyx"}

# ---------- beats, cut from the BSB by program: outside the double quotes the narrator, inside the speakers in order of the opening quotes
SP = {(14, 2): 'J', (14, 4): 'W', (14, 5): 'D W W', (14, 8): 'D D', (14, 9): 'W', (14, 10): 'D D', (14, 11): 'W W D D', (14, 12): 'W D', (14, 13): 'W', (14, 18): 'D W', (14, 19): 'D W',
      (14, 21): 'D', (14, 22): 'J J', (14, 24): 'D', (14, 30): 'AB', (14, 31): 'J', (14, 32): 'AB AB',
      (15, 2): 'AB IS', (15, 3): 'AB', (15, 4): 'AB', (15, 7): 'AB', (15, 9): 'D', (15, 10): 'AB', (15, 13): 'MS', (15, 14): 'D', (15, 15): 'SV', (15, 19): 'D', (15, 21): 'IT', (15, 22): 'D',
      (15, 25): 'D', (15, 27): 'D', (15, 31): 'MS D', (15, 33): 'D'}
beats = []; cur = None; said = 0
for ch, n in ((14, 33), (15, 37)):
    for v in range(1, n + 1):
        t = bsb.verse('2SA', ch, v); segs = []; q = SP.get((ch, v), '').split()
        for part in re.split('([“”])', t):
            if part == '“': assert cur is None, (ch, v); cur = q.pop(0)
            elif part == '”': assert cur, (ch, v); cur = None
            elif part.strip(): segs.append({"sp": cur or 'N', "text": part.strip()}); said += len(part.split())
        assert not q, (ch, v, q)
        assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', t).split(), (ch, v)
        beats.append({"id": f"b{ch}_{v:02d}", "ref": {"book": "2SA", "ch": ch, "v": [v, v]}, "segs": segs})
assert cur is None
for v in range(1, 9):
    t = bsb.verse('PSA', 3, v); t = re.sub(r'\s*Selah$', '', t); q = re.split('[“”]', t); said += len(t.split())
    beats.append({"id": f"p3_{v:02d}", "ref": {"book": "PSA", "ch": 3, "v": [v, v]}, "segs": [{"sp": "D", "text": x.strip()} for x in q if x.strip()]})
print(len(beats), 'beats', said, 'words')

# ---------- pictures
stills, clips = [], []
ST = " Camera holds perfectly steady: no zoom, no push-in, no pull-back."; T = " Keep the oil-painting look and the same faces. No new people or objects appear."
CAPE = " The blue mantle hangs still against his body; it does not blow, lift, spread or open like a cape."
LIPS = " Lips barely part: no mouth opens wide and no teeth show."
SHUT = " His mouth stays closed and his face stays as grave as it is painted; he does not smile."
CALM = " The painted sky is a still painting and stays exactly as it is."
AIR = " The air stays clear: no dust, no smoke, no mist."
DRY = " The face stays exactly as it is painted."
STILL = "A still life: nothing moves."
BACKS = " We see only backs; nobody turns round."
KEEP = " Everyone stays in the same place and keeps the same size."
def S(i, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})
def SHEET(i, key, refs, extra=''):
    stills.append({"id": i, "tag": "REF", "refs": refs, "prompt": "Character reference sheet of {" + key + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. " + extra + " One person only, shown twice, empty hands. {SHEETBG}."})
SHEET('REF-WOMAN-TEKOA', 'TEKOA', [], 'She is clearly an ageing, mature woman.')
SHEET('REF-HUSHAI', 'HUSHAI', [])
SHEET('REF-AHITHOPHEL', 'AHITHOPHEL', [])
SHEET('REF-ITTAI', 'ITTAI', [], 'He has no beard and no moustache at all.')
SHEET('REF-ZADOK-FIFTY', 'ZADOK_50', ['ZADOK'], "The attached portrait shows him twenty-five years younger. Now he is clearly fifty-five: deep lines on the brow, crow's feet, and his hair and beard have turned mostly grey.")
SHEET('REF-ABIATHAR-FIFTY', 'ABIATHAR_50', ['ABIATHAR'], "The attached portrait shows him twenty-five years younger. Now he is clearly fifty: a careworn face with deep lines, thinning hair, and much grey in his hair and beard.")
SHEET('REF-AHIMAAZ', 'AHIMAAZ', [], 'He is a grown man, not a boy.')
SHEET('REF-JONATHAN-PRIEST', 'JONATHAN_A', [], 'He is a grown man, not a boy.')
SHEET('REF-DAVID-FLIGHT', 'DAVID_F', ['DAVID_50'], 'He is barefoot and his head is covered; there is no gold band and no gold pin anywhere.')

# ===== 2 Samuel 14
S('E01a', 'T', ['DAVID_50'], "{DAVID_50}, stands alone at {WINDOW}, seen from inside a plain cedar-panelled room, and looks out toward far blue hills in the north, longing in his face. {ONE}. {NOHALO}. Medium view.",
  "He stands still and looks out into the distance; he breathes slowly." + SHUT + CAPE)
S('E01b', 'T', ['JOAB_50'], "{JOAB_50}, stands in a doorway of plain cedar wood with folded arms and watches someone inside the room, outside the picture, with narrowed, thoughtful eyes. {ONE}. {PALBG}. Medium-close view.",
  "He stands with folded arms and watches; only his eyes move a little." + SHUT)
S('E01c', 'I', ['ABSALOM'], "Far from home: {ABSALOM}, sits alone on a stone bench on a green hillside of dark volcanic rocks above a wide blue lake, and looks away to the south. {ONE}. No town, no boats. {NOHALO}. Wide view.",
  "He sits still and looks into the distance; the water below is a still painted surface." + SHUT + CALM)
S('E02a', 'T', [], "A rider on a brown mule, one of {SERVK}, comes up a stony path toward a small hill village of low, flat-roofed stone houses at the edge of bare, tawny desert hills. {ONE}. {UNARMED}. Very wide view.",
  "The rider sits on the mule, which walks two or three slow steps up the path in the direction it already faces." + AIR + CALM)
S('E02b', 'T', ['JOAB_50', 'TEKOA'], "On the left {JOAB_50}, leans toward {TEKOA}, who stands on the right and listens with lowered head and sharp, attentive eyes; he instructs her in a low voice, one finger raised. {TWO}. {SHELTER}. Medium view.",
  "The grey-bearded man on the left speaks low, his finger raised and still; the woman on the right listens and nods once. They do not touch." + LIPS)
S('E02c', 'T', ['TEKOA'], "{TEKOA}, sits on a low stool and draws the frayed black shawl over her hair; a small clay oil flask stands closed and unused on a stone shelf beside her. {ONE}. {SHELTER}. Medium view.",
  "She slowly draws the shawl a little further over her hair with both hands and lowers her hands again. The flask stays closed on the shelf.")
S('E03a', 'T', ['JOAB_50', 'TEKOA'], "Close view of two faces in shadow: on the left {JOAB_50}, speaks almost into the ear of {TEKOA}, on the right, whose lips silently shape the words after him. {TWO}. {SHELTER}. Close view.",
  "He speaks low; she listens with lowered eyes and her lips move faintly." + LIPS + " They do not touch.")
S('E03b', 'T', ['TEKOA'], "{TEKOA}, seen from behind, small, walks alone up a stepped street toward {PALACE}. {ONE}. Wide view.",
  "The woman takes two slow steps up the street, away from us, and stays small; she never turns round." + CALM)
S('E04a', 'T', ['DAVID_50', 'TEKOA'], "In {PALROOM}: on the right {DAVID_50}, sits on {THRONE}, and on the left before him {TEKOA}, lies facedown on the stone floor, knees, hands and forehead on the ground. {TWO}. {NOHALO}. Wide view, from the side.",
  "The woman stays facedown on the floor, breathing; the king looks down at her and does not rise." + CAPE)
S('E04b', 'T', ['TEKOA'], "Close view of {TEKOA}, on her knees, lifting a grief-worn, pleading face, both open hands held out. {ONE}. {PALBG}. {NOHALO}. Medium-close view.",
  "She pleads in a low voice, her open hands held out and almost still." + LIPS + DRY)
S('E05a', 'T', ['DAVID_50'], "{DAVID_50}, sitting on {THRONE}, leans forward with a kind, questioning look and one open hand toward someone kneeling before him, outside the picture. {ONE}. {PALBG}. {NOHALO}. Medium view.",
  "He leans forward and speaks gently, his open hand still." + LIPS + CAPE)
S('E05b', 'T', ['TEKOA'], "{TEKOA}, kneels upright on a stone floor, her hands crossed on her breast, her eyes lowered, telling her sorrow. {ONE}. {PALBG}. {NOHALO}. Medium view.",
  "She speaks low with lowered eyes, her hands crossed on her breast." + LIPS + DRY)
S('E06a', 'I', [], "{IMAGINED}. In a stubble field two brothers, young Israelite men with short dark beards, one in a grey and one in a brown wool tunic, grip each other by the shoulders and wrestle in anger; round them only the empty field. {TWO}. {NOSWORD}. {NOBLOOD}. Medium-wide view.",
  "The two men strain against each other, gripping each other by the shoulders, always two separate men; neither falls." + CALM)
S('E06b', 'I', [], "{IMAGINED}. The same empty stubble field at dusk: a young man in a grey wool tunic stands alone with sunken head and looks at a brown wool cloak that covers a still shape on the ground. {ONE} standing. No face and no hand of the other is seen. {NOBLOOD}. Wide view.",
  "He stands with sunken head and does not move. The covered shape lies completely still." + CALM)
S('E07a', 'I', ['TEKOA'], "{IMAGINED}. {TEKOA}, stands with arms spread wide in the low doorway of a small stone house and shields {SONB}, behind her, from {CLAN}, who press toward them with raised empty hands. {NOSWORD}. Medium-wide view.",
  "The woman stands firm with her arms spread; the men in front of her shake their raised empty hands a little and come no nearer." + KEEP)
S('E07b', 'I', [], "Close view of a clay hearth in a dark, poor room: grey, cold ash and in the middle of it one single small ember that still glows red. {EMPTY}. Close view.",
  "Only the one small ember glows softly; it stays the same small size and no flame rises from it. The ash lies still.")
S('E07c', 'T', ['TEKOA'], "Close portrait of {TEKOA}, her eyes lifted now, her voice near breaking, one hand closed on her breast as if holding something small. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "She speaks low and earnestly, her closed hand on her breast." + LIPS + DRY)
S('E08a', 'T', ['DAVID_50'], "{DAVID_50}, sitting on {THRONE}, moved, lifts his right hand, palm open, in promise. {ONE}. {PALBG}. {NOHALO}. Medium view, from the front.",
  "He holds his open hand lifted and still and speaks calmly." + LIPS + CAPE)
S('E09a', 'T', ['DAVID_50', 'TEKOA'], "On the left {TEKOA}, does not go: she stays kneeling and lays one hand flat on her own breast, looking up; on the right {DAVID_50}, half risen from {THRONE}, stops and looks at her, surprised. {TWO}. {PALBG}. {NOHALO}. Medium-wide view.",
  "The woman speaks low, her hand on her own breast; the king stands still and listens. They do not touch." + LIPS + CAPE)
S('E10a', 'T', ['DAVID_50'], "Close view of {DAVID_50}, firm and protective, his jaw set, giving his word. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "He speaks firmly in a low voice; his eyes stay natural." + LIPS + CAPE)
S('E11a', 'T', ['TEKOA'], "{TEKOA}, kneeling, clasps both hands before her face and begs with all her strength, her eyes fixed on the king outside the picture. {ONE}. {PALBG}. {NOHALO}. Medium-close view.",
  "She holds her clasped hands still and pleads in a low voice." + LIPS + DRY)
S('E11b', 'I', [], "{IMAGINED}. A grim, bearded Israelite man of about forty-five in a dark-brown wool tunic, the avenger of blood, strides alone along a hill road, a sheathed dagger at his belt. {ONE}. {OPENBG}. Medium-wide view.",
  "He walks two slow steps on in the direction he already goes, his hands hanging empty. The dagger stays in its sheath." + CALM)
S('E11c', 'T', ['DAVID_50'], "{DAVID_50}, stands before {THRONE}, his right hand raised high toward heaven in a solemn oath. {ONE}. {PALBG}. {NOHALO}. Medium view.",
  "He keeps his right hand raised and still and speaks solemnly." + LIPS + CAPE)
S('E11d', 'I', [], "Close view: the sunburnt neck and curly black hair of a young man bent forward, and an old mother's thin hand from a black wool sleeve laid protectingly on his hair. No faces. {SHELTER}. Close view.",
  "The old hand rests quite still on the dark curly hair. No hair falls.")
S('E12a', 'T', ['DAVID_50', 'TEKOA'], "In {PALROOM}: on the left {TEKOA}, has risen and stands upright, changed, no longer weeping, one finger lifted to ask for one more word; on the right {DAVID_50}, seated on {THRONE}, nods to her. {TWO}. {NOHALO}. Wide view.",
  "The king nods once; the woman stands upright and calm, her finger lifted." + CAPE + " They do not touch.")
S('E13a', 'T', ['TEKOA'], "Close portrait of {TEKOA}, standing, looking straight and fearlessly at the king outside the picture, grave and wise. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "She speaks low and clearly; her gaze does not waver." + LIPS)
S('E13b', 'T', ['DAVID_50'], "Close view of {DAVID_50}, struck: his eyes widen a little and his lips close as he understands that the story is about himself. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "His brow draws together slowly and he breathes in; his eyes stay natural." + SHUT + CAPE)
S('E13c', 'T', ['ABSALOM'], "{MEMORY}. {ABSALOM}, stands alone at a foreign city's low wall of black basalt stones at evening, his back half turned to us, looking toward far-off hills. {ONE}. {NOHALO}. Wide view.",
  "He stands still and looks at the far hills; his long hair hangs still." + CALM)
S('E14a', 'T', [], "Close view of dry, cracked, pale earth: a clay jar lies overturned, empty, and before it a wide dark, wet stain where the water has just sunk into the ground. {EMPTY}. Close view.",
  STILL + " The dark wet stain in the earth stays the same size; no water flows and nothing glitters.")
S('E14b', 'I', [], "Dawn over a lonely desert road that winds from far bare hills toward a small, lit stone house with an open door in the foreground, and on the road one tiny figure coming home. {ONE}. No town. Very wide view.",
  "The tiny figure on the road hardly moves and stays tiny and far away. The door stays open." + CALM)
S('E15a', 'T', ['TEKOA'], "{TEKOA}, half view from the side, standing, both palms turned up, explaining herself humbly. {ONE}. {PALBG}. {NOHALO}. Medium view.",
  "She speaks humbly, her upturned palms almost still." + LIPS)
S('E15b', 'I', [], "Israelite village people, bearded men and women with linen head scarves in plain brown and grey wool, stand close together in a narrow street and whisper, with mistrustful looks to the side. {UNARMED}. {STREETBG}. Medium view.",
  "The people stand close and whisper; small movements of the heads." + KEEP + LIPS)
S('E16a', 'I', ['TEKOA'], "{IMAGINED}. In front of a small stone house on a terraced hill {TEKOA}, and {SONB}, stand side by side, safe, among their own vines, and look over their land. {TWO}. {UNARMED}. Medium-wide view.",
  "Mother and son stand side by side and look over the land; both stay where they are." + CALM)
S('E17a', 'T', ['DAVID_50', 'TEKOA'], "On the left {TEKOA}, bows her head and lays her hand on her heart before {DAVID_50}, who sits on the right on {THRONE}, chin on his hand, listening with growing suspicion. {TWO}. {PALBG}. {NOHALO}. Medium view.",
  "The woman speaks with bowed head; the king listens, his chin on his hand, and narrows his eyes a little." + LIPS + CAPE)
S('E18a', 'T', ['DAVID_50'], "{DAVID_50}, has risen from {THRONE}, and looks down searchingly at someone before him, outside the picture, one finger raised. {ONE}. {PALBG}. {NOHALO}. Medium view.",
  "He stands still with one finger raised and speaks slowly." + LIPS + CAPE)
S('E19a', 'T', ['DAVID_50'], "Close view of {DAVID_50}, a knowing look in his eyes, his head tilted slightly, asking a question to which he already has the answer. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "He asks quietly and waits; his eyes stay natural." + LIPS + CAPE)
S('E19b', 'T', ['TEKOA'], "Close view of {TEKOA}, caught, but unashamed: she lifts her brows and opens both hands in admission. {ONE}. {PALBG}. {NOHALO}. Medium-close view.",
  "She answers calmly, her open hands still." + LIPS)
S('E19c', 'T', ['JOAB_50'], "In the shadow behind a cedar-wood post at the back of a large room {JOAB_50}, stands and listens, half hidden, his face tense. {ONE}. {PALBG}. Medium view.",
  "He stands half hidden and listens without moving; only his eyes turn a little." + SHUT)
S('E20a', 'I', ['DAVID_50'], "{DAVID_50}, stands on the roof terrace of his house at evening and looks out over the whole land, hills and villages to the horizon. {ONE}. He is seen from behind. {NOHALO}. Very wide view.",
  "He stands still and looks out over the land; he never turns round." + CAPE + CALM)
S('E21a', 'T', ['DAVID_50', 'JOAB_50'], "In {PALROOM}: on the left {DAVID_50}, stands before {THRONE}, and speaks with one hand stretched toward the door; on the right {JOAB_50}, stands upright before him and listens. {TWO}. {NOHALO}. Wide view.",
  "The king speaks, his hand stretched toward the door and still; the commander stands and listens. They do not touch." + LIPS + CAPE)
S('E22a', 'T', ['DAVID_50', 'JOAB_50'], "In {PALROOM}: on the right {JOAB_50}, lies facedown on the stone floor, knees, hands and forehead on the ground, before {DAVID_50}, who stands on the left. {TWO}. {NOHALO}. Wide view, from the side.",
  "The commander stays facedown on the floor; the king looks down at him and stands still." + CAPE)
S('E22b', 'T', ['JOAB_50'], "Close view of {JOAB_50}, kneeling, his hard face lifted with relief and satisfaction. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "He speaks low, looking up." + LIPS)
S('E23a', 'T', ['JOAB_50', 'ABSALOM'], "On a hill road two men ride side by side on dark-brown mules toward us: on the left {JOAB_50}, on the right {ABSALOM}. {TWO}. Two mules. Behind there are only green hills and sky. Medium-wide view.",
  "The two men sit on the mules, which take a few slow steps on the spot and stay the same size." + CALM + AIR)
S('E23b', 'T', ['ABSALOM'], "From a hilltop {ABSALOM}, seen from behind, looks across a deep valley at {CITY}. {ONE}. Morning light. Very wide view.",
  "He stands still and looks at the city; he never turns round; his long hair hangs still." + CALM)
S('E24a', 'T', ['DAVID_50'], "{DAVID_50}, stands with his back turned to an open door, his face hard and sad, one hand raised in refusal. {ONE}. {PALBG}. {NOHALO}. Medium view.",
  "He stands with his hand raised in refusal and speaks one low sentence." + LIPS + CAPE)
S('E24b', 'T', ['ABSALOM'], "{ABSALOM}, stands alone in the street before the closed cedar-wood door of a large plain house of pale stone. {ONE}. He looks at the shut door. {NOHALO}. Wide view, from the side.",
  "He stands and looks at the closed door, which stays shut." + SHUT)
S('E24c', 'T', ['ABSALOM'], "{ABSALOM}, sits alone in {AROOM}, his elbows on his knees, brooding. {ONE}. {NOHALO}. Medium-wide view.",
  "He sits still and broods, looking at the floor." + SHUT)
S('E25a', 'T', ['ABSALOM'], "{ABSALOM}, walks tall through a sunny street, and {ISRAEL}, on both sides turn their heads and look at him in admiration. He is the only man with long hair. {UNARMED}. {STREETBG}. Wide view.",
  "He takes two slow steps toward us and stays fully in the picture; the people turn their heads and look at him.")
S('E25b', 'T', ['ABSALOM'], "Portrait of {ABSALOM}, in clear daylight, head and shoulders, flawless and proud, looking past us. {ONE}. {STREETBG}. {NOHALO}. Close view.",
  "He turns his head very slightly and looks past us; his hair hangs still." + SHUT)
S('E26a', 'T', ['ABSALOM'], "{ABSALOM}, sits on a stool in {AROOM}, while a grey-bearded servant in a brown tunic stands behind him and cuts his long hair with a small, dull bronze blade; long, thick dark locks lie on a white cloth on the floor. {TWO}. Medium view.",
  "The servant holds one long lock and the small dull blade; his hands move a very little. The seated man sits still. No hair flies.")
S('E26b', 'T', [], "Close view: a plain balance scale of dark wood and bronze on a table; in one pan lies a great coil of thick, wavy black-brown hair, in the other a row of smooth, round, dull stone weights; the beam is level. {EMPTY}. Close view.",
  "The two pans of the scale hang level and sway a very little. The hair and the stones lie still; the stones stay dull stone.")
S('E27a', 'T', ['ABSALOM'], "In {AROOM}: {ABSALOM}, sits on a rug with his four small children: three little boys in cream, ochre and blue wool tunics on his left side and one little girl in a dull-red dress leaning on his right knee. Exactly one man, three boys and one girl. {NOHALO}. Medium-wide view.",
  "The father looks at the children; the girl leans on his knee; the three boys sit. Exactly one man, three boys and one girl from beginning to end. Everyone stays seated.")
S('E27b', 'T', [], "Seen some years later: Tamar, Absalom's daughter, now a grown, beautiful woman of about twenty-five with warm olive skin, grey-green eyes, strong cheekbones and black-brown hair pinned up under a cream linen head shawl, in an ankle-length, high-necked, long-sleeved dress of dull red wool, stands in a doorway of pale stone. {ONE}. {NOHALO}. Medium view.",
  "She stands calmly in the doorway and looks to the side; her mouth stays closed.")
S('E28a', 'T', ['ABSALOM'], "Evening: {ABSALOM}, stands on the flat roof of his house and looks across the roofs of the town at the lit upper windows of a larger house of pale stone on the height. {ONE}. He is seen from behind. Wide view.",
  "He stands still and looks across the roofs; he never turns round. The small lights stay as they are painted." + CALM)
S('E28b', 'I', [], "The bare branches of a fig tree in winter rain light beside a closed cedar-wood door of a house of pale stone, wet steps, no one there. {EMPTY}. Medium view.",
  STILL + CALM)
S('E29a', 'T', ['ABSALOM'], "{ABSALOM}, in {AROOM}, impatient, speaks to a bearded servant in a dark-grey knee-length tunic, who bows to go. {TWO}. {NOSWORD}. Medium view.",
  "The long-haired man speaks low and points once toward the side; the servant keeps his head bowed." + LIPS)
S('E29b', 'T', ['JOAB_50'], "{JOAB_50}, stands in front of the plain wooden door of his own stone house with folded arms and shakes his head at a servant in a dark-grey tunic, who stands before him, seen from behind. {TWO}. {STREETBG}. Medium view.",
  "The commander shakes his head slowly once, his arms folded; the servant stands still with his back to us." + SHUT)
S('E30a', 'T', ['ABSALOM'], "{ABSALOM}, stands with three of {YMEN}, on a rise beside a low stone wall and points down at {BARLEY}; his face is cold. No fire yet. Medium-wide view.",
  "He keeps his arm pointed at the field and speaks low; the three servants look where he points. The barley stands still." + LIPS)
S('E30b', 'T', [], "Two of {YMEN}, bend down at the edge of {BARLEY}, and hold burning torches of twisted straw to the dry stalks, where the first small flames catch. {TWO}. Medium view.",
  "The two men hold their torches to the stalks; small painted flames burn there and stay small. No sparks and no explosion.")
S('E30c', 'T', [], "At dusk {BARLEY}, is burning along one whole side with a low, golden-red wall of fire under dark smoke. {EMPTY}. Very wide view.",
  "The low fire burns steadily along the field and stays the same height; the dark smoke stays as it is painted. No sparks and no explosion.")
S('E31a', 'T', ['JOAB_50', 'ABSALOM'], "In {AROOM}: on the left {JOAB_50}, has stormed in and stands there furious, one arm flung out toward the door behind him; on the right {ABSALOM}, sits on a cushion, perfectly calm, and looks up at him. {TWO}. {NOSWORD}. {NOHALO}. Medium-wide view.",
  "The grey-bearded man speaks angrily, his arm held out toward the door; the seated man looks up calmly and does not move." + LIPS)
S('E32a', 'T', ['ABSALOM'], "{ABSALOM}, standing now, one open hand held out, answers with cool insistence someone outside the picture. {ONE}. {AROOMBG}. {NOHALO}. Medium view.",
  "He speaks calmly and insistently, his open hand still." + LIPS)
S('E32b', 'T', ['ABSALOM'], "Close portrait of {ABSALOM}, his handsome face hard and burning with wounded pride. {ONE}. {AROOMBG}. {NOHALO}. Close view.",
  "He speaks low and bitterly; his eyes stay natural." + LIPS)
S('E33a', 'T', ['DAVID_50', 'JOAB_50'], "In {PALROOM}: on the right {JOAB_50}, stands and reports, one hand toward the door; on the left {DAVID_50}, sits on {THRONE}, and listens with bowed head. {TWO}. {NOHALO}. Medium-wide view.",
  "The commander speaks low; the king listens with bowed head and slowly lifts his face." + LIPS + CAPE)
S('E33b', 'T', ['DAVID_50', 'ABSALOM'], "In {PALROOM}: on the right {ABSALOM}, lies facedown on the stone floor, knees, hands and forehead on the ground, his great mass of hair spread over his shoulders, before {DAVID_50}, who has risen from {THRONE}, on the left. {TWO}. {NOHALO}. Wide view, from the side.",
  "The son stays facedown on the floor; the father stands still and looks down at him." + CAPE)
S('E33c', 'T', ['DAVID_50', 'ABSALOM'], "Close view of two men: on the left {DAVID_50}, holds {ABSALOM}, on the right, by the shoulders and kisses him on the cheek, the father's eyes closed, the son's eyes open and cold, looking past him. {TWO}. {PALBG}. {NOHALO}. Close view.",
  "The father holds his son by the shoulders, his eyes closed; the son's open eyes look past him. Both stay almost still and nobody smiles.")

# ===== 2 Samuel 15
S('F01a', 'T', ['ABSALOM'], "{ABSALOM}, stands upright in {CHARIOT}, holding the reins, on a broad road before a high wall of huge, rough, pale boulders; {RUNNERS}, run ahead of him. Exactly one chariot. Very wide view, from the side.",
  "The runners and the chariot move slowly on in the direction they already face and stay in the picture; the man in the chariot stands still." + AIR + CALM)
S('F01b', 'T', [], "{RUNNERS}, run toward us through a street in close order; townspeople draw back against the walls of plain, low stone houses on both sides. {UNARMED}. Medium-wide view.",
  "The men run on the spot in slow, even steps and stay the same size; the townspeople stand against the walls." + AIR)
S('F01c', 'T', ['ABSALOM'], "Seen slightly from below: {ABSALOM}, stands in the chariot, one hand on its rail, his head high, his heavy hair on his shoulders. Only the front of the dark wooden chariot is seen, no horses. {ONE}. Behind him only sky. {NOHALO}. Medium view.",
  "He stands proudly and looks ahead; his hair hangs still." + SHUT + CALM)
S('F02a', 'T', ['ABSALOM'], "In the first light of morning {ABSALOM}, stands waiting beside a dusty road that leads to {GATE}. {ONE}. Long shadows. Wide view.",
  "He stands and waits, looking along the road." + SHUT + CALM)
S('F02b', 'T', ['ABSALOM'], "Beside the road before {GATE}: on the left {ABSALOM}, holds out one friendly hand and calls to {PETIT}, who stops on the right, astonished. {TWO}. {NOHALO}. Medium-wide view.",
  "The long-haired man on the left speaks with his hand held out; the countryman on the right stands still and answers. They do not touch." + LIPS)
S('F02c', 'T', [], "Close view of {PETIT}, humble and hopeful, his cap in his hands, speaking to someone taller, outside the picture. {ONE}. {ROADBG}. Close view.",
  "He speaks shyly, looking up a little; his hands stay still." + LIPS)
S('F03a', 'T', ['ABSALOM'], "Close view, seen half from the side: {ABSALOM}, leans confidingly toward a countryman whose shoulder and dark hair are seen at the edge of the picture, and lays one hand on his own breast, all sympathy. {ROADBG}. {NOHALO}. Medium-close view.",
  "He speaks low and warmly, his hand on his own breast." + LIPS)
S('F03b', 'I', [], "An empty, plain wooden chair on one low stone step in a bare room of smooth pale stone, and before it a closed cedar-wood door; no judge, no clerk, no one. {EMPTY}. Medium view.",
  STILL)
S('F04a', 'T', ['ABSALOM'], "{ABSALOM}, stands by the road in the middle of a ring of eight or nine Israelite countrymen in wool tunics of brown, grey and ochre and speaks with both hands open; they hang on his words. {UNARMED}. {ROADBG}. {NOHALO}. Medium-wide view.",
  "The long-haired man speaks, his open hands almost still; the men around him listen." + KEEP + LIPS)
S('F05a', 'T', ['ABSALOM'], "Beside the road: {PETIT}, bends to bow down, but on the left {ABSALOM}, reaches out his right hand, takes hold of him by the arm and raises him. {TWO}. {ROADBG}. Medium view.",
  "The long-haired man holds the countryman by the arm and keeps him from bowing; both stay where they are.")
S('F05b', 'T', ['ABSALOM'], "Close view: {ABSALOM}, holds a grey-bearded Israelite farmer in a brown wool tunic by both shoulders and kisses him on the cheek; the farmer's face is overwhelmed with joy. {TWO}. {ROADBG}. Close view.",
  "He holds the old farmer by the shoulders; both stay almost still. The farmer's eyes close.")
S('F06a', 'T', ['ABSALOM'], "Seen from above: {ABSALOM}, stands in the middle of a great crowd of {ISRAEL}, before {GATE}; all faces are turned to him and many hands reach toward him. {UNARMED}. Very wide view.",
  "The crowd stands close around him; a few hands move a little." + KEEP)
S('F06b', 'I', ['DAVID_50'], "High above, {DAVID_50}, sits alone in a large, dim room, tired, his head leaned on his hand, unaware. {ONE}. {PALBG}. {NOHALO}. Medium-wide view.",
  "He sits still, his head on his hand, and breathes slowly." + SHUT + CAPE)
S('F07a', 'T', ['DAVID_50', 'ABSALOM'], "In {PALROOM}: on the right {ABSALOM}, kneels on one knee with bowed head and one hand on his breast before {DAVID_50}, who sits on the left on {THRONE}. {TWO}. {NOHALO}. Medium-wide view.",
  "The son speaks with bowed head, his hand on his breast; the father looks at him kindly." + LIPS + CAPE)
S('F07b', 'T', ['ABSALOM'], "Close view of {ABSALOM}, kneeling, his eyes piously lowered, one eye half lifted to see how his words are taken. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "He speaks softly with lowered eyes and glances up once." + LIPS)
S('F08a', 'T', ['ABSALOM'], "{MEMORY}. {ABSALOM}, kneels on a hillside of dark volcanic rocks under an evening sky with both hands lifted in a vow. {ONE}. {NOHALO}. No idol, no altar. Wide view.",
  "He kneels still with lifted hands." + CALM)
S('F09a', 'T', ['DAVID_50', 'ABSALOM'], "On the left {DAVID_50}, lays his right hand in blessing on the shoulder of {ABSALOM}, who stands on the right before him with bowed head. {TWO}. {PALBG}. {NOHALO}. Medium view.",
  "The father's hand rests on the son's shoulder; he speaks gently." + LIPS + CAPE)
S('F09b', 'T', ['ABSALOM'], "{ABSALOM}, rides away on a dark-brown mule along a road through green hills, seen from behind, a long line of people in plain wool clothes far ahead. {CITY}, is not seen. Wide view.",
  "The mule takes a few slow steps away from us; he never turns round." + CALM + AIR)
S('F10a', 'T', ['ABSALOM'], "Night: {ABSALOM}, stands by a small clay lamp among four of {YMEN}, their heads close together, and gives them a secret order. {SHELTER}. Medium view.",
  "He speaks very low; the four men listen with bent heads. The lamp flame stays small and steady." + KEEP + LIPS)
S('F10b', 'T', [], "Before dawn two men in dark cloaks hurry away on foot on two different paths that part between dark hills, one to the left, one to the right. {TWO}. They are seen from behind. Very wide view.",
  "The two small men walk slowly on, away from us, each on his own path." + BACKS + CALM)
S('F10c', 'I', [], "Close view: a man in a dark hood bends and whispers to a grey-bearded Israelite elder in a village doorway; the elder listens with wide eyes. {TWO}. {STREETBG}. Close view.",
  "The hooded man whispers; the elder listens and does not move." + LIPS)
S('F10d', 'I', [], "{IMAGINED}. On a hilltop against the sky a bearded Israelite man in a brown tunic blows {HORN}, lifted to his lips; on the next hill, tiny, another man does the same. {TWO}. {OPENBG}. Wide view.",
  "The man holds the horn to his lips and stands still; nothing comes out of the horn." + CALM)
S('F11a', 'T', [], "A long column of about two hundred dignified, well-dressed bearded Israelite men in robes of blue, brown, cream and green walks along a hill road in cheerful talk, as to a festival. {UNARMED}. Wide view, from the side.",
  "The men walk slowly on in the direction they already face and stay in the picture." + AIR + CALM)
S('F11b', 'T', [], "Close view of two of the guests walking, a stout grey-bearded man in a blue robe and a younger dark-bearded man in a cream robe, talking innocently and at ease. {TWO}. {OPENBG}. Medium-close view.",
  "The two men talk quietly, almost on the spot, and stay the same size." + LIPS)
S('F12a', 'T', ['ABSALOM'], "Before {HEBRON}: {ABSALOM}, stands beside {ALTAR}, and lifts one hand; a crowd of Israelite men stands round. {UNARMED}. {NOBLOOD}. No animals. Wide view.",
  "He stands still with one hand lifted; the fire on the altar burns steadily and stays the same size." + KEEP)
S('F12b', 'T', ['AHITHOPHEL'], "{AHITHOPHEL}, stands in the doorway of a stone house in a small hill town and listens to a young messenger in a grey tunic, seen from behind; a slow, cold resolve in his face. {TWO}. {STREETBG}. Medium view.",
  "The old man listens without moving and then nods once, slowly." + SHUT)
S('F12c', 'T', ['ABSALOM', 'AHITHOPHEL'], "On the left {ABSALOM}, greets with outstretched hands {AHITHOPHEL}, who comes to him on the right and bows his head slightly. {TWO}. Behind there is only a wall of pale rough field stone. {NOHALO}. Medium view.",
  "The long-haired man holds out his hands; the old man bows his head slightly. They do not touch.")
S('F12d', 'T', [], "Seen from a height: from all sides, along five or six roads through the hills, long streams of people move toward {HEBRON}. Very wide view.",
  "The tiny people move very slowly along the roads toward the town." + AIR + CALM)
S('F13a', 'T', [], "A messenger, a young Israelite man in a dusty grey knee-length tunic, runs exhausted up the stepped street toward {PALACE}. {ONE}. Seen from the side. Wide view.",
  "He runs slowly, almost on the spot, and stays fully in the picture; he does not turn to us." + AIR)
S('F13b', 'T', ['DAVID_50'], "In {PALROOM}: on the right a young messenger in a dusty grey tunic kneels, breathless, and speaks; on the left {DAVID_50}, has risen from {THRONE}, one hand on its arm, and turns pale. {TWO}. {NOHALO}. Medium-wide view.",
  "The kneeling messenger speaks; the king stands still, his hand on the arm of the chair." + LIPS + CAPE)
S('F13c', 'T', ['DAVID_50'], "Close view of {DAVID_50}, stricken, his eyes fixed on nothing: a father who has lost his son's heart. {ONE}. {PALBG}. {NOHALO}. Close view.",
  "He stares ahead and breathes slowly; his eyes stay natural." + SHUT + CAPE)
S('F14a', 'T', ['DAVID_50'], "{DAVID_50}, stands in the middle of {SERVK}, and {COURT}, and gives urgent orders, one arm pointing to the door. {UNARMED}. {PALBG}. {NOHALO}. Medium-wide view.",
  "The king keeps his arm pointed at the door and speaks urgently; the men listen." + KEEP + LIPS + CAPE)
S('F14b', 'I', [], "{IMAGINED}. {CITY}, at dusk, and round it on the hills the points of many small camp fires. {EMPTY}. {NOBLOOD}. Very wide view.",
  "Only the tiny fires glimmer very softly and stay tiny." + CALM)
S('F14c', 'T', [], "In a courtyard of pale stone servants of the palace, men in brown and grey-blue tunics and women in plain wool dresses with head scarves, hurriedly tie up bundles and load two donkeys. {UNARMED}. {GRAVE}. Medium-wide view.",
  "The people tie bundles with small, quick movements of the hands; the two donkeys stand still." + KEEP)
S('F15a', 'T', ['DAVID_50'], "Seen over the shoulder of {DAVID_50}: before him stand {SERVK}, close together, and each has laid his right hand on his breast, loyal and resolved. {UNARMED}. {PALBG}. Medium view.",
  "The servants stand with their hands on their breasts; one speaks for all." + KEEP + LIPS)
S('F16a', 'T', ['DAVID_50'], "{DAVID_50}, on foot, comes out through the wide cedar-wood doorway of {PALACE}, and behind him in a long line come {FOLK}. {ONLYD}. {UNARMED}. {GRAVE}. Wide view.",
  "The king and the people take one or two slow steps and stay in the picture." + CAPE + AIR)
S('F16b', 'T', [], "On the steps before the cedar-wood door of a large plain house of pale stone ten women stand left behind, grown women of thirty to fifty in ankle-length long-sleeved dresses of blue-grey, brown, dull red and cream wool with linen head shawls; anxious, they look after someone who has gone. In one single row, side by side. {UNARMED}. No men. Wide view.",
  "The women stand still in their row and look into the distance; one lays a hand on her breast." + KEEP)
S('F16c', 'I', [], "The empty king's room: a plain, high-backed chair of red-brown cedar wood on one low stone step, a dropped shawl on the floor, the door standing open to the daylight. {EMPTY}. Medium-wide view.",
  STILL)
S('F17a', 'T', ['DAVID_50'], "At {LASTHOUSE}: {DAVID_50}, has stopped and stands beside the house wall, and turns to look at the long line of {FOLK}, that comes down the road behind him. {ONLYD}. Wide view.",
  "The king stands still and looks at the people; they come slowly on and stay small." + CAPE + AIR)
S('F18a', 'T', ['DAVID_50'], "{DAVID_50}, stands at the side of the road, and {GUARDSD}, march past him in close ranks, looking at him. {NOROME}. {OPENBG}. Medium-wide view, from the side.",
  "The guards march slowly on in the direction they already face; the king stands still and watches them." + CAPE + AIR)
S('F18b', 'T', [], "A strong column of {GITT}, marches down a stony road toward us, grave and silent. {NOROME}. {OPENBG}. Wide view.",
  "The warriors march in slow, even steps almost on the spot, spears upright, and stay the same size." + AIR + CALM)
S('F19a', 'T', ['DAVID_50', 'ITTAI'], "Beside the road: on the left {DAVID_50}, holds up one open hand to stop {ITTAI}, who stands on the right before him. {TWO}. {OPENBG}. {NOHALO}. Medium view.",
  "The king speaks, his open hand raised and still; the clean-shaven captain stands and listens. They do not touch." + LIPS + CAPE)
S('F19b', 'T', ['DAVID_50'], "Close view of {DAVID_50}, tired and generous, speaking to someone beside him, outside the picture. {ONE}. {OPENBG}. {NOHALO}. Close view.",
  "He speaks quietly; his eyes stay natural." + LIPS + CAPE + CALM)
S('F20a', 'I', [], "{MEMORY}. {GITT}, with their wives and children and loaded donkeys come through {GATE}, strangers arriving. Wide view.",
  "The people come slowly on and stay in the picture." + AIR)
S('F20b', 'T', ['DAVID_50', 'ITTAI'], "{DAVID_50}, on the left lays his hand on the shoulder of {ITTAI}, on the right, in farewell, and points with the other hand back up the road to the city. {TWO}. {OPENBG}. {NOHALO}. Medium view.",
  "The king's hand rests on the captain's shoulder; he speaks kindly and keeps pointing back." + LIPS + CAPE)
S('F21a', 'T', ['ITTAI'], "Close portrait of {ITTAI}, looking straight at the king outside the picture, unshakable. {ONE}. {OPENBG}. {NOHALO}. Close view.",
  "He speaks firmly and low; his gaze does not waver." + LIPS + CALM)
S('F21b', 'T', ['DAVID_50', 'ITTAI'], "On the right {ITTAI}, has gone down on one knee and laid his right fist on his breast before {DAVID_50}, who stands on the left, deeply moved. {TWO}. {OPENBG}. {NOHALO}. Medium-wide view.",
  "The captain kneels still, his fist on his breast; the king looks down at him." + CAPE + " Nobody smiles.")
S('F22a', 'T', ['ITTAI'], "{ITTAI}, marches past at the head of his people: behind him {GITT}, and among them women with head scarves and little children by the hand and on their mothers' arms. {OPENBG}. Wide view, from the side.",
  "They walk slowly on in the direction they already face and stay in the picture." + AIR + CALM)
S('F22b', 'T', [], "Close view: a tall clean-shaven warrior with a feather crown of short, stiff, upright reddish-brown feathers in a bronze head band carries his little daughter of about three on his arm, her head on his shoulder. {TWO}. {OPENBG}. Medium-close view.",
  "The warrior walks slowly, almost on the spot; the child rests on his shoulder. Both stay the same size." + CALM)
S('F23a', 'T', [], "By the roadside country people of Judah, old men, women and children in plain wool clothes, stand and weep aloud, hands over their faces or lifted; behind them low green hills. {UNARMED}. {GRAVE}. Medium-wide view.",
  "The people stand and mourn, swaying very slightly." + KEEP + DRY)
S('F23b', 'T', ['DAVID_50'], "{KIDRON}. {DAVID_50}, steps on stones across the shallow brook, and behind him down the slope comes a long line of {FOLK}. {ONLYD}. Wide view, from the side.",
  "The king stands on the stones in the brook and takes one slow step; the people behind come slowly on. The water is a still painted surface." + CAPE)
S('F23c', 'T', [], "Seen from a height: a long, long line of tiny people winds out of {CITY}, down into a deep valley and up the other side toward bare desert hills. Very wide view.",
  "The tiny people move very slowly along the road." + AIR + CALM)
S('F24a', 'T', ['ARK'], "{CARRY}. They walk down a stony road, and behind them, small, more Levites in white linen. {ARKSMALL}. Medium-wide view.",
  "The four men walk very slowly, almost on the spot, all at the same height; the golden chest stays level, high between them, the same size." + CALM)
S('F24b', 'T', ['ARK', 'ZADOK_50'], "The golden chest is set down: {ARK}, stands on the bare ground beside the road, its poles in their rings; on the left beside it, at a small distance, stands {ZADOK_50}. {ONE}. {NOHANDS}. {ARKSMALL}. {OPENBG}. Medium-wide view.",
  "The priest stands still beside the golden chest with folded hands. The chest does not move and does not glow." + CALM)
S('F24c', 'T', ['ABIATHAR_50'], "{ABIATHAR_50}, stands beside {ALTAR}, on the hillside, both hands lifted in prayer, while behind him, small, a long line of people passes on the road. {NOBLOOD}. No animals. {NOHALO}. Medium-wide view.",
  "The priest stands still with lifted hands; the fire burns steadily and stays the same size; the far people move slowly on." + CALM)
S('F25a', 'T', ['DAVID_50', 'ZADOK_50'], "On the left {DAVID_50}, speaks to {ZADOK_50}, on the right, and points with one hand back toward the city, outside the picture. {TWO}. {OPENBG}. {NOHALO}. Medium view.",
  "The king speaks earnestly, his arm pointing and still; the priest listens. They do not touch." + LIPS + CAPE)
S('F25b', 'T', ['ARK'], "{IMAGINED}. The scene is {TENTIN}. In the middle {ARK}, stands in its place on the ground, its poles resting in their rings, in soft, cream-coloured daylight that comes through the cloth. {EMPTY}. Medium wide view.",
  STILL + " The golden chest does not glow; the soft daylight stays as it is.")
S('F26a', 'T', ['DAVID_50'], "{DAVID_50}, stands on the open hillside with both empty hands spread low at his sides, his face lifted, giving himself up to whatever comes. {ONE}. {OPENBG}. {NOHALO}. Medium view.",
  "He stands still with open hands and speaks one quiet sentence." + LIPS + CAPE + CALM)
S('F27a', 'T', ['ZADOK_50', 'ABIATHAR_50'], "Two priests stand side by side and listen to the king, outside the picture: on the left {ZADOK_50}, on the right {ABIATHAR_50}. {TWO}. {OPENBG}. {NOHALO}. Medium view.",
  "The two priests stand and listen gravely; the left one nods once. Mouths stay closed." + CALM)
S('F27b', 'T', ['AHIMAAZ', 'JONATHAN_A'], "Two young men stand side by side, alert and ready: on the left {AHIMAAZ}, on the right {JONATHAN_A}. {TWO}. {OPENBG}. {NOHALO}. Medium view.",
  "The two men stand and listen; they look at each other briefly and then ahead again. Mouths stay closed." + CALM)
S('F28a', 'I', [], "{IMAGINED}. {DESERTD}, and far below, a shallow ford where a stony track crosses a slow, brown river between reeds. {EMPTY}. Very wide view.",
  STILL + CALM)
S('F29a', 'T', ['ARK'], "Seen from behind: four bearded Levites in ankle-length white linen robes, two in front and two behind, carry on their shoulders two long gold-covered poles, and on these poles, high between them, rides {ARK}; they go away from us up a road toward {CITY}. Exactly four men in white. {ARKSMALL}. Wide view.",
  "The four men walk very slowly away from us; the golden chest stays level and high between them." + BACKS + CALM)
S('F30a', 'T', ['DAVID_F'], "{DAVID_F}, climbs the stony path of {OLIVES}, bent with grief, one hand over his eyes. {ONE}. Medium-wide view, from the side.",
  "He takes one slow, heavy step up the path, his hand over his eyes; his head stays covered." + CAPE)
S('F30b', 'T', [], "Close view of an old man's bare, dusty feet on a stony path, below the hem of a cream wool robe with a dark-blue border. No sandals. Only the feet and the hem. Close view.",
  "One bare foot takes one slow step on the stones. No sandals appear.")
S('F30c', 'T', ['DAVID_F'], "Up the side of {OLIVES}, seen from below, a long line of {FOLK}, climbs, every one of them with a cloth or a mantle drawn over the head, weeping; at their head walks {DAVID_F}. {ONLYD}. Very wide view.",
  "The people climb very slowly and stay in the picture; all heads stay covered." + CALM)
S('F30d', 'T', [], "Close view of three of the people climbing: an old man, a mother with a child on her arm and a soldier with a grey beard, each with a cloak drawn over the head, weeping silently. {OLIVEBG}. Medium-close view.",
  "They walk slowly, almost on the spot, with bowed heads; the heads stay covered." + DRY)
S('F31a', 'T', ['DAVID_F'], "On the path among olive trees: on the right a dusty young man in a grey tunic brings {DAVID_F}, on the left, bad news; the king stops short, his hand on a tree trunk. {TWO}. {OLIVEBG}. Medium view.",
  "The young man speaks low; the king stands still, his hand on the trunk." + LIPS + CAPE)
S('F31b', 'I', ['AHITHOPHEL'], "In a dim room {AHITHOPHEL}, sits at a low table and speaks quietly, one long finger laid on the wood, his eyes half closed: a cold, clever mind at work. {ONE}. {SHELTER}. Medium-close view.",
  "He speaks almost without moving; his finger stays on the table." + LIPS)
S('F31c', 'T', ['DAVID_F'], "{DAVID_F}, kneels on the stony ground among olive trees, both hands lifted, his covered head raised, and prays. {ONE}. {OLIVEBG}. {NOHALO}. Medium view.",
  "He kneels still with lifted hands and prays in a low voice." + LIPS + CAPE)
S('F32a', 'T', ['DAVID_F', 'HUSHAI_T'], "On the bare top of a hill with a few old olive trees, under a wide sky: on the left {DAVID_F}, comes to the summit; on the right waits {HUSHAI_T}, with outstretched arms. {TWO}. No altar, no buildings. Wide view.",
  "The two men stand facing each other; the stout man holds out his arms. Both stay where they are." + CAPE + CALM)
S('F32b', 'T', ['HUSHAI_T'], "Close portrait of {HUSHAI_T}, grief and faithfulness in his face. {ONE}. {OLIVEBG}. {NOHALO}. Close view.",
  "He looks ahead with sad, faithful eyes and breathes." + SHUT)
S('F33a', 'T', ['DAVID_F', 'HUSHAI_T'], "On the left {DAVID_F}, holds {HUSHAI_T}, on the right, by both arms and speaks earnestly to him; the stout man is out of breath from the climb. {TWO}. {OLIVEBG}. {NOHALO}. Medium view.",
  "The king holds his friend by both arms and speaks low." + LIPS + CAPE)
S('F34a', 'I', ['HUSHAI', 'ABSALOM'], "{IMAGINED}. In {PALROOM}: on the left {HUSHAI}, bows with a calm face before {ABSALOM}, who sits on the right on {THRONE}, and looks at him doubtfully. {TWO}. Medium-wide view.",
  "The stout man stays bowed; the long-haired man looks at him and does not move.")
S('F34b', 'T', ['DAVID_F'], "Close view of {DAVID_F}, low and intent, a plan taking shape behind his tired eyes. {ONE}. {OLIVEBG}. {NOHALO}. Close view.",
  "He speaks low and intently; his eyes stay natural and his head stays covered." + LIPS + CAPE)
S('F35a', 'I', ['ZADOK_50', 'ABIATHAR_50', 'HUSHAI'], "{IMAGINED}. In a quiet corner beside a wall of heavy cream-white tent cloth three men put their heads together: on the left {ZADOK_50}, in the middle {HUSHAI}, on the right {ABIATHAR_50}. {THREE}. Medium view.",
  "The three men whisper with bent heads; exactly three men from beginning to end." + LIPS)
S('F36a', 'I', ['AHIMAAZ', 'JONATHAN_A'], "{IMAGINED}. Night on a desert track: two young men run side by side toward us, on the left {AHIMAAZ}, on the right {JONATHAN_A}. {TWO}. {OPENBG}. Wide view.",
  "The two men run slowly, almost on the spot, and stay the same size." + AIR + CALM)
S('F37a', 'T', ['HUSHAI_T'], "Seen from behind: {HUSHAI_T}, goes down a stony path alone through olive trees toward {CITY}, on the other side of the valley. {ONE}. Wide view.",
  "He takes two slow steps down the path, away from us; he never turns round." + CALM)
S('F37b', 'T', ['ABSALOM'], "Through {GATE}, {ABSALOM}, rides into the city in {CHARIOT}; {RUNNERS}, run before him, and a dense crowd fills the way behind him. Evening light. Wide view.",
  "The runners and the chariot move slowly on toward us and stay in the picture; the man in the chariot stands still." + AIR)
S('F37c', 'T', ['HUSHAI_T', 'ABSALOM'], "In the foreground on the left {HUSHAI_T}, seen half from behind, stands still in the shadow of a stone wall and watches; far off in the evening light, small, {ABSALOM}, stands in a chariot among cheering people. {NOHALO}. Wide view.",
  "The stout man stands still in the shadow and watches; the small people far off move a little.")

# ===== Psalm 3 (David on the run from Absalom)
S('P01a', 'T', ['DAVID_F'], "Evening: {DAVID_F}, stands alone on a ridge above {DESERTD}, and looks back the way he came. {ONE}. {NOHALO}. Wide view.",
  "He stands still and looks back; his head stays covered." + SHUT + CAPE + CALM)
S('P01b', 'I', [], "At dusk, far off along the whole ridge of a dark hill, a thin, long line of tiny armed men stands against the last light. Very wide view.",
  "The tiny men stand still." + CALM)
S('P02a', 'T', [], "Close view: Israelite townsmen, bearded men in wool robes of brown, grey and ochre, stand together in a street and shake their heads, murmuring, with pitying, mocking looks. {UNARMED}. {STREETBG}. Medium-close view.",
  "The men murmur and one slowly shakes his head." + KEEP + LIPS)
S('P03a', 'T', ['DAVID_F'], "Night, in {DESERTD}: {DAVID_F}, sits on a rock among his sleeping people and lifts his face; quiet, soft light from above the picture lies on him. {FORMLESS}. {NOHALO}. Medium view.",
  "He lifts his face a very little and breathes; the soft light stays exactly as it is." + SHUT + CAPE + CALM)
S('P03b', 'I', [], "Close view: a big, round shield of plain hide on a wooden frame leans upright on the ground and covers a sleeping child wrapped in a brown wool cloak from the wind. {ONE}. Night, soft light. Medium-close view.",
  "The child sleeps, breathing quietly. The shield stands still.")
S('P04a', 'T', ['DAVID_F'], "{DAVID_F}, kneels on open stony ground at night, both arms lifted, crying out to heaven. {ONE}. {OPENBG}. {NOHALO}. Wide view.",
  "He kneels with lifted arms and calls out in a low voice." + LIPS + CAPE + CALM)
S('P04b', 'T', [], "Far away in the night on its ridge between dark valleys lies {CITY}, and beside its houses stands, small, {TENT}, with a quiet, formless light resting over it. {FORMLESS}. {EMPTY}. Very wide view.",
  STILL + " The quiet light stays exactly as it is painted." + CALM)
S('P05a', 'T', ['DAVID_F'], "{DAVID_F}, lies asleep on the ground, wrapped in his mantle, his head on a stone, his face at peace; around him, dim, other sleepers. Night. {NOHALO}. Medium view, from the side.",
  "He sleeps and breathes calmly; his eyes stay closed the whole time." + CAPE)
S('P05b', 'T', ['DAVID_F'], "Sunrise: {DAVID_F}, sits up on the ground among his waking people and looks into the first light. {NOHALO}. {OPENBG}. Medium-wide view.",
  "He sits still and looks into the morning; the light stays as it is painted." + SHUT + CAPE + CALM)
S('P06a', 'T', ['DAVID_F'], "{DAVID_F}, stands upright and calm on a hilltop in the early light, seen from behind, and on all the hills round about, tiny and far, stand crowds of armed men. {ONE} near us. Very wide view.",
  "He stands calmly and never turns round; the tiny crowds far off stand still." + CAPE + CALM)
S('P07a', 'T', ['DAVID_F'], "Close portrait of {DAVID_F}, looking up in the morning light, his strength come back, praying boldly. {ONE}. {OPENBG}. {NOHALO}. Close view.",
  "He prays in a firm, low voice, looking up; his eyes stay natural." + LIPS + CAPE + CALM)
S('P07b', 'I', [], "On stony ground lie a broken wooden spear and a split round hide shield, forgotten, with grass growing round them in the morning light. {EMPTY}. {NOBLOOD}. Close view.",
  STILL)
S('P08a', 'T', ['DAVID_F'], "{DAVID_F}, stands before {FOLK}, who sit and stand around him in the morning light on the open ground, and holds both hands stretched out over them in blessing. {ONLYD}. {OPENBG}. {NOHALO}. Wide view.",
  "He holds his hands stretched out, still; the people look at him." + KEEP + CAPE + CALM)
S('P08b', 'T', ['DAVID_F'], "In full morning light {DAVID_F}, walks on into {DESERTD}, at the head of a long line of {FOLK}; they are seen from behind, going away from us. {ONLYD}. Very wide view.",
  "The king and the people walk slowly away from us." + BACKS + AIR + CALM)

NOTES = [
 "Text: 2 Samuel 14:1-33 and 15:1-37 in full, no verse skipped or abridged (70 verses, one beat per verse), then Psalm 3:1-8 (its heading in the Bible reads 'when he fled from his son Absalom'; the heading and the word 'Selah' at the end of verses 2, 4 and 8 are not spoken). Beats are cut from the BSB text by program, with a check that every word of 2 Samuel is spoken. Speakers: N narrator, D David, J Joab, W the woman of Tekoa, AB Absalom, IS a man of Israel (15:2), MS messengers (15:13, 15:31), SV the king's servants, IT Ittai. Words quoted inside a speech stay in the speaker's voice.",
 "Still ids: E = chapter 14, F = chapter 15, P = Psalm 3, then verse number and a letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized. The file is built by build_episode.py.",
 "DAVID_50, JOAB_50 and ABSALOM are the sheets of s05e04a, ARK that of s05e03c, word for word. New sheets: REF-WOMAN-TEKOA, REF-HUSHAI, REF-AHITHOPHEL, REF-ITTAI, REF-ZADOK-FIFTY, REF-ABIATHAR-FIFTY, REF-AHIMAAZ, REF-JONATHAN-PRIEST, REF-DAVID-FLIGHT (David from 15:30 on: head covered, barefoot, no gold; for 2 Samuel 15:30-19). Their looks and ages are inferred; the text gives none of them. HUSHAI_T is Hushai with torn robe and dust (15:32).",
 "14:2-20 the woman's sons and the clan are pictured only as the story she tells (IMAGINED); the brother's death is a covered shape. 14:14 follows the BSB main text. 14:26 the hair is weighed against stone weights, the 200 shekels are not counted. 14:27 the three sons are small boys; the daughter Tamar is shown once as a grown woman because the verse calls her that; 18:18 (no son) is not discussed here. 14:27 the sister Tamar of chapter 13 is another person.",
 "15:1 the fifty runners are an uncounted double line. 15:7 follows the BSB ('four years'; the footnoted Hebrew 'forty' is not discussed). 15:8 the vow is pictured as Absalom tells it. 15:12 the sacrifices are a burning altar, no animals. 15:16 the ten women are grown women standing at the door. 15:18 Cherethites and Pelethites are the king's foreign guards of s05e03d, the Gittites wear the feather crown of the Philistines (I). 15:24 the ark is carried on poles and touched by no hand. 15:28 the fords are not identified.",
 "15:30 David barefoot with covered head (T). 15:32 no shrine is shown on the summit. 15:34-36 the things David plans are painted as IMAGINED. 15:37 Hushai and Absalom reach the city at the same time.",
 "Psalm 3: God is never shown, only quiet formless light; 'strike my enemies on the jaw' is spoken as written and pictured as broken weapons in the grass.",
 "Narration is not generated in this unit; shots are laid at assembly.",
]
ep = {"id": ID, "title": "David, Bathsheba and Absalom, part 2 of 6: Absalom steals the hearts of Israel", "passage": "2 Samuel 14–15; Psalm 3", "translation": "Berean Standard Bible", "takes": 3, "style": f['style'], "characters": C, "blocks": B, "voices": VO,
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": old.get('selects', {}), "cues": [], "card_title": "The King in Flight",
      "card_notes": ["Every spoken word is Scripture: 2 Samuel 14:1–15:37, complete, and Psalm 3.", "The imagery is artistic interpretation."], "notes": NOTES}
# CARRY contains {ARK}: expand it so that the generator sees the character key
for s in stills: s['prompt'] = s['prompt'].replace('{CARRY}', B['CARRY'])
del B['CARRY']
if os.path.exists(f'episodes/{ID}/fixes.py'): exec(open(f'episodes/{ID}/fixes.py').read())
ids = [s['id'] for s in stills]; assert len(set(ids)) == len(ids)
for s in stills:
    left = re.sub(r'\{(\w+)\}', lambda m: '' if m.group(1) in C or m.group(1) in B else 'BAD' + m.group(1), s['prompt']); assert 'BAD' not in left, (s['id'], left)
    if s['tag'] == 'REF': continue
    for c in C: assert (('{' + c + '}') in s['prompt']) == (c in s['refs']), (s['id'], c)
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', sum(c['duration'] for c in clips), 'clip seconds')
