#!/usr/bin/env python3
"""Builds episodes/s04e04b/episode.json (Ruth 3, the threshing floor; a lite unit: 720p clips). Run from the repo root. Needs episodes/s04e04a/episode.json (RUTH, NAOMI, BOAZ)."""
import sys, os, re; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's04e04b'; g = L('s04e02c'); a = L('s04e04a')
C = {k: a['characters'][k] for k in ('RUTH', 'NAOMI', 'BOAZ')}
B = {k: g['blocks'][k] for k in ['ONE', 'TWO', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'HILLBG', 'NOWRITE']}
B.update({k: a['blocks'][k] for k in ['BETHL', 'NHOUSE', 'GIRLS']})
B.update({
 "MEN": "harvest workers, bearded Israelite men with curly dark hair and headcloths, in knee-length wool tunics of cream, brown and grey",
 "BGATE": "the town gate of Bethlehem, a plain, wide, square gateway with a flat timber lintel in a thick, rough wall of brown field stones, no arch, no battlements",
 "TFLOOR": "a threshing floor, a wide, round, level place of bare, beaten earth on an open hillside, with big golden heaps of threshed barley grain and stacks of sheaves at its edge",
 "HEAP": "a big, smooth, golden heap of threshed barley grain, as high as a man's waist",
 "ROOMBG": "Behind there is only one plain, dim fieldstone wall with nothing on it",
 "NIGHT": "It is deep night, dark blue and calm, lit softly by a moon that is outside the picture",
 "NIGHTBG": "Behind there are only the dark shape of a grain heap and the dark blue night sky: no buildings, no lamps",
 "SHAWL": "a wide, plain, cream-coloured wool shawl over her head and shoulders",
 "KINSMAN": "a short, round-shouldered, well-fed man of about fifty-five with thin, straight, grey-brown hair combed over a balding, uncovered head, in an ankle-length tunic of pale green wool with a wide yellow-brown sash and a neat brown mantle over one shoulder",
 "APART": "Both are fully dressed, and there is a clear space between them",
})
VO = {"RU": C['RUTH']['voice'], "NA": C['NAOMI']['voice'], "BO": C['BOAZ']['voice']}
n = 0
def say(v, who=None, open_=False):      # words inside the double quotation marks go to who (a list: one speaker per quotation); open_ = the quotation was opened in an earlier verse
    global n
    segs = []; inq = open_; q = 0
    for part in re.split('([“”])', bsb.verse('RUT', 3, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert who or not inq, v; w = who if not isinstance(who, list) else who[min(q, len(who) - 1)]
            segs.append({"sp": w if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"brut3_{v:02d}", "ref": {"book": 'RUT', "ch": 3, "v": [v, v]}, "segs": segs})
for x in [(1, 'NA'), (2, 'NA', 1), (3, 'NA', 1), (4, 'NA', 1), (5, 'RU'), (6,), (7,), (8,), (9, ['BO', 'RU']), (10, 'BO'), (11, 'BO', 1), (12, 'BO', 1), (13, 'BO', 1), (14, 'BO'), (15, 'BO'), (16, 'NA'), (17, 'RU'), (18, 'NA')]: say(*x)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people'}
SHUT = " All lips stay closed; nobody smiles."
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)

# Ruth 3:1-5, Naomi's plan
M('A01a', "{NAOMI}, sits on a woven mat across from {RUTH}, who has laid down her tired hands in her lap and listens. {TWO}. {NHOUSE}. Warm evening light through a doorway outside the picture. Medium-wide view, from the side, both in profile.", "Only the old woman speaks, gently; the younger woman listens with closed lips.", 2)
M('A01b', "Close view of {NAOMI}, speaking with tender concern to someone on the right. {ONE}. {ROOMBG}. Warm evening light.", "She speaks quietly, her head still." + LIPS.replace('His', 'Her').replace('his', 'her'), 1)
M('A02a', "In bright daylight {BOAZ}, stands at the edge of a golden barley field and watches two {GIRLS}, and {RUTH}, who bind sheaves. Four people in all: the man and three women. Medium-wide view.", "The women bend over the sheaves; the man stands still." + SHUT)
M('A02b', "{TFLOOR}. In a golden evening wind {BOAZ}, throws grain high with a plain wooden winnowing fork, and the pale chaff drifts away to the left in the low light. {ONE}. Medium-wide view.", "The pale chaff drifts slowly to the left; the man stands with his fork.", 1)
M('A03a', "Side view, in profile: {RUTH}, kneels bent low over a wide clay bowl of water on the floor, washing her face, both wet hands cupped at her cheeks, her eyes closed. {ONE}. Fully dressed. {ROOMBG}. Soft evening light. Medium view.", "", 1)
M('A03b', "Close view: a small, round clay flask of scented oil with a wooden stopper stands beside a neatly folded, cream-coloured wool shawl on a woven mat. {NOPEOPLE}. {NOWRITE}. {ROOMBG}.", "", tag='I')
M('A03c', "{NAOMI}, lays {SHAWL}, round the shoulders of {RUTH}, who stands before her. {TWO}. {ROOMBG}. Lamplight from outside the picture. Medium view, from the side.", "The old woman smooths the shawl on the younger woman's shoulder; both stand still." + SHUT, 2, 'I')
M('A04a', "Very close view of the wise, lined face of {NAOMI}, speaking softly and earnestly. {ONE}. {ROOMBG}. Lamplight from the side.", "She speaks slowly, her head still." + LIPS.replace('His', 'Her').replace('his', 'her'), 1)
M('A04b', "{NIGHT}. {HEAP}, and at its end, small in the wide, quiet picture, one sleeping man wholly wrapped in a dark-red mantle. Nobody else. Wide view.", "", tag='I')
M('A04c', "Close view of {RUTH}, listening with lowered eyes, thoughtful and brave. {ONE}. {ROOMBG}. Lamplight from the side.", "She breathes slowly and lowers her eyes a little more." + SHUT, 1)
M('A05a', "Close view of {RUTH}, looking straight at someone on the left, resolved and trusting, answering. {ONE}. {ROOMBG}.", "She answers calmly, her head still." + LIPS.replace('His', 'Her').replace('his', 'her'), 1)
# 3:6-8, the night
M('A06a', "At dusk {RUTH}, wrapped in {SHAWL}, walks alone down a stony path between dark barley stubble fields, away from us; far below, a tiny fire glows on a round threshing floor. {ONE}. Seen from behind. Wide view.", "She walks slowly on down the path, seen from behind the whole time.", 1)
M('A06b', "{RUTH}, with {SHAWL}, stands hidden in the shadow behind a tall stack of barley sheaves and looks past it toward a warm glow on the right. {ONE}. Night. Medium view.", "She stands quite still; only her eyes move." + SHUT, 1)
M('A07a', "{BOAZ}, sits on the ground with four {MEN}, round a cloth with flat bread, a bowl of roasted grain and plain clay cups, content and in good spirits, in the warm light of a low fire. Five men in all. {TFLOOR}, dark behind them. Medium-wide view.", "The men sit and talk quietly; one lifts a piece of bread. The fire stays small.")
M('A07b', "{NIGHT}. {BOAZ}, lies down on his side on straw at the foot of {HEAP}, and draws his wide mantle over himself. {ONE}. Medium-wide view.", "He lays his head down on his arm and lies still.", 1)
M('A07c', "{NIGHT}. {RUTH}, with {SHAWL}, comes with a careful, silent step between two dark heaps of grain, her hand holding the shawl together. {ONE}. Seen from the side, going from left to right. Medium-wide view.", "She takes two slow, careful steps to the right.", 1)
M('A07d', "{NIGHT}. Close view: a woman's hand from a blue-green sleeve folds back the end of a heavy, dark-red wool mantle with a narrow cream border from a sleeping man's sandalled feet on straw. {HANDS}. Only the feet and ankles of the man are seen.", "", tag='T')
M('A08a', "{NIGHT}, with many small stars. Seen from far above: {TFLOOR}; a sleeping man covered by a dark-red mantle lies stretched out with his head against the foot of the heap and his feet pointing toward us; past his feet, crosswise like the bar of a letter T and with a gap of bare earth between, lies a woman wrapped in a cream shawl. {TWO}. Both figures and the heap are in the upper half of the picture; the lower third is only empty, dark, bare ground. Very wide view, from above.", "", 2)
M('A08b', "{NIGHT}. {BOAZ}, has started up from sleep, leaning on one arm, his mantle round him, and stares, wide awake, toward the ground on the right. {ONE}. {NIGHTBG}. Medium view.", "He breathes quickly and stares to the right; he stays leaning on his arm." + SHUT, 1)
M('A09a', "{NIGHT}. {BOAZ}, sits upright on the straw on the left, wrapped in his mantle, and peers at {RUTH}, who kneels on the ground at the far end of the straw on the right, her face half hidden by {SHAWL}. {TWO}. {APART}. {NIGHTBG}. Medium-wide view, from the side.", "Only the man speaks, astonished and low; the woman kneels motionless.", 2)
M('A09b', "Close view of {RUTH}, with {SHAWL}, her face lifted in the soft moonlight, humble and without fear, speaking. {ONE}. {NIGHTBG}.", "She speaks quietly, her head still." + LIPS.replace('His', 'Her').replace('his', 'her'), 1)
M('A09c', "{NIGHT}. Close view: a woman's open hand from a blue-green sleeve rests on the ground beside the corner of a wide, dark-red wool mantle with a narrow cream border that lies spread on straw. {HANDS}: exactly one hand.", "", tag='I')
# 3:10-13, the answer of Boaz
M('A10a', "Close view of {BOAZ}, moved and kind, speaking softly in the moonlight. {ONE}. {NIGHTBG}.", "He speaks quietly, his head still." + LIPS, 1)
M('A10b', "Bright morning. {RUTH}, carries a heavy bundle of barley stalks in her arms along a stubble field, looking at her path, while behind her three young, bearded reapers, one in a fine blue robe and two in patched brown tunics, look after her. Four people in all. Medium-wide view.", "The young men stand still and look; the woman walks one slow step on.")
M('A11a', "{NIGHT}. {BOAZ}, sits on the left and holds out one open hand, palm up, in reassurance; across from him kneels {RUTH}, who looks at him. {TWO}. {APART}. They do not touch. {NIGHTBG}. Medium view, from the side.", "Only the man speaks, calmly, his hand still; the woman listens with closed lips.", 2)
M('A11b', "Close view of {RUTH}, with {SHAWL}, as the fear leaves her face; her eyes shine a little, her lips are closed. {ONE}. {NIGHTBG}. The eyes are quite natural, without glow.", "She breathes out slowly." + SHUT, 1)
M('A11c', "By day {RUTH}, walks past {BGATE}, a basket of grain on her hip, and a few older {HEBREWS}, who sit and stand by the wall, look at her with respect. Medium-wide view.", "")
M('A12a', "Close view of {BOAZ}, honest and serious, his brows drawn together, looking aside toward the dark hills. {ONE}. {NIGHTBG}.", "He speaks slowly, his head still." + LIPS, 1)
M('A12b', "By day {KINSMAN}, stands at the edge of a stubble field, seen from behind, and looks over his land; his face is not seen. {ONE}. Wide view.", "", 1, 'I')
M('A13a', "{NIGHT}. The dark hill with {BETHL}, silent and without lights under the stars, seen from the fields below. {NOPEOPLE}. Wide view.", "")
M('A13b', "Close view of {BOAZ}, looking firmly at someone on the right, speaking a promise. {ONE}. {NIGHTBG}. Moonlight from the side.", "He speaks firmly and quietly, his head still." + LIPS, 1)
M('A13c', "{NIGHT}. {BOAZ}, has risen to his knees and lifts his right hand toward the starry sky in an oath; {RUTH}, kneels at a distance and looks up at him. {TWO}. {APART}. {NOHALO}. Medium-wide view, from the side.", "He holds his hand still; the woman does not move." + SHUT, 2, 'I')
M('A13d', "{NIGHT}. Close view of {RUTH}, lying on her side on straw, wrapped to the chin in {SHAWL}, her eyes open, awake and thinking. {ONE}. Behind her only a dark heap of grain.", "She lies still and blinks slowly." + SHUT, 1)
# 3:14-15, before the day
M('A14a', "The last grey hour before dawn, no sun, a narrow pale strip over black hills: {TFLOOR}, still and dim; a sleeping man covered by a dark-red mantle lies stretched out with his head against the foot of the heap and his feet pointing toward us; past his feet, crosswise like the bar of a letter T and with a gap of bare earth between, lies a woman wrapped in a cream shawl. {TWO}. Very wide view.", "", 2)
M('A14b', "On an open threshing floor in dim, blue-grey twilight before dawn stands {RUTH}, wholly wrapped in a wide, plain, cream-coloured wool shawl that she holds closed under her chin with one hand, so that her face lies in deep shadow and is hardly to be recognised. {ONE}. Behind her only the dark shape of a grain heap, black hills and a wide grey sky: no walls, no buildings. Medium-wide view.", "She holds the shawl close and stands still.", 1)
M('A14c', "Close view of {BOAZ}, in dim, blue-grey twilight before dawn, speaking very low, in earnest, one finger raised near his chest. {ONE}. {NIGHTBG}.", "He speaks very quietly, his finger still." + LIPS, 1)
M('A15a', "On an open hillside threshing floor in dim, grey twilight {RUTH}, on the right holds out a wide cream shawl with both hands like an open sack, and {BOAZ}, on the left bends to {HEAP}, and fills a plain round wooden measuring tub. {TWO}. {APART}. Behind them stacks of sheaves, dark hills and a wide grey sky. Medium-wide view, from the side.", "", 2)
M('A15b', "Close view: golden barley grain lies in a high mound in the hollow of a cream wool shawl held open by two hands from blue-green sleeves; an empty round wooden measure is beside it. {HANDS}. Grey early light.", "")
M('A15c', "In grey early light on an open hillside {BOAZ}, on the left lifts a big, round, heavy, tightly knotted bundle made of a plain cream wool cloth, full of loose grain like a sack, onto the shoulder of {RUTH}, on the right, who steadies it with both hands. The bundle is wholly closed: only smooth cloth is seen, no stalks, no straw, no ears of barley. {TWO}. Medium view, from the side.", "Both keep their hands on the bundle exactly as painted and only breathe; the bundle stays closed on her shoulder." + SHUT, 2)
M('A15d', "In the first pale daylight {BOAZ}, seen from behind, his back to us, climbs a stony path up toward {BGATE}, with quick, long steps. {ONE}. Wide view.", "He walks on up the path, seen from behind the whole time.", 1)
# 3:16-18, home
M('A16a', "Early morning. {NAOMI}, stands in the doorway of a small fieldstone house, one hand on the doorpost, and looks with anxious expectation at {RUTH}, who comes to her on the left with a heavy cream-coloured bundle on her shoulder. {TWO}. Medium-wide view, from the side.", "Only the old woman speaks; the younger woman stands before her with the bundle.", 2)
M('A16b', "{RUTH}, and {NAOMI}, sit close together on a woven mat, and Ruth tells her story with quiet hands while the old woman bends forward to hear every word. {TWO}. {ROOMBG}. Morning light from the side. Medium view.", "Only the younger woman speaks, quietly; the old woman listens, motionless.", 2)
M('A17a', "Close view: a cream shawl lies open on a woven mat, heaped high with golden barley grain; the thin, wrinkled hands of an old woman in charcoal-grey sleeves are sunk into the grain. {HANDS}: exactly two hands.", "The old hands lie still in the grain; one finger moves a little.", 0)
M('A17b', "Close view of {RUTH}, with warm, quiet joy, speaking to someone on the right. {ONE}. {ROOMBG}. Morning light.", "She speaks quietly, her head still." + LIPS.replace('His', 'Her').replace('his', 'her'), 1)
M('A18a', "Close view of {NAOMI}, calm and sure, new hope in her old eyes, speaking. {ONE}. {ROOMBG}. Morning light.", "She speaks slowly and surely, her head still." + LIPS.replace('His', 'Her').replace('his', 'her'), 1)
M('A18b', "In clear morning sun {BOAZ}, passes under the beam of {BGATE}, with a determined face, his mantle over his shoulder, coming toward us. {ONE}. Medium-wide view.", "He takes two firm steps toward us.", 1, 'I')
M('A18c', "{NAOMI}, and {RUTH}, sit side by side on the threshold of a small fieldstone house in the morning sun and look in silence to the right, toward the town gate outside the picture, waiting. {TWO}. {GRAVE}. Medium-wide view.", "The two sit still and look to the right." + SHUT, 2, 'I')

NOTES = [
 "Text: Ruth 3 complete, 18 verses; every word verbatim BSB, one beat per verse. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, NA Naomi, RU Ruth, BO Boaz. Sheets, descriptions and voices of all three are those of s04e04a; no new sheet is made here.",
 "Still ids: A, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "3:4, 7 the uncovering of the feet is shown as written: a hand folds the end of a mantle back from sandalled feet. The night is pictured with both fully dressed and a clear space between them, because Boaz calls her a woman of noble character (3:11) and sends her home with a promise; what 'uncover his feet' may further imply is not discussed.",
 "3:9 'the corner of your garment' is shown as the corner of his mantle; that the Hebrew word also means 'wing' (2:12) is not pictured.",
 "3:12 the nearer redeemer is not named by the text: a man seen only from behind.",
 "3:15 'six measures': the size of the measure is not given, so the six are not counted out; one empty tub and one heap in the shawl. The BSB follows the reading 'he went into the city': Boaz is shown going up to the gate, Ruth coming home separately.",
 "The moon, the weather and the hour of the meal are I.",
]
finish(ID, "The Threshing Floor", "Ruth 3", C, B, VO, NOTES, ["Every spoken word is Scripture: Ruth 3, complete.", "The imagery is artistic interpretation."], g['style'], takes=2)
from collections import Counter
k = Counter(f"brut3_{s['id'][1:3]}" for s in author._stills); assert set(k) == {b['id'] for b in author._beats}, set(k) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 7 <= w / k[b['id']] <= 18: print('  words per picture', b['id'], w, k[b['id']])
