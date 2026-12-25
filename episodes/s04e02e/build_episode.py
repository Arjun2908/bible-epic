#!/usr/bin/env python3
"""Builds episodes/s04e02e/episode.json and layout.json (Judges 10, complete). Run from the repo root. PAINTINGS unit: no clips of its own."""
import sys, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e02e'; a = L('s04e02a')
C = {}
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'ISRM', 'HILLS', 'HILLBG', 'VILL', 'NOWRITE', 'EMPTY', 'PEOPLEJ', 'NOGORE', 'BAAL', 'FORD', 'FORMLESS']}
B['PHIL'] = L('s05e02a')['blocks']['PHIL']; B['AMMON'] = L('s05e01d')['blocks']['AMMON']; B['AMCAMP'] = L('s05e01d')['blocks']['AMCAMP']
B.update({
 "TOLA": "Tola, a lean, upright Israelite man of about fifty-five with olive-brown skin, a long, thoughtful face with a hooked nose, a high, bald forehead with short grey hair at the sides and a long grey beard, in an ankle-length tunic of undyed grey wool and a plain dark-blue wool mantle",
 "JAIR": "Jair the Gileadite, a big, broad, cheerful Israelite man of about sixty with sun-browned olive skin, a round, weathered face, thick, wavy white-grey hair and a wide, bushy white-grey beard, in an ankle-length tunic of ochre-yellow wool, a wide leather belt and a dark-red wool mantle",
 "SONS": "grown Israelite men between twenty and forty, bearded, dark-haired, in knee-length wool tunics of different colours, each riding on his own grey or brown donkey with a plain wool blanket",
 "GILEAD": "the high, rolling land of Gilead east of the Jordan, green and stony hills with oak woods, terraces and deep valleys",
 "ELDERG": "the rulers of Gilead, bearded Israelite men between forty-five and seventy with grave, weathered faces, in ankle-length robes of brown, grey, dark green and dull-red wool with thick mantles",
 "MIZPAHG": "a high, rocky hilltop of Gilead with a few old oaks",
 "ICAMP": "a rough camp of Israelite fighters: low, brown and cream wool cloths stretched over poles between rocks and oaks, small fires",
 "ASHT": "a small, crude clay figure of a standing woman in a long, straight robe with a tall cap",
})
VO = {"G": "bm_george -2", "PE": "am_echo", "RU": "bm_lewis -1"}
SP = {('JDG', 10, v): w for v, w in {10: 'PE', 11: 'G', 12: 'G', 13: 'G', 14: 'G', 15: 'PE', 18: 'RU'}.items()}
beats([('JDG', 10, 1, 18)], SP)
ORDER, _reuse = {}, []
def put(v, i): ORDER.setdefault(f"bjdg10_{v:02d}", []).append(i)
def P(i, prompt, tag='T'): put(int(i[1:3]), i); S(i, prompt, '', tag)
def R(v, unit, still, tag='T'):       # a picture (and its clip) already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['v'] == v); i = f"R{v:02d}{'abcdef'[n]}"; put(v, i)
    _reuse.append({"id": i, "ch": 10, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})

