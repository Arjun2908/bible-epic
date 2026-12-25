#!/usr/bin/env python3
"""Builds episodes/s03e04c/episode.json (selected passages of Leviticus 1-15). Run from the repo root. A paintings unit: no clips."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e04c'; a = L('s03e03c'); c = L('s03e03a'); t4 = L('s03e04a')      # the tent, its furniture and Aaron's holy garments: s03e04a, word for word
C = {k: a['characters'][k] for k in ['MOSES', 'AARON', 'NADAB', 'ABIHU']}
def CH(k, name, ref, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": "", "desc": desc}
LIN = "wearing an ankle-length long-sleeved tunic of plain white linen, a wide woven sash of blue, purple and scarlet, a close-wound, plain white linen headband cap, and bare feet"
for k in ['AARON_P', 'TABT', 'BRA', 'LAMP']: C[k] = {**t4['characters'][k], 'voice': ''}
CH('NADAB_P', 'Nadab in priestly linen', 'REF-NADAB-PRIEST', "Nadab, the eldest son of Aaron, a tall, heavy-shouldered Israelite man of about fifty with warm olive-brown skin, a broad, proud face with a rounded nose, thick black brows and warm dark brown eyes, thick wavy black hair with grey at the temples and a full, square black beard with two grey streaks, " + LIN)
CH('ABIHU_P', 'Abihu in priestly linen', 'REF-ABIHU-PRIEST', "Abihu, a son of Aaron, a slim Israelite man of about forty-five with warm olive-brown skin, a long, eager face with a rounded nose, high cheekbones and quick dark brown eyes, short curly dark-brown hair and a short, pointed dark-brown beard, " + LIN)
CH('ELEAZAR', 'Eleazar', 'REF-ELEAZAR', "Eleazar, the third son of Aaron, a sturdy, calm Israelite man of about forty with warm olive-brown skin, a square, open face with a rounded nose, straight dark brows and steady dark brown eyes, short, straight black hair and a full, evenly trimmed, round black beard, " + LIN)
CH('ITHAMAR', 'Ithamar', 'REF-ITHAMAR', "Ithamar, the youngest son of Aaron, a slight Israelite man of about thirty-two with warm olive-brown skin, a round, gentle face with a small rounded nose, soft brows and large dark brown eyes, curly dark-brown hair and a short, thin dark-brown beard, " + LIN)
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'HEBREWS', 'ELDERS', 'IMAGINED', 'NOWRITE', 'NOBLOOD', 'CROWD', 'FORMLESS', 'NOPEOPLE', 'EVERYDAY', 'POORMAN', 'POORWOMAN', 'MANA', 'MANB']}
B['SHEETBG'] = c['blocks'].get('SHEETBG', "The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other people anywhere")
B['EMPTY'] = a['blocks']['EMPTY']
B.update({
 "TENTM": "the Tent of Meeting, one long, box-shaped, flat-roofed tent with straight sides, wholly covered with plain brown leather hides, its narrow front closed by one curtain woven in blue, purple and scarlet",
 "COURT": "a long, rectangular court of bare, trodden earth, fenced all round by one straight wall of plain white linen hangings a little higher than a man on evenly spaced slender posts",
 "BASIN": "a wide, round basin of polished bronze on a bronze stand, filled with clear water",
 "GLORY": "a dense, towering cloud filled from within with clear, golden-white fire and light",
 "CAMPT": "a wide camp of many low brown, cream and grey wool tents on a stony desert plain, bare red-brown mountains behind",
 "COURTBG": "Behind there is only a plain wall of white linen hangings, out of focus",
 "TENTBG": "Behind there is only a plain brown tent cloth, out of focus",
 "CENSER": "a shallow bronze fire pan with a straight handle, with glowing coals and smoking incense in it",
 "PRIESTL": "a bearded Israelite priest of about forty in an ankle-length white linen tunic with a woven sash of blue, purple and scarlet and a plain white linen cap",
 "SICKM": "an Israelite man of about forty-five with warm olive-brown skin, thin and tired, in a torn, dusty, grey-brown wool tunic, with long, loose, uncombed dark hair",
 "CLEANM": "the same Israelite man of about forty-five, thin, in a clean, plain cream wool tunic, his head quite bald, his chin, cheeks and upper lip completely smooth and beardless, no beard, no moustache, no stubble, his skin whole and healthy",
 "MOTHER": "an Israelite mother of about twenty-five with warm olive-brown skin and dark eyes, in an ankle-length dull-red wool dress with a cream linen head scarf",
 "NOGORE": "No blood, no wound, no knife; the animal is alive and unhurt",
})
VO = {"G": "bm_george -2", "MO": "bm_daniel -1", "AA": "bm_lewis"}
V = 'LEV'; P_ = [(V, 1, 1, 9), (V, 2, 1, 3), (V, 2, 13, 13), (V, 5, 5, 7), (V, 5, 11, 13), (V, 6, 1, 7), (V, 6, 12, 13), (V, 8, 1, 13), (V, 8, 33, 36), (V, 9, 1, 1), (V, 9, 5, 8), (V, 9, 22, 24),
      (V, 10, 1, 7), (V, 10, 8, 11), (V, 11, 1, 3), (V, 11, 44, 45), (V, 11, 47, 47), (V, 12, 6, 8), (V, 13, 45, 46), (V, 14, 1, 9)]
MO_V = {(8, 5), (8, 33), (8, 34), (8, 35), (9, 6), (9, 7), (10, 3), (10, 4), (10, 6), (10, 7)}
SP = {(V, ch, v): ('MO' if (ch, v) in MO_V else 'G') for _, ch, x, y in P_ for v in range(x, y + 1)}
for p in P_:      # each passage on its own; the ones that begin in the middle of a speech are given to its speaker
    author.beats([p], SP)
MID = {(6, 12), (6, 13), (8, 33), (8, 34), (8, 35), (11, 44), (11, 45), (11, 47), (12, 6), (12, 7), (12, 8), (13, 45), (13, 46), (2, 13), (5, 5), (5, 6), (5, 7), (5, 11), (5, 12), (5, 13)}
for b in author._beats:
    k = (b['ref']['ch'], b['ref']['v'][0])
    if k in MID:
        for s in b['segs']: s['sp'] = 'MO' if k[0] == 8 else 'G'
def P(i, prompt, tag='T'): S(i, prompt, '', tag)      # paintings unit: no clips at all

REF('REF-NADAB-PRIEST', "Character reference sheet of the same man in new clothes, {NADAB_P}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.", ['NADAB'])
REF('REF-ABIHU-PRIEST', "Character reference sheet of the same man in new clothes, {ABIHU_P}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.", ['ABIHU'])
REF('REF-ELEAZAR', "Character reference sheet of {ELEAZAR}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.")
REF('REF-ITHAMAR', "Character reference sheet of {ITHAMAR}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.")

# ===== A: Leviticus 1, the burnt offering
P('A01a', "{TABT}. First light of morning; over the tent rests {GLORY}. Before the curtain of the tent, very small and alone, stands an old man in a grey mantle, looking up. {ONE}. {FORMLESS}. Very wide view.")
P('A01b', "Close view of {MOSES}, listening with his whole face, warm golden light falling on him from the right. {ONE}. {COURTBG}. {NOHALO}.")
P('A02a', "On the plain before {CAMPT}: {MOSES}, stands on a low rock and speaks to {CROWD}, who sit and stand round him and listen. {NOWRITE}. Wide view.")
P('A02b', "In a sheepfold of rough field stones {MANA}, runs his hand over the back of a strong, spotless white ram and looks at it from all sides, choosing the best. {ONE}. {NOGORE}. Medium view.", 'I')
P('A03a', "{MANA}, leads one big, strong, flawless young red-brown bull on a rope through the open entrance of the white linen fence toward {BRA}, which stands in the middle of the court. {NOGORE}. Wide view.")
P('A04a', "Close view: a man's brown, work-worn hand lies flat and heavy between the short horns of a young red-brown bull, on its broad forehead; the animal looks out quietly with one dark eye. {HANDS}: exactly one hand. {NOGORE}.")
P('A04b', "Close view of {MANA}, his eyes shut, his lips pressed together, one hand resting on the neck of a red-brown bull beside him. {ONE}. {COURTBG}. {NOGORE}.")
P('A05a', "Before {BRA}, three priests in white linen tunics stand side by side, seen from behind, each holding a plain bronze bowl in both hands. {THREE}. {NOBLOOD}. {COURTBG}. Medium view.")
P('A07a', "Two priests in white linen lay split acacia logs crosswise on the grate of {BRA}, one of them blowing into the first small flames. {TWO}. {COURTBG}. Medium view.")
P('A08a', "Close view of split acacia logs piled crosswise in high, clear, orange flames on a bronze grate, a dark bronze horn at the corner in front. {NOPEOPLE}. {NOBLOOD}.")
P('A09a', "Seen from outside the white linen fence at evening: one straight, pale column of smoke rises from {BRA}, into a still, violet and gold sky. {NOPEOPLE}. Very wide view.")
P('A09b', "Close view of {MANA}, looking up after the rising smoke with wet, relieved eyes. {ONE}. Behind him only evening sky.", 'I')
# ===== B: Leviticus 2, the grain offering
P('B01a', "Close view: a woman's brown hands pour golden olive oil in a thin stream from a small clay jug onto a heap of fine, pale flour in a wooden bowl; a small heap of white frankincense grains lies beside it. {HANDS}: exactly two hands. {NOWRITE}.")
P('B02a', "{ELEAZAR}, takes one handful of flour out of a wooden bowl that {POORWOMAN}, holds out to him with both hands; behind them the corner of {BRA}, with a small, clear fire. {TWO}. {COURTBG}. Medium view.")
P('B03a', "In the court beside {BRA}: {AARON_P}, {ELEAZAR}, and {ITHAMAR}, sit on the ground round a cloth and eat flat, thin, unleavened loaves. {THREE}. {COURTBG}. {NOHALO}. Medium view.")
P('B13a', "Very close view: coarse white salt falls glittering from a man's brown fingers onto a round, flat, golden-brown cake of grain on a bronze plate. {HANDS}: exactly one hand. Dark background.")
# ===== C: Leviticus 5, the poor man's offering
P('C05a', "In the court {MANB}, kneels before {ELEAZAR}, and confesses, one hand on his chest, his eyes on the ground; the priest bends toward him and listens gravely. {TWO}. {COURTBG}. Medium view.")
P('C06a', "{MANB}, carries one small white lamb on his shoulders through the entrance of the white linen fence, his face earnest. {ONE}. {NOGORE}. Morning light. Medium view.")
P('C07a', "{POORMAN}, holds a small basket of woven reeds against his chest, in which two live grey-brown turtledoves sit side by side, exactly two birds; he walks past a flock of sheep that does not belong to him. {ONE}. {NOGORE}. Medium view.")
P('C11a', "Inside a small, patched, dark tent {POORMAN}, and {POORWOMAN}, sweep the last fine flour out of the bottom of a big clay jar into a small bowl. {TWO}. One small clay lamp. Medium view.", 'I')
P('C11b', "Close view: two rough, cracked, brown hands hold a small, plain wooden bowl of dry, pale flour; no oil, nothing else in it. {HANDS}: exactly two hands. {TENTBG}.")
P('C12a', "{POORMAN}, holds out a small wooden bowl of flour with lowered eyes to {ITHAMAR}, who takes it from him with both hands, as carefully as if it were a treasure. {TWO}. {COURTBG}. Medium view.")
P('C13a', "Close view of {POORMAN}, his hollow face lifted, tears in his eyes and a first, unbelieving smile: he is forgiven. {ONE}. {COURTBG}. {NOHALO}.")
# ===== D: Leviticus 6, giving back; the fire that does not go out
P('D01a', "Night: {TENTM}, seen from the side, lies dark in its court, and over it stands {GLORY}, throwing its light on the white linen fence. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('D02a', "At dusk between two tents {MANB}, spreads his empty hands and shakes his head at an older neighbour in a grey robe, who asks him for something; behind his own back, half hidden under his cloak, stands a bulging leather bag. {TWO}. Medium view.")
P('D03a', "On a stony path {MANB}, bends down, looks quickly over his shoulder and picks up a lost silver bracelet out of the dust. {ONE}. No one else in sight. Medium view.")
P('D04a', "Night in a tent: {MANB}, sits sleepless on his mat, his chin on his fists, and stares at a leather bag that stands before him in the light of one small clay lamp. {ONE}. Medium view.", 'I')
P('D05a', "Close view: a man's hands set a leather bag of silver pieces into the open hands of an old man, and lay five more small pieces of silver on top. {HANDS}: exactly four hands. {NOWRITE}.")
P('D05b', "In front of a tent in clear morning light {MANB}, stands with bowed head before the older neighbour in a grey robe, who holds the returned leather bag in one arm and lays his other hand on the younger man's shoulder. {TWO}. Medium view.", 'I')
P('D06a', "{MANB}, leads one strong, white, horned ram on a rope across the open court toward {ELEAZAR}, who waits beside {BRA}. {TWO}. {NOGORE}. Wide view.")
P('D07a', "Close view of {MANB}, breathing out with closed eyes, all the weight gone from his face, warm firelight on his cheek. {ONE}. {COURTBG}. {NOHALO}.", 'I')
P('D12a', "Before dawn {ITHAMAR}, lays fresh logs on the glowing embers of {BRA}, sparks flying up round his arms. {ONE}. The court still dark and blue. Medium view.")
P('D13a', "Deep night over {CAMPT}: in the middle of all the dark tents, in its white linen court, burns one single small, clear, steady fire. {NOPEOPLE}. Very wide view from a hill.")
# ===== E: Leviticus 8, Aaron and his sons
P('E01a', "On a clean linen cloth on the ground lie in order: a folded robe of plain blue cloth, a folded, many-coloured woven garment, a white linen turban, a horn flask of oil and a flat basket of unleavened bread. {NOPEOPLE}. {NOWRITE}. {COURTBG}. Close view from above.")
P('E03a', "{CROWD}, thousands of them, stream together out of a camp of low cloth tents toward {TABT}. Very wide view from a height.")
P('E05a', "{MOSES}, stands before the curtain of {TENTM}, with one lifted hand and speaks to the packed crowd, seen from behind in the foreground. Wide view.")
P('E06a', "{MOSES}, pours clear water from a bronze jug over the open hands of {AARON}, who bows before him; beside them stands {BASIN}. {TWO}. {COURTBG}. Medium view.")
P('E06b', "Close view: clear water runs over an old man's hands into a wide basin of polished bronze and throws rings of light. {HANDS}: exactly two hands.")
P('E07a', "{MOSES}, stands behind {AARON}, who now wears an ankle-length robe of plain, solid blue cloth with small golden bells along its hem, and ties a woven waistband of gold, blue, purple and scarlet round him. {TWO}. {COURTBG}. {NOHALO}. Medium view.")
P('E08a', "Close view: an old man's sinewy brown hands fasten a small, square breastpiece with exactly twelve coloured gemstones in four rows of three, on two gold chains, on the chest of a man in a many-coloured woven garment. {HANDS}: exactly two hands. {NOWRITE}: the stones are smooth.")
P('E09a', "Close view of {AARON_P}, his eyes lowered, deeply moved, while two sinewy old hands set the white turban with the small, smooth gold plate on his head. Exactly one face. {COURTBG}. {NOWRITE}. {NOHALO}.")
P('E10a', "Inside a high, narrow, dim, golden room with walls of gold-covered boards {MOSES}, touches the wall with one oil-wet finger; on the left stands one golden lampstand with seven small flames. {ONE}. {NOWRITE}. Medium-wide view.")
P('E11a', "{MOSES}, flings a few shining drops of oil from his fingertips over {BRA}. {ONE}. {COURTBG}. {NOBLOOD}. Medium view.")
P('E12a', "{MOSES}, holds a ram's horn high and pours clear, golden oil in a thin stream over the bowed, bareheaded white hair of {AARON_P}, whose turban lies in his own hands; the oil runs down his beard. {TWO}. {COURTBG}. {NOHALO}. Medium-close view.")
P('E13a', "In a row before the white linen fence stand {NADAB_P}, {ABIHU_P}, {ELEAZAR}, and {ITHAMAR}, newly clothed, solemn, their hands at their sides. {FOUR}. {NOHALO}. Medium view.")
P('E33a', "Evening at the curtain of {TENTM}: {AARON_P}, {ELEAZAR}, {ITHAMAR}, {NADAB_P}, and {ABIHU_P}, sit on the ground before it in the last light, silent, keeping watch. Exactly five people. {NOHALO}. Wide view.")
P('E35a', "Night, the same court under countless stars: five men in white linen and blue, small, sit awake round a little fire before the dark curtain of {TENTM}. Exactly five people. Very wide view.")
P('E36a', "Close view of {AARON_P}, awake in the first grey light, looking toward the curtain with reverence and a little fear. {ONE}. {COURTBG}. {NOHALO}.", 'I')
# ===== F: Leviticus 9, the glory
P('F01a', "{MOSES}, stands in the court and beckons with one arm to {AARON_P}, who comes toward him with his four sons in white linen tunics, and behind them come five {ELDERS}. Clear morning light. Wide view.")
P('F05a', "The whole court before {TENTM}, is filled with {CROWD}, standing close together in complete silence, an ox, a ram and a goat among them held on ropes. {NOGORE}. Very wide view from above.")
P('F06a', "Close view of {MOSES}, speaking with shining eyes, one hand stretched toward the tent outside the picture. {ONE}. {COURTBG}. {NOHALO}.")
P('F07a', "{MOSES}, on the left, points to {BRA}, and looks at {AARON_P}, on the right, who stands hesitating with his hand on his heart. {TWO}. {COURTBG}. Medium view.")
P('F08a', "{AARON_P}, seen from behind, goes alone with slow steps across the empty ground toward {BRA}, on which a fire is laid but does not yet burn. {ONE}. {COURTBG}. Wide view.")
P('F22a', "{AARON_P}, stands raised before {BRA}, and lifts both his open hands high over a great crowd with bowed heads, seen from behind. {NOHALO}. Wide view.")
P('F22b', "Close view of {AARON_P}, blessing, both open hands lifted beside his face, full of tenderness. {ONE}. Pale morning sky behind. {NOHALO}.")
P('F23a', "{MOSES}, and {AARON_P}, come out side by side through the parted curtain of {TENTM}, and over them and the whole tent swells {GLORY}. {TWO}. {FORMLESS}. Wide view from below.")
P('F24a', "Out of the front of {TENTM}, shoots one broad, level stream of clear, white-golden fire across the court onto {BRA}, where it blazes up high. {NOPEOPLE}. {FORMLESS}. {NOBLOOD}. Very wide view.")
P('F24b', "{CROWD}, by the hundred, have fallen on their faces on the ground in the white-golden light of a great fire outside the picture on the right, some with a cry of joy on their lips. Wide view.")
# ===== G: Leviticus 10, Nadab and Abihu
P('G01a', "In the dim court at evening {NADAB_P}, and {ABIHU_P}, side by side, go toward the curtain of {TENTM}, each holding {CENSER}. {TWO}. Medium-wide view.")
P('G01b', "Close view: a hand scatters pale grains of incense on glowing coals in a shallow bronze fire pan, thick grey smoke curls up. {HANDS}: exactly one hand. Dark background.")
P('G02a', "A dazzling, white-golden blaze bursts out of the parted curtain of {TENTM}, and fills the whole front of the tent; before it, very small, stand the black outlines of two men with their arms flung before their faces. {TWO}. {FORMLESS}. Very wide view.")
P('G02b', "On the bare earth before the closed, unhurt curtain two shallow bronze fire pans lie overturned, scattered coals going out and a last thread of smoke. {NOPEOPLE}. Close view.")
P('G03a', "Close view of {AARON_P}, silent, his lips pressed shut, his eyes full of tears that he does not let fall. {ONE}. {COURTBG}. {NOHALO}.")
P('G03b', "{MOSES}, on the left, speaks softly and earnestly to {AARON_P}, on the right, who stands like stone and says nothing. {TWO}. {COURTBG}. {NOHALO}. Medium view.")
P('G04a', "{MOSES}, stands in the court and beckons two men in brown wool tunics, a grey-bearded one and a black-bearded one, who come running and stop, shaken. {THREE}. {COURTBG}. Medium-wide view.")
P('G05a', "At dusk, far away and small, seen from behind, four men in brown wool tunics, two and two, carry away on two plain litters two still men in white linen tunics, their faces turned away, out between the last tents toward the empty desert. {NOBLOOD}. Very wide view.")
P('G06a', "{AARON_P}, {ELEAZAR}, and {ITHAMAR}, stand close together before the curtain of {TENTM}, upright, their garments whole, their faces rigid with grief. {THREE}. {NOHALO}. Medium view.")
P('G06b', "Between the tents of {CAMPT}, {HEBREWS}, sit on the ground and mourn, some with their faces in their hands, women holding one another. Evening. Wide view.")
P('G08a', "{AARON_P}, stands alone before the curtain of {TENTM}, his head lifted, listening; soft golden light falls on him from {GLORY}, above. {ONE}. {FORMLESS}. Medium-wide view.")
P('G09a', "Close view: an old hand coming from a blue sleeve pushes a full clay cup of dark wine away across a wooden board. {HANDS}: exactly one hand. {TENTBG}.")
P('G11a', "In the shade of a tent wall {AARON_P}, sits and teaches a half circle of {HEBREWS}, old and young, who listen closely. {NOWRITE}. {NOHALO}. Medium-wide view.")
# ===== H: Leviticus 11, clean and unclean, be holy
P('H01a', "{MOSES}, and {AARON_P}, stand side by side before {TENTM}, their faces lifted to {GLORY}, over it. {TWO}. {FORMLESS}. Wide view.")
P('H02a', "On a stony slope with thin green grass graze side by side red-brown cattle, white sheep and black goats, in the first sunlight. {NOPEOPLE}. {NOGORE}. Wide view.")
P('H03a', "Close view, low: the split hooves of a grazing goat and of an ox beside it on stony ground, green blades between them. {NOPEOPLE}. {NOGORE}.")
P('H44a', "{EMPTY}. A bare, red-brown mountain range in the desert under one immense, clear, golden-white morning radiance. {FORMLESS}. No sun disc. Very wide view.")
P('H44b', "At a spring in the desert {HEBREWS}, a father, a mother and two children, wash their faces, hands and arms in clear water and look up with bright, clean faces. {FOUR}. Everyone is fully dressed. Morning light. Medium view.", 'I')
P('H45a', "Remembered: {CROWD}, thousands of them with loaded donkeys and flocks, walk away from the far, pale houses of Egypt in the first light, seen from behind. No pyramids. {NOWRITE}. Very wide view.")
P('H47a', "{ELEAZAR}, crouches beside a boy of ten and shows him, with one outstretched finger, a white sheep on the left and a brown camel on the right. {TWO}. {NOGORE}. Medium-wide view.", 'I')
# ===== I: Leviticus 12, the mother's offering
P('I06a', "{MOTHER}, with a sleeping newborn in linen on her arm, comes to the entrance of the white linen fence, her husband beside her leading a small white lamb. Exactly three people with the baby. {NOGORE}. Medium-wide view.")
P('I07a', "{ELEAZAR}, stands before {MOTHER}, at the entrance and lifts one hand in blessing over her bowed head; the newborn sleeps on her arm. Exactly three people with the baby. {COURTBG}. {NOHALO}. Medium view.")
P('I08a', "{POORWOMAN}, but younger, about twenty-five, a newborn bound to her breast in a patched cloth, holds out a small reed cage with exactly two live grey turtledoves. Exactly two people with the baby. {NOGORE}. {COURTBG}. Medium view.")
P('I08b', "Close view: two grey turtledoves sit close side by side in a small cage of reeds in warm light. Exactly two birds. {NOPEOPLE}. {NOGORE}.")
# ===== J: Leviticus 13, outside the camp
P('J45a', "{SICKM}, stands far off among stones at the edge of the camp, holds a fold of his torn garment over his mouth and calls out in warning, one hand lifted to keep others away. {ONE}. {NOBLOOD}. Medium view.")
P('J45b', "On the path before the tents a mother pulls her two children back and turns them away, while far behind, small, a man in torn clothes stands still. Exactly four people. {NOSMILE}. Medium view.")
P('J46a', "Dusk: {SICKM}, seen from behind, sits all alone before a small, torn shelter of rags on a bare hill and looks at the many warm lights of {CAMPT}, far below. {ONE}. Very wide view.")
# ===== K: Leviticus 14, the day of cleansing
P('K03a', "Outside the camp {ELEAZAR}, comes over the stony ground to {SICKM}, bends forward and looks closely at the bare, healed forearm that the man stretches out to him. {TWO}. {NOBLOOD}. Medium view.")
P('K03b', "Close view: a stretched-out brown forearm with clean, smooth, whole skin, and two fingers of a priest in a white linen sleeve that just touch it. {HANDS}. {NOBLOOD}.")
P('K04a', "Close view on a flat stone: a reed cage with exactly two small, live brown birds, a short stick of reddish cedar wood, a hank of bright scarlet yarn and a green bunch of hyssop. {NOPEOPLE}. {NOWRITE}.")
P('K05a', "Close view: a priest's hand in a white linen sleeve pours clear spring water from a jug into a plain clay bowl. {HANDS}: exactly one hand. {NOBLOOD}.")
P('K07a', "{ELEAZAR}, swings a green bunch of hyssop tied with scarlet yarn, and bright drops of water fly through the light over {SICKM}, who kneels before him with closed eyes. {TWO}. {NOBLOOD}. Medium view.")
P('K07b', "A small brown bird flies up out of two open hands into a wide, clear morning sky over an open field. Exactly one bird. {HANDS}: exactly two hands.")
P('K07c', "{EMPTY}. One single small bird, high and free, flies over a wide, open, sunlit desert plain with spring flowers. Exactly one bird. Very wide view.")
P('K08a', "Close view of {CLEANM}, who has bent over a spring and lifts his wet, smooth-shaven face out of his two hands, laughing and weeping at once. {ONE}. He wears his tunic. Bright drops. {NOBLOOD}.")
P('K08b', "{CLEANM}, walks between the first tents into the camp, and his wife and two children run toward him with open arms. {FOUR}. Warm morning light. Medium-wide view.", 'I')
P('K09a', "Evening of the seventh day: {CLEANM}, sits before his own tent in the last sunlight, his wife beside him, two children leaning on his knees, all quiet and content. {FOUR}. Medium view.", 'I')
B['NOSMILE'] = "Nobody smiles"

NOTES = [
 "New sheets: REF-NADAB-PRIEST, REF-ABIHU-PRIEST (derived from the sheets of Exodus 24), REF-ELEAZAR and REF-ITHAMAR (keys NADAB_P, ABIHU_P, ELEAZAR, ITHAMAR; Leviticus 16 and Numbers reuse Eleazar and Ithamar).",
 "Text: selected, connected passages of Leviticus 1-15, every verse whole, cut from the BSB by program (pipeline/author.py): 1:1-9; 2:1-3, 13; 5:5-7, 11-13; 6:1-7, 12-13; 8:1-13, 33-36; 9:1, 5-8, 22-24; 10:1-11; 11:1-3, 44-45, 47; 12:6-8; 13:45-46; 14:1-9.",
 "Left out: 1:10-17 (flock and birds), 2:4-12, 14-16, chapters 3 and 4 (peace and sin offering), 5:1-4, 8-10, 14-19, 6:8-11, 14-30, chapter 7, 8:14-32 (the offerings of the ordination), 9:2-4, 9-21, 10:12-20, 11:4-43 and 46 (the lists of animals), 12:1-5, 13:1-44 and 47-59, 14:10-57, chapter 15. Nothing left out changes the meaning of what is spoken; the laws of the peace, sin and guilt offerings are only touched.",
 "Speakers: N narrator, G the LORD (voice of season 3), MO Moses. 6:12, 8:33, 11:44, 12:6 and 13:45 begin in the middle of a speech and are given to its speaker.",
 "Paintings unit: no clips. Still ids: A = chapter 1, B = 2, C = 5, D = 6, E = 8, F = 9, G = 10, H = 11, I = 12, J = 13, K = 14, then verse and letter. Tags: T from the text, I inferred.",
 "The sacrifices are spoken in full; the pictures show the animal alive, the laying on of the hand, the bowls, the fire and the smoke, no killing and no blood (series rule: no gore). 10:2 is a blaze of light before two far outlines and then two fallen fire pans; 10:5 the two, still in their tunics, are far away.",
 "The tent, the altar and Aaron's holy garments are the sheets and texts of s03e04a (keys TABT, BRA, AARON_P), after Exodus 26-28; the inscription 'HOLY TO THE LORD' and the names on the stones are not painted, because the series paints no writing. Aaron's sons wear tunic, sash and headband (28:40). Moses' shining face (Exodus 34:29-35) is not shown here: Leviticus does not speak of it.",
 "5:7, 5:11 and 12:8 (two turtledoves, a little flour) let the poor come too: they are given room because Luke 2:24 takes up 12:8. 'Skin disease' (13:45, 14:2) is not equated with a modern illness, and no sores are painted; the man of chapters 13 and 14 is one figure (I).",
 "The glory of the LORD and the fire from His presence are cloud, light and fire, never a figure.",
]
finish(ID, "Be Holy", "Leviticus 1-14, selected", C, B, VO, NOTES, ["Every spoken word is Scripture: whole verses from Leviticus 1, 2, 5, 6 and 8 to 14.", "The imagery is artistic interpretation."], a['style'], takes=2)
