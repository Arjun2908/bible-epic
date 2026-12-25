#!/usr/bin/env python3
"""Builds episodes/s03e05f/episode.json (Numbers 27-31, selected verses). Run from the repo root. Paintings unit: no clips. Shared people and blocks are read word for word from s03e05a, s03e05c, s03e05d and s03e04a."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e05f'; d = L('s03e05d'); w = L('s03e05c'); a5 = L('s03e05a')
C = {k: d['characters'][k] for k in ['MOSES', 'TABT', 'BRA', 'AARON_P', 'ELEAZAR_H']}; C['LAMP'] = a5['characters']['LAMP']
G = json.load(open('episodes/s03e05g/cast.json')); C['MOSES_120'] = G['MOSES_120']; C['JOSHUA_70'] = G['JOSHUA_70']      # the fortieth year: the older Moses and Joshua of s03e05g
C['MAHLAH'] = {"name": "Mahlah", "ref": "refs/REF-MAHLAH.jpg", "voice": "bf_isabella -1",
  "desc": "Mahlah, the eldest daughter of Zelophehad, a mature adult Israelite woman of about thirty-five, tall and upright, with warm olive-brown skin, a long, resolute face with strong cheekbones, a firm jaw, a straight nose, fine lines round clear dark brown eyes and strong dark brows, black hair pinned up under a plain cream linen head scarf, wearing an ankle-length long-sleeved dress of madder-red wool with a woven black belt and simple leather sandals"}
B = {k: d['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'HEBREWS', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'SHEETBG', 'TENTM', 'LEV', 'LEADERS', 'MEN', 'CAMP', 'CAMPBG', 'GLORY', 'COURTBG', 'GRAVE', 'TENTBG']}
B.update({k: a5['blocks'][k] for k in ['HOLY', 'VEIL', 'SPEARS']})
B.update({
 "SIST": "her four sisters, all mature adult Israelite women of about thirty with warm olive-brown skin and dark hair pinned up under plain linen head scarves, in ankle-length long-sleeved wool dresses: one in grey-blue, one in ochre-yellow, one in moss-green and one in cream",
 "FIVE": "Exactly five women in the picture",
 "MOAB": "the plains of Moab: a wide, flat, warm-coloured valley plain with scattered acacia trees, a long, steep wall of brown mountains behind it",
 "ABARIM": "the bare, wind-swept, stony top of a high brown mountain",
 "LAND": "the land of Canaan seen from far above in clear evening light: a deep valley with a green river, beyond it range after range of blue and golden hills, no buildings",
 "LAMB": "a healthy, pure white, one-year-old male lamb without any blemish",
 "CTENT": "the plain inside of a family tent of cream wool cloth with woven mats on the ground",
 "FATHER": "an Israelite father of about fifty-five with warm olive-brown skin, a broad, kind face and a full grey beard, in an ankle-length brown wool robe",
 "DAUGHTER": "his grown daughter, a woman of about twenty-five with warm olive-brown skin and dark hair pinned up under a cream linen head scarf, in an ankle-length long-sleeved dress of dull-blue wool",
 "ARMY": "Israelite soldiers, men between twenty and forty with warm olive-brown skin, curly dark hair and dark beards, bareheaded, in knee-length wool tunics of cream, brown and grey, with simple bronze-headed spears and round hide shields; no helmets, no metal armour",
 "OFF": "officers of the army, broad, weather-beaten Israelite men between thirty-five and fifty with warm olive-brown skin and dark beards, bareheaded, in dusty knee-length tunics of brown, grey and dull-red wool with wide leather belts",
 "GOLDW": "heavy, old, hand-worked gold jewellery: thick plain armlets, bracelets, rings, earrings and necklaces of beads",
 "EVE": "Low, warm evening light",
 "NOON": "Clear daylight, pale blue sky",
})
e_ = L('s03e05e') if os.path.exists('episodes/s03e05e/episode.json') else {"characters": {}}
PH = next((k for k in e_['characters'] if k.startswith('PHINEHAS')), None)      # Phinehas is designed by s03e05e (Numbers 25)
if PH: C['PHINEHAS'] = e_['characters'][PH]
else: B['PHINEHAS'] = "Phinehas son of Eleazar the priest, a strong, stern Israelite man of about twenty-five with warm olive-brown skin, short black hair and a short black beard, in an ankle-length white linen tunic with a woven sash of blue, purple and scarlet and a plain white linen cap"
VO = {"MA": C['MAHLAH']['voice'], "MO": "bm_daniel -1", "G": "bm_george -2", "EA": "am_michael -2", "OF": "am_onyx"}
n = 0
def say(ch, v, who=None, open_=False):      # words inside the double quotation marks go to who; open_ = the quotation was opened in an earlier (perhaps left out) verse
    global n
    segs = []; inq = open_
    for part in re.split('([“”])', bsb.verse('NUM', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip():
            assert who or not inq, (ch, v); segs.append({"sp": who if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bnum{ch}_{v:02d}", "ref": {"book": 'NUM', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(27, 1), (27, 2), (27, 3, 'MA'), (27, 4, 'MA', 1), (27, 5), (27, 6), (27, 7, 'G'), (27, 8, 'G', 1), (27, 12, 'G'), (27, 13, 'G', 1), (27, 14, 'G', 1), (27, 15), (27, 16, 'MO'), (27, 17, 'MO', 1), (27, 18, 'G'), (27, 19, 'G', 1), (27, 20, 'G', 1), (27, 21, 'G', 1), (27, 22), (27, 23),
          (28, 1), (28, 2, 'G'), (28, 3, 'G', 1), (28, 4, 'G', 1), (28, 9, 'G', 1), (28, 11, 'G', 1), (28, 16, 'G', 1), (28, 17, 'G', 1), (28, 26, 'G', 1), (29, 1, 'G'), (29, 7, 'G', 1), (29, 12, 'G', 1), (29, 39, 'G', 1), (29, 40),
          (30, 1, 'MO'), (30, 2, 'MO', 1), (30, 3, 'MO', 1), (30, 4, 'MO', 1), (30, 5, 'MO', 1), (30, 16),
          (31, 1), (31, 2, 'G'), (31, 3, 'MO'), (31, 5), (31, 6), (31, 7), (31, 8), (31, 9), (31, 10), (31, 12), (31, 13), (31, 14), (31, 15, 'MO'), (31, 16, 'MO'), (31, 17, 'MO', 1), (31, 18, 'MO', 1), (31, 19, 'MO', 1),
          (31, 21, 'EA'), (31, 22, 'EA', 1), (31, 23, 'EA', 1), (31, 25), (31, 26, 'G'), (31, 27, 'G', 1), (31, 32), (31, 33), (31, 34), (31, 35), (31, 48), (31, 49, 'OF'), (31, 50, 'OF', 1), (31, 51), (31, 52), (31, 54)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-MAHLAH', "Character reference sheet of {MAHLAH}: full-body front view and a head-and-shoulders portrait side by side, the same one woman twice. {SHEETBG}.")

# ===== A: Numbers 27, the daughters of Zelophehad
P('A01a', "{NOON}. {MAHLAH}, walks in front, and close behind her come {SIST}. {FIVE}, no men, no children. They walk side by side toward us along a lane between low cream and brown cloth tents, upright and determined, their hands empty. {GRAVE}. Wide view.")
P('A01b', "Close view of the faces of five sisters standing side by side in one row: {MAHLAH}, in the middle, and {SIST}, two on each side of her. {FIVE}, no one else. They look ahead, calm and brave. {GRAVE}. {CAMPBG}.")
P('A01c', "Seen from behind: five women in ankle-length wool dresses, one madder-red, one grey-blue, one ochre-yellow, one moss-green and one cream, all with linen head scarves, walk away from us toward {TENTM}, which stands large ahead of them. {FIVE}, all with their backs to us, no one else. Wide view.")
P('A02a', "{NOON}. In front of {TENTM}, stand on the right two men side by side: {MOSES_120}, and {ELEAZAR_H}. Facing them on the left stand five women in a close row, in dresses of madder-red, grey-blue, ochre-yellow, moss-green and cream, with linen head scarves. Behind the men, in a half circle, stand some {LEADERS}. {GRAVE}. Wide view, from the side.")
P('A02b', "{HEBREWS}, a dense, silent crowd, stand and look toward the left, some on their toes, all hands empty and hanging down. {GRAVE}. {CAMPBG}. Medium-wide view.", 'I')
P('A03a', "Medium view of {MAHLAH}, who has taken one step forward and speaks with calm courage to someone on the right, one open hand laid on her chest. {ONE}. {TENTBG}.")
P('A03b', "Painted as a memory in dull, dusty light: one plain, long heap of stones, a grave, lies alone in a wide, stony desert under a grey sky. {NOPEOPLE}. No cross, no headstone. Wide view.")
P('A03c', "Close view of an empty place in a family tent: a man's folded brown wool mantle, his wooden staff and his leather sandals lie together on a woven mat, unused, in soft side light. {NOPEOPLE}. {NOWRITE}.", 'I')
P('A04a', "{MAHLAH}, stands on the left and opens both empty hands before {MOSES_120}, who stands on the right and listens with bent head, thoughtful. {TWO}. {TENTBG}. Medium view, from the side.")
P('A04b', "Close view of {MAHLAH}, looking straight at someone on the right, earnest and unafraid, her lips just parted. {ONE}. {TENTBG}.")
P('A05a', "{MOSES_120}, seen from behind, walks alone toward the woven curtain at the front of {TENTM}. {ONE}. Long morning shadows. Wide view.")
P('A06a', "Inside a long, dim, closed golden room with smooth, solid walls of tall gold-covered boards and a low, dark ceiling of brown cloth. {MOSES_120}, seen from behind, stands with bowed head before one tall, closed curtain woven in broad, plain, dark bands of blue, purple and scarlet, without any figures on it; a soft golden light falls on him from above the curtain. {ONE}. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('A07a', "{NOON}. {MOSES_120}, stands before {TENTM}, on the right and stretches out one open hand toward five women on the left, in dresses of madder-red, grey-blue, ochre-yellow, moss-green and cream, who lift their heads in relief. No one else in the picture. Medium-wide view, from the side.")
P('A07b', "Painted as something spoken of that has not yet happened, in soft, pale golden light: a green valley of the promised land with terraced fields, olive trees and vines, and five women in dresses of madder-red, grey-blue, ochre-yellow, moss-green and cream stand small at the edge of a field and look over it. {FIVE}, no one else. Wide view.", 'I')
P('A08a', "Close view: the old, wrinkled hand of a father lays a small clod of dark earth with green blades of wheat into the open hand of his grown daughter. {HANDS}: exactly two hands, his from a brown wool sleeve, hers from a dull-blue wool sleeve.", 'I')
P('A08b', "{DAUGHTER}, stands alone at evening in a field of ripe barley and lets her hand glide over the ears. {ONE}. No buildings. Medium view.", 'I')

# the mountain, and Joshua
P('A12a', "{MOAB}, and above it rises one high, bare, brown mountain with a long ridge in the evening light. {NOPEOPLE}. Very wide view.")
P('A12b', "{MOSES_120}, stands alone on {ABARIM}, seen from behind, and looks out over {LAND}. {ONE}. {NOHALO}. Very wide view.", 'I')
P('A13a', "Close view of {MOSES_120}, looking far into the distance, his face full of longing and calm, the wind in his grey beard. {ONE}. Behind him only a wide evening sky. {NOHALO}.")
P('A13b', "Painted as a memory in cool light: {AARON_P}, sits on a stone on the bare top of a mountain and looks quietly before him. {ONE}. {NOHALO}. Only rock and sky. Medium-wide view.", 'I')
P('A14a', "Painted as a memory in hard white light: {MOSES}, stands before one single, huge, bare, grey-brown rock, a plain wooden staff in his lifted right hand, his face angry; a strong stream of clear water gushes from a cleft in the rock. {ONE}. Medium-wide view.")
P('A14b', "Clear, shallow water runs between bare, sun-baked stones over cracked, yellow-grey desert ground. {NOPEOPLE}. No plants. Close view from low down.")
P('A15a', "{MOSES_120}, kneels on the ground, both open hands lifted before him, his face turned up to a soft light from the upper left. {ONE}. {FORMLESS}. {NOHALO}. {CAMPBG}. Medium view.")
P('A16a', "{CAMP}, seen from high above in the last evening light, with a great many tiny people between the tents and thin smoke from cooking fires; the long brown tent of the sanctuary in its white court stands in the middle. Very wide view.")
P('A17a', "A flock of white and brown sheep stands scattered, lost and uneasy on a bare, stony hillside under a dark, stormy sky. {NOPEOPLE}. No shepherd, no dog. Wide view.")
P('A17b', "Seen from behind: a shepherd in a brown wool cloak with a plain straight staff walks ahead at dawn through a green valley, and a long flock of sheep follows close behind him. {ONE}. {NOHALO}. Wide view.", 'I')
P('A18a', "Close view of {JOSHUA_70}, who listens, humble and attentive, his head slightly bent, his eyes awake. {ONE}. {CAMPBG}.")
P('A18b', "Close view: two old, sinewy hands from long tan wool sleeves are held out, open and with the palms turned down, side by side. {HANDS}: exactly two hands. Behind them only soft golden evening haze. {FORMLESS}.")
P('A19a', "Medium view of {ELEAZAR_H}, who stands upright and solemn at the entrance of {TENTM}, his hands folded before him. {ONE}. {NOHALO}.")
P('A20a', "Seen from behind and from a little above: a great assembly of {HEBREWS}, stands on a wide plain, all with their backs to us, facing {TENTM}, far ahead of them. Wide view.")
P('A21a', "Close view of the square breastpiece on the chest of the high priest: twelve different gemstones set in gold in four rows of three, on cloth woven of gold, blue, purple and scarlet; one hand of the priest lies flat beside it. No face is seen. {NOWRITE}.")
P('A21b', "{JOSHUA_70}, stands on the left before {ELEAZAR_H}, on the right, who has laid one hand on the jewelled breastpiece on his own chest and bows his head in prayer; the grey-haired man waits in silence, his arms at his sides. {TWO}. {TENTBG}. Medium view, from the side.")
P('A21c', "Sunrise, seen from high above: one single man in a rust-red cloak walks first and alone in front, small, on an empty plain, and a long way behind him follows a very long, wide column of {MEN}, tiny, who march out of a great camp of cloth tents on the horizon and come toward us. Nobody walks beside or before the man in the red cloak. Very wide view.", 'I')
P('A22a', "{NOON}. {MOSES_120}, leads {JOSHUA_70}, by the arm before {ELEAZAR_H}, who stands on the right in front of {TENTM}. {THREE}: three men. {GRAVE}. Medium-wide view, from the side.")
P('A22b', "{HEBREWS}, a dense crowd, look on in silence, moved, their hands empty and still. {GRAVE}. {CAMPBG}. Medium view.", 'I')
P('A23a', "{JOSHUA_70}, kneels on the ground with bowed head, and {MOSES_120}, stands over him and has laid both hands firmly on his head. {TWO}. {NOHALO}. {TENTBG}. {EVE}. Medium view.")
P('A23b', "Very close view of the bowed head of {JOSHUA_70}, his eyes closed; two old, sinewy hands from long tan wool sleeves lie on his iron-grey hair. {NOHALO}. {EVE}.")

# ===== B: Numbers 28, C: 29, the appointed times
P('B01a', "Night. {TENTM}, stands quiet under a sky full of small stars, and a warm golden light shines softly out through the edge of its woven curtain. {NOPEOPLE}. Wide view.")
P('B02a', "{NOON}. {BRA}, stands in the court, a clean fire burning on it and one thin, straight column of white smoke rising into the blue sky. {NOPEOPLE}. {COURTBG}. Medium-wide view.")
P('B02b', "Close view: a plain clay bowl of fine white flour, a small clay jug of golden olive oil and a heap of ripe olives stand together on a cream linen cloth in warm light. {NOPEOPLE}. {NOWRITE}.")
P('B03a', "Exactly two lambs, each {LAMB}, stand side by side on trodden earth in clear light and look at us, unhurt, a clear gap between them. {NOPEOPLE}. {COURTBG}. Medium view.")
P('B04a', "First light of morning: a bearded priest in an ankle-length white linen tunic, a woven sash and a plain white linen cap leads one white lamb on a cord across the court toward {BRA}. {ONE}. {COURTBG}. Pale pink sky. Wide view.")
P('B04b', "Twilight: {BRA}, stands dark against a deep blue evening sky, its fire glowing red, a thin line of smoke above it, one bearded priest in a white linen tunic beside it, seen from behind. {ONE}. Wide view.")
P('B09a', "Sabbath rest: {CAMP}, lies quite still in soft early light; before one tent a father, a mother and their two small children sit together on a mat, their hands idle. Wide view.", 'I')
P('B11a', "A very thin new moon, the narrowest silver sickle, stands in a clear, dark blue evening sky above {MOAB}. {NOPEOPLE}. Wide view.")
P('B16a', "Night of the full moon: {CAMP}, in bright silver moonlight, and before the nearest tent a small family stands with cloaks and staffs, looking up. Wide view.", 'I')
P('B17a', "Close view: two hands of a woman lay a thin, flat, round sheet of unleavened bread, no thicker than a finger, not raised, on a hot, flat stone over embers. {HANDS}: exactly two hands, in brown wool sleeves.")
P('B26a', "Close view: a man's two hands from cream wool sleeves hold one large sheaf of freshly cut golden wheat, slender bearded ears with long, fine bristles. {HANDS}: exactly two hands. Bright summer light, a wheat field out of focus behind.")
P('C01a', "{NOON}. Two bearded priests in ankle-length white linen tunics and plain white linen caps stand side by side, both seen from the side facing right, and blow two long, straight, slender trumpets of plain silver, held level. {TWO}. {CAMPBG}. Medium view.")
P('C01b', "{CAMP}, in the morning: from everywhere {HEBREWS}, come out of their tents and turn their heads in one direction, toward the left, listening. Wide view.", 'I')
P('C07a', "{HEBREWS}, a great many of them, sit on the bare ground in dim grey light with bowed heads and mantles drawn over their hair, silent, humbled. {GRAVE}. Medium-wide view.")
P('C12a', "Evening of a feast: {HEBREWS}, sit together under small booths of green leafy branches with clay lamps, bread, grapes and figs on mats, glad and at peace. Wide view.", 'I')
P('C12b', "Seven days of feasting: a herd of strong, brown and black young bulls stands with two white, horned rams and a flock of white lambs in a wide pen of thorn branches, healthy and unhurt. {NOPEOPLE}. Wide view.")
P('C39a', "Close view: an old woman's hands and a young man's hands lay their own gifts, a small basket of flour and a cluster of dates, on a cream linen cloth on the ground. {HANDS}: exactly four hands.", 'I')
P('C40a', "{MOSES_120}, stands on a flat rock and speaks with one lifted hand to a great crowd of {HEBREWS}, who sit before him on the plain, seen from behind. {MOAB}. {NOHALO}. Wide view.")

# ===== D: Numbers 30, vows
P('D01a', "{MOSES_120}, stands on the left and speaks, one hand raised, to a half circle of seven {LEADERS}, who stand on the right and listen. {TENTBG}. {GRAVE}. Medium-wide view, from the side.")
P('D02a', "An Israelite man of about thirty with a dark beard in a cream wool tunic stands alone on open ground at dawn, his right hand lifted open to the sky, his left on his chest, making a solemn promise. {ONE}. {NOHALO}. Medium view.", 'I')
P('D02b', "Close view: a man's two strong hands draw a knot in a thick cord tight and hold it fast. {HANDS}: exactly two hands, in cream wool sleeves. Dark, plain background.", 'I')
P('D03a', "In {CTENT}. {DAUGHTER}, kneels upright in soft light from the entrance, her eyes lifted, one hand on her heart, and speaks a vow in a low voice. {ONE}. {NOHALO}. Medium view.")
P('D04a', "In {CTENT}. {FATHER}, stands in the entrance and listens in silence, his lips closed, his arms at his sides, while in front {DAUGHTER}, kneels with her back to him. {TWO}. {GRAVE}. Medium-wide view.")
P('D05a', "In {CTENT}. {FATHER}, sits beside {DAUGHTER}, and shakes his head gently, one open hand lifted; she listens with lowered eyes. {TWO}. {GRAVE}. Medium view, from the side.")
P('D05b', "Close view: a loosened cord lies open and slack on a woven mat in a soft patch of daylight, its knot undone. {NOPEOPLE}.", 'I')
P('D16a', "Evening: before a low cream-coloured tent a man, his wife and their grown daughter sit together round a small fire with a pot, talking quietly. {THREE}. {CAMPBG}. Medium-wide view.", 'I')

# ===== E: Numbers 31, the war with Midian. No killing, no dead, no captive in danger is shown.
P('E01a', "{MOSES_120}, stands alone at night before {TENTM}, his head bowed under a heavy word; soft golden light falls from the curtain on the ground before him. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('E02a', "Close view of {MOSES_120}, his face very serious and old, his eyes lowered, half in shadow, half in golden light from the left. {ONE}. {FORMLESS}. {NOHALO}. Dark, plain background.")
P('E02b', "The bare, dark ridge of a high mountain at dusk, the last red light behind it, one path leading up to it. {NOPEOPLE}. Wide view.", 'I')
P('E03a', "{MOSES_120}, stands on a low rise and calls with an outstretched arm to {MEN}, who press together before him, seen from behind. {GRAVE}. {MOAB}. Medium-wide view.")
P('E03b', "Close view: hands of several men lift bronze-headed spears and round hide shields from a stack against a wooden rail. {HANDS}. {NOBLOOD}.", 'I')
P('E05a', "{ARMY}, stand in long, close rows on a wide plain, countless, every spear upright, seen from the side in cold early light. {GRAVE}. {MOAB}. Very wide view.")
P('E06a', "{PHINEHAS}, stands in front of rows of soldiers far behind him and holds one long, straight, slender trumpet of plain silver in his hands before his chest; he looks ahead, stern. {ONE} in the foreground. {GRAVE}. Medium view.")
P('E06b', "Seen from behind and from above: {ARMY}, a very long column, march away from us into bare, brown hills under a heavy red dawn sky. Very wide view.")
P('E07a', "Against a glaring, dusty red sky stand the dark silhouettes of a dense line of men with upright spears and round shields on the crest of a hill. {NOBLOOD}. No fighting. Wide view.", 'I')
P('E07b', "Close view: a broken wooden spear and a split round hide shield lie in the dust, and dust drifts over them in low light. {NOPEOPLE}. {NOBLOOD}.", 'I')
P('E08a', "Seen from straight above: a wide purple mantle lies spread and trampled on dry, dusty ground, and on it lie exactly five royal head circlets of plain hammered gold, each as wide as a man's whole head, thin, open bands like simple crowns, three in an upper row and two in a lower row. A pair of leather sandals beside them shows how large they are. {NOPEOPLE}. {NOBLOOD}.", 'I')
P('E08b', "One long, plain walking staff and an empty, dark-striped wool mantle lie abandoned across a stony path in the evening; the hoof prints of a donkey lead away from them. {NOPEOPLE}. No animal. {NOBLOOD}. Medium view.", 'I')
P('E09a', "Great herds of sheep, goats and cattle are driven in clouds of golden dust across a dry plain by a few {MEN}. Very wide view.")
P('E10a', "Night. A low, small town of mud-brick houses on a far plain burns: flames and red glow stand in all its houses and roofs, and a great column of dark smoke rises from it. {NOPEOPLE}. Very wide view.")
P('E10b', "The burnt-out place of a camp in grey morning light: black circles of ash and charred tent poles on bare ground, thin smoke. {NOPEOPLE}. No bodies. Wide view.")
P('E12a', "A very long, dark line of tiny people and animals moves slowly through dust along a valley, seen from very far away and from above, no faces to be seen; far ahead lies a green river line. {MOAB}. Very wide view.")
P('E13a', "{NOON}. {MOSES_120}, and {ELEAZAR_H}, walk side by side toward us out of the camp, and behind them come some {LEADERS}. {GRAVE}. {CAMPBG}. Medium-wide view.")
P('E14a', "Close view of {MOSES_120}, angry, his brows drawn together, his eyes burning with grief and wrath, his lips pressed shut. {ONE}. The eyes are quite natural, without glow. {NOHALO}. Behind him only a hazy sky.")
P('E14b', "{MOSES_120}, stands on the left with one outstretched arm before a group of {OFF}, on the right, who have stopped in the dust and lower their heads. {GRAVE}. Behind there is only the empty, dusty plain. Medium-wide view, from the side.")
P('E15a', "Close view of two {OFF}, side by side, startled and ashamed, who avoid the look of someone on the left. {TWO}: two men. {GRAVE}. Only hazy dust behind.")
P('E16a', "Painted as a memory in dark, red evening light: on the top of a bare hill stands a heap of rough stones as an altar with a smoky fire before one tall, plain, dark standing stone; tiny far figures of men and women come up toward it. {NOWRITE}. Wide view.")
P('E16b', "Painted as a memory: a lane in the camp between low cloth tents in sick, yellow-grey light, deserted, a clay jar lying overturned, all tent curtains drawn shut. {NOPEOPLE}. Wide view.")
P('E17a', "Very close view of the face of {MOSES_120}, in deep shadow, his eyes lowered, heavy and sorrowful. {ONE}. {NOHALO}. Dark, plain background.")
P('E17b', "{EMPTY}. An empty, wide, darkening plain under a huge, leaden sky, one single dead acacia tree bent by the wind. Very wide view.", 'I')
P('E18a', "Several {OFF}, seen from behind, stand with heavy, sunken shoulders in the dusk, and before them, far off, lies only dust over the plain. Medium-wide view.")
P('E19a', "Evening outside the camp: {ARMY}, sit in small groups on the open ground beside little fires, their spears laid down, tired and silent; far behind them lie the tents of the camp. {GRAVE}. Wide view.")
P('E19b', "Close view: a hand dips a small bunch of green hyssop into a clay bowl of clear water; drops fall back. {HANDS}: exactly one hand, in a white linen sleeve. No blood, the water is clear.")
P('E21a', "{ELEAZAR_H}, stands on the left and speaks with one raised hand to {ARMY}, who stand before him on the right, bareheaded, their spears laid down. {GRAVE}. {NOHALO}. Medium-wide view, from the side.")
P('E22a', "Close view: bowls, cups and tools of gold, silver, bronze and dark iron lie heaped together on a rough cloth in low light. {NOPEOPLE}. {NOWRITE}. No statues.")
P('E23a', "Bronze and golden bowls glow dull red in the bed of coals of a large open fire. {NOPEOPLE}. Night. Close view.")
P('E23b', "Close view: two hands of a man press a brown wool cloak under the clear water of a stone-lined pool. {HANDS}: exactly two hands. Daylight.")
P('E25a', "{MOSES_120}, stands alone at the edge of the camp at sunrise and listens with lifted head, his arms at his sides. {ONE}. {FORMLESS}. {NOHALO}. {CAMPBG}. Medium view.")
P('E26a', "{MOSES_120}, and {ELEAZAR_H}, walk slowly along a pen of thorn branches full of sheep and count, the priest pointing with one finger. {TWO}. {MOAB}. Medium-wide view, from the side.")
P('E27a', "Seen from high above: a wide plain with one huge herd of animals that is being parted into two equal halves by a broad, empty strip of bare ground. A few tiny herdsmen. Very wide view.")
P('E32a', "A sea of sheep, white, cream and brown, fills the whole picture from the foreground to the horizon, back behind back, in golden dust. {NOPEOPLE}. Wide view.")
P('E33a', "Countless long-horned cattle, brown, black and dappled, stand close together to the horizon in warm light. {NOPEOPLE}. Wide view.")
P('E34a', "A great herd of grey and brown donkeys with long ears stands crowded together on a dusty plain. {NOPEOPLE}. Medium-wide view.")
P('E35a', "Dusk: far away on a plain, very small, stand many low, plain tents under guard of a few tiny men with upright spears; the first evening star above. No faces are to be seen. Very wide view.", 'I')
P('E48a', "{NOON}. A group of {OFF}, come forward with lowered heads toward {MOSES_120}, who stands on the right before {TENTM}. {GRAVE}. Medium-wide view, from the side.")
P('E49a', "Close view of one of the {OFF}, about forty-five, who speaks with wet eyes, deeply moved, one hand on his chest. {ONE}. {TENTBG}.")
P('E49b', "{ARMY}, stand together in long rows in clear evening light, tired, dusty and unhurt; some have laid an arm round the shoulders of the man beside them. Wide view.")
P('E50a', "Close view: rough men's hands lay {GOLDW}, on a cream linen cloth on the ground, already covered with gold. {HANDS}. {NOWRITE}. No statues, no coins.")
P('E50b', "Three {OFF}, kneel in a row on the ground and hold out clay bowls full of {GOLDW}, their heads bowed. {THREE}: three men. {TENTBG}. Medium view.")
P('E51a', "{MOSES_120}, on the left and {ELEAZAR_H}, on the right stand side by side and take a heavy, wide clay bowl full of gold jewellery between them, both looking down at it. {TWO}. {GRAVE}. {TENTBG}. Medium view.")
P('E52a', "Close view: a plain wooden beam hangs level from a loop of cord in a man's fingers, with two shallow bronze pans on cords; in one pan lie gold armlets and rings, in the other smooth grey stone weights. {HANDS}: exactly one hand. No stand, no pillar, no chains. {TENTBG}.")
P('E54a', "Seen from behind: {MOSES_120}, and {ELEAZAR_H}, each carrying a wide bowl of gold jewellery, walk side by side toward the open woven curtain of {TENTM}. {TWO}, both with their backs to us. {EVE}. Wide view.")
P('E54b', "Inside a long, dim, closed golden room with smooth, solid walls of tall gold-covered boards and a low, dark ceiling of brown cloth, several wide clay bowls full of {GOLDW}, stand on the floor before one tall, closed curtain woven in broad, plain, dark bands of blue, purple and scarlet, without any figures on it. Soft, warm light from the left; no lamp in the picture. {NOPEOPLE}. Medium-wide view.")
P('E54c', "Night over {CAMP}: the long brown tent of the sanctuary stands in its white court in the middle, and over it rests {GLORY}. {FORMLESS}. Very wide view.", 'I')

NOTES = [
 "Text: selected, whole verses of Numbers 27 to 31; every word verbatim BSB, one beat per verse. Spoken: 27:1-8, 12-23; 28:1-4, 9, 11, 16-17, 26; 29:1, 7, 12, 39-40; 30:1-5, 16; 31:1-3, 5-10, 12-19, 21-23, 25-27, 32-35, 48-52, 54. Left out: 27:9-11 (the further heirs); the measures and the daily numbers of the offerings in 28 and 29; 30:6-15 (vows of married, widowed and divorced women: the summary 30:16 still names husband and wife); 31:4, 11, 20, 24, 28-31, 36-47 (the shares of the spoil) and 53. Nothing is summed up.",
 "Speakers: N narrator; MA Mahlah for the five sisters (27:2 says 'they'); G the LORD; MO Moses; EA Eleazar; OF one officer for the commanders (31:48-50).",
 "Still ids: A = chapter 27, B = 28, C = 29, D = 30, E = 31, then verse and letter. Paintings unit: no clips. Tags: T from the text, I inferred, D dramatized.",
 "New sheet: REF-MAHLAH; her looks are I. That she spoke for the sisters is I (she is named first). Her four sisters are the block SIST, known by the colour of their dresses (the colours of ZDAUGHTERS in s03e05g). Numbers 36 and Joshua 17 return to them. The text gives no ages; they are painted as grown women.",
 "The fortieth year: Moses is MOSES_120 and Joshua JOSHUA_70, the sheets of s03e05g; only the memory of Meribah (27:14) keeps the Moses of s03e05d. Moses sees the land here only as the command of 27:12 pictures it (I): he goes up in Deuteronomy 34.",
 "Chapter 31 is spoken as written, 31:14-18 included, without comment and without softening. No killing, no dead, no captive close by and no child is shown: Moses' face, the officers, empty places, far dust. The deaths of the five kings and of Balaam are objects left on the ground (I). The film gives no judgement on the passage; it is told as the text tells it.",
 "The offerings are painted alive and unhurt or as fire and smoke; no slaughter. The new moon, full moon and booths are painted for the appointed times (booths from Leviticus 23:42, I).",
 "God is never a figure: only formless light. The Urim (27:21) is not explained: the priest's hand lies on the breastpiece (Exodus 28:30).",
]
finish(ID, "A Man Over the Congregation", "Numbers 27-31, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Numbers 27 to 31.", "The imagery is artistic interpretation."], d['style'], takes=2)
