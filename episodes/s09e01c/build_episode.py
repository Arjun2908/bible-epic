#!/usr/bin/env python3
"""Builds episodes/s09e01c/episode.json (Acts 5). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's09e01c'; a = L('s08e01a'); d = L('s08e05d'); f = L('s08e04a'); g = L('s08e07c'); r = L('s08e08c'); p = L('s09e01a'); q4 = L('s09e01b')
C = {k: r['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'THOMAS', 'PHILIP', 'MATTHEW']}; C['CAIAPHAS'] = g['characters']['CAIAPHAS']
C['ANANIAS'] = {"name": "Ananias", "ref": "refs/REF-ANANIAS-ACTS5.jpg", "voice": "am_michael",
  "desc": "Ananias, a prosperous first-century Jewish man of about fifty, of middle height and rather stout, with olive-brown skin, a smooth, pleasant, slightly anxious face with full cheeks, a rounded nose and quick brown eyes, neat grey-streaked black hair and a short, trimmed grey-black beard, wearing an ankle-length tunic of good dark-teal wool with a tan sash, a sand-coloured mantle and leather sandals"}
C['SAPPHIRA'] = {"name": "Sapphira", "ref": "refs/REF-SAPPHIRA.jpg", "voice": "bf_emma",
  "desc": "Sapphira, a mature adult Jewish woman of about forty-eight with olive-brown skin, a handsome, composed face with high cheekbones, a firm jaw, fine lines beside her mouth and eyes and dark, guarded eyes, greying black hair pinned up under a head shawl of fine cream linen, wearing an ankle-length long-sleeved dress of deep plum wool closed to the neck, a dull-gold woven sash and leather sandals"}
C['ANANIAS']['ref'] = "refs/REF-ANANIAS-ACTS5.jpg"
C['GAMALIEL'] = {"name": "Gamaliel", "ref": "refs/REF-GAMALIEL.jpg", "voice": "bm_lewis",
  "desc": "Gamaliel, a Jewish teacher of the law of about sixty-five, tall, thin and upright, with olive-brown, finely lined skin, a long, calm, wise face with a high forehead, a narrow straight nose and clear, patient grey-brown eyes, a long, well-kept white beard and white hair under a wound head cloth of plain grey linen, wearing an ankle-length tunic of pale-grey wool and a long, dark-blue mantle with tassels at its corners"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'MEMORY', 'NOWRITE']}
B.update({k: r['blocks'][k] for k in ['EMPTY', 'JERUS', 'EMPTYH', 'GRAVE']}); B['FOUR'] = f['blocks']['FOUR']
B.update({k: g['blocks'][k] for k in ['COUNCIL', 'CHALL']}); B['COLON'] = q4['blocks']['SOLCOL']; B['GUARDS'] = q4['blocks']['GUARDS']; B['CAPTAIN'] = q4['blocks']['CAPT']; B['CELL'] = q4['blocks']['PRISON']      # the same places and people as in Acts 3-4
B.update({k: p['blocks'][k] for k in ['HOUSER', 'COURTT', 'STREET', 'STBG', 'ELEVENB', 'BELIEVERS']})
B.update({
 "ROOMBG": "Behind there is only a bare, whitewashed wall indoors, in soft shadow: no windows, no pictures, no writing",
 "MEETING": "the large, plain main room of a house in daylight, with whitewashed walls, a flat ceiling of wooden beams and mats on the floor, soft daylight from an open doorway outside the picture; no windows, no chairs, no pictures",
 "CHBG": "Behind there is only a wall of large, plain, pale limestone blocks in lamplight, out of focus: no windows, no statues",
 "SILVER": "a small heap of plain, dull silver coins",
 "YOUNGM": "bearded young Jewish men of about twenty-five in plain knee-length tunics of brown, grey, dull green and ochre wool",
 "SHROUDED": "a body completely covered from head to foot by one long, plain linen cloth, so that only its shape is seen",
 "JAIL": "a public jail in Jerusalem: a low, massive building of large limestone blocks with one heavy, iron-bound wooden door; no signs, no towers",
 "ANGELM": "an angel in the form of a tall, calm man in a long, plain, softly shining white robe, seen from behind so that his face is never seen, without wings and without a halo",
 "SICK": "sick people, Jewish men and women in worn wool clothes, covered with plain blankets, without wounds and without sores",
 "LISTEN": "a crowd of Jewish men and women with olive-brown skin, the men bearded, in ankle-length tunics and mantles of brown, grey, ochre and dull blue wool, the women with linen head shawls, all with empty hands",
})
VO = {"PE": "am_onyx 1", "SA": "bf_emma", "AN": "am_adam -1", "OF": "am_eric", "ME": "am_puck", "HP": "bm_fable -2", "GA": "bm_lewis"}
SP = {('ACT', 5, 3): 'PE', ('ACT', 5, 4): 'PE', ('ACT', 5, 8): ['PE', 'PE', 'SA', 'SA'], ('ACT', 5, 9): 'PE', ('ACT', 5, 20): 'AN', ('ACT', 5, 23): 'OF', ('ACT', 5, 25): 'ME', ('ACT', 5, 28): 'HP'}
SP.update({('ACT', 5, v): 'PE' for v in range(29, 33)}); SP.update({('ACT', 5, v): 'GA' for v in range(35, 40)})
W = beats([('ACT', 5, 1, 42)], SP)
OIL = " The small lamp flames stay small and steady."
_S = S
def S(i, prompt, motion, *a, **k): _S(i, prompt, motion + FROZEN if motion and i not in NOCLIP else '', *a, **k)      # every clip ends with the 'still painting' sentence (lesson of s08e03b)
NOCLIP = {'E10b', 'H30a', 'H30b', 'H31a', 'H37b', 'H40b'}      # objects and empty places: pictures without a clip
def sheet(i, k): REF(i, "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. Hands empty, lips closed. {SHEETBG}." % k)
sheet('REF-ANANIAS-ACTS5', 'ANANIAS'); sheet('REF-SAPPHIRA', 'SAPPHIRA'); sheet('REF-GAMALIEL', 'GAMALIEL')

# ===== 5:1-11 Ananias and Sapphira
S('E01a', "At the edge of a walled field with olive trees {ANANIAS}, takes a closed leather purse from the hand of a bearded buyer in a grey mantle, while {SAPPHIRA}, stands beside her husband and watches. {THREE}. Clear daylight. Medium view.",
  "The man in teal draws the closed purse toward himself and keeps it to the end; the buyer's hand is empty. The woman stands still. Exactly three people." + SKY)
S('E02a', "By the light of one small open clay lamp {ANANIAS}, and {SAPPHIRA}, sit close together at a low table; two separate small heaps of plain, dull silver coins lie on it, and his hand covers the one nearer to himself; the two look at each other in silent agreement. {TWO}. {ROOMBG}. Medium-close view.",
  "The two look at each other; the woman nods once very slowly. His hand stays on the coins. Nobody speaks." + OIL)
S('E02b', "In {MEETING}: {ANANIAS}, kneels and lays an open leather purse of silver coins on the floor before the sandalled feet of {PETER}, who stands on the right. {TWO}. Medium view.",
  "The kneeling man lets go of the purse and folds his hands; the standing man looks down at him with closed lips. The coins lie still. Exactly two men.")
S('E03a', "Close view of {PETER}, grave and sorrowful, looking down to the left at someone outside the picture, speaking. {ONE}. {ROOMBG}. No smile.",
  "He speaks a few grave words and keeps looking down to the left. Exactly one man." + LIPS + EYES)
S('E03b', "Close view of {ANANIAS}, kneeling, his face suddenly pale and frozen with alarm, his eyes wide, lips closed. {ONE}. {ROOMBG}.",
  "He kneels quite still like a portrait; only his eyes widen a little. His lips stay closed.", 'I')
S('E04a', "{MEMORY}. {ANANIAS}, stands alone in the middle of his own green field with olive trees and looks round it with satisfaction, hands on his hips. {ONE}. Wide view.",
  "He stands still and slowly turns only his head. The trees and the field stay as they are painted.", 'I')
S('E04b', "In {MEETING}: {PETER}, stands on the right and points with his open hand to the purse of silver on the floor; {ANANIAS}, kneels before it on the left with bowed head. {TWO}. {GRAVE}. Medium-wide view.",
  "The standing man speaks, his open hand held toward the purse; the kneeling man does not move. Exactly two men." + LIPS)
S('E05a', "In {MEETING}: seen from the side on the floor lies {ANANIAS}, still, on his side, his eyes closed, his arm stretched out beside the purse of silver; no wound, no blood. Behind him only the hems of robes and the sandalled feet of people who step back. Medium view, from low down.",
  "The man on the floor lies completely still from the first moment to the last. The feet behind him do not come nearer.")
S('E05b', "In {MEETING}: a close group of believers, four men and three women, holds on to one another and stares in fear at something on the floor outside the picture. Exactly seven people. {GRAVE}. Medium view.",
  "The seven people stand still and stare down, breathing fast; one woman lays her hand on her mouth. Exactly seven people.")
S('E06a', "In {MEETING}: four {YOUNGM}, kneel and spread one long, plain linen cloth over a still body, so that only its shape is seen. {FOUR} besides the covered body. Medium view.",
  "The four young men lower the cloth and lay their hands flat on its edges. The covered shape does not move at all. Exactly four men.")
S('E06b', "Outside the city four {YOUNGM}, two in front and two behind, carry {SHROUDED}, on a plain wooden bier along a stony path toward a low, dark, square opening in a limestone slope. {FOUR}. Overcast grey light. Wide view.",
  "The four bearers take one slow step away from us, all with their backs to us; nobody turns round. The covered shape does not move." + SKY)
S('E07a', "In {MEETING}: {SAPPHIRA}, comes in through the doorway alone with a calm, friendly face; the people nearest to her, seen from behind, make way and look at the floor. Medium view.",
  "She stands where she is and looks calmly round the room; only her head turns a little. The people stand still and look down, seen from behind.")
S('E08a', "In {MEETING}: {PETER}, on the left, holds out his open palm with a few silver coins on it and asks a question of {SAPPHIRA}, who stands before him on the right. {TWO}. {GRAVE}. Medium view.",
  "The man speaks briefly and holds his palm still; no coin falls. The woman listens with closed lips. Exactly two people." + LIPS)
S('E08b', "Close view of {SAPPHIRA}, answering with a composed face, her chin a little raised, her eyes sliding aside. {ONE}. {ROOMBG}.",
  "She says two or three words, her lips barely part, and closes her mouth; her eyes move aside. Exactly one woman.")
S('E09a', "Close view of {PETER}, deeply grieved, one hand half raised toward a doorway outside the picture on the right. {ONE}. {ROOMBG}. No smile.",
  "He speaks low and holds his half-raised hand still. Exactly one man." + LIPS + EYES)
S('E09b', "Close, low view of the dusty sandalled feet and the hems of four young men who stand waiting on the stone threshold of an open house door, bright daylight behind them. Only feet and hems, no faces.",
  "The feet stand still on the threshold; one shifts its weight a little. Nobody steps inside. The light stays as it is painted.")
S('E10a', "In {MEETING}: {SAPPHIRA}, lies still on the floor on her side, her eyes closed, her cream shawl over her hair, close to the sandalled feet of {PETER}, who stands with his head bowed. {TWO}. No wound, no blood. Medium view.",
  "The woman on the floor lies completely still from the first moment to the last. The man stands with his head bowed. Exactly two people.")
S('E10b', "In a bare limestone slope two huge, thick, rough, rounded slabs of grey stone lean upright side by side against the rock with a wide space between them; each covers the mouth of a burial cave completely like a lid. The rock around the slabs is closed and solid: no dark opening, no doorway, no lintel, no pillars. Exactly two slabs. {NOPEOPLE}. {NOWRITE}. Overcast grey light. Medium-wide view.",
  "A still life: nothing moves. The place stays deserted." + SKY)
S('E11a', "In {HOUSER}: a gathering of believers, men and women, kneels close together with bowed heads and covered faces in deep silence. {GRAVE}. Medium-wide view.",
  "The people kneel still and breathe; nobody lifts his head." + OIL)

# ===== 5:12-16 Signs and wonders
S('F12a', "In {COURTT}: {JOHN_Z}, holds both hands of an old blind man with a white beard, whose eyes have just opened and look into his face in wonder; three neighbours stand by amazed. Exactly five people. Medium view.",
  "The old man looks into the other's face and breathes deeply; their hands stay together. The three neighbours stand still. Exactly five people.", 'I')
S('F12b', "In {COLON}: {PETER}, {JOHN_Z}, and {ANDREW}, stand among a large group of believers, men and women, gathered close together, all listening. {EMPTYH}. Wide view.",
  "The man with the thick curly beard speaks quietly; the whole group stands still and listens." + LIPS)
S('F13a', "In {COLON}: in the foreground three respectable townsmen in good mantles stand behind a pillar and look with awe and hesitation at a group of believers further off. {THREE} in the foreground. Medium view.",
  "The three men stand still behind the pillar and look on; one draws his mantle closer. They do not step forward.")
S('F14a', "In {STREET}: men, women and children of all ages come together from both sides toward {PHILIP}, and {MATTHEW}, who hold out their hands in welcome. {EMPTYH}. Wide view.",
  "The two men keep their open hands held out and look round at the people; the people stand where they are and look at them." + AIR)
S('F15a', "{STREET}. Along both sides of the street lie {SICK}, on low cots and mats in the sunlight, with their families kneeling beside them, all looking the same way up the street. Wide view.",
  "The people wait; two or three lift their heads a little and look up the street. Nobody stands up." + AIR)
S('F15b', "In {STREET}: {PETER}, walks past from left to right, seen from the side, his long, plain shadow lying over a sick woman on a mat, who looks up with hope. {TWO}. Medium view.",
  "Only the woman moves: she breathes in and slowly lifts her face a little. The shadow and the feet stay exactly where they are painted. Exactly one woman.")
S('F16a', "On a road below {JERUS}, crowds from the hill villages come toward the city gate: men carry a sick man on a stretcher, a boy leads a blind woman, a mother carries a child. Seen from behind. Clear daylight. Wide view.",
  "The people walk slowly on away from us, small steps, all with their backs to us; nobody turns round." + AIR + SKY)
S('F16b', "A man of about thirty with tangled hair and a worn grey tunic kneels on the ground, exhausted and at peace, his eyes clear, and holds on to the hand of {PETER}, who bends over him. {TWO}. {STBG}. Medium view.",
  "The kneeling man breathes out deeply and lowers his forehead onto the other's hand. Exactly two men. No light and no shape appears.")

# ===== 5:17-26 The jail
S('G17a', "In {COLON}: {CAIAPHAS}, and four leading priests in cream linen robes and wound white turbans look out from between the pillars at a joyful crowd in the court, their faces hard with jealousy. Exactly five men in front. Medium view.",
  "The five men stand still with closed lips and stare at the crowd; the high priest's eyes narrow a little. Exactly five men in front.")
S('G18a', "In {COURTT}: six {GUARDS}, surround {PETER}, {JOHN_Z}, and {JAMES_Z}, and lead them away by the arms; the three go quietly. Exactly nine men. Medium-wide view.",
  "The guards hold the three men by the arms and stand; the three look ahead calmly. Nobody struggles. Exactly seven men." + AIR)
S('G18b', "At dusk two {GUARDS}, push shut the heavy door of {JAIL}; through the last gap the faces of two bearded prisoners are seen in the dark. Medium-wide view.",
  "The two guards lean against the heavy door and it closes the last hand's breadth. It stays shut. Exactly two guards.")
S('G19a', "By night in {CELL}: {ANGELM}, stands before the heavy door, which stands wide open to the dark night outside; {PETER}, {JOHN_Z}, and {ANDREW}, look up at him from the straw in astonishment, faintly lit by the light of his robe. {FOUR}. {NOHALO}. Medium-wide view.",
  "The three men look up in astonishment and slowly rise a little from the straw. The figure in white stands still with his back to us and never turns; he has no wings and the light of his robe stays exactly as it is painted. Exactly four figures.")
S('G19b', "By night in front of {JAIL}: {ANGELM}, leads {PETER}, {JOHN_Z}, {JAMES_Z}, and {ANDREW}, past two guards who stand upright beside the wall and stare straight ahead without noticing anything. Exactly seven figures. {NOHALO}. Wide view.",
  "The four men stand close together and look round in quiet wonder at the open night; the figure in white stands with his back to us and never turns round; the watchman beside the open door stands like a statue and does not turn his head. Exactly six figures.")
S('G20a', "Close view of {PETER}, by night, lit softly from the left, listening with his whole face to a voice, his lips closed. {ONE}. {NOHALO}. Behind him only a dark limestone wall.",
  "He listens and slowly nods once, his lips closed. The light stays exactly as it is painted. Exactly one man." + EYES)
S('G21a', "At daybreak {PETER}, {JOHN_Z}, {JAMES_Z}, {ANDREW}, and {THOMAS}, walk side by side, seen from behind, into {COURTT}, still nearly empty in the first grey-golden light. Exactly five men. No sun disc. Wide view.",
  "The five men walk slowly on away from us, side by side; nobody turns round. Exactly five men." + SKY)
S('G21b', "In {COURTT}: {JOHN_Z}, stands on a low step and teaches {LISTEN}, that sits before him on the paving, seen from behind. {EMPTYH}. Early morning light. Wide view.",
  "The man on the step speaks with one open hand; the people sit still, seen from behind." + LIPS)
S('G21c', "In {CHALL}: {COUNCIL}, take their places on the long stone bench in a half circle; {CAIAPHAS}, sits down in the middle. Wide view.",
  "The high priest sits still in the middle; the men beside him settle their mantles and look toward us. Nobody stands up." + OIL)
S('G22a', "Two {GUARDS}, stand in the open doorway of a prison room in the morning and look in at bare stone walls and empty straw, stunned. {TWO}. {CELL}. Medium-wide view.",
  "The two guards stand in the doorway and stare; one slowly shakes his head. The room stays empty. Exactly two men.")
S('G23a', "In {CHALL}: a temple officer of about thirty-five with a short brown beard, in a brown tunic, a dark leather jerkin and a wound head cloth, stands before the seated {COUNCIL}, and reports with open, helpless hands. Medium-wide view.",
  "The officer speaks and his open hands move a little; the seated men stare at him with closed lips." + LIPS + OIL)
S('G24a', "Close view: {CAPTAIN}, and beside him {CAIAPHAS}, look at each other, perplexed, one with his hand at his beard. {TWO}. {CHBG}.",
  "The two men look at each other; the captain slowly shakes his head. Their lips stay closed. Exactly two men.")
S('G25a', "In {CHALL}: a breathless young messenger in a short brown tunic has run in from the left and points back over his shoulder toward the door; in front of him sit {COUNCIL}, half risen from the bench in alarm. Medium-wide view.",
  "The young man speaks quickly and keeps pointing back over his shoulder; the seated men stare at him. Nobody leaves the bench." + LIPS + OIL)
S('G26a', "In {COURTT}: {CAPTAIN}, asks {PETER}, and {JOHN_Z}, with an uneasy, polite movement of his open hand to come with him; behind him wait four {GUARDS}, their short staffs lowered; {LISTEN}, stands close around and watches the guards darkly. Medium-wide view.",
  "The captain holds out his open hand and glances aside at the crowd; the two men before him nod calmly. The crowd stands still, all hands empty." + AIR)

# ===== 5:27-42 Before the Sanhedrin
S('H27a', "In {CHALL}: {PETER}, {JOHN_Z}, {JAMES_Z}, {ANDREW}, and {MATTHEW}, stand in one row, seen from behind, before the half circle of the seated {COUNCIL}. Wide view.",
  "The five men stand still, seen from behind; the seated men look at them. Nobody moves from his place." + OIL)
S('H28a', "Close view of {CAIAPHAS}, angry, pointing with a stiff finger to the left at someone outside the picture. {ONE}. {CHBG}.",
  "He speaks sharply and his finger stays pointed to the left. Exactly one man." + LIPS)
S('H28b', "Seen from a roof: in every lane of {JERUS} small groups of men and women stand together talking eagerly, at doors, on steps, at a well. {EMPTYH}. Clear daylight. Very wide view.",
  "The small groups stand in their places and talk with small gestures, tiny and far away." + SKY)
S('H29a', "In {CHALL}: {PETER}, steps forward from the row of {ELEVENB}, and answers, upright, calm and fearless, one hand open. Medium view.",
  "He speaks calmly with one open hand; the men behind him stand still with closed lips." + LIPS + OIL)
S('H30a', "{MEMORY}. In soft early light the open, low, square, dark doorway of a rock-cut tomb in a garden, one big, round slab of solid stone, smooth and whole without any hole in it, rolled aside to the right of it, folded white linen lying inside. {NOPEOPLE}. {NOWRITE}.",
  "A still life: nothing moves. The light stays exactly as it is painted. Nobody comes.")
S('H30b', "Close view of one rough, heavy wooden beam lying on bare, stony ground under a black midday sky; on it lie a wooden mallet and three long iron nails. {NOPEOPLE}. No blood. Exactly three nails.",
  "A still painting: nothing moves. The three nails and the mallet lie still. No light and no figure appears.", 'T')
S('H31a', "High above {JERUS}, the clouds of a dark morning sky stand open and calm, golden-white light fills the space between them. {FORMLESS}. {NOPEOPLE}. Very wide view.",
  "A still painting: nothing moves. The light stays exactly as it is, empty light without rays and without any shape.", 'I')
S('H32a', "In {CHALL}: {JOHN_Z}, {PETER}, and {JAMES_Z}, stand shoulder to shoulder and look steadily and openly at the judges outside the picture on the right. {THREE}. {CHBG}. Medium-close view.",
  "The three men stand still, shoulder to shoulder; the one in the middle speaks a few quiet words, the others keep their lips closed. Exactly three men." + EYES)
S('H33a', "In {CHALL}: {COUNCIL}, have sprung up from the bench, faces red with rage, some with clenched fists, one tearing at his own mantle; {CAIAPHAS}, stands in the middle. No weapons. Medium-wide view.",
  "The men stand in their places and shake their clenched fists; nobody steps forward. No weapon appears." + OIL)
S('H34a', "In {CHALL}: {GAMALIEL}, has stood up in the midst of the seated {COUNCIL}, and lifts one hand quietly; all the faces turn to him. Medium-wide view.",
  "Only the standing old man moves: he lifts his hand a little higher and holds it. The seated men look at him with closed lips." + OIL)
S('H34b', "Two {GUARDS}, lead {PETER}, and {JOHN_Z}, out through a tall, plain doorway into daylight, seen from behind. {FOUR}. Medium view.",
  "The four men stand in the doorway with their backs to us and take one slow step out. Nobody turns round. Exactly four men.")
S('H35a', "Close view of {GAMALIEL}, speaking calmly and thoughtfully to men outside the picture on the left. {ONE}. {CHBG}.",
  "He speaks calmly. Exactly one man." + LIPS + EYES)
S('H36a', "{MEMORY}. A proud, tall man with a long black beard and a wide red mantle stands on a rock with arms outstretched before a crowd of some hundreds of men in rough cloaks, seen from behind. Wide view.",
  "The man on the rock keeps his fist on his chest and slowly nods; the crowd stands still with their backs to us." + AIR)
S('H36b', "{MEMORY}. A trampled red mantle and an abandoned walking staff lie on an empty, stony desert road; far off, tiny, men hurry away in all directions. No bodies, no blood. Wide view.",
  "The red mantle lies still. Only the tiny men far off move a little further away." + AIR)
S('H37a', "{MEMORY}. A fierce Galilean man of about forty with a grey-black beard and a green mantle stands on a village well curb and calls to angry farmers with raised, empty fists; at a table in the background a clerk sits with a blank scroll. {NOWRITE}. Medium-wide view.",
  "The man speaks and holds his fist raised; the farmers stand still, every hand is empty. The clerk does not move." + LIPS + AIR)
S('H37b', "{MEMORY}. The same village deserted at dusk: doors stand open, the well curb is empty, a green mantle lies on the ground. {NOPEOPLE}. No bodies, no blood. Medium-wide view.",
  "A still life: nothing moves. The place stays deserted." + SKY)
S('H38a', "In {CHALL}: {GAMALIEL}, stands and holds both open hands apart, palms down, to calm the seated {COUNCIL}, some of whom frown and look at the floor. Medium view.",
  "The old man speaks and lowers his open hands a little; the seated men look down, thoughtful, with closed lips." + LIPS + OIL)
S('H39a', "Close view of {GAMALIEL}, silent for a moment, one finger lifted, his eyes grave with warning. {ONE}. {CHBG}.",
  "He holds his finger lifted and looks gravely to the left, his lips closed. Exactly one man." + EYES)
S('H40a', "In {CHALL}: {CAIAPHAS}, sits with folded arms and nods once, unwillingly, to {GAMALIEL}, who stands beside him. {TWO} in front. {CHBG}. Medium view.",
  "The seated man nods once, stiffly; the standing old man bows his head a little. Exactly two men in front." + OIL)
S('H40b', "A dim stone yard: seen from behind, a guard in a brown tunic holds a whip of leather cords hanging down at his side; before him, small and in shadow, men in plain tunics stand facing a wall with their hands against it. No wounds, no blood, no bare backs.",
  "A still painting: nobody moves. The whip hangs straight down and stays still from the first moment to the last.")
S('H41a', "{PETER}, {JOHN_Z}, {JAMES_Z}, and {ANDREW}, come down the steps of the council building into bright morning light, weary, holding one another by the arms, their faces shining with quiet joy. {FOUR}. No wounds, no blood. {STBG}. Medium view.",
  "The four men stand close together on the steps, holding one another by the arms, and breathe deeply; one lifts his face. Their lips stay closed. Exactly four men." + EYES)
S('H42a', "In {COURTT}: {PETER}, and {ANDREW}, teach {LISTEN}, that has grown so large that it fills the whole court. Exactly two men on a low step. Wide view.",
  "The two men on the step stay where they stand, their arms hanging at their sides; the one with the thick dark beard speaks quietly, the other listens with closed lips. The crowd stands still." + LIPS + AIR + SKY)
S('H42b', "At evening in the open doorway of a small house {JOHN_Z}, speaks to a family: a father, a mother, a grandmother and two children, who listen with glad faces; one small clay lamp. Exactly six people. Medium view.",
  "The man speaks quietly with one open hand; the five others listen with closed lips. Exactly six people." + LIPS + OIL)

NOTES = {
 "Text": "Acts 5:1-42, every verse complete, cut from the BSB by program (%d words). Read verse by verse in the local snapshot; no slips found." % W,
 "Speakers": "PE Peter (voice of s08e08c), SA Sapphira, AN the angel of the Lord, OF the officers, ME the man who reports in 5:25, HP the high priest, GA Gamaliel. 'Peter and the other apostles replied' (5:29) is one voice, Peter's.",
 "Tags": "T from the text, I inferred, D dramatized. Still ids: E = 5:1-11, F = 5:12-16, G = 5:17-26, H = 5:27-42, then the verse number and a letter.",
 "I": "Faces, ages and clothes of Ananias, Sapphira and Gamaliel (new sheets) are not described in the text. The high priest is not named in this chapter; he is painted as Caiaphas (4:6 names both Annas and Caiaphas). The coins are plain. The tombs of husband and wife are rock tombs closed with a stone.",
 "choices": "How Ananias and Sapphira died is not explained: they lie still, without wound or blood, and nobody touches them. Whether Peter's shadow healed is left as the text words it. No unclean spirit is pictured. The angel is seen only from behind, without wings. 'Hanging Him on a tree' is a rough beam, a mallet and three nails, no figure; 'exalted to His right hand' is open sky with formless light. Theudas and Judas the Galilean are shown as memories; that Josephus dates a Theudas differently is not discussed. The flogging is a still yard seen from behind, no blow, no bare backs, no wounds. The council are individual men of their time, some enraged, one just; no caricature.",
 "Budget": "Written lean (about one still per 13 spoken words); generated from 25 Dec 2026.",
}
finish(ID, "Obey God Rather Than Men", "Acts 5", C, B, VO, [k + ': ' + v for k, v in NOTES.items()],
       ["Every spoken word is Scripture: Acts 5, complete.", "The imagery is artistic interpretation."],
       d['style'])
