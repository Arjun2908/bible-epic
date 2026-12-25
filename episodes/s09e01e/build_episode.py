#!/usr/bin/env python3
"""Builds episodes/s09e01e/episode.json (Acts 7, Stephen). Run from the repo root.
Stephen retells Genesis and Exodus: those verses are carried by art that is already banked in earlier units (list "reuse" in episode.json, fetched at assembly by pipeline/reuse.py). Only what no unit has is new.
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e01e'; a = L('s08e01a'); d = L('s09e01d'); q = L('s01e03b'); x = L('s03e01a'); j = L('s03e02d'); k = L('s05e01b'); c = L('s09e01c')
C = {'STEPHEN': d['characters']['STEPHEN'], 'CAIAPHAS': c['characters']['CAIAPHAS'], 'JESUS': a['characters']['JESUS'], 'ABRAM': q['characters']['ABRAM'], 'MOSES_E': x['characters']['MOSES_E'], 'JOSHUA': j['characters']['JOSHUA'], 'ARK': k['characters']['ARK']}
C['SAUL_T'] = {"name": "Saul of Tarsus", "ref": "refs/REF-SAUL-TARSUS.jpg", "voice": "bm_george 1",
  "desc": "Saul of Tarsus, a young Jewish man of about twenty-eight, rather short and compact, with olive skin, a strong, narrow face with a high forehead, joined thick black brows, a long, slightly hooked nose and piercing dark-brown eyes, short, straight black hair already thin at the temples and a full, pointed black beard, wearing an ankle-length tunic of fine dark-grey wool with a black woven belt, a long mantle of deep plum-brown wool with tassels at its corners and leather sandals"}
B = {n: a['blocks'][n] for n in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'NOWRITE']}
B.update({n: d['blocks'][n] for n in ['EMPTY', 'COUNCIL', 'CHALL', 'CHBG', 'FOUR', 'COURTB']})
B.update({
 "GRAVE": "Nobody smiles and nobody looks at the viewer",
 "UR": q['blocks']['UR'], "HALL": x['blocks']['HALL'],
 "OUTSIDE": "a bare, stony, sloping place outside the high city wall of Jerusalem, a wall of large pale limestone blocks, in hard grey afternoon light under a dull, cloudy sky; no crosses, no towers, no trees",
 "OUTBG": "Behind there is only a bare, stony slope and a dull grey sky, out of focus: no buildings, no crosses",
 "RAGERS": "bearded Jewish men in tunics of brown, grey and charcoal wool, their mantles laid off, with furious faces",
 "TABERNACLE": "the tabernacle: a plain, long, low, flat-topped rectangular tent covered with dark hides, standing in a rectangular courtyard fenced with a straight, waist-high-to-shoulder-high wall of white linen hangings between bronze posts, before its entrance a square bronze altar",
 "TEMPLES": "the temple of Solomon: a tall, plain, narrow, rectangular house of smooth cream-coloured stone with a flat roof, a dark, high doorway in its short front side and one tall, free-standing bronze pillar on each side of the doorway, exactly two pillars; no dome, no gable, no arches, no rows of columns",
 "WILDC": "low cloth shelters of an Israelite desert camp on a wide, stony plain",
})
VO = {"HP": "bm_fable -2", "ST": d['characters']['STEPHEN'].get('voice') or 'am_puck -1'}
SP = {('ACT', 7, v): 'ST' for v in range(2, 61)}; SP[('ACT', 7, 1)] = 'HP'
beats([('ACT', 7, 1, 60)], SP)
_reuse = []
def R(v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); take = e['selects'].get(still, 1)
    clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['v'] == v); _reuse.append({"id": f"R{v:02d}{'abcdef'[n]}", "v": v, "unit": unit, "still": still, "take": take, "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='I'): S(i, prompt, '', tag); author._clips.pop()       # a picture without a clip
SHUT = " Lips stay closed; the face stays as serious as it is painted."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."
E1 = " Exactly one person from beginning to end."; E2 = " Exactly two people from beginning to end."
HOLD = " No one takes a step, no one new enters from any side."
SM = " His clay-red mantle hangs still; it does not blow, lift or spread."

REF('REF-SAUL-TARSUS', "Character reference sheet of {SAUL_T}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty. A stern, intent look. {SHEETBG}.")

# ===== 7:1-8 the charge; Abraham
S('N01a', "In {CHALL}: {CAIAPHAS}, sits in the centre of the bench among seated {COUNCIL}, and leans forward with one finger pointed at {STEPHEN}, who stands alone in the foreground on the left, seen from behind. {GRAVE}. Medium-wide view.",
  "The high priest speaks and keeps his finger pointed; the others only watch, their lips stay closed." + THEIR + HOLD + FROZEN)
S('N02a', "In {CHALL}: {STEPHEN}, stands alone in the middle of the floor facing us, upright and calm, and opens both empty hands to the men who sit round him, seen from behind in the foreground. {NOHALO}. {NOWRITE}. Medium view.",
  "He speaks calmly with his open hands held still; the seated men in the foreground do not move." + LIPS + EYES + SM + FROZEN)
S('N02b', "At dusk before {UR}, small in the distance across the river: {ABRAM}, has fallen to his knees in the tall grass of the river bank and lifts his face into a flood of soft golden-white light that pours from above the picture. {FORMLESS}. {ONE}. {NOHALO}. Medium-wide view.",
  "He kneels and looks up, breathing deeply; the light stays exactly as it is painted." + E1 + SHUT + EYES + " His mantle hangs still." + FROZEN)
R(3, 's01e03b', 'W1'); R(3, 's01e03b', 'W2')
R(4, 's01e03b', 'W6'); R(4, 's01e03b', 'X2'); R(4, 's02e01a', 'E3')
R(5, 's02e01a', 'F3'); R(5, 's02e01a', 'AH3'); R(5, 's02e01c', 'B2')
R(6, 's02e01c', 'M1'); R(6, 's02e01c', 'M2')
R(7, 's02e01c', 'N1'); R(7, 's02e01c', 'P1')
R(8, 's02e01e', 'K2'); R(8, 's02e02c', 'C1'); R(8, 's02e03a', 'A26b'); R(8, 's02e03f', 'B22c')
# ===== 7:9-16 Joseph and Jacob
R(9, 's02e04a', 'A11a'); R(9, 's02e04a', 'A28d')
R(10, 's02e04c', 'AM1'); R(10, 's02e04c', 'AN1')
R(11, 's02e04c', 'AA1'); R(11, 's02e04d', 'A02a')
R(12, 's02e04d', 'A03b')
R(13, 's02e04f', 'A04b'); R(13, 's02e04f', 'A16a')
R(14, 's02e04f', 'A24a'); R(14, 's02e05a', 'A01b')
R(15, 's02e05a', 'A05c'); R(15, 's02e05b', 'B33b')
R(16, 's02e05c', 'A25c'); R(16, 's02e03e', 'B18b'); R(16, 's02e03e', 'B19b')
# ===== 7:17-43 Moses and the wilderness
R(17, 's03e01a', 'A05a'); R(17, 's03e01a', 'A07a')
R(18, 's03e01a', 'A08a')
R(19, 's03e01a', 'A11c'); R(19, 's03e01a', 'A22c'); R(19, 's03e01a', 'A22b')
R(20, 's03e01a', 'B02a'); R(20, 's03e01a', 'B02b')
R(21, 's03e01a', 'B03c'); R(21, 's03e01a', 'B06b')
S('N22a', "In {HALL}: {MOSES_E}, stands on the left, one hand open, and speaks with quiet power; three old Egyptian scholars, clean-shaven men with reddish-brown skin and short, straight, uncovered grey hair in ankle-length white linen robes, stand on the right and listen with respect. {FOUR}. {NOWRITE}. Medium view.",
  "The man on the left speaks with his hand held open; the three scholars listen, their lips stay closed. Exactly four people from beginning to end." + THEIR + HOLD + FROZEN)
R(23, 's03e01a', 'B11a')
R(24, 's03e01a', 'B11b'); R(24, 's03e01a', 'B12b')
S('N25a', "In a hot, dusty brickyard: {MOSES_E}, stands on the left and holds out one open hand; three Israelite workmen with dark beards and mud-stained brown tunics on the right turn their backs or lower their eyes and draw away from him. {FOUR}. {GRAVE}. Medium view.",
  "The man on the left slowly lets his hand sink; the workmen keep their faces turned away. Exactly four people from beginning to end." + SHUT + HOLD + FROZEN)
R(26, 's03e01a', 'B13a')
P('N26b', "In a hot, dusty brickyard: {MOSES_E}, stands in the middle with one empty hand on the chest of each of two angry Israelite workmen in mud-stained tunics, the left one in brown, the right one in grey, and holds them apart, looking from one to the other, pleading. {THREE}. Medium view.")
R(27, 's03e01a', 'B14a'); R(28, 's03e01a', 'B14b')
R(29, 's03e01a', 'B15b'); R(29, 's03e01a', 'B22a')
R(30, 's03e01a', 'C01c'); R(30, 's03e01a', 'C02a')
R(31, 's03e01a', 'C02b'); R(31, 's03e01a', 'C03b')
R(32, 's03e01a', 'C06b'); R(32, 's03e01a', 'C06a')
R(33, 's03e01a', 'C05b')
R(34, 's03e01a', 'C07a'); R(34, 's03e01a', 'C09a'); R(34, 's03e01a', 'C10a')
S('N35a', "Close view of {STEPHEN}, in {CHALL}, his voice rising, one hand lifted, looking from one side of the room to the other. {ONE}. {CHBG}. {NOHALO}.",
  "He speaks with growing urgency; the lifted hand stays where it is." + E1 + LIPS + EYES + SM + FROZEN)
R(35, 's03e01a', 'C22c')
R(36, 's03e01e', 'J23c'); R(36, 's03e02b', 'M29a'); R(36, 's03e02b', 'L21a')
R(37, 's03e03a', 'A25a')
R(38, 's03e03a', 'B21a'); R(38, 's03e03e', 'A28d')
R(39, 's03e03d', 'A01b')
R(40, 's03e03d', 'A01c'); R(40, 's03e03d', 'A02a')
R(41, 's03e03d', 'A04e'); R(41, 's03e03d', 'A06d')
S('N42a', "Night over {WILDC}: a crowd of Israelite men and women in wool clothes, seen from behind, kneels on the ground and lifts empty hands toward a black sky crowded with countless small stars and a thin crescent moon. No fire. {NOWRITE}. Wide view.",
  "The kneeling people stay exactly as they are painted; every star stays exactly where it is. Only the edge of one shawl in the foreground stirs a very little.")
R(42, 's03e01a', 'C18b', 'I')
P('N43a', "In the shadow between two dark tents at night, half hidden under a cloth, stands a small, old, crude idol of dull bronze, a squat seated figure with a bull's head, no higher than a man's knee, and beside it on a short wooden pole a plain, flat, dull-gold star shape with eight points. {NOPEOPLE}. No fire. {NOWRITE}. Medium-close view.", 'T')
S('N43b', "A long, bowed column of captives, Israelite men, women and children in torn brown and grey wool clothes with small bundles, all seen from behind, goes away from us along a dusty road over an endless, flat, empty plain toward a hazy evening horizon. No soldiers close by, no weapons. Very wide view.",
  "The column stays small and seen from behind, the people take slow, weary steps on the spot; no one turns round and no one new enters from any side.", 'T')
# ===== 7:44-50 the tabernacle and the house
P('N44a', "{EMPTY}. On a wide, stony desert plain at the foot of bare, red-brown mountains stands {TABERNACLE}. Clear morning light, a single soft white cloud above the tent. {NOWRITE}. Wide view from a low hill.", 'T')
S('N45a', "Four bearded priests in ankle-length white linen robes and wound white linen caps carry {ARK}, by its two long poles on their shoulders, from left to right over a grassy ridge; in front of them on the right strides {JOSHUA}, looking out over green hills. Exactly five men. Medium-wide view.",
  "The four priests stand still with the poles on their shoulders; the man in front looks out over the land. The golden chest stays exactly as it is painted. Exactly five men from beginning to end." + SHUT + HOLD + FROZEN, 'T')
R(45, 's05e03d', 'A18b')
R(46, 's05e03d', 'A02a')
S('N47a', "Seen from behind, a king in a long robe of deep blue with a plain gold band on his dark hair stands small in the foreground and looks up at {TEMPLES}, new and shining in morning light, with a paved, empty court before it. {ONE}. His face is not seen. {NOWRITE}. Very wide view.",
  "The king stands with his back to us and looks up; he never turns round." + E1 + FROZEN, 'T')
S('N48a', "In {CHALL}: {STEPHEN}, seen from the side on the left, points upward with one hand, past the walls and the roof; on the right three seated {COUNCIL}, stiffen and stare at him. {FOUR}. {NOHALO}. {GRAVE}. Medium view.",
  "The standing man speaks and keeps his hand pointed upward; the three seated men stare, their lips stay closed. Exactly four people from beginning to end." + THEIR + SM + FROZEN)
R(49, 's01e01a', 'E7'); R(49, 's01e01a', 'E8'); R(50, 's01e01a', 'D10')
# ===== 7:51-54 the accusation
S('N51a', "Close view of {STEPHEN}, stern and grieved, speaking straight at the men before him, who are out of the picture. {ONE}. {CHBG}. {NOHALO}. Head and shoulders.",
  "He speaks firmly, with grief in his eyes." + E1 + LIPS + EYES + SM + FROZEN)
S('N52a', "Remembered from long ago: an old prophet with a long white beard and a shaggy, dark hair cloak, his hands tied in front of him with a rope, is led away through a narrow stone gateway with a straight, flat lintel by two guards in brown tunics, seen from behind, while people turn their faces away. No blood, no weapons. Medium-wide view.",
  "The old man lifts his head and looks back once; the guards hold his arms." + SHUT + HOLD + FROZEN)
S('N52b', "Close view of {CAIAPHAS}, in the middle and one of the {COUNCIL}, on each side of him, seated, their faces turned to stone, one gripping his own robe with his hand. {THREE}. {CHBG}.",
  "The middle man's eyes narrow; the hand grips the robe harder. Exactly three men from beginning to end." + SHUT + EYES + FROZEN)
R(53, 's03e03e', 'A32a')
S('N54a', "In {CHALL}: about ten {COUNCIL}, have half risen from the stone bench, leaning forward with clenched teeth and clenched, empty fists, their faces dark with rage, all looking to the left. {NOWRITE}. Medium-wide view.",
  "They lean forward with clenched teeth and shaking fists; each stays in his place." + HOLD + FROZEN)
# ===== 7:55-60 the vision and the stoning
S('N55a', "Close view of {STEPHEN}, his face lifted, looking intently upward past the top of the picture with wonder and great peace; soft, clear light from above lies on his forehead and cheeks. {ONE}. {CHBG}. {NOHALO}. Head and shoulders.",
  "He looks upward without blinking and breathes in slowly; the light stays exactly as it is painted. He never lowers or throws back his head." + E1 + SHUT + EYES + SM + FROZEN)
S('N55b', "Seen from below through a wide opening in dark, heavy clouds: heaven is filled with one deep, even, golden-white glory without any shape, and on the left side of that glory, some distance away and full length, stands {JESUS}, upright, his face turned down toward us with love, his open hands at his sides. {ONE}. The glory on the right beside him is only light: no figure, no face, no throne, no hand, no wings. No clouds touch him. Wide view.",
  "He stands still and looks down with a grave and kind face, his lips closed. The light beside him is only empty light and stays exactly as it is painted; no shape of any kind ever appears in it." + E1 + EYES + MANT + FROZEN)
S('N56a', "In {CHALL}: {STEPHEN}, stands in the middle and points upward with a stretched arm, his face full of joy; behind him the seated {COUNCIL}, stare at him in horror. {NOHALO}. Medium view.",
  "He speaks and keeps his arm pointed upward; the men behind him do not move." + LIPS + EYES + SM + FROZEN)
S('N57a', "In {CHALL}: about eight {COUNCIL}, press both hands over their ears and cry out with twisted faces; the first ones start forward toward the left. No weapons. Medium view.",
  "They press their hands to their ears and shake their heads a little; each stays in his place." + HOLD + FROZEN)
S('N57b', "In {CHALL}: a crowd of {COUNCIL}, seen from behind, has closed in from all sides round {STEPHEN}, whose calm, uplifted face is seen in the middle above their shoulders; hands grip his clay-red mantle. No weapons. {NOHALO}. Medium view.",
  "The hands pull at the mantle; his face stays calm and lifted." + SHUT + EYES + HOLD + FROZEN)
S('N58a', "Under a dull grey sky: {RAGERS}, about ten of them, drag {STEPHEN}, by both arms out through a tall, square city gate under one straight stone lintel, in a high wall of large pale limestone blocks, toward us. No weapons, no blood. {NOHALO}. Wide view.",
  "The men hold him by the arms and lean forward; he does not resist. All stay on the same spot." + SHUT + SM + HOLD + FROZEN)
S('N58b', "{OUTSIDE}. Three {RAGERS}, on the left throw down their heavy wool mantles in a heap on the ground at the feet of {SAUL_T}, who stands upright on the right with folded arms and looks past them. {FOUR}. {GRAVE}. Medium-wide view.",
  "The three men on the left let the mantles in their hands sink onto the heap on the ground; the man on the right stands with folded arms and does not move. Exactly four men from beginning to end." + SHUT + HOLD + FROZEN)
P('N58c', "Very close view of the ground outside a city wall: a heap of folded and crumpled wool mantles, brown, grey, dark blue, lies before the sandalled feet of a man in a long dark-grey tunic and a plum-brown mantle; only his feet and the hems are seen. No faces, no stones. Dull grey light.", 'T')
S('N58d', "Close view of the hands and forearms of several men in rough wool sleeves, each hand gripping a grey stone as large as a fist, held low at their sides, against a dull grey sky. {HANDS}. No blood.",
  "The hands tighten round the stones; no hand is raised and no stone is thrown." + FROZEN)
S('N59a', "{OUTSIDE}. {STEPHEN}, stands alone in the middle, bent a little, dusty, his mantle fallen from his shoulder, and lifts his face and both open hands to the sky in prayer; stones lie on the ground round him. In the near foreground, dark and out of focus, the backs of a few men. No blood, no wounds, no stone in the air. {NOHALO}. Medium-wide view.",
  "He speaks in prayer with his face lifted; the dark backs in the foreground stay still. No stone flies." + LIPS + EYES + FROZEN)
S('N60a', "{OUTBG}. {STEPHEN}, has sunk to both knees on the stony ground, his hands open before him, his dusty face lifted, his eyes shining with compassion, praying aloud. {ONE}. No blood, no wounds, no stone in the air. {NOHALO}. Close view from the waist up.",
  "He cries out in prayer, then his face grows quiet." + E1 + EYES + FROZEN)
S('N60b', "Close view of {SAUL_T}, watching something below him that is out of the picture, his face hard, but his eyes caught by it and unable to look away. {ONE}. {OUTBG}. Head and shoulders.",
  "He watches without moving; one muscle tightens in his cheek." + E1 + SHUT + EYES + FROZEN)
S('N60c', "{OUTSIDE}, now empty and quiet: far from us and small, {STEPHEN}, lies on his side on the ground as if asleep, his face peaceful, one hand under his cheek, his clay-red mantle over him like a blanket; one soft patch of clear light lies on the ground around him. {ONE}. No blood, no wounds. Very wide view.",
  "Nothing moves but a little dry grass in the foreground. He lies still as if asleep. The light stays exactly as it is painted." + E1, 'T')

NOTES = ["Text: Acts 7 complete, 60 verses, every word spoken, one beat per verse, cut from the BSB by program (pipeline/author.py). Speakers: N narrator, HP the high priest, ST Stephen (also everything he quotes, the words of God included, because he is the one who tells it).",
 "REUSED ART: Stephen retells Genesis, Exodus, David and the creation, so the verses 3-50 are carried mostly by pictures and clips that are already banked in earlier units. They are listed in \"reuse\" (id R<verse><letter>, the unit, its still, the chosen take and its clip) and cost nothing. Before assembly run `python pipeline/reuse.py episodes/s09e01e/episode.json`: it fetches them from the releases and writes out/s09e01e/episode.json, in which they have ordinary still and clip entries; lay the shots there.",
 "New still ids: N + verse + letter; clips are V-<still id>. Pictures without a clip are held with a slow move at assembly. Tags: T from the text, I inferred, D dramatized.",
 "New sheet: REF-SAUL-TARSUS (key SAUL_T; the text says only 'a young man named Saul', all else is I). Paul in Acts 9 and later must reuse this face; older stages are derived from it. REF-STEPHEN is made by s09e01d.",
 "Where Stephen's account differs from Genesis it is spoken as written and not harmonised: the appearing in Mesopotamia before Haran (7:2, new picture N02b at Ur), seventy-five persons (7:14, no count is shown), the tomb at Shechem that Abraham bought from the sons of Hamor (7:16; Genesis 33:19 tells of Jacob): shown are Shechem and weighed silver in unnamed hands.",
 "7:8 circumcision is not pictured beyond God's covenant and the newborn child. 7:19 no child is harmed in any picture. 7:43 Molech and Rephan are one small idol and a plain star shape, without explanation. 7:44 and 7:47 the tabernacle and Solomon's temple are plain views: the units of Exodus 25-40 and 1 Kings 6-8 design them in detail.",
 "7:55-56: the glory of God is formless light; Jesus stands at its right hand, which is the left side of the picture because he faces us. He is the one JESUS sheet in ordinary clothes.",
 "7:57-60: no stone is shown in flight, no blow, no wound, no blood; the dead man lies as if asleep, because the text says 'he fell asleep'. The council and the men with the stones are Jews, and so are Stephen, Saul and the whole church in Jerusalem: nothing marks one side as another people. Whether the witnesses acted by judgment or in a riot is not decided.",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "Heaven Open", "Acts 7", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 7, complete.", "The imagery is artistic interpretation."], d['style'])
E2J = json.load(open(f'episodes/{ID}/episode.json')); E2J['reuse'] = _reuse; json.dump(E2J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {r['v'] for r in _reuse} | {int(s['id'][1:3]) for s in E2J['stills'] if s['id'][0] == 'N'}; assert have == set(range(1, 61)), set(range(1, 61)) - have
print(len(_reuse), 'reused pictures from', len({r['unit'] for r in _reuse}), 'units,', sum(1 for r in _reuse if r['clip']), 'with a clip')
