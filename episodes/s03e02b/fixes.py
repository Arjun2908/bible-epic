# clip retakes: V-<id> is replaced by V-<id>r (the rejected mp4 stays in the release zips)
FROZEN = " Everything else in the picture is a still painting and stays exactly as it is painted."
RE = {
 'L09b': "Only two things move: the old man's lips murmur quietly and his chest rises and falls. He keeps his fingertips on his forehead and his eyes closed. The low sun stays the same small dim disc: no rays, no beams, no star shape, no flare, and the light does not change." + FROZEN,
 'L17b': "The soldiers stand still and stare ahead and breathe; every spear stays upright. The sea is calm and flat: no wave breaks, no foam, no spray, no splash." + FROZEN,
 'M01a': "There is no wind at all. Only the old man's chest rises and falls and he bows his head a little lower. His clothes and his mantle do not move: the mantle keeps exactly the same outline as in the painting. The cloud behind him stays as it is painted.",
 'M05b': "The king speaks two or three low, angry words and looks from one man to the next. The three men stand still with their hands held out and look at him; their heads do not shake and their long hair hangs still. Exactly four people." + LIPS,
 'M05c': "Nothing in the brickyard moves. Only the light on the clouds shifts very slightly. No straw, no leaf and no object flies or lies anew on the ground." + FROZEN,
 'M21c': "The two dark ridges of water on either side of the furrow slowly draw a little apart and the furrow between them grows a little wider and deeper. The water stays dark, thick oil paint: no white foam, no spray, no breaking waves, no splashes.",
 'M24a': "Only the fire inside the pillar moves softly, slowly rising. The two walls of water stand like solid walls of dark glass: their tops do not curl, do not lean, do not break and carry no foam." + FROZEN,
 'M24b': "The soldiers keep their arms over their eyes and sway back a little; every spear stays upright in the hand that holds it. The horses toss their heads. The ground stays dry sand: no water, no splashes, no spray.",
 'M25b': "The two men behind lean and push with all their strength, but the chariot stays stuck in the same place. The ground is dry sand: no water on it, no splashes, no spray, no foam. The wall of water behind stands still like dark glass.",
 'M25c': "The officer breathes fast, keeps his arm pointing and calls out one word; the horses toss their heads on the spot and no one steps down. Exactly the same men. The walls of water stand still like dark glass: no streams, no drops and no splashes run down them." + LIPS,
 'M27b': "The two walls of dark water slowly bend toward each other over the sand and sink inward, heavy and slow. The water keeps its deep, dark blue-green colour and thick brush strokes: it does not turn bright turquoise, no photographic surf, no splashes in the air. The camera is far away and no water comes near the lens.",
 'M27c': "The great wave stands high and rolls slowly forward, dark and heavy, in thick brush strokes: it does not turn turquoise or photographic. The tiny chariots and men hurry away from the wave, toward the front left of the picture, and stay small. The wave does not reach them.",
 'M28a': "The dark water heaves slowly and heavily up and down. The waves stay as low as they are painted: no new tall wave rises, none curls or breaks, no bright turquoise, no spray in the air.",
 'M23b': "The horses gallop on the spot and the wheels turn; the camera moves back before them so that the chariot stays the same size. The two walls of water stand still like dark glass. No water on the sand, no splashes.",
 'M26a': "The old man stands and listens, his face lifted a little; behind him the people walk slowly toward us between the walls of water. The walls of water stand still like dark glass; no water comes over the sand." + CAPE,
}
NEWSTILL = {
 'M23b': "Seen from the front, one light two-wheeled Egyptian chariot of painted wood, drawn by two brown horses in plain leather harness, comes at a gallop over dry sand; two Egyptian men stand in it, both clean-shaven and bareheaded, with reddish-brown skin and short black hair, in white linen tunics with short sleeves that cover the chest. More chariots with men dressed the same come close behind. They drive between {WALLS}. Dim grey light before dawn. Nobody has a beard, a turban or a red cloak. {NOROME}. {NOBLOOD}. Medium-wide view.",
 'M26a': "{MOSES}, stands on the shore at the first grey light, {STAFF}, in his hand, and lifts his face to listen; behind him the sea is still divided, and the last {HEBREWS}, walk toward us out of the way of dry sand between {WALLS}. The sand is dry; there are no waves on the shore. {FORMLESS}. He is the only man with a grey mantle. No soldiers. Medium view.",
}
for s in stills:
    if s['id'] in NEWSTILL: s['prompt'] = NEWSTILL[s['id']]
for c in clips:
    if c['from'] in RE: c['id'] += 'r'; c['prompt'] = "Animate this painting. " + RE[c['from']] + ST + T
RE2 = {
 'M21c': "The long furrow in the middle of the water stays exactly where it is, as deep and as clear from beginning to end as it is painted, and the two ridges beside it stay standing. Only small dark ripples run along the ridges away from us." + FROZEN,
 'M27c': "Only the tiny chariots, horses and men move: they hurry forward along the sand and stay tiny. The great wave behind them is a still painting: it stands exactly as it is painted, with the same shape, the same dark colours and the same brush strokes." + FROZEN,
}
for c in clips:
    if c['from'] in RE2: c['id'] += '2'; c['prompt'] = "Animate this painting. " + RE2[c['from']] + ST + T
NOTES.append("Clips to cut short at assembly: V-M27br is good to about 4 s (then the water turns bright turquoise), V-M17b to about 4.5 s (then the horses turn to face us). Rejected first takes stay in the release zips: use only the clips listed here.")