# ===== 1-2 Tola
P('A01a', "Morning after a war: an Israelite village of burnt, roofless stone houses on a hillside, thin grey haze over it; a few {HEBREWS}, lift fallen stones back onto a wall. {NOGORE}. {GRAVE}. Wide view.", 'I')
P('A01b', "{TOLA}, strides up a stony path between oaks with a tall wooden staff, and behind him men and women of the village come out of their doors to follow him. {NOHALO}. {VILL}. Medium-wide view.")
P('A01c', "{EMPTY}. A small hill village of flat-roofed fieldstone houses on the ridge of {HILLS}, in clear early light. No arches, no domes. Very wide view.")
P('A02a', "{TOLA}, sits on a flat stone under an old oak and judges: on his left a shepherd, on his right a farmer, both pointing at the one brown sheep that stands between them; he listens with a raised hand. {THREE}. {HILLBG}. Medium view.", 'I')
P('A02b', "Evening: a quiet line of {HEBREWS}, seen from behind, stands before a rock grave on a hillside, whose opening is closed with a great round stone. No body is seen. {HILLBG}. Medium-wide view.")
# ===== 3-5 Jair
P('A03a', "{JAIR}, sits in the open gateway of a small stone-walled hill town on a wooden stool and speaks kindly with an old widow in a dark head scarf who stands before him. {TWO}. Morning sun. Medium view.")
P('A03b', "{EMPTY}. {GILEAD}, seen from high above in warm morning light, with the deep Jordan valley far off on the right. Very wide view.")
P('A04a', "Seen from the side: a very long line of {SONS}, rides one behind the other along the crest of a green hill, from the left edge of the picture to the right edge and on out of it. Only donkeys, no horses. Wide view.")
P('A04b', "Close view of three of them: {SONS}. The three men ride side by side toward us, proud and laughing, dust and sunlight round the long ears of their donkeys. Exactly three men and three donkeys. No horses.", 'I')
P('A04c', "Seen from high above: {GILEAD}, and scattered over all its hilltops and slopes to the horizon many small villages of flat-roofed fieldstone houses, thirty or more, each with its fields. {NOPEOPLE}. {NOWRITE}. Very wide view.")
P('A05a', "At dusk many bearded men in wool tunics, seen from behind, stand with bowed heads round a closed rock grave with a great round stone; on the path behind them their riderless donkeys wait. {GRAVE}. Medium-wide view.")
# ===== 6 the gods
P('A06a', "By torchlight on a hilltop {HEBREWS}, throw themselves down on their faces before {BAAL}. {NOHALO}. Medium-wide view.")
P('A06b', "Close view: a woman's hands set {ASHT}, into a small niche of a mud-brick house wall beside a burning clay oil lamp. {HANDS}: exactly two hands. {NOWRITE}.")
P('A06c', "Close view of a long wooden shelf on a mud-brick wall in smoky lamplight: seven different small, crude idols stand side by side, of clay, stone and bronze: a striding man, a robed woman, a bull, a seated man, a bearded head, a bird and a man with a tall cap. {NOPEOPLE}. {NOWRITE}.")
P('A06d', "An Israelite father of about forty bows before {BAAL}, and presses down the head of his small son beside him, who looks up at the figure in fear. {TWO}. Reddish firelight on dark rock. Medium view.", 'I')
P('A06e', "{EMPTY}. An old altar of rough, unhewn field stones on a hilltop, forgotten: grass and thorn bushes grow over it, no fire, no ashes, cold grey evening light. {NOWRITE}. Medium-wide view.", 'I')
# ===== 7-9 sold
P('A07a', "{EMPTY}. A heavy, black storm wall with a dull red glow deep inside it moves over {HILLS}; the last strip of sunlight on the land goes out. {FORMLESS}. No lightning. Very wide view.")
P('A07b', "On the left edge of a wide valley comes a dark host of {PHIL}, and from the right edge a dark host of {AMMON}; between them, small and alone in the middle, lies one Israelite village of stone houses. {NOGORE}. Wide view from above.")
P('A08a', "{AMMON}, exactly three of them, drive away the cattle and sheep of a farm, while an Israelite farmer holds back his wife, who stretches out her arms after the animals. {NOGORE}. {GRAVE}. Medium-wide view.")
P('A08b', "A row of bent {HEBREWS}, with heavy sacks of grain on their backs climbs a dusty hill road, and {AMMON}, stand along the road and watch them. {GRAVE}. {NOGORE}. Medium-wide view.")
P('A08c', "Close view of an Israelite woman of about forty with a worn, hollow face and grey strands under her linen head scarf, who looks out of a dark doorway with empty eyes. {ONE}.", 'I')
P('A09a', "{FORD}: a long column of {AMMON}, wades through the shallow water from the right bank to the left bank, spears on their shoulders, brown hills before them. {NOGORE}. Wide view.")
P('A09b', "Israelite families with children, bundles and goats hurry up a rocky slope at dusk and hide in the dark mouths of caves; far below in the valley many small fires burn. {GRAVE}. {NOGORE}. Medium-wide view.", 'I')
# ===== 10-14 the cry and the answer
P('A10a', "{PEOPLEJ}, kneel in the open on a bare hillside at night and cry out to heaven with lifted, open hands. {NOHALO}. Wide view.")
P('A10b', "Close view of an old Israelite man with a white beard and torn neckline, tears on his cheeks, who beats his breast with his closed fist and speaks toward the dark sky. {ONE}. {NOHALO}.")
P('A10c', "Close view: an Israelite man's two empty, open, dirt-stained hands are lifted into cold moonlight; on the ground below them, out of focus, lies a small bronze idol. {HANDS}: exactly two hands.", 'I')
P('A11a', "Over the kneeling crowd of {HEBREWS}, seen small from behind, a stern, pale golden light stands in the torn clouds; all the people have lowered their faces to the ground before it. {FORMLESS}. {NOHALO}. Very wide view.")
R(11, 's03e02b', 'M22a')
R(12, 's03e02d', 'Q13a')
P('A12a', "Painted as a memory in soft golden light: a small band of {ISRM}, stands on a hilltop at sunrise, and in the valley far below a huge enemy host flees, tiny as ants, in clouds of dust. {NOGORE}. Wide view.")
P('A12b', "Painted as a memory in soft golden light: Israelite women with hand drums and children with green branches run out of a stone village to meet their returning fathers and embrace them. No halo. Medium-wide view.", 'I')
P('A13a', "Close view of five Israelite faces, men and women, lit from above by hard, pale light: they hear a hard answer, struck and ashamed, one covers her mouth with her hand, one shuts his eyes. Exactly five people. {NOHALO}. Dark night behind them.")
P('A13b', "{EMPTY}. The torn clouds over a dark, bare hillside close, and the last thin gleam of pale golden light goes out between them. {FORMLESS}. Very wide view.")
P('A14a', "In a dark house a desperate Israelite man on his knees holds {BAAL}, no longer than his forearm, with both hands close before his face and shouts at it; its dull bronze face does not change. {ONE}. One small clay oil lamp. Medium-close view.", 'I')
P('A14b', "Very close view of the small, crude, blank face of a bronze idol with blind, empty eyes and a closed mouth, a cobweb between its raised arm and its tall cap. {NOPEOPLE}. {NOWRITE}. Dark background.", 'I')
# ===== 15-16 the gods put away
P('A15a', "At first grey light the people have not gone away: {PEOPLEJ}, still kneel on the bare hillside, foreheads on the ground, and in front an old man with a white beard stands with both arms spread wide, giving himself up. {NOHALO}. Wide view.")
P('A15b', "Close view of a young Israelite mother with a sleeping child on her arm, her wet eyes lifted, pleading. {TWO}. {NOHALO}. {HILLBG}. Early light.", 'I')
P('A16a', "Israelite men and women carry small clay, stone and bronze idols out of the doors of their houses and throw them onto one heap in the middle of the village lane. {VILL}. {GRAVE}. Morning light. Medium-wide view.")
P('A16b', "Low, close view: a small clay idol bursts to pieces on the rock, shards and dust fly; behind it, out of focus, stand the bare feet of men. {NOWRITE}. {NOGORE}.", 'I')
P('A16c', "The old hilltop altar of rough, unhewn field stones is cleared of its thorns, and a new, quiet fire burns on it; {HEBREWS}, kneel round it with bowed heads. {NOHALO}. {HILLBG}. Medium-wide view.", 'I')
P('A16d', "Very wide view from high above: a warm, golden light breaks through the grey clouds and falls softly over a poor, burnt Israelite village and its tiny people, like a tender look. {FORMLESS}. {NOHALO}.")
# ===== 17-18 two camps and a question
P('A17a', "{AMCAMP}, spread wide over {GILEAD}; {AMMON}, stream in from all sides and plant their spears in the ground. {NOGORE}. Wide view.")
P('A17b', "On {MIZPAHG}: {ICAMP}; {ISRM}, arrive in small groups from every side with bundles and spears. {GRAVE}. Wide view.")
P('A18a', "Night on {MIZPAHG}: {ELDERG}, exactly seven of them, sit in a ring round a low fire and look at one another in doubt; no one is sitting apart from the ring. {GRAVE}. Medium-wide view.")
P('A18b', "Close view of one of {ELDERG}, a man of about sixty with a grey beard and a dark-green robe, who leans forward into the firelight and asks the question with one open hand. {ONE}. Dark night behind him.")
P('A18c', "Close view past the fire: a single bronze-headed spear stands upright in the ground in the middle of the ring, and behind it, out of focus, sit silent, bearded men in thick mantles who look at it and do not reach for it. {GRAVE}. Night.", 'I')
P('A18d', "Dawn, seen from behind: {ELDERG}, stand in a dark row on the edge of a high cliff with their mantles moving in the wind and look down on the countless tents and smoke threads of the enemy camp that fills the valley below. Very wide view.", 'I')

