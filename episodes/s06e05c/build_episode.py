#!/usr/bin/env python3
"""Builds episodes/s06e05c/episode.json (2 Kings 25 with 2 Chronicles 36:15-16, 21; a lite unit). Run from the repo root."""
import sys, json; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's06e05c'; b = L('s06e05b'); t = L('s05e06c'); j = L('s04e02c')
C = {k: b['characters'][k] for k in ['TEMPLE_P', 'NEBUCH', 'ZEDEK', 'JEHOIACHIN']}
C['SEA'] = t['characters']['SEA']
C['ZEDEK_32'] = {"name": "King Zedekiah in his last year", "ref": "refs/REF-ZEDEKIAH-LAST.jpg", "voice": "am_echo", "desc": "King Zedekiah in his last year, a short, slight man of thirty-two who looks older, with narrow, hunched shoulders and warm olive-brown Near Eastern skin, a small, round face, now hollow-cheeked, with a weak, receding chin, a large, curved nose, big ears and uneasy, very dark eyes with dark rings under them, close-cropped, tightly curled black hair and a thin, short black beard, a narrow gold band round his head, wearing an ankle-length robe of dull violet wool with a grey border and a short grey shoulder cape"}
C['NEBUZAR'] = {"name": "Nebuzaradan captain of the guard", "ref": "refs/REF-NEBUZARADAN.jpg", "voice": "", "desc": "Nebuzaradan, captain of the guard of the king of Babylon, a hard, upright soldier of about fifty with light-brown skin, a lean, scarred face with a broken nose, watchful grey-black eyes and a short, square, curled black beard with grey in it, short curled black hair, wearing a knee-length fringed tunic of black wool under a coat of small bronze scales, a dark-red cloak over one shoulder, a wide leather belt with a short sword in its sheath and laced leather boots; bareheaded"}
C['GEDALIAH'] = {"name": "Gedaliah son of Ahikam", "ref": "refs/REF-GEDALIAH.jpg", "voice": "am_michael", "desc": "Gedaliah son of Ahikam, a gentle, broad-faced Judean man of about forty-five with olive-brown skin, a short, wide nose, kind, trusting brown eyes with laughter lines, curly black hair with grey threads and a full, round black beard, wearing an ankle-length robe of plain brown wool with an olive-green mantle and leather sandals"}
C['JEHOIACHIN_55'] = {"name": "Jehoiachin after thirty-seven years in prison", "ref": "refs/REF-JEHOIACHIN-OLD.jpg", "voice": "", "desc": "Jehoiachin after thirty-seven years in prison, a thin, stooped man of fifty-five with pale olive-brown, deeply lined skin, a narrow face with large, tired brown eyes and a small, straight nose, long, thin, grey hair and a long, straggling grey beard, barefoot, wearing one coarse, ragged, grey-brown prison tunic to below the knees"}
B = {k: j['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS']}
B.update({k: b['blocks'][k] for k in ['NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JERU', 'TCOURT', 'JUDAH', 'BABYLON', 'GUARDJ', 'BABSOL', 'BABOFF', 'EXILESJ']})
B.update({
 "WALLJ": "the high city wall of Jerusalem of rough, pale golden limestone blocks; no round towers, no arches",
 "SIEGE": "a huge Babylonian siege camp of brown tents and earth ramps all round the city hill, with countless watch fires",
 "RIBLAH": "a royal war camp on a green plain below snow-covered mountains, with one great dark-red tent and rows of brown tents",
 "TENTBG": "Behind there is only the dark-red wool cloth of the great tent",
 "MIZPAH": "Mizpah, a small, plain hill town of grey stone with a thick wall",
 "BHALL": "a hall in the palace of Babylon with high walls of plain blue glazed bricks and a floor of tan bricks",
})
VO = {"GE": "am_michael"}
def v(bk, ch, x, y, **sp): beats([(bk, ch, x, y)], {(bk, ch, int(k[1:])): s for k, s in sp.items()})
v('2CH', 36, 15, 16); v('2KI', 25, 1, 13); v('2KI', 25, 15, 15); v('2KI', 25, 21, 21); v('2CH', 36, 21, 21); v('2KI', 25, 22, 22); v('2KI', 25, 24, 30, v24='GE')
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people'}
def M(i, prompt, motion='', k=None, tag='T'):
    end = '' if motion == '' else (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + FROZEN
    S(i, prompt, motion + end if motion else '', tag, 5)
F = " Their mouths stay closed."; LP = " The lips barely part."
SH = " On the left the whole figure from the top of his head down to his feet stands completely inside the picture, small enough that there is empty background above his head and below his feet; on the right the head-and-shoulders portrait of the same man. Plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}."
for k in ['NEBUZAR', 'GEDALIAH']: REF(C[k]['ref'][5:-4], "Character reference sheet of {" + k + "}." + SH)
REF('REF-ZEDEKIAH-LAST', "Character reference sheet of " + C['ZEDEK_32']['desc'] + "." + SH, ['ZEDEK'])
REF('REF-JEHOIACHIN-OLD', "Character reference sheet of " + C['JEHOIACHIN_55']['desc'] + "." + SH + " Thirty-seven years have passed since the attached portrait: the youth has become an old, grey, bearded man.", ['JEHOIACHIN'])

# ===== C: 2 Chronicles 36:15-16
M('C15a', "In a busy street of Jerusalem an old, white-bearded prophet in a coarse brown cloak lifts both arms and pleads with the people; most of the {JUDAH}, walk past him. A plain stone wall behind. {NOHALO}. Medium-wide view.", "The old man pleads with lifted arms; the people near him turn their faces away." + LP)
M('C15b', "Close view of the old, white-bearded prophet in a coarse brown cloak, tears of compassion in his eyes. {ONE}. A plain stone wall behind him. {NOHALO}.", "He looks before him, full of sorrow, and breathes slowly. His face stays exactly as wet as it is painted.", 1)
M('C16a', "Three richly dressed men of Judah with wine cups laugh at the old prophet in the brown cloak, who stands before them with bowed head. {FOUR}: four men. {JERU}, far off. Medium view.", "The three men laugh and one points at the old man; he stands still with bowed head.", 4)
M('C16b', "A black thunderstorm sinks slowly down over {JERU}. {EMPTY}. Very wide view.")

# ===== A: 2 Kings 25
M('A01a', "{NEBUCH}, rides in a two-wheeled chariot at the head of an immense army of {BABSOL}, over a ridge, and {JERU}, lies before him in the winter light. Wide view.", "The horses stand and toss their heads; the king looks at the city. The army stands still.")
M('A01b', "{SIEGE}. In the middle on its hill {JERU}. Dusk. {EMPTY}. Very wide view.")
M('A02a', "On top of {WALLJ}, exhausted {GUARDJ}, lean on the parapet and look down at the enemy's fires in the evening. {FOUR}: four men. {GRAVE}. Medium view.", "They lean on the wall and look down; one lets his head sink." + F, 4)
M('A03a', "In an empty street a thin mother with sunken cheeks sits against a wall and holds two quiet, thin children in her arms; an empty bowl lies before her. {THREE}. {GRAVE}. Medium view.", "She sits still and holds the children; they breathe quietly." + F, 3)
M('A03b', "Close view of an empty clay bowl held by the thin hands of a child. {HANDS}: exactly two hands.")
M('A04a', "Night: a wide breach has been broken in {WALLJ}, and through dust and torchlight {BABSOL}, climb over the rubble into the city. Medium-wide view.", "The soldiers climb slowly over the rubble; the torches flicker and stay the same size.")
M('A04b', "Moonless night: {ZEDEK_32}, a dark cloak over his head, slips through a narrow gate between two high walls with a few {GUARDJ}. Medium view.", "The king looks back over his shoulder; the soldiers crouch and wait." + F)
M('A05a', "Dawn on a flat, bare, tan plain with a few palm trees: riders on horses, dark against the light, gallop after a small group of fleeing men on foot. Seen from the side. Wide view.", "The riders gallop on; the men run.")
M('A05b', "{ZEDEK_32}, alone, has fallen on his knees on the bare plain, breathless, and lifts one hand; round him stand the legs of horses and the points of lowered spears. {ONE}. Medium view.", "He kneels and breathes heavily, his hand lifted; the spears do not move.", 1)
M('A06a', "In {RIBLAH}: {ZEDEK_32}, stands with bound hands and bowed head before {NEBUCH}, who sits on a high chair before the great tent and looks down on him. {TWO}: two men. Medium-wide view.", "The king on the chair speaks coldly; the bound man does not lift his head." + LP, 2)
M('A07a', "Close view of {ZEDEK_32}, whose eyes are wide open in unspeakable horror at something outside the picture; his mouth is open without a sound. {ONE}. {TENTBG}. {NOBLOOD}.", "He stares and trembles; his head does not move.", 1)
M('A07b', "Three small princely robes of violet and yellow wool with thin gold belts lie empty in the dust before the feet of soldiers in laced boots. {NOBLOOD}. No bodies. Low view.", '', tag='I')
M('A07c', "Close view of two hands locked in heavy bronze shackles with a short chain, on a grey, torn mantle. {HANDS}: exactly two hands. {NOBLOOD}.")
M('A07d', "Seen from behind, a stooping man in a violet robe with a strip of cloth tied round his head over his eyes walks in bronze chains among {BABSOL}, along an endless road into the evening. Wide view.", "They walk slowly on, away from us, always seen from behind.")
M('A08a', "{NEBUZAR}, on a black horse rides through the broken gate of Jerusalem, followed by {BABSOL}, with torches. Medium-wide view.", "The horse takes one slow step; he looks round coldly.")
M('A09a', "Night: {TEMPLE_P}, burns: flames burst from the porch and the roof, and black smoke hides the stars. {NOPEOPLE}. Wide view.", "The flames burn on the roof and in the porch and stay the same size; the smoke stands dark in the sky. No explosion.", 0)
M('A09b', "Close view of a cedar wall panelled with gold on which fire creeps upward; drops of melting gold run down. {NOPEOPLE}.")
M('A09c', "The whole city of Jerusalem burns on its hill in the night, seen from the Mount of Olives; on the slope in front a few people kneel with torn clothes. Very wide view.", "The far fires glow and stay the same size; the people in front rock with grief.")
M('A10a', "{BABSOL}, lever great stone blocks out of the top of {WALLJ}, with iron bars, and blocks crash down in dust. Medium-wide view.", "The men push on the bars; the blocks stay where they are painted.")
M('A11a', "A long line of {EXILESJ}, bound together with ropes, walks past us between {BABSOL}, with bowed heads; an old man is led by a young woman. {GRAVE}. Medium-wide view.", "The people walk slowly past, their heads bowed." + F)
M('A11b', "Close view of a woman of Judah in a grey-blue head scarf who looks back over her shoulder, smoke and fire mirrored in her wet eyes. {ONE}. Dark evening sky behind her.", "She looks back and does not move; the wind stirs her head scarf." + F, 1)
M('A12a', "In a terraced vineyard before the ruins of the city three poor, ragged peasants, a man and two women, begin to dig the ground again. {THREE}. Grey morning. Medium-wide view.", "They bend over the earth and dig slowly.", 3)
M('A13a', "In {TCOURT}, dozens of {BABSOL}, pull with ropes at one gigantic round bronze pillar, which already leans; behind it the burnt-out, blackened temple. Medium-wide view.", "The men pull at the ropes; the pillar leans and does not fall.")
M('A13b', "In {TCOURT}, men with heavy hammers and axes break {SEA}, into pieces; its great rim is already split. Medium view.", "The men hold their hammers on the rim and strike short, heavy blows.")
M('A15a', "Close view: rough hands pack golden bowls, cups and censers into a wooden chest lined with straw. {HANDS}: exactly two hands. {NOWRITE}.")
M('A15b', "A line of ox carts, loaded high with bronze and chests, rolls away over a brown plain, guarded by {BABSOL}. Very wide view.")
M('A21a', "Seen from high above, the endless column of exiles crawls like a dark thread through a huge, empty land along a river toward the east. {JERU}, a smoking ruin, far behind. Very wide view.", "The far column moves very slowly on.", None)
M('A21b', "By the rivers of Babylon: weary {EXILESJ}, sit on the bank under willows and look at the huge brick walls across the water. {BABYLON}. {GRAVE}. Medium-wide view.", "They sit still and look over the water; the willow twigs stir a little." + F)

# ===== D: 2 Chronicles 36:21
M('D21a', "Ruined terraces and vineyards, overgrown with thistles and high, golden grass, lie in deep quiet; a gazelle grazes among fallen stones. {NOPEOPLE}. Wide view.", "The high grass sways softly; the gazelle lifts its head.", 0)
M('D21b', "The ruins of the temple court under snow in moonlight, silent, one fig tree growing out of a crack in the paving. {EMPTY}. Wide view.", '', tag='I')

M('A22a', "Before the gate of {MIZPAH}, {GEDALIAH}, stands with an uncertain face beside a Babylonian official in an ankle-length fringed dark-blue robe, who lays a hand on his shoulder and presents him to a crowd of {JUDAH}. Medium-wide view.", "The official presents him with one hand; Gedaliah bows his head a little." + F)
M('A24a', "In a plain stone room {GEDALIAH}, with one hand raised to heaven swears an oath before five weather-beaten Judean captains in dusty tunics with swords at their belts, who look at him. Exactly six men. {GRAVE}. Medium view.", "He speaks earnestly, his hand raised and still; the captains listen." + LP)
M('A24b', "Peaceful late summer: people of Judah gather figs and grapes into baskets on a hillside. {JUDAH}. Wide view.", "They pick the fruit; a child carries a basket.", None)
M('A25a', "At an evening meal in a plain stone room {GEDALIAH}, at the low table offers bread with a trusting smile to a lean, black-bearded man in a fine dark-red robe, who does not take it; behind him in the shadow stand other men with their hands under their cloaks. Medium view.", "Gedaliah holds out the bread; the man in red looks at him without moving.")
M('A25b', "An overturned stool, a spilled cup and an olive-green mantle on the floor of a dark stone room, whose door stands open to the night. {NOPEOPLE}. {NOBLOOD}. No body. Medium view.")
M('A26a', "People of Judah of every age flee in the dark with bundles, donkeys and small children along a road to the south, looking back in fear. Wide view.", "They hurry on; one woman looks back.")
M('A26b', "Morning at the edge of Egypt: the fleeing people stand on a dune and look at a broad river with palms and three far, pale pyramids. Seen from behind. Very wide view.")

M('A27a', "In a dark prison cell of tan bricks a heavy wooden door opens, and a broad band of daylight falls on {JEHOIACHIN_55}, who sits on the floor and lifts his hand before his eyes. {ONE}. Medium view.", "He holds his hand before his eyes and slowly lowers it a little. The light stays as it is.", 1)
M('A27b', "{BABYLON}, in the clear light of a spring morning. {EMPTY}. Very wide view.")
M('A28a', "In {BHALL}: a young Babylonian king of about thirty-five with a long, curled black beard, a tall cream felt cap and a robe of gold-embroidered white wool, rises from his chair and kindly holds out both hands to {JEHOIACHIN_55}, who stands before him, unbelieving. {TWO}: two men. Medium view.", "The young king speaks kindly, his hands held out; the old man looks at him." + LP, 2)
M('A28b', "In {BHALL}: a row of captive foreign kings in robes of many lands sits on low chairs, and one empty, higher chair of carved cedar stands above them. {NOWRITE}. Medium-wide view.")
M('A29a', "Close view of a ragged, grey-brown prison tunic that falls to the floor beside clean bare feet and the hem of a new, saffron-yellow linen robe. {ONE}. No face.")
M('A29b', "At a long, low, richly laid table in {BHALL}, sits an old, thin man with neatly cut grey hair and a short grey beard in a new saffron-yellow linen robe, beside the young king with the long black beard in white and gold, who breaks bread and gives it to him. {TWO}: two men. Warm lamplight. Medium view.", "The young king holds out the bread; the old man takes it and looks at it.", 2)
M('A30a', "Close view of the face of the same old man with neatly cut grey hair and a short grey beard, by lamplight, a piece of bread in his hand, tears in his eyes and the beginning of a smile. {ONE}. Dark blue wall behind him. {NOHALO}.", "He looks at the bread and breathes deeply. His face stays exactly as wet as it is painted.", 1)
M('A30b', "Night: at a high window opening the same old man in the saffron-yellow robe stands, seen from behind, and looks out over the dark river to the west, where one last narrow band of light lies on the horizon. {ONE}. Wide view.", "He stands still and looks out.", 1, 'I')

NOTES = [
 "Text: 2 Chronicles 36:15-16; 2 Kings 25:1-13, 15, 21; 2 Chronicles 36:21; 2 Kings 25:22, 24-30, whole verses. Left out: 25:14, 16-20, 23. 2 Chronicles 36:22-23 (Cyrus) is left to Ezra 1.",
 "Snapshot reading: 25:5 prints 'his whole army was deserted him'; see the beat of 25:5, where that clause is left out.",
 "A lite unit (tier 2): 5 s clips from the Lite model for the scenes with action.",
 "Speakers: N narrator; GE Gedaliah.",
 "Still ids: C and D = 2 Chronicles 36, A = 2 Kings 25, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "25:7: neither the killing nor the blinding is shown: the king's face, three empty robes, the shackles, a man with bound eyes seen from behind. 25:21 and 25:25 are told without a picture of the killing.",
 "NEBUCH, ZEDEK and JEHOIACHIN are the sheets of s06e05b; Zedekiah is thirty-two in his eleventh year (24:18), Jehoiachin fifty-five in the thirty-seventh year of his exile (24:8). TEMPLE_P and SEA are those of s05e06c. Evil-merodach is a description only.",
 "25:21b: the exiles by the river are painted after Psalm 137:1. 25:26: the pyramids mark Egypt (I).",
]
for x in author._beats:
    if x['id'] == 'b2ki25_05':
        s = x['segs'][0]; assert s['text'].endswith(', and his whole army was deserted him.'); s['text'] = s['text'][:-len(', and his whole army was deserted him.')]
finish(ID, "The Fall of Jerusalem", "2 Kings 25; 2 Chronicles 36:15-16, 21", C, B, VO, NOTES, ["Every spoken word is Scripture: 2 Kings 25 and 2 Chronicles 36, shortened by whole verses.", "The imagery is artistic interpretation."],
 L('s06e01a')['style'], takes=2)
e = json.load(open(f'episodes/{ID}/episode.json'))
for s in e['stills']:
    if s['tag'] != 'REF' and ('{EMPTY}' in s['prompt'] or '{NOPEOPLE}' in s['prompt']): s['takes'] = 1
json.dump(e, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
