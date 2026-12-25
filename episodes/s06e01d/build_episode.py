#!/usr/bin/env python3
"""Builds episodes/s06e01d/episode.json (1 Kings 19 complete, 2 Chronicles 17 selected; a lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's06e01d'; c = L('s06e01c'); b1 = L('s06e01b'); hb = L('s03e02e')
C = {'ELIJAH': {**L('s08e05a')['characters']['ELIJAH']}, 'AHAB': c['characters']['AHAB'], 'JEZEBEL': c['characters']['JEZEBEL'],
 'ELISHA': {"name": "Elisha son of Shaphat", "ref": "refs/REF-ELISHA.jpg", "voice": "am_puck -2",
  "desc": "Elisha son of Shaphat, a strong, stocky Israelite farmer of about thirty with sun-browned olive skin, a round, open, honest face with a short, broad nose, warm brown eyes and thick dark eyebrows, a bald crown with only short dark hair at the sides and back of his head, and a short, thick, dark-brown beard, wearing a knee-length long-sleeved tunic of dull olive-green wool with a rope belt and worn leather sandals"},
 'JEHOSH': {"name": "Jehoshaphat king of Judah", "ref": "refs/REF-JEHOSHAPHAT.jpg", "voice": "am_michael -1",
  "desc": "Jehoshaphat king of Judah, a tall, upright man of about thirty-eight with warm olive-brown skin, a long, gentle, earnest face with a high forehead, a straight nose and kind, thoughtful dark eyes, straight dark-brown hair to his ears and a full, evenly trimmed, dark-brown beard, wearing a plain, wide gold circlet, an ankle-length robe of deep-green wool with a white fringe and a broad cream sash"},
}
B = {k: c['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'ISR', 'GRAVE', 'PALACE', 'PALBG', 'SERVANT']}
B.update({k: b1['blocks'][k] for k in ['JUDAH', 'JERUSW', 'POLE', 'GOODLAND', 'HILLBG']}); B.update({k: hb['blocks'][k] for k in ['HOREB', 'MOUNTBG']})
B.update({
 "FOUR": "Exactly four people in the picture, no one else",
 "WASTE": "a wide, stony, burning wilderness of pale yellow gravel with low, bare hills and hardly a plant",
 "BROOM": "one single broom tree, a low, wide desert shrub, higher than a man, with many thin, grey-green, almost leafless, drooping twigs",
 "ANGELB": "a tall, grave, clean-shaven man without age with short dark hair, in a long, plain, softly shining white robe, without wings and without a halo",
 "CAKE": "one round, flat cake of bread on a few hot coals between two stones, and beside it a plain clay jar of water",
 "CAVEM": "the mouth of a large, dark cave high in a cliff of red-brown granite",
 "FIELD": "a wide, freshly ploughed, dark-brown field in a green valley near a river",
 "TEAM": "a pair of strong, reddish-brown oxen under one plain wooden yoke, drawing a simple wooden plough with one handle",
 "OFFIC": "officials and Levites of Judah, dignified bearded men in ankle-length robes of cream, brown and dark-blue wool",
 "HALLJ": "a plain, bright hall of smooth cream-coloured stone with cedar beams; no arches, no windows, no round columns",
 "HALLJB": "Behind there is only one plain wall of smooth cream-coloured stone with nothing hanging on it",
})
VO = {"JZ": C['JEZEBEL']['voice'], "EL": C['ELIJAH']['voice'], "AN": "am_michael -1", "G": "bm_george -2", "ES": C['ELISHA']['voice']}
n = 0
def say(book, ch, v, who=None, open_=False):      # words inside the double quotation marks go to who (a list: one speaker per quotation)
    global n
    segs = []; inq = open_; q = 0
    for part in re.split('([“”])', bsb.verse(book, ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert who or not inq, (ch, v); w = who if not isinstance(who, list) else who[min(q, len(who) - 1)]
            segs.append({"sp": w if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"b{book.lower()}{ch}_{v:02d}", "ref": {"book": book, "ch": ch, "v": [v, v]}, "segs": segs})
WHO = {2: 'JZ', 4: 'EL', 5: 'AN', 7: 'AN', 9: 'G', 10: 'EL', 11: 'G', 13: 'G', 14: 'EL', 15: 'G', 16: 'G', 17: 'G', 18: 'G', 20: ['ES', 'EL']}
for v in range(1, 22): say('1KI', 19, v, WHO.get(v), v in (16, 17, 18))
for v in (1, 3, 5, 6, 9, 10, 11, 12): say('2CH', 17, v)
author._beats[-8]['pause'] = 0.85; next(b for b in author._beats if b['id'] == 'b1ki19_21')['pause'] = 3.0
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people'}
SHUT = " All lips stay closed; nobody smiles."
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from the first frame to the last; nobody enters and nobody leaves the picture." if k else " Nobody enters and nobody leaves the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
for k, r in (('ELISHA', 'REF-ELISHA'), ('JEHOSH', 'REF-JEHOSHAPHAT')):
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: 1 Kings 19
M('A01a', "In {PALACE}, {AHAB}, still wet from rain, a dark cloak over his arm, stands on the left and reports, agitated, to {JEZEBEL}, who sits upright on the low throne on the right and listens, motionless. {TWO}. {GRAVE}. Medium-wide view, from the side.", "Only the man in crimson speaks, his hand moving a little; the queen sits still with closed lips.", 2)
M('A01b', "Close view of {JEZEBEL}, listening, her eyes narrowing with cold fury. {ONE}. {PALBG}.", "Her eyes narrow very slowly; her head stays still." + SHUT, 1)
M('A02a', "{JEZEBEL}, has risen and speaks with one lifted hand to a messenger in a short brown tunic, who kneels before her, seen from behind. {TWO}. {PALACE}. Medium view.", "Only the queen speaks, coldly; the kneeling man does not move." + LIPS, 2)
M('A02b', "Dusk. A messenger in a short brown tunic stands before {ELIJAH}, under a city wall and has delivered his message; Elijah stares at him, struck. {TWO}. {GRAVE}. Medium view, from the side.", "The two stand still and look at each other." + SHUT, 2)
M('A03a', "Night. {ELIJAH}, runs with {SERVANT}, along a dark country road, his shaggy mantle flying, looking back over his shoulder. {TWO}. Seen from the side, from left to right. Wide view.", "The two hurry on toward the right.", 2)
M('A03b', "Morning at the edge of a small desert town of flat mud-brick houses. {ELIJAH}, lays his hand on the shoulder of {SERVANT}, to leave him behind. {TWO}. {GRAVE}. Medium view.", "The hand rests on the shoulder; the two stand still." + SHUT, 2)
M('A04a', "{ELIJAH}, tiny, alone, seen from behind, walks away from us into {WASTE}. {ONE}. Glaring light. Very wide view.", "He walks slowly on, away from us, and stays small.", 1)
M('A04b', "{ELIJAH}, has sunk down in the thin shade of {BROOM}, in {WASTE}, his back bent, his forehead on his knees. {ONE}. {NOHALO}. Wide view.", "", 1)
M('A04c', "Close view of {ELIJAH}, exhausted, his cracked lips half open, his eyes empty, speaking up to the sky. {ONE}. {NOHALO}. Behind him only grey-green, drooping twigs, out of focus.", "He speaks tiredly, his head still." + LIPS, 1)
M('A05a', "{ELIJAH}, lies on his side on the ground under {BROOM}, asleep, wrapped in his shaggy mantle. {ONE}. Evening light. {MOUNTBG}. Medium-wide view.", "He sleeps; only his chest rises and falls slowly.", 1)
M('A05b', "Dawn. Under {BROOM}, {ANGELB}, bends down over {ELIJAH}, who lies on the ground asleep, and touches his shoulder with one hand. {TWO}. {NOHALO}. Medium view.", "The hand rests on the sleeper's shoulder; the sleeper does not move yet. The light stays as it is painted.", 2)
M('A06a', "Close view: {CAKE}, on the bare, stony ground in soft morning light. {NOPEOPLE}. No basket, no cloth.", "The coals glow quietly; a very thin thread of steam rises from the bread.", 0)
M('A06b', "{ELIJAH}, sits on the ground beside a few hot coals and eats a piece of flat bread, a clay jar in his other hand, astonished. {ONE}. {MOUNTBG}. Medium view.", "He chews slowly; his hands stay where they are.", 1)
M('A07a', "{ANGELB}, kneels beside {ELIJAH}, who has raised himself on one elbow, and points with one hand to the bread and the jar of water on the ground. {TWO}. {NOHALO}. {MOUNTBG}. Medium view.", "Only the man in white speaks, calmly; the other listens." + LIPS, 2)
M('A08a', "{ELIJAH}, stands upright again in the first sun, wipes his mouth with the back of his hand and looks toward far, blue mountains. {ONE}. {NOHALO}. {WASTE}. Medium-wide view.", "", 1)
M('A08b', "{ELIJAH}, walks alone with a plain, straight staff over endless, bare ridges at night under countless stars. {ONE}. {NOHALO}. Very wide view.", "He walks slowly toward us, his staff in his hand; the stars stay fixed.", 1)
M('A08c', "{HOREB}. At its foot, tiny, stands one single man with a staff and looks up. {ONE}. Evening light. Very wide view.", "", 1)
M('A09a', "{ELIJAH}, climbs with his last strength up to {CAVEM}, at nightfall, seen from behind. {ONE}. Wide view.", "", 1)
M('A09b', "Inside a dark cave {ELIJAH}, sits against the rock wall and suddenly lifts his head, listening; a very faint, pale light falls on his face from the entrance. {ONE}. {NOHALO}. {FORMLESS}. Medium view.", "He listens, motionless; the light stays exactly as it is painted." + SHUT, 1)
M('A10a', "Close view of {ELIJAH}, speaking with passion and bitterness into the darkness, one fist on his chest. {ONE}. Dark cave wall behind him. {NOHALO}.", "He speaks bitterly, his fist on his chest, his head still." + LIPS, 1)
M('A10b', "Painted as a memory: a plain altar of rough field stones lies torn down on a hilltop, its stones scattered in the grass under a grey sky. {NOPEOPLE}. {NOBLOOD}. Wide view.", "")
M('A10c', "{ELIJAH}, sits small and alone in the middle of a huge, dark, empty cave. {ONE}. {NOHALO}. Wide view, from above.", "", 1)
M('A11a', "{ELIJAH}, stands in the dark inside {CAVEM}, seen from behind, and looks out at the bare mountain under a strange, waiting sky. {ONE}. {NOHALO}. Wide view.", "", 1)
M('A11b', "{EMPTY}. A mighty storm tears over {HOREB}; great blocks of rock split off and crash down the cliffs in clouds of dust. Very wide view.", "Dust and small stones whirl past the cliff; the mountain stands still.", 0)
M('A11c', "Close view: a massive wall of granite bursts apart in a jagged crack, splinters of stone flying in the wind. {NOPEOPLE}.", "")
M('A11d', "{EMPTY}. An earthquake: the whole, bare mountainside heaves, deep, black clefts run through the ground and boulders roll. Wide view.", "Small stones roll down into the black clefts; the clefts stay as they are painted.", 0)
M('A12a', "{EMPTY}. A wall of fire sweeps over the bare, dark ridges of {HOREB}, against a black sky. Very wide view.", "The fire burns on and stays the same height.", 0)
M('A12b', "{ELIJAH}, crouches at the back of a cave, his arm before his face, in the red glow of a great fire outside. {ONE}. {NOHALO}. Medium view.", "", 1)
M('A12c', "{EMPTY}. After the storm: complete silence. The bare mountain lies in clear, soft, silver-grey morning light, not one breath of wind, one small blade of grass stands still in a crack in the rock in the foreground. Wide view.", "")
M('A13a', "Close view of {ELIJAH}, who lifts his head and listens to something very soft, awe and trembling in his eyes. {ONE}. Dark cave wall behind him, soft grey light from the left. {NOHALO}. {FORMLESS}.", "He listens, almost without breathing." + SHUT, 1)
M('A13b', "{ELIJAH}, stands at {CAVEM}, and has drawn his shaggy, blackish-brown goat-hair mantle over his head and face with both hands, so that his face is wholly covered. {ONE}. Soft, silver light round him. {FORMLESS}. {NOHALO}. Medium-wide view, from the front.", "He stands still, his face covered the whole time; only the edge of the mantle moves a very little.", 1)
M('A14a', "Close view of the hands of an old man, who holds a shaggy, dark goat-hair cloak closed before his face; only his bowed forehead with grey-black hair is seen. {ONE}. {MOUNTBG}. {NOHALO}.", "", 1)
M('A14b', "{ELIJAH}, on his knees at the edge of a high, bare cliff, his mantle over his head, speaks into the silence, his face turned away from us. {ONE}. {NOHALO}. {FORMLESS}. Wide view, from behind.", "", 1)
M('A15a', "{ELIJAH}, upright now, his face uncovered, stands before the cave and listens, attentive and calm, soft light on his face. {ONE}. {NOHALO}. {MOUNTBG}. Medium view.", "He listens, motionless." + SHUT, 1)
M('A15b', "Seen from high above: a long, lonely road runs from red mountains north through desert and green valleys toward a far, snow-covered mountain. {EMPTY}. Very wide view.", "", tag='I')
M('A16a', "Painted as something that has not yet happened, in soft, pale light: a hard-faced Aramean man of about forty with a black, squared beard in a dark-red fringed robe, on the left, and a fierce Israelite officer of about forty-five in a leather corselet, on the right, stand far apart from each other, both looking straight ahead; between them, farther back, a young farmer walks behind a plough. {THREE}. {NOHALO}. Wide view.", "", 3, 'I')
M('A17a', "A plain bronze sword lies on a flat, grey stone under a dark red evening sky. {NOPEOPLE}. {NOBLOOD}. Close view.", "", tag='I')
M('A18a', "At dawn many {ISR}, men and women, old and young, stand upright, scattered over a wide hillside as far as the eye can see, each quietly for himself, faces to the light. {NOHALO}. Very wide view.", "The people stand still in the morning light.", None, 'I')
M('A18b', "In a dim, simple room an old Israelite couple stand side by side with folded hands, their eyes closed, faithful and quiet. {TWO}. {NOHALO}. Medium view.", "", 2, 'I')
M('A19a', "Seen from a hill: {FIELD}. Twelve pairs of reddish-brown oxen, one pair behind another in one long line, all going from right to left, each drawing a small wooden plough that is guided by one farmer who walks behind it, turn long, straight, dark furrows. Bright morning light. Very wide view, from the side.", "")
M('A19b', "{ELISHA}, walks behind {TEAM}, both hands on the plough handle, sweat on his forehead. {ONE}. {FIELD}. Medium-wide view, from the side.", "The oxen and the man walk slowly on from left to right.", 1)
M('A19c', "{ELIJAH}, in his brown tunic, strides past {ELISHA}, and throws his shaggy, dark goat-hair mantle over the younger man's shoulders; Elisha stops at the plough, amazed. {TWO}. {FIELD}. Medium view.", "The mantle lies on the younger man's shoulders; he stands still, amazed." + SHUT, 2)
M('A20a', "{ELISHA}, a shaggy, dark goat-hair mantle in his arms, runs over the furrows after {ELIJAH}, who walks away ahead of him. {TWO}. {FIELD}. Seen from the side. Wide view.", "The younger man runs on toward the older one.", 2)
M('A20b', "{ELISHA}, out of breath, speaks to {ELIJAH}, who has stopped and looks at him over his shoulder. {TWO}. {FIELD}. Medium view, from the side.", "Only the bald man in green speaks, eagerly; the old man listens." + LIPS, 2)
M('A20c', "Close view of {ELIJAH}, looking at someone with stern kindness, his lips just parted. {ONE}. {HILLBG}. {NOHALO}.", "He speaks shortly, his head still." + LIPS, 1)
M('A21a', "{ELISHA}, breaks up a wooden yoke and plough beside a bright fire on the field, on which a large bronze pot stands; people come from all sides. {NOBLOOD}. No animals. Wide view.", "The fire burns low and steady under the pot; the people stand still.")
M('A21b', "{ELISHA}, hands out steaming bowls to {ISR}, farm people, who sit on the edge of a field in the evening and eat; an old father and mother embrace him with their eyes. {NOHALO}. Medium-wide view.", "He holds out one bowl; the people sit and eat quietly.")
M('A21c', "Evening. {ELIJAH}, walks ahead on a hill road, a plain straight staff in his hand, and {ELISHA}, follows two steps behind him with a bundle on his shoulder. {TWO}. {NOHALO}. Seen from behind. Wide view.", "The two walk slowly on, away from us.", 2)

# ===== B: 2 Chronicles 17, Jehoshaphat
M('B01a', "{JERUSW}, in clear morning sun, seen from a hill. {NOPEOPLE}. Very wide view.", "")
M('B01b', "In {HALLJ}, {JEHOSH}, sits on a plain cedar throne, two {JUDAH}, beside him, and looks ahead, young and resolute. {THREE}. {GRAVE}. Medium-wide view.", "The three hold still." + SHUT, 3)
M('B03a', "{JEHOSH}, kneels alone in a quiet, plain stone chamber in early light, his circlet laid on the floor beside him, his head bowed. {ONE}. {NOHALO}. {HALLJB}. Medium view.", "He kneels still; only his breath moves him.", 1)
M('B05a', "A long line of {ISR}, brings baskets of grain, jars and sheep up a road toward the open gate of {JERUSW}. Seen from behind, all going toward the city. Wide view.", "The people walk slowly on toward the city.")
M('B06a', "On a wooded hilltop workmen of Judah pull down {POLE}, with ropes; it leans, half fallen; {JEHOSH}, stands by and watches. Medium-wide view.", "The men hold the ropes tight; the pole leans and does not fall.")
M('B09a', "In a village square under a fig tree {OFFIC}, sit in a half circle and hold up an open leather scroll, turned away from us, before {ISR}, men, women and children, who sit on the ground and listen. {NOWRITE}. Wide view.", "One man reads aloud quietly; the people listen.")
M('B09b', "Close view of a boy of about eight and his grandfather, side by side, listening with open, attentive faces. {TWO}. Warm light. {HILLBG}.", "", 2, 'I')
M('B10a', "A strong, quiet fortress town of pale stone on a hill at evening, its gate standing open, shepherds with flocks before it in peace. No soldiers. Very wide view.", "", tag='I')
M('B11a', "In {HALLJ}, clean-shaven Philistine envoys in striped linen and bearded Arab herdsmen in long, wrapped robes bow before {JEHOSH}, who stands on a low step before one plain wall of smooth stone; open baskets of silver pieces stand on the floor. No columns, no pillars. Medium-wide view, from the side.", "")
M('B11b', "Endless flocks of white rams and black goats fill a wide valley and stream along a road between hills. {NOPEOPLE}. Very wide view.", "", 0)
M('B12a', "Workmen build a high wall of pale stone blocks round a hill town, with wooden scaffolding and ropes; full storehouses of grain stand open below. Bright light. Wide view.", "")
M('B12b', "{JEHOSH}, stands on the top of a city wall, seen from behind, and looks out over {GOODLAND}, in golden evening light. {ONE}. {NOHALO}. Wide view.", "He stands still; the light stays as it is painted.", 1, 'I')

NOTES = [
 "Text: 1 Kings 19 complete; 2 Chronicles 17:1, 3, 5-6, 9-12. Every word verbatim BSB, one beat per verse. Left out of 2 Chronicles 17: verses 2, 4, 7-8, 13-19. Nothing is summed up. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, JZ Jezebel through her messenger, EL Elijah, AN the angel, G the LORD, ES Elisha.",
 "Still ids: A = 1 Kings 19, B = 2 Chronicles 17, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Sheets: Elijah is REF-ELIJAH of s08e05a, Ahab and Jezebel those of s06e01c. New: REF-ELISHA (the bald crown from 2 Kings 2:23, all else I) and REF-JEHOSHAPHAT (looks I; thirty-five at his accession, 2 Chronicles 20:31).",
 "19:4 his wish to die is spoken as written and painted only as exhaustion under the broom tree. 19:5 and 7 the angel is a man in a white robe without wings.",
 "19:11-12 wind, earthquake and fire are painted without anyone in them; the 'still, small voice' is a silent mountain in soft light. God is never pictured.",
 "19:16-17 Hazael and Jehu stand far apart and apart from Elisha, as foretold; 'put to death' is a sword on a stone. 19:19 'twelve teams' is painted as many teams, not counted. 19:21 the slaughter is not shown.",
 "2 Chronicles 17 stands here because Jehoshaphat's reign began in the time of Ahab (1 Kings 22:41); his later years (2 Chronicles 19-20) belong to s06e01f, after 1 Kings 22.",
]
finish(ID, "A Still, Small Voice", "1 Kings 19; 2 Chronicles 17, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: 1 Kings 19 and verses of 2 Chronicles 17.", "The imagery is artistic interpretation."], b1['style'], takes=2)
from collections import Counter
k = Counter(('b1ki19_' if s['id'][0] == 'A' else 'b2ch17_') + s['id'][1:3] for s in author._stills if s['tag'] != 'REF'); assert set(k) == {b['id'] for b in author._beats}, set(k) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / k[b['id']] <= 28: print('  words per picture', b['id'], w, k[b['id']])
