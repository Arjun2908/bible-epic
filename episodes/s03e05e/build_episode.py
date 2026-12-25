#!/usr/bin/env python3
"""Builds episodes/s03e05e/episode.json (Numbers 21-26, condensed). Run from the repo root. Lite unit: 720p clips. Shared people and blocks are read word for word from s03e05c and s03e05d."""
import sys, os, json; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's03e05e'; w = L('s03e05c'); d = L('s03e05d')
C = {k: w['characters'][k] for k in ['MOSES', 'JOSHUA', 'CALEB']}; C['ELEAZAR_H'] = d['characters']['ELEAZAR_H']
F = json.load(open('episodes/s03e05g/cast.json')); F = F.get('characters', F)      # Numbers 21-26 is the fortieth year: the old Moses and Joshua of s03e05g, the old Caleb of Joshua 14
C['MOSES'] = F['MOSES_120']; C['JOSHUA'] = F['JOSHUA_70']
C['CALEB'] = next(L(u)['characters']['CALEB_85'] for u in sorted(os.listdir('episodes')) if os.path.exists(f'episodes/{u}/episode.json') and 'CALEB_85' in L(u)['characters'])
C['BALAAM'] = {"name": "Balaam son of Beor", "ref": "refs/REF-BALAAM.jpg", "voice": "bm_fable",
  "desc": "Balaam son of Beor, a famous seer from the Euphrates, about sixty, tall and stooping, with light olive skin, a long, narrow, heavy-lidded face with a big hooked nose, deep folds beside his mouth and restless pale-brown eyes, a bald forehead with long, oiled, dark-grey hair behind and a long, two-pointed grey beard, wearing an ankle-length robe of dull purple-brown wool with a fringed hem, a fringed saffron-yellow shawl over one shoulder and leather sandals"}
C['BALAK'] = {"name": "Balak king of Moab", "ref": "refs/REF-BALAK.jpg", "voice": "am_onyx -2",
  "desc": "Balak son of Zippor, king of Moab, a broad, short-necked man of about forty-five with reddish-brown skin, a wide, nervous face with a flat nose, full lips and dark, quick eyes, thick black hair to his collar held by a plain bronze band round his forehead and a dense, square-cut black beard, wearing an ankle-length wrapped robe of deep green wool with a broad ochre fringe, bronze arm rings and leather sandals"}
C['PHINEHAS'] = {"name": "Phinehas son of Eleazar", "ref": "refs/REF-PHINEHAS-ELEAZAR.jpg", "voice": "",
  "desc": "Phinehas, the son of Eleazar the priest, a lean, tall young man of about twenty-five with warm olive-brown skin, a square face with a rounded nose, straight dark brows and burning dark brown eyes, short, straight black hair and a short, thin black beard, wearing an ankle-length long-sleeved tunic of plain white linen, a wide woven sash of blue, purple and scarlet, a close-wound, plain white linen headband cap, and bare feet"}
