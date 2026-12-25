#!/usr/bin/env python3
"""Builds episodes/s06e02h/episode.json (Amos and Hosea 1-2, selected; a paintings unit: no clips). Run from the repo root. Needs episodes/s06e02f/episode.json (JEROBOAM2)."""
import sys, re; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e02h'; k2 = L('s06e02f'); r = L('s06e01a')
C = {
 'AMOS': {"name": "Amos", "ref": "refs/REF-AMOS.jpg", "voice": "am_onyx -1",
  "desc": "Amos of Tekoa, a tough, weather-beaten herdsman of Judah of about fifty with deeply tanned, leathery brown skin, a broad, blunt face with a flat, once broken nose, bushy black eyebrows, narrow, piercing dark eyes and a deep crease between them, close-cropped iron-grey hair and a short, bristly, grey-and-black beard, wearing a knee-length tunic of coarse, undyed brown-grey wool, a sleeveless sheepskin coat with the wool inside, a rope belt and worn leather sandals"},
 'AMAZ_P': {"name": "Amaziah the priest of Bethel", "ref": "refs/REF-AMAZIAH-PRIEST.jpg", "voice": "bm_fable -1",
  "desc": "Amaziah the priest of Bethel, a tall, portly, smooth man of about fifty-five with pale olive skin, a long, fleshy face with a thin mouth, heavy eyelids and a double chin, a carefully trimmed, oiled, pointed grey beard, a plain, ochre-brown linen cloth wound in low, soft folds round his grey hair, wearing an ankle-length robe of fine, pale-cream linen with a wide, plain, dark-red cloth belt wound round his waist and a short cape of brown fur over both shoulders"},
 'HOSEA': {"name": "Hosea", "ref": "refs/REF-HOSEA.jpg", "voice": "am_michael -1",
  "desc": "Hosea the son of Beeri, a sturdy, gentle Israelite man of about thirty-five with light olive-brown skin, a round, open face with a snub nose, full cheeks, sad, kind grey-brown eyes and slanting brows, thick, curly, reddish-brown hair cropped above the ears and a short, curly, reddish-brown beard, wearing an ankle-length tunic of dull moss-green wool with a cream belt, a short brown mantle and leather sandals"},
 'GOMER': {"name": "Gomer", "ref": "refs/REF-GOMER.jpg", "voice": "af_bella",
  "desc": "Gomer the daughter of Diblaim, a mature adult Israelite woman of about thirty-two with warm brown skin, a long, handsome face with strong cheekbones, a firm jaw, a straight nose, fine lines round restless dark-brown eyes, and black hair pinned up under a loose saffron-yellow head shawl, wearing an ankle-length, long-sleeved, high-necked dress of wine-red wool with a woven yellow belt and thin bronze bangles"},
 'JEROBOAM2': k2['characters']['JEROBOAM2'],
}
B = {k: k2['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'EMPTY', 'FORMLESS', 'PALACE', 'PALBG', 'SAMARIA', 'JERU', 'SHEETBG', 'GRAVE', 'ISRAELP']}
B.update({k: r['blocks'][k] for k in ['CALF', 'HILLBG']})
B.update({
 "BETHELT": "the great royal sanctuary of Bethel: a wide, crowded, paved court on a hilltop with a big, square altar of cut grey stone, and behind it one plain, tall, flat-roofed building of smooth pale stone; no arches, no columns, no domes",
 "COURTBG": "Behind there is only one plain, high wall of pale stone, out of focus",
 "RICH": "rich Israelites of Samaria: well-fed, bearded men with oiled hair in long robes of purple, crimson and saffron wool, and grown women in long dresses of the same colours with gold necklaces, all fully dressed",
 "POOR": "poor Israelite farmers: thin, bearded men and tired women in patched, faded brown and grey wool",
 "FEASTR": "a rich dining room with plain walls of smooth cream-coloured stone, low couches of dark wood inlaid with small panels of ivory, thick cushions and low tables; no arches, no columns, no windows",
 "HHOUSE": "a simple, clean room in an Israelite farmhouse with rough, whitewashed fieldstone walls, a woven mat and a clay jar",
 "HOMEBG": "Behind there is only one rough, whitewashed fieldstone wall with nothing on it",
 "PLUMB": "a plumb line: a thin, straight cord with a small, cone-shaped lead weight at its lower end",
 "GOODLAND": "green hills with stone terraces, vineyards heavy with grapes, olive groves and fields of ripe wheat",
 "NOBLOOD": "No blood, no wounds, no dead bodies",
})
VO = {"G": "bm_george -2", "AM": C['AMOS']['voice'], "AP": C['AMAZ_P']['voice'], "ME": "am_liam -1"}
n = 0
def say(b, ch, v, out='N', q=None, open_=False, only=None):      # out = who speaks outside the double quotation marks, q = inside them (a list: one per quotation); open_ = the quotation was opened in an earlier verse; only = a verbatim part of the verse
    global n
    t = only or bsb.verse(b, ch, v); assert t in bsb.verse(b, ch, v); segs = []; inq = open_; i = 0
    for part in re.split('([“”])', t):
        if part == '“': inq = True
        elif part == '”': inq = False; i += 1
        elif part.strip(' —'):
            assert q or not inq, (b, ch, v); segs.append({"sp": (q if not isinstance(q, list) else q[min(i, len(q) - 1)]) if inq else out, "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"b{b.lower()}{ch}_{v:02d}", "ref": {"book": b, "ch": ch, "v": [v, v]}, "segs": segs})
A = 'AMO'; H = 'HOS'
say(A, 1, 1); say(A, 1, 2, 'N', 'AM')
say(A, 2, 6, 'AM', 'G'); say(A, 3, 8, 'AM'); say(A, 5, 11, 'AM', 'G', 1); say(A, 5, 14, 'AM', 'G', 1)
say(A, 5, 18, 'AM'); say(A, 5, 19, 'AM'); say(A, 5, 21, 'AM', 'G'); say(A, 5, 22, 'AM', 'G', 1); say(A, 5, 23, 'AM', 'G', 1); say(A, 5, 24, 'AM', 'G', 1)
say(A, 6, 4, 'AM'); say(A, 6, 6, 'AM'); say(A, 6, 7, 'AM')
say(A, 7, 7, 'AM'); say(A, 7, 8, 'AM', ['G', 'AM', 'G', 'G']); say(A, 7, 9, 'AM', 'G', 1)
say(A, 7, 10, 'N', 'AP'); say(A, 7, 11, 'N', 'AP', 1); say(A, 7, 12, 'N', 'AP'); say(A, 7, 13, 'N', 'AP', 1); say(A, 7, 14, 'N', 'AM'); say(A, 7, 15, 'N', 'AM', 1)
say(A, 8, 1, 'AM'); say(A, 8, 2, 'AM', ['G', 'AM', 'G']); say(A, 8, 4, 'AM'); say(A, 8, 5, 'AM', 'ME'); say(A, 8, 6, 'AM', 'ME', 1); say(A, 8, 11, 'AM', 'G', 1)
say(A, 9, 8, 'AM', 'G', 1); say(A, 9, 11, 'AM', 'G'); say(A, 9, 14, 'AM', 'G', 1); say(A, 9, 15, 'AM', 'G', 1)
say(H, 1, 1); say(H, 1, 2, 'N', 'G'); say(H, 1, 3); say(H, 1, 4, 'N', 'G'); say(H, 1, 6, 'N', 'G'); say(H, 1, 8); say(H, 1, 9, 'N', 'G'); say(H, 1, 10, 'N', 'G', 1)
say(H, 2, 8, 'N', 'G', 1); say(H, 2, 14, 'N', 'G'); say(H, 2, 16, 'N', 'G', 1); say(H, 2, 19, 'N', 'G', 1); say(H, 2, 20, 'N', 'G', 1); say(H, 2, 23, 'N', 'G', 1)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
for k, f in (('AMOS', 'REF-AMOS'), ('AMAZ_P', 'REF-AMAZIAH-PRIEST'), ('HOSEA', 'REF-HOSEA'), ('GOMER', 'REF-GOMER')):
    REF(f, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A-I: Amos
P('A01a', "{AMOS}, stands with a long plain staff among a flock of small, sturdy sheep on a bare, stony ridge at first light and looks out over the desert hills. {ONE}. {NOHALO}. Wide view.")
P('A01b', "Close view of {AMOS}, listening, his head turned as if he had heard something, his narrow eyes wide awake. {ONE}. Behind him only bare hills and a pale morning sky.")
P('A01c', "In {PALACE}, {JEROBOAM2}, sits at ease on his throne, both hands on the armrests, and looks down with satisfaction. {ONE}. Medium-wide view.")
P('A02a', "{EMPTY}. A huge, black storm cloud, lit from within by a dull, golden light, rolls over {JERU}. {FORMLESS}. Very wide view.")
P('A02b', "A high, green mountain ridge above the sea whose woods have turned brown and dry; in front of it a withered pasture where two shepherds sit with bowed heads beside thin sheep. {TWO}. {GRAVE}. Wide view.")
P('B06a', "{AMOS}, stands on a stone step in {BETHELT}, and calls out with one outstretched arm over a crowd of {RICH}, who turn their heads in surprise. Medium-wide view.")
P('B06b', "Close view: on a plain wooden table a thin, calloused hand of a poor man lies tied with a cord beside a small heap of rough broken lumps of silver; the ringed hand of a rich man in a purple sleeve pushes the silver away toward the right. {HANDS}. {NOWRITE}.")
P('B06c', "A thin farmer in patched brown wool, his hands tied, is led away by a rich man in a crimson robe; on the ground before a doorstep stands one single pair of plain leather sandals. {TWO}. {GRAVE}. Medium view, from the side.")
P('C08a', "A big, dark-maned lion stands on a rock against a stormy evening sky and roars, its jaws wide open. {NOPEOPLE}. Medium view, from below.")
P('C08b', "Close view of {AMOS}, crying out with a fierce, burning face, one fist against his chest. {ONE}. Behind him only a dark, stormy sky. {NOHALO}.")
P('E11a', "A collector in a crimson robe stands with folded arms while two {POOR}, both men, carry their last full sacks of grain out of a small fieldstone house to his donkey. {THREE}. {GRAVE}. Medium-wide view.")
P('E11b', "{EMPTY}. A new, big, two-storeyed house of smooth, squared, cream-coloured stone blocks with a flat roof stands empty and dark, its door open, in the middle of a lush vineyard, under heavy evening clouds. Wide view.")
P('E14a', "In a plain town gate four {ISRAELP}, two men and two women, stand together, and a well-dressed man in a saffron robe gives a big round loaf of bread and his own cloak to a poor, thin man. Soft morning light breaks over them. Medium-wide view.", 'I')
P('E14b', "Close view of {AMOS}, pleading now, his rough face soft and full of urgency, both open hands held out. {ONE}. {COURTBG}. {NOHALO}.")
P('E18a', "On the flat roof of a rich house five {RICH}, all men, lift silver cups toward a bright horizon, laughing with closed lips, while behind their backs an enormous, black wall of darkness rises over the hills. Exactly five men. Wide view.")
P('E19a', "A man in a brown tunic runs in terror from a lion that is close behind him, and before him on the path a huge brown bear has risen on its hind legs. {ONE}. {NOBLOOD}. Wide view, from the side.")
P('E19b', "Inside a dim house a breathless man in a brown tunic leans one hand flat against a rough stone wall, his eyes closed in relief; from a crack in the wall beside his hand comes the head of a thin, dark snake. {ONE}. {NOBLOOD}. Medium view.")
P('E21a', "In {BETHELT}, a solemn feast: many {RICH}, in long processions, white-robed priests and thick smoke from the altar, under a sky that is dull, grey and closed. Wide view, from above.")
P('E22a', "Close view: a fat, well-fed white calf with a garland of flowers round its neck stands before a high grey stone altar, held on a rope by a hand in a white linen sleeve. {NOBLOOD}. {NOWRITE}.")
P('E23a', "Seven musicians in fine robes, men with harps and lyres and women with hand drums, sing with thrown-back heads in {BETHELT}. {NOWRITE}. Medium-wide view.")
P('E24a', "{EMPTY}. A mighty, clear river rushes down out of high mountains through a dry, cracked, brown valley, and where it runs the banks turn green. Wide view, from above.")
P('F04a', "In {FEASTR}, six {RICH}, three men and three women, recline on their couches, plates of roast lamb before them, lazy and content. Exactly six people. Medium-wide view.")
P('F06a', "Close view: a rich man with an oiled, curled beard in a purple robe drinks red wine out of a wide, deep silver bowl that he holds with both hands; shining oil drips from his hair. {ONE}. Behind him only a plain wall of cream-coloured stone.")
P('F06b', "Seen from inside a bright dining room through an open doorway: outside in the dark street a ragged mother sits on the ground and holds two hungry children close; nobody looks at them. Exactly three people. {GRAVE}. Medium view.")
P('F07a', "A long line of {RICH}, their fine robes torn and dusty, tied one to another by ropes, walks with bowed heads out of a broken, square city gate with a flat wooden beam, foreign soldiers with pointed bronze helmets beside them. {NOBLOOD}. {GRAVE}. Wide view.")
P('F07b', "In {FEASTR}, now dark and deserted, the couches lie overturned, a silver bowl on the floor, dead ashes and dry leaves blown in. {NOPEOPLE}. {NOBLOOD}. Medium-wide view.", 'I')
P('G07a', "A tall, straight wall of smoothly fitted stone blocks, and before it, hanging perfectly straight and still from a bright, formless light above, {PLUMB}. {FORMLESS}. {NOPEOPLE}. Medium view.")
P('G08a', "Night. {AMOS}, on his knees on a stony hill, looks up, his face lit softly by a light outside the picture, and answers. {ONE}. {NOHALO}. Medium view.")
P('G08b', "Very close view: the lead weight of {PLUMB}, hangs quite still before a stone wall that leans and bulges and is full of cracks, so that cord and wall do not run together. {NOPEOPLE}. {NOWRITE}.", 'I')
P('G09a', "{EMPTY}. A ruined, deserted high place on a hilltop: a broken, square altar of grey stone, fallen walls, thistles and blowing dust under a dark sky. Wide view.")
P('G10a', "{AMAZ_P}, bends in the court of the sanctuary to a young messenger in a short grey tunic and whispers to him urgently, one hand on his arm, looking back over his shoulder. {TWO}. {COURTBG}. Medium view.")
P('G10b', "In {PALACE}, the young messenger in a short grey tunic kneels before {JEROBOAM2}, who listens with a darkening face, one fist closed. {TWO}. Medium-wide view, from the side.", 'I')
P('G11b', "Seen from behind and from high above: an endless column of small, bent people with bundles walks away along a road toward a far, foreign, flat horizon. {GRAVE}. {NOBLOOD}. Very wide view.")
P('G12a', "In the court of the sanctuary {AMAZ_P}, stands on the right on a higher step and points with a long, outstretched arm toward the gate on the far right; {AMOS}, stands below him on the left, unmoved, both arms hanging at his sides, and looks up at him. {TWO}. {COURTBG}. Medium-wide view, from the side.")
P('G13a', "Close view of {AMAZ_P}, cold and contemptuous, his chin raised, speaking down to someone. {ONE}. {COURTBG}.")
P('G14a', "Close view of {AMOS}, calm and unafraid, looking straight at someone on the right, speaking plainly. {ONE}. {COURTBG}. {NOHALO}.")
P('G14b', "{AMOS}, stands on a low branch of a big, spreading sycamore-fig tree and tends the small, round figs that grow in clusters on its thick branches, a few sheep below in the shade. {ONE}. {NOHALO}. Medium-wide view.")
P('G15a', "{AMOS}, seen from behind, walks away from his flock along a stony road toward the north, his staff in his hand, into a wide, bright morning; the sheep look after him. {ONE}. {NOHALO}. Wide view.")
P('H01a', "Close view: a round, woven basket full of ripe summer fruit, dark figs, pomegranates and grapes, stands alone on bare stone in strong light against deep darkness. {NOPEOPLE}. {NOWRITE}.")
P('H02a', "Close view of {AMOS}, looking down at something out of the picture; he has understood, and grief comes into his hard face. {ONE}. Only darkness behind him. {NOHALO}.")
P('H04a', "In a crowded street a fat merchant in a saffron robe and his two servants walk straight on, and an old, poor man with a stick has fallen in the dust at the side of the way before them. Exactly four people. {NOBLOOD}. Medium view.")
P('H05a', "At a closed, silent grain store on a holy day two merchants in saffron and crimson robes sit on full sacks, bored and impatient, and look up at a thin, new crescent moon in the evening sky. {TWO}. Medium-wide view.")
P('H05b', "Close view: a merchant's hand secretly presses a finger on one pan of a plain wooden balance that hangs from a cord, grain in the other pan. {HANDS}: exactly one hand. {NOWRITE}.")
P('H05c', "Close view of a smiling, shrewd merchant of about fifty with a black beard and a saffron robe, whispering behind his hand to another merchant with a grey beard and a crimson robe. {TWO}. {COURTBG}.")
P('H06a', "A merchant's servant sweeps pale chaff and dust from the floor into an open sack of wheat with a small brush of twigs, while a poor woman in patched grey wool waits at the door with an empty bag. {TWO}. Medium view.")
P('H11a', "{EMPTY}. A dry, cracked, endless plain under a white, silent, empty sky. Very wide view.")
P('H11b', "Across a dusty plain wander scattered, lost people, men and women of all ages, their hands behind their ears or shading their eyes, listening and searching, each alone. {GRAVE}. Wide view.")
P('I08a', "{EMPTY}. {SAMARIA}, small under an enormous, dark sky; one single wide, soft gleam of light comes through the clouds upon the hills beside it. Very wide view.")
P('I08b', "A small group of ten {ISRAELP}, comes unharmed out of the smoke and ruins of a burnt city, an old man leading a child by the hand. {NOBLOOD}. {GRAVE}. Medium-wide view.", 'I')
P('I11a', "A big, old shepherd's tent of brown goat-hair cloth, half fallen, torn and sagging on a bare hilltop before {JERU}, and four men raise its middle pole again with ropes. {FOUR}. Golden morning light. Wide view.")
P('I14a', "{ISRAELP}, rebuild a ruined village: men set stones on a wall, women carry baskets, children bring water, in bright morning light. {NOWRITE}. Wide view.")
P('I14b', "{ISRAELP}, sit under a vine-covered shelter at a cloth on the ground with grapes, figs, bread and clay cups, three generations together, at peace. {NOHALO}. Medium-wide view.")
P('I15a', "Close view: an old farmer's two brown hands press the earth firmly round the stem of a small, green olive sapling. {HANDS}: exactly two hands.")
P('I15b', "{EMPTY}. {GOODLAND}, in the evening sun, wide and still, with one very old, thick-rooted olive tree in the foreground. Very wide view.")
# ===== J-K: Hosea
P('J01a', "{HOSEA}, stands alone on a flat roof at dusk and looks over the lights and flat roofs of an Israelite town, troubled. {ONE}. {NOHALO}. Medium-wide view.")
P('J02a', "Close view of {HOSEA}, shaken and pale, his eyes wide, one hand over his mouth. {ONE}. {HOMEBG}.")
P('J02b', "{GOMER}, stands in the evening street of a town, bright bangles on her wrists, laughing with closed lips toward someone out of the picture, and far behind her on the street stands {HOSEA}, alone, and looks at her. {TWO}. Medium-wide view.", 'I')
P('J03a', "{HOSEA}, and {GOMER}, stand side by side before the door of a small fieldstone house on their wedding day, a wreath of small white field flowers over her saffron shawl; he looks at her with love, she looks aside. {TWO}. {NOHALO}. Medium view.")
P('J04a', "{HOSEA}, holds a newborn boy wrapped in cream cloth in both arms and looks down at him, tender and sorrowful. Exactly two, the man and the child. {HOMEBG}. {NOHALO}. Close view.")
P('J04b', "{EMPTY}. The broad, green valley of Jezreel under a deep red evening sky; in the foreground a big wooden war bow lies broken in two in the grass. {NOBLOOD}. Wide view.")
P('J06a', "In {HHOUSE}, {GOMER}, sits on the mat with a baby girl wrapped in red cloth on her lap and looks away toward the door; {HOSEA}, kneels beside them and touches the child's small hand. A small boy of about two with reddish-brown curls leans against his back. Exactly four, with the children. {NOHALO}. Medium view.")
P('J06b', "A small girl of about three in a red wool dress stands alone in an open doorway and holds out both arms toward someone who is not there. {ONE}. Fully dressed. Soft light. Medium view.", 'I')
P('J08a', "{GOMER}, sits by lamplight beside a low wooden cradle with a newborn child in it, and her eyes go past it to the dark window opening. Exactly two, the woman and the child. {HOMEBG}. {NOHALO}. Medium view.")
P('J09a', "{HOSEA}, stands at night in the middle of the room with the newborn child on his arm, a boy of about five and a girl of about three holding on to his tunic; his eyes are full of tears, and the woman's place on the mat is empty. Exactly four, with the children. {HOMEBG}. {NOHALO}. Medium view.")
P('J10a', "{EMPTY}. A boundless shore of golden sand in low sunlight, every ripple and grain shining, the calm sea far off. Wide, low view.")
P('J10c', "A great, joyful multitude of {ISRAELP}, from two sides streams together on a wide green hillside in morning light and embraces. {NOHALO}. Very wide view.")
P('K08a', "{GOMER}, sits at a low table heaped with grain, a big, round-bellied, two-handled jar of rough brown clay, a small, round jar of rough brown clay (no glass, no bottles) and small rough pieces of silver and gold, and looks past them, never asking from whom they come; in the open doorway behind her, seen from behind, a man in a moss-green tunic who has just set down a full basket goes away. {TWO}. Medium view.", 'I')
P('K08b', "Close view: a small, squat bronze idol with blank round eyes stands on a stone slab, silver chains and gold rings heaped before it, thin smoke of incense. {NOPEOPLE}. {NOWRITE}.")
P('K14a', "A wide, silent desert valley at dawn; {HOSEA}, and {GOMER}, walk side by side on a sandy path, small, seen from behind, a clear space between them, and she turns her face to him. {TWO}. {NOHALO}. Wide view.", 'I')
P('K16a', "Close view of {GOMER}, without bangles, her eyes full of tears, looking up at someone with dawning trust. {ONE}. {HILLBG}.", 'I')
P('K19a', "Close view: a woman's slender hand from a wine-red sleeve lies trustingly in the open, upturned palm of a man's hand from a moss-green sleeve, his other hand laid gently over it. Not a handshake. {HANDS}: exactly three hands. Warm morning light, a plain dark background", 'I')
P('K20a', "{EMPTY}. A wide sky after rain over {GOODLAND}, the first sun on wet leaves. {FORMLESS}. Very wide view.", 'I')
P('K23a', "A sower in a brown tunic walks over a dark, ploughed field and casts seed in a wide arc into the morning light. {ONE}. {NOHALO}. Medium-wide view.")
P('K23b', "{HOSEA}, kneels in the open door with his arms spread wide, and a boy of about eight, a girl of about six and a boy of about three with reddish-brown curls run into them, laughing. {FOUR}. {NOHALO}. Warm morning light. Medium view.", 'I')
P('K23c', "A great crowd of {ISRAELP}, young and old, stands on a green hillside at sunrise, their open faces lifted to a wide, golden, formless light in the sky. {FORMLESS}. {NOHALO}. Wide view, from behind and from the side.", 'I')

NOTES = [
 "Text: selected verses of Amos 1-3 and 5-9 and of Hosea 1-2; every word verbatim BSB, one beat per verse, each spoken whole. Amos: 1:1-2; 2:6; 3:8; 5:11, 14, 18-19, 21-24; 6:4, 6-7; 7:7-15; 8:1-2, 4-6, 11; 9:8, 11, 14-15. Hosea: 1:1-4, 6, 8-10; 2:8, 14, 16, 19-20, 23. Paintings unit.",
 "Left out for length: the oracles against the nations (Amos 1:3-2:5), most of Amos 3-4, the visions of locusts and fire (7:1-6), the sentence on Amaziah's house (7:16-17), 9:1-7 and 9:12-13; Hosea 1:5, 7, 11 and most of the accusation of chapter 2. 2 Chronicles 21-25 is not told here.",
 "Speakers: N narrator, AM Amos (he also speaks the words round the LORD's sayings in his own book, because he tells them in the first person, 7:7-8), G the LORD, AP Amaziah the priest, ME the merchants of 8:5-6 whom Amos quotes.",
 "Still ids: A = Amos 1, B = 2, C = 3, E = 5, F = 6, G = 7, H = 8, I = 9, J = Hosea 1, K = Hosea 2, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Amos 7:7 says that the Lord was standing by a wall with a plumb line in His hand: He is not painted as a figure; only the light, the wall and the hanging line are seen.",
 "Hosea 1:2-3 is spoken as written. Gomer is a grown woman, always fully dressed; her unfaithfulness is only a look aside, an empty place on the mat. Whether 'a prostitute' describes her past or her future is disputed and is not decided. The text does not say that the later children were not Hosea's, and the pictures do not say it either.",
 "Hosea 2 speaks of Israel as a wife. Tender pictures of Hosea and Gomer under 2:14-23 are I: they show the sign, not an event the text reports (chapter 3 tells how he brings her back).",
 "The looks of Amos, Hosea, Gomer and Amaziah are I. New sheets: REF-AMOS, REF-AMAZIAH-PRIEST, REF-HOSEA, REF-GOMER; Jeroboam II is the sheet of s06e02f.",
]
finish(ID, "Let Justice Roll", "Amos 1-9 and Hosea 1-2, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Amos and of Hosea 1-2.", "The imagery is artistic interpretation."], k2['style'], takes=2)
M_ = {'A': 'amo1', 'B': 'amo2', 'C': 'amo3', 'E': 'amo5', 'F': 'amo6', 'G': 'amo7', 'H': 'amo8', 'I': 'amo9', 'J': 'hos1', 'K': 'hos2'}
from collections import Counter
c = Counter(f"b{M_[s['id'][0]]}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(c) == {b['id'] for b in author._beats}, set(c) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / c[b['id']] <= 22: print('  words per picture', b['id'], w, c[b['id']])
print(sum(c.values()), 'pictures')
