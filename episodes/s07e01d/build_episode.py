#!/usr/bin/env python3
"""Builds episodes/s07e01d/episode.json (Ezekiel 38-48, selected; a paintings unit: no clips). Run from the repo root. Needs episodes/s07e01a/episode.json (EZEKIEL)."""
import sys, re; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e01d'; a = L('s07e01a'); ez = a['characters']['EZEKIEL']
C = {
 'EZEKIEL': ez,
 'EZEKIEL_O': {"name": "Ezekiel at fifty", "ref": "refs/REF-EZEKIEL-FIFTY.jpg", "voice": ez['voice'],
  "desc": "Ezekiel the son of Buzi, now a man of fifty, lean and a little bent, with weathered olive-brown skin, a long, narrow, intense face with hollow cheeks, deep lines on his high, broad forehead, a slightly hooked nose and very large, dark, wide-awake eyes under straight, greying brows, thick, wavy, iron-grey hair to his collar and a full, untrimmed, grey-and-black beard, bareheaded, wearing an ankle-length long-sleeved robe of undyed, worn linen with a plain white woven sash, a dark plum-brown wool cloak over his shoulders and worn leather sandals"},
 'BRONZE': {"name": "the man like bronze", "ref": "refs/REF-MAN-LIKE-BRONZE.jpg", "voice": "bm_fable -1",
  "desc": "the man whose appearance is like bronze, a very tall, strong, upright man of no certain age whose skin all over has the deep, warm, metallic sheen of polished bronze, with a calm, grave, beardless, broad-browed face, natural dark eyes and close-cropped bronze-coloured hair, wearing a plain, ankle-length, long-sleeved white linen robe with a linen belt, barefoot, without wings"},
 'TEMPLE_E': {"name": "the temple of the vision", "ref": "refs/REF-TEMPLE-EZEKIEL.jpg", "voice": "",
  "desc": "the temple of the vision: one tall, long, rectangular, flat-roofed house of smooth, white-golden stone on a high stone platform with ten broad steps up to its front, where a high, plain, square, open porch stands between two round, smooth, free-standing columns, one on each side; no gable, no arches, no dome, no towers, no other columns"},
}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'EXILES', 'TELABIB', 'PLAINBG', 'ROOMBG', 'GLORY', 'NOFIG', 'HEAVBG', 'WIND']}
B.update({
 "PRECINCT": "a perfectly square, wide temple precinct of white-golden stone on the broad top of a very high mountain: a high, plain, straight outer wall on all four sides, one tall, square gatehouse in the middle of the wall, wide paved courts, and in the innermost court one tall, flat-roofed house; no arches, no domes, no round towers",
 "GATEE": "the great gate that faces east: a tall, plain, square gateway of white-golden stone with a flat lintel and seven broad steps, in a high, straight wall; no arch",
 "WALLBG": "Behind there is only one high, plain wall of smooth white-golden stone, out of focus",
 "HORDE": "riders and foot soldiers from many northern peoples in dark leather, furs and iron scales, with round shields, bows, spears and swords, their faces lost in shadow and dust",
 "VILLAGES": "small, open, peaceful villages of low, flat-roofed stone houses without any walls among vineyards and flocks on green hills",
 "RIVER": "a clear, shining river",
 "RTREES": "big, dense, dark-green fruit trees full of many kinds of fruit",
})
VO = {"G": "bm_george -2", "EZ": ez['voice'], "MB": C['BRONZE']['voice']}
n = 0
def say(ch, v, q='G', open_=False, only=None):      # Ezekiel tells his book himself (EZ); q = inside the double quotation marks; only = a verbatim part of the verse
    global n
    t = only or bsb.verse('EZK', ch, v); assert t in bsb.verse('EZK', ch, v); segs = []; inq = open_
    for part in re.split('([“”])', t):
        if part in '“”' and part: inq = part == '“'
        elif part.strip(): segs.append({"sp": q if inq else 'EZ', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bezk{ch}_{v:02d}", "ref": {"book": 'EZK', "ch": ch, "v": [v, v]}, "segs": segs})
O = True      # compile phase (COMPILE.md): only the verses that have pictures; Ezekiel is heard, not seen, because REF-EZEKIEL-FIFTY was never made
say(38, 1); say(38, 2); say(38, 3, 'G', O); [say(38, v, 'G', O) for v in (15, 16, 18, 19, 20, 23)]
[say(39, v, 'G', O) for v in (7, 28, 29)]
say(40, 1); say(40, 2); say(40, 3)
[say(43, v) for v in range(1, 6)]; t = bsb.verse('EZK', 43, 7); say(43, 7, 'G', False, t[:t.index('forever.') + 8])
say(47, 1); say(47, 3); say(47, 4); say(47, 5); say(47, 6, 'MB'); say(47, 7); say(47, 8, 'MB'); say(47, 9, 'MB', O); say(47, 12, 'MB', O)
say(48, 35, 'G', O)
print(len(author._beats), 'beats', n, 'words')
MADE = json.load(open(f'episodes/{ID}/selects.json'))
def P(i, prompt, tag='T'):
    if i in MADE: S(i, prompt, '', tag)      # the pictures that were never made stay in this file but not in the episode
if 0: REF('REF-EZEKIEL-FIFTY', "Character reference sheet of the same man twenty years older: {EZEKIEL_O}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. Twenty years have passed: his hair and beard are clearly iron-grey, his forehead and cheeks deeply lined. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.", ['EZEKIEL'])
REF('REF-MAN-LIKE-BRONZE', "Character reference sheet of {BRONZE}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. He is a living man, not a statue. {SHEETBG}.")
REF('REF-TEMPLE-EZEKIEL', "Reference painting of a building, seen from the front and a little from the left under a clear morning sky: {TEMPLE_E}. It stands in the middle of a wide, empty, paved court. {NOPEOPLE}. {NOWRITE}.")

# ===== A: Ezekiel 38, Gog
P('A01a', "{EZEKIEL}, sits alone at dusk at the edge of {TELABIB}, and has lifted his head, listening with his whole body. {ONE}. {NOHALO}. Medium-wide view.")
P('A02a', "Close view of {EZEKIEL}, his face set hard toward the dark north, {WIND}. {ONE}. {NOHALO}. Behind him only a heavy, stormy sky.")
P('A02b', "On a black hill against a red evening sky stands one single, huge, dark rider in scaled armour and a high iron helmet without crest, on a black horse, his face lost in shadow, countless spears far behind him. Wide view, from below.", 'I')
P('A03a', "{EMPTY}. A black wall of storm clouds stands motionless over a wide northern plain, and one single, enormous flash of white light splits it from top to bottom. Very wide view.")
P('A15a', "An endless mass of {HORDE}, thousands upon thousands on horses, pours out of dark, snowy northern mountains onto a plain. {NOBLOOD}. Very wide view, from above.")
P('A15b', "Low, close view: many heavy hooves of dark horses thunder over frozen ground, clods of earth and dust. No faces, no riders seen. {NOBLOOD}.", 'I')
P('A16a', "Seen from very high above: {VILLAGES}, lie in warm evening sun, and over the hills from the north creeps an immense, dark army like the shadow of a cloud covering the land. Very wide view.")
P('A16b', "An old shepherd and his grandchild stand among their sheep before an open village without walls and look, hand in hand, toward a dark line on the horizon. {TWO}. {GRAVE}. Medium-wide view, from behind and from the side.", 'I')
P('A18a', "The whole sky over the mountains of Israel glows deep red and gold, burning clouds rolled up like a wave above a tiny, dark army. {NOFIG}. Very wide view.")
P('A19a', "The ground of a wide valley breaks open in long, deep cracks, rocks leap, dust shoots up, and small riders are thrown into confusion. {NOBLOOD}. Wide view, from above.")
P('A20a', "A whole mountain side collapses and thunders down into a valley, cliffs falling, huge flocks of birds fleeing in the air. {NOPEOPLE}. Very wide view.")
P('A20b', "A purely animal scene: deer, wolves, foxes and wild goats run side by side in panic over a trembling, cracking hillside, none hunting the other. Only wild animals: no shepherd, no herdsman, no human being anywhere. Medium-wide view, from the side.")
P('A20c', "A high, thick wall of huge stone blocks breaks apart and falls, great blocks in the air, clouds of dust. {NOPEOPLE}. Medium-wide view.")
P('A23a', "People of many nations, seen from behind, stand scattered on far hills and shield their eyes from an immense, white-golden light that fills the sky after the storm. {NOFIG}. {NOHALO}. Very wide view.")
# ===== B: Ezekiel 39
P('B07a', "A great crowd of {EXILES}, kneels on a green hillside in clear morning light, their foreheads to the ground. {NOHALO}. Wide view.")
P('B07b', "An empty valley after the storm, broken spears, round shields and bows lying in the wet grass, and a first wide band of sunlight over them. {NOPEOPLE}. {NOBLOOD}. Wide view.", 'I')
P('B28a', "From many far roads long lines of homecoming people with children, donkeys and bundles stream together toward green mountains, the very last ones, an old man on crutches and a woman who supports him, large in the foreground, seen from behind. {NOHALO}. Wide view.")
P('B28b', "Close view: a worn, dusty foot in a broken sandal steps from the bank of a small stream onto fresh green grass. Only this one foot is seen, no person.", 'I')
P('B29a', "Warm, soft, golden rain of light falls from a wide open sky on a multitude of upturned faces of men, women and children. {NOFIG}. {NOHALO}. The light has no shape. Medium-wide view.")
# ===== C: Ezekiel 40, 42
P('C01a', "In a poor hut of brown mud brick {EZEKIEL_O}, sits on a mat in the first light of day, his hands on his knees, and looks up, seized by something. {ONE}. {ROOMBG}. {NOHALO}. Medium view.")
P('C01b', "The burnt, silent ruins of Jerusalem on their hill, long overgrown with thistles and young bushes, in pale dawn. {NOPEOPLE}. Wide view.")
P('C02a', "Seen from very high above, among clouds: one very high, solitary mountain in bright morning light, and on its broad top {PRECINCT}. {NOPEOPLE}. Very wide view.")
P('C02b', "{EZEKIEL_O}, small, seen from behind, stands on a mountain ridge above a sea of clouds, his cloak in the wind, and looks up to a great, white-golden wall on the height before him. {ONE}. {NOHALO}. Wide view.")
P('C03a', "In {GATEE}, stands {BRONZE}, a coil of white linen cord in his left hand and a long, straight, plain wooden measuring rod upright in his right hand. {ONE}. {NOHALO}. Wide view, from below.")
P('C03b', "Close view of the grave, calm, bronze-coloured face of {BRONZE}, looking at someone below him. {ONE}. {WALLBG}. {NOHALO}. The eyes are quite natural, without glow.")
P('C04a', "{BRONZE}, stands on the left with his long measuring rod and points with his open hand into the wide court; {EZEKIEL_O}, stands on the right and follows the hand with wide eyes. {TWO}. {WALLBG}. {NOHALO}. Medium-wide view, from the side.")
P('C04b', "Close view of {EZEKIEL_O}, taking in every detail, awe in his large eyes. {ONE}. {WALLBG}. {NOHALO}.")
P('D20a', "Seen straight from above, like an eagle: {PRECINCT}, its four outer sides exactly equal in length, and along the foot of the wall two tiny figures, one in white, one in dark brown. Very wide view.")
P('D20b', "Close view: a long, straight wooden measuring rod is laid along the foot of a smooth, white-golden stone wall by two hands that gleam like polished bronze, in wide sleeves of clean white linen. {HANDS}: exactly two hands. {NOWRITE}.")
# ===== E: Ezekiel 43, the glory returns
P('E01a', "{BRONZE}, walks ahead with his rod toward {GATEE}, and {EZEKIEL_O}, follows him, both seen from behind, their backs to us. {TWO}. {NOHALO}. Wide view.")
P('E02a', "Over dark eastern hills comes {GLORY}, immense, and the whole land below shines with it, every hill, every stone. {NOFIG}. {NOPEOPLE}. Very wide view.")
P('E02b', "Seen from inside a dark, square gateway of stone: outside to the east the whole earth is one wide shining, and the light runs in over the pavement toward us. {NOFIG}. {NOPEOPLE}. Wide view.", 'I')
P('E03a', "{HEAVBG}. In the middle of rolling clouds and flashing fire {GLORY}. {NOFIG}.")
P('E03b', "{EZEKIEL_O}, lies flat on the pavement on his face, his arms stretched out before him, his cloak spread round him, in a flood of white-golden light from the right. {ONE}. {NOHALO}. Medium-wide view, from the side.")
P('E04a', "Seen from high above: {GLORY}, moves in through the open east gate of {PRECINCT}, and pours over the paved courts toward the house. {NOFIG}. {NOPEOPLE}. Very wide view.")
P('E05a', "{TEMPLE_E}, filled with light: from its open porch and from every opening streams a white-golden brightness, so strong that the stones themselves seem to shine. {NOFIG}. {NOPEOPLE}. Wide view.")
P('E05b', "{EZEKIEL_O}, stands small in the wide, bright, paved court, half lifted from the ground by {WIND}, both hands raised before the brightness. {ONE}. {NOHALO}. Wide view.")
P('E06a', "Close view of {EZEKIEL_O}, on his knees, listening, his face lit from the front by strong, white-golden light; behind him, out of focus, stands {BRONZE}, motionless. {TWO}. {NOHALO}. {WALLBG}.")
P('E07a', "Looking up the ten broad steps of {TEMPLE_E}, into the high, open doorway, in which there is nothing but deep, living, golden light. {NOFIG}. {NOPEOPLE}. Medium-wide view, from below.")
P('E07b', "At dawn a wide, peaceful land of {VILLAGES}, and far off, high on a flat-topped green mountain, small, {PRECINCT}, shining with one steady, soft, white-golden brightness. Not a volcano, no snow, no peak. {NOPEOPLE}. Very wide view.", 'I')
# ===== F: Ezekiel 47, the river
P('F01a', "Close view: from under the smooth stone threshold of a great doorway clear water wells up and runs in a thin, bright sheet over the pavement. {NOPEOPLE}. {NOWRITE}.")
P('F01b', "{TEMPLE_E}, and from under the right end of its threshold a small, bright stream runs down the steps and across the wide, paved court toward us. {NOPEOPLE}. Wide view.")
P('F02a', "Outside at the foot of a high, white-golden wall a thin trickle of clear water comes out beside a great, closed, square gate; {EZEKIEL_O}, bends down and looks at it. {ONE}. {NOHALO}. Medium-wide view.")
P('F03a', "{BRONZE}, walks ahead through shallow, clear water, a long white line stretched from his hand, and {EZEKIEL_O}, follows him, the water only up to their ankles. {TWO}. {NOHALO}. Medium-wide view, from the side.")
P('F04a', "{EZEKIEL_O}, wades through {RIVER}, that reaches to his knees, holding up his robe with both hands. {ONE}. {NOHALO}. Medium view, from the side.")
P('F04b', "{EZEKIEL_O}, stands in {RIVER}, that reaches to his waist, his arms lifted out of the water for balance, astonished. {ONE}. {NOHALO}. Medium view.")
P('F05a', "A mighty, broad, deep river, clear and strong, fills the whole valley from side to side; {EZEKIEL_O}, stands tiny on its bank before it. {ONE}. {NOHALO}. Very wide view.")
P('F06a', "On the bank {BRONZE}, stands on the left and turns to {EZEKIEL_O}, on the right, whose robe is wet to the chest, and asks him, one open hand toward the river. {TWO}. {NOHALO}. Behind them only the wide, bright river. Medium view, from the side.")
P('F07a', "{RIVER}, seen along its course, and on both banks a great number of {RTREES}, one beside the other as far as the eye can see. {NOPEOPLE}. Wide view.")
P('F08a', "Seen from the air: a bright, clear river winds out of green hills down into a bare, brown desert valley and runs into a wide, still, salt-white lake, and where it enters the water turns fresh and blue. {NOPEOPLE}. Very wide view.")
P('F09a', "Under clear water: great swarms of silver and golden fish of many sizes in sunbeams over green water plants. {NOPEOPLE}. Close view.")
P('F09b', "On the banks of {RIVER}, in the middle of the desert everything swarms with life: herons, deer that drink, butterflies, tall fresh grass and flowers. {NOPEOPLE}. Wide view.")
P('F12a', "Close view: one branch bends under ripe fruit of the tree beside fresh, bright-green leaves and white blossom, all at the same time, the shining river out of focus behind it. {NOPEOPLE}.")
P('F12b', "Under the trees by the river a mother gives a ripe fruit to her child, and an old woman lays a big green leaf on the sore hand of an old man. Exactly four people. {NOHALO}. {NOBLOOD}. Medium view.", 'I')
P('F12c', "{RTREES}, and {RIVER}, in the golden light of evening, and far off, on a broad, flat-topped mountain, one long, low, plain, perfectly straight white-golden wall, from which the river comes. No castle, no towers, no houses. {NOPEOPLE}. Very wide view.")
# ===== G: Ezekiel 48:35
P('G35a', "Seen from the air: a wide, perfectly square city of white-golden stone with low, flat roofs and gardens, with three open, square gates in each of its straight walls, in a green land. {NOPEOPLE}. {NOWRITE}. No domes, no towers, no arches. Very wide view.")
P('G35b', "Seen from high in the air at nightfall: one perfectly square city lies whole in the picture in a dark, green land, its four straight outer walls and low, flat roofs clearly seen, filled to its walls with a soft, even, white-golden light that rises quietly into the deep blue sky. {NOFIG}. {NOPEOPLE}. {NOWRITE}. Very wide view.")

NOTES = [
 "Text: selected, whole verses of Ezekiel 38 to 48; every word verbatim BSB, one beat per verse: 38:1-3, 15-16, 18-20, 23; 39:7, 28-29; 40:1-3; 43:1-5 and the first two sentences of 43:7; 47:1, 3-9 and 12; 48:35. Left out for length: the rest of the battle (39:1-6, 9-20), nearly all the measurements and temple laws (40:5-42:19, 43:8-46:24), the borders and the shares of the tribes (47:13-48:34). Paintings unit.",
 "Speakers: EZ Ezekiel, who tells his book himself, G the LORD, MB the man like bronze (47:6-12). 43:7 'He said to me' is the LORD.",
 "Still ids: A = Ezekiel 38, B = 39, C = 40, D = 42, E = 43, F = 47, G = 48, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Who Gog is, and whether the temple, the river and the city are to be taken literally or as images, and for what time, is disputed. The pictures show what the text describes and decide nothing: Gog has no face and no nation, the temple is not Solomon's and not a known building.",
 "The LORD is only amber, fire and light in a rainbow, with no figure (blocks GLORY and NOFIG of s07e01a). The man like bronze (40:3) is a man in appearance, without wings or halo.",
 "The judgment on Gog is shown as earthquake, falling cliffs and left weapons; no dead and no wounds.",
 "New sheets: REF-EZEKIEL-FIFTY (derived from REF-EZEKIEL: thirty in the fifth year of exile, 1:1-2; fifty in the twenty-fifth, 40:1, if 'the thirtieth year' is his age, I), REF-MAN-LIKE-BRONZE, REF-TEMPLE-EZEKIEL. Ezekiel 38-39 carries no date; he is painted there as in the middle chapters.",
]
finish(ID, "The LORD Is There", "Ezekiel 38-48, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Ezekiel 38-40, 43, 47 and 48; the rest is left out.", "The imagery is artistic interpretation."], a['style'].replace('olive and deep blue', 'olive and cream'), takes=2)
# borrowed pictures (reuse.py): id, beat, unit, still, take, what it shows
R = [('Ra', 'bezk38_01', 's07e01a', 'A04b', 2, 'the heart of a storm cloud'), ('Rb', 'bezk40_01', 's07e01a', 'A02a', 1, 'the exiles on the road to Babylon'), ('Rc', 'bezk43_03', 's07e01a', 'A04a', 2, 'the storm of the first vision by the Kebar'),
     ('Rd', 'bezk43_05', ID, 'REF-TEMPLE-EZEKIEL', 1, 'the temple of the vision'), ('Re', 'bezk47_01', ID, 'REF-TEMPLE-EZEKIEL', 1, 'the temple of the vision'), ('Rf', 'bezk47_03', 's06e04c', 'A11b', 1, 'a shallow stream'),
     ('Rg', 'bezk47_04', 's06e04a', 'D19b', 1, 'a stream through dry land'), ('Rh', 'bezk47_05', 's06e02h', 'E24a', 1, 'a mighty river'), ('Ri', 'bezk47_06', 's06e02h', 'E24a', 1, 'a mighty river')]
p = f'episodes/{ID}/episode.json'; e = json.load(open(p)); e['reuse'] = [dict(id=i, beat=b_, unit=u, still=st_, take=t_, clip=None, tag='T', shows=w) for i, b_, u, st_, t_, w in R]; json.dump(e, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
M_ = {'A': 38, 'B': 39, 'C': 40, 'D': 42, 'E': 43, 'F': 47, 'G': 48}
from collections import Counter
c = Counter(f"bezk{M_[s['id'][0]]}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); c.update(r[1] for r in R); c['bezk47_07'] += 1; print('no picture of its own:', {b['id'] for b in author._beats} - set(c), 'picture without words:', set(c) - {b['id'] for b in author._beats})
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / max(1, c[b['id']]) <= 22: print('  words per picture', b['id'], w, c[b['id']])
print(sum(c.values()), 'pictures')
