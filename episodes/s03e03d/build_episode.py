#!/usr/bin/env python3
"""Builds episodes/s03e03d/episode.json (Exodus 32-33). Run from the repo root. Keeps `selects` of an existing file."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
ID = 's03e03d'; path = f'episodes/{ID}/episode.json'
f = json.load(open('episodes/s03e03a/episode.json')); a = lambda i: json.load(open(f'episodes/{i}/episode.json'))
old = json.load(open(path)) if os.path.exists(path) else {}

# ---------- characters: sheets and words of earlier units, unchanged
C = {k: f['characters'][k] for k in ['MOSES', 'AARON']}
C['JOSHUA'] = a('s03e02d')['characters']['JOSHUA']
C['ABRAHAM'] = a('s02e01e')['characters']['ABRAHAM']
C['ISAAC_ELDER'] = a('s02e03a')['characters']['ISAAC_ELDER']
C['JACOB_G'] = a('s02e03f')['characters']['JACOB_G']
B = {k: f['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'HEBREWS', 'STAFF', 'OPENBG', 'IMAGINED', 'NOBLOOD', 'HOST', 'HCAMP', 'CAMPBG', 'ROCKBG', 'CROWD', 'ONLYM', 'FORMLESS', 'HANDSM', 'SINAI', 'CLOUDMT', 'SUMMIT', 'GLOW', 'WILDER', 'WALLS']}
B['PILLARC'] = a('s03e02b')['blocks']['PILLARC']
B.update({
 "CALF": "a statue of a young bull calf made of solid gold, as high as a man's chest, standing stiffly on its four legs on a low platform of rough stones, with a smooth, rounded golden body, two very short horns and shallow engraved lines on its flanks; a lifeless metal idol, not a living animal",
 "ALTARC": "a low, square altar of rough, unhewn field stones, waist high",
 "TABLETS": "two flat slabs of plain grey stone with squared edges, each as long as a man's forearm and as thick as two fingers, covered on the front and on the back with close rows of fine, shallow engraved marks far too small to read",
 "GOLDR": "small plain gold rings, earrings of beaten gold",
 "LEVITES": "the Levites: strong Israelite men with warm olive-brown skin, curly dark hair and full dark beards, in knee-length tunics of plain undyed cream wool with dark-brown leather belts and no mantles",
 "SWORD": "a short, straight bronze sword in a plain leather sheath",
 "NOSWORD": "No weapons anywhere, nobody holds a staff or a pole",
 "MODEST": "everyone is an adult and everyone is fully dressed from the neck to the shins",
 "TOM": "one single large, plain tent of woven dark-brown goat-hair cloth hanging in soft folds from its poles, with a wide entrance where the cloth flap is tied back; a cloth tent, not a hut, with no wooden door",
 "TENTIN": "inside a plain, dim tent of dark-brown goat-hair cloth, with wooden poles and a woven rug on the ground, completely empty: no lamp, no jars, no animals",
 "TENTS": "a wide camp of plain, simple tents of cream and brown cloth on the stony plain",
 "CLOUDDOOR": "one tall, upright pillar of dense white cloud, straight as a column, standing on the ground directly in front of the entrance of the tent and reaching high into the clear sky; it is not a tornado, not a funnel and not smoke",
 "LAND": "a green, fertile land of rolling hills with vineyards, olive trees, ripe barley and grazing goats; no town",
 "BROOK": "a small, clear, shallow stream that runs down from the mountain over stones",
 "CLEFT": "a deep, narrow, shadowed cleft in a huge wall of red-brown granite",
 "BAREEARS": "Nobody wears any jewelry",
 "HOLDGOLD": "The gold is only small plain rings: no coins, no crowns, no chests",
 "FESTIVE": "with a hard, feverish gladness",
})
VO = {"G": f['voices']['G'], "MO": f['voices']['MO'], "PE": f['voices']['PE'], "AA": "bm_lewis", "JS": "am_fenrir"}

# ---------- beats, cut from the BSB by program: outside the double quotes the narrator, inside the speaker
SP = {(32, 1): 'PE', (32, 2): 'AA', (32, 4): 'PE', (32, 5): 'AA', (32, 17): 'JS', (32, 18): 'MO', (32, 21): 'MO', (33, 5): 'G', (33, 14): 'G', (33, 17): 'G', (33, 18): 'MO'}
for v in (7, 8, 9, 10, 33, 34): SP[32, v] = 'G'
for v in (11, 12, 13, 26, 27, 29, 30, 31, 32): SP[32, v] = 'MO'
for v in (22, 23, 24): SP[32, v] = 'AA'
for v in (1, 2, 3, 19, 20, 21, 22, 23): SP[33, v] = 'G'
for v in (12, 13, 15, 16): SP[33, v] = 'MO'
beats = []; inq = False; said = 0
for ch, n in ((32, 35), (33, 23)):
    for v in range(1, n + 1):
        t = bsb.verse('EXO', ch, v); segs = []
        for part in re.split('([“”])', t):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif part.strip(): segs.append({"sp": SP[ch, v] if inq else 'N', "text": part.strip()}); said += len(part.split())
        assert ' '.join(s['text'] for s in segs).split() == re.sub('[“”]', ' ', t).split(), (ch, v)
        beats.append({"id": f"b{ch}_{v:02d}", "ref": {"book": "EXO", "ch": ch, "v": [v, v]}, "segs": segs})
assert not inq
print(len(beats), 'beats', said, 'words')

# ---------- pictures
stills, clips = [], []
ST = " Camera holds perfectly steady: no zoom, no push-in."; T = " Keep the oil-painting look and the same faces. No new people or objects appear."
CAPE = " His mantle hangs still against his body; it does not blow, lift, spread or open like a cape."
LIPS = " His lips barely part: his mouth never opens wide and no teeth show."
SHUT = " His mouth stays closed and his face stays as grave as it is painted; he does not smile."
LIGHT = " The light stays exactly as it is painted: no sun disc, no rays, no beams, no shape in it."
AIR = " The air stays clear: no dust, no smoke, no mist."
IDOL = " The golden calf is a lifeless metal statue: it never moves, never turns its head and never blinks."
PILL = " The pillar of cloud stays one upright column of the same size in the same place; its surface drifts very slowly. It does not spin and does not spread."
BACKS = " We see only their backs; nobody turns round."
TAB = " The two stone tablets stay whole, the same size and the same shape in his arms."
def S(i, tag, refs, prompt, motion, dur=6):
    stills.append({"id": i, "tag": tag, "refs": refs, "prompt": prompt})
    clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST + T})

# ===== Exodus 32
S('A01a', 'T', [], "{CLOUDMT}. At its foot, on the plain, {HCAMP}, tiny under the dark mountain. Very wide view.",
  "The bank of cloud on the mountain drifts very slowly; the mountain and the camp stay exactly as they are painted. No lightning.")
S('A01b', 'T', [], "Seen from behind, a crowd of {HEBREWS}, stand at the edge of their camp and look up at the empty, stony path that leads up into the cloud on the bare red-brown mountain. Nobody is on the path. {NOSWORD}. Wide view.",
  "The people stand and wait; one man shakes his head slowly, one shifts his weight." + BACKS + " The path stays empty.")
S('A01c', 'T', ['AARON'], "{AARON}, stands in the middle of a pressing ring of impatient Israelite men with curly dark hair and full dark beards, in wool tunics of brown, grey and cream, who crowd in on him from all sides; he looks from one to the other, uneasy. He is the only white-haired man. {NOSWORD}. {CAMPBG}. Medium view.",
  "The old white-haired man looks uneasily from one man to another; the men around him stand close and speak low to him. Everyone stays in his place. Nobody touches him.")
S('A01d', 'T', [], "Close view of a hard-faced Israelite man of about forty with a full black beard, in a grey wool tunic, who speaks and points with his arm back toward a dark, cloud-covered mountain behind him; two other bearded men beside him nod. {THREE}. No tents, no walls. Medium-close view.",
  "The man in front speaks low and keeps his arm stretched toward the mountain; the two men beside him nod slightly." + LIPS)
S('A02a', 'T', ['AARON'], "{AARON}, speaks to the men before him with one open hand held out, palm up, asking for something; the men are seen only as shoulders and backs of heads at the edge of the picture. He is grave and not at ease. {CAMPBG}. Medium view.",
  "The old man speaks quietly, his open empty hand held out and still." + LIPS + CAPE)
S('A02b', 'T', [], "Close portrait of an Israelite woman of about thirty-five with warm olive-brown skin, dark hair under a plain linen head scarf pushed back from her ear, and one gold ring earring; she lifts one hand to the earring, unsure. {ONE}. {CAMPBG}. Close view.",
  "The woman's fingers rest on the gold earring; she looks aside, unsure, and breathes. The earring stays the same small gold ring.")
S('A03a', 'T', [], "Israelite men and women with warm olive-brown skin, in wool clothes of cream, brown and dull red, take the gold earrings out of their ears; a father in a brown tunic bends to his grown son beside him. {NOSWORD}. {CAMPBG}. Medium view.",
  "The people quietly take rings from their ears, small movements of the hands. Everyone stays in his place.")
S('A03b', 'T', ['AARON'], "{AARON}, stands beside a cream cloth spread on the ground, on which lies a growing heap of {GOLDR}; a line of Israelite men and women in brown, cream and dull-red wool come up to him, each with a closed hand held out over the cloth. He is the only white-haired man. {HOLDGOLD}. {CAMPBG}. Wide view.",
  "The people stand in line with their hands held out over the cloth; the old man looks down at the heap of gold. The heap stays the same size. Nobody walks away.")
S('A03c', 'T', [], "Straight-down close view of a cream cloth on stony ground with a heap of {GOLDR}, dull and bright in daylight; the hands of four people reach in from the edges, open, just emptied. {HANDS}. {HOLDGOLD}.",
  "The open hands draw back slowly toward the edges of the picture. The gold rings lie still, the same number and the same size.")
S('A04a', 'I', ['AARON'], "Night: {AARON}, stands before a small open furnace of clay and stones in the ground, full of steady red embers, and looks down at a thick clay crucible of liquid gold that glows in the heat; golden light on his face. {ONE}. Behind him there is only darkness. Medium view.",
  "The old man stands and looks down at the glowing gold. The embers glow steadily; no flames leap up, no sparks fly." + SHUT + CAPE)
S('A04b', 'T', [], "Close view of an old man's hands, coming from long sleeves of undyed cream wool with a fold of olive-green mantle behind them, that hold a small, dull bronze engraving tool against the smooth golden flank of a statue and cut a fine line in it. {HANDS}. Warm firelight.",
  "The hand with the small dull tool moves slowly a finger's breadth along the engraved line. The tool stays small and dull bronze. The golden metal stays hard and still.")
S('A04c', 'T', [], "First light of morning: {CALF}, stands alone on open ground in front of the camp and gleams. No people. Behind it there are only low cream and brown cloth shelters, far off, and the dark mountain with its head in cloud. Wide view.",
  "Nothing moves but the slow cloud far away on the mountain. The light does not change." + IDOL)
S('A04d', 'T', [], "Close view of the head of a statue of a young bull calf made of solid gold: blank, smooth golden eyes without pupils, two very short horns, small ears, plain metal that reflects the daylight. A lifeless metal idol. Behind it only the pale sky. {EMPTY}.",
  "Nothing moves. A faint reflection slides over the metal." + IDOL)
S('A04e', 'T', [], "{CROWD}, stand around {CALF}, and lift their empty hands to it {FESTIVE}. {NOSWORD}. {CAMPBG}. Wide view.",
  "The people hold their hands lifted toward the statue and sway a little. Everyone stays in his place." + IDOL)
S('A04f', 'I', [], "Seen as a memory, in soft golden light with the edges of the picture fading into haze: {HOST}, walk toward us on dry sand between {WALLS}. There is no statue and no idol. Wide view.",
  "The people walk slowly forward in the direction they already face and stay fully in the picture. The two walls of water stay standing exactly where they are.")
S('A05a', 'T', ['AARON'], "{AARON}, sets a rough field stone on {ALTARC}, that he builds on open ground; behind it, a little further off, stands {CALF}. {ONE}. {NOSWORD}. No fire on the altar. Medium-wide view.",
  "The old man keeps both hands on the stone on top of the altar and settles it. No stone falls. No fire." + IDOL + CAPE)
S('A05b', 'T', ['AARON'], "{AARON}, stands beside {ALTARC}, and calls out to a crowd of {HEBREWS}, one arm raised; the people look up at him. He is the only white-haired man. Evening light. No fire on the altar. {NOSWORD}. {CAMPBG}. Wide view.",
  "The old man keeps his arm raised and speaks to the people; they stand and listen. Everyone stays in place." + CAPE)
S('A06a', 'T', [], "Early morning: Israelite men in brown and cream wool tunics lead two young bulls and several white sheep on ropes across open ground toward {ALTARC}, on which split wood is burning. {NOSWORD}. {NOBLOOD}. {CAMPBG}. Wide view.",
  "The men stand and hold the ropes; the animals shift their feet a little. The fire burns steadily and stays the same size. The same number of animals and men.")
S('A06b', 'T', [], "{ALTARC}, with a stack of split wood burning on it in a clear, steady golden fire; behind the fire stands {CALF}, the light of the flames on its metal flank. {EMPTY}. Medium view.",
  "The fire on the altar burns steadily and stays the same size; no sparks." + IDOL)
S('A06c', 'T', [], "{HEBREWS}, sit on the ground in circles around low cloths and eat flat bread and roasted meat and drink from clay cups, laughing loudly; {MODEST}. {NOSWORD}. {CAMPBG}. Wide view.",
  "The people sit, eat and drink; small movements of hands with bread and cups. Everyone stays seated in his place.")
S('A06d', 'T', [], "Late in the day: a crowd of Israelite men and women in long wool clothes of dull red, brown, cream and grey-blue dance wildly in a ring, hand in hand, around {CALF}; {MODEST}. {NOSWORD}. {CAMPBG}. Wide view.",
  "The dancers sway and step from side to side on the spot, hand in hand, and stay in their ring. All clothes stay long and closed." + IDOL)
S('A06e', 'I', [], "Close view of a hand drum of stretched hide, beaten by the open hand of a man in a brown wool sleeve, and beside him other hands clapping. {HANDS}. Reddish evening light.",
  "The open hand beats the drum softly and evenly; the other hands clap.")
S('A07a', 'T', ['MOSES'], "{MOSES}, kneels on both knees {SUMMIT}; {GLOW} falls on him from the front. His hands rest empty on his knees and he listens. {ONE}. {NOHALO}. Medium-wide view.",
  "The old man kneels still and listens. The cloud drifts very slowly." + SHUT + CAPE + LIGHT)
S('A07b', 'T', ['MOSES'], "Close portrait of {MOSES}, high in grey cloud, his face struck with alarm: he has just been told something terrible. Even pale light on his face, with no bright patch behind his head. {ONE}. {NOHALO}. Close view.",
  "His brow draws together slowly and his breath catches; his eyes stay natural and dark." + SHUT + CAPE)
S('A08a', 'T', [], "Seen from high above, through a torn opening in dark grey cloud: far below on the plain the tiny camp, and in the middle of it a small ring of tiny people around one small glint of gold. Very wide view from the mountain.",
  "The edges of the cloud drift very slowly. The tiny people below hardly move. The glint of gold stays the same small size.")
S('A08b', 'T', [], "Seen from the side: a row of {HEBREWS}, kneel on the ground, knees and hands on the earth, their foreheads down, before {CALF}. Not one of them is standing. {NOSWORD}. {CAMPBG}. Medium-wide view.",
  "The kneeling people stay bowed low with their hands on the ground and breathe. Nobody rises." + IDOL)
S('A09a', 'T', [], "Dense, dark storm cloud, lit from inside by a deep red-golden glow like fire seen through smoke. {FORMLESS}. {EMPTY}. No mountain, no ground.",
  "The dark cloud rolls very slowly; the deep glow inside it stays as it is painted." + LIGHT)
S('A09b', 'I', [], "Close view of the neck and shoulders of a heavy red-brown ox that stands stiff and stubborn, head up, refusing the wooden yoke that a man's two hands hold in front of it. Only the ox, the yoke and the hands and brown wool sleeves of the man. No tents, no walls. Close view.",
  "The ox stands stiff and does not move forward; its ear twitches. The hands hold the yoke still.")
S('A10a', 'T', ['MOSES'], "{MOSES}, stands small and alone on a ledge of red-brown granite before an enormous wall of dark cloud that glows deep red-gold from inside like fire. {FORMLESS}. {ONE}. {NOHALO}. Very wide view, he is seen from behind.",
  "The old man stands quite still and never turns round. The great cloud rolls very slowly and its deep glow stays as it is painted." + CAPE)
S('A10b', 'T', ['MOSES'], "{IMAGINED}: {MOSES}, stands alone on an empty plain, and behind him, faint as mist, stretches an endless multitude of faceless figures to the horizon. No other person is distinct. {OPENBG}. Wide view.",
  "The old man stands still. The faint multitude behind him stays faint and does not move." + SHUT + CAPE)
S('A11a', 'T', ['MOSES'], "{MOSES}, kneels {SUMMIT}, and stretches out both empty hands in pleading toward {GLOW}. {ONE}. {NOHALO}. Medium view, from the side.",
  "The old man pleads quietly with both hands held out; the hands hardly move and hold nothing." + LIPS + CAPE + LIGHT)
S('A11b', 'T', [], "Seen as a memory, in soft golden light with the edges of the picture fading into haze: at dawn {HOST}, walk away from the mud-brick buildings of Egypt into the open desert. They are seen from behind: we see only backs. Very wide view.",
  "The multitude moves slowly forward in the direction it already faces and stays in the picture." + BACKS)
S('A12a', 'I', [], "{IMAGINED}: three Egyptian men with shaved chins and short black hair, in long white linen robes that cover chest and arms, stand on the bank of a broad river with palms and speak together with scorn, one pointing away to the far desert mountains. {THREE}. Medium view.",
  "The three men stand and talk low; the one keeps pointing to the distance. Lips closed or barely parted, no laughing. Exactly three men.")
S('A12b', 'I', [], "{IMAGINED}: an empty desert plain among bare red-brown mountains with a few abandoned, collapsed cloth shelters, a fallen staff and a child's sandal in the sand. {EMPTY}. Wide view.",
  "Nothing moves but one loose edge of cloth that stirs a little. Everything else stays exactly as it is painted." + AIR)
S('A12c', 'T', ['MOSES'], "Close portrait of {MOSES}, looking up, pleading, his deep-set dark eyes wide and earnest, both hands open at the lower edge of the picture; behind him only dense grey cloud. {ONE}. {NOHALO}. No bright patch behind his head. Close view.",
  "He speaks low and earnestly, looking up." + LIPS + " His eyes stay natural and dark." + CAPE)
S('A13a', 'T', ['ABRAHAM'], "Seen as a memory at night: {ABRAHAM}, stands on an open hill, seen from the side, and looks up at a sky dense with stars. {ONE}. {OPENBG}. {NOHALO}. Wide view.",
  "The old man stands looking up and breathes. Every star stays exactly where it is; no star falls and no line of light crosses the sky." + CAPE)
S('A13b', 'T', ['ISAAC_ELDER'], "Seen as a memory in warm evening light: {ISAAC_ELDER}, stands in a field of ripe barley and looks over the land. {ONE}. {OPENBG}. {NOHALO}. Medium view.",
  "The man stands still and looks into the distance; the barley hardly stirs." + SHUT)
S('A13c', 'T', ['JACOB_G'], "Seen as a memory at dawn: {JACOB_G}, stands leaning on his plain wooden staff on a hill above {LAND}. {ONE}. {NOHALO}. Medium-wide view.",
  "The man leans on his staff and looks over the land; everything else stays as it is painted." + SHUT)
S('A13d', 'T', [], "A sky of deep night blue dense with countless small stars above a dark, broad land of hills and valleys. {EMPTY}. {OPENBG}. Very wide view.",
  "The stars shine quietly and every star stays exactly where it is and the same size; no streak or trail of light crosses the sky.")
S('A14a', 'T', [], "High on the bare red-brown mountain the dark storm cloud has thinned to soft, pale grey, and calm, mild light lies on the rock. {FORMLESS}. {EMPTY}. Wide view.",
  "The pale cloud drifts very slowly over the rock." + LIGHT)
S('A14b', 'I', ['MOSES'], "{MOSES}, kneels {SUMMIT}, bowed low, his forehead nearly to the rock, both palms on the ground, in calm, pale light. {ONE}. {NOHALO}. Medium view, from the side.",
  "The old man stays bowed low and breathes out slowly. He does not rise." + CAPE + LIGHT)
S('A15a', 'T', ['MOSES'], "{MOSES}, comes down a steep, stony path on a bare red-brown mountainside out of the lower edge of the cloud, holding {TABLETS}, one in each arm against his chest. {ONE}. No staff. {NOHALO}. Wide view.",
  "The old man takes two slow, careful steps downward and stays fully in the picture." + TAB + CAPE)
S('A15b', 'T', [], "Close view: {HANDSM} hold {TABLETS}, side by side, upright, so that the front of one and the back of the other are seen, both covered with marks. {HANDS}. Exactly two slabs of stone. Dull daylight.",
  "The hands hold the two stone slabs quite still; only the light breath of the man moves them a little. The stone and its marks stay exactly as they are painted. Exactly two slabs.")
S('A16a', 'T', [], "Very close, raking view across a slab of plain grey stone covered with close rows of fine, shallow, simple engraved strokes, crisp shadows in every cut, far too small and slanted to read; soft golden-white light falls across the surface from outside the frame. {EMPTY}.",
  "Nothing moves. The light stays on the stone exactly as it is painted; the marks never change, never glow and never move.")
S('A17a', 'T', ['MOSES', 'JOSHUA'], "On a stony path low on a bare mountainside two men stop: on the left {JOSHUA}, who lifts his head sharply and listens, one hand raised for silence; on the right {MOSES}, who holds {TABLETS}, against his chest. {TWO}. The sword stays in its sheath. {NOHALO}. {ROCKBG}. Medium view.",
  "The young man listens with raised head, his hand still in the air; the old man stands and listens too. The sword stays in its sheath." + TAB)
S('A17b', 'T', ['JOSHUA'], "Close portrait of {JOSHUA}, tense and alert, turned to someone beside him outside the picture and speaking low. {ONE}. Behind him only bare red-brown rock. Close view.",
  "The young man speaks low and urgently to someone at the side." + LIPS)
S('A17c', 'I', [], "Dusk: seen from the lower slope of the mountain, the wide camp on the plain with one patch of red firelight in the middle of it, where a dense crowd, tiny and dark, is gathered. {EMPTY} on the slope in the foreground. Very wide view.",
  "The firelight far away glimmers a little and stays the same size. The camp and the mountain stay as they are painted.")
S('A18a', 'T', ['MOSES'], "Close portrait of {MOSES}, on the mountain path, his head bent a little to one side, listening, his face growing dark and grave; the upper edges of {TABLETS}, are just seen against his chest. {ONE}. Behind him only bare rock in the dusk. {NOHALO}. Close view.",
  "The old man listens and answers in a low voice; his brow slowly darkens." + LIPS + TAB)
S('A18b', 'T', [], "Close view in red firelight: the faces of Israelite men and women with warm olive-brown skin, dark hair and simple linen scarves, singing loudly with half-closed eyes, {FESTIVE}. Adults only, fully dressed. {NOSWORD}. Close group view.",
  "The people sing and sway slightly from side to side. Their number stays the same.")
S('A19a', 'T', ['MOSES'], "At the edge of the camp, at dusk: {MOSES}, seen from behind in the foreground, holding {TABLETS}, stops short; before him, further off in red firelight, a crowd of tiny figures in long wool clothes dances around {CALF}. {NOHALO}. Wide view.",
  "The old man stands rigid and never turns round. Far off the small dancers sway in their place." + IDOL + CAPE)
S('A19b', 'T', ['MOSES'], "Close portrait of {MOSES}, in the red light of a fire, his face burning with anger, the heavy brows drawn down, the jaw set. {ONE}. Behind him only the dark mountainside. {NOHALO}. Close view.",
  "His jaw tightens and he breathes hard through closed lips; his eyes stay natural and dark." + SHUT + CAPE)
S('A19c', 'T', ['MOSES'], "{MOSES}, stands on the rocks at the base of the mountain with both arms raised high above his head and holds {TABLETS}, over his head, about to throw them down. {ONE}. Exactly two slabs. {ROCKBG}. Medium-wide view, from the side.",
  "The old man holds the two stone slabs high above his head with both hands and trembles with anger; he does not let go of them during the shot." + CAPE)
S('A19d', 'T', [], "Close view of bare rocky ground at the foot of a mountain: broken pieces of flat grey stone slabs lie scattered, sharp-edged, some still covered with rows of fine engraved marks. No whole slab is left. {EMPTY}. Dusk light.",
  "Nothing moves; the broken pieces lie exactly where they are painted." + AIR)
S('A19e', 'I', [], "The dancing has stopped: a crowd of {HEBREWS}, stand frozen in red firelight, arms sinking, and stare in fright toward us. {NOSWORD}. {CAMPBG}. Medium-wide view.",
  "The people stand frozen and stare; one woman slowly lowers her hand. Everyone stays in his place. Nobody smiles.")
S('A20a', 'T', [], "A great, fierce fire of stacked wood on open ground at night, and in the middle of the flames {CALF}, blackened, softening and sinking to one side. {EMPTY}. Medium view.",
  "The fire burns strongly around the golden statue and stays the same size. The statue sinks very slowly a little to one side. No explosion and no sparks.")
S('A20b', 'T', ['MOSES'], "{MOSES}, stands beside a great fire at night and watches it burn, hard-faced, the red light on him; at the edge of the light stand silent Israelites, only dark shapes. {NOHALO}. {NOSWORD}. Medium-wide view.",
  "The old man stands and watches the fire without moving; the fire burns steadily and stays the same size." + SHUT + CAPE)
S('A20c', 'T', [], "Close view: {HANDSM} grind blackened lumps of gold to fine dull-golden powder with a heavy round stone on a flat rock. {HANDS}. Daylight.",
  "The hands press the heavy stone slowly back and forth a little on the flat rock. The golden powder stays on the rock. Nothing flies up.")
S('A20d', 'T', ['MOSES'], "{MOSES}, stands at the edge of {BROOK}, and strews dull-golden powder from his open hand over the water. {ONE}. {ROCKBG}. Medium view, from the side.",
  "The old man holds his hand open over the water; a little fine powder falls on it. The water stays calm and clear, no foam and no waves." + SHUT + CAPE)
S('A20e', 'T', [], "Israelite men and women in wool clothes of brown, cream and dull red kneel ashamed along {BROOK}, and drink water from clay bowls and from their cupped hands, their faces lowered. {NOSWORD}. {ROCKBG}. Medium-wide view.",
  "The people kneel and drink slowly with lowered faces. Everyone stays in his place. The water stays calm.")
S('A21a', 'T', ['MOSES', 'AARON'], "Two old brothers face each other on open ground: on the left {MOSES}, stern and grieved, one open hand turned toward the ashes of a burned-out fire; on the right {AARON}, with lowered eyes, his arms hanging at his sides. {TWO}. Morning light. {ROCKBG}. Medium view.",
  "The grey-bearded man on the left speaks low, his open hand still; the white-haired man on the right keeps his eyes lowered and his arms at his sides. They do not touch.")
S('A21b', 'T', ['MOSES'], "Close portrait of {MOSES}, looking at someone beside him outside the picture with grief and stern reproach. {ONE}. {ROCKBG}. {NOHALO}. Close view.",
  "He speaks low and sternly to someone at the side." + LIPS + CAPE)
S('A22a', 'T', ['AARON'], "Close portrait of {AARON}, anxious and ashamed, both open palms raised a little in front of his chest as he pleads with someone outside the picture. {ONE}. {ROCKBG}. Close view.",
  "The white-haired old man pleads in a low voice, his palms raised and almost still." + LIPS + " He does not smile." + CAPE)
S('A22b', 'T', ['AARON'], "{AARON}, turns half away and gestures with one open hand toward the camp behind him, where a sullen crowd of Israelites stands far off, small. He is the only person near us. {NOSWORD}. {CAMPBG}. Medium view.",
  "The old man speaks and keeps his open hand toward the camp; the far crowd stands still and stays small." + LIPS + CAPE)
S('A23a', 'I', [], "Seen as a memory, dim, with the edges of the picture fading into shadow: a pressing crowd of angry Israelite men with full dark beards in wool tunics, seen from close in front, shouting, their empty fists raised. {NOSWORD}. {CAMPBG}. Medium view.",
  "The men press together and shake their raised empty fists a little. Their number stays the same. Nobody comes closer.")
S('A24a', 'T', [], "Seen as a memory: two old hands, from long sleeves of undyed cream wool with a fold of olive-green mantle, open over a glowing bed of embers, and a cloth full of small gold rings slides down into the fire. {HANDS}. Night, red light. Close view.",
  "The gold rings lie on the embers and glow in the heat; the old hands stay open above. No flames leap up and no sparks fly.")
S('A24b', 'T', ['MOSES', 'AARON'], "On the left {AARON}, ends his excuse with a helpless lift of both empty hands; on the right {MOSES}, looks at him in silence, unmoved, his arms hanging at his sides. {TWO}. {ROCKBG}. Medium view.",
  "The white-haired man slowly lets his empty hands sink; the grey-bearded man looks at him without moving. Both mouths stay closed. They do not touch.")
S('A25a', 'T', [], "The camp in disorder in harsh morning light: Israelite men and women in long wool clothes run and stagger between low cream and brown cloth shelters, some shouting, some quarrelling with raised empty hands, overturned baskets and clay cups on the ground. {NOSWORD}. {MODEST}. Wide view.",
  "The people sway, gesture and push past one another, staying near their places. No dust rises. Nobody falls.")
S('A25b', 'I', [], "Far off on a bare ridge above the plain a few small dark figures of desert strangers stand and look down at the Israelite camp and point, mocking. They are seen from behind: only backs. {NOSWORD}. Very wide view.",
  "The small figures on the ridge stand and look down; one keeps pointing." + BACKS)
S('A26a', 'T', ['MOSES'], "{MOSES}, stands alone and upright between two heaps of rough field stones that mark the entrance to the camp, one arm raised high, his open hand empty, and calls out. {ONE}. {CAMPBG}. {NOHALO}. Wide view, from the front.",
  "The old man keeps his arm raised and calls out in a firm voice." + LIPS + CAPE)
S('A26b', 'T', ['MOSES'], "{LEVITES}, stream from all sides out of the camp and gather close around {MOSES}. {ONLYM} and the only old man. {NOSWORD}. {CAMPBG}. Wide view.",
  "The men stand gathered around the old man and look at him; a few at the edge take one short step nearer. Hands stay empty." + CAPE)
S('A26c', 'I', [], "Close view of four men of {LEVITES}; they stand shoulder to shoulder, grave and resolved, looking at someone outside the picture. Exactly four men. Hands empty. {ROCKBG}. Medium-close view.",
  "The four men stand still, breathe and look ahead gravely. Exactly four men from beginning to end. Mouths stay closed.")
S('A27a', 'T', ['MOSES'], "{MOSES}, speaks to {LEVITES}, who stand in a half circle before him, seen from behind; his face is heavy with what he has to say. {ONLYM}. {NOHALO}. {ROCKBG}. Medium view.",
  "The old man speaks slowly and gravely; the men stand still with their backs to us and listen." + BACKS + LIPS + CAPE)
S('A27b', 'T', [], "Close view: the hands of a man in a cream wool tunic fasten {SWORD}, to a dark-brown leather belt at his side. The blade is not seen. {HANDS}. {ROCKBG}.",
  "The hands pull the leather strap tight and rest on it. The sword stays in its sheath the whole time; no blade is seen.")
S('A27c', 'T', [], "Close portrait of one of {LEVITES}: a man of about thirty-five with a black beard, his eyes lowered in anguish, his lips pressed together. {ONE}. Behind him only pale empty sky. Close view.",
  "The man breathes heavily, his eyes lowered, his lips pressed together. His face stays as grave as it is painted; he does not smile.")
S('A28a', 'T', [], "Seen from behind: {LEVITES}, walk in a loose line into the camp between the low cloth shelters, each with {SWORD}, at his belt, their hands empty. We see only backs. {NOBLOOD}. Wide view, heavy dark sky.",
  "The men walk slowly away from us between the shelters and stay in the picture." + BACKS + " The swords stay in their sheaths.")
S('A28b', 'I', [], "The long shadows of men with short swords in their hands fall across the plain cream cloth wall of a shelter; no person is seen, only the shadows. {NOBLOOD}. Low red evening light. Medium view.",
  "The dark shadows move slowly along the cloth and pass on. The cloth hangs still.")
S('A28c', 'I', [], "Evening after a terrible day: an empty lane between low cream and brown cloth shelters, a dropped hand drum, a broken clay cup and one lost sandal on the ground. {EMPTY}. {NOBLOOD}. Wide view.",
  "Nothing moves but one loose edge of cloth that stirs a little. Everything on the ground stays exactly where it lies." + AIR)
S('A28d', 'I', [], "Dusk: on the open plain outside the camp, far off, long rows of low shapes completely covered with plain cream and brown cloths lie on the ground, and small bowed figures of mourners stand beside them. {NOBLOOD}. Very wide view.",
  "The small mourners stand bowed and still. The covered shapes lie completely still. The light stays as it is painted.")
S('A29a', 'T', ['MOSES'], "{MOSES}, stands with one hand lifted, palm down, over {LEVITES}, who kneel before him on both knees with bowed heads and empty hands, weary and grieving. {ONLYM}. {NOHALO}. {NOSWORD}. {ROCKBG}. Medium-wide view.",
  "The old man holds his hand still above the kneeling men and speaks quietly; the men stay kneeling with bowed heads." + LIPS + CAPE)
S('A29b', 'I', [], "Close view of one of {LEVITES}, kneeling with bowed head, his empty, open hands lying on his knees, grief in his bearing. {ONE}. {ROCKBG}. Soft daylight. Medium-close view.",
  "The man kneels with bowed head and breathes slowly; his empty hands lie still.")
S('A30a', 'T', ['MOSES'], "Morning: {MOSES}, stands on a low rise and speaks gravely to a silent, ashamed crowd of {HEBREWS}, who sit on the ground before him with lowered heads. {ONLYM}. {NOSWORD}. {NOHALO}. {ROCKBG}. Wide view.",
  "The old man speaks slowly; the people sit still with lowered heads." + LIPS + CAPE)
S('A30b', 'T', [], "Close view of Israelite men and women sitting on the ground with bowed heads, a woman in dull red covers her face with her scarf, an old man leans his forehead on his hand. {BAREEARS}. {ROCKBG}. Medium-close view.",
  "The people sit with bowed heads and breathe; everyone stays as painted.")
S('A30c', 'T', ['MOSES'], "Seen from behind and far off: {MOSES}, climbs alone up the steep, stony path on {CLOUDMT}. {ONE}. No staff, hands empty. Very wide view.",
  "The small figure takes slow steps up the path and stays small; he never turns round. The cloud drifts very slowly." + CAPE)
S('A31a', 'T', ['MOSES'], "{MOSES}, lies face down, prostrate {SUMMIT}, arms stretched out before him; {GLOW} touches the rock near him. {ONE}. {NOHALO}. Wide view.",
  "The old man lies prostrate and breathes; his hands stay where they are. The cloud drifts very slowly." + CAPE + LIGHT)
S('A31b', 'T', [], "Seen as a memory, dim and dark, with the edges of the picture lost in shadow: {CALF}, alone in red firelight. {EMPTY}. Medium view.",
  "The red light glimmers faintly on the metal." + IDOL)
S('A32a', 'T', ['MOSES'], "Close portrait of {MOSES}, looking up with an anguished, loving face, his open hand laid on his own chest; behind him only dense grey cloud. {ONE}. {NOHALO}. No bright patch behind his head. Close view.",
  "He speaks low and brokenly, his hand still on his chest." + LIPS + " His eyes stay natural and dark, his face stays as painted; he does not smile." + CAPE)
S('A32b', 'I', [], "An image of a book as people then knew it: one long scroll of pale leather, half unrolled on dark rock, its open part covered with close, dim rows of tiny marks far too small to read; pure golden-white light falls on it from outside the frame. {EMPTY}. Close view.",
  "Nothing moves. The scroll lies exactly as it is painted; its marks never change." + LIGHT)
S('A33a', 'T', ['MOSES'], "{MOSES}, kneels {SUMMIT}, seen from behind, small before a towering bank of cloud with {GLOW}. {ONE}. {NOHALO}. Very wide view.",
  "The old man kneels still and never turns round. The great cloud drifts very slowly." + CAPE + LIGHT)
S('A33b', 'I', [], "Very close view of the open part of a scroll of pale leather with dim rows of tiny marks far too small to read, and in one row an empty, smooth place where nothing is written. Soft light from outside the frame. {EMPTY}.",
  "Nothing moves; the scroll and the empty place stay exactly as they are painted.")
S('A34a', 'I', [], "{IMAGINED}: {HOST}, walk away from us across {WILDER}, toward a far, bright horizon, and before them, far ahead, one soft, formless brightness goes over the land. {FORMLESS}. Very wide view, only backs are seen.",
  "The multitude moves slowly forward in the direction it already faces." + BACKS + LIGHT)
S('A34b', 'T', ['MOSES'], "Close portrait of {MOSES}, listening with bowed head and closed eyes, grave, in dense grey cloud. {ONE}. {NOHALO}. No bright patch behind his head. Close view.",
  "He listens with closed eyes and breathes slowly; his eyes stay closed the whole time." + SHUT + CAPE)
S('A35a', 'T', [], "In the camp a sick Israelite man of about fifty lies on a woven mat under a brown wool blanket, his eyes closed, and his wife in a dull-red dress and linen head scarf kneels beside him and lays a damp cloth on his forehead. {TWO}. No sores. {CAMPBG}. Medium view.",
  "The woman holds the cloth on the sick man's forehead; he breathes weakly with closed eyes.")
S('A35b', 'T', [], "Dusk over {HCAMP}; between the shelters people sit bowed beside others who lie on mats under blankets; a heavy, dull sky. {NOBLOOD}. Wide view.",
  "The people sit still beside the sick; one bows his head lower. Nothing else moves." + AIR)

# ===== Exodus 33
S('B01a', 'T', ['MOSES'], "{MOSES}, stands on open ground at the foot of the mountain, his face lifted, listening; {ONE}. {ROCKBG}. {NOHALO}. Early morning light. Medium-wide view.",
  "The old man stands listening with lifted face." + SHUT + CAPE)
S('B01b', 'I', [], "Seen from a high place: beyond bare desert mountains, far away on the horizon, a strip of green, hilly land in mild light. {EMPTY}. {OPENBG}. Very wide view.",
  "Nothing moves but the slow drift of a few high clouds; the land stays as it is painted.")
S('B01c', 'T', ['ABRAHAM'], "Seen as a memory in soft golden light: {ABRAHAM}, stands on a green hilltop and looks out over {LAND}. {ONE}. He is seen from behind. {NOHALO}. Wide view.",
  "The old man looks out over the land and never turns round; everything else stays as it is painted." + CAPE)
S('B02a', 'I', [], "Far off, on hills under a wide sky, small walled towns of tan mud brick, each on its own hill, one behind the other into the distance. {EMPTY}. Very wide view.",
  "Nothing moves but slow high clouds; the towns stay exactly as they are painted. No smoke and no fire.")
S('B02b', 'I', [], "{IMAGINED}: men of Canaan with dark beards, in fringed wool robes of ochre, dark green and dull red, with small round leather shields, hurry away from us over a stony hill, seen from behind. We see only backs. {NOBLOOD}. {OPENBG}. Wide view.",
  "The men move away over the hill in the direction they already go and stay in the picture." + BACKS)
S('B03a', 'T', [], "{LAND}: in the foreground a white goat with full udders grazes, and beside it golden honeycomb drips slowly in the hollow of an old olive tree with a few bees. No people. Warm light. Medium-wide view.",
  "The goat grazes quietly; two or three bees move at the comb. The honey does not pour.")
S('B03b', 'T', [], "{WILDER}: the multitude of Israel stands small on the empty plain, and high above and behind them the dark cloud stays on the mountain, apart from them, with a wide empty space between. Very wide view.",
  "The people stay where they are; the cloud drifts very slowly on the mountain and comes no nearer.")
S('B04a', 'T', [], "{HEBREWS}, sit on the ground in front of their shelters in deep mourning, heads bowed, hands over their faces, ash on their hair. {NOSWORD}. {CAMPBG}. Wide view.",
  "The people sit and mourn quietly, swaying very slightly. Everyone stays in his place.")
S('B04b', 'T', [], "Close view of an Israelite woman of about forty with warm olive-brown skin, in a brown dress and linen head scarf, who sits on the ground and lays a plain gold armlet and a string of beads down on a cloth beside her. {ONE}. {CAMPBG}. Medium-close view.",
  "The woman's hand rests on the armlet on the cloth and then draws back. She looks down gravely; she does not smile.")
S('B05a', 'T', ['MOSES'], "{MOSES}, stands before the people, {CROWD}, and speaks with a grave, sorrowful face. {ONLYM} and the only old man in front. {CAMPBG}. {NOHALO}. Medium view.",
  "The old man speaks slowly; the people stand still and listen." + LIPS + CAPE)
S('B05b', 'I', [], "The dark storm cloud on the summit of {SINAI}, lit from inside by a deep red-golden glow like fire. {FORMLESS}. {EMPTY}. Wide view from below.",
  "The dark cloud rolls very slowly; the glow inside stays as it is painted." + LIGHT)
S('B05c', 'T', [], "Israelite men and women in wool clothes of brown, cream and dull red take off bracelets, armlets and necklaces, their faces downcast. {NOSWORD}. {CAMPBG}. Medium view.",
  "The people quietly slip bracelets and necklaces off; small movements of the hands. Nobody smiles.")
S('B06a', 'T', [], "Close view from above: plain gold armlets, bracelets and bead necklaces lie in a heap on bare stony ground, left there; around them only the hems and sandals of people in plain wool. {HOLDGOLD}. No faces.",
  "The heap lies still. The people's hems and sandals hardly move.")
S('B06b', 'T', [], "Seen from behind, a plain, unadorned crowd of {HEBREWS}, bare of all jewelry, stands before the great bare mountain with its head in cloud. {NOSWORD}. Wide view.",
  "The people stand still before the mountain." + BACKS + " The cloud drifts very slowly.")
S('B07a', 'T', ['MOSES'], "{MOSES}, walks alone out of the camp over the open plain with a big bundle of folded dark-brown tent cloth on his shoulder; the camp lies behind him, small. {ONE}. {WILDER}. Wide view.",
  "The old man walks slowly forward with the bundle on his shoulder and stays fully in the picture." + SHUT + CAPE)
S('B07b', 'T', ['MOSES'], "Out on the empty plain {MOSES}, ties a rope of {TOM}, to a wooden peg in the ground. {ONE}. The camp is only a thin line far away. Medium-wide view.",
  "The old man bends over the peg and tightens the knot; the tent stands firm and its cloth hangs still." + CAPE)
S('B07c', 'T', [], "{TOM}, stands all alone on the wide stony plain; far behind it, at a great distance, lies the camp, tiny, at the foot of the red-brown mountain. {EMPTY}. Very wide view.",
  "Nothing moves; the tent cloth hangs still. The light stays as it is painted.")
S('B07d', 'T', [], "Two men of Israel, a man in a brown tunic and an old man in a grey robe, walk over the empty plain toward {TOM}, that stands alone at a distance. They are seen from behind. {TWO}. Wide view.",
  "The two men walk slowly toward the tent and stay in the picture." + BACKS)
S('B08a', 'T', ['MOSES'], "{MOSES}, walks slowly through {TENTS}, and at the entrance of every tent on both sides people stand and watch him in silence. {ONLYM}. {NOSWORD}. {NOHALO}. Wide view.",
  "The old man walks two slow steps forward and stays in the picture; the people stand at their tents and watch him." + CAPE)
S('B08b', 'T', [], "Medium view of an Israelite family, a bearded father in a brown tunic, a mother in a dull-red dress and head scarf and a boy of about eight, who stand at the entrance of their plain cream cloth tent and look into the distance. {THREE}. {BAREEARS}. Daylight.",
  "The three stand still and look into the distance. Exactly three people.")
S('B08c', 'T', ['MOSES'], "Seen from far behind: {MOSES}, small, goes alone over the empty plain and is about to step into the entrance of {TOM}. {ONE}. Very wide view.",
  "The small old man takes one or two slow steps toward the open entrance; he never turns round." + CAPE)
S('B09a', 'T', [], "{TOM}, alone on the plain, and {CLOUDDOOR}. {EMPTY}. Wide view.",
  "The tent cloth hangs still." + PILL)
S('B09b', 'T', ['MOSES'], "{TENTIN}: {MOSES}, stands inside and faces the open entrance, which is filled completely with white cloud and {GLOW}. {ONE}. {NOHALO}. Medium-wide view, he is seen from the side.",
  "The old man stands before the bright entrance and listens. The cloud drifts very slowly." + SHUT + CAPE + LIGHT)
S('B10a', 'T', [], "Seen from the camp: {HEBREWS}, stand at the entrances to their cream and brown cloth tents, and far away over the plain, small, they see {PILLARC}, in front of one lonely dark tent. Very wide view.",
  "The people stand and look toward the far cloud." + PILL)
S('B10b', 'T', [], "Israelite men, women and children bow low to the ground, each family at the entrance to its own plain cloth tent, one tent beside the other; seen from the side. {NOSWORD}. Wide view.",
  "The people stay bowed low with their hands on the ground; one slowly bows deeper. Nobody rises.")
S('B11a', 'T', ['MOSES'], "{TENTIN}: {MOSES}, sits on the rug, leaning a little forward, and speaks quietly and trustfully, one hand open, toward {GLOW} that fills the entrance. {ONE}. {NOHALO}. No second person is there. Medium view.",
  "The old man speaks quietly, his open hand almost still." + LIPS + CAPE + LIGHT)
S('B11b', 'T', ['MOSES'], "Evening: {MOSES}, walks back over the plain toward the camp, coming toward us, peace on his tired face; behind him, small, stands the lonely dark tent. {ONE}. {NOHALO}. Wide view.",
  "The old man walks slowly toward us, stays at the same distance and fully in the picture." + SHUT + CAPE)
S('B11c', 'T', ['JOSHUA'], "Night: {JOSHUA}, sits alone on the rug at the open entrance of {TOM}, his cloak around him, awake, looking into the dim inside of the tent. {ONE}. No lamp, no fire. Medium view.",
  "The young man sits still and keeps watch, breathing calmly; his mouth stays closed.")
S('B12a', 'T', ['MOSES'], "{TENTIN}: {MOSES}, stands and speaks earnestly with both open hands held before him, daylight on his face from the entrance. {ONE}. {NOHALO}. Medium view.",
  "The old man speaks earnestly in a low voice; his open hands move very little." + LIPS + CAPE)
S('B12b', 'I', ['MOSES'], "{MOSES}, stands alone on a low rock, seen from behind, and before him on the plain spreads the immense camp of his people, more than he can count. {ONE} near us. {HCAMP}. Very wide view.",
  "The old man looks over the camp and never turns round. The camp stays as it is painted." + CAPE)
S('B12c', 'T', ['MOSES'], "Close portrait of {MOSES}, questioning, earnest, searching, looking up; behind him only the dark cloth of a tent. {ONE}. {NOHALO}. Close view.",
  "He speaks low, looking up." + LIPS + " His eyes stay natural and dark." + CAPE)
S('B13a', 'T', ['MOSES'], "{TENTIN}: {MOSES}, kneels with bowed head, one hand on the ground, the other on his chest, in soft light from the entrance. {ONE}. {NOHALO}. Medium view, from the side.",
  "The old man kneels and prays in a low voice." + LIPS + CAPE + LIGHT)
S('B13b', 'T', [], "Evening in the camp: an Israelite mother in a grey-blue dress and linen head scarf holds a sleeping small child, an old man with a white beard sits beside her, and a father breaks flat bread for two children; tired, ordinary people. {BAREEARS}. {CAMPBG}. Medium view.",
  "The people sit quietly; the mother rocks the sleeping child very gently. Everyone stays in place.")
S('B14a', 'T', [], "{GLOW} fills the open entrance of a dark-brown goat-hair tent, seen from inside the dim tent, and falls softly over the empty woven rug. {EMPTY}. Medium view.",
  "The bright cloud in the entrance drifts very slowly." + LIGHT)
S('B14b', 'T', ['MOSES'], "Close portrait of {MOSES}, his lined face eased, eyes closed, the long strain gone out of it, in soft, even light; behind him only the dark cloth of a tent. {ONE}. {NOHALO}. Close view.",
  "He breathes out slowly and his shoulders sink; his eyes stay closed the whole time and his mouth stays closed." + CAPE)
S('B15a', 'T', ['MOSES'], "{TENTIN}: {MOSES}, on his knees, stretches out one hand in entreaty toward the bright entrance, urgent. {ONE}. {NOHALO}. The hand is empty. Medium view, from the side.",
  "The old man pleads in a low voice, his empty hand stretched out and still." + LIPS + CAPE + LIGHT)
S('B16a', 'I', [], "{HOST}, walk through a wide desert valley, and above and before them stands {PILLARC}. Very wide view.",
  "The multitude moves slowly forward in the direction it already faces." + PILL)
S('B16b', 'I', [], "A wide land seen from high above, with the far lights of many scattered towns and villages in the dusk, and alone in the dark desert one camp with a soft white pillar of cloud over it. {EMPTY}. Very wide view from the air.",
  "Nothing moves; the tiny lights stay as they are painted and the pillar of cloud stays one upright column.")
S('B17a', 'T', ['MOSES'], "{MOSES}, stands at the entrance of {TOM}, his face lifted, and before him on the ground stands the white pillar of cloud, soft and close. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view, from the side.",
  "The old man stands with lifted face and listens." + SHUT + CAPE + PILL)
S('B17b', 'T', ['MOSES'], "Close portrait of {MOSES}, moved and thankful, his dark eyes lifted, in soft, even daylight; behind him only the dark cloth of a tent. {ONE}. {NOHALO}. Close view.",
  "He looks up and breathes quietly; his eyes stay natural and dark and his mouth stays closed." + CAPE)
S('B18a', 'T', ['MOSES'], "{MOSES}, stands with both arms spread low and open hands, his face lifted in longing toward a towering bank of white cloud with {GLOW}. {ONE}. {NOHALO}. No tents. Wide view, from the side.",
  "The old man speaks one quiet sentence, looking up; his arms stay low and open." + LIPS + CAPE + LIGHT)
S('B19a', 'I', [], "Pure golden-white light passes softly behind drifting cloud over a bare granite mountainside, touching rock after rock with colour. {FORMLESS}. {EMPTY}. Wide view.",
  "The cloud drifts very slowly over the rock." + LIGHT)
S('B19b', 'T', ['MOSES'], "{MOSES}, bows low from the waist before {GLOW}, his hands crossed on his chest. {ONE}. {NOHALO}. Behind him only bare rock and cloud. Medium view, from the side.",
  "The old man stays bowed low and breathes; he does not straighten." + CAPE + LIGHT)
S('B19c', 'I', [], "Mild morning light on the camp: an Israelite father in a brown tunic lifts his kneeling, weeping grown son by the arms and holds him close. {TWO}. {CAMPBG}. Medium view.",
  "The father holds his son close; both stand still and breathe. The father does not smile; his face is full of compassion. Exactly two people.")
S('B20a', 'T', ['MOSES'], "{MOSES}, covers his face with the edge of his grey mantle and turns his head away from a brightness beside him, outside the frame. {ONE}. {NOHALO}. Behind him only bare rock. Medium-close view.",
  "The old man keeps his face hidden behind the cloth and stands still." + LIGHT)
S('B21a', 'T', [], "High on the bare mountain a flat, solid shoulder of red-brown rock beside {CLEFT}. Mild light. {EMPTY}. Wide view.",
  "Nothing moves but thin cloud far off that drifts very slowly.")
S('B21b', 'I', ['MOSES'], "{IMAGINED}: {MOSES}, stands on a solid shoulder of rock high on the mountain beside {CLEFT}. {ONE}. {NOHALO}. Wide view.",
  "The old man stands still upon the rock." + SHUT + CAPE)
S('B22a', 'I', ['MOSES'], "{IMAGINED}: {MOSES}, stands pressed deep inside {CLEFT}, small between the high walls of stone, his face bowed. {ONE}. {NOHALO}. Medium-wide view.",
  "The old man stands still in the cleft with bowed face; the rock does not move." + SHUT + CAPE)
S('B22b', 'I', [], "{IMAGINED}: {CLEFT}, its opening covered from outside by deep, soft shadow and cloud, while pure golden-white light passes by outside and rims the edges of the rock. {FORMLESS}. {EMPTY}. Wide view.",
  "The soft shadow and cloud lie over the opening and drift very slowly." + LIGHT)
S('B23a', 'I', ['MOSES'], "{IMAGINED}: seen from inside the dark cleft, over the shoulder of {MOSES}, who is seen from behind: outside, a great, formless brightness is moving away into the distance over the mountains and is already past. {FORMLESS}. {ONE}. {NOHALO}. Wide view.",
  "The old man looks out and never turns round. The far brightness stays formless and far away." + CAPE + LIGHT)
S('B23b', 'T', ['MOSES'], "Evening: {MOSES}, stands alone, small, at the foot of {CLOUDMT}, and looks up to where he is to go. {ONE}. He is seen from behind. Very wide view.",
  "The small old man stands still and looks up; he never turns round. The cloud drifts very slowly." + CAPE)

NOTES = [
 "Text: Exodus 32:1-35 and 33:1-23 in full, no verse skipped or abridged (58 verses, one beat per verse), cut from the BSB text by program with a check that every word is spoken. Speakers: N narrator, G the LORD, MO Moses, AA Aaron, JS Joshua (first spoken words in the film, 32:17), PE the people. Words quoted inside a speech stay in the speaker's voice. Read verse by verse in the local snapshot; the four dots in 32:32 are the BSB's own broken-off sentence.",
 "Still ids: A = chapter 32, B = chapter 33, then verse number and a letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized. The file is built by build_episode.py.",
 "MOSES and AARON are the sheets of s03e01, JOSHUA of s03e02d, ABRAHAM of s02e01e, ISAAC_ELDER of s02e03a, JACOB_G of s02e03f, word for word. No new sheets. Blocks later units should copy: CALF, TABLETS (Exodus 34:1 'like the originals'), TOM (the Tent of Meeting of 33:7, a plain tent, not the tabernacle), CLOUDDOOR, LEVITES, CLEFT.",
 "God is never shown: cloud, fire-coloured cloud and formless light only. 33:11 'face to face' is Moses speaking toward light in the entrance, nobody opposite him; 33:20 'no one can see Me' is spoken a few verses later and the film does not explain how the two fit. 33:22-23 'My hand' and 'My back' are spoken as written and pictured only as shadow over the cleft and light already gone past; they are promises here, painted as things to come (Exodus 34 tells the event).",
 "32:4 the calf is chest high (I: the text gives no size) with engraved lines; whether it stands for another god or for the LORD (32:5) is not decided. 'Gods' is spoken as the BSB has it. 32:6 'revelry' is eating, loud singing and dancing, everyone adult and fully dressed; nothing sexual is suggested.",
 "32:15-16 the tablets are two plain rectangular slabs, no rounded tops (I), written on both sides (T); the writing is only unreadable strokes. 32:19 the throw is shown as the raised slabs and then the broken pieces. 32:20 the water is a stream from the mountain (I, from Deuteronomy 9:21).",
 "32:24 Aaron's account differs from 32:4 and is pictured as he tells it (rings sliding into the fire) without comment. 32:27-28 the killing is spoken as written and not shown: sheathed swords, shadows on cloth, an empty lane, covered shapes far off; no blow, no blood, no body. 32:32 the 'book' is a scroll with unreadable marks (I). 32:35 the plague is sickness without sores; its kind and length are not said.",
 "32:34, 33:2 the angel is spoken of but never pictured as a figure. 33:2 the peoples are unnamed men seen from behind. 33:6 the jewelry lies left on the ground (I). 33:7-11 describe what Moses 'used to do'; the order against the tabernacle is not discussed. 33:11 Joshua is about thirty (I).",
 "Narration is not generated in this unit; shots are laid at assembly.",
]
ep = {"id": ID, "title": "Sinai, part 4 of 5: The golden calf and the Tent of Meeting", "passage": "Exodus 32–33", "translation": "Berean Standard Bible", "takes": 3, "style": f['style'].replace("No text, no hieroglyphs", "No captions, no readable lettering, no hieroglyphs"), "characters": C, "blocks": B, "voices": VO,
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": old.get('selects', {}), "cues": [], "card_title": "The Golden Calf",
      "card_notes": ["Every spoken word is Scripture: Exodus 32:1–33:23, complete.", "The imagery is artistic interpretation."], "notes": NOTES}
if os.path.exists(f'episodes/{ID}/fixes.py'): exec(open(f'episodes/{ID}/fixes.py').read())
ids = [s['id'] for s in stills]; assert len(set(ids)) == len(ids)
for s in stills:
    left = re.sub(r'\{(\w+)\}', lambda m: '' if m.group(1) in C or m.group(1) in B else 'BAD' + m.group(1), s['prompt']); assert 'BAD' not in left, (s['id'], left)
    for c in C: assert (('{' + c + '}') in s['prompt']) == (c in s['refs']), (s['id'], c)
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', sum(c['duration'] for c in clips), 'clip seconds')
print('noref', ','.join(i['id'] for i in stills if 'JOSHUA' in i['refs']))
