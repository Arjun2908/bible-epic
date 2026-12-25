#!/usr/bin/env python3
"""Builds episodes/s10e01c/episode.json (Revelation 10-14). Run from the repo root. JOHN_OLD, JESUS_R, the throne, the elders and the living creatures come from s10e01a, the Lamb and the angels from s10e01b, word for word."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's10e01c'; r = L('s10e01a'); q = L('s10e01b')
C = {'JOHN_OLD': r['characters']['JOHN_OLD'], 'JESUS_R': r['characters']['JESUS_R'], 'LAMB': q['characters']['LAMB'], 'ARK': L('s05e01c')['characters']['ARK']}
def CH(k, name, ref, desc, voice=''): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('MIGHTY', 'the mighty angel', 'REF-MIGHTY-ANGEL', "the mighty angel of Revelation 10, one giant, strong man without age, clean-shaven, with short, light-brown hair, his face bright like the sun, yet eyes, nose and mouth can clearly be seen, wrapped from his shoulders to his knees in thick folds of white and grey cloud like a robe, both his legs from the knees down like two tall pillars of clear, golden fire, and one small, complete rainbow bow standing close above his head; he has no wings", 'am_fenrir -1')
CH('WIT1', 'the first witness', 'REF-WITNESS-1', "the first witness, a Jewish prophet of about sixty, tall, lean and weather-beaten, with olive-brown skin, a long, furrowed face, cropped iron-grey hair and a square iron-grey beard, wearing an ankle-length tunic of rough, black goat-hair sackcloth with a rope belt, and bare feet")
CH('WIT2', 'the second witness', 'REF-WITNESS-2', "the second witness, a Jewish prophet of about forty-five, short, broad and strong, with dark brown skin, a round face with calm black eyes, a bald head and a full, short black beard, wearing a knee-length tunic of rough, brown goat-hair sackcloth with a rope belt, and bare feet")
CH('SIGNW', 'the woman clothed in the sun', 'REF-WOMAN-SUN', "the woman of the great sign, a strong, dignified woman of about thirty with olive-brown skin, a broad, grave face, dark eyes and long, loose, dark-brown hair, clothed from her neck to her feet in one wide, long-sleeved robe that shines like golden sunlight, and on her head one narrow crown set with exactly twelve small, clear, white stars")
CH('DRAGON', 'the great red dragon', 'REF-DRAGON', "the great red dragon, one huge, fiery-red, scaled, serpent-like monster with one heavy body, four clawed legs and one very long tail, without wings, and with exactly seven long necks spread like a fan, seven heads in all, on each head one thin, plain golden crown; each of the three middle heads has two dark horns, and each of the other four heads has only one single dark horn standing in the middle of the forehead, ten horns in all")
CH('SEAB', 'the beast from the sea', 'REF-BEAST-SEA', "the beast out of the sea, one huge animal with the lean, tawny, black-spotted body of a leopard, the broad, heavy, dark-brown, clawed feet of a bear, and exactly seven heads side by side on seven short necks, every head with the wide mouth of a lion; the second, third and fourth head from the left have two long, dark, curved horns, each of the other four heads has only one single long, dark horn standing in the middle of the forehead, ten horns in all; round the middle of every horn sits one small golden crown like a ring, ten small crowns on ten horns, and no crown on the heads themselves")
CH('EARTHB', 'the beast from the earth', 'REF-BEAST-EARTH', "the second beast, one big, heavy, dark-grey, shaggy animal on four legs with one head, a broad, cold face, narrow yellow eyes and exactly two short, smooth, curved horns like those of a young ram")
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE', 'DARKV', 'THRONE', 'BOW', 'ELDERSR', 'SOLEMN', 'ROCKBG', 'NOTANIMAL', 'NOBLOOD', 'ANGELH', 'ANGELS', 'TRUMPET', 'ALTAR', 'PEOPLEW', 'ROBESW', 'EARTHLY', 'LANDH', 'ASHSKY']}
B.update({
 "OPENS": "one small, open scroll of pale parchment; no writing can be made out on it",
 "SHORE": "a wide, bare, grey shore where a dark sea and a dark land meet, under a great, cloudy sky",
 "TEMPLEP": "a high, square, flat-roofed building of cream-coloured stone blocks with one tall, dark doorway and a dull gold edge along its flat top; not a Greek temple: no row of columns, no gable, no domes",
 "CITYS": "a great city of plain, flat-roofed, pale stone houses behind a high wall; no domes, no spires, no columns, no modern things",
 "STREETG": "a broad, paved street between plain, high, flat-roofed stone houses under a grey sky; no arches, no signs, no columns",
 "SACKW": "in rough goat-hair sackcloth",
 "DESERTP": "a wide, lonely desert valley between red and brown rocks, with one clear spring and a few green palms",
 "NOTCUTE": "Grave and dreadful as in an old master painting, not cute, not a cartoon",
 "STATUE": "one huge, stiff, lifeless statue of dull bronze on a high, square block of stone, in the shape of a seven-headed animal",
 "ZION": "a broad, bare, rocky mountain top in clear, golden morning light; no buildings",
 "SAINTS": "faithful people of the ancient world, men and women, old and young, light and dark-skinned, in plain, patched tunics of brown, grey and dull blue",
 "SICKLE": "one large, sharp, curved sickle of bright iron with a short wooden handle",
})
VO = {"JN": "bm_lewis -2", "MA": "am_fenrir -1", "VC": "am_echo -2", "MU": "af_heart", "EL": "bm_daniel -1", "WD": "am_puck -2", "A1": "am_eric", "A2": "am_michael", "A3": "am_fenrir 1", "SP": "bm_george -2", "A4": "am_liam", "A5": "bm_fable 1"}
R5 = 'REV'
SP = {(R5, 10, 4): 'VC', (R5, 10, 6): 'MA', (R5, 10, 7): 'MA', (R5, 10, 8): 'VC', (R5, 10, 9): ['JN', 'MA', 'MA'], (R5, 10, 11): 'MA',
      (R5, 11, 1): 'VC', (R5, 11, 2): 'VC', (R5, 11, 3): 'VC', (R5, 11, 12): 'VC', (R5, 11, 15): 'MU', (R5, 11, 17): 'EL', (R5, 11, 18): 'EL',
      (R5, 12, 10): 'VC', (R5, 12, 11): 'VC', (R5, 12, 12): 'VC', (R5, 13, 4): 'WD', (R5, 13, 10): 'JN',
      (R5, 14, 7): 'A1', (R5, 14, 8): 'A2', (R5, 14, 9): 'A3', (R5, 14, 10): 'A3', (R5, 14, 11): 'A3', (R5, 14, 13): ['VC', 'SP', 'SP'], (R5, 14, 15): 'A4', (R5, 14, 18): 'A5'}
beats([(R5, 10, 1, 11), (R5, 11, 1, 19), (R5, 12, 1, 17), (R5, 13, 1, 18), (R5, 14, 1, 20)], SP)
for b in author._beats:
    for s in b['segs']: s['sp'] = 'JN' if s['sp'] == 'N' else s['sp']      # John himself tells what he saw
    if b['id'] == 'brev12_15':      # misprint in the BSB snapshot ('from his mouth of the serpent'): the first words are left out, never corrected
        t = b['segs'][0]['text']; cut = 'Then from his mouth of '; assert t.startswith(cut); b['segs'][0]['text'] = t[len(cut):]
_reuse = []
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) that is already banked in another unit
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for x in _reuse if (x['ch'], x['v']) == (ch, v)); _reuse.append({"id": f"R{ch}{v:02d}{'abcdef'[n]}", "ch": ch, "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)      # a picture without a clip
FR = FROZEN + " No one new enters from any side."
SHUT = " Lips stay closed."
LT = " The light stays exactly as it is painted: no figure, no ray and no new light appears in it."
LMB = " The Lamb keeps exactly the same face, horns and eyes; its mouth stays closed."
def N(n): return f" Exactly {n} from beginning to end."
BST = " It keeps exactly the heads, horns and crowns it is painted with; no head appears, disappears or turns away."

BG = "One creature only, shown once, the whole body from head to tail, seen from in front and a little from the side. The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no people, no writing"
REF('REF-MIGHTY-ANGEL', "Character reference sheet of {MIGHTY}: full-body front view and a head-and-shoulders portrait side by side, plain dark-grey background. One person only, shown twice, alike both times. His hands are empty, his lips are closed. No landscape, no sea, no other people anywhere. {NOWRITE}.")
REF('REF-WITNESS-1', "Character reference sheet of {WIT1}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. His hands are empty, his lips are closed. {SHEETBG}.")
REF('REF-WITNESS-2', "Character reference sheet of {WIT2}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. His hands are empty, his lips are closed. {SHEETBG}.")
REF('REF-WOMAN-SUN', "Character reference sheet of {SIGNW}: full-body front view and a head-and-shoulders portrait side by side, plain dark-grey background. One person only, shown twice, in the same robe and crown both times. Her hands are empty, her lips are closed. No halo, no rays, no veil, no blue, no landscape, no other people anywhere. {NOWRITE}.")
REF('REF-DRAGON', "Reference picture of a creature, {DRAGON}. Exactly seven heads on seven necks: count them, three on the left, one in the middle, three on the right. {NOTCUTE}. {NOBLOOD}. " + BG + ".")
REF('REF-BEAST-SEA', "Reference picture of a creature, {SEAB}. Exactly seven heads: count them, three on the left, one in the middle, three on the right. {NOTCUTE}. {NOBLOOD}. " + BG + ".")
REF('REF-BEAST-EARTH', "Reference picture of a creature, {EARTHB}. {NOTCUTE}. {NOBLOOD}. " + BG + ".")

# ===== A: chapter 10, the angel and the small scroll
S('A01a', "{MIGHTY}, comes down out of an opened, golden-edged sky over a dark sea and a dark land, vast and calm, his arms at his sides. {ONE}. {NOWRITE}. Very wide view from far below.",
  "He sinks very slowly, upright and calm; the cloud round him drifts a little." + N('one giant figure') + SHUT + SKY + FR)
S('A01b', "Close view, from the chest up, of {MIGHTY}, looking down over the earth with great seriousness. {ONE}. Dark storm clouds behind him.",
  "He looks down and does not move; his face stays exactly as bright as it is painted." + N('one person') + SHUT + EYES + FR)
S('A02a', "Over {SHORE}: {MIGHTY}, stands with one leg of fire in the sea on the left side of the picture and the other leg of fire on the land on the right side, and holds {OPENS}, in his hand. {ONE}. Very wide view.",
  "He stands quite still; the water round the one leg shines and moves a little." + N('one giant figure') + SHUT + SKY + FR)
S('A03a', "Close view, from the chest up, of {MIGHTY}, crying out with a mighty voice, his head lifted. {ONE}. Black storm clouds behind him.",
  "He cries out once with half-open mouth, his head still, then closes his lips." + N('one person') + EYES + FR)
P('A03b', "{EMPTY}. Seven huge, black towers of thundercloud stand side by side round a wide, dark horizon, a dull, golden glow inside each of them. No bolts, no rays, no figure. {NOWRITE}. Very wide view.")
S('A04a', "{JOHN_OLD}, sits on a rock with a blank sheet of papyrus on his knees and has just stopped with the reed pen in the air over the empty sheet, looking up, startled. {ONE}. {ROCKBG}. {NOWRITE}. {NOHALO}. Medium view.",
  "He holds the pen still above the empty sheet and slowly lowers his hand without writing." + N('one man') + SHUT + EYES + FR)
P('A04b', "Close view: an old, wrinkled hand lays the reed pen down beside a completely blank sheet of papyrus on a flat grey rock. {HANDS}: exactly one hand. {NOWRITE}. {NOPEOPLE}.", 'I')
S('A05a', "Over {SHORE}: {MIGHTY}, seen from the side, lifts one arm straight up to heaven, the palm open, and holds {OPENS}, low in his other hand. {ONE}. Wide view from below.",
  "He holds his arm lifted, solemn and still." + N('one giant figure') + SHUT + SKY + FR)
R(10, 6, 's01e01a', 'I7'); R(10, 6, 's01e01a', 'D5')
P('A07a', "{EMPTY}. The last darkness of night lies over a wide, silent land, and along the whole horizon one narrow line of golden light is about to break. {FORMLESS}. No sun disc. Very wide view.", 'I')
S('A08a', "{JOHN_OLD}, seen from behind, small, leaning on nothing, stands on the shore and looks up at a gigantic, flame-bright leg like a pillar of golden fire that stands on the land beside him and reaches up out of the picture. {ONE}. Wide view.",
  "The old man stands and looks up; the pillar of fire glows quietly." + N('one man') + FR)
S('A09a', "The huge, open hand of an angel, coming down out of white and grey cloud on the right, holds out {OPENS}, small in the hollow of the palm, to {JOHN_OLD}, who stands on the left and stretches out both hands for it. {ONE} besides the giant hand. {SHORE} behind. Medium-wide view.",
  "The giant hand stays open and still; the old man reaches a little further toward the scroll." + N('one man and one giant hand') + SHUT + FR)
S('A10a', "Close view of {JOHN_OLD}, holding a small piece of rolled parchment to his closed lips with both hands, his eyes shut, a surprised delight on his face as at the taste of honey. {ONE}. {ROCKBG}. {NOWRITE}.",
  "He holds the parchment at his lips and breathes in deeply, his eyes shut." + N('one man') + SHUT + FR)
S('A10b', "{JOHN_OLD}, bends forward on a rock and presses both arms to his stomach, his eyes shut in pain. {ONE}. {ROCKBG}. Medium view.",
  "He sits bent forward and breathes heavily." + N('one man') + SHUT + FR)
S('A11a', "{JOHN_OLD}, stands on a high rock in morning light, upright now, and looks out over a wide sea to many far coasts. {ONE}. {NOHALO}. {NOWRITE}. Wide view from behind and the side.",
  "He stands and looks out; his mantle stirs a very little." + N('one man') + SHUT + SKY + FR)

# ===== B: chapter 11, the two witnesses and the seventh trumpet
S('B01a', "{JOHN_OLD}, holds upright in both hands one long, straight, plain, light-brown measuring reed, taller than himself, and looks at it, waiting. {ONE}. Behind him, out of focus, the corner of a high wall of cream-coloured stone blocks. {NOWRITE}. Medium view.",
  "He holds the reed upright and still and looks up along it." + N('one man') + SHUT + EYES + FR)
P('B01b', "{EMPTY}. In still morning light stands {TEMPLEP}, and before it a big, square altar of rough stones, from which a thin smoke rises; round it a wide, paved court. {NOPEOPLE}. {NOWRITE}. Wide view from a height.")
S('B02a', "A wide, paved outer court before a high wall of cream-coloured stone: a dense throng of strangers from many nations, soldiers, riders and merchants in foreign coats, pushes through it from left to right with hard faces, dust round their feet. {NOBLOOD}. {NOWRITE}. Wide view from above.",
  "The throng presses slowly on in the same direction; dust rises at their feet." + SHUT + SKY)
S('B03a', "In {STREETG}, side by side stand {WIT1}, on the left, and {WIT2}, on the right, and speak to a crowd seen from behind in the foreground. {NOHALO}. {NOWRITE}. Medium-wide view.",
  "Only the taller of the two speaks, one hand lifted a little; the other stands with closed lips. The crowd stays as it is painted." + LIPS + FR)
P('B04a', "{EMPTY}. Two old, green olive trees full of fruit stand to the left and right, and between them two tall, single, plain golden lampstands, each with one clear flame, on a flat rock before a soft, white-golden brightness. Exactly two trees and exactly two lampstands. {FORMLESS}. {NOPEOPLE}. Wide view.")
S('B05a', "Close view of {WIT1}, and {WIT2}, side by side, unafraid, looking straight ahead; between them and us burns a high, clear wall of golden flames along the lower edge of the picture. {TWO}. {NOHALO}. {NOSMILE}.",
  "The two stand quite still; the flames before them flicker." + N('two men') + SHUT + EYES + FR)
P('B05b', "In {STREETG}: a dozen armed men throw their arms before their faces and shrink back from a wall of golden fire that stands across the street before them. Nobody burns. {NOBLOOD}. {NOWRITE}. Wide view.", 'I')
S('B06a', "{WIT1}, stands on a bare hill above cracked, dry fields and has lifted one hand toward a hard, cloudless, pale sky. {ONE}. {NOHALO}. No sun disc. Wide view.",
  "He stands with lifted hand; only the hem of his sackcloth stirs." + N('one man') + SHUT + SKY + FR)
P('B06b', "{EMPTY}. A broad river between dry, brown fields has turned dark red; reeds stand brown at its edge under a heavy sky. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('B07a', "Out of a huge, dark shaft in a black, stony plain, wrapped in brown smoke, climbs an enormous, dark beast, of which only the black outline is seen, with broad, clawed feet; small before it, seen from behind, stand two men {SACKW}. {TWO}. {NOBLOOD}. {NOTCUTE}. Very wide view.")
S('B08a', "On the paving of {STREETG}, far away and small lie two still figures {SACKW}, their faces turned away, as if asleep, all alone in the empty street. {NOBLOOD}. {TWO}. {NOWRITE}. Very wide view from above.",
  "Nothing moves but a little dust that drifts over the stones." + FR)
R(11, 8, 's08e07e', 'L46b')
S('B09a', "In {STREETG}: a dense half circle of {PEOPLEW}, in the clothes of many ancient lands, stands and stares down at something on the ground before them that is hidden behind the backs of the front row. {NOBLOOD}. {NOWRITE}. Medium-wide view.",
  "The people stare down; two at the back stretch their necks. No one leaves his place." + SHUT + FR)
S('B10a', "At evening in a street hung with garlands well-dressed {EARTHLY}, about eight of them, laugh, lift clay cups and hand one another gifts wrapped in cloth. Everyone is fully dressed. {NOWRITE}. Medium view.",
  "One woman hands a wrapped gift to her neighbour, who takes it and keeps it; the others lift their cups a little." + LIPS + FR)
S('B11a', "In {STREETG}: {WIT1}, and {WIT2}, have just risen and stand upright on their feet, alive, their faces calm and full of life in clear light from above; on both sides people press back against the house walls in terror. {NOBLOOD}. {NOHALO}. Wide view.",
  "The two stand upright and breathe in deeply; the people at the walls do not dare to move." + SHUT + LT + FR)
S('B12a', "Seen from below: {WIT1}, and {WIT2}, rise upright side by side into a wide, bright cloud, their faces lifted; far below, small, the roofs of a city and tiny people who look up. {TWO} in the sky. {NOHALO}. {FORMLESS}. Wide view.",
  "The two rise very slowly side by side in the bright cloud." + N('two men in the sky') + SHUT + LT)
P('B13a', "{CITYS}, in a violent earthquake: one part of it on the right breaks down in clouds of dust, walls lean and roofs fall, the larger part still stands. {NOPEOPLE}. Dim, brown light. Very wide view.")
S('B13b', "On a square full of rubble and dust {EARTHLY}, about ten of them, have fallen on their knees and lift trembling, open hands and frightened faces to the sky. {NOBLOOD}. {NOHALO}. Medium-wide view.",
  "They kneel and look up, their hands lifted and trembling a very little." + SHUT + EYES + FR)
P('B14a', "{EMPTY}. Over a broken, silent land under grey light one last, huge, black wall of storm stands at the horizon. Only one. Very wide view.", 'I')
S('B15a', "{ANGELH}, seen from the side, blows {TRUMPET}, which points up into a wide, golden sky. {ONE}. Medium view.",
  "He blows the trumpet and stands still; the trumpet stays exactly as long and straight as it is painted." + N('one person') + SKY + FR)
P('B15b', "Countless {ANGELS}, stand in rings on golden cloud high over the whole, round, green and blue earth and stretch out their arms toward one great, white-golden, formless radiance above. {FORMLESS}. {NOWRITE}. Very wide view.")
S('B16a', "Seen from the side: a long row of {ELDERSR}, has fallen down before their thrones of white stone, their faces on a clear crystal floor; a great golden light on the right. No figure in the light. Wide view.",
  "The elders stay bowed with their faces to the floor, quite still." + LT + FR)
S('B17a', "Close view of two {ELDERSR}, on their knees, giving thanks with lifted faces and open hands. {TWO}. {DARKV}, golden light from the right.",
  "The older one speaks in thanks, the other listens with closed lips; their hands stay open." + N('two men') + LIPS + EYES + LT + FR)
P('B18a', "Many kings and war lords of the ancient world in dark armour and purple mantles stand crowded on a dark height and shake their fists at a bright, formless sky. {NOBLOOD}. {NOWRITE}. {FORMLESS}. Medium-wide view.")
S('B18b', "In clear, golden light stand small and great side by side, looking up in trust: a little girl, an old slave with scarred hands, a prophet with a white beard, a mother and a king without his crown. Exactly five people. {NOHALO}. {NOSMILE}. Medium view.",
  "The five look up and breathe quietly." + N('five people') + SHUT + EYES + LT + FR)
P('B19a', "In an opened, golden sky a high, bright, simple doorway of white light stands wide open, and in it, small and clear, stands {ARK}. Jagged white lightning on both sides in dark clouds. {NOPEOPLE}. {NOWRITE}. Wide view.")
P('B19b', "{EMPTY}. Great hailstones and white lightning come down from a black sky on a dark, bare land that splits in long cracks. {NOWRITE}. Very wide view.")

# ===== C: chapter 12, the woman and the dragon
S('C01a', "In a deep, dark-blue night sky stands {SIGNW}, great and calm, and under her feet lies the pale, curved moon. {ONE}. No halo, no rays, no veil, no angels. Very wide view.",
  "She stands quite still; her robe keeps shining exactly as it is painted. Exactly twelve stars on her crown." + N('one woman') + SHUT + EYES + FR)
S('C02a', "{SIGNW}, seen from the chest up, great with child under her wide robe, cries out in pain, her eyes shut, both hands holding fast to the folds of her robe. {ONE}. Dark-blue night sky. No halo.",
  "She holds the folds fast and breathes heavily, crying out softly." + N('one woman') + " Her lips barely part." + FR)
P('C03a', "{DRAGON}, stands on black clouds in a dark-red sky and lifts all its heads. Exactly seven heads. {NOTCUTE}. {NOBLOOD}. {NOPEOPLE}. Very wide view.")
P('C04a', "{EMPTY}. One immensely long, fiery-red, scaled tail sweeps in a great curve across a night sky and tears a whole swarm of small, white, burning stars with it, which rain down toward a dark earth. Only the tail is seen. Very wide view.")
P('C04b', "On the left {DRAGON}, crouches low with all its heads stretched forward, waiting; on the right, small and upright, stands {SIGNW}, before the great curve of the pale moon. {NOTCUTE}. {NOBLOOD}. Exactly one dragon and one woman. Dark-blue sky. Very wide view.")
S('C05a', "Close view: {SIGNW}, holds in her arms a newborn boy, wrapped in plain white linen, and looks down at him with love and grief. Exactly two people: one woman, one baby. Dark-blue night sky. No halo, no rays.",
  "She looks down at the child and holds him fast; the child sleeps." + N('one woman and one baby') + SHUT + FR)
P('C05b', "High in a dark sky a newborn child, wrapped in plain white linen, small, safe and asleep, is lifted up into one vast, white-golden, formless radiance that receives him. {ONE}: the child. {FORMLESS}. No hands, no angels, no wings. Very wide view.")
S('C06a', "{SIGNW}, seen from behind, hurries alone over stony ground into {DESERTP}. {ONE}. Early light. No halo. Wide view.",
  "She walks quickly on in place, always seen from behind." + N('one woman') + SKY)
S('C07a', "In a stormy, golden and black sky Michael, a tall, mighty angel without age, brown-skinned, with close-cropped black hair and a clean-shaven, stern, noble face, in a short white tunic and a plain bronze breastplate, holds up one long, straight sword of clear light; behind him rows of {ANGELS}, with such swords, all facing right. No wings, no haloes. {NOBLOOD}. Wide view.",
  "He holds the sword of light up and still; the angels behind him stand ready." + SHUT + SKY + FR)
P('C07b', "Battle in the sky, far away and small: on the left a bright host of {ANGELS}, with swords of clear light, on the right {DRAGON}, with a swarm of dark, shadowy figures behind it, rushing against each other between golden and black clouds. {NOBLOOD}. {NOTCUTE}. Very wide view.")
P('C08a', "{EMPTY}. A heaven of golden cloud, wide, pure and quiet, in which a last trail of dark-red smoke is fading away downward. {FORMLESS}. Very wide view.")
P('C09a', "{DRAGON}, plunges head first out of a golden gap in the clouds down toward a dark earth, and round it fall many small, dark, shadowy figures like burnt leaves. {NOBLOOD}. {NOTCUTE}. Very wide view.")
R(12, 9, 's01e01c', 'O1')
S('C10a', "Close view of three {ANGELS}, of different faces, light and dark-skinned, who cry out for joy, their faces lifted. {THREE}. Bright golden, formless light behind them.",
  "The one in the middle calls out for joy, the two others look up with closed lips." + N('three people') + LIPS + EYES + LT + FR)
P('C10b', "In a dark hall one black, faceless, shadowy figure points with a long arm at a row of kneeling people in plain tunics before a great golden, formless light on the right. {FORMLESS}. {NOWRITE}. Wide view.", 'I')
R(12, 11, 's08e07e', 'L46b', 'I')
S('C11a', "Five {SAINTS}, stand close together with bound hands before a dark wall, upright and at peace, looking up. Exactly five people. {NOBLOOD}. {NOHALO}. {NOSMILE}. Medium view.",
  "The five stand still and look up; they breathe quietly." + N('five people') + SHUT + EYES + FR)
P('C12a', "The sky is divided from the earth by a band of cloud: above it, in golden light, countless {ANGELS}, rejoice with lifted arms; below it a dark coast and a wild, black sea under a red shadow. {NOWRITE}. Very wide view.")
P('C13a', "On a dark, stony plain {DRAGON}, thrown down on the earth, raises its heads in rage and looks toward a small, golden-shining figure of a woman who flees far away on the right. {NOTCUTE}. {NOBLOOD}. Exactly one dragon and one woman. Very wide view.")
S('C14a', "{SIGNW}, seen from behind and below, flies high over red desert hills with two great, outspread, golden-brown eagle's wings on her shoulders. {ONE}. Exactly two wings. No halo. Clear morning sky. Wide view.",
  "She glides on in the same place with outspread wings, which tremble a little." + N('one woman with two wings') + SKY)
S('C14b', "In {DESERTP}, {SIGNW}, sits in the shade at the spring; before her on a flat stone lie bread and dates and a jar of water. {ONE}. No halo, no wings. Medium-wide view.",
  "She rests with her hand on the rim of the jar and breathes quietly." + N('one woman') + SHUT + SKY + FR)
P('C15a', "One huge, fiery-red, scaled serpent's head on a long neck, seen from the side at the left edge, opens its mouth, and a whole roaring river of grey-green water pours out of it over a dry desert plain toward the right. Exactly one head. {NOBLOOD}. {NOPEOPLE}. {NOTCUTE}. Wide view.")
P('C16a', "{EMPTY}. A dry desert plain has split open in one wide, dark crack, and a whole raging river falls into it from the left like a waterfall and vanishes; on the right side of the crack the ground is dry and still. Wide view from above.")
P('C17a', "{DRAGON}, stands on the wet sand at the edge of a dark, heaving sea at nightfall, all its heads turned toward the water. {NOTCUTE}. {NOBLOOD}. {NOPEOPLE}. Wide view.")
S('C17b', "In a plain room at night {SAINTS}, about eight of them, sit close together round one small clay oil lamp, an old woman holding a closed scroll, all listening toward the shut door. {NOSMILE}. {NOWRITE}. Medium view.",
  "They sit still and listen; the small flame stays as it is painted." + SHUT + EYES + FR, 'I')

# ===== D: chapter 13, the two beasts
P('D01a', "{SEAB}, rises out of a dark, stormy sea, the water streaming from its spotted shoulders. {NOTCUTE}. {NOBLOOD}. {NOPEOPLE}. {NOWRITE}. Very wide view.")
S('D02a', "{SEAB}, stands on a bare, grey shore, seen from the side, and looks out over the land. {NOTCUTE}. {NOBLOOD}. {NOPEOPLE}. {NOWRITE}. Wide view.",
  "It stands quite still and breathes slowly." + BST + SKY + FR)
P('D02b', "On the left, in the shadow, {DRAGON}, and on the right {SEAB}, face each other across a high, empty throne of black stone that stands between them. {NOTCUTE}. {NOBLOOD}. {NOPEOPLE}. Dark-red sky. Very wide view.")
P('D03a', "Close view of the side of one lion-mouthed head of a great, tawny beast with a dark horn: across its neck runs one long, thick, old, healed scar. Exactly one head. {NOBLOOD}. {NOPEOPLE}. {NOTCUTE}. Dark background.")
S('D03b', "Endless crowds of {EARTHLY}, seen from behind and above, walk along a wide valley after a huge, dark animal shape that goes far ahead of them in the haze. {NOWRITE}. Very wide view.",
  "The crowd moves slowly on in the same direction, always seen from behind." + SKY)
S('D04a', "On a wide, dark square a great crowd of {EARTHLY}, lies on its knees, faces to the ground, before a huge black shadow of a many-headed beast that falls over them. {NOWRITE}. {NOBLOOD}. Wide view from the side.",
  "The people stay bowed to the ground, quite still; the huge feet and the smoke do not move." + FR)
P('D05a', "{SEAB}, stands on a high rock above a crowded plain and opens the mouth of the middle head to speak; the other mouths are shut. {NOTCUTE}. {NOBLOOD}. {NOWRITE}. Wide view from below.")
P('D06a', "Seen from behind, black against the light, a huge, horned beast with several heads stands on a dark mountain and roars up at a pure, bright, untouched sky. {FORMLESS}. {NOBLOOD}. {NOPEOPLE}. Very wide view.")
S('D07a', "Soldiers in dark armour without any badges lead a long line of {SAINTS}, with bound hands along a dusty road; the prisoners walk upright and hold on to one another. {NOBLOOD}. {NOSMILE}. {NOWRITE}. Medium-wide view.",
  "The line walks slowly on in the direction it already faces; no one is struck." + SHUT + SKY + FR)
P('D07b', "{SEAB}, small on a far, dark mountain, and before it on an endless plain the peoples of the whole earth, countless and tiny. {NOTCUTE}. {NOWRITE}. Very wide view from a great height.")
P('D08a', "Close view: one great, thick, closed book roll of parchment lies in a pure, golden light on a white stone, and beside it lie the two quiet, white, woolly forefeet of a lamb. {NOWRITE}. {NOPEOPLE}. No blood.")
S('D09a', "Close view of {JOHN_OLD}, looking straight at us with great urgency, one hand behind his ear. {ONE}. {ROCKBG}. {NOHALO}.",
  "He looks straight at us, his hand at his ear, and does not move." + N('one man') + SHUT + EYES + FR)
S('D10a', "In a dark prison cell an old man, a young woman and a boy of about fifteen, {SAINTS}, sit side by side on the straw with chained wrists and hold each other's hands, patient and unbroken. {THREE}. {NOBLOOD}. {NOHALO}. Medium view.",
  "The three sit still and breathe quietly, hand in hand." + N('three people') + SHUT + EYES + FR)
P('D11a', "{EARTHB}, climbs out of a wide, dark crack in a dry, brown plain, earth falling from its shaggy back. {NOTCUTE}. {NOBLOOD}. {NOPEOPLE}. Wide view.")
S('D11b', "Close view of the head of {EARTHB}, looking straight at us; a dull, red glow comes from between its slightly open lips. {NOTCUTE}. {NOBLOOD}. Dark background.",
  "It looks at us and does not move, its mouth stays as far open as it is painted; the thin smoke drifts a little." + N('one creature with two horns') + FR)
P('D12a', "{EARTHB}, stands on the left on a stone step and drives a great crowd of {EARTHLY}, with its look to their knees; far behind on a mountain stands the dark outline of a many-headed beast. {NOTCUTE}. {NOBLOOD}. {NOWRITE}. Very wide view.")
S('D13a', "On a wide square at dusk one tall, broad pillar of fire comes down from a dark cloud onto the bare stones, and {EARTHLY}, all round stand back with lifted hands and amazed faces. Nobody is hurt. {NOWRITE}. Wide view.",
  "The pillar of fire flickers where it is painted; the people stare and stay where they are." + SHUT + FR)
P('D14a', "Workmen on wooden scaffolds, small, build {STATUE}, high above the roofs of a city. {NOWRITE}. {NOTCUTE}. Evening light. Very wide view.")
S('D15a', "At night before {STATUE}, lit from below by fires, a huge crowd lies on its knees; only three people, a man, a woman and an old man in plain tunics, stay standing upright among them. {NOBLOOD}. {NOWRITE}. Wide view.",
  "The crowd stays bowed; the three stand upright and do not move. The fires flicker." + FR)
S('D16a', "A long line of {EARTHLY}, rich and poor, a merchant in fine cloth, a slave, a young man, an old woman, waits before a table at which two officials in dark coats sit; the first man in the line holds out his bare right hand, palm down. {NOSMILE}. {NOWRITE}. Medium-wide view.",
  "The man holds out his hand; the officials look at it. The line stands still." + SHUT + FR)
S('D17a', "At a market stall with bread and fruit the seller pushes back with a lifted palm the hand of a thin mother who holds out a coin; her two hungry children stand beside her. Exactly four people. {NOWRITE}. {NOSMILE}. Medium view.",
  "The seller shakes his head slightly, his palm lifted; the mother slowly lowers her hand." + N('four people') + SHUT + FR)
P('D18a', "Close view: an old, thin hand lays small, smooth, dark pebbles in rows on a flat, pale stone, reckoning. {HANDS}: exactly one hand. {NOWRITE}: no numbers, no signs. Lamplight.", 'I')

# ===== E: chapter 14, the Lamb on Zion and the harvest
S('E01a', "On {ZION}, stands {LAMB}, and behind it and all round it, up and down the slopes, thousands upon thousands of people {ROBESW}. {NOTANIMAL}. Exactly one lamb. {NOWRITE}. {NOHALO}. Very wide view.",
  "The Lamb stands quite still; the people stand still round it." + LMB + SKY + FR)
S('E01b', "Close view of five of the redeemed, {PEOPLEW}, {ROBESW}, their eyes closed, a clear, soft light resting on their bare foreheads. Exactly five people. No mark, {NOWRITE}. {NOHALO}.",
  "They stand with closed eyes and breathe quietly." + N('five people') + SHUT + LT + FR)
R(14, 2, 's10e01a', 'B15b')
S('E02a', "Close view of several pairs of hands that strum small, plain wooden harps side by side in golden light. {HANDS}. {NOWRITE}. Dark background.",
  "The fingers move softly over the strings; the harps stay where they are.")
S('E03a', "Before a great, white-golden, formless radiance a wide half circle of people {ROBESW}, sings with lifted faces; at the sides sit small, dim rows of {ELDERSR}. {FORMLESS}. {NOWRITE}. Wide view.",
  "The people sing quietly, their heads lifted and still." + LT + FR)
S('E04a', "{LAMB}, goes ahead up a green mountain path, and close behind it, one after the other, follows a long line of people {ROBESW}. Exactly one lamb. {NOHALO}. Clear morning light. Wide view from the side.",
  "The Lamb walks slowly on up the path, and the people follow at the same distance." + LMB + SKY)
P('E04b', "Close view: one fresh, first sheaf of ripe, golden barley, bound with a straw cord, lies on a clean white stone in clear light. {NOPEOPLE}. {NOWRITE}.")
S('E05a', "Close view of a dark-skinned young man and an old woman {ROBESW}, side by side, with clear, open, honest faces, looking straight at us. {TWO}. {NOHALO}. Plain, light golden background.",
  "The two look at us openly and breathe quietly." + N('two people') + SHUT + EYES + FR)
S('E06a', "{ANGELH}, flies upright high in the middle of a wide sky over {LANDH}, his arms opened toward the earth. {ONE}. {NOWRITE}. Very wide view.",
  "He hovers in the same place with open arms and calls out." + N('one person') + LIPS + SKY)
P('E06b', "On the hills of a wide land small groups of {PEOPLEW}, shepherds, sailors, farmers and city people, have stopped at their work and look up at a clear, bright sky. {NOWRITE}. Very wide view.", 'I')
R(14, 7, 's01e01a', 'E8'); R(14, 7, 's01e01a', 'D5')
P('E08a', "{EMPTY}. A huge, proud city of terraces, high walls and one great, stepped tower sinks in fire and black smoke into the night, its walls breaking down. {NOPEOPLE}. {NOWRITE}. No domes, no spires. Very wide view.")
P('E08b', "Close view: a costly golden cup lies tipped over on dark stone, and dark-red wine runs out of it over the edge. {NOPEOPLE}. {NOWRITE}. Red light of a far fire.")
S('E09a', "{ANGELH}, stands in a dark, stormy sky and calls out a warning with one hand held up, palm toward us, his face grave and full of pity. {ONE}. {NOWRITE}. Medium view.",
  "He speaks gravely, his hand held up and still." + N('one person') + LIPS + EYES + SKY + FR)
P('E10a', "Close view: out of darkness a plain silver cup, filled to the brim with black-red wine, stands on a dark stone; dull, yellow and red firelight plays on it. {NOPEOPLE}. {NOWRITE}.")
P('E11a', "{EMPTY}. From a wide, black plain full of red glow one endless column of dark, yellow-grey smoke rises into a starless night sky. {NOPEOPLE}. Very wide view.")
S('E12a', "At night on a bare hill {SAINTS}, about seven of them, sit close together under one cloak and keep watch, looking toward the first grey light at the horizon. {NOHALO}. {NOSMILE}. Medium-wide view.",
  "They sit still and look toward the horizon." + SHUT + SKY + FR)
S('E13a', "{JOHN_OLD}, writes with a reed pen on a sheet of papyrus on his knees, his face wet with tears and yet comforted; the sheet is seen from behind, so that no writing is seen. {ONE}. {ROCKBG}. {NOWRITE}. {NOHALO}. Medium view.",
  "He rests the pen on the blank sheet without moving it and breathes quietly, his eyes lowered; no line and no letter appears on the sheet." + N('one man') + SHUT + EYES + FR)
S('E13b', "Close view of an old woman who has just died in peace, lying on a plain bed under a wool blanket with closed eyes and folded, work-worn hands, warm morning light on her quiet face. {ONE}. {NOHALO}. Plain, bare wall.",
  "Nothing moves; only the warm light lies on her face.", 'I')
S('E14a', "On a broad, bright, white cloud in a deep-blue sky sits {JESUS_R}, facing us, with one plain golden crown on his head, and holds {SICKLE}, in his right hand, resting on his knee. {ONE}. No halo. Wide, solemn view.",
  "He sits quite still and looks over the earth; the sickle rests in his hand. His face and hair stay exactly as they are painted." + N('one person') + SHUT + FR)
P('E15a', "{EMPTY}. An endless plain of ripe, golden wheat under a wide evening sky, the heavy ears bowed, waiting for the harvest. {NOPEOPLE}. Very wide view.")
S('E15b', "{ANGELH}, comes out of the tall, bright doorway of {TEMPLEP}, which stands on golden cloud, and calls out toward the right with one arm stretched out. {ONE}. {NOWRITE}. Medium-wide view.",
  "He stands before the doorway and calls out, his arm stretched out and still." + N('one person') + LIPS + LT + FR)
P('E16a', "Over an endless plain of ripe, golden wheat one vast, shining, curved blade of light sweeps along the whole horizon, and behind it lies the wheat, cut and gathered in long rows of sheaves. {NOPEOPLE}. {FORMLESS}. Very wide view.")
S('E17a', "Another angel, a tall, strong man without age with long, dark hair tied back and dark brown skin, in one long, plain, softly shining white robe, without wings and without a halo, stands on golden cloud and holds {SICKLE}, upright before him in both hands. {ONE}. Medium view.",
  "He stands still and holds the sickle upright." + N('one person') + SHUT + EYES + FR)
S('E18a', "{ANGELH}, stands beside {ALTAR}, on which a high, clear fire burns, and calls out toward the left with one hand stretched out. {ONE}. {NOWRITE}. Medium view.",
  "He calls out, his hand stretched out and still; the fire flickers where it is painted." + N('one person') + LIPS + FR)
P('E18b', "Close view: heavy clusters of ripe, dark-purple grapes hang on an old vine with reddening leaves in low, red evening light. {NOPEOPLE}. {NOWRITE}.")
P('E19a', "One huge, round winepress hewn out of dark rock, heaped full with a mountain of dark-purple grapes, stands alone in a wide valley under a black and red sky. {NOPEOPLE}. {NOWRITE}. Wide view from above.")
P('E20a', "{EMPTY}. Outside the high wall of a silent city, from a great stone winepress on a hill, a dark-red river goes out in a long, wide bend through an empty, dusky land to the horizon and mirrors the last light. {NOPEOPLE}. No bodies, no horses. Very wide view.")

NOTES = [
 "Text: Revelation 10:1 to 14:20, complete, one beat per verse, cut from the BSB by program (pipeline/author.py). 12:15: the local BSB snapshot misprints the opening ('Then from his mouth of the serpent spewed water'); the first words 'Then from his mouth of' are left out (ellipsis on screen), restore them if the snapshot is corrected. John himself speaks (JN, the voice of s10e01a).",
 "Speakers: MA the mighty angel (10:6-7, 10:9, 10:11; 10:11 says only 'they told me': I); VC the voice from heaven (10:4, 10:8, 11:1-3, 11:12, 12:10-12, 14:13; 11:1-3 names no speaker: I); MU the loud voices (11:15); EL the elders; WD the world (13:4); A1, A2, A3 the three angels (14:7-11); SP the Spirit (14:13); A4, A5 the angels of the harvest and the vintage. 13:10 has no named speaker and stays with John.",
 "Still ids: A = chapter 10, B = 11, C = 12, D = 13, E = 14, then verse and letter; clips V-<still id>. R ids are borrowed pictures ('reuse', fetched at assembly by pipeline/reuse.py). Tags: T from the text, I inferred. Skies, things and most pictures of the beasts have no clip (heads and horns must keep their number).",
 "RULE of the unit notes: John's visions are painted as he describes them and no interpretive school is chosen. Not identified in picture or caption: the two witnesses, the temple and the great city, the woman (she is the woman the text describes, not Mary, Israel or the church), the 42 months, 1,260 days and 'a time, and times, and half a time', the beasts, the mark, the number, the 144,000 and Babylon. The text itself names the dragon (12:9), and he is named only in its words.",
 "New sheets: REF-MIGHTY-ANGEL, REF-WITNESS-1 and -2, REF-WOMAN-SUN, REF-DRAGON, REF-BEAST-SEA, REF-BEAST-EARTH. The beast of the sea, the dragon and the beast of the earth ('false prophet') come again in Revelation 16 to 20: use the keys SEAB, DRAGON and EARTHB word for word. The dragon has no wings because the text gives him none.",
 "12:5 the child is a newborn lifted into formless light; God is never a figure and no hand is shown. 14:14 'One like the Son of Man' is painted with the sheet of Revelation 1 (JESUS_R), where the same words are used, with the golden crown and the sickle of the verse.",
 "Names, numbers and marks are spoken and never painted: the names on the beast's heads (13:1), the mark (13:16-17), 666 (13:18), the names on the foreheads (14:1). 10:4 what the thunders said is not hinted at.",
 "The dead are spoken of and hardly shown: 11:8-9 two far, still figures without wounds; 11:13, 13:10 and 13:15 only the living. 14:10-11 is a cup and smoke, no people; 14:20 is a dark-red river under evening light, no bodies and no horses. 14:4 'not defiled with women' and 14:8 'immorality' are spoken without a picture of their own meaning.",
]
finish(ID, "The Woman, the Dragon and the Lamb", "Revelation 10-14", C, B, VO, NOTES, ["Every spoken word is Scripture: Revelation 10 to 14, complete except the first words of 12:15.", "The imagery is artistic interpretation."], q['style'])
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
ch = dict(zip('ABCDE', range(10, 15))); have = {(ch[s['id'][0]], int(s['id'][1:3])) for s in J['stills'] if s['tag'] != 'REF'} | {(x['ch'], x['v']) for x in _reuse}
print(len(_reuse), 'reused pictures; no picture of its own:', [b['id'] for b in J['beats'] if (b['ref']['ch'], b['ref']['v'][0]) not in have])
