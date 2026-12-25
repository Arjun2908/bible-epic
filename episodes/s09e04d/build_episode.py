#!/usr/bin/env python3
"""Builds episodes/s09e04d/episode.json (Acts 27-28). Run from the repo root.
PAUL comes from s09e03a; PAUL_OLD is the same man at about sixty, derived from that sheet. stillfixes.json, retakes.json and selects.json are read by pipeline/author.py.
Borrowed pictures ("reuse") are fetched at assembly by pipeline/reuse.py."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e04d'; a = L('s08e01a'); d = L('s09e01d'); g = L('s09e03c')
C = {'PAUL': L('s09e03a')['characters']['PAUL']}
C['PAUL_OLD'] = {"name": "Paul at about sixty", "ref": "refs/REF-PAUL-OLD.jpg", "voice": "bm_george 1",
  "desc": "Paul, a Jewish man of about sixty, rather short and compact, with weathered olive skin, a strong, narrow, deeply lined face with a high forehead, joined thick grey brows, a long, slightly hooked nose and piercing dark-brown eyes, thin, short, straight grey hair receded far back from the forehead, and a full, pointed, iron-grey beard with a little black still in it, wearing an ankle-length tunic of plain dark-grey wool with a brown leather belt, a worn mantle of deep plum-brown wool and leather sandals"}
C['JULIUS'] = {"name": "Julius the centurion", "ref": "refs/REF-JULIUS.jpg", "voice": "bm_lewis",
  "desc": "Julius, a Roman centurion of about forty-five, a tall, upright, broad-shouldered man with fair, wind-reddened skin, a long, clean-shaven face with a strong jaw, a thin scar through the left eyebrow and steady light-blue eyes, cropped sandy-blond hair, bareheaded, wearing a knee-length tunic of dark-red wool with a plain, dull ring-mail shirt over it, a broad leather belt, a heavy dark-blue wool cloak pinned on the right shoulder and heavy leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'NOWRITE']}; B.update({k: d['blocks'][k] for k in ['EMPTY', 'FOUR']}); B['LUKE'] = g['blocks']['LUKE']
B.update({
 "GRAVE": "Nobody smiles and nobody looks at the viewer",
 "ARIST": "Aristarchus, a stocky Macedonian man of about thirty-five with curly brown hair and a short brown beard in a grass-green tunic and a grey cloak",
 "COASTER": "a small, sturdy wooden coasting ship of the ancient world with one mast, one square, patched cream sail and two steering oars at the stern; no rows of oars, no flags, no figures on the sail",
 "SHIPA": "a big, broad, deep-bellied wooden grain ship of the ancient world, its hull of plain dark timber, with a high, curved stern, one tall mast with one huge, square, plain cream sail and two long steering oars at the stern; no rows of oars, no flags, no figures on the sail, no second big mast, no modern rigging",
 "BAREHULL": "the big, broad, deep-bellied wooden grain ship with a high, curved stern, its great sail gone and its one tall mast bare; no rows of oars, no flags, no modern rigging",
 "STORMSEA": "a black, torn storm sky and huge, dark grey-green waves with white crests and flying spray",
 "DECK": "the wet, sloping timber deck of a big wooden ship with a low plank bulwark and plain, thick ropes; no cabin windows, no wheel, no cannon, no iron fittings",
 "DECKBG": "Behind there are only dark, wet planks and grey, driving spray, out of focus",
 "HOLD": "the low, dark space below the deck of a big wooden ship, between heavy, curved ribs and plain sacks, lit by one weak clay oil lamp",
 "CREW": "sailors, lean, weather-tanned, bareheaded men with short, dark beards in soaked, knee-length brown and grey tunics",
 "SOLDIERS": "Roman soldiers, clean-shaven, bareheaded men in knee-length dull-red tunics with leather belts and brown cloaks, without armour and without shields",
 "PRISONERS": "other prisoners, bearded, tired men of different ages in plain, worn, undyed tunics",
 "COMPANY": "a mixed, exhausted company of men: sailors in brown and grey tunics, soldiers in dull-red tunics, prisoners and travellers in worn, undyed ones",
 "PILOT": "the pilot, a leathery, white-stubbled old seaman of about sixty in a dark-blue tunic with a short grey cloak",
 "OWNERS": "the owner of the ship, a stout, clean-shaven merchant of about fifty with oiled black hair in a fine mustard-yellow tunic and a white cloak",
 "HAVEN": "a small, open bay under steep, bare, tawny mountains, with a few low stone huts at the shore",
 "MBAY": "a wide, wild bay of a low, rocky, tawny-green island, with a narrow, pale sandy beach between low cliffs",
 "MBEACH": "a pale sandy beach below low, rocky, tawny cliffs under a grey, rainy sky; no buildings",
 "MALTESE": "islanders of Malta, tanned, dark-haired men and women in simple long tunics and rough cloaks of undyed, ochre and dull-blue wool",
 "FIRE": "a big, crackling bonfire of driftwood and brushwood on the sand",
 "PUBLIUS": "Publius, the chief man of the island, a well-fed, courteous, clean-shaven man of about forty-five with short, curly black hair in a long white tunic and a pale-green cloak",
 "ESTATE": "a wide, one-storey country house of pale golden stone with low tiled roofs and a plain, shady courtyard, among olive trees on a gentle slope above the sea; no statues",
 "SICKROOM": "a cool, plain bedroom with smooth, pale-ochre walls, soft daylight from a doorway and a low wooden bed; no window glass, no pictures",
 "TWINSHIP": "a big, broad, deep-bellied wooden grain ship with one tall mast, one huge, square, plain cream sail, two steering oars at the stern, and on its high bow two identical carved wooden heads of young men side by side as a figurehead; no rows of oars, no flags",
 "ROAD": "a long, perfectly straight, paved Roman road of big, dark, fitted stones between flat, green fields and tall, dark umbrella pines",
 "ROME": "the city of Rome in the first century: a wide sea of tall, plain, ochre and red-brown houses with tiled roofs over low hills, with a few great white columned temples far off among them; everything whole, no ruins, no domes, no big round arena",
 "RSTREET": "a narrow, shaded street in Rome between tall, plain, four-storey houses of ochre plaster with wooden shutters; no signs, no writing, no arches",
 "RROOM": "the plain main room of a rented house in Rome, with smooth, whitewashed walls, a tiled floor, simple wooden stools and benches and a low table, in soft daylight from one high, open window; no pictures, no writing",
 "RBG": "Behind there is only a plain whitewashed wall in soft daylight, out of focus",
 "GUARD": "one Roman soldier, a clean-shaven, bareheaded man of about thirty with short brown hair, in a knee-length dull-red tunic, a leather belt and a brown cloak",
 "CHAIN": "one light iron chain runs from Paul's right wrist to the left wrist of the soldier",
 "LEADERS": "leaders of the Jews in Rome, dignified, bearded men between forty-five and seventy in long, good tunics and tasselled mantles of cream, grey, brown and dark blue",
 "SPOKES": "their spokesman, a tall, thoughtful old man of about seventy with a long, well-combed white beard in a cream tunic and a dark-blue tasselled mantle",
})
VO = {"PA": "bm_george 1", "IS": "am_eric", "LD": "bm_daniel -1"}
A = 'ACT'
SP = {(A, 27, v): 'PA' for v in (10, 21, 22, 23, 24, 25, 26, 31, 33, 34)}; SP.update({(A, 28, v): 'PA' for v in (17, 18, 19, 20, 25, 26, 27, 28)}); SP.update({(A, 28, 4): 'IS', (A, 28, 21): 'LD', (A, 28, 22): 'LD'})
beats([(A, 27, 1, 44), (A, 28, 1, 28), (A, 28, 30, 31)], SP)
for b in author._beats:      # Paul quotes Isaiah in 28:26-27 with quotation marks inside his own speech: the whole of 28:26-28 is his
    if b['id'] in ('bact28_26', 'bact28_27', 'bact28_28'):
        for s in b['segs']: s['sp'] = 'PA'
_reuse = []
def R(ref, unit, still, tag='I'):          # a picture (and its clip) that is already banked in another unit; ref = chapter * 100 + verse
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); take = e['selects'].get(still, 1)
    clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['v'] == ref); _reuse.append({"id": f"R{ref}{'abcdef'[n]}", "v": ref, "unit": unit, "still": still, "take": take, "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)                             # a picture without a clip
SHUT = " Lips stay closed; the face stays as serious as it is painted."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."
def E(n): return f" Exactly {n} from beginning to end."
STAY = " No one takes a step, no one new enters from any side."
WATER = " The water is a still painting and does not change at all."
SWELL = " The waves only rise and sink slowly where they are painted; no wave breaks over the picture, no new wave grows."

REF('REF-PAUL-OLD', "Character reference sheet of the same man some years older, {PAUL_OLD}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. The same face, bones, eyes and clothes as in the reference picture, only aged: grey hair, a grey beard, deeper lines on his forehead and beside his mouth. One person only, shown twice. His hands are empty, his lips are closed. {SHEETBG}.", ['PAUL'])
REF('REF-JULIUS', "Character reference sheet of {JULIUS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty, no sword, no helmet, no red crest. {SHEETBG}.")

# ===== A: 27:1-12 from Caesarea to Fair Havens
S('A01a', "On a stone quay beside the sea {JULIUS}, stands on the right with a rolled, sealed document in his hand and looks at {PAUL_OLD}, who stands on the left with his wrists bound in front of him by a light chain; behind Paul wait three {PRISONERS}, between two {SOLDIERS}. {GRAVE}. {NOWRITE}. Clear morning light. Medium-wide view.",
  "The centurion looks at the old man, who quietly returns his look; everyone else stands still." + SHUT + STAY + FROZEN)
P('A01b', "Close view: two strong hands of an officer in dark-red sleeves hold a small, rolled, sealed papyrus document; beside them the bound wrists of an old man in a dark-grey sleeve with a light iron chain. {HANDS}: exactly four hands. {NOWRITE}.")
S('A02a', "{COASTER}, puts out from a harbour quay into a wide, blue morning sea, small figures of men on its deck. {NOWRITE}. Wide view.",
  "The ship moves very slowly away from the quay; the sail stays full and still." + WATER + SKY)
S('A02b', "On the deck of a small wooden ship: {PAUL_OLD}, sits on a coil of rope between {ARIST}, who faces us, and {LUKE}, who is seen from behind; all three look out over the bulwark at the sinking coast. {THREE}. Medium view.",
  "The three sit still and look at the coast; the wind only stirs the edges of their cloaks." + E('three people') + SHUT + FROZEN)
S('A03a', "On a harbour street of Sidon before a plain house door: an old, bearded man and a grey-haired woman in a brown head shawl embrace {PAUL_OLD}; a young woman holds out a basket with bread and a folded cloak; a few steps behind, {JULIUS}, stands and quietly lets it happen. Exactly five people. {NOWRITE}. Medium view.",
  "The old friends hold him close; the centurion stands still and watches kindly with closed lips." + E('five people') + FROZEN)
P('A04a', "{COASTER}, very small, sails close under the high, green, mountainous coast of a big island on the right; on the left the open sea is rough and streaked with wind. Seen from high above. {NOWRITE}. Very wide view.")
P('A05a', "{EMPTY}. A river-mouth harbour town of plain, flat-roofed white houses below steep, dark-green mountains on a deep-blue sea, seen from far out over the water in evening light. {NOWRITE}. Very wide view.")
S('A06a', "At a harbour quay {SHIPA}, lies high above the people; up a long plank to its deck walk {JULIUS}, in front, then {PAUL_OLD}, then a line of {PRISONERS}, and {SOLDIERS}, seen from the side, walking from left to right. {NOWRITE}. Wide view.",
  "The line of men walks slowly on in the direction they already face, close along the side of the ship; the ship is a still painting." + WATER + SKY)
P('A07a', "{SHIPA}, its big sail slack and wrinkled, labours slowly along a steep, rocky headland in hard, gusty light, white foam at the foot of the cliffs. {NOWRITE}. Wide view.")
P('A07b', "{EMPTY}. A painted map-like view from very high above, like a bird's eye: a long, narrow, mountainous, tawny island lying from left to right in a dark-blue sea, with small white lines of surf along its coasts. No ship, no clouds. {NOWRITE}.", 'I')
S('A08a', "{SHIPA}, its sail rolled up, lies at anchor in {HAVEN}, in late, yellow light. {NOWRITE}. Wide view.",
  "The ship lies still at anchor; only a very small ripple glitters round it." + SKY + FROZEN)
P('A09a', "{EMPTY}. Late autumn over {HAVEN}: heavy, dark-grey clouds pile up over the open sea beyond the mouth of the bay, and the first hard gusts draw dark streaks on the water. No ship. Wide view.", 'I')
S('A10a', "On {DECK}, in the still bay: {PAUL_OLD}, stands on the left and warns with one lifted hand; {JULIUS}, {PILOT}, and {OWNERS}, stand before him on the right. {FOUR}: four men. {GRAVE}. Medium view.",
  "The old man speaks earnestly with his hand lifted; the three others listen." + E('four men') + THEIR + FROZEN)
P('A10b', "Close view, from the chest up, of {PAUL_OLD}, looking out to the dark sea on the left with grave foreknowledge. {ONE}. Behind him only a bare, tawny mountain slope, out of focus. {NOHALO}.")
S('A11a', "On {DECK}, in the still bay: {PILOT}, and {OWNERS}, talk to {JULIUS}, between them, and point confidently out to sea; he nods. In the background, alone at the bulwark, stands {PAUL_OLD}, turned away, silent. {FOUR}: four men. Medium view.",
  "The pilot speaks and points out to sea; the centurion nods once slowly. The man in the background does not move." + E('four men') + THEIR + FROZEN)
S('A12a', "On {DECK}, in the still bay: about a dozen {CREW}, and {SOLDIERS}, stand in a half circle, most of them with one hand raised in agreement, and look at {PILOT}, in the middle. {NOWRITE}. Medium-wide view from slightly above.",
  "The men stand with raised hands; the old seaman looks round the circle." + SHUT + STAY + FROZEN)
P('A12b', "{EMPTY}. A deep, calm, sheltered harbour between two long, rocky points under a high, blue mountain wall, the water smooth as glass, in soft winter light, the safe harbour they hope for. No ship. {NOWRITE}. Very wide view.", 'I')

# ===== B: 27:13-26 the Northeaster
S('B13a', "{SHIPA}, its huge sail gently filled, glides in mild, golden daylight over a quiet sea close along a steep, tawny coast; a little lifeboat is towed behind it on a rope. {NOWRITE}. Wide view.",
  "The ship glides very slowly on; the little boat follows it at the same distance." + WATER + SKY)
S('B13b', "On {DECK}, in mild sunlight: four {CREW}, haul together on one thick, wet rope that runs over the bow down into the water. {FOUR}. Medium view.",
  "The four men lean back and pull slowly on the rope together." + E('four men') + SHUT + FROZEN)
P('B14a', "{EMPTY}. Over the high, dark mountain wall of an island a towering, blue-black storm cloud rolls down to the sea, and below it a white line of whipped water races toward us. No lightning. Very wide view.")
S('B14b', "Close view of {PILOT}, at the steering oar, his face turned up in sudden dread, his hair and cloak torn sideways by the wind. {ONE}. {DECKBG}.",
  "He stares up with closed lips and grips the oar; his cloak pulls in the wind." + E('one person') + EYES + FROZEN)
S('B15a', "{SHIPA}, leaning far over, its sail bulging and pulled askew, is driven along between {STORMSEA}. {NOWRITE}. Wide view.",
  "The ship heaves slowly up and down in one place." + SWELL + SKY)
S('B16a', "On {DECK}, in the storm: six {CREW}, and {LUKE}, lean back with all their strength on one long, wet rope that runs over the stern; at the end of the rope the edge of a small, water-filled lifeboat shows above the bulwark. {STORMSEA}, behind. Exactly seven men. Medium-wide view.",
  "The seven men strain on the rope and hardly gain anything; the edge of the boat hangs still." + E('seven men') + SHUT + FROZEN)
S('B17a', "Seen from outside, close to the dark timber hull of a big wooden ship in the storm: thick ropes are passed right round the hull from side to side, one beside the other, and above at the bulwark three {CREW}, pull them tight. {THREE}. {STORMSEA}. Medium view from below.",
  "The three men pull the ropes tight; the ropes on the hull do not move." + E('three men') + SWELL + FROZEN)
P('B17b', "{EMPTY}. A desolate shallow sea at a low, hazy, yellow-grey desert coast: long lines of dirty white breakers over hidden sandbars, and from one of them stick a few black, broken ship's timbers. Very wide view.", 'I')
S('B17c', "Over the stern bulwark of a big wooden ship three {CREW}, let a heavy bundle of timber and canvas down into the waves on a thick rope. {THREE}. {STORMSEA}. Medium view.",
  "The three men let the rope run slowly through their hands; the bundle hangs in the water." + E('three men') + SHUT + SWELL + FROZEN)
S('B18a', "On {DECK}, in the storm: {CREW}, in a chain heave big, wet sacks and clay jars over the bulwark; one sack is just falling into {STORMSEA}. Wide view.",
  "The men pass a sack along the chain, each standing where he is painted." + SHUT + SWELL + FROZEN)
S('B19a', "Close view: many bare, wet hands of several men push a long, heavy wooden spar with wound ropes over the edge of a low plank bulwark; below it the grey, foaming sea. {HANDS}.",
  "The hands push the heavy spar slowly outward over the edge; it does not fall.")
S('B20a', "{BAREHULL}, tiny and lost between {STORMSEA}, under a low, lightless ceiling of cloud, neither sun nor stars. {NOWRITE}. Very wide view from above.",
  "The tiny ship rises and sinks slowly in one place." + SWELL + SKY)
S('B20b', "In {HOLD}: {COMPANY}, about ten of them, sit and lie leaning against the ribs, soaked and grey with weariness, their eyes empty, their hands hanging down. {GRAVE}. {NOWRITE}. Medium-wide view.",
  "The men sit without hope and hardly move; one lets his head sink on his knees. The little flame stays small." + SHUT + STAY + FROZEN)
S('B21a', "On {DECK}, in grey storm light: {PAUL_OLD}, has stood up in the middle, one hand on a rope, and speaks to {COMPANY}, who crouch round him and lift their heads. {STORMSEA}, behind. Medium-wide view.",
  "He speaks with a firm face; the crouching men look at him and stay where they are." + LIPS + STAY + FROZEN)
P('B21b', "Close view: an empty wooden bowl, an untouched, wet, flat loaf of bread and an overturned clay cup lie on the wet planks of a ship's deck. {NOPEOPLE}. {NOWRITE}.")
S('B22a', "Close view, from the chest up, of {PAUL_OLD}, wet from the spray, his eyes warm and sure. {ONE}. {DECKBG}. {NOHALO}.",
  "He speaks calmly; his wet mantle stirs a little in the wind." + E('one person') + LIPS + EYES + FROZEN)
S('B23a', "Night in {HOLD}: {PAUL_OLD}, sits upright on the planks on the left and looks up at an angel on the right: a tall, calm man in a long, plain, softly shining white robe, seen from behind so that his face is never seen, without wings and without a halo. All round men sleep in the dark. Medium view.",
  "The old man looks up without moving; the figure in white stands perfectly still, seen from behind. Its soft light stays as it is painted." + SHUT + EYES + FROZEN)
P('B24a', "A great, bare, dim marble hall seen from its entrance: at the far end, small, on a high step, sits a clean-shaven man in a purple toga on a plain high-backed chair, his face too far away to be made out; before him stands one tiny, dark, bearded figure in a plum-brown mantle. Exactly two people. No statues, no eagles, {NOWRITE}. Very wide view.", 'I')
S('B25a', "On {DECK}, in the storm: three men lift their faces to someone outside the picture on the left: a young soldier in a dull-red tunic, an old, bearded prisoner in an undyed tunic and one sailor in brown; in their tired faces wakes a first hope. {THREE}. {DECKBG}. Close view.",
  "The three look only to the left; the old one breathes in deeply." + E('three people') + SHUT + EYES + FROZEN, 'I')
P('B26a', "{EMPTY}. Through driving rain and spray, far off over a dark, heaving sea, the low, black outline of an unknown island, hardly to be made out, at night. Very wide view.", 'I')

# ===== C: 27:27-38 the fourteenth night
S('C27a', "Midnight on {DECK}: two {CREW}, lean out over the bulwark with a hand behind the ear and listen into the blackness; far out one thin, pale line of surf. {TWO}. Dim, blue-black light. Medium view.",
  "The two lean out and listen without moving." + E('two men') + SHUT + FROZEN)
S('C28a', "Night at the bow of a big wooden ship: one of the {CREW}, holds a wet, knotted line with a lead weight and measures it between his outstretched arms by the light of a clay lamp that a second sailor holds. {TWO}. {DECKBG}. Medium view.",
  "He draws the wet line slowly between his hands and looks at it; the other holds the lamp still." + E('two men') + SHUT + FROZEN)
P('C28b', "Under water at night: a small, pear-shaped lead weight on a thin line hangs just above a dim sea floor of sand and dark rocks, in faint, blue-green light. {NOPEOPLE}. No fish. {NOWRITE}.", 'I')
S('C29a', "Night: the high, curved stern of a big wooden ship seen from the water; four thick ropes run from it steeply down into the black, heaving sea, exactly four, side by side, stretched tight; a few small figures on deck. No other ship. {NOWRITE}. Medium-wide view.",
  "The four ropes stay tight; the stern rises and sinks very slowly." + SWELL + FROZEN)
S('C29b', "On {DECK}, at night: {CREW}, and {SOLDIERS}, some on their knees, some holding on to ropes, with lifted or bowed heads, pray for the day to come; the eastern sky is still black. {GRAVE}. Medium-wide view.",
  "Each prays in the posture he is painted in; no light appears." + SHUT + STAY + FROZEN)
S('C30a', "Night at the bow of a big wooden ship: four {CREW}, furtive, let a small wooden lifeboat down on two ropes to the black water; one looks back over his shoulder. {FOUR}. Medium view.",
  "The men let the ropes slip slowly; one looks back over his shoulder and stays so." + E('four men') + SHUT + FROZEN)
S('C31a', "Night on {DECK}: {PAUL_OLD}, on the left, points urgently toward the bow outside the picture on the right and speaks to {JULIUS}, and two {SOLDIERS}, on the right, who turn their heads. {FOUR}: four men. {DECKBG}. Medium view.",
  "The old man speaks urgently, his arm stretched out and still; the three others look where he points." + E('four men') + THEIR + FROZEN)
S('C32a', "Close view, night: a soldier's strong hand with a short, broad blade cuts through a thick, tight, wet rope on a wooden bulwark; the last strands are fraying. {HANDS}.",
  "The blade moves slowly back and forth on the rope; the last strands stretch.")
P('C32b', "{EMPTY}. A small, empty wooden lifeboat with a trailing rope drifts away over black, heaving waves into the night, seen from above. No ship. Wide view.")
S('C33a', "First grey light before dawn on {DECK}: {PAUL_OLD}, goes among {COMPANY}, who sit weak against the bulwark; he bends down to an exhausted young soldier with one hand on his shoulder and speaks to him kindly. Medium view.",
  "He speaks kindly, his hand resting on the young man's shoulder; the others look up at him." + LIPS + STAY + FROZEN)
S('C34a', "Close view, from the chest up, of {PAUL_OLD}, in cold grey dawn light, speaking with fatherly warmth and touching his own thin grey hair with two fingers. {ONE}. {DECKBG}. {NOHALO}.",
  "He speaks quietly, his fingers resting at his temple and staying there." + E('one person') + LIPS + EYES + FROZEN)
S('C35a', "On {DECK}, in grey dawn light: {PAUL_OLD}, stands in the middle, holds up a round, flat loaf of bread in both hands and gives thanks with lifted eyes; {COMPANY}, sit and stand all round and watch him in silence. {NOHALO}. Wide view.",
  "He holds the bread still and prays; the men watch him without moving." + LIPS + EYES + STAY + FROZEN)
S('C35b', "Close view: the weathered hands of an old man in plum-brown sleeves have just broken a round, flat loaf in two halves, a few crumbs falling, in grey dawn light. {HANDS}: exactly two hands.",
  "The two hands hold the two halves a little apart and stay still.")
S('C36a', "On {DECK}, at daybreak: a circle of {COMPANY}, share flat bread and eat, colour and life coming back into their faces; a soldier hands a piece to an old prisoner. {NOWRITE}. Medium view.",
  "The men eat quietly; the soldier holds out the bread and the old man takes it." + THEIR + STAY + FROZEN)
P('C37a', "The whole deck of a big wooden ship seen from high up on the mast in grey dawn light, crowded from bow to stern with a great many small figures of men, well over two hundred, sitting and standing in groups. Round it the dark sea. {NOWRITE}. Very wide view from above.")
S('C38a', "On {DECK}, at daybreak: {CREW}, and {SOLDIERS}, side by side tip big, open sacks over the bulwark, and golden wheat pours down in broad streams into the grey sea. Medium-wide view.",
  "The men hold the sacks tipped; the wheat runs down in thin, even streams." + SHUT + STAY + SKY)

# ===== D: 27:39-44 the shipwreck
S('D39a', "Seen from behind, over the shoulders of {PILOT}, {OWNERS}, and {JULIUS}, at the bulwark: in the first daylight lies before them {MBAY}, with white surf. {THREE}: three men, all with their backs to us. Wide view.",
  "The three stand with their backs to us; the old seaman points to the beach." + E('three men') + FROZEN)
P('D39b', "{EMPTY}. {MBAY}, in cold, grey morning light, lines of white surf before the beach, rain over the hills. No ship, no buildings. Very wide view.")
S('D40a', "At the stern of a big wooden ship in grey daylight: a sailor strikes through a tight anchor rope with an axe, and two others untie the ropes from the shaft of a long steering oar. {THREE}: three {CREW}. Medium view.",
  "The two loosen the knots; the man with the axe rests its blade on the rope." + E('three men') + SHUT + FROZEN)
S('D40b', "The big, broad, deep-bellied wooden grain ship with a high, curved stern, its tall mainmast bare, runs with one small, square, wind-filled foresail at the bow straight toward {MBAY}. Seen from behind and above. {NOWRITE}. Wide view.",
  "The ship moves slowly on toward the beach, seen from behind." + SWELL + SKY)
S('D41a', "{BAREHULL}, has run aground a stone's throw from {MBAY}: its bow sits fast and tilted on a hidden sandbar, and great, white-crested waves break against its stern, from which planks are torn. Wide side view.",
  "The bow does not move at all; white spray rises and falls at the stern." + SKY)
P('D41b', "Close view: under the blow of a big grey wave the heavy planks and ribs of a ship's stern split apart, splinters and foam flying. {NOPEOPLE}. {NOWRITE}.")
S('D42a', "On {DECK}, that slopes steeply: five {SOLDIERS}, stand close together with hard faces, one with his hand on the hilt of his sheathed short sword, and look across at a group of {PRISONERS}, who crouch at the bulwark. No drawn weapon. {GRAVE}. Medium view.",
  "The soldiers look across and do not move; no sword is drawn." + SHUT + STAY + FROZEN)
S('D43a', "On {DECK}, that slopes steeply: {JULIUS}, stands with outspread arms between two {SOLDIERS}, on the left and {PAUL_OLD}, on the right, and orders his men back. {FOUR}: four men. No drawn weapon. {DECKBG}. Medium view.",
  "The centurion stands firm with outspread arms and speaks one short order; the others stand still." + E('four men') + THEIR + FROZEN)
S('D43b', "From the tilted bow of a big stranded wooden ship men in tunics jump into the grey, foaming water, and others are already swimming toward a pale beach; everyone is fully dressed. Wide view.",
  "The swimmers move slowly toward the beach; the men at the bow stand ready." + SWELL + SKY)
S('D44a', "In the grey surf: {PAUL_OLD}, soaked, and {ARIST}, half lying on one broad ship's plank, hold on to it with both arms and are carried toward the beach by the waves. {TWO}. Medium view.",
  "The two hold fast to the plank, which rises and sinks slowly." + E('two men') + SHUT + SWELL + FROZEN, 'I')
S('D44b', "On {MBEACH}: {COMPANY}, soaked and worn out, wade ashore, kneel on the sand, embrace and count one another; planks and ropes lie in the surf; far behind in the breakers the black wreck. Very wide view.",
  "The men on the beach hold one another and kneel, each where he is painted." + SHUT + WATER + SKY)

# ===== E: 28:1-10 Malta
P('E01a', "{EMPTY}. A low, rocky, tawny-green island in a grey sea after a storm, seen from very high above like a painted map, white surf all round its coasts. No ship, no houses, no clouds. {NOWRITE}.")
S('E02a', "On {MBEACH}: six {MALTESE}, come down a path to the shipwrecked men with blankets, jugs and baskets; an old island woman lays a dry cloak round the shoulders of a shivering, bearded prisoner. Medium-wide view.",
  "The old woman draws the cloak round the man's shoulders; the others stand with their gifts." + THEIR + STAY + FROZEN)
S('E02b', "On {MBEACH}, in fine rain at dusk: {MALTESE}, and {COMPANY}, sit close together round {FIRE}, holding out their hands to the warmth, their faces lit by the flames. Wide view.",
  "The flames flicker gently and stay the same size; the people sit still and warm their hands." + SKY + STAY)
S('E03a', "{PAUL_OLD}, bends down beside {FIRE}, on the right and lays an armful of dry sticks on it. {ONE}. No snake is in the picture. Dusk. Medium view.",
  "He lays the sticks on the edge of the fire; the flames stay the same size." + E('one person') + SHUT)
S('E03b', "Close view, firelight: an old man's outstretched right hand and forearm in a plum-brown sleeve over burning sticks; one single, thin, dark-brown viper with a zigzag back has fastened its mouth to the back of the hand and hangs down from it. No blood. {HANDS}: exactly one hand.",
  "The hand stays still in the air; the snake hangs from it and its tail curls slowly. Exactly one snake.")
S('E04a', "In firelight: four {MALTESE}, two men and two women, have started back and stare in horror at something outside the picture on the right; one old man whispers to his neighbour behind his hand. {FOUR}. Medium view.",
  "The old man whispers behind his hand; the others stare to the right." + E('four people') + THEIR + STAY + FROZEN)
P('E04b', "In firelight, seen from the side: {PAUL_OLD}, stands on the left and looks calmly at his raised right hand, from which one thin, dark-brown viper hangs; on the right, at a distance, three {MALTESE}, stare at him in horror. {FOUR}. Medium-wide view.")
S('E05a', "{PAUL_OLD}, stands calm beside {FIRE}, his right arm stretched out over it; the one thin, dark-brown viper falls from his hand down into the flames. {ONE}. {NOHALO}. Medium view.",
  "He holds his open hand over the fire and stands quite calm; the flames stay the same size." + E('one person') + SHUT + EYES)
S('E06a', "On {MBEACH}, at night in firelight: {PAUL_OLD}, sits quietly by the fire and warms his hands; round him, at a distance, stand about eight {MALTESE}, and watch him tensely without a word. {GRAVE}. Wide view.",
  "He sits quietly and warms his hands; the islanders stand and watch him." + SHUT + STAY + FROZEN)
S('E06b', "The fire has burned down to embers: some of the {MALTESE}, look at one another with wide eyes and point at {PAUL_OLD}, who lifts both hands to refuse, troubled. Night. Medium view.",
  "The islanders stare in awe; he shakes his head once and keeps his hands lifted." + THEIR + STAY + FROZEN, 'I')
S('E07a', "Before {ESTATE}: {PUBLIUS}, comes with open arms to {PAUL_OLD}, {LUKE}, and {ARIST}, and welcomes them. {FOUR}: four men. Clear daylight. Medium-wide view.",
  "The host stands with open arms and speaks a friendly word; the three guests stand before him." + E('four men') + THEIR + FROZEN)
P('E07b', "{ESTATE}, in warm evening light, a long table with bread, olives, fruit and clay cups laid under the trees. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')
S('E08a', "In {SICKROOM}: a frail old man with thin white hair and a stubbly white beard lies covered up to the chest on the bed, his face flushed and damp with fever, his eyes closed; {PUBLIUS}, sits beside him and lays a wet cloth on his forehead, anxious. {TWO}. Medium view.",
  "The son holds the cloth on the old man's forehead; the sick man breathes weakly." + E('two people') + SHUT + FROZEN)
S('E08b', "In {SICKROOM}: {PAUL_OLD}, kneels beside the bed with closed eyes, both hands laid on the head of the frail old man with thin white hair, who lies under the blanket; {PUBLIUS}, stands behind, his hands clasped. {THREE}. {NOHALO}. No light comes from the hands. Medium view.",
  "He prays quietly, his hands resting where they are; the two others do not move. No light appears." + E('three people') + LIPS + FROZEN)
S('E08c', "In {SICKROOM}: the old man with thin white hair and a stubbly white beard sits upright on the edge of the bed in a long cream tunic, his face clear and healthy, and holds both hands of {PUBLIUS}, who kneels before him in tears of joy. {TWO}. Medium view.",
  "The two look at each other and hold each other's hands." + E('two people') + SHUT + FROZEN)
S('E09a', "In the courtyard of {ESTATE}: a long line of sick {MALTESE}, a man on two crutches, a woman with a wrapped arm, a blind old man led by a boy, waits before {PAUL_OLD}, who lays a hand on the shoulder of the first; at the side some who are healed embrace. Wide view.",
  "He lays his hand on the shoulder of the first and prays; the others wait where they stand. No light appears." + SHUT + STAY + FROZEN)
S('E10a', "At a small harbour in spring sunlight: {MALTESE}, load baskets of bread, jars, blankets and a live goat for the travellers, and an old islander clasps the hand of {PAUL_OLD}, in farewell. {NOWRITE}. Medium-wide view.",
  "The old islander holds his hand and nods to him; the others stand with their gifts." + SHUT + STAY + FROZEN)

# ===== F: 28:11-16 to Rome
S('F11a', "{TWINSHIP}, puts out in spring light from a harbour of a low, tawny-green island onto a calm, blue sea. {NOWRITE}. Wide side view.",
  "The ship moves very slowly forward; the figurehead does not change." + WATER + SKY)
P('F11b', "Close view of the high bow of a wooden ship against the sky: as figurehead two identical carved and painted wooden heads of beardless young men with curly hair, side by side. {NOPEOPLE}. {NOWRITE}.")
P('F12a', "{EMPTY}. A great, bright harbour city of white and ochre houses with tiled roofs on a flat point of land between two blue bays, in the far distance a high, snow-covered volcano with a thin thread of smoke. {NOWRITE}. Very wide view.")
P('F13a', "{TWINSHIP}, its sail filled from behind, runs north through a narrow, blue strait between two green, mountainous coasts, seen from high above. {NOWRITE}. Very wide view.")
P('F13b', "{EMPTY}. A wide, blue bay with a busy harbour of plain warehouses, long stone moles and many small wooden sailing ships, a gentle green mountain far behind. {NOWRITE}. Very wide view.")
S('F14a', "In a small harbour street four believers of the place, two men and two women in simple tunics and mantles, embrace {PAUL_OLD}, and {ARIST}, with joy; a step aside stands {JULIUS}, and waits patiently. Exactly seven people. {NOWRITE}. Medium view.",
  "They hold one another by the arms, glad; the centurion stands still." + E('six people') + SHUT + FROZEN)
S('F14b', "On {ROAD}: seen from behind, a small group walks away from us toward the far city: {PAUL_OLD}, {LUKE}, {ARIST}, {JULIUS}, and three {SOLDIERS}. Exactly seven men, all seen from behind. Morning haze. Wide view.",
  "The group walks slowly on away from us, seen from behind the whole time." + E('seven men') + SKY)
S('F15a', "On {ROAD}: about ten men and women of Rome in simple tunics and mantles of many colours come toward us with open arms, joy in their faces, lips closed; in the foreground, seen from behind, {PAUL_OLD}, has stopped. {NOWRITE}. Medium-wide view.",
  "The people stand with open arms; the man in the foreground stands still, seen from behind." + SHUT + STAY + SKY + FROZEN)
S('F15b', "Close view of {PAUL_OLD}, his eyes wet and lifted, new courage in his worn face, his hands folded on his breast; green fields and dark pines out of focus behind him. {ONE}. {NOHALO}.",
  "He breathes in deeply and gives thanks silently, his lips closed." + E('one person') + EYES + FROZEN)
P('F16a', "{ROME}, seen in golden evening light from the road on a low hill before it; tiny travellers on the road. {NOWRITE}. Very wide view.")
S('F16b', "In {RROOM}: {PAUL_OLD}, sits on a stool on the left and unrolls a scroll whose written side is turned away from us; on a stool on the right sits {GUARD}; {CHAIN}. {TWO}. {NOWRITE}. Medium view.",
  "The old man reads silently; the soldier sits beside him and looks before him. The chain hangs still." + E('two men') + SHUT + FROZEN)

# ===== G: 28:17-31 the hope of Israel
S('G17a', "In {RROOM}: about eight {LEADERS}, sit on benches along the wall; before them stands {PAUL_OLD}, and greets them with one open hand; {GUARD}, stands behind him at the wall; {CHAIN}. Wide view.",
  "He speaks with one open hand; the seated men listen gravely." + LIPS + STAY + FROZEN)
S('G17b', "Close view, from the chest up, of {PAUL_OLD}, speaking frankly and without bitterness. {ONE}. {RBG}. {NOHALO}.",
  "He speaks quietly and openly." + E('one person') + LIPS + EYES + FROZEN)
P('G18a', "A bare, high audience hall with plain stone walls: on a low platform on the right sits a Roman governor, a clean-shaven man in a white toga with a purple border, his open hands lifted because he finds nothing; before him on the left stands {PAUL_OLD}, in chains, upright. {TWO}. {NOWRITE}. Medium-wide view.", 'I')
S('G19a', "{PAUL_OLD}, stands on the left with his hand on his heart and speaks; on the right, close to him, three {LEADERS}, sit and look up at him thoughtfully. {FOUR}: four men. {RBG}. Medium view.",
  "He speaks with his hand on his heart; the three listen without moving." + E('four men') + THEIR + FROZEN)
S('G20a', "Close view: the lifted right wrist of an old man in a plum-brown sleeve with an iron ring and a light iron chain, in soft daylight. {HANDS}: exactly one hand.",
  "The hand holds quite still; the chain swings a very little.")
S('G20b', "Close view of {PAUL_OLD}, looking down at the chain on his lifted wrist, then beyond it, with a quiet, unshaken hope in his eyes, his lips closed. {ONE}. {RBG}. {NOHALO}.",
  "He holds his wrist still and slowly lifts his eyes." + E('one person') + EYES + FROZEN)
S('G21a', "In {RROOM}: from among the {LEADERS}, on the bench has risen {SPOKES}; he opens both empty hands and answers calmly. The others sit on both sides of him. Medium view.",
  "The old man speaks calmly with open, empty hands; the seated men look at him." + LIPS + STAY + FROZEN)
P('G21b', "Seen past the shoulder of {PAUL_OLD}, from behind: four {LEADERS}, on a bench look at him openly, without hostility, one shaking his head a little because he has heard nothing. {RBG}. {GRAVE}. Exactly five men. Medium view.")
S('G22a', "Close view of {SPOKES}, attentive, reserved and curious, one hand in his beard. {ONE}. {RBG}.",
  "He speaks thoughtfully, his hand resting in his beard." + E('one person') + LIPS + EYES + FROZEN)
P('G22b', "On a street corner in {RSTREET}: five men and women of the city put their heads together and talk with frowning faces. Exactly five people. {GRAVE}. {NOWRITE}. Medium view.", 'I')
S('G23a', "In {RROOM}, crowded to the door with about twenty-five Jewish men and women, old and young, sitting on benches and on the floor: {PAUL_OLD}, stands in the middle, an open scroll whose written side is turned away from us in one hand, and explains; {GUARD}, leans at the wall. Bright morning light. {NOWRITE}. Wide view.",
  "He explains with one open hand; the people listen closely." + LIPS + STAY + FROZEN)
R(2823, 's03e02a', 'L37a'); R(2823, 's05e03d', 'A09c'); R(2823, 's08e07e', 'L46b'); R(2823, 's08e08a', 'A02b')
S('G23b', "The same crowded, plain room in the late evening by the light of two small clay lamps: {PAUL_OLD}, tired but still glowing with eagerness, bends forward on his stool to three {LEADERS}, close before him. {FOUR}: four men. {NOWRITE}. {NOHALO}. Medium view.",
  "He speaks eagerly and low; the three listen. The small flames stay small." + E('four men') + LIPS + EYES + FROZEN)
S('G24a', "Two men side by side on a bench, seen from the side: on the left a young, bearded man in a brown tasselled mantle, tears in his eyes, his hand on his heart, convinced; on the right an older man in a grey tasselled mantle, his arms folded, his face turned away, refusing. {TWO}. {RBG}.",
  "The young man breathes deeply, his hand on his heart; the older one looks away." + E('two men') + SHUT + FROZEN)
S('G25a', "In {RROOM}: the {LEADERS}, and other guests have stood up and argue with one another in two groups; some already go toward the door on the right. {PAUL_OLD}, stands on the left and lifts one hand for a last word. Lamplight. Wide view.",
  "The two groups talk with restrained gestures; he stands with lifted hand and speaks." + THEIR + STAY + FROZEN)
P('G25b', "Close view of {PAUL_OLD}, standing, one finger lifted, his eyes burning with sorrowful earnestness. {ONE}. Behind him only a plain wall in warm lamplight, out of focus. {NOHALO}.")
S('G26a', "Long ago in an old, plain, mud-brick street: a bearded prophet in a coarse, dark-brown cloak, seen from behind, stretches out both hands to a crowd of men and women who pass by with averted, indifferent faces. {NOHALO}. {NOWRITE}. Medium-wide view.",
  "The prophet stands with outstretched hands, seen from behind; the people have their faces turned away and stand still." + SHUT + STAY + FROZEN, 'I')
S('G27a', "Close view of a man of about fifty with a grey-brown beard who has pressed his hands over his ears and squeezed his eyes shut, his face hard. {ONE}. A dark, plain background.",
  "He stands quite still, his hands on his ears, his eyes shut." + E('one person') + SHUT + FROZEN, 'I')
P('G27b', "Dark, cracked, stone-hard earth, and through one single crack comes a small, fresh, green shoot with two leaves, touched by light. {NOPEOPLE}. {NOWRITE}. Close view.", 'I')
S('G28a', "Close view of {PAUL_OLD}, in warm lamplight, his face sorrowful and at the same time full of certainty, his eyes fixed far away. {ONE}. {RBG}. {NOHALO}.",
  "He speaks slowly and firmly." + E('one person') + LIPS + EYES + FROZEN)
S('G28b', "In {RSTREET}, in morning light: people of many nations stand together and listen to {ARIST}, who speaks to them on a doorstep: a dark-skinned African man in a blue robe, a fair, red-bearded man in a checked cloak, a Greek woman with pinned-up hair in a rose dress, a Roman workman in a grey tunic, an old slave woman in brown. Exactly six people. {NOWRITE}. Medium view.",
  "He speaks with one open hand; the five listen gladly." + E('six people') + THEIR + STAY + FROZEN, 'I')
S('G30a', "The open door of a plain house in {RSTREET}: {PAUL_OLD}, stands on the threshold and welcomes with both hands a young mother with a small child on her arm, an old man with a stick and a clean-shaven Roman workman; {GUARD}, stands behind him in the shade; {CHAIN}. Exactly six people. Medium view.",
  "He holds out both hands in welcome; the visitors stand before him, glad." + E('six people') + SHUT + FROZEN)
P('G30b', "{RSTREET}, seen from above in the blue hour before night; in one single upper room warm light shines out of an open door onto the steps, and small figures go up to it. {NOWRITE}. Wide view.", 'I')
S('G31a', "In {RROOM}: {PAUL_OLD}, sits among about twelve listeners of every age and nation, who sit close round him on stools and on the floor, and even {GUARD}, has bent forward and listens. {CHAIN}. {NOHALO}. Warm evening light. Medium-wide view.",
  "He speaks with one open hand; the listeners, and the soldier too, look at him." + LIPS + STAY + FROZEN)
R(2831, 's08e08b', 'A36a')
S('G31b', "Close view, from the chest up, of {PAUL_OLD}, speaking boldly and freely, his old face full of light-hearted joy, morning light on his forehead. {ONE}. {RBG}. {NOHALO}.",
  "He speaks boldly and joyfully." + E('one person') + LIPS + EYES + FROZEN)

NOTES = ["Text: Acts 27 and 28 complete as the BSB prints them, every word spoken, one beat per verse, cut from the BSB by program (pipeline/author.py). Acts 28:29 is not in the BSB main text (it stands only in a footnote there), so the narration goes from 28:28 to 28:30. Speakers: N narrator, PA Paul (also where he quotes the angel in 27:24 and Isaiah in 28:26-27), IS the islanders, LD the leaders of the Jews.",
 "Still ids: A = 27:1-12, B = 27:13-26, C = 27:27-38, D = 27:39-44, E = 28:1-10, F = 28:11-16, G = 28:17-31, then verse and letter; clips are V-<still id>. Pictures without a clip are held with a slow move at assembly. Tags: T from the text, I inferred.",
 "BORROWED ART (\"reuse\", ids R28<verse><letter>): the exodus, David, the cross, the open tomb and the risen Jesus for 28:23 and 28:31 come from s03e02a, s05e03d, s08e07e, s08e08a and s08e08b; run this script again after those units are banked (their takes are read from their selects) and pipeline/reuse.py before assembly.",
 "New sheets: REF-PAUL-OLD (Paul at about sixty, derived from REF-PAUL; the text gives no age and no looks, so both are I) and REF-JULIUS (this unit only). Luke, the 'we' of these chapters, is only a man seen from behind (block LUKE); Aristarchus (27:2) is described in words.",
 "27:4-8, 28:12-13 the route is shown in landscapes without names; no map carries writing. 27:12 the harbour Phoenix is the hope of the crew and is never reached. 27:17 Syrtis is their fear, not a place they reach.",
 "27:17 how the ship was undergirded and what exactly was lowered is disputed; ropes round the hull and a bundle on a rope follow the BSB wording ('undergird the ship', 'sea anchor').",
 "27:23 the angel is seen from behind only, without wings. 27:24 Caesar is a far, faceless figure; the text does not tell of the hearing itself, and the picture belongs to the promise. 27:42 the plan to kill the prisoners is spoken; no weapon is drawn.",
 "27:35 bread at sea: thanks, breaking and eating as written; no practice is argued for. 28:3-6 one viper, no wound shown. 28:8 fever is shown, dysentery is spoken only; no light comes from the hands.",
 "28:11 the Twin Brothers (Castor and Pollux in Greek belief) are only a carved figurehead with two heads. 28:12 the snow-covered volcano behind Syracuse is Etna (I, from geography).",
 "28:16, 28:20 the chain joins Paul to one soldier (I: the text names a soldier and a chain). 28:24-28: some believe and others do not; those who listen and those who refuse are dressed alike, and Paul and those who believe in 28:24 are Jews themselves.",
 "The film ends where Acts ends, with Paul teaching; his death is not told in Scripture and is not hinted at.",
 "Narration is not generated in this unit; shots are laid at assembly."]
STY = d['style'].replace('Judea and Galilee in the first century, two thousand years ago: where people are described they are Jewish people of that land', 'The Mediterranean Sea, Malta and Italy in the first century, two thousand years ago: where people are described they are people of that time and land')
assert 'Malta' in STY
finish(ID, "And So We Came to Rome", "Acts 27-28", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 27–28, complete.", "The imagery is artistic interpretation."], STY)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {(2700 if s['id'][0] in 'ABCD' else 2800) + int(s['id'][1:3]) for s in J['stills'] if not s['id'].startswith('REF')}
want = {2700 + v for v in range(1, 45)} | {2800 + v for v in range(1, 32) if v != 29}
assert have == want, (want - have, have - want); print(len(_reuse), 'borrowed pictures')
# longest hold: words per picture in each verse
pics = {}
for s in J['stills']:
    if not s['id'].startswith('REF'): k = (2700 if s['id'][0] in 'ABCD' else 2800) + int(s['id'][1:3]); pics[k] = pics.get(k, 0) + 1
for r in _reuse: pics[r['v']] = pics.get(r['v'], 0) + 1
for b in J['beats']:
    k = b['ref']['ch'] * 100 + b['ref']['v'][0]; w = sum(len(s['text'].split()) for s in b['segs'])
    if w / pics[k] > 26: print('thin:', k, w, 'words', pics[k], 'pictures')
