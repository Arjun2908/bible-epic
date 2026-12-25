#!/usr/bin/env python3
"""Builds episodes/s10e01b/episode.json (Revelation 5-9). Run from the repo root. JOHN_OLD, the throne, the elders and the living creatures come from s10e01a word for word."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's10e01b'; r = L('s10e01a')
C = {'JOHN_OLD': r['characters']['JOHN_OLD']}
C['LAMB'] = {"name": "the Lamb", "ref": "refs/REF-LAMB.jpg", "voice": "am_adam 1",
  "desc": "the Lamb as John saw Him: one young, strong, snow-white lamb with clean, curly wool, standing upright and alive, quiet, noble and full of dignity, with a healed, dark-red scar across the front of its throat, exactly seven short, smooth, ivory horns in one row like a crown on its head and seven clear, wise, golden-brown eyes in its gentle face, one large eye on each side as every lamb has and five smaller ones between them on the forehead"}
B = {k: r['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE', 'DARKV', 'THRONE', 'BOW', 'SEA', 'ELDERSR', 'LION', 'CALF', 'MANF', 'EAGLE', 'SOLEMN', 'ROCKBG']}
B.update({
 "NOTANIMAL": "Reverent and solemn, not cute, not a monster",
 "NOBLOOD": "No blood, no wounds, no corpse",
 "SCROLL": "one thick, tightly rolled scroll of pale parchment, held shut by exactly seven round seals of dark-red wax in one straight row along its edge, seven in all; no writing is seen on it",
 "ANGELH": "a tall, strong, calm man without age, with short dark hair and a clean-shaven, serious face, in one long, plain, softly shining white robe, without wings and without a halo",
 "ANGELS": "angels, tall, strong, calm men without age in long, plain, softly shining white robes, without wings and without haloes",
 "TRUMPET": "one long, straight, slender, plain trumpet of beaten silver",
 "ALTAR": "a plain, square altar of pure gold, as high as a man's chest, with one small, simple horn at each of its four upper corners",
 "PEOPLEW": "men and women, old and young, of every nation of the earth, dark brown, light, olive-skinned and East Asian, black-haired, grey, red-haired and fair",
 "ROBESW": "in long, plain, pure white robes",
 "TRIBES": "Israelites, olive-skinned, dark-haired, bearded men, women in head shawls and children, in simple tunics and tasselled mantles of undyed, brown, blue and dark-red wool",
 "EARTHLY": "people of the ancient world, in simple tunics and cloaks of brown, grey, green and dull blue",
 "LANDH": "a wide land of green hills, woods, rivers and a deeply cut coast, seen from a very great height",
 "ASHSKY": "a low, heavy, dark sky full of brown-grey smoke",
 "LOCUST": "a great winged locust as John saw it: a body strong and armoured like a small war-horse, a harsh, pale-grey, clean-shaven, angular human face with cold eyes and very long, straight, black hair like a woman's, a plain ring like gold on its head, a breastplate of dark iron scales, large, veined, transparent wings and a long, jointed, curled tail with a scorpion's sting",
 "LHORSE": "a strong, dark horse with the maned head of a lion",
 "RIDERB": "a rider in a plain, closed helmet, whose face is not seen",
})
VO = {"JN": "bm_lewis -2", "JS": "am_adam 1", "MA": "am_fenrir -1", "EL": "bm_daniel -1", "LC": "am_onyx -2", "SG": "bm_fable -1", "AS": "am_michael", "CR": "bf_emma", "VC": "am_echo -2", "MY": "bf_alice", "KG": "am_puck -2", "SA": "am_eric", "MU": "af_heart", "EA": "bm_fable 1", "GA": "am_fenrir -3"}
R5 = 'REV'
SP = {(R5, 5, 2): 'MA', (R5, 5, 5): 'EL', (R5, 5, 9): 'SG', (R5, 5, 10): 'SG', (R5, 5, 12): 'AS', (R5, 5, 13): 'CR', (R5, 5, 14): 'LC',
      (R5, 6, 1): 'LC', (R5, 6, 3): 'LC', (R5, 6, 5): 'LC', (R5, 6, 6): 'VC', (R5, 6, 7): 'LC', (R5, 6, 10): 'MY', (R5, 6, 16): 'KG', (R5, 6, 17): 'KG',
      (R5, 7, 3): 'SA', (R5, 7, 10): 'MU', (R5, 7, 12): 'AS', (R5, 7, 13): 'EL', (R5, 7, 14): ['JN', 'JN', 'EL'], (R5, 7, 15): 'EL', (R5, 7, 16): 'EL', (R5, 7, 17): 'EL',
      (R5, 8, 13): 'EA', (R5, 9, 14): 'GA'}
beats([(R5, 5, 1, 14), (R5, 6, 1, 17), (R5, 7, 1, 17), (R5, 8, 1, 13), (R5, 9, 1, 21)], SP)
for b in author._beats:
    for s in b['segs']: s['sp'] = 'JN' if s['sp'] == 'N' else s['sp']      # John himself tells what he saw
def P(i, prompt, tag='T'): S(i, prompt, '', tag)      # a picture without a clip
FR = FROZEN + " No one new enters from any side."
SHUT = " Lips stay closed."
LT = " The light stays exactly as it is painted: no figure, no ray and no new light appears in it."
LMB = " The Lamb keeps exactly the same face, horns and eyes; its mouth stays closed."
def N(n): return f" Exactly {n} from beginning to end."

REF('REF-LAMB', "Reference sheet of an animal, {LAMB}: a full-body side view and a close view of the head and chest from in front, side by side, on a plain warm-grey background. One lamb only, shown twice, exactly alike both times. {NOTANIMAL}. No halo, no banner, no cross, no blood. {SHEETBG}.")

# ===== A: chapter 5, the scroll and the Lamb
P('A01a', "{THRONE}; {BOW}. In the middle of the radiance floats {SCROLL}. {NOPEOPLE}. {DARKV}. Wide, solemn view.")
P('A01b', "Close view of {SCROLL}, floating in warm, golden, formless light. {FORMLESS}. {NOPEOPLE}. Exactly seven seals.")
S('A02a', "On a high, clear crystal floor {ANGELH}, stands with his arms wide open and calls out with all his strength into the distance; a great golden light falls on him from the right. {ONE}. {DARKV}. Medium-wide view.",
  "He calls out once with his arms spread, then waits and listens." + N('one person') + LIPS + LT + FR)
P('A03a', "Countless {EARTHLY}, tiny, stand far apart on an endless, dark plain, all with bowed heads and empty, hanging hands; far away on the horizon one narrow line of golden light. {NOWRITE}. Very wide view from above.", 'I')
S('A04a', "Close view of {JOHN_OLD}, weeping bitterly, tears on his wrinkled cheeks and one thin hand pressed to his breast. {ONE}. {DARKV}. {NOHALO}.",
  "He weeps silently, his shoulders tremble a little, his hand stays on his breast." + N('one man') + SHUT + EYES + FR)
S('A05a', "One of the {ELDERSR}, bends down on the right to {JOHN_OLD}, who kneels weeping on the left; the elder lays a hand on his shoulder and points with the other hand to a golden light outside the picture on the right. {TWO}. {DARKV}. Medium view.",
  "The elder speaks kindly, his arm stretched out and still; the old man lifts his wet face." + N('two men') + LIPS + FR)
P('A05b', "A mighty lion with a full, dark-golden mane stands on a bare, rocky height of the hills of Judah in the first golden light of morning and looks out calmly over the land. Exactly one lion. {NOPEOPLE}. {NOWRITE}. Wide view.")
S('A06a', "In the very middle before {THRONE}, stands {LAMB}. Behind it at the left and right, small and dim, rows of {ELDERSR}, on white thrones. {NOTANIMAL}. Exactly one lamb. Wide, solemn view.",
  "The Lamb stands quite still and breathes; the elders sit still." + LMB + LT + FR)
S('A06b', "Close view of {LAMB}, looking straight at us with deep, calm love. A plain, dark-golden, formless light behind it. {NOTANIMAL}. {NOPEOPLE}.",
  "The Lamb looks at us and breathes quietly." + LMB + LT + FR)
S('A07a', "{LAMB}, stands before a great, formless, golden radiance, and upright between its forefeet stands {SCROLL}. {FORMLESS}. {NOTANIMAL}. {NOPEOPLE}. Medium view.",
  "The Lamb lowers its head a little over the scroll; the scroll does not move." + LMB + LT + FR)
S('A08a', "Seen from the side on a clear crystal floor: long rows of {ELDERSR}, have fallen on their knees with bowed heads, a small wooden harp or a golden bowl in their hands, before {LAMB}, which stands on the right in golden light. Exactly one lamb. Wide view.",
  "The elders kneel quite still with bowed heads; the Lamb stands and looks at them." + LMB + LT + FR)
S('A08b', "Close view: two old, wrinkled hands in white sleeves hold up a round, plain golden bowl, from which fine, pale incense smoke rises straight up; beside it, held by another hand, the edge of a small wooden harp. {HANDS}. {NOWRITE}. Dark background.",
  "The hands hold the bowl still; the thin smoke rises straight up and stays as thin as it is painted.")
S('A09a', "Three {ELDERSR}, on their knees, sing with lifted faces and play small, plain wooden harps; golden light from the right. {THREE}. {DARKV}. Medium-close view.",
  "The three touch the strings softly and sing quietly, their lips barely parting." + N('three men') + EYES + FR)
S('A09b', "Close together stand {PEOPLEW}, about twelve of them, in the simple clothes of many ancient lands, and look up to the right, moved, in warm golden light. {NOSMILE}. {NOWRITE}. {NOHALO}. Medium view.",
  "They look up and breathe quietly; each stays where he is painted." + SHUT + EYES + LT + FR)
S('A10a', "On a green height in clear morning light stand five people in plain white linen robes with quiet, upright dignity: an old slave with scarred hands, a dark-skinned young woman, a fisherman with a red beard, an old woman and a boy of ten; a wide, green land lies before them. Exactly five people. {NOHALO}. Medium-wide view.",
  "The five stand still and look out over the land; the hems of their robes stir a little." + N('five people') + SHUT + SKY + FR, 'I')
P('A11a', "Round {THRONE}, small and far away in the middle, stand ring upon ring of countless {ANGELS}, up and down and on every side, thousands and thousands, fading into golden distance like stars. Immense, very wide view from above.")
S('A12a', "Close view of four {ANGELS}, side by side, of different faces, light and dark-skinned, singing with lifted heads; behind them endless rows of others, out of focus in golden light.",
  "The four sing quietly, their lips barely parting, their heads lifted and still." + EYES + LT + FR)
P('A13a', "A wide morning coast full of life: a great flock of white birds over the sea, two whales and a shoal of silver fish in the clear water, deer, cattle, sheep and a lion side by side on the green shore, small people on a hill, all turned toward one bright, formless light high in the sky. {FORMLESS}. {NOWRITE}. Very wide view.")
S('A13b', "On a hill in the golden light of morning a shepherd, a mother with a child on her arm, a dark-skinned old man and a girl stand with lifted open hands and praise God. {FOUR}. Sheep lie round them in the grass. {NOHALO}. Medium view.",
  "They stand with lifted hands and praise quietly; the sheep lie still. The child stays on the mother's arm." + SKY + FR, 'I')
S('A14a', "Seen from the side: a long row of {ELDERSR}, lies bowed with their faces to a clear crystal floor that mirrors them, their hands stretched out before them; a great golden light on the right. No figure in the light. Wide view.",
  "The elders stay bowed, quite still." + LT + FR)

# ===== B: chapter 6, six seals
S('B01a', "{LAMB}, stands on the left in golden light over one thick, rolled parchment scroll that lies before it; one round, dark-red wax seal at the end of the row has just broken in two pieces, the others are whole. {NOTANIMAL}. {NOPEOPLE}. {NOWRITE}. Medium-close view.",
  "The Lamb looks down at the scroll; the two pieces of the broken seal lie still." + LMB + LT + FR)
S('B01b', "{LION}, lifts its head and calls into the dark. {DARKV}, lit from the right by golden light. Exactly one creature. {SOLEMN}. Medium view.",
  "It lifts its head and calls once with half-open mouth, then stands still." + N('one creature') + FR)
S('B02a', "A white horse gallops from left to right over a dark, wide plain under a torn sky; its rider, a stern, clean-shaven man in a plain white tunic and a cloak, holds a long wooden bow in one hand and wears a simple green wreath as a crown. Exactly one horse and one rider. Wide view.",
  "The horse gallops on in place with a flying mane; the rider sits upright and holds the bow still." + N('one horse and one rider') + SKY)
S('B03a', "{CALF}, lifts its head and calls into the dark. {DARKV}, lit from the left by golden light. Exactly one creature. {SOLEMN}. Medium view.",
  "It lifts its head and calls once, then stands still." + N('one creature') + FR)
S('B04a', "A bright, fiery-red horse rears over a dark plain under a blood-red evening sky; its rider, a hard-faced man in a dark tunic and a plain helmet, holds one very big, broad, plain sword upright. Exactly one horse and one rider. {NOBLOOD}. Wide view.",
  "The horse stamps and shakes its mane; the rider holds the sword upright and still." + N('one horse and one rider') + SKY)
P('B04b', "On a wide plain under a dark-red, smoky sky two huge crowds of {EARTHLY}, run at each other with spears and sticks, far away and small, dust between them. They have not met yet. {NOBLOOD}. Very wide view from above.", 'I')
S('B05a', "{MANF}, calls into the dark. {DARKV}, lit from the right by golden light. Exactly one creature. {SOLEMN}. Medium view.",
  "It calls once with a calm face, then its lips close." + N('one creature') + LIPS + FR)
S('B05b', "A black horse walks slowly from right to left over cracked, dry earth; its rider, a gaunt man in a dark cloak, holds up a simple pair of scales with two empty bronze pans. Exactly one horse and one rider. Grey, dusty light. Medium-wide view.",
  "The horse walks slowly on; the scales swing a very little." + N('one horse and one rider') + SKY)
P('B06a', "Close view on a bare wooden table: one small measure of wheat beside one silver coin, three small measures of barley beside another silver coin, and at the back, untouched, one jar of oil and one jar of wine. The two coins are smooth and blank. {NOPEOPLE}. {NOWRITE}.")
P('B06b', "Close view of the thin, empty, outstretched hands of a hungry man, a woman and a child round one small heap of grain. {HANDS}. {NOWRITE}.", 'I')
S('B07a', "{EAGLE}, hangs with outspread wings and calls into the dark. {DARKV}, lit from below by golden light. Exactly one creature. {SOLEMN}. Wide view.",
  "It hangs in the same place with outspread wings and calls once." + N('one creature') + FR)
S('B08a', "A thin, pale, ashen-green horse walks toward us out of a cold mist; its rider is wrapped from head to foot in a grey, hooded shroud, no face is seen under the hood, only darkness; close behind it follows a huge, formless, black shadow. Exactly one horse and one rider. {NOBLOOD}, no skeleton. Wide view.",
  "The horse comes one slow step nearer; the rider sits quite still; the shadow behind stays as it is painted." + N('one horse and one rider') + FR)
P('B08b', "{EMPTY}. An abandoned village under a pale-green, sick evening sky: doors standing open, a dry well, bare fields, three wolves on the empty road. {NOBLOOD}. Wide view.", 'I')
S('B09a', "At the foot of {ALTAR}, which stands high above them in golden light, kneel and sit close together many {PEOPLEW}, in plain grey tunics, pale, softly shining and still, their faces lifted. {NOBLOOD}. {NOHALO}. {DARKV}. Wide view.",
  "They kneel still and look up; each stays where he is painted." + SHUT + LT + FR)
S('B10a', "Close view of three of those who were slain for the word of God: an old man with a white beard, a dark-skinned young woman and a grey-haired woman, in plain grey tunics, crying out upward with longing and tears. {THREE}. {NOBLOOD}. {DARKV}. {NOHALO}.",
  "The young woman calls out softly with lips that barely part; the two others look up with wet eyes." + N('three people') + EYES + FR)
S('B11a', "{ANGELH}, lays a long, pure white robe round the shoulders of an old woman in a plain grey tunic, who closes her eyes, comforted; behind them others already rest in white robes, leaning on one another. {DARKV}. Medium view.",
  "He draws the white robe round her shoulders and lets his hands rest there; the others rest with closed eyes." + SHUT + FR)
P('B12a', "A whole landscape shakes: a hill splits open in one long, black crack, a walled town of plain stone houses sways and its towers fall in clouds of dust; the light is dim and brown as in an eclipse. {NOPEOPLE}. Very wide view.")
P('B12b', "{EMPTY}. A dreadful sky over a black ridge of mountains: on the left the sun is a dull, black disc like coarse goat-hair cloth with only a thin, dim rim; on the right hangs the full moon, dark red like blood. Very wide view.")
S('B13a', "In the foreground a big, old fig tree bends far over in a violent wind and its small, green, unripe figs fly from the twigs; behind it hundreds of small, burning, white lights fall from a black sky onto a dark land. {NOPEOPLE}. Wide view.",
  "The branches heave in the wind, a few figs drop; the small lights fall slowly far behind." )
P('B14a', "{EMPTY}. The whole night sky rolls up from both sides like a huge, dark-blue parchment scroll covered with stars, and behind it lies a pale, white, formless brightness; below, mountains slide and islands sink in a black sea. {FORMLESS}. Very wide view.")
S('B15a', "Up a rocky mountainside under a dark-red sky flee people of every rank, close together, and press into black caves: a king in a purple mantle and a gold circlet, a commander in a bronze breastplate, rich women in fine dresses, slaves in torn tunics, a poor man with a child. {NOWRITE}. {NOBLOOD}. Wide view.",
  "The people press slowly toward the caves; no one falls." + SHUT + SKY + FR)
S('B16a', "In a narrow, dark cave between boulders a king of about fifty in a dusty purple mantle, his circlet slipped, crouches beside an old slave in a torn tunic; both hide their faces behind their arms from a white light that falls in from outside. {TWO}. Medium-close view.",
  "The two press themselves against the rock and hide their faces; the light stays as it is painted." + N('two men') + FR)
P('B17a', "{FORMLESS}. One immense, white, formless brightness stands over a whole, dark, broken mountain land; at the bottom, tiny as ants, a few people lie on their faces. Very wide, silent view.")

# ===== C: chapter 7, the sealed and the great multitude
P('C01a', "{LANDH}, lying in still, clear light; at its four far corners stand exactly four {ANGELS}, as tall as mountains, their arms stretched out, holding back four dark, whirling banks of storm cloud. {NOWRITE}. Very wide view.")
P('C01b', "{EMPTY}. Perfect stillness: one big, old oak on a green shore, not one leaf moving, mirrored in a sea as smooth as glass. Wide view.")
S('C02a', "Over a dark-blue sea at sunrise {ANGELH}, rises out of the golden brightness of the east; in his lifted right hand he holds one plain, golden signet seal, and he calls out over the land. {ONE}. {NOWRITE}. Wide view.",
  "He stands in the brightness with lifted hand and calls out." + N('one person') + LIPS + " The brightness stays exactly as it is painted." + FR)
S('C03a', "Close view: the hand of an angel in a shining white sleeve touches the forehead of an old, bearded Israelite with closed eyes gently with a plain, golden signet seal. Only one face is seen. No mark, {NOWRITE}. Warm light, dark background.",
  "The hand rests gently at the forehead and stays there; the old man breathes quietly with closed eyes." + SHUT + FR)
P('C04a', "A huge, ordered assembly of {TRIBES}, in exactly twelve great square companies side by side on a wide plain, thousands upon thousands, in clear morning light. No tents, no banners, {NOWRITE}. Very wide view from above.")
S('C05a', "Three {TRIBES}, stand close before us, a strong man of about forty, his wife and a boy, their eyes closed in prayer; behind them countless others, out of focus. Medium-close view.",
  "The three stand still with closed eyes and breathe quietly." + SHUT + SKY + FR, 'I')
P('C06a', "Rows of kneeling {TRIBES}, seen from the side, one behind the other to the horizon, in morning light. {NOWRITE}. Wide view.", 'I')
S('C07a', "Close view of the faces of four {TRIBES}, an old man, a young man with a short beard, a grandmother and a girl, side by side, looking up trustfully, warm light on their foreheads. {FOUR}. {NOHALO}.",
  "They look up and breathe quietly." + N('four people') + SHUT + EYES + FR, 'I')
P('C08a', "Seen from behind: thousands of {TRIBES}, stand shoulder to shoulder and look toward a bright, golden, formless horizon. {FORMLESS}. {NOWRITE}. Very wide view.", 'I')
P('C09a', "An immense multitude of {PEOPLEW}, {ROBESW}, with green palm branches in their hands, too many to count, fills a wide, bright plain from edge to edge and to the horizon, before a great, white-golden, formless radiance in the middle. {FORMLESS}. Very wide view from above.")
S('C09b', "Close together stand {PEOPLEW}, about ten of them, {ROBESW}, each holding a green palm branch, full of joy, their faces turned to a light on the right. {NOWRITE}. {NOHALO}. Medium view.",
  "They hold the palm branches still and look to the right with quiet joy." + SHUT + EYES + LT + FR)
S('C10a', "Four people {ROBESW}, cry out for joy with lifted faces and lifted green palm branches: a dark-skinned old man, a young red-haired woman, a black-haired East Asian man and an olive-skinned girl of twelve. {FOUR}. Behind them the endless white multitude, out of focus. {NOHALO}. Medium-close view.",
  "They lift the palm branches a little higher and call out softly, their lips barely parting." + N('four people in front') + EYES + FR)
S('C11a', "On a clear crystal floor countless {ANGELS}, have fallen on their faces in wide rings round a great, white-golden, formless radiance. {FORMLESS}. Very wide view from slightly above.",
  "The angels stay bowed on the floor, quite still." + LT + FR)
S('C12a', "Close view of {ANGELH}, kneeling with lifted face and open hands, praising God with all his heart; golden light falls on him. {ONE}. Dark golden, plain background.",
  "He speaks in praise, his hands open and still." + N('one person') + LIPS + EYES + LT + FR)
S('C13a', "One of the {ELDERSR}, turns on the right to {JOHN_OLD}, on the left, and points with an open hand to an endless multitude in white robes far behind them. Exactly two men in the foreground. Medium-wide view.",
  "The elder asks quietly, his hand stretched out and still; the old man looks where he points." + LIPS + FR)
S('C14a', "Close view of {JOHN_OLD}, on the left, looking up with a questioning, humble face at one of the {ELDERSR}, on the right, who answers him with quiet joy. {TWO}. {DARKV}.",
  "The elder speaks quietly; the old man listens." + N('two men') + LIPS + EYES + FR)
P('C14b', "Close view: two dark-skinned hands lift one long, pure, radiantly white robe out of a plain stone basin of clear water into bright light; drops fall like glass. {HANDS}: exactly two hands. {NOWRITE}. No blood is seen.")
P('C15a', "Over an endless multitude in white robes, small and far below, a wide tent of soft, golden light spreads across the whole sky like a great cloth and shelters them. {FORMLESS}. {NOWRITE}. Very wide view.")
S('C16a', "In the cool shade of a big, leafy tree sit a thin, dark-skinned mother and her two small children {ROBESW}, and eat bread and fruit, safe and content; far behind a bright, sunny land. {THREE}. {NOHALO}. Medium view.",
  "The mother gives a piece of bread to the smaller child, who takes it and keeps it." + N('three people') + SHUT + SKY + FR, 'I')
S('C17a', "{LAMB}, walks ahead along a clear, bright stream through a green valley, and behind it follows a long line of people in white robes. Exactly one lamb. {NOHALO}. Wide view.",
  "The Lamb walks slowly on along the stream, and the people follow at the same distance." + LMB + SKY)
S('C17b', "Close view of the lifted, wrinkled face of an old woman in a white robe: one last tear shines on her cheek, and soft, warm, golden light falls on her; peace and a beginning joy come into her eyes. {ONE}. {NOHALO}. Plain golden background.",
  "She breathes out deeply and her eyes grow quiet; the tear stays where it is painted." + N('one woman') + SHUT + EYES + LT + FR)

# ===== D: chapter 8, the seventh seal and four trumpets
P('D01a', "One thick parchment scroll lies open a hand's breadth on a clear crystal floor, exactly seven round, dark-red seals broken beside it; a soft, golden, formless light over it. {NOPEOPLE}. {NOWRITE}: no writing can be made out. Close view.")
S('D01b', "Silence in heaven: long rows of {ELDERSR}, sit motionless on their white thrones with lowered eyes and closed lips, some with a hand before the mouth; golden light. {NOSMILE}. Wide view.",
  "Nobody moves; only breathing can be seen." + SHUT + LT + FR)
S('D02a', "Exactly seven {ANGELS}, stand side by side in one row before a great, golden, formless light, each with one long, straight, plain silver trumpet upright in his hand, seven angels and seven trumpets. {FORMLESS}. Wide view from in front.",
  "The seven stand still and hold their trumpets upright." + N('seven angels') + SHUT + LT + FR)
S('D03a', "{ANGELH}, stands at {ALTAR}, on the left and holds over it a plain golden censer on three chains, from which incense smoke rises; on the right a great, golden, formless light. {ONE}. {FORMLESS}. Medium view.",
  "He holds the censer still over the altar; the thin smoke rises straight up." + N('one person') + SHUT + LT + FR)
P('D04a', "Fine, pale smoke of incense rises in one calm, straight, golden-lit column from the open hand of an angel, of whom only the hand and the white sleeve are seen, up into boundless brightness. {FORMLESS}. {HANDS}. Close view.")
S('D05a', "{ANGELH}, stands high above a dark, cloud-covered earth and has swung a golden censer full of glowing coals far back to hurl it down; sparks fly. {ONE}. {DARKV}. Wide view from below.",
  "He holds the censer swung back at arm's length; the coals glow and a few sparks fall." + N('one person') + SHUT + FR)
P('D05b', "{EMPTY}. Over a dark land at night glowing coals fall from the clouds, several white bolts of lightning strike at once, and the ground bursts in long cracks. Very wide view.")
S('D06a', "Three {ANGELS}, side by side, seen from the side, lift their long, straight, plain silver trumpets to their lips, ready. {THREE}. {DARKV}, golden light from the left. Medium view.",
  "The three hold the trumpets at their lips and wait." + N('three angels and three trumpets') + LT + FR)
S('D07a', "{ANGELH}, seen from the side, blows {TRUMPET}, which points down to the right over a far, dark earth. {ONE}. Storm clouds behind. Medium view.",
  "He blows the trumpet, his cheeks tight; the trumpet stays exactly as long and straight as it is painted." + N('one person') + SKY + FR)
S('D07b', "{EMPTY}. Hail and red fire rain from a black sky onto a wide land: on the left a third of the woods and all the grass stand in flames, on the right the hills are still dark and whole. No houses. Very wide view.",
  "The far flames flicker where they are painted, and hail and small fires fall slowly." )
S('D08a', "{EMPTY}. A thing like a huge mountain, burning with fire all over, plunges out of the sky into a dark, wide sea; the water round it leaps up and turns dark red like blood. Very wide view.",
  "The burning mountain stands in the leaping water; flames flicker on it and smoke rises. It does not grow." + SKY)
P('D09a', "{EMPTY}. A dark-red sea under smoke: broken wooden ships of the ancient world lie on their sides among drifting planks and torn sails, and a few dead silver fish float on the water; far behind other ships still sail in a strip of light. Wide view.")
P('D10a', "{EMPTY}. A great star falls burning like a torch, with a long tail of fire, from a night sky toward a wide land of rivers and springs that shine like silver threads. Only one falling star. Very wide view.")
S('D11a', "At a stone spring with murky, brownish-green water: a woman pulls her child back from it, an old man has let his clay cup fall and holds his hand before his mouth, a third man sits weak against the stones. {FOUR}. {NOBLOOD}. Pale light. Medium view.",
  "The woman holds the child firmly; the old man shakes his head; the third sits still." + N('four people') + FR)
P('D12a', "{EMPTY}. The sky over a dark land at midday: one third of the sun's disc is black as if cut out, the light is dim and brown, and in the darker third of the sky the stars and the pale moon have gone out. Very wide view.")
S('D13a', "One big, dark-brown eagle flies with wide-spread wings high in the middle of a stormy, yellow-grey sky over a wide, smoking land, its beak open in a cry. Exactly one bird. {NOPEOPLE}. Wide view.",
  "The eagle glides with wings outspread in the same place and cries out once." + N('one bird') + SKY)

# ===== E: chapter 9, two woes
S('E01a', "{ANGELH}, seen from in front, blows {TRUMPET}, pointing toward us and down to the left, under a dark, reddish sky. {ONE}. Medium view.",
  "He blows the trumpet and stands quite still; the trumpet stays exactly as long and straight as it is painted." + N('one person') + SKY + FR)
P('E01b', "On a bare, black, stony plain, at the edge of one huge, round, bottomless shaft, stands a tall figure of cold, white starlight, only an outline without a face, and holds one big, old, plain iron key. {NOWRITE}. Night. Wide view.")
S('E02a', "{EMPTY}. Out of one huge, round shaft in a black plain rises an immense column of thick, black-brown smoke as from a great furnace and spreads over the whole sky; the sun is only a dull, dim spot behind it. Very wide view.",
  "The smoke rolls slowly upward where it is painted.")
S('E03a', "{EMPTY}. Out of a huge bank of black-brown smoke come countless big, dark locusts, a swarm like a cloud, down over a bare plain. No animal is near us. Very wide view.",
  "The swarm drifts slowly nearer out of the smoke." )
P('E04a', "{EMPTY}. A green meadow with fresh grass, flowers and one olive tree lies quite untouched, while high over it a dark swarm of big locusts passes by. Wide view.")
S('E05a', "In a narrow, plain street under {ASHSKY}, {EARTHLY}, about eight of them, crouch and lean at the house walls in pain, holding their heads and arms; one woman holds an old man in her arms. {NOBLOOD}. No insects. Medium-wide view.",
  "They crouch and rock very slightly in pain; the woman holds the old man." + SHUT + FR)
S('E06a', "Night: a tired man of about fifty sits on the edge of his bed in a dark, plain room and stares sleepless before him, his face in his hands' shadow, an untouched bowl of food on the floor. {ONE}. Nothing else is in the room. Dim, brown light from a small window opening. Medium view.",
  "He sits quite still and breathes heavily." + N('one man') + SHUT + EYES + FR, 'I')
P('E07a', "{LOCUST}, seen from the side, standing on black, stony ground before brown smoke. Exactly one creature. {NOBLOOD}. {NOPEOPLE}. Medium view.")
P('E08a', "Close view of the head of one of these creatures: a stern, human, bearded face with cold eyes, long, dark, loose hair like a woman's, a circlet like gold, and between slightly open lips strong, pointed teeth like a lion's. Dark smoke behind. {NOBLOOD}.")
S('E09a', "A dense row of great winged locusts with breastplates of dark iron scales and large, transparent, trembling wings rushes low over a dark plain through brown smoke like war-horses in an attack. {NOPEOPLE}. Wide view from the side.",
  "The wings tremble quickly; the creatures rush on in place." )
P('E10a', "Close view: the long, jointed, dark, curled tail of a great locust with one sharp scorpion's sting at its end, against dull, brown smoke. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}.")
P('E11a', "At the edge of a huge, dark shaft in the plain, in thick, black smoke, stands one very tall, dark figure, wrapped from head to foot in a black, hooded cloak, with a dull iron circlet round the hood; no face is seen, only darkness. Countless locusts lie bowed on the ground before it. Wide, sombre view.")
P('E12a', "{EMPTY}. The smoke drifts away over a grey, exhausted land in cold, first light, while at the horizon two new, black walls of storm already stand. Exactly two. Very wide view.", 'I')
S('E13a', "{ANGELH}, stands with {TRUMPET}, lowered in his hand before {ALTAR}, on the right, and listens to a voice that comes from the golden light over the altar. {ONE}. {FORMLESS}. Medium-wide view.",
  "He stands still and listens, his head a little lifted." + N('one person') + SHUT + LT + FR)
P('E14a', "On the bank of a very broad, dark river in a wide plain at night stand exactly four tall, dark-robed, stern angels without wings, bound together with one heavy, plain iron chain, their heads lowered. Exactly four figures. {NOWRITE}. Wide view.")
S('E15a', "On the bank of the broad, dark river exactly four tall, dark-robed, stern angels without wings have lifted their heads; the heavy iron chain lies broken on the ground at their feet. {FOUR}. Red light at the horizon. Medium-wide view.",
  "The four slowly straighten themselves and stand still; the chain lies on the ground." + N('four figures') + SHUT + SKY + FR)
P('E16a', "An army of riders on horses without number covers an endless plain from edge to edge and to the horizon, rank behind rank, tiny, under {ASHSKY}. No banners, {NOWRITE}. Very wide view from a great height.")
S('E17a', "Three riders side by side come toward us, each one {RIDERB}, each on {LHORSE}. Exactly three riders on three horses. Smoke and red light behind. {NOBLOOD}. Medium-wide view.",
  "The three ride slowly on toward us in step, almost in place." + N('three riders on three horses') + FR)
P('E17b', "Close view from the side of the head of {LHORSE}: out of its open mouth come red fire, dark smoke and yellow sulphur vapour. Exactly one animal. {NOPEOPLE}. {NOBLOOD}. Dark background.")
P('E18a', "{EMPTY}. A great city of plain stone houses lies silent and empty under thick layers of black, red and yellow smoke; in the foreground a few cloaks and sandals left lying on a deserted road. {NOBLOOD}. Wide view.", 'I')
P('E19a', "Close view: the tails of two dark horses are like two thick, scaly snakes with raised, hissing heads, against red smoke. Only the hindquarters of the horses are seen. {NOPEOPLE}. {NOBLOOD}.")
S('E20a', "In a dark hall under a smoky sky about ten {EARTHLY}, who have survived, kneel again before a row of five stiff, plain statues of gold, silver, bronze, stone and wood and lift their hands to them. The statues are simple standing figures, fully clothed. {NOWRITE}. Wide view.",
  "The people bow slowly before the statues; the statues do not move at all." + SHUT + FR)
P('E20b', "Close view of the face of an old, stiff, golden idol with blank, unseeing eyes, a closed metal mouth and dull ears; dust and a spider's web on its cheek. {NOPEOPLE}. {NOWRITE}.")
S('E21a', "Close view of a hard-faced, richly dressed man of about forty-five, who hides a stolen leather purse under his cloak and turns his back to a ruined, smoking city far behind. {ONE}. {NOWRITE}. {NOBLOOD}.",
  "He presses the purse to himself and looks away with a cold face." + N('one man') + SHUT + EYES + FR, 'I')

NOTES = [
 "Text: Revelation 5:1 to 9:21, complete, one beat per verse, cut from the BSB by program (pipeline/author.py). John himself speaks (JN, the voice of s10e01a), because he writes 'I saw'.",
 "Speakers: MA the mighty angel (5:2); EL one of the elders (5:5, 7:13-17); SG the new song (5:9-10); AS the angels (5:12, 7:12); CR every creature (5:13); LC the living creatures (5:14, 6:1-7); VC the voice from among them (6:6); MY the souls under the altar (6:10); KG the kings and all who hide (6:16-17); SA the angel with the seal (7:3); MU the multitude (7:10); EA the eagle (8:13); GA the voice from the altar (9:14).",
 "Still ids: A = chapter 5, B = 6, C = 7, D = 8, E = 9, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred. Pictures of things, skies and creatures that would break in motion have no clip.",
 "RULE, as in s10e01a: John's visions are painted as he describes them and no interpretive school is chosen. No rider, star, locust, army or seal is given a name or a place in history that the text does not give.",
 "New sheet: REF-LAMB (key LAMB) for all the rest of Revelation: a living lamb with a healed scar ('appeared to have been slain'), seven horns and seven eyes (5:6). It is painted literally, with dignity.",
 "God on the throne is never a figure: the scroll 'in the right hand of the One seated on the throne' (5:1, 5:7) floats in the formless light, no hand is shown. 5:1 'writing on both sides' is spoken; the scroll is rolled and sealed, so no writing is seen.",
 "6:2 the rider on the white horse is not identified. 6:8 Death is a faceless rider in a shroud and Hades a formless shadow. 6:4, 6:8, 8:9-11, 9:15-18: the dead are spoken of, never shown. 9:5-6 'men will seek death' is only spoken: the picture is one sleepless man.",
 "7:4-8 the tribes and the number 144,000 are spoken as written, and whether the number is counted or symbolic, and who the sealed are, is left open. They are painted as Israelites because the text says 'from all the tribes of Israel'. 7:14 'great tribulation' is spoken without a comment.",
 "7:14 the washing is one white robe lifted from clear water; the blood of the Lamb is spoken. 9:21 sexual immorality is spoken and not pictured.",
 "9:7-10 the locusts and 9:17-19 the horses have the features the text lists, all introduced there with 'like': the pictures show the likeness, not an explanation.",
]
STY = L('s08e01a')['style']; o = 'Judea and Galilee in the first century, two thousand years ago: where people are described they are Jewish people of that land, fully dressed in simple tunics and mantles of wool or linen'; assert o in STY
STY = STY.replace(o, 'A vision seen in the first century, two thousand years ago: where people are described they are people of the ancient world, fully dressed in simple tunics, robes and mantles of wool or linen')
finish(ID, "The Seven Seals", "Revelation 5-9", C, B, VO, NOTES, ["Every spoken word is Scripture: Revelation 5 to 9, complete.", "The imagery is artistic interpretation."], STY)
J = json.load(open(f'episodes/{ID}/episode.json')); ch = dict(zip('ABCDE', range(5, 10))); have = {(ch[s['id'][0]], int(s['id'][1:3])) for s in J['stills'] if s['tag'] != 'REF'}
print('no picture of its own:', [b['id'] for b in J['beats'] if (b['ref']['ch'], b['ref']['v'][0]) not in have])