NOTES = [
 "PAINTINGS unit. Text: Judges 10:1-18 complete, one beat per verse, cut from the BSB by program; nothing is left out.",
 "Speakers: N narrator, PE the Israelites (10:10, 15), G the LORD (10:11-14), RU the rulers of Gilead (10:18).",
 "No sheets: Tola and Jair each appear in two or three pictures and are the description blocks TOLA and JAIR; the text says nothing of their looks (I). Shamir, Kamon and Mizpah are not located; no place name is written in a picture.",
 "10:4: a painter cannot count thirty: the line of riders and the towns run on out of the picture or to the horizon, so no other number is stated. 10:6: the gods of seven peoples are a shelf of small crude figures; none is named in the picture. 10:7: the two peoples come from two sides.",
 "10:11-14: the LORD is voice and formless light only. The answer does not say through whom it came; no prophet is shown. 10:11-12 borrows the crossing of the sea (s03e02b M22a, Exodus 14:22) for the Egyptians and the flight of Amalek (s03e02d Q13a, Exodus 17:13); the victories over the other peoples are one unnamed memory (I).",
 "10:16: 'He could no longer bear the misery of Israel' is light over a burnt village, no figure. 10:18: the spear nobody takes is I; the ring is seven men because the text gives no number. The story stops at the question: Jephthah (Judges 11) answers it in s04e02f.",
 "Still ids: A, verse, letter; R = borrowed; layout.json is written by the build script.",
]
finish(ID, "The Gods You Have Chosen", "Judges 10", C, B, VO, NOTES, ["Every spoken word is Scripture: Judges 10, complete.", "The imagery is artistic interpretation."], a['style'], takes=2)
p = f'episodes/{ID}/episode.json'; e = json.load(open(p)); e['reuse'] = _reuse; json.dump(e, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {x['id'] for x in author._beats}; assert set(ORDER) == have, set(ORDER) ^ have
json.dump({"letters": {}, "beat_of": {i: k for k, o in ORDER.items() for i in o}, "skip": ORDER["bjdg10_12"], "again": {"bjdg10_12": ORDER["bjdg10_12"]}, "min_shot": 2.7, "cues": {"tension": ["A17a", "A18c"], "swell": ["A15a", "A16c"], "strike": None, "resolve": "A16d"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
