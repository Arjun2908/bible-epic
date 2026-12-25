#!/usr/bin/env python3
"""Builds episodes/s07e02c/episode.json (Daniel 6-7, selected verses; a lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e02c'; a = L('s06e01b'); c = L('s06e02d'); b5 = L('s06e05b')
C = {
 'DANIEL_O': {"name": "Daniel in his old age", "ref": "refs/REF-DANIEL-OLD.jpg", "voice": "am_michael -1",
  "desc": "Daniel in his old age, a slender, upright Judean man of about eighty with olive skin, a long, oval, finely wrinkled face with a high forehead, a slender, straight nose, calm hazel eyes under level white brows and a small mole on the left cheek, short, neatly cut, snow-white hair and a short, trimmed, snow-white beard, wearing an ankle-length long-sleeved robe of plain dark-blue wool with a narrow silver-grey border, a wide cream sash and simple leather shoes"},
 'DARIUS': {"name": "King Darius", "ref": "refs/REF-DARIUS-MEDE.jpg", "voice": "bm_daniel -1",
  "desc": "King Darius, a heavy, dignified man of about sixty-two with light-brown skin, a broad, fleshy, good-natured face with pouches under his dark brown eyes, a strong, curved nose, long grey hair curled at the neck and a long, full, carefully curled grey beard cut straight at the bottom, wearing a low, round, fluted cap of gold-coloured felt, an ankle-length, wide-sleeved robe of deep purple with a broad, plain golden border, and a gold signet ring on his right hand"},
}
B = {k: c['blocks'][k] for k in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS', 'SHEETBG', 'GRAVE', 'NOGORE']}; B['BABYLON'] = b5['blocks']['BABYLON']
B.update({
 "SATR": "satraps and administrators of the empire, bearded men between forty and sixty with light-brown skin in ankle-length, wide-sleeved robes of ochre, dark red, dark green and brown with low, round felt caps",
 "PGUARD": "palace guards, bearded men in ankle-length robes of dull red and brown with plain cloth caps, each with one upright spear",
 "HALLP": "a wide, dim palace hall with plain walls of glazed, dark-blue and tan brick and square wooden pillars painted dull red; no arches, no writing, no pictures",
 "HALLB": "Behind there is only one plain wall of tan and dark-blue brick, out of focus",
 "UPROOM": "a simple, plain upper room with whitewashed mud-brick walls and one square, open window with a wooden shutter, through which the evening light falls in",
 "DEN": "a large, deep, round, dark pit cut out of the rock, with bare stone walls, straw and dust on the floor",
 "LIONS": "big, full-grown lions, male ones with dark-brown manes and lionesses",
 "MOUTHD": "the round opening of a deep pit in a paved yard between high mud-brick walls",
 "STONE": "one huge, flat, round, rough stone slab",
 "DREAM": "Painted as a dream vision by night, in deep blue, black and dark gold",
 "SEAN": "a boundless, black, storm-torn sea at night from edge to edge of the picture, without any land, shore, city, building or person",
 "BEAST4": "one huge, black, monstrous beast, like no animal on earth, with massive shoulders, dull grey iron teeth and bronze claws",
 "FIRETH": "a high throne made wholly of fire, with blazing wheels of fire at its sides, and on it only one dazzling, snow-white, formless radiance: no figure, no person, no face, no hands and no body is seen in it",
 "HEAV": "The whole background is only deep blue-black space with golden radiance: no hills, no mountains, no land",
 "SAINTS": "people of many nations, men, women and children, dark-skinned, olive-skinned and fair, in simple robes of white and cream",
})
VO = {"DA": C['DANIEL_O']['voice'], "KI": C['DARIUS']['voice'], "SA": "bm_fable -1", "HE": "am_eric", "IN": "bm_lewis"}
n = 0
def say(ch, v, who=None, open_=False, base='N'):      # words inside the double quotation marks go to who (a list: one speaker per quotation); open_ = the quotation was opened in an earlier verse
    global n
    segs = []; inq = open_; q = 0
    for part in re.split('([“”])', bsb.verse('DAN', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert who or not inq, (ch, v); w = who if not isinstance(who, list) else who[min(q, len(who) - 1)]
            segs.append({"sp": w if inq else base, "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bdan{ch}_{v:02d}", "ref": {"book": 'DAN', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(6, 1), (6, 2), (6, 3), (6, 4), (6, 5, 'SA'), (6, 6, 'SA'), (6, 7, 'SA', 1), (6, 9), (6, 10), (6, 11), (6, 13, 'SA'), (6, 14), (6, 16, 'KI'), (6, 17), (6, 18), (6, 19), (6, 20, 'KI'), (6, 21, 'DA'), (6, 22, 'DA', 1), (6, 23), (6, 24), (6, 26, 'KI', 1), (6, 27, 'KI', 1), (6, 28),
          (7, 1), (7, 2, 'DA')] + [(7, v, 'DA', 1) for v in (3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16)] + [(7, 17, 'IN', 1), (7, 18, 'IN', 1), (7, 26, 'IN', 1), (7, 27, 'IN', 1), (7, 28, 'DA', 1)]: say(*x)
next(b for b in author._beats if b['id'] == 'bdan6_28')['pause'] = 2.6
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people'}
SHUT = " All lips stay closed; nobody smiles."
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from the first frame to the last; nobody enters and nobody leaves the picture." if k else " Nobody enters and nobody leaves the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
SH = "full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-DANIEL-OLD', "Character reference sheet of {DANIEL_O}: " + SH); REF('REF-DARIUS-MEDE', "Character reference sheet of {DARIUS}: " + SH)

# ===== A: Daniel 6, the den of lions
M('A01a', "In {HALLP}, {DARIUS}, sits on a high wooden throne, and before him in long rows stand a great many {SATR}. {GRAVE}. Wide view.", "The king lifts his hand a little; the men stand still.")
M('A02a', "{DANIEL_O}, sits at a low table between two {SATR}, and checks plain, blank clay tablets with a calm look. {THREE}. {NOWRITE}. {HALLB}. Medium view.", "The old man moves one tablet slowly aside; the two others watch.", 3)
M('A03a', "{DARIUS}, stands beside {DANIEL_O}, on a high terrace and with an open hand shows him a wide, green river land. {TWO}. {NOHALO}. Seen from the side. Medium-wide view.", "Only the king speaks, kindly; the old man listens." + LIPS, 2)
M('A04a', "At night by one flat clay lamp four {SATR}, bend over heaps of blank clay tablets and search, angry and tired. {FOUR}. {NOWRITE}. {HALLB}. Medium view.", "One man pushes a tablet away and shakes his head slowly; the others stand still.", 4)
M('A04b', "Close view of {DANIEL_O}, upright, honest, with a quiet look. {ONE}. {HALLB}. {NOHALO}.", "", 1)
M('A05a', "Close view of two {SATR}, whispering, their heads together, a cunning look in their eyes. {TWO}. Dark, plain background.", "One of them whispers; the other narrows his eyes." + LIPS, 2)
M('A06a', "In {HALLP}, a crowd of {SATR}, bows deeply before {DARIUS}, on his throne. Medium-wide view, from the side.", "The men stay bowed; the king looks down at them.")
M('A07a', "Close view of one satrap of about fifty with a black, curled beard, an ochre robe and a low felt cap, speaking with flattering sweetness, both hands spread. {ONE}. {HALLB}.", "He speaks smoothly, his head still." + LIPS, 1)
M('A07b', "Close view of {DARIUS}, flattered, one hand in his grey beard. {ONE}. {HALLB}.", "", 1)
M('A07c', "Seen from above: deep in {DEN}, in the half dark, three {LIONS}, pace round and look up, their eyes catching the light. {NOPEOPLE}. {NOGORE}.", "The three lions walk slowly round.", 0)
M('A09a', "Close view: a heavy hand with a gold signet ring presses the ring into a lump of soft, reddish clay on a plain, blank document. {HANDS}: exactly one hand, with a purple sleeve. {NOWRITE}.", "")
M('A10a', "{DANIEL_O}, walks up an outer stair to the door of a plain, flat-roofed mud-brick house at evening. {ONE}. Seen from behind. {NOHALO}. Wide view.", "He climbs slowly on, seen from behind.", 1)
M('A10b', "In {UPROOM}, {DANIEL_O}, kneels before the open window, his open hands lifted, his face toward the evening light. {ONE}. {NOHALO}. Seen from the side. Medium-wide view.", "He prays quietly; his lips move a little, his hands stay where they are.", 1)
M('A10c', "Close view of the face of {DANIEL_O}, praying with closed eyes, evening light on his white hair. {ONE}. {NOHALO}. Plain whitewashed wall behind him.", "", 1)
M('A11a', "In a narrow lane at dusk a group of {SATR}, stand pressed against a mud-brick wall and look up triumphantly to a lit, open window, in which, small, a white-haired man is seen kneeling. Wide view.", "The men stand still and look up; one lifts his hand to point.")
M('A13a', "In {HALLP}, three {SATR}, stand before the throne of {DARIUS}, and accuse, one pointing back toward the door; the king has gone pale. {FOUR}. Medium view, from the side.", "Only the man who points speaks; the king does not move." + LIPS, 4)
M('A13b', "Close view of {DARIUS}, who understands that he has been trapped, dismay in his eyes. {ONE}. {HALLB}.", "", 1)
M('A14a', "{DARIUS}, stands alone at a high, square window and looks at the setting sun, one fist pressed to his mouth. {ONE}. {HALLP}. Medium view.", "He stands still; his chest rises and falls heavily.", 1)
M('A16a', "By torchlight two {PGUARD}, lead {DANIEL_O}, upright and calm, across a yard to {MOUTHD}. {THREE}. {NOGORE}. {NOHALO}. Wide view.", "The three walk slowly toward the dark opening.", 3)
M('A16b', "At the edge of {MOUTHD}, {DARIUS}, bends forward with outstretched hand, tears in his eyes, and speaks down into the dark. {ONE}. Night, torchlight from the left. Medium view.", "He speaks with a trembling mouth, his hand stretched out.", 1)
M('A17a', "Four strong men in short brown tunics push {STONE}, over a round, dark opening in a paved yard. {FOUR}. Night, torchlight. Medium-wide view.", "The men lean against the stone; it moves a very little.", 4)
M('A17b', "Close view: a gold signet ring is pressed into a lump of clay on a cord that is stretched across a big, rough stone. {HANDS}: exactly one hand. {NOWRITE}.", "")
M('A18a', "Deep night. {DARIUS}, without his cap, sits on the edge of his bed in a dark chamber, awake, his head in his hands; a full, untouched table stands beside him. {ONE}. Medium-wide view.", "He sits still, his head in his hands; only his breath moves him.", 1)
M('A19a', "First grey light. {DARIUS}, hurries alone across an empty paved yard, his purple robe gathered in both hands. {ONE}. Wide view.", "He hurries on across the yard.", 1)
M('A20a', "{DARIUS}, on his knees beside a big, round stone that has been pushed half aside, bends over the dark gap and cries out. {ONE}. Pale dawn light. Medium view.", "He calls down into the dark, his hands on the stone.", 1)
M('A20b', "Seen from the bottom of a deep, dark pit: high above, a narrow, bright gap beside a round stone, and in it the small, dark head of a man bending over. View straight up.", "")
M('A21a', "Deep in {DEN}, one pale shaft of morning light falls on {DANIEL_O}, who sits upright and unhurt on the straw among four {LIONS}, that lie peacefully round him. {ONE}. {NOHALO}. {NOGORE}. Wide view.", "The lions lie still and breathe; the old man lifts his face to the light.", 1)
M('A22a', "Close view of {DANIEL_O}, looking up out of the dark, a quiet joy on his face, his hand on the mane of a big, sleeping lion. {ONE}. {NOHALO}. {NOGORE}.", "He speaks calmly upward; the lion sleeps." + LIPS, 1)
M('A22b', "Painted as a memory: in {DEN}, at night, a tall, still, grave man in a softly shining white robe, without wings, stands between {DANIEL_O}, who sits on the ground, and {LIONS}, that lie down with closed jaws. {TWO}. {NOHALO}. Wide view.", "", 2)
M('A23a', "In bright morning light men pull {DANIEL_O}, up on ropes out of {MOUTHD}, and {DARIUS}, runs toward him with open arms. {NOHALO}. {NOGORE}. Medium-wide view.", "The men hold the ropes; the king stands with open arms, overjoyed.")
M('A23b', "{DARIUS}, holds {DANIEL_O}, by both shoulders and looks him over from head to foot, amazed. {TWO}. {NOHALO}. Morning light. Medium view.", "The two stand still; the king shakes his head in wonder.", 2)
M('A24a', "Seen from behind: a group of {SATR}, is led away by {PGUARD}, with lowered heads through a dark gate into a yard. {NOGORE}. No women and no children. Wide view.", "They walk slowly on, away from us, into the dark gate.")
M('A24b', "Night over a paved yard: a round, black opening in the ground, and beside it lie five empty, soft, crumpled cloth caps in dull red, ochre and green, dropped in the dust. {NOPEOPLE}. {NOGORE}. Wide view.", "", tag='I')
M('A26a', "{DARIUS}, stands on the steps of his throne in {HALLP}, and speaks a decree with a raised hand; a kneeling scribe before him holds a blank clay tablet. {TWO}. {NOWRITE}. Medium-wide view.", "Only the king speaks, solemnly; the scribe does not move." + LIPS, 2)
M('A26b', "Messengers on fast horses ride out in different directions from the high gate of a huge city of tan mud brick at sunrise. Seen from above. Very wide view.", "The riders gallop on, away from the gate.")
M('A27a', "{DANIEL_O}, stands on a flat roof under a clear, starry sky, seen from behind, and lifts both open hands. {ONE}. {NOHALO}. Wide view.", "He stands still with lifted hands; the stars stay fixed.", 1)
M('A28a', "In a sunlit garden court with a pool {DANIEL_O}, walks slowly with a plain staff, and two young officials follow him with respect. {THREE}. {NOHALO}. Medium-wide view.", "The three walk slowly on.", 3)

# ===== B: Daniel 7, the vision
M('B01a', "Night. {DANIEL_O}, lies asleep on a simple bed, his face restless, in dim blue light from a square window. {ONE}. {NOHALO}. Medium view.", "He sleeps restlessly; his head moves a very little.", 1)
M('B01b', "Early morning. {DANIEL_O}, sits at a low table and writes with a reed pen on a sheet that is turned away from us, pale and shaken. {ONE}. {NOWRITE}. Plain whitewashed wall behind him. Medium view.", "", 1)
M('B02a', "{DREAM}: {SEAN}, whipped up from four sides at once by mighty winds, waves like mountains crash together under torn clouds. {NOPEOPLE}. Very wide view.", "")
M('B03a', "{DREAM}: out of {SEAN}, rise the heads and shoulders of exactly four huge animals, half hidden in spray and darkness: far left a lion, next to it a bear, next a spotted leopard, and far right a black, horned monster. No dragons, no snakes. {NOPEOPLE}. Very wide view.", "")
M('B04a', "{DREAM}: a huge, tawny lion with two mighty eagle's wings stands on a black shore, the storm in its mane. One single animal. {NOPEOPLE}. Wide view.", "The lion breathes heavily; its wings move a very little.", 0)
M('B04b', "{DREAM}: the same lion, now without wings, stands upright on its two hind legs like a man on a black shore, torn feathers falling round it. One single animal. {NOPEOPLE}. Wide view.", "")
M('B05a', "{DREAM}: a gigantic, dark-brown bear, one shoulder raised higher than the other, stands on bare black rock and holds exactly three long, thin, curved, white rib bones side by side between its teeth. One single animal. Behind it only black sea and night sky, no city, no buildings. {NOPEOPLE}. {NOBLOOD}. Medium-wide view.", "The bear stands and growls; the three bones stay between its teeth.", 0)
M('B05b', "{DREAM}: close view of the small, burning eyes and the broad, dark snout of a gigantic bear in the night. {NOPEOPLE}. {NOBLOOD}. The eyes are natural, without glow.", "")
M('B06a', "{DREAM}: a huge, black-spotted leopard with exactly four heads side by side on four necks, two on the left and two on the right, and four bird's wings on its back, two on each side, stands facing us, exactly from the front, on a black shore. One single animal. {NOPEOPLE}. Wide view.", "")
M('B06b', "{DREAM}: close view of the black-spotted back of a huge leopard with folded, grey-brown bird's wings on it, wet with sea spray. No head is seen. {NOPEOPLE}.", "")
M('B07a', "{DREAM}: {BEAST4}, strides out of the black sea, seen from low down, fire-lit smoke behind it. Only sea and sky, no city, no buildings. {NOPEOPLE}. {NOBLOOD}. Wide view.", "The beast stands and snorts; smoke drifts behind it.", 0)
M('B07b', "{DREAM}: close view of huge, dull grey iron teeth in the open, black jaws of a beast. {NOPEOPLE}. {NOBLOOD}.", "")
M('B07c', "{DREAM}: broken city walls and crushed towers under one gigantic, black foot with bronze claws. {NOPEOPLE}. {NOBLOOD}. Wide view.", "")
M('B08a', "{DREAM}: close view of the top of a black, monstrous head with a thick row of long, dark, curved horns; in the middle between them stands one small, pale horn with two human eyes and a small, open human mouth in it, and beside it three big horns lie broken off. {NOPEOPLE}. {NOBLOOD}.", "")
M('B08b', "{DREAM}: close view of {DANIEL_O}, staring in horror at something above him, cold, blue light on his face. {ONE}. {NOHALO}. Dark background.", "", 1)
M('B09a', "{DREAM}: high in the dark stand many empty thrones of golden light in a wide half circle. {NOPEOPLE}. {HEAV}. Very wide view.", "")
M('B09b', "{DREAM}: {FIRETH}. {HEAV}. Very wide view, from far below.", "The fire of the throne burns calmly; the white radiance stays exactly as it is painted and no figure appears in it.", 0)
M('B10a', "{DREAM}: a broad river of fire flows from a far, white radiance through the dark, and on both sides stand countless thousands of tiny, white, shining figures in endless rows. {FORMLESS}. {HEAV}. Very wide view.", "")
M('B10b', "{DREAM}: close view of several great, open books with blank, shining pages in golden light. {NOPEOPLE}. {NOWRITE}. {HEAV}.", "")
M('B11a', "{DREAM}: a gigantic, black beast sinks down into a sea of flames and is swallowed up by the fire. {NOPEOPLE}. {NOBLOOD}. Very wide view.", "The flames burn high over the dark shape.", 0)
M('B11b', "{DREAM}: {DANIEL_O}, stands tiny on a black shore, seen from behind, before a sky full of fire and light. {ONE}. {NOHALO}. Very wide view.", "", 1)
M('B13a', "{DREAM}: high over the earth one single human figure in a long, light robe, tiny, seen from behind, comes on bright white clouds toward a far, dazzling, white radiance. {ONE}. {FORMLESS}. {NOHALO}. No wings. Very wide view.", "The bright clouds drift slowly on; the tiny figure stands still, seen from behind.", 1)
M('B13b', "{DREAM}: before {FIRETH}, stands one single human figure in a long, light robe, small, seen from behind. {ONE}. {HEAV}. Very wide view.", "", 1)
M('B14a', "{DREAM}: on a wide plain under golden morning light countless {SAINTS}, kneel, all turned toward a bright radiance in the sky. {FORMLESS}. {NOHALO}. Seen from behind. Very wide view.", "The people stay kneeling; the light stays as it is painted.")
M('B14b', "Seen from high above: the round horizon of the earth with seas and lands under a wide, golden sunrise. {EMPTY}. Very wide view.", "")
M('B15a', "Close view of {DANIEL_O}, awake in the dark, deeply frightened, his hand at his forehead. {ONE}. {NOHALO}. Dark background.", "He breathes fast; his hand stays at his forehead.", 1)
M('B16a', "{DREAM}: {DANIEL_O}, small, turns to one tall figure in a shining white robe, without wings, who bends down to him and speaks. {TWO}. {NOHALO}. {HEAV}. Medium-wide view.", "The tall figure speaks quietly; the old man listens.", 2)
M('B17a', "{DREAM}: four dark kings with crowns, faceless shadows, rise one behind another from a black, cracked earth. {FOUR}. Wide view.", "")
M('B18a', "{SAINTS}, stand close together, old and young, their faces lifted, full of hope, in golden light. {NOHALO}. Medium view.", "The people stand still; the light stays as it is painted.")
M('B26a', "{DREAM}: a black, iron crown lies broken in two in the ashes, golden light falls on it. {NOPEOPLE}. Close view.", "")
M('B27a', "A wide, green, peaceful land with rivers, cornfields and villages lies in the first golden sunlight, and countless {SAINTS}, small, walk through it, singing. {NOHALO}. Very wide view.", "The people walk slowly on through the fields.")
M('B27b', "Close view of an old woman, a dark-skinned young man and a small child, side by side in white robes, golden light on their glad faces. {THREE}. {NOHALO}. Soft, bright background.", "", 3)
M('B28a', "{DANIEL_O}, stands at an open window at dawn, pale, seen from the side, one hand on the window frame, and looks out over the roofs of a great, tan city. {ONE}. {NOHALO}. Medium view.", "He stands still and looks out." + SHUT, 1)
M('B28b', "Close view: an old, wrinkled hand slowly closes a rolled-up document with a cord. {HANDS}: exactly two hands, with dark-blue sleeves. {NOWRITE}.", "", tag='I')

NOTES = [
 "Text: selected, whole verses of Daniel 6 and 7; every word verbatim BSB, one beat per verse. Spoken: 6:1-7, 9-11, 13-14, 16-24, 26-28; 7:1-11, 13-18, 26-28. Left out: 6:8, 12, 15, 25; 7:12, 19-25 (the repeated question and the longer answer about the fourth beast). Nothing is summed up. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, SA the satraps, KI Darius, DA Daniel (all of his own account 7:2-28), IN the one who interprets (7:17-18, 26-27).",
 "Still ids: A = chapter 6, B = 7, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-DANIEL-OLD (about eighty: he came to Babylon as a youth in 605 BC) and REF-DARIUS-MEDE (sixty-two, from Daniel 5:31; the rest I). Who this Darius was is a debated question; the film shows what the text says and does not decide it.",
 "6:22 the angel is a man in a white robe without wings. 6:24 is spoken as written; shown are the men led away and an empty opening, no women, no children, no dead.",
 "7:9 'the Ancient of Days': God is not shown with a face or a body. The text speaks of white clothing and hair like wool; the film paints a throne of fire with a snow-white radiance only.",
 "7:13 'One like the Son of Man' is a human figure from behind, tiny; the Gospels take the words up (Matthew 26:64), the film does not name him here. The four beasts are painted as described; which kingdoms are meant is not said. The ten horns of 7:7 are not counted in the picture.",
]
finish(ID, "The Den of Lions", "Daniel 6-7, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Daniel 6 and 7.", "The imagery is artistic interpretation."], re.sub(r'(?<=olive and cream\. ).*?(?=: where people)', 'Babylon under the Medes and Persians, more than two thousand five hundred years ago', a['style']).replace('they are Israelites of that time', 'they are people of that time'), takes=2)
assert 'Medes' in json.load(open(f'episodes/{ID}/episode.json'))['style']
from collections import Counter
k = Counter(f"bdan{6 + 'AB'.index(s['id'][0])}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(k) == {b['id'] for b in author._beats}, set(k) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / k[b['id']] <= 30: print('  words per picture', b['id'], w, k[b['id']])
