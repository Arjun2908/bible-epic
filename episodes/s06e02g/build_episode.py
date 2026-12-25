#!/usr/bin/env python3
"""Builds episodes/s06e02g/episode.json and layout.json (Jonah 1-4, complete). LITE unit. Run from the repo root.
motions.json (still id -> motion, written after the takes are chosen) says which pictures get a clip."""
import sys, json, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e02g'; j = L('s04e02e')
SHEET = "The plain warm-grey painted background fills the whole picture from edge to edge: no landscape, no sky, no other people anywhere"
JD = "Jonah son of Amittai, a tall, bony Israelite man of about fifty with sun-browned olive skin, a long, sharp, stubborn face with a high, furrowed forehead, bushy eyebrows, a big hooked nose and narrow dark-brown eyes, "
C = {
 'JONAH': {"name": "Jonah", "ref": "refs/REF-JONAH.jpg", "voice": "am_liam -1", "desc": JD + "a bald crown with a ring of unruly, wiry grey-black hair and a long, thin, pointed grey-black beard, wearing a knee-length tunic of rust-red wool with a rope belt, a cream mantle with broad dark-grey stripes, and leather sandals"},
 'JONAH_W': {"name": "Jonah after the sea", "ref": "refs/REF-JONAH-AFTER-FISH.jpg", "voice": "am_liam -1", "desc": JD + "a bald crown with a ring of unruly, wiry grey-black hair and a long, thin, pointed grey-black beard, all bleached paler by salt, wearing only a knee-length tunic of faded, torn, salt-stained rust-red wool with a rope belt, without a mantle, barefoot"},
 'CAPT': {"name": "the captain of the ship", "ref": "refs/REF-CAPTAIN-JOPPA.jpg", "voice": "bm_fable -1", "desc": "the captain of the ship, a broad, thick-necked Phoenician seaman of about fifty-five with leathery, sea-tanned skin, a square face with a flat nose and pale-grey eyes, short, curled iron-grey hair and a short, square iron-grey beard, a bronze ring in one ear, wearing a knee-length dark-blue wool tunic with a wide leather belt and a rolled dark-red cloth band round his head"},
 'KINGN': {"name": "the king of Nineveh", "ref": "refs/REF-KING-NINEVEH.jpg", "voice": "bm_lewis -1", "desc": "the king of Nineveh, a powerful, tall Assyrian man of about forty-five with light-brown skin, a heavy, commanding face with a strong curved nose and large, dark eyes, long black hair in rows of tight curls to his shoulders and a very long, square-cut black beard in rows of tight curls, wearing a tall, cone-shaped white felt cap with a gold band, and an ankle-length robe of deep crimson wool with long golden fringes wound slantwise round his body, and gold arm rings"},
 'SHIPT': {"name": "the ship bound for Tarshish", "ref": "refs/REF-SHIP-TARSHISH.jpg", "voice": "", "desc": "a round-bellied wooden Phoenician trading ship of about twenty paces, its hull of dark-brown planks, bow and stern both curving high up and both quite plain, one mast in the middle with one square, plain, ochre-brown sail, a low railing of woven branches along the deck, five plain oars on each side and one long steering oar at the stern; no figurehead, no eyes painted on the hull, no flags"},
 'FISH': {"name": "the great fish", "ref": "refs/REF-GREAT-FISH.jpg", "voice": "", "desc": "the great fish, an immense, ancient-looking fish many times longer than a ship, with a broad, blunt head, a huge, wide mouth without visible teeth, small, calm, dark eyes, thick, dull bronze-green and slate-grey scales as big as shields, ragged fins and a broad, upright tail fin; it is a scaly fish, not a whale, not a shark"},
 'TEMPLE_P': L('s05e06c')['characters']['TEMPLE_P'],
}
B = {k: j['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'NOWRITE', 'EMPTY', 'NOGORE', 'FORMLESS']}
B.update({
 "HILLG": "Behind there are only green Galilean hills with olive trees, out of focus: no buildings",
 "JOPPA": "the small harbour of Joppa: a plain stone quay below a rocky hill with low, flat-roofed houses of pale stone; no towers, no domes, no arches",
 "STORM": "a black, torn storm sky and huge, dark grey-green waves with white crests and flying spray",
 "DECKJ": "the wet, sloping timber deck of a wooden ship with a low railing of woven branches and thick, plain ropes; no cabin, no wheel, no iron",
 "HOLDJ": "the low, dark hold under the deck, between heavy curved ribs of the hull, sacks and big clay jars, lit by one weak clay oil lamp",
 "SAIL": "Phoenician sailors, lean, sea-tanned men with short, dark beards in soaked, knee-length tunics of brown, grey, ochre and dull green wool, barefoot, some with cloth bands round their heads",
 "CALM": "a completely calm sea, smooth as a mirror, under clearing clouds with a wide, soft, golden evening light",
 "DEEP": "deep under the sea, in dim blue-green water that grows black below",
 "BELLY": "inside the belly of the great fish: a low, wet, dark cavern of soft, ribbed, dark-red walls that shine faintly, with dark water on its floor and long strands of seaweed; there is no opening",
 "NINEVEH": "Nineveh: an immense Assyrian city on a wide, brown plain beside the river Tigris, ring upon ring of high tawny mud-brick walls with stepped battlements and square towers, a sea of flat roofs behind them; no domes, no pointed roofs, no minarets, no pyramids",
 "NSTREET": "a broad street of Nineveh between high, plain, tawny mud-brick walls and flat-roofed houses; no arches, no domes, no statues, no writing",
 "NINEV": "people of Nineveh: men with light-brown skin, curled black hair and curled black beards in ankle-length fringed robes of blue, crimson, ochre and white wool, and women in long, fringed, long-sleeved dresses with shawls over their hair",
 "SACKN": "people of Nineveh, men with curled black beards and women with loose hair, all in rough, shapeless, dark-brown sackcloth, barefoot",
 "NOBLES": "nobles of Nineveh, Assyrian men with curled black beards in ankle-length fringed robes of dark blue and ochre wool",
 "SHELTER": "a small, rough shelter of a few crooked poles and dry branches on a bare, stony rise",
 "PLANT": "a strong green climbing plant with leaves as broad as a shield on thick, juicy green stems",
 "EASTBG": "Behind there is only the bare, brown, stony plain, out of focus: no city, no buildings",
})
SP = {('JON', 1, 2): 'G', ('JON', 1, 6): 'CA', ('JON', 1, 7): 'SA', ('JON', 1, 8): 'SA', ('JON', 1, 9): 'JO', ('JON', 1, 10): 'SA', ('JON', 1, 11): 'SA', ('JON', 1, 12): 'JO', ('JON', 1, 14): 'SA',
      **{('JON', 2, v): 'JO' for v in range(2, 10)}, ('JON', 3, 2): 'G', ('JON', 3, 4): 'JO', **{('JON', 3, v): 'KI' for v in (7, 8, 9)},
      ('JON', 4, 2): 'JO', ('JON', 4, 3): 'JO', ('JON', 4, 4): 'G', ('JON', 4, 8): 'JO', ('JON', 4, 9): ['G', 'JO', 'JO'], ('JON', 4, 10): 'G', ('JON', 4, 11): 'G'}
beats([('JON', 1, 1, 17), ('JON', 2, 1, 10), ('JON', 3, 1, 10), ('JON', 4, 1, 11)], SP)
VO = {"G": "bm_george -2", "JO": "am_liam -1", "CA": "bm_fable -1", "SA": "am_echo", "KI": "bm_lewis -1"}
MOT = json.load(open(f'episodes/{ID}/motions.json')) if os.path.exists(f'episodes/{ID}/motions.json') else {}
ORDER = {}
def P(i, prompt, tag='T'): ORDER.setdefault(f"bjon{'ABCD'.index(i[0]) + 1}_{int(i[1:3]):02d}", []).append(i); S(i, prompt, MOT.get(i, ''), tag)

R2 = ": full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His whole head and his feet are in the picture. His hands are empty, his lips are closed. " + SHEET + "."
REF('REF-JONAH', "Character reference sheet of {JONAH}" + R2)
REF('REF-JONAH-AFTER-FISH', "Character reference sheet of the same man after days in the sea, {JONAH_W}" + R2, ['JONAH'])
REF('REF-CAPTAIN-JOPPA', "Character reference sheet of {CAPT}" + R2)
REF('REF-KING-NINEVEH', "Character reference sheet of {KINGN}" + R2)
REF('REF-SHIP-TARSHISH', "Reference painting of a ship, {SHIPT}: one single side view, the whole ship with its whole mast inside the picture, floating on calm grey water before a plain warm-grey background. {NOPEOPLE}. {NOWRITE}.")
REF('REF-GREAT-FISH', "Reference painting of an animal, {FISH}: one single full side view, the whole fish from its head on the left to its tail on the right inside the picture, before a plain, dim blue-grey background. One animal only. {NOPEOPLE}.")

# ===== A: chapter 1, the flight
P('A01a', "{JONAH}, sits mending a fishing basket before a low stone house in early light and has lifted his head: he hears a voice and freezes. {ONE}. {NOHALO}. {HILLG}. Medium view.", 'I')
P('A01b', "Close view of {JONAH}, listening, unwilling, soft golden light falling on one side of his face from outside the picture. {ONE}. {FORMLESS}. {NOHALO}. {HILLG}.")
P('A02a', "{EMPTY}. {NINEVEH}, seen from far away under a heavy, dark-red evening sky with smoke over its roofs. Very wide view.")
P('A02b', "In a street of high mud-brick walls at night two armed men with curled black beards drag a merchant's chest away while an old man is pushed to the ground beside it. {NOGORE}. {NOWRITE}. Medium-wide view.", 'I')
P('A03a', "Seen from behind and from the side: {JONAH}, a small bundle on his shoulder, hurries down a hill road toward a blue sea in the west, and looks back once over his shoulder with a hunted face. {ONE}. Wide view.")
P('A03b', "{JOPPA}. At the quay lies {SHIPT}, its sail rolled up; men carry jars aboard over a plank. {NOWRITE}. Wide view.")
P('A03c', "Close view: a bony hand lays small, rough, broken lumps of silver into the broad, leathery palm of a seaman. {HANDS}: exactly two hands. {NOWRITE}.")
P('A03d', "{JONAH}, seen from behind, walks up a plank onto the deck of a wooden ship, his mantle drawn over his head; beside the plank stands {CAPT}. {TWO}. Medium view.")
P('A03e', "{SHIPT}, under full sail glides out onto a wide, blue sea toward a golden western horizon, the coast small behind it. {NOWRITE}. Very wide view.")
P('A04a', "{EMPTY}. From a clear sky a dark, giant wall of storm cloud rushes low over a grey-green sea, tearing white foam off the waves. No ship. Very wide view.")
P('A04b', "{SHIPT}, its sail torn to rags, leans far over between {STORM}. {NOWRITE}. Wide view.")
P('A04c', "Close view of the dark planks and ribs of a wooden ship in a storm: a plank bends and splits, water sprays in through the seam. {NOPEOPLE}. {NOWRITE}.")
P('A05a', "On {DECKJ}, in the storm at night: five {SAIL}, cry out in fear with lifted hands, each looking to a different part of the sky. Exactly five men. {STORM}. Medium-wide view.")
P('A05b', "On {DECKJ}: four {SAIL}, heave big jars and sacks over the railing into {STORM}. {FOUR}. Medium-wide view.")
P('A05c', "In {HOLDJ}: {JONAH}, lies on his side on sacks, wrapped in his striped mantle, in deep sleep, his mouth closed. {ONE}. Medium view.")
P('A06a', "In {HOLDJ}: {CAPT}, dripping wet, bends down on the left over {JONAH}, who lies on sacks on the right and wakes up, and shakes him by the shoulder. {TWO}. Medium view.")
P('A06b', "Close view of {CAPT}, water running down his face, shouting in despair and anger in lamplight. {ONE}. Dark ribs of a ship's hull behind him. {NOHALO}.")
P('A07a', "By the swinging light of one clay oil lamp five wet {SAIL}, crouch in a ring on the timber floor around a small clay bowl and stare into it. Exactly five men. Medium view from above.")
P('A07b', "Close view: a wet hand lifts one small, plain, flat, dark pebble out of a clay bowl in lamplight; other pebbles in the bowl are pale. {HANDS}. {NOWRITE}.")
P('A07c', "{JONAH}, stands alone against the mast of a ship at night, pale, his eyes lowered; from both sides the arms of sailors point at him. {ONE} is seen with his face. Medium view.")
P('A08a', "On {DECKJ}, in the rain: {SAIL}, press round {JONAH}, in the middle, and question him all at once with wild gestures. Exactly six people. Medium view.")
P('A09a', "Close view of {JONAH}, rain on his face, who lifts his head and confesses who he is. {ONE}. {NOHALO}. Dark storm sky behind him.")
P('A09b', "{EMPTY}. A mighty, dark sea breaks on a steep, rocky coast under a torn sky in which, high above, one place opens into clear, golden light. {FORMLESS}. Very wide view.")
P('A10a', "On a wet deck three {SAIL}, shrink back in horror from {JONAH}, who stands on the right with bowed head and open, empty hands. {FOUR}. Medium view.")
P('A11a', "{SHIPT}, tiny, its mast bare, hangs on the slope of one gigantic, black wave under lightning. {NOWRITE}. Very wide view.")
P('A12a', "On {DECKJ}: {JONAH}, stands upright before {CAPT}, and points with a calm, outstretched arm to the raging sea. {TWO}. {STORM}. Medium view.")
P('A12b', "Close view of {JONAH}, quiet in the middle of the storm, his eyes shut, ready. {ONE}. {NOHALO}. Dark spray behind him.")
P('A13a', "Inside a wooden ship in the storm: six {SAIL}, sit in two rows on benches and pull with all their strength at long oars, their faces twisted with effort, water pouring over them. Exactly six men. Medium-wide view.")
P('A13b', "Between {STORM}, far away for a moment, a thin, dark strip of coast; in front, small, {SHIPT}, its oars out, its mast bare, is thrown back by the waves. {NOWRITE}. Very wide view.")
P('A14a', "On {DECKJ}: {CAPT}, and four {SAIL}, kneel in the streaming rain and lift their hands to heaven, pleading. Exactly five men. {NOHALO}. Medium-wide view.")
P('A15a', "At the railing of a ship in the storm three {SAIL}, have lifted {JONAH}, who is fully dressed and lets it happen without a struggle, over the woven railing; the black sea below. {FOUR}. Medium view, from the side.")
P('A15b', "Seen from high above: a man in a rust-red tunic falls with spread arms toward a black, foaming sea beside the dark hull of a wooden ship. {ONE}. {NOGORE}. Wide view.")
P('A15c', "{EMPTY}. {CALM}. No ship. The last ring of a wave runs out over the water. Very wide view.")
P('A16a', "{SHIPT}, its mast bare and its railing broken, lies motionless on {CALM}; on its deck, small, men kneel round a little fire on a flat stone. {NOWRITE}. Wide view.")
P('A16b', "Close view of {CAPT}, on his knees, both hands on his breast, tears in his beard, looking over the quiet golden sea with awe. {ONE}. {NOHALO}.")
P('A17a', "Seen from under the water: high above, the light surface with the small dark hull of a ship, and out of the blackness below rises {FISH}, toward a tiny sinking man in a rust-red tunic. {ONE}. Very wide view.")
P('A17b', "{DEEP}: {FISH}, seen from the side, its huge mouth open wide before a tiny man in a rust-red tunic, who floats before it like a leaf. {ONE}. {NOGORE}. Very wide view.")
P('A17c', "{DEEP}: {FISH}, its mouth closed, swims slowly away over black ravines of the sea floor. {NOPEOPLE}. Very wide view.")

# ===== B: chapter 2, the prayer
P('B01a', "In {BELLY}: {JONAH_W}, kneels up to his waist in dark water, bent, in almost complete darkness, his hands clasped before his face. {ONE}. {NOHALO}. Medium view.")
P('B02a', "Close view of {JONAH_W}, in nearly total darkness, his wet face lifted, his eyes wide open, whispering. {ONE}. {NOHALO}. Dark, wet, dark-red wall behind him.")
P('B02b', "{EMPTY}. A black, bottomless pit seen straight from above, and at the very edge one thin line of golden light. {FORMLESS}. Wide view.", 'I')
P('B03a', "{DEEP}: a man in a rust-red tunic sinks slowly on his back with spread arms, silver bubbles rising from him to the far, bright surface. {ONE}. Wide view from the side.")
P('B03b', "Seen from under the surface: enormous waves roll over us, foam and silver light above, darkness below. {EMPTY}. No ship. Very wide view.")
P('B04a', "Close view under water of {JONAH_W}, sinking, who turns his face upward once more toward a faint, far, golden light on the surface. {ONE}. {FORMLESS}. {NOHALO}.")
P('B05a', "Close view under water: long, brown-green seaweed winds round the head and shoulders of {JONAH_W}, whose eyes are closed. {ONE}. {NOGORE}.")
P('B06a', "{EMPTY}. {DEEP}: the black feet of mountains stand on the floor of the sea like giant roots, side by side like the bars of a gate. Very wide view.")
P('B06b', "{DEEP}: far down among black rocks a tiny man in a rust-red tunic, and round him a soft, golden light that reaches down to him from above and bears him up. {ONE}. {FORMLESS}. {NOHALO}. Very wide view.")
P('B07a', "Painted as a vision in soft golden haze: {TEMPLE_P}, seen from far away on its hill in the morning. {NOPEOPLE}. {NOWRITE}. Very wide view.")
P('B08a', "{NOPEOPLE}. On the dark sea floor lie three small, crude bronze and stone idols, a bull and two stiff, bearded standing figures with pointed caps, half sunk in mud, seaweed growing over them. {NOWRITE}. Medium view.", 'I')
P('B09a', "In {BELLY}: {JONAH_W}, stands upright in the dark water, lifts both hands high and sings aloud, his face full of light and thanks. {ONE}. {NOHALO}. Medium view.")
P('B09b', "Close view of {JONAH_W}, tears and a first smile on his face in the darkness. {ONE}. {NOHALO}. Dark, wet, dark-red wall behind him.")
P('B10a', "At first light {FISH}, has pushed its huge head onto a flat, sandy shore, its mouth wide open, and out on a rush of foaming water slides a tiny man in a rust-red tunic onto the sand. {ONE}. {NOGORE}. Wide view.")
P('B10b', "{JONAH_W}, lies on his stomach on wet sand at the edge of the sea in the morning sun, digs his fingers into the sand and lifts his head. {ONE}. Medium view.")

# ===== C: chapter 3, Nineveh
P('C01a', "{JONAH_W}, sits on a rock at the shore wringing out his sleeve, and has lifted his head: he hears the voice again; soft golden light on his face. {ONE}. {FORMLESS}. {NOHALO}. Medium view.")
P('C02a', "Seen from behind: {JONAH_W}, stands on a shore with his face to the east, where far beyond the hills a golden dawn begins. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('C03a', "{JONAH_W}, a rough wooden staff in his hand, walks alone and firmly over a wide, brown plain, seen from the side. {ONE}. {NOHALO}. No buildings. Wide view.")
P('C03b', "Seen from behind: {JONAH_W}, tiny, stands before {NINEVEH}, whose walls run from one edge of the picture to the other. {ONE}. {NOWRITE}. Very wide view.")
P('C03c', "Seen from high above in clear noon light: {NINEVEH}, its streets, squares, canals and gardens without end to the horizon. {NOWRITE}. Very wide view.")
P('C04a', "In {NSTREET}: {JONAH_W}, stands on a low step and calls out with one arm raised; {NINEV}, stop round him and stare. Medium-wide view.")
P('C04b', "Close view of {JONAH_W}, calling out, hard and earnest, one hand lifted. {ONE}. {NOHALO}. Plain tawny mud-brick wall behind him.")
P('C04c', "Close view of a proud, richly dressed Assyrian merchant with a curled black beard and gold earrings, whose smile dies as he listens. {ONE}. Plain tawny mud-brick wall behind him.", 'I')
P('C05a', "In {NSTREET}: {NINEV}, fall on their knees one after the other, hide their faces and tear their fringed robes. {GRAVE}. {NOGORE}. Medium-wide view.")
P('C05b', "On the steps of a house a rich woman of about forty takes off her golden necklace and lays it down; beside her a poor porter hands her a dark-brown sackcloth like his own. {TWO}. {GRAVE}. Medium view.", 'I')
P('C05c', "{NSTREET}, full to the far end with {SACKN}, kneeling side by side, old and young. {GRAVE}. Very wide view.")
P('C06a', "In a high, dim hall with plain mud-brick walls {KINGN}, sits on a high-backed wooden throne on a low platform, and a breathless messenger in a brown tunic kneels before him and reports. {TWO}. {NOWRITE}. No statues. Medium-wide view.")
P('C06b', "{KINGN}, stands before his throne and lets his crimson robe with golden fringes slide from his shoulders to the floor; under it he wears a long, plain white tunic to the ankles. {ONE}. {NOWRITE}. Medium view.")
P('C06c', "{KINGN}, but without cap, gold and robe, his long curled black hair loose, in rough dark-brown sackcloth, sits on the ground in a heap of grey ashes, his head bowed. {ONE}. The empty throne stands behind him in shadow. {GRAVE}. Medium view.")
P('C07a', "On the steps of a palace of plain mud brick a herald in dark-brown sackcloth calls out with both hands at his mouth to a silent crowd of {SACKN}. {GRAVE}. {NOWRITE}. Medium-wide view.")
P('C07b', "{NOPEOPLE}. Close view of an empty clay bowl and a jug turned upside down on a mat, and beside them a full manger from which no animal eats; two cows stand quietly behind it. {NOWRITE}. Medium view.")
P('C08a', "In {NSTREET}: cows, donkeys, sheep and goats stand with coarse dark-brown sackcloth laid over their backs, held by {SACKN}. {GRAVE}. Medium-wide view.")
P('C08b', "Close view: a scarred, strong hand opens and lets a bronze dagger fall onto a heap of daggers and stolen silver cups on the ground. {HANDS}: exactly one hand. {NOGORE}. {NOWRITE}.")
P('C09a', "Night over a dark square: {KINGN}, but without cap and gold, his hair loose, in rough dark-brown sackcloth, kneels in front of a vast crowd of {SACKN}; all have lifted their hands to a black sky. {GRAVE}. {NOHALO}. Very wide view.")
P('C10a', "{EMPTY}. Over {NINEVEH}, at daybreak, a huge black storm wall draws off and dissolves, and soft golden light falls over all the roofs. {FORMLESS}. Very wide view.")
P('C10b', "In a street at dawn a mother in dark-brown sackcloth holds her small child close and looks up at a clearing sky, unbelieving, tears on her face. {TWO}. {NOHALO}. Medium-close view.", 'I')

# ===== D: chapter 4, the anger and the question
P('D01a', "{JONAH_W}, stands with folded arms and a dark, furious face on the side of a street, while behind him, out of focus, people in sackcloth embrace one another with joy. Medium view.")
P('D02a', "{JONAH_W}, alone between two high mud-brick walls, prays angrily with both fists before his chest and his face lifted. {ONE}. {NOHALO}. Medium view.")
P('D02b', "Close view of {JONAH_W}, bitter, reproachful, his eyes wet with anger. {ONE}. {NOHALO}. Plain tawny mud-brick wall behind him.")
P('D02c', "Painted as a memory in soft golden light: over a wide green land the clouds part, and a mild, warm light like a blessing falls on fields, houses and tiny people. {FORMLESS}. Very wide view.", 'I')
P('D03a', "{JONAH_W}, has let himself fall to the ground against a mud-brick wall, his head hanging, his hands open and limp on his knees. {ONE}. {GRAVE}. Medium view.")
P('D04a', "{JONAH_W}, seen from the side, very small at the foot of a high, bare wall, and over the wall a wide, quiet, golden light. {ONE}. {FORMLESS}. {NOHALO}. Wide view.")
P('D05a', "East of the city on a stony rise {JONAH_W}, ties dry branches onto crooked poles and builds {SHELTER}; far behind him in the west lie the walls of {NINEVEH}. {ONE}. Wide view.")
P('D05b', "Seen from behind: {JONAH_W}, sits in the thin shade of {SHELTER}, his arms round his knees, and watches the great walled city in the plain. {ONE}. {NOWRITE}. Wide view.")
P('D06a', "Close view at night: out of dry, stony ground beside a crooked pole a thick green shoot with broad young leaves winds upward, dew on it in moonlight. {NOPEOPLE}.")
P('D06b', "{PLANT}, covers all of {SHELTER}, with cool green shade, and under it lies {JONAH_W}, on his back, his hands behind his head, smiling with deep pleasure. {ONE}. Medium-wide view.")
P('D06c', "Close view of {JONAH_W}, who strokes one of the broad green leaves with his hand and smiles. {ONE}. Green light on his face.", 'I')
P('D07a', "Very close view at dawn: one small, pale-green worm gnaws at the thick green stem of a plant just above the ground. {NOPEOPLE}. Exactly one worm.")
P('D07b', "{NOPEOPLE}. {SHELTER}, on which hang only brown, dry, shrivelled leaves and limp stems, in the first light. Medium view.")
P('D08a', "{JONAH_W}, crouches under a bare frame of crooked poles in a howling, yellow-brown dust wind under a white-hot sun, his arm over his bald head. {ONE}. Wide view.")
P('D08b', "Close view of {JONAH_W}, his skin burnt red, his lips cracked, his eyes half shut, fainting in glaring sunlight. {ONE}. {NOHALO}. {EASTBG}.")
P('D09a', "{JONAH_W}, holds up the withered stem with its dry leaves in his fist and cries out in anger toward the sky. {ONE}. {NOHALO}. {EASTBG}. Medium view.")
P('D10a', "Close view: bony hands hold one brown, dry leaf that crumbles between the fingers into dust. {HANDS}: exactly two hands.")
P('D11a', "Seen from behind, large in the foreground at the left edge: the bald head and shoulders of {JONAH_W}, and before him in soft evening light {NINEVEH}, with thousands of small lights in its windows. {ONE}. Very wide view.")
P('D11b', "In a street of high mud-brick walls five small Assyrian children in little tunics play, laugh and hold up their hands, unable to tell which is right and which is left. Exactly five children. {NOWRITE}. Medium view.")
P('D11c', "Seen from above: {NSTREET}, full of living people of all ages, tiny, in the evening sun, women with children, old men, porters, bakers. {NOWRITE}. Very wide view.")
P('D11d', "{NOPEOPLE}. In evening light a great herd of cattle drinks at a wide river before a long tawny city wall. No writing. Wide view.")
P('D11e', "Close view of the face of {JONAH_W}, evening light on it, silent, his lips closed, no longer angry, not yet at peace, thinking. {ONE}. {NOHALO}. {EASTBG}.", 'I')

NOTES = [
 "LITE unit. Text: Jonah 1-4 complete, one beat per verse, cut from the BSB by program; nothing is left out. 2 Chronicles 21-25, named beside this unit in the spine, is not told here: it belongs beside 2 Kings 8-14.",
 "Speakers: N narrator, G the LORD, JO Jonah, CA the captain (1:6), SA the sailors, KI the king's decree (3:7-9).",
 "The great fish (1:17) is painted as a fish, neither a whale nor a shark: the text names no kind. God is voice and formless light only. Lots: marked pebbles in a bowl (I). The belly of the fish is dark; the prayer is pictured by its own words (deep, breakers, seaweed, roots of the mountains, temple).",
 "2:10: the text does not name the shore; no place is shown. Jonah's bleached hair and torn tunic afterwards are I. Nineveh is an Assyrian mud-brick city without statues; the king is not named by the text and not named here. 3:8: the animals wear sackcloth as the decree says.",
 "4:6: the plant is painted as a climbing plant with very broad leaves; its kind is disputed. 4:11 is a question without an answer in the text, and the film ends on Jonah's silent face: he does not smile and does not repent, because nothing is told.",
 "Sheets: JONAH, JONAH_W (after the fish), CAPT, KINGN, SHIPT, FISH; the temple in the vision (2:7) is REF-TEMPLE-PILLARS of s05e06c. Matthew 12:39-41 and Luke 11:29-32 speak of this story.",
 "Still ids: A-D = chapters 1-4, then verse and letter; layout.json is written by the build script.",
]
style = j['style'].replace('The land of Canaan in the time of the judges, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time', 'The eastern Mediterranean and Assyria in the eighth century BC: where people are described they are people of that time and land').replace('olive and cream', 'olive and deep blue')
assert 'eighth century' in style
finish(ID, "Should I Not Care About Nineveh?", "Jonah 1-4", C, B, VO, NOTES, ["Every spoken word is Scripture: the Book of Jonah, complete.", "The imagery is artistic interpretation."], style, takes=2)
have = {x['id'] for x in author._beats}; assert set(ORDER) == have, set(ORDER) ^ have
J = lambda n: json.load(open(f'episodes/{ID}/{n}')); SKIP = ['B02a', 'B09b', 'D06c']      # not painted yet: left out of the film until their takes are in selects.json
CYC = [['slow push-in', 'pan'], ['pan left', 'pull back'], ['pull back', 'slow push-in'], ['pan', 'slow push-in'], ['slow push-in', 'pan left']]
MV = {i: CYC[n % 5] for n, i in enumerate(i for o in ORDER.values() for i in o)}      # camera moves wherever a picture has no clip
cut = json.load(open(f'episodes/{ID}/cuts.json')) if os.path.exists(f'episodes/{ID}/cuts.json') else {}
json.dump({"letters": {}, "beat_of": {i: k for k, o in ORDER.items() for i in o}, "min_shot": 2.8, "max": 6, "motion": MV, "skip": [i for i in SKIP if i not in J('selects.json')], "cut": cut, "cues": {"tension": ["A04a", "A15a"], "swell": ["B09a", "B10b"], "strike": "A15b", "resolve": "C10a"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
