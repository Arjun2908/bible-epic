#!/usr/bin/env python3
"""Builds episodes/s08e03a/episode.json (Mark 1:29-45; 2:1-17; 3:1-6). Run from the repo root. selects.json and fixes.py sit beside it."""
import json, sys, re, os
sys.path.insert(0, 'pipeline'); import bsb
ID = 's08e03a'; D = f'episodes/{ID}'; path = f'{D}/episode.json'
L = lambda u: json.load(open(f'episodes/{u}/episode.json'))
a = L('s08e01a'); b = L('s08e02b')
C = {'JESUS': a['characters']['JESUS'], **{k: b['characters'][k] for k in ['PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z']}}
C['LEVI'] = {"name": "Levi the tax collector", "ref": "refs/REF-MATTHEW.jpg", "voice": "bm_lewis 2",
  "desc": "Levi the son of Alphaeus, called Matthew, a first-century Galilean Jewish man of about thirty-five, slightly plump, with olive-brown skin, a round, clever, careful face with a double chin, a soft nose, tired, watchful light-brown eyes and neatly combed black hair, a short, well-trimmed black beard along a full jaw, wearing an ankle-length tunic of good moss-green wool with a yellow-ochre woven sash, a brown mantle, a plain bronze ring and leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'MEMORY', 'NOWRITE', 'CROWD', 'TEMPLE', 'PRIESTS', 'COURTBG']}
B.update({k: b['blocks'][k] for k in ['EMPTY', 'FOUR', 'GALILEE', 'GBG', 'CAPER', 'TASSEL']})
B.update({
 "SYNA": "inside a plain synagogue: a simple rectangular hall with walls of rough black basalt blocks, two rows of plain square stone pillars, stone benches along the walls and an earth floor, daylight from small high openings; no pictures, no statues, no writing, no candlesticks",
 "SYNBG": "Behind there is only a wall of rough black basalt blocks, out of focus: indoors, no pictures, no writing",
 "PHOUSE": "inside a simple fisherman's house with walls of rough black basalt stone, a low flat roof of wooden beams and branches, an earth floor, clay jars and a woven mat; no pictures, no writing",
 "PBG": "Behind there is only a wall of rough black basalt stone in shadow, out of focus: indoors, no pictures, no writing",
 "MOTHERL": "Simon's mother-in-law, a sturdy Galilean Jewish woman of about sixty with olive-brown skin, a broad, lined, kindly face, grey hair under a cream linen head shawl, in an ankle-length long-sleeved dress of dark-brown wool closed to the neck",
 "SICK": "sick people of the town, Jewish men, women and children in plain wool clothes: a blind old man led by a boy, a lame man on wooden crutches, a pale woman lying on a mat, a feverish child in its mother's arms; no wounds, no sores",
 "STREET": "a narrow street of Capernaum between low, flat-roofed houses of black basalt stone",
 "LEPER": "a leper, a thin Jewish man of about forty with uncombed dark hair and a matted dark beard, his face and arms covered with dull whitish patches, wrapped in a torn grey-brown wool cloak",
 "CLEAN": "a thin Jewish man of about forty with uncombed dark hair and a matted dark beard, his face, arms and hands now covered with clear, smooth, healthy olive-brown skin, wrapped in a torn grey-brown wool cloak",
 "PARA": "the paralytic, a thin, pale Jewish man of about thirty with a short brown beard and brown hair, in a plain cream wool tunic, lying flat on his back on a mat",
 "FOURM": "four strong Galilean men, bearded, in knee-length tunics of brown, grey, dull green and dull red wool",
 "MAT": "a mat of thick plaited straw with a rope at each of its four corners",
 "SCRIBES": "scribes, grave, dignified Jewish men with long, well-combed grey and black beards, in ankle-length tunics of dark grey and brown wool and long tasselled mantles of dark blue and black with cloth wound round their heads",
 "BOOTH": "a small open toll booth beside a lakeside road: a rough wooden table under a roof of palm mats on four posts, with small heaps of plain bronze and silver coins, a clay jar and a wooden box",
 "GUESTSL": "tax collectors in good coloured wool tunics and poor, ill-reputed townspeople in shabby clothes, Jewish men and a few women of mature age, fully and modestly dressed",
 "LROOM": "the open inner courtyard of a well-to-do house of black basalt stone in the evening, lit by small clay oil lamps, with low wooden tables surrounded by mats and cushions on the floor, with bread, bowls of stew, fruit and clay cups; no arches, no columns",
 "WMAN": "a Jewish working man of about thirty-five with olive-brown skin, a broad, honest, anxious face, short black hair and a full black beard, in a knee-length tunic of plain rust-coloured wool, his right hand thin, shrunken and curled stiffly against his chest",
 "WHOLE": "a Jewish working man of about thirty-five with olive-brown skin, a broad, honest face, short black hair and a full black beard, in a knee-length tunic of plain rust-coloured wool, both his hands strong and healthy",
 "HERODIANS": "Herodians, clean-shaven or short-bearded wealthy men in fine white tunics and wine-red mantles with short, oiled black hair",
 "LAKE": "the Sea of Galilee: a wide, calm blue lake with green and tawny hills round it and a stony shore",
 "NOROME": "No soldiers and no Romans",
})
VO = {"JS": b['voices']['JS'], "PE": "am_onyx 1", "LE": "am_echo", "SC": "bm_daniel -1", "CR": "am_michael"}
SP = {(1, 37): 'PE', (1, 38): 'JS', (1, 40): 'LE', (1, 41): 'JS', (1, 44): 'JS', (2, 5): 'JS', (2, 7): 'SC', (2, 8): 'JS', (2, 9): 'JS', (2, 10): 'JS', (2, 11): 'JS', (2, 12): 'CR', (2, 14): 'JS', (2, 16): 'SC', (2, 17): 'JS', (3, 3): 'JS', (3, 4): 'JS', (3, 5): 'JS'}
beats = []; inq = False; said = 0
for ch, x, y in ((1, 29, 45), (2, 1, 17), (3, 1, 6)):
    for v in range(x, y + 1):
        t = bsb.verse('MRK', ch, v); segs = []
        for part in re.split('([“”])', t):
            if part == '“': inq = True
            elif part == '”': inq = False
            elif part.strip(): segs.append({"sp": SP[ch, v] if inq else 'N', "text": part.strip()}); said += len(part.split())
        beats.append({"id": f"b{ch}_{v:02d}", "ref": {"book": "MRK", "ch": ch, "v": [v, v]}, "segs": segs})
assert not inq; print(len(beats), 'beats', said, 'words')

stills, clips = [], []
AIR = " The air stays clear: no dust, no smoke, no mist."
EYES = " Eyes stay natural and do not glow."
ST = " Camera holds perfectly steady: no zoom, no push-in, no pull-back. Keep the oil-painting look and the same faces. No new people or objects appear."
LIPS = " His lips barely part: his mouth never opens wide and no teeth show."
MANT = " The cream mantle hangs still; it does not blow, lift or spread."
LIGHT = " The light stays exactly as it is painted: no sun disc, no rays, no beams, no shape in it."
FROZEN = " Everything else in the picture is a still painting and stays exactly as it is painted."
def S(i, tag, refs, prompt, motion, dur=6):
    if 'JESUS' in refs: prompt += " {NOHALO}."
    stills.append({"id": i, "tag": tag, "refs": refs, "prompt": prompt})
    if tag != 'REF': clips.append({"id": "V-" + i, "from": i, "duration": dur, "prompt": "Animate this painting. " + motion + ST})
S('REF-MATTHEW', 'REF', [], "Character reference sheet of {LEVI}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.", '')

# ===== Mark 1:29-45
S('A29a', 'T', ['JESUS', 'PETER', 'JAMES_Z', 'JOHN_Z'], "In {STREET}, bright day: {JESUS}, walks in front, and beside and behind him walk {PETER}, {JAMES_Z}, and {JOHN_Z}. {FOUR}: four men. Medium-wide view.",
  "The four men walk slowly forward two steps and stay fully in the picture. Exactly four men." + MANT + AIR)
S('A29b', 'T', ['PETER', 'JESUS'], "At a low open doorway in a wall of black basalt stone: {PETER}, on the left, holds the plain wooden door open and beckons with a worried face; {JESUS}, on the right, bends his head to enter. {TWO}. Medium view.",
  "Simon beckons once with his hand; the other man bends his head toward the doorway. Exactly two people." + MANT)
S('A30a', 'T', [], "{PHOUSE}: {MOTHERL}, lies on a low bed under a wool blanket, her face flushed with fever, her eyes closed. A younger woman in a grey-blue dress kneels beside her and lays a wet cloth on her forehead. {TWO}. Medium view.",
  "The sick woman breathes quickly with closed eyes; the younger woman holds the cloth on her forehead. No water drips. Exactly two people.")
S('A30b', 'T', ['ANDREW', 'JESUS'], "{PHOUSE}: {ANDREW}, on the left, speaks anxiously and points with an open hand toward a dim corner; {JESUS}, on the right, listens and looks where he points. {TWO}. Medium view.",
  "The tall man speaks a few quiet words, his hand held out; the other listens with closed lips. Exactly two people." + LIPS + MANT)
S('A31a', 'T', ['JESUS'], "{PHOUSE}: {JESUS}, bends down beside a low bed and takes the hand of {MOTHERL}, who lies in the bed and opens her eyes. {TWO}. Medium view.",
  "He holds her hand quietly and bends a little nearer; she looks up at him. Their hands stay together from start to finish. Exactly two people." + MANT)
S('A31b', 'T', [], "Close view: the strong brown hand of a working man, coming from a sleeve of undyed wool, clasps the wrinkled hand of an old woman, coming from a dark-brown sleeve. {HANDS}. A rough wool blanket behind.",
  "The two hands hold each other firmly; the old hand slowly closes. Exactly two hands.")
S('A31c', 'T', ['JESUS', 'PETER'], "{PHOUSE}: {MOTHERL}, well and smiling with closed lips, stands and sets a clay bowl and flat bread before {JESUS}, and {PETER}, who sit on a mat at a low table. {THREE}. Warm light. Medium-wide view.",
  "The old woman sets the bowl down and straightens up; the two men look up at her. Exactly three people." + MANT)
S('A32a', 'T', [], "Dusk after sunset over {CAPER}. From every lane tiny people come with small clay lamps toward one house. The sun is down; a last red band lies over the hills across the lake. Very wide view.",
  "The tiny people move slowly on; the small lamps stay small. The sun has already set and no sun disc appears." + AIR)
S('A32b', 'T', [], "At nightfall in {STREET}: {SICK}, are brought along by their families by the light of small clay oil lamps. Medium-wide view.",
  "The people walk slowly forward and stay fully in the picture; the small flames stay small." + AIR)
S('A33a', 'T', [], "Night: seen from a flat roof opposite, a dense crowd of {CROWD}, fills {STREET}, before one low doorway full of warm lamplight. Wide view.",
  "The crowd sways very slightly; everyone stays in place. The light in the doorway stays the same.")
S('A34a', 'T', ['JESUS'], "By lamplight at a low doorway: {JESUS}, lays his hand on the forehead of a feverish little girl of five in the arms of her mother, a woman in a grey-blue dress and linen head shawl. {THREE}. {PBG}. Medium-close view.",
  "He keeps his hand gently on the child's forehead; the child opens her eyes. Exactly three people." + MANT)
S('A34b', 'T', ['JESUS'], "By lamplight in a crowded street at night: {JESUS}, touches the closed eyes of a blind old man with a white beard with his fingertips. {TWO} near us; behind them only dim faces in the dark. Medium-close view.",
  "He holds his fingertips on the old man's closed eyelids, then the old man's face softens. Two people in front." + MANT)
S('A34c', 'T', ['JESUS'], "Night in {STREET}: a tormented man in a torn brown tunic crouches on the ground on the left with his hands over his ears; {JESUS}, stands on the right before him, calm and stern, one hand raised flat for silence. {TWO}. No creature, no spirit and no shadow figure is to be seen. Medium view.",
  "The standing man keeps his hand raised and still; the crouching man slowly lowers his hands from his ears and breathes out. No shape comes out of him. Exactly two people." + MANT)
S('A34d', 'I', [], "Late at night in {STREET}, families go home by lamplight: a man carries his own crutches on his shoulder and walks upright beside his laughing wife and child. {THREE}. Medium view.",
  "The man, the woman and the child walk slowly forward two steps, side by side. Exactly three people. Lips closed.")
S('A35a', 'T', ['JESUS'], "Deep blue darkness long before dawn, a few stars: far below in the background, behind him, lies {CAPER}, asleep and dark; in front {JESUS}, seen from the front, comes up a stony hill path toward us, away from the town. {ONE}. No sun, no dawn light, no bright horizon. Wide view.",
  "He walks slowly up the path toward us two steps and stays fully in the picture. The sky stays dark; no cloud appears." + MANT)
S('A35b', 'T', ['JESUS'], "Deep blue night before dawn in a lonely, stony place on a hill: {JESUS}, kneels in prayer with open hands, his face lifted, only faint starlight on him. {ONE}. No sun, no dawn, no bright horizon, no buildings. Medium-wide view.",
  "He kneels quietly and breathes, his face lifted, his lips closed." + MANT + LIGHT)
S('A36a', 'T', ['PETER', 'ANDREW', 'JOHN_Z'], "Grey early morning on a grassy hillside above the lake: {PETER}, in front, {ANDREW}, and {JOHN_Z}, climb the slope, looking about for someone. {THREE}. {GBG}. Medium-wide view.",
  "The three men climb two slow steps and look about. Exactly three men." + AIR)
S('A37a', 'T', ['PETER', 'JESUS'], "In a lonely, stony place on a hill at dawn: {PETER}, on the left, out of breath, points with one arm back down toward the lake and speaks; {JESUS}, on the right, has risen from prayer and looks at him kindly. {TWO}. No buildings. Medium view.",
  "The broad man speaks eagerly, his arm pointing back; the other listens with closed lips. Exactly two people." + LIPS + MANT)
S('A38a', 'T', ['JESUS'], "Close view from the chest up of {JESUS}, at dawn on a hill, speaking calmly and with purpose, looking to the left. {ONE}. {GBG}.",
  "He speaks a few calm words." + LIPS + MANT + EYES)
S('A38b', 'T', [], "Seen from a height at sunrise: {GALILEE}, and scattered through it on slopes and in valleys many small villages of flat-roofed stone houses. {NOPEOPLE}. No domes, no towers, no churches. Very wide view.",
  "The grass in the foreground stirs a little." + FROZEN)
S('A39a', 'T', ['JESUS'], "{SYNA}: {JESUS}, sits on a plain stone seat at the front and teaches with one open hand, and Jewish men and women sit on the benches and on the floor and listen. {TASSEL}. Wide view.",
  "He speaks quietly and moves his open hand a little; the people listen and stay seated." + MANT)
S('A39b', 'T', ['JESUS', 'PETER', 'JOHN_Z'], "{JESUS}, with {PETER}, and {JOHN_Z}, walks along a country road between green fields toward a small village of flat-roofed stone houses, and children run out to meet them. {TASSEL}. {GALILEE}. Wide view.",
  "The three men walk slowly forward; the children come toward them. All stay fully in the picture." + MANT + AIR)

S('A40a', 'T', ['JESUS'], "On an empty road outside a village: {LEPER}, has fallen on his knees on the ground on the left, his hands clasped, looking up; {JESUS}, stands on the right before him. {TWO}. {GBG}. Medium-wide view.",
  "The kneeling man pleads with clasped hands; the other stands still and looks down at him. Exactly two people. They do not touch." + MANT)
S('A40b', 'T', [], "Close view of the face of {LEPER}, looking up, begging, full of fear and hope. Head and shoulders only. {ONE}. {GBG}. No blood, no open sores.",
  "The man speaks a few pleading words." + LIPS + EYES)
S('A41a', 'T', ['JESUS'], "Close view of the face of {JESUS}, looking down with deep compassion, his eyes moist, lips closed. Head and shoulders only. {ONE}. {GBG}.",
  "He looks down and breathes slowly; his brow draws together in compassion. His lips stay closed. His face stays dry." + EYES)
S('A41b', 'T', ['JESUS'], "On a country road: {JESUS}, bends down on the right and lays his open hand on the shoulder of {LEPER}, who kneels on the left and shrinks a little, astonished to be touched. {TWO}. {GBG}. Medium view.",
  "The hand stays gently on the kneeling man's shoulder from start to finish; the kneeling man looks up. Exactly two people." + LIPS + MANT)
S('A42a', 'T', [], "Close view of two hands and forearms with clear, smooth, healthy olive-brown skin, coming from a torn grey-brown wool cloak, held up and turned over in wonder in clear sunlight. {HANDS}. Green hillside behind, out of focus.",
  "The two hands turn over slowly, palms up, and stay the same size and shape. Exactly two hands with five fingers each.")
S('A42b', 'T', [], "Close view of the face of {CLEAN}, laughing and weeping for joy with closed lips, one hand on his own cheek. {ONE}. {GBG}.",
  "The man touches his cheek and breathes deeply in wonder. Lips stay closed. His face stays exactly as wet or dry as it is painted.")
S('A43a', 'T', ['JESUS'], "On a country road: {JESUS}, on the right, stands very earnest and stern with one raised finger, and speaks to {CLEAN}, who stands on the left and listens. {TWO}. {GBG}. Medium view.",
  "He speaks earnestly and quietly, his finger raised; the other man listens and nods. Exactly two people." + LIPS + MANT)
S('A44a', 'T', [], "{IMAGINED}: before {TEMPLE}, {CLEAN}, holds out his bare forearm to one priest, a grey-bearded man in a white linen robe, a woven sash and a wound white linen turban, who examines it closely. {TWO}. Medium-wide view.",
  "The priest bends over the arm and looks at it; the other man holds it still. Exactly two people.")
S('A44b', 'T', [], "Close view: two living white-and-grey doves in a small round cage of woven willow twigs, and beside it on a stone a small bundle of cedar wood tied with scarlet yarn and green hyssop. {NOPEOPLE}. {COURTBG}.",
  "The two birds turn their heads a little inside the cage and stay in it." + FROZEN)
S('A45a', 'T', [], "In the middle of a village street of flat-roofed limestone houses {CLEAN}, stands with both arms spread and tells his story to an excited ring of {CROWD}. Medium-wide view.",
  "The man speaks eagerly and moves his open hands; the people around him listen and look at one another. Everyone stays in place.")
S('A45b', 'T', ['JESUS'], "In a lonely green valley with grey rocks far from any house: {JESUS}, sits on a stone and speaks, and from every side people come to him over the hills, singly and in small groups. {TASSEL}. No buildings. Very wide view.",
  "The far people walk slowly nearer and stay small; he sits still and speaks quietly." + MANT + AIR)

# ===== Mark 2:1-17
S('B01a', 'T', [], "Bright day over {CAPER}. People hurry along the lanes toward one house near the shore. Very wide view.",
  "The small figures hurry on in the direction they already face; the lake glitters calmly, no waves." + AIR)
S('B02a', 'T', ['JESUS'], "{PHOUSE}, packed full: {JESUS}, sits on a low stool in the middle and speaks, and men, women and children sit and stand pressed close together round him up to the walls. {TASSEL}. Wide view.",
  "He speaks quietly and moves one hand a little; the crowded people listen and stay in place." + MANT)
S('B02b', 'T', [], "Seen from behind, a dense crowd of {CROWD}, presses round the low open doorway of a house of black basalt stone and stands on tiptoe to hear. No gap anywhere. Medium-wide view.",
  "The people lean and stretch a little to hear; nobody turns round and nobody gets in.")
S('B03a', 'T', [], "In {STREET}: {FOURM}, one at each corner, carry {MAT}, between them, and on it lies {PARA}. Exactly five people: four men walking and one man lying. Medium-wide view.",
  "The four men walk slowly forward in step, each at his own corner; the man on the mat lies still. Exactly five people." + AIR)
S('B03b', 'T', [], "Close view of the face of {PARA}, looking up at the sky as he is carried, ashamed and hoping. Head and shoulders only. {ONE}.",
  "The man looks up and breathes; he blinks slowly. His lips stay closed." + EYES)
S('B04a', 'T', [], "Before the backs of a dense crowd at a doorway {FOURM}, stand with {MAT}, on which {PARA}, lies, and find no way through; one of them points up to the flat roof, to which an outside stair of stone leads. Medium-wide view.",
  "One man keeps pointing up at the roof; the others look up. The man on the mat lies still. The crowd does not turn round.")
S('B04b', 'T', [], "On the flat roof of a low basalt house: {FOURM}, kneel and with their bare hands lift away dried clay, reeds and branches and lay open a square hole between the beams; the hole is dark, only black shadow is in it: no light, no fire, no glow, no smoke and no dust comes out of it. Bright midday sun. Beside them on his mat lies {PARA}. The blue lake behind. Medium-wide view.",
  "The men lift the reeds away with their hands and lay them aside; the hole stays the same size. The man on the mat lies still. No tools.")
S('B04c', 'T', [], "Seen from below, from inside a dark, crowded house: a square opening in a ceiling of beams and branches, bright sky in it, and four bearded men look down through it. {PBG}. Exactly four faces. Medium view.",
  "The four men look down through the opening; a few crumbs of clay lie on the beams. Exactly four men. Nothing falls toward us.")
S('B04d', 'T', ['JESUS'], "{PHOUSE}, crowded: {MAT}, with {PARA}, on it hangs level on four ropes below a square opening in the ceiling, halfway down in a shaft of daylight; {JESUS}, stands below at the side and looks up. The crowd has drawn back in amazement. {TASSEL}. Wide view.",
  "The mat sinks very slowly a little lower and stays level; the man lies still on it. The people look up. The four ropes stay tight." + MANT)
S('B05a', 'T', ['JESUS'], "{PHOUSE}: {JESUS}, has lifted his face and looks up toward the opening in the roof with a glad, warm look, lips closed, daylight on his face. {ONE} near us. Medium-close view.",
  "He looks up and his face grows warm; his lips stay closed." + EYES + MANT)
S('B05b', 'T', ['JESUS'], "{PHOUSE}: {PARA}, lies on the mat on the floor on the left; {JESUS}, kneels on one knee beside him on the right and speaks to him gently. {TWO} near us, the crowd dim behind. Medium view.",
  "He speaks gently and looks at the man on the mat, who looks up at him. The man on the mat does not move." + LIPS + MANT)
S('B06a', 'T', [], "Three {SCRIBES}, sit side by side on a bench along a wall of black basalt stone with hard, closed faces and folded arms, their eyes narrowed. {THREE}. {PBG}. Medium view.",
  "The three men sit still; one glances at his neighbour. Mouths stay closed. Exactly three men.")
S('B07a', 'T', [], "Close view of the face of one grey-bearded scribe, an old Jewish man with a dark cloth wound round his head, shocked and indignant, his lips pressed together, thinking. Head and shoulders only. {ONE}. {PBG}.",
  "The old man's brow draws together; he breathes in sharply through his nose. His lips stay pressed together." + EYES)
S('B08a', 'T', ['JESUS'], "{PHOUSE}: {JESUS}, turns his head and looks straight and calmly at three {SCRIBES}, who sit on a bench at the right and start in surprise. Exactly four people near us. Medium view.",
  "He looks at them steadily and speaks a few calm words; the three seated men look at him with closed mouths." + LIPS + MANT)
S('B09a', 'T', ['JESUS'], "Close view from the chest up of {JESUS}, asking a question, one open hand held out, his look clear and searching. {ONE}. {PBG}.",
  "He speaks calmly, his open hand held out and empty." + LIPS + EYES + MANT)
S('B09b', 'I', [], "Close view of two thin, motionless legs in a cream wool tunic to the knees lying side by side on a mat of plaited straw on an earth floor. No faces, no other people. Dim light.",
  "The legs lie completely motionless. Only the light on the straw is alive, very slightly.")
S('B10a', 'T', ['JESUS'], "{PHOUSE}: {JESUS}, has risen and stands upright beside the mat on the floor in a shaft of daylight from the open roof, and looks from the scribes at the right to {PARA}, who lies at his feet on the left. The crowd holds its breath behind. {TASSEL}. Wide view.",
  "He stands still and turns his face slowly from the right to the man at his feet. Everyone else is quiet." + MANT)
S('B11a', 'T', ['JESUS'], "Close view from the chest up, seen slightly from below: {JESUS}, looks down toward someone lying at his feet outside the picture and holds out his open hand with the palm up, commanding and kind. {ONE}. {PBG}. No leaves, no trees.",
  "He speaks one firm word and lifts his open hand slightly." + LIPS + MANT + EYES)
S('B12a', 'T', [], "{PHOUSE}: {PARA}, but now he pushes himself up from the mat with both arms, his feet already flat on the ground, his face full of astonishment. {ONE} near us, the crowd dim behind. Medium view.",
  "The man slowly rises a little higher on his arms and looks down at his own feet. Exactly one man in front.")
S('B12b', 'T', [], "A thin Jewish man of about thirty with a short brown beard and brown hair, in a plain cream wool tunic, stands upright on his own feet with a rolled straw mat under one arm, and the amazed crowd in a low stone house makes way for him on both sides. Medium-wide view.",
  "The man walks two slow steps toward us with the rolled mat under his arm and stays fully in the picture; the people look at him in wonder.")
S('B12c', 'T', [], "In bright sun in {STREET}: a thin Jewish man of about thirty with a short brown beard, in a plain cream wool tunic, a rolled straw mat on his shoulder, and {FOURM}, embrace and laugh with lifted faces. Exactly five men. Medium view.",
  "The five men hold one another by the shoulders and rejoice, lips closed. Exactly five men.")
S('B12d', 'T', [], "{CROWD}, stand in a low stone house under an opening in the roof, their faces lifted into the daylight, some with raised open hands, praising God in amazement. {FORMLESS}. Every hand is empty. Medium-wide view.",
  "The people look up and lift their open hands; everyone stays in place." + LIGHT)
S('B13a', 'T', ['JESUS'], "On the stony shore of {LAKE}, in the morning: {JESUS}, stands at the water's edge and teaches a great crowd of {CROWD}, that sits and stands on the shore before him. {TASSEL}. Wide view.",
  "He speaks and moves one open hand; the crowd listens and stays in place. The lake lies calm and flat: no waves, no foam." + MANT)
S('B14a', 'T', ['LEVI'], "{BOOTH}, and at the table sits {LEVI}, and counts coins with a bored, lonely face, while a poor fisherman turns away from him with a bitter look. {TWO}. The blue lake behind. {NOWRITE}. {NOROME}. Medium-wide view.",
  "The seated man pushes one coin slowly across the table; the fisherman stands turned away. The coins stay the same size and number. Exactly two people.")
S('B14b', 'T', ['JESUS', 'LEVI'], "{BOOTH}: {JESUS}, stands before the table on the left and looks at {LEVI}, who sits behind it on the right and looks up, startled. {TWO}. {NOWRITE}. Medium view.",
  "He speaks two quiet words; the seated man looks up at him and does not move. Exactly two people." + LIPS + MANT)
S('B14c', 'T', ['LEVI'], "Close view of the face of {LEVI}, looking up, amazed and moved that he is meant. Head and shoulders only. {ONE}. Behind him only palm mats and blue lake, out of focus.",
  "The man looks up and breathes; his eyes grow wide and then soft. Lips stay closed." + EYES)
S('B14d', 'T', ['JESUS', 'LEVI'], "On a lakeside road: {JESUS}, walks ahead, seen from behind, and {LEVI}, seen from behind and from the side, follows him with empty hands; behind them at the right the toll booth stands empty with the coins still on its table. {TWO}. {NOWRITE}. Wide view.",
  "The two men walk slowly on, away from the booth; nobody turns round. Exactly two people." + MANT + AIR)
S('B14e', 'I', [], "Close view of small heaps of plain bronze and silver coins and an open wooden money box left behind on a rough wooden table, a pushed-back stool behind it. {NOPEOPLE}. No writing and no faces on the coins. The blue lake behind, out of focus.",
  "Nothing moves; the coins stay exactly as they are painted.")
S('B15a', 'T', ['JESUS', 'LEVI'], "{LROOM}: {JESUS}, reclines on a mat on the floor at a low table, leaning on his left arm, among many {GUESTSL}, and {LEVI}, beside him holds out a dish of bread to him. {TASSEL}. Wide view.",
  "The host holds out the dish; the guests talk quietly and eat. The small flames stay small. Everyone stays in place." + MANT)
S('B15b', 'T', ['PETER', 'ANDREW'], "{LROOM}: {PETER}, and {ANDREW}, sit on mats at a low table, a little stiff and unsure, between two tax collectors in good coloured wool tunics who pass them a bowl. Exactly four men. Medium view.",
  "One tax collector holds the bowl out; the broad man takes hold of its rim. Exactly four men. Lips closed.")
S('B15c', 'I', ['JESUS'], "Close group at a low table by lamplight: {JESUS}, listens with full attention and a slight smile, lips closed, to an old, shabby man with a scarred, sad face and thin white hair, who tells him his story. {TWO}. {PBG}. Medium-close view.",
  "The old man speaks quietly and looks at his hands; the other listens and nods slowly. Exactly two people." + MANT)
S('B16a', 'T', [], "At the open gate of a courtyard at evening, seen from inside: three {SCRIBES}, stand outside in the dusk and look in with raised brows and disgusted faces at the lamplight. {THREE}. Medium view.",
  "The three men stand still and look in; one draws his mantle closer round himself. They do not enter. Exactly three men.")
S('B16b', 'T', ['PETER', 'JOHN_Z'], "In a dusky doorway: one grey-bearded man of the {SCRIBES}, on the left speaks reproachfully with one hand pointing toward the lamplight inside; {PETER}, and {JOHN_Z}, on the right look at him, embarrassed. {THREE}. Medium view.",
  "The old scribe speaks reproachfully, his hand pointing inside; the two others listen with closed lips. Exactly three men." + LIPS)
S('B17a', 'T', ['JESUS'], "{LROOM}: {JESUS}, seated on a mat at the low table, has turned his head and speaks calmly toward the gate, one hand open. Around him the guests have fallen silent and look at him. {TASSEL}. Medium view.",
  "He speaks calmly, his hand open; the guests look at him in silence." + LIPS + MANT)
S('B17b', 'I', [], "{IMAGINED}: a physician, an old Jewish man with a white beard and a brown mantle, kneels beside a sick man on a mat in a poor room and holds a small clay cup to his lips. {TWO}. {PBG}. Medium view.",
  "The old man holds the cup still at the sick man's lips. Nothing spills. Exactly two people.")
S('B17c', 'T', ['LEVI'], "Close view from the chest up of {LEVI}, by lamplight, hearing words that lift a burden from him, his eyes moist, lips closed. {ONE}. {PBG}.",
  "The man listens and slowly lowers his eyes; his shoulders sink in relief. Lips stay closed. His face stays exactly as it is painted." + EYES)

# ===== Mark 3:1-6
S('C01a', 'T', ['JESUS'], "{SYNA}: {JESUS}, comes in through the plain doorway from the bright day, seen from inside; men on the benches turn their heads toward him. {TASSEL}. Wide view.",
  "He takes two slow steps into the hall and stops; the seated men look at him." + MANT)
S('C01b', 'T', [], "{SYNA}: {WMAN}, sits alone at the end of a stone bench and tries to hide his hand in the fold of his tunic. {ONE} near us. Medium view.",
  "The man sits with lowered eyes and covers his right hand with his left. The right hand stays small and curled.")
S('C02a', 'T', [], "Four {SCRIBES}, sit together on a stone bench against a wall of black basalt blocks and watch someone out of the picture with cold, sharp eyes. {FOUR}. {SYNBG}. Medium view.",
  "The four men watch without moving; their eyes follow someone slowly. Mouths stay closed. Exactly four men.")
S('C03a', 'T', ['JESUS'], "{SYNA}: {JESUS}, stands in the middle on the left and beckons with an open hand; {WMAN}, on the right, has risen from the bench and stands before everyone, uneasy. Seated men watch from the benches. {TASSEL}. Medium-wide view.",
  "He beckons once with his open hand; the other man stands still, his right hand curled against his chest." + MANT)
S('C04a', 'T', ['JESUS'], "Close view from the chest up of {JESUS}, in a dim hall, asking a grave question, looking to the right at people out of the picture. {ONE}. {SYNBG}.",
  "He speaks gravely and looks from one to another." + LIPS + EYES + MANT)
S('C04b', 'T', [], "Close view along a stone bench: five Jewish men with full beards and dark mantles sit side by side and say nothing; some look at the floor, some away. Exactly five men. {SYNBG}.",
  "The men sit in silence; one lowers his eyes. Mouths stay closed. Exactly five men.")
S('C05a', 'T', ['JESUS'], "Close view of the face of {JESUS}, looking round with anger and deep sorrow together, brows drawn, lips closed. Head and shoulders only. {ONE}. {SYNBG}.",
  "He looks slowly from left to right, his brows drawn, his lips closed. His face stays dry." + EYES)
S('C05b', 'T', ['JESUS'], "{SYNA}: {JESUS}, on the left, stands with his arms at his sides and speaks; {WHOLE}, on the right, stretches his right arm straight out before him with open fingers and stares at his hand. {TWO} near us, seated men behind. They do not touch. {TASSEL}. Medium view.",
  "The man on the right holds his arm stretched out and slowly spreads and closes his fingers; the other stands still, his arms at his sides. They do not touch." + MANT)
S('C05c', 'T', [], "Close view of a strong, healthy working man's right hand, whole and well, stretched out with open fingers in a beam of daylight, coming from a rust-coloured wool sleeve. {HANDS}. One hand only. {SYNBG}.",
  "The fingers slowly close to a fist and open again. One hand with five fingers, always the same size.")
S('C06a', 'T', [], "Three {SCRIBES}, stride out of the plain doorway of a black basalt synagogue into harsh sunlight with dark, angry faces. {THREE}. {NOWRITE}. Medium-wide view.",
  "The three men take two quick steps forward and stop, fully in the picture. Exactly three men." + AIR)
S('C06b', 'T', [], "In a shadowy lane between basalt walls two {SCRIBES}, on the left, and two {HERODIANS}, on the right, put their heads together and whisper. {FOUR}. {NOROME}. No weapons. Medium view.",
  "One of the men whispers behind his hand; the others listen, their faces a hand's breadth apart. Exactly four men.")
S('C06c', 'I', ['JESUS'], "Toward evening: {JESUS}, walks alone along the stony shore of {LAKE}, seen from the side and from far off, small under a wide, darkening sky. {ONE}. No buildings. Very wide view.",
  "He walks slowly on and stays small. The lake lies calm and flat: no waves, no foam. No sun disc appears." + MANT)

NOTES = [
 "Text: Mark 1:29-45, 2:1-17 and 3:1-6 in full as listed in the spine (40 verses, one beat per verse, nothing added, skipped or abridged), cut from the BSB by program. The order between the Gospels is a choice of the season 8 harmony, not a claim about chronology. Every verse was read; no slips found.",
 "Speakers: N narrator, JS Jesus, PE Simon (1:37, for himself and his companions), LE the leper, SC the scribes (2:7 their thoughts, 2:16), CR the people (2:12).",
 "Still ids: A = Mark 1, B = Mark 2, C = Mark 3, then verse and letter; clips are V-<still id>. Tags: T from the text, I inferred, D dramatized, REF character sheet (no clip).",
 "Jesus is REF-JESUS with the season's description; the Gospels describe no one's looks, so every face is I. New sheet: refs/REF-MATTHEW.jpg (LEVI). Mark calls him Levi son of Alphaeus, Matthew 9:9 calls the man at the booth Matthew; the sheet serves both, following the common identification (I), and this unit speaks only the name Levi. PETER, ANDREW, JAMES_Z and JOHN_Z are the sheets of s08e02b.",
 "Healing is never shown as an effect: before and after are two pictures. No light comes from hands. 1:34 and 1:39 demons are never pictured: only a tormented man and then a quiet one. 1:40 the disease is dull pale patches, no sores; what illness 'leprosy' covers is not discussed. 1:41 the BSB reads 'moved with compassion'. 1:44 the offering is the two birds, cedar, scarlet yarn and hyssop of Leviticus 14:4.",
 "2:1 'He was home': painted as Simon's house in Capernaum (I). 2:4 a flat roof of beams, reeds and clay, opened by hand; the outside stair is I. Exactly four men carry the mat. 2:7 the scribes think and do not speak: their mouths are closed while the voice is heard. 2:15 the meal is on floor mats at low tables, 'sinners' are poor and ill-reputed townspeople, modestly dressed, without stating what their sins were.",
 "3:1-6 Jesus does not touch the withered hand: it is healed as the man stretches it out (3:5). 3:6 'Pharisees with the Herodians': the Herodians are wealthy men in fine clothes (I). The scribes and Pharisees are painted as dignified men with natural faces, never as caricatures; Jesus, his disciples and the crowds are Jews like them.",
]
SEL = f'{D}/selects.json'
ep = {"id": ID, "title": "Authority in Galilee", "passage": "Mark 1:29-45; 2:1-17; 3:1-6", "translation": "BSB", "takes": 3, "style": a['style'], "characters": C, "blocks": B, "voices": VO,
      "beats": beats, "stills": stills, "clips": clips, "shots": [], "selects": json.load(open(SEL)) if os.path.exists(SEL) else {}, "cues": {}, "card_title": "Authority in Galilee",
      "card_notes": ["Every spoken word is Scripture: Mark 1:29-45; 2:1-17; 3:1-6, complete.", "The imagery is artistic interpretation."], "notes": NOTES}
if os.path.exists(f'{D}/fixes.py'): exec(open(f'{D}/fixes.py').read())
ids = [s['id'] for s in stills]; assert len(set(ids)) == len(ids)
for s in stills:
    for k in re.findall(r'\{(\w+)\}', s['prompt']): assert k in C or k in B, (s['id'], k)
    if s['tag'] != 'REF':
        for c in C: assert (('{' + c + '}') in s['prompt']) == (c in s['refs']), (s['id'], c)
json.dump(ep, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(stills), 'stills', sum(c['duration'] for c in clips), 'clip seconds')
