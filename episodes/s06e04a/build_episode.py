#!/usr/bin/env python3
"""Builds episodes/s06e04a/episode.json (Isaiah 40-46, selected; a paintings unit: no clips). Run from the repo root. Needs REF-ISAIAH of s06e03c."""
import sys, re, json, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e04a'; h = L('s06e02h'); cast = json.load(open('episodes/s06e03c/cast.json')); cast = cast.get('characters', cast)
C = {
 'ISAIAH': cast['ISAIAH'],
 'CYRUS': {"name": "Cyrus king of Persia", "ref": "refs/REF-CYRUS.jpg", "voice": "bm_george 1",
  "desc": "Cyrus king of Persia, a lean, upright, commanding man of about fifty with light-brown skin, a long, noble face with an aquiline nose, a high forehead and calm grey-green eyes, wavy dark-brown hair to the nape and a full, neatly curled, dark-brown beard with a little grey, wearing a tall, plain, ribbed gold crown without points, an ankle-length, wide-sleeved robe of deep saffron and dark-green wool with a broad embroidered border, a wide leather belt and soft leather shoes"},
}
B = {k: h['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'EMPTY', 'FORMLESS', 'SHEETBG', 'GRAVE', 'HILLBG', 'JERU', 'NOBLOOD', 'ISRAELP']}
B.update({
 "EXILES": "Judean exiles in Babylon, thin, tired, bearded men and worn women with linen head scarves, in patched, faded ankle-length and knee-length clothes of brown, grey and dull blue wool",
 "BABYLON": "Babylon, an immense city of tan mud brick with straight, high, crenellated walls, one great square stepped tower and a broad brown river with date palms; no domes, no arches, no round columns",
 "RUINJ": "the ruins of Jerusalem: broken walls of pale limestone and roofless houses overgrown with thistles on a hill",
 "SKYONLY": "Only sky fills the whole picture from edge to edge: no earth, no ground, no hills, nobody looks on",
 "SERV": L('s06e04b')['blocks']['SERV'] + ', seen only from behind, his face never seen',      # one servant for Isaiah 42, 49-53 and 61 (decision of s06e04b)
 "IDOLMAN": "a stout woodworker of about forty-five with a round, bald head, a bushy brown beard and a leather apron over a knee-length tan tunic",
 "SHOPBG": "Behind there is only one plain wall of tan mud brick",
 "DESERT": "a wide, bare, stony desert of brown and ochre hills",
 "SKYONLYN": "Only the deep night sky fills the whole picture from edge to edge: no earth, no ground, no hills, nobody looks on",
})
VO = {"G": "bm_george -2", "IS": "bm_daniel -1", "VC": "am_michael", "MN": "am_liam -1", "JA": "bm_lewis"}
n = 0
def say(ch, v, q='G', open_=False, out='IS'):      # out = who speaks outside the double quotation marks (the prophet), q = inside them (a list: one per quotation)
    global n
    segs = []; inq = open_; i = 0
    for part in re.split('([“”])', bsb.verse('ISA', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; i += 1
        elif part.strip(' —?'):      # a lone question mark after the quotation is not a word
            segs.append({"sp": (q if not isinstance(q, list) else q[min(i, len(q) - 1)]) if inq else out, "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bisa{ch}_{v:02d}", "ref": {"book": 'ISA', "ch": ch, "v": [v, v]}, "segs": segs})
O = True
say(40, 1); say(40, 2); say(40, 3, 'VC'); say(40, 4, 'VC', O); say(40, 5, 'VC', O); say(40, 6, ['VC', 'IS', 'VC']); say(40, 7, 'VC', O); say(40, 8, 'VC', O)
say(40, 11); say(40, 12); say(40, 22); say(40, 25); say(40, 26); say(40, 27, 'JA'); say(40, 28); say(40, 29); say(40, 30); say(40, 31)
say(41, 8); say(41, 10, 'G', O); say(41, 13, 'G', O); say(41, 17, 'G', O); say(41, 18, 'G', O)
say(42, 1); say(42, 2, 'G', O); say(42, 3, 'G', O); say(42, 4, 'G', O)
say(43, 1); say(43, 2, 'G', O); say(43, 5, 'G', O); say(43, 18); say(43, 19, 'G', O); say(43, 25, 'G', O)
say(44, 15); say(44, 16, 'MN'); say(44, 17, 'MN'); say(44, 21, out='G'); say(44, 22, out='G'); say(44, 24); say(44, 28, 'G', O)
say(45, 1); say(45, 4, 'G', O); say(45, 22, 'G', O)
say(46, 3); say(46, 4, 'G', O); say(46, 9, 'G', O); say(46, 10, 'G', O)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-CYRUS', "Character reference sheet of {CYRUS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: Isaiah 40
P('A01a', "{ISAIAH}, stands on a flat roof at first light, one hand laid on the parapet, his old face lifted, moved by what he hears. {ONE}. {NOHALO}. Behind him only a wide, pale morning sky. Medium view.")
P('A02a', "In a poor mud-brick lane far from home a group of {EXILES}, sit with bowed heads against a wall; one old woman among them lifts her face as if she had heard a kind voice. {GRAVE}. {SHOPBG}. Medium-wide view.")
P('A02b', "Close view: an iron shackle lies open and empty on the dusty ground beside two worn, bare, dusty feet that step away from it. {NOBLOOD}. {NOWRITE}.", 'I')
P('A03a', "{DESERT}, and through it one straight, broad, smooth, pale road that runs from the foreground to the bright horizon. {NOPEOPLE}. {FORMLESS}. Very wide view.")
P('A03b', "Close view of a man with a sun-darkened face and a wind-blown brown head cloth, calling with all his strength across an empty desert, one hand raised beside his mouth. {ONE}. {NOHALO}. Behind him only bare, far hills.", 'I')
P('A04a', "{EMPTY}. A deep, dark valley and a steep, jagged mountain side by side, and between them a wide, level green plain that opens toward the light. Dramatic clouds. Very wide view, from the air.")
P('A05a', "A huge crowd of people of many nations and skin colours, in simple robes of many earth colours, seen from behind, stands on a wide plain before an overwhelming golden brightness that fills the whole horizon. {FORMLESS}. {NOHALO}. Very wide view.")
P('A06a', "Close view of {ISAIAH}, turning his head, both hands half lifted, asking a question. {ONE}. {NOHALO}. Behind him only a wide, pale morning sky.")
P('A06b', "{EMPTY}. A hillside covered with fresh green grass and thousands of red and white wild flowers in full bloom in clear spring light. Low, close view.")
P('A07a', "{EMPTY}. The same kind of hillside under a hot, white sky: the grass dry and yellow, the wild flowers brown and drooping, petals blowing away in a scorching wind. Low, close view.")
P('A08a', "Close view: one single withered flower head lies on a flat grey rock that stands firm in a last, warm light, dry grass blowing past it. {NOPEOPLE}. {NOWRITE}.", 'I')
P('A11a', "Close view: a shepherd, seen from the shoulders down, carries a small white lamb in the crook of his arms, held close against his brown wool cloak. His face is outside the picture. {ONE}.")
P('A11b', "A shepherd, seen from behind, walks slowly ahead of a small flock over a green hill, and three ewes with new lambs follow close to him. {ONE}. {NOHALO}. Soft evening light. Wide view.")
P('A12a', "{EMPTY}. A boundless, dark ocean under a huge sky, calm and deep, its far edge curved. Very wide view, from high above.")
P('A12b', "{SKYONLYN}. The whole width of the starry sky with the pale band of countless stars.")
P('A12c', "{EMPTY}. Range behind range of immense, snow-covered mountains in blue morning haze, seen from the air. Very wide view.")
P('A22a', "Seen from an enormous height: the wide, curved earth with seas and brown lands under thin clouds, and over it the sky spread out like a vast, softly folded, pale-blue curtain of light. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('A22b', "Seen from very high above: a wide, golden plain on which countless people are as tiny as grasshoppers in the grass, hardly more than dots with long shadows. Very wide view.")
P('A25a', "{SKYONLY}. An immense, towering bank of clouds with one wide, blinding, golden gap in the middle. {FORMLESS}.")
P('A26a', "Night. A father and his little son, seen from behind, small, sit on a dark hill and look up into an overwhelming sky full of thousands of stars; the father points upward. {TWO}. {NOHALO}. Wide view.", 'I')
P('A26b', "{SKYONLYN}. Close view of countless stars, large and small, white, bluish and golden, each one clear and separate.")
P('A27a', "An exile, a thin, bearded man of about forty in patched brown wool, sits alone at a wide brown river among reeds, his face buried in his hands. {ONE}. {NOHALO}. Grey evening light. Medium-wide view.")
P('A28a', "Close view of {ISAIAH}, speaking with shining, certain joy, one open hand held out before him. {ONE}. {NOHALO}. The eyes are quite natural, without glow. Behind him only a wide, bright sky.")
P('A28b', "{EMPTY}. Sunrise over the farthest edge of the earth: sea, islands and mountains in the first golden light. Very wide view, from the air.")
P('A29a', "Close view: a strong hand takes hold of the thin, trembling hand of a man who has sunk down in the dust and helps him up. {HANDS}: exactly two hands.", 'I')
P('A30a', "Three strong young men in short tunics have stopped on a long, steep, stony path in the midday heat, one on his knees, one bent over with his hands on his thighs, one leaning on a rock. {THREE}. {GRAVE}. Medium-wide view.")
P('A31a', "One great, golden-brown eagle with widely spread wings soars high over deep mountain valleys in the morning sun. {NOPEOPLE}. Wide view.")
P('A31b', "An old man, a woman with a child on her arm and a young man walk side by side with light, firm steps along a high mountain path toward the sunrise, seen from the side. Exactly four people, with the child. {NOHALO}. Wide view.")
# ===== B: Isaiah 41
P('B08a', "Night. An old, white-bearded man in a cream robe and a russet-red mantle, seen from behind, stands on a hill beside his tent under a sky full of stars. {ONE}. {NOHALO}. Wide view.")
P('B10a', "In a dark lane a frightened family of {EXILES}, father, mother and two children, stands close together, and a wide, warm, formless light falls on them from above. {FOUR}. {FORMLESS}. Medium view.")
P('B10b', "Close view of an exile mother of about thirty-five in a dull-blue head scarf, the fear leaving her face as she looks up. {ONE}. {NOHALO}. {SHOPBG}.", 'I')
P('B13a', "A small child of about three walks unsteadily along a narrow path beside a deep drop, its right hand held firmly by the big hand of its father, of whom only the arm in a brown sleeve is seen. Medium view, from the side.", 'I')
P('B17a', "{EXILES}, five of them, men and women, kneel round a dry, stone-ringed water hole in a burning desert; one turns an empty clay jug upside down. Exactly five people. {GRAVE}. Medium-wide view.")
P('B18a', "{EMPTY}. In the middle of {DESERT}, clear water breaks out of a rocky height in many springs and falls in bright streams into the valley. Wide view.")
P('B18b', "{EMPTY}. A wide, still pool of blue water in the desert, with fresh reeds, young cedars, olive trees and myrtles round it, where the ground was bare. Wide view.")
# ===== C: Isaiah 42, the Servant
P('C01a', "{SERV}, stands alone on a hilltop at daybreak, and a wide, quiet, formless light rests on him. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('C02a', "In a crowded, noisy street full of shouting merchants {SERV}, walks quietly through the middle, unnoticed. {NOWRITE}. Medium-wide view.")
P('C03a', "Close view: two careful hands hold upright one single bent, bruised reed at the edge of the water. {HANDS}: exactly two hands.")
P('C03b', "Close view in deep darkness: a small, flat, open clay lamp whose wick only glows, with a thin thread of smoke, and two hands cupped round it to shelter it from the wind. {HANDS}: exactly two hands.")
P('C04a', "People of a far coast, fishermen, women and children in simple clothes of many colours, stand on the shore of an island at sunrise and look out expectantly over the sea. {NOHALO}. Wide view, from behind and from the side.")
# ===== D: Isaiah 43
P('D01a', "Close view of an old, blind exile with a white beard who lifts his head, astonished and happy, as if someone had called him by his name. {ONE}. {NOHALO}. {SHOPBG}.", 'I')
P('D01b', "{EXILES}, a whole crowd of them, turn their faces upward in one lane at the same moment, tears and hope on them. {NOHALO}. {SHOPBG}. Medium-wide view.")
P('D02a', "A father with a child on his shoulders and a mother beside him wade through a wide, strong, brown river, the water up to their waists, and walk on unharmed. Exactly three people. Medium-wide view.")
P('D02b', "A man and a woman, wrapped in their cloaks, walk upright and unharmed along a path between two high walls of fire. {TWO}. {NOBLOOD}. Medium-wide view.")
P('D05a', "From the left and from the right two long lines of travellers with donkeys and bundles come over wide hills in golden light and draw near to each other. Very wide view, from above.")
P('D18a', "Seen from behind: a man of about forty in brown wool stands with his back to {RUINJ}, in the shadow, and looks the other way, toward a bright morning. {ONE}. {NOHALO}. Medium-wide view.", 'I')
P('D19a', "Close view: one small, green shoot with two tender leaves breaks through dry, cracked desert ground, a drop of dew on it. {NOPEOPLE}.")
P('D19b', "{EMPTY}. A winding road and a clear stream run side by side through {DESERT}, with a green band along both. Very wide view.")
P('D25a', "Close view: clear water washes a mark of dark mud off a flat, pale stone; half of the stone is already quite clean and bright. {NOPEOPLE}. {NOWRITE}.", 'I')
# ===== E: Isaiah 44
P('E15a', "{IDOLMAN}, splits a thick cedar log with an axe before his house; one half already lies cut up as firewood. {ONE}. {SHOPBG}. Medium view.")
P('E15b', "Two halves of the same reddish log on a workshop floor: on the left a stack of firewood, on the right a half-carved, squat wooden figure with a blank, round face. {NOPEOPLE}. {NOWRITE}. {SHOPBG}.")
P('E16a', "{IDOLMAN}, sits content before a crackling wood fire, holds a flat loaf of bread in one hand and stretches the other toward the warmth, meat roasting over the flames. {ONE}. {SHOPBG}. Warm firelight. Medium view.")
P('E17a', "{IDOLMAN}, lies on his knees, his forehead on the floor, before a small, squat wooden idol with a blank, round face that stands on a shelf; wood shavings and a chisel lie all round. {ONE}. {SHOPBG}. Medium view, from the side.")
P('E17b', "Very close view of the crude wooden face of the idol: warm yellow-brown wood with clear grain, two round, blind eyes, no mouth, a crack down the cheek. {NOPEOPLE}. {NOWRITE}.")
P('E21a', "Close view: big, clay-covered hands of a potter hold a small, finished, simple clay vessel with great care. {HANDS}: exactly two hands.", 'I')
P('E22a', "{SKYONLY}. Dark, heavy clouds tear apart and dissolve, and behind them a clear, bright blue opens.")
P('E22b', "A ragged, weary man of about thirty-five has turned round on a dusty road, one hand on his heart, and looks back toward the light behind him. {ONE}. {NOHALO}. Wide view.", 'I')
P('E24a', "{EMPTY}. In the first light a wide land with mountains, forests and rivers lies spread out below an immense, clear sky that reaches from edge to edge. Very wide view, from the air.")
P('E28a', "On the hill of {RUINJ}, workmen lay a huge, squared, pale foundation stone in its place with ropes and wooden levers, and old men look on with lifted hands. {NOWRITE}. Wide view.")
# ===== F: Isaiah 45, Cyrus
P('F01a', "{CYRUS}, sits upright on a dark horse on a hill and looks toward {BABYLON}, far below on the plain, his army only a dark mass behind him. {NOHALO}. Wide view.")
P('F01b', "Two enormous city gate leaves, each covered with smooth, plain sheets of dull bronze with only narrow horizontal bands, no panels and no crossed bars, stand wide open at night, nobody guarding them, moonlight falling through onto the empty street. {NOPEOPLE}. {NOWRITE}. Medium-wide view.")
P('F01c', "Close view of {CYRUS}, thoughtful, as if he sensed something he does not know. {ONE}. {NOHALO}. Behind him only a dusky sky.", 'I')
P('F04a', "On a dusty road before {BABYLON}, {CYRUS}, stands and holds out one open hand toward the west, and a group of {EXILES}, looks at him in disbelief. {NOHALO}. Medium-wide view.", 'I')
P('F22a', "People of many nations, dark-skinned and light-skinned men and women in the simple robes of many lands, kneel and stand side by side on a wide plain, their faces turned to a wide, golden light on the left. {FORMLESS}. {NOHALO}. Wide view.")
# ===== G: Isaiah 46
P('G03a', "A mother of about thirty with sun-browned skin in an ochre-brown dress and a striped brown head scarf holds her newborn child, wrapped in cream cloth, close to her cheek. Exactly two, the mother and the child. {NOHALO}. {SHOPBG}. Close view.")
P('G04a', "A strong young man of about thirty carries his very old, white-haired father on his back along a hill path; the old man rests his cheek trustingly on his son's shoulder. {TWO}. {NOHALO}. Golden evening light. Medium view.", 'I')
P('G04b', "Close view of a very old woman with snow-white hair and a deeply wrinkled face, her eyes closed, quite at peace in warm light. {ONE}. {NOHALO}. {SHOPBG}.", 'I')
P('G09a', "{ISAIAH}, stands on the flat roof in full morning light, his arms spread, small before an immense, bright sky. {ONE}. {NOHALO}. Wide view.")
P('G10a', "{EMPTY}. A wide river seen from the air, shining from its small spring in the mountains in the foreground to the bright sea at the far horizon. Very wide view.", 'I')
P('G10b', "A great, long line of {EXILES}, with donkeys and children, small, walks home over the hills toward {JERU}, in the light of the rising sun. {NOHALO}. Very wide view.", 'I')

NOTES = [
 "Text: selected, whole verses of Isaiah 40 to 46; every word verbatim BSB, one beat per verse: 40:1-8, 11-12, 22, 25-31; 41:8, 10, 13, 17-18; 42:1-4; 43:1-2, 5, 18-19, 25; 44:15-17, 21-22, 24, 28; 45:1, 4, 22; 46:3-4, 9-10. The rest is left out for length. Paintings unit.",
 "Speakers: IS the prophet (all words outside quotation marks), G the LORD, VC the voice that calls (40:3-8), JA Jacob's complaint (40:27), MN the maker of idols (44:16-17). 44:21-22 stand without quotation marks in the BSB, but the LORD speaks there in the first person: voice G.",
 "Still ids: A = chapter 40, B = 41, C = 42, D = 43, E = 44, F = 45, G = 46, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "When these chapters were written is debated. The film shows Isaiah hearing them and the exiles in Babylon whom they comfort, and does not decide the question.",
 "The Servant of 42:1-4 is seen only from behind or as two hands: Israel is called servant in 41:8, and Matthew 12:18-21 reads this passage of Jesus; the pictures do not decide, they show what the verses say.",
 "God is never pictured: light, sky, and the works named. 40:11 the shepherd's face is outside the picture; 40:12 the measured things are shown, not a hand.",
 "Cyrus (44:28-45:4) is named by the text; his looks are I (tall ribbed crown, curled beard). REF-CYRUS is also for Ezra 1. Babylon's open gates (45:1) are shown empty.",
]
finish(ID, "Comfort My People", "Isaiah 40-46, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Isaiah 40 to 46.", "The imagery is artistic interpretation."], L('s06e02f')['style'].replace("about two thousand nine hundred years ago", "in the time of the prophets"), takes=2)
M_ = dict(zip('ABCDEFG', range(40, 47)))
from collections import Counter
c = Counter(f"bisa{M_[s['id'][0]]}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(c) == {b['id'] for b in author._beats}, set(c) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / c[b['id']] <= 22: print('  words per picture', b['id'], w, c[b['id']])
print(sum(c.values()), 'pictures')