B = {k: d['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'HEBREWS', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'SHEETBG', 'NOSMILE', 'TENTM', 'LEADERS', 'MEN', 'CAMP', 'CAMPBG', 'PLAINBG', 'GRAVE', 'TENTBG']}
B.update({
 "SNAKE": "slender, sand-brown desert vipers with flat, triangular heads",
 "BSNAKE": "one single snake of shining, hammered bronze, coiled once round the top of one tall, straight, plain wooden pole, its head lifted; the pole has no crossbeam",
 "PRINCES": "princes of Moab, bearded men between forty and sixty with reddish-brown skin, in ankle-length wrapped robes of dark red, brown and ochre wool with fringed hems and bronze arm rings",
 "AMOR": "Amorite warriors, bearded men in knee-length tunics of dark-blue and brown wool with round bronze caps, bronze-headed spears and round hide shields",
 "ISW": "Israelite fighting men, bearded men in knee-length wool tunics of cream, brown and grey with bronze-headed spears and round hide shields, without helmets and without armour",
 "DONKEY": "one grey-brown female donkey with a pale muzzle, long ears, a plain woven saddle cloth and a rope halter",
 "SERV": "two young, short-bearded servants in plain, undyed knee-length tunics, on foot",
 "ANGELS1": "the angel of the LORD, a very tall, grave, clean-shaven man without age with short dark hair, in a long, plain, softly shining white robe, without wings and without a halo, holding one long, straight, drawn bronze sword upright in his right hand",
 "VINE": "a narrow lane between two green vineyards with a waist-high wall of rough field stones on the left and another on the right",
 "HEIGHT": "on a bare, rocky, wind-swept mountain top high above a wide river plain",
 "PLAINM": "the plains of Moab, a wide, flat, green and tan river plain with palm trees along the Jordan, blue hills far behind",
 "ALTARS": "exactly seven simple altars of rough, unhewn field stones side by side in one straight row, seven in all, on each a small, quiet fire with thin smoke",
 "TRIBES": "the camp of Israel far below: hundreds and hundreds of low cream and brown tents in straight, ordered rows on a green plain, in four great groups round one small, open space with one single brown tent in the middle",
 "ROCKB": "Behind there is only bare, brown rock and a wide sky, out of focus",
})
VO = {"PE": "am_echo", "MO": "bm_daniel -1", "G": "bm_george -2", "ME": "am_eric", "BK": "am_onyx -2", "BM": "bm_fable", "DO": "af_sarah -1", "AN": "am_michael -1", "PR": "am_liam"}
A = lambda c, v, s: (('NUM', c, v), s)
SP = dict([A(21, 5, 'PE'), A(21, 7, 'PE'), A(21, 8, 'G'), A(21, 22, 'ME'), A(21, 34, 'G'), A(22, 4, 'PR'), A(22, 5, 'BK'), A(22, 6, 'BK'), A(22, 8, 'BM'), A(22, 12, 'G'), A(22, 13, 'BM'), A(22, 16, 'PR'), A(22, 17, 'PR'), A(22, 18, 'BM'), A(22, 20, 'G'),
  A(22, 28, 'DO'), A(22, 29, 'BM'), A(22, 30, ['DO', 'BM']), A(22, 32, 'AN'), A(22, 33, 'AN'), A(22, 34, 'BM'), A(22, 35, 'AN'), A(22, 37, 'BK'), A(22, 38, 'BM'), A(23, 1, 'BM'), A(23, 7, 'BM'), A(23, 8, 'BM'), A(23, 9, 'BM'), A(23, 10, 'BM'), A(23, 11, 'BK'), A(23, 12, 'BM'),
  *[A(23, v, 'BM') for v in range(18, 24)], A(23, 25, 'BK'), A(23, 26, 'BM'), A(24, 5, 'BM'), A(24, 6, 'BM'), A(24, 9, 'BM'), A(24, 10, 'BK'), A(24, 11, 'BK'), A(24, 15, 'BM'), A(24, 16, 'BM'), A(24, 17, 'BM'), A(25, 11, 'G'), A(25, 12, 'G'), A(26, 2, 'G')])
n = 0
def say(ch, x, y):      # whole verses; a verse taken out of the middle of a speech keeps its speaker although its quotation marks stand in verses that are left out
    global n
    who_open = {(23, 9), (23, 10), (23, 8), (24, 5), (24, 6), (24, 9), (24, 11), (22, 6), (22, 17), (22, 33), (24, 16), (24, 17), (25, 12), (23, 19), (23, 20), (23, 21), (23, 22), (23, 23)}
    for v in range(x, y + 1):
        t = bsb.verse('NUM', ch, v); who = SP.get(('NUM', ch, v)); inq = (ch, v) in who_open; q = 0; segs = []
        for part in re.split('([“”])', t):
            if part == '“': inq = True
            elif part == '”': inq = False; q += 1
            elif part.strip():
                if inq: assert who, (ch, v, part)
                segs.append({"sp": 'N' if not inq else who if isinstance(who, str) else who[min(q, len(who) - 1)], "text": part.strip()}); n += len(part.split())
        author._beats.append({"id": f"bnum{ch}_{v:02d}", "ref": {"book": 'NUM', "ch": ch, "v": [v, v]}, "segs": segs})
for a in [(21, 4, 9), (21, 21, 24), (22, 1, 8), (22, 12, 13), (22, 15, 15), (22, 18, 18), (22, 20, 35), (22, 41, 41), (23, 1, 2), (23, 7, 12), (23, 19, 21), (24, 1, 2), (24, 5, 6), (24, 9, 11), (24, 15, 15), (24, 17, 17), (24, 25, 25), (25, 1, 1), (25, 3, 3), (25, 6, 9), (25, 11, 11), (26, 1, 2), (26, 51, 51), (26, 64, 65)]: say(*a)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people', 6: 'six people', 7: 'seven people'}
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model from beginning to end
    end = '' if motion == '' else (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + FROZEN
    S(i, prompt, motion + end if motion else '', tag)
FACE = " Nobody smiles and no teeth show."

for k, r in [('BALAAM', 'REF-BALAAM'), ('BALAK', 'REF-BALAK'), ('PHINEHAS', 'REF-PHINEHAS-ELEAZAR')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: chapter 21, the bronze snake; Sihon
M('A04a', "A long line of {HEBREWS}, with bundles, donkeys and children, drags itself through a hot, dry, stony desert valley between bare red mountains under a white midday sky, tired and sullen. No fire, no smoke. {NOSMILE}. Wide view from the side.", "The people walk slowly and heavily on in the direction they already face.")
M('A05a', "{MOSES}, stands on the left and listens with a grave face, while an angry crowd of {HEBREWS}, on the right shout at him; one man holds out a clay bowl of tiny white flakes in disgust. {CAMPBG}. Medium-wide view.", "The man with the bowl speaks angrily; Moses stands still with closed lips.")
M('A05b', "Close view: a woman's hand lets tiny white flakes, as fine as frost, fall back from her palm into a plain clay bowl. {HANDS}: exactly one hand. {PLAINBG}.", "The last flakes fall into the bowl; the hand stays open and still.", 0)
M('A06a', "Close view of bare, stony ground between tent ropes: exactly three {SNAKE}, glide out from under stones in the hot light. {NOPEOPLE}.", "The three snakes glide a hand's breadth on over the stones; none leaves the picture and no other comes.", 0)
M('A06b', "In {CAMP}, {HEBREWS}, flee and lift their children up from the ground; in front a young man sits on the ground and holds his ankle in pain, his wife beside him; a brown viper creeps away. {NOBLOOD}. {GRAVE}. Medium-wide view.", "The young man holds his ankle and breathes hard; his wife holds his shoulders. The others stand still in fright.")
M('A07a', "Six {ELDERS}, have fallen on their knees before {MOSES}, and stretch out their hands to him, ashamed. Exactly seven men. {CAMPBG}. Medium-wide view.".replace('{ELDERS}', 'grey-bearded elders of Israel in plain wool robes'), "The foremost elder speaks, his hands stretched out; Moses looks down at them." + FACE, 7)
M('A07b', "{MOSES}, kneels alone before a wide desert sky at evening, his face lifted, his hands open. {ONE}. {NOHALO}. {PLAINBG}. Medium view.", "He prays quietly, his lips barely moving, his hands still.", 1)
M('A08a', "Close view: a craftsman's strong hands with a stone hammer and a small bronze punch work scales into a long, cold snake of new, shining bronze that lies on a flat stone. No fire, no glow, no sparks. {HANDS}: exactly two hands.", "The hammer taps the punch once, very lightly; the bronze snake lies quite still and does not bend. No new hand appears.", 0, 'I')
M('A09a', "{MOSES}, stands on a low rise and holds up {BSNAKE}, high above {CAMP}; the bronze flashes in the sun. {ONE} in front. {NOHALO}. Wide view from below.", "He holds the pole upright with both hands and stands still. The bronze snake does not move.")
M('A09b', "Close view of a sick young woman of about thirty with grey lips in a dull-red dress, whose head her husband holds up in his arm: she opens her eyes and looks up to the right, and the colour comes back into her face. {TWO}. {CAMPBG}.", "She looks up to the right and breathes more deeply; her husband looks at her with rising hope. Their lips stay closed.", 2)
M('A09c', "Seen from behind and below: a crowd of sick and well {HEBREWS}, sitting and lying on the ground, all look up at {BSNAKE}, which stands against a bright sky. Wide view.", "The people look up; two of them slowly raise themselves on their elbows. The bronze snake on the pole does not move.")
M('A21a', "Two Israelite messengers in dusty cream tunics with walking staffs stand before a heavy, black-bearded Amorite king in a dark-blue robe on a plain stone seat; four {AMOR}, behind him. Exactly seven men. A plain tan stone wall behind. Medium-wide view.", "The foremost messenger speaks with an open hand; the king listens coldly with closed lips.", 7)
M('A22a', "{EMPTY}. A straight, stony road runs between green vineyards, ripe grain fields and a stone well through a wide, high plain. Clear morning light. Wide view.", "", 0)
M('A23a', "{AMOR}, in great number march out over a dry plain in dense rows, their spears upright, led by a heavy, black-bearded king in a dark-blue robe. No horses, no chariots. {NOWRITE}, no banners. Wide view.", "The rows march slowly on in the direction they already face, their spears upright. No dust cloud.")
M('A24a', "{ISW}, stand as victors at evening on the flat roofs and in the open gateway of a plain, tan stone hill town and look out over a wide land between two river gorges. {NOBLOOD}. No dead. Wide view.", "The men stand still and look out over the land.")

# ===== B: chapter 22, Balak sends for Balaam
M('B01a', "{TRIBES}, on {PLAINM}, in evening light. Very wide view from a height.", "Thin smoke of a few cooking fires stands quietly over the tents. Nothing else moves.")
M('B02a', "A dusty, breathless Moabite scout kneels before {BALAK}, in a bare stone hall and points behind him with a stretched-out arm; the king has started up from his seat. {TWO}. Medium view.", "The scout speaks breathlessly; the king stands and grips the arm of his seat, his lips closed.", 2, 'I')
M('B03a', "{BALAK}, stands on a high rocky edge with three {PRINCES}, and stares down in fear at a plain full of tents. Exactly four men. {GRAVE}. Medium-wide view.", "The king's hand closes round the edge of the rock; the others stand still and look down." + FACE, 4)
M('B04a', "Close view: a big brown ox licks up fresh green grass in a meadow with its long tongue, the earth behind it bare. {NOPEOPLE}.", "The ox slowly tears off a mouthful of grass and chews.", 0)
M('B05a', "{BALAK}, sits on a plain wooden seat in a bare stone hall and speaks urgently, leaning forward, to four {PRINCES}, who stand before him. Exactly five men. Medium view.", "Only the king speaks, one hand on his knee; the four others listen with closed lips.", 5)
M('B06a', "Seen faintly as in a rumour, with soft, hazy edges: {BALAAM}, stands on a rock with both arms stretched out over a crowd that lies on its knees before him in fear and hope. {NOHALO}, no magic light. Wide view.", "He stands with outstretched arms; the people kneel still.", None, 'I')
M('B07a', "Before a mud-brick house by a broad, slow, brown river lined with date palms, {BALAAM}, stands in the doorway, and four {PRINCES}, dusty from the road, bow and hold out small leather bags to him. Exactly five men. Medium-wide view.", "The four hold the bags out and wait; the man in the doorway looks at the bags and does not take them." + FACE, 5)
M('B08a', "Night. {BALAAM}, lies awake on a mat in a dark room and lifts himself on one elbow; a soft, white-golden brightness falls on him from the upper left, outside the picture. {ONE}. {FORMLESS}. {NOHALO}. Medium view.", "He lifts his head and listens, his lips closed. The brightness stays exactly as it is painted.", 1)
M('B12a', "Close view of {BALAAM}, sitting upright on his mat at night, listening with wide eyes to a voice, one hand on his breast, a soft, white-golden brightness on his face from the upper left. {ONE}. {FORMLESS}. {NOHALO}.", "He listens, quite still, and his eyes sink. The brightness stays exactly as it is painted.", 1)
M('B13a', "Early morning: {BALAAM}, stands in his doorway and sends four {PRINCES}, away with a lifted, open hand; they turn to their donkeys, displeased. Exactly five men. Medium-wide view.", "Balaam speaks and holds his hand lifted; the others stand still." + FACE, 5)
M('B15a', "A long, splendid train of {PRINCES}, more than fifteen, rides on donkeys along a river road under date palms, with gifts in chests and rolled carpets. Wide view.", "The riders move slowly on in the direction they already face.")
M('B18a', "{BALAAM}, on the left, looks with a side glance at an open chest full of silver and gold cups, which two {PRINCES}, on the right hold out to him, and lifts both hands in refusal. {THREE}: three men. A mud-brick wall behind. Medium view.", "He speaks and holds his hands lifted; his eyes stay on the open chest. Nobody touches the silver.", 3)
M('B20a', "Close view of the face of {BALAAM}, at night, lit softly from the upper left, his eyes open, listening with greed and fear. {ONE}. {NOHALO}. Dark background.", "He listens, quite still, his lips closed. The light stays exactly as it is painted. Eyes stay natural and do not glow.", 1)

# ===== C: 22:21-35 the donkey
M('C21a', "Morning: {BALAAM}, rides on {DONKEY}, along a country road between green fields, {SERV}, walk behind him; far ahead, small, ride the princes. {THREE} in front: three men. Seen from the side. Wide view.", "The donkey walks slowly on in the direction it already faces; the two servants walk behind.", 3)
M('C22a', "{ANGELS1}, stands in the middle of a dusty country road between green fields, facing us, terrible and still. {ONE}. Medium-wide view.", "He stands quite still; the sword stays upright and does not move. The robe hangs still.", 1)
M('C23a', "{DONKEY}, with {BALAAM}, on her back, has turned off the road into a green field and runs with wide, frightened eyes; Balaam pulls at the halter and lifts his plain wooden staff. {ONE}. Seen from the side. Medium-wide view.", "The donkey takes two quick steps into the field; the rider holds the staff lifted and does not strike.", 1)
M('C24a', "In {VINE}, {ANGELS1}, stands and bars the way. {ONE}. {NOWRITE}. Medium-wide view.", "He stands quite still in the lane; the sword stays upright.", 1)
M('C25a', "In {VINE}, {DONKEY}, presses herself with her whole side against the stone wall on the right and crushes the foot of {BALAAM}, who sits on her back and cries out in pain. {ONE}. {NOBLOOD}. Medium view.", "The donkey presses against the wall and trembles; the rider holds his leg with both hands." , 1)
M('C26a', "{ANGELS1}, stands in a deep, narrow cleft between two high walls of rock, just as wide as he is, and fills the way. {ONE}. Seen from the front. Medium-wide view.", "He stands quite still and fills the narrow way; the sword stays upright.", 1)
M('C27a', "In a narrow rock pass {DONKEY}, has lain down on the ground with folded legs; {BALAAM}, stands over her, red with rage, his staff lifted high in his fist. {ONE}. Medium view.", "He stands over her with lifted staff, shaking with rage; the staff stays lifted and does not come down. The donkey lies still.", 1)
M('C28a', "Close view of the head of {DONKEY}, lying on the ground, looking up with large, dark, wise, sad eyes, her mouth a little open. {NOPEOPLE}. Rock behind.", "She looks up and moves her lips a little; her ears turn slowly. She stays an ordinary donkey.", 0)
M('C29a', "{BALAAM}, bends down on the right, furious, and shouts at {DONKEY}, who lies on the ground on the left and looks up at him. {ONE}. A rock wall behind. Medium view.", "He speaks angrily, one fist at his side; the donkey looks up at him, quite still.", 1)
M('C30a', "A memory in warm evening light: {BALAAM}, some years younger, his hair and beard still black, sits at ease on {DONKEY}, who carries him patiently over a stony ford. {ONE}. Medium-wide view.", "The donkey sets one careful step in the shallow water in the direction she already faces; the rider sits at ease.", 1, 'I')
M('C30b', "Close view of {BALAAM}, at a loss, his anger gone, looking down at someone low on the left. {ONE}. A rock wall behind.", "He speaks one single, short word and lowers his eyes.", 1)
M('C31a', "{BALAAM}, has turned his head and stares, white with terror, his staff falling from his hand, at a clear, cold light that falls on him from the left, from outside the picture. {ONE}. {DONKEY}, lies behind him. A rock wall behind. Medium view.", "He stands frozen and stares to the left; his mouth opens a very little. The light stays exactly as it is painted.", 1)
M('C31b', "In a narrow rock pass {BALAAM}, lies face down on the ground on the right, his arms stretched out, before {ANGELS1}, on the left. {TWO}. {DONKEY}, stands behind him. Wide view.", "The man on the ground does not move; the angel stands still, the sword upright.", 2)
M('C32a', "Close view of {ANGELS1}, speaking severely and looking down to the right. {ONE}. A rock wall behind.", "He speaks calmly and severely, his lips barely parted. The sword stays still.", 1)
M('C33a', "Close view: the hand of a man in a wide white sleeve rests gently on the forehead of {DONKEY}, who has closed her eyes. {HANDS}: exactly one hand.", "The hand rests on the donkey's forehead; she breathes quietly.", 0, 'D')
M('C34a', "Close view of {BALAAM}, on his knees, dust in his beard, looking up to the left with fear and shame, both hands lifted before his breast. He is quite alone in the picture; nobody else, no arm, no robe and no shadow of another is seen at any edge. {ONE}. A rock wall behind. Medium view.", "He speaks low and fearful, his hands lifted and still.", 1)
M('C35a', "{BALAAM}, rides on, bent and silent, on {DONKEY}, toward a far train of riders in the evening light, {SERV}, behind him. {THREE}: three men. Seen from behind. Wide view.", "They go slowly on, away from us, seen from behind.", 3)

# ===== D: 22:41 to 23:12
M('D41a', "Sunrise: {BALAK}, leads {BALAAM}, by the arm up the last steps of a rocky height and points with an outstretched arm down at a wide plain, on which many tents stand far away. {TWO}. Wide view.", "The king holds his arm stretched out and speaks; the other looks down at the plain.", 2)
M('D01a', "{HEIGHT} stand {ALTARS}; beside them, small, {BALAK}, and {BALAAM}. {TWO}. {NOWRITE}. Wide view.", "The seven small fires burn quietly; the two men stand still. Exactly seven altars.", 2)
M('D02a', "Close to us {HEIGHT} a bearded man of Moab in a dark-red robe leads one strong brown bull and one white, horned ram on ropes toward an altar of rough field stones with a small fire; behind it, one after the other, stand more altars like it. {ONE}. Medium-wide view.", "The man and the two animals stand still before the altar; the small fire burns quietly.", 1)
M('D07a', "{BALAAM}, stands at the edge of a height with lifted head and one lifted hand and speaks as if against his will; behind him {BALAK}, waits, full of tense hope. {TWO}. {ROCKB}. Medium view.", "Balaam speaks loudly and solemnly, his hand still; the king behind him listens with closed lips.", 2)
M('D07b', "Close view of {BALAK}, listening with a greedy, expectant smile that is just going out. {ONE}. {ROCKB}.", "He listens; his face slowly grows dark. His lips stay closed.", 1)
M('D08a', "Close view of {BALAAM}, speaking, surprised at his own words, his pale eyes wide. {ONE}. {ROCKB}.", "He speaks slowly; his lips barely part. His head stays as it is painted.", 1)
M('D09a', "{TRIBES}, seen far down between two rocky cliffs in clear morning light. {NOPEOPLE} near us. Very wide view.", "", 0)
M('D09b', "In the camp of Israel at morning {HEBREWS}, go quietly about their work between long rows of low cream and brown tents, and far above them on a cliff at the horizon stand, tiny, a few men, unnoticed. Wide view.", "The people in front go on with their work on their places. The tiny men on the cliff stand still.")
M('D10a', "Close view: a man's open hand lets fine, golden dust run through its fingers in the wind, endless grains. {HANDS}: exactly one hand. A wide plain behind, out of focus.", "The fine dust runs quietly from the hand and drifts away to the right.", 0, 'I')
M('D11a', "{BALAK}, on the left, has seized {BALAAM}, on the right, by the shawl and speaks to him, beside himself with anger. {TWO}. {ROCKB}. Medium-close view.", "The king speaks angrily and holds the shawl fast; the other stands still with closed lips." + FACE, 2)
M('D12a', "Close view of {BALAAM}, lifting his shoulders and both open hands helplessly. {ONE}. {ROCKB}.", "He speaks calmly, his hands open and still.", 1)

# ===== E: 23:19 to 24:25
M('E19a', "{HEIGHT}, {BALAAM}, stands small before an immense sky with great, bright clouds, his face and hands lifted. {ONE}. {FORMLESS}. {NOHALO}. Very wide view from below.", "He stands with lifted hands and speaks. The sky is a still painting.", 1)
M('E20a', "Close view of {BALAAM}, shaking his head, both open hands lifted before him as if he held something he cannot change. {ONE}. {ROCKB}.", "He speaks gravely, his hands still.", 1)
M('E21a', "Night over {TRIBES}; over the one brown tent in the middle stands a tall, calm pillar of soft golden fire that lights the whole camp. {NOPEOPLE}. Very wide view.", "The pillar of soft fire stands quite still and lights the tents. Nothing else moves.", 0)
M('E01a', "{BALAAM}, has turned his back on the smoking stone altars and on the men of Moab and looks out toward the wilderness, his arms hanging down. {ONE} in front. {HEIGHT}. Medium-wide view.", "He stands still and looks out into the distance; his shawl hangs still.", 1)
M('E02a', "Close view of {BALAAM}, his face lifted and quite changed, his eyes wide open and clear, a soft, warm light on it from the upper left. {ONE}. {FORMLESS}. {NOHALO}. {ROCKB}.", "He looks into the distance and breathes in deeply. The light stays exactly as it is painted. Eyes stay natural and do not glow.", 1)
M('E05a', "Morning in the camp of Israel, seen from near: rows of low cream and brown tents in the green plain, {HEBREWS}, at their doors, children playing between the tents, a woman pours water from a jar. Wide view.", "The children play; the woman pours water into a bowl. Everyone stays on his place.")
M('E06a', "{EMPTY}. Tall, green palm groves and gardens along a wide, clear stream, and behind them mighty dark cedars. Golden morning light. Wide view.", "The water flows quietly; the palm leaves stir a little.", 0)
M('E09a', "A great, golden lion lies at rest on a rock in the evening light, his head lifted, beside him a lioness; both look at us calmly. Exactly two animals. {NOPEOPLE}. Medium view.", "The lion breathes and slowly turns his head a very little; the lioness lies still. Their mouths stay closed.", 0)
M('E10a', "{BALAK}, strikes his two hands together in burning anger and shouts at {BALAAM}, who stands on the right quite calm. {TWO}. {ROCKB}. Medium view.", "The king holds his hands pressed together and speaks in rage; the other stands still with closed lips.", 2)
M('E11a', "{BALAK}, on the left, points with a hard, outstretched arm into the distance and sends {BALAAM}, on the right, away; at his feet a closed chest of silver, which a servant carries off. {THREE}: three men. {ROCKB}. Medium-wide view.", "The king holds his arm stretched out and speaks; Balaam looks after the chest.", 3)
M('E15a', "Dusk. {BALAAM}, stands alone at the edge of the height, one hand stretched out into the distance, his eyes on something far away. {ONE}. Dark blue sky. {NOHALO}. Medium-wide view, from the side.", "He speaks slowly, his hand stretched out and still. The sky does not change.", 1)
M('E17a', "{EMPTY}. One single, clear, bright star stands in a deep-blue night sky over the dark hills beyond the Jordan. Only one star in the whole sky, a small point without rays. Very wide view.", "", 0)
M('E17b', "Painted as something far away in time, with soft, hazy edges: close view of one strong hand that holds upright one plain, straight royal sceptre of gold before a dark-blue sky. {HANDS}: exactly one hand. {NOWRITE}.", "", 0)
M('E25b', "Two roads part on the bare height at evening: {BALAAM}, on {DONKEY}, rides away to the left, and {BALAK}, with his princes walks away to the right; between them the stone altars smoke. Wide view.", "Both go slowly on in the directions they already face; the distance between them grows.")

# ===== F: chapter 25
M('F01a', "At the edge of {CAMP}, at evening, young Israelite men follow laughing Moabite women in long, colourful dresses with garlands, who lead them by the hand toward the lights of a feast on a hill. Everyone is fully dressed. Wide view.", "The people walk slowly on toward the hill in the direction they already face.")
M('F03a', "Night: before a tall, rough, blank standing stone on a hill, lit by torches, {MEN}, and people of Moab bow down to the ground with food and cups before them. {NOWRITE}: the stone is blank. Wide view.", "The people stay bowed to the ground; the torches burn quietly.")
M('F06a', "Before {TENTM}, {MOSES}, {ELEAZAR_H}, and many {HEBREWS}, sit on the ground and weep, their faces in their hands. {GRAVE}. Medium-wide view.", "The people weep quietly, their heads bowed; Moses and the priest stand still in the middle, their lips closed.")
M('F06b', "In front, seen from behind, a proud Israelite man in a fine cream robe leads a Midianite woman in a long crimson dress and veil by the hand past weeping people, who lift their heads, horrified. {CAMPBG}. Medium-wide view.", "The two walk slowly on, seen from behind; the weeping people look after them.")
M('F07a', "{PHINEHAS}, has stood up among the seated, weeping people, his face burning with zeal, and takes in his hand one plain spear that leans at a tent pole. {CAMPBG}. Medium view.", "He holds the spear upright in his hand and stands still, breathing hard; the people round him sit still with bowed heads.")
M('F08a', "Seen from outside at dusk: {PHINEHAS}, the spear in his hand, seen from behind, goes in through the dark opening of a single brown tent. {ONE}. No one else is seen. Medium-wide view.", "He takes one step toward the dark opening and stands, seen from behind.", 1)
M('F08b', "Close view: one plain bronze-headed spear lies on the trodden earth before the closed door flap of a brown tent in cold, grey light. {NOPEOPLE}. {NOBLOOD}.", "", 0)
M('F09a', "Grey morning on the plain beside the camp: long rows of low, fresh earth graves without number, and among them mourning {HEBREWS}, with covered heads. No bodies. {NOWRITE}, no crosses. Very wide view.", "")
M('F11a', "{PHINEHAS}, kneels with lowered head before {TENTM}, his empty hands open on his knees, in a soft, white-golden brightness from the upper left; {MOSES}, stands behind him, one hand lifted in blessing. {TWO}. {FORMLESS}. {NOHALO}. Medium view.", "The young man kneels still; Moses speaks quietly, his hand still. The brightness stays exactly as it is painted.", 2)

# ===== G: chapter 26, the new generation
M('G01a', "{MOSES}, and {ELEAZAR_H}, stand side by side before {TENTM}, and speak to a half circle of twelve {LEADERS}. {CAMPBG}. Wide view.", "Moses speaks with one lifted hand; all the others stand still and listen.")
M('G02a', "Long, straight rows of young {MEN}, stand on a green plain before low tents, and {LEADERS}, go along the rows and count them with outstretched hands. Wide view.", "The young men stand still in their rows; one leader slowly points from one man to the next.")
M('G02b', "Close view: an old man's hand lays one small pebble after another into a big, almost full clay bowl of pebbles. {HANDS}: exactly one hand.", "The hand lays one pebble into the bowl and rests on its edge.", 0, 'I')
M('G51a', "An immense multitude of young {MEN}, stands shoulder to shoulder, tribe by tribe, on {PLAINM}, to the horizon, in golden evening light. {NOWRITE}, no banners. Very wide view from a height.", "")
M('G64b', "Close view of {MOSES}, very grave, looking over endless rows of young faces and searching for the old ones, who are not there. {ONE}. {CAMPBG}.", "He slowly moves his eyes along the row. His lips stay closed.", 1, 'I')
M('G64a', "{EMPTY}. A wide, silent, empty desert at dusk: countless small, low heaps of stones, old graves, half buried by sand, to the horizon. {NOWRITE}, no crosses. Very wide view.", "", 0)
M('G65a', "Two old men stand side by side on a hill and look across the Jordan to the green hills of Canaan in the first light: {CALEB}, on the left, and {JOSHUA}, on the right, both strong and upright. {TWO}. Medium view.", "The two stand still and look across the river; one lays his hand on the other's shoulder and keeps it there.", 2)
M('G65b', "Close view of {MOSES}, looking after the two men on the hill with love and longing, the evening light on his face. {ONE}. {NOHALO}. {PLAINBG}.", "He looks into the distance and breathes slowly. His lips stay closed.", 1, 'I')

NOTES = [
 "Text: selected whole verses of Numbers 21-26, one beat per verse, cut from the BSB by program: 21:4-9, 21:21-24, 22:1-8, 22:12-13, 22:15, 22:18, 22:20-35, 22:41, 23:1-2, 23:7-12, 23:19-21, 24:1-2, 24:5-6, 24:9-11, 24:15, 24:17, 24:25, 25:1, 25:3, 25:6-9, 25:11, 26:1-2, 26:51, 26:64-65. Left out: the war with Arad and with Og, the well and the Song of Heshbon, Balak's second and third places, the rest of the oracles, the executions of 25:4-5, the clan lists of chapter 26.",
 "Speakers: N narrator; G the LORD; MO Moses; PE the people; ME the messengers to Sihon; BK Balak; PR his princes; BM Balaam; DO the donkey; AN the angel of the LORD.",
 "Still ids: A = chapter 21, B = 22:1-20, C = 22:21-35, D = 22:41 to 23:12, E = 23:19 to 24:25, F = 25, G = 26, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized (Lite clips).",
 "21:9 the snake is on a plain pole without a crossbeam. 22:23 the angel of the LORD is painted as a man with a drawn sword, because the text says he stood there with a sword; no wings are named, so none are shown. 22:28 the donkey stays an ordinary donkey. Whether Balaam knew the LORD or only used His name is not decided.",
 "24:17 the star and the sceptre are painted as a star and a sceptre and not explained. 25:1-3 the immorality is only spoken; everyone is dressed. 25:8 the killing is not shown: Phinehas goes into the tent. 25:9 graves, no bodies. 26:65 Joshua and Caleb are the old men of s03e05g and Joshua 14, forty years after the spies; Moses is Moses at a hundred and twenty.",
 "23:19 to 23:21 and other verses out of the middle of an oracle keep their speaker although the opening quotation mark stands in a verse that is left out.",
]
finish(ID, "The Donkey and the Star", "Numbers 21-26", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Numbers 21 to 26.", "The imagery is artistic interpretation."], w['style'], takes=2)
