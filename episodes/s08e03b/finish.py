#!/usr/bin/env python3
"""Second pass on episode.json (run once from the repo root): chosen takes, two reworded stills, hardened clip prompts."""
import json, sys
P = 'episodes/s08e03b/episode.json'; e = json.load(open(P, encoding='utf-8'))
sel = dict(L12b=3, L13a=2, L13b=1, L14b=2, L14c=2, L15b=2, L16a=1, L16b=1, M01a=3, M01b=1, M02a=1, M03a=1, M03b=3, M04a=1, M05a=2, M06a=1,
 M07a=2, M08a=1, M09a=1, M10a=2, M10b=2, M11a=3, M11b=3, M12a=3, M12b=1, M13a=2, M13b=2, M13c=2, M14a=2, M14b=1, M15a=2, M15b=2, M16a=1, M16b=3,
 M17a=1, M17b=2, M18a=2, M18b=1, M19a=3, M19b=2, M19c=3, M20a=1, M20b=2, M38a=2, M39a=1, M39b=3, M40a=3, M41a=1, M41b=2, M42a=1, M42b=1, M43a=1,
 M44a=1, M44b=2, M44c=3, M45a=2, M45b=1, M46a=1, M46b=2, M47a=2, M47b=1, M48a=2, N01a=2, N01b=3, N01c=3, N02a=1, N02b=1, N02c=1, N03a=3, N03b=2,
 N04a=3, N04b=1, N04c=2)
e['selects'].update(sel)
END = (' Everything else in the picture is a still painting and stays exactly as it is painted, the sky too. Camera holds perfectly steady: no zoom, no push-in, no pull-back. '
       'Keep the oil-painting look, the same faces, the same clothes and the same colours. No one new enters and no new thing appears.')
MOVE = {
'L12a': 'We see only the man\'s back the whole time: he climbs a few slow steps further up the hill, away from us, and never turns his head. The glow in the sky stays exactly as it is: no sun disc, no rays.',
'L12b': 'He kneels and prays: his chest rises and falls slowly and his lips barely move. His open hands stay empty and where they are. Every star stays exactly where it is, no streak, line or trail of light crosses the sky.',
'L13a': 'The man in the cream mantle stands and holds out his arm; only his fingers beckon once. The nearest people take a few slow steps on the spot and stay behind him, no one passes him. His mantle hangs still. No smoke, no dust.',
'L13b': 'Only the man in the middle moves: he slowly turns his head a little to one side. The twelve men in the row stand like a painting: exactly six on the left and exactly six on the right from the first moment to the last, no one takes a step.',
'L14a': 'The two men breathe slowly and look ahead with closed lips; the broad one draws a deep breath. They do not smile, no teeth show, and no one looks into the camera.',
'L14b': 'Only the younger man moves: his eyes glance to the older man and back. Both keep their lips closed and stay grave.',
'L14c': 'The man on the left breathes and blinks and his lips stay closed. The man on the right stands quite still and we see only the back of his head the whole time: he never turns.',
'L15a': 'The two men breathe slowly; the man on the right draws his brows together, thinking. Their lips stay closed.',
'L15b': 'The small man lowers his eyes for a moment; the lean man looks straight ahead, breathing deeply. Their lips stay closed.',
'L16a': 'He breathes deeply, moved, and his folded hands stay together. His face stays dry and his lips stay closed.',
'L16b': 'He stands quite still like a portrait, breathing and blinking, his lips closed. The tree and its leaves do not move.',
'M01a': 'The man on the rise stands still with his back to us and never turns his head. The people in front of him walk slowly toward him and stay below the rise. The lake is a flat painted surface.',
'M01b': 'The seated man looks slowly from one side to the other. The men on the grass sit still, seen from behind; not one of them stands up or turns.',
'M02a': 'He speaks quietly, his lips barely part and no teeth show, and he turns his open, empty hand a little. He stays seated. His mantle hangs still.',
'M03a': 'He speaks quietly, his lips barely part: his mouth never opens wide and no teeth show. His eyes stay warm, dark and steady.',
'M03b': 'Only the man in the patched tunic moves: he breathes slowly and his eyes widen a little. He keeps his head as it is painted. The crowd behind him sits still.',
'M04a': 'The younger woman\'s arm draws the widow a very little closer; both keep their eyes lowered. Their faces stay dry. They are sorrowful and do not smile.',
'M05a': 'Only the old man\'s head moves: he slowly bows it a little lower over the soil in his hand. The soil, the sun and the field are a still painting: nothing falls faster, nothing piles up and the sun does not grow.',
'M06a': 'He drinks slowly from his cupped hands with small swallows, his eyes closed. The water in the pool is flat and dark: no splash, no rings, no white ropes of water.',
'M07a': 'The kneeling man holds the cup steady at the sick man\'s lips to the end; the old man takes small sips and his eyes close. Nothing spills. Only one cup.',
'M08a': 'She breathes and blinks and the corners of her closed lips rise a very little. The light on her face does not change and her eyes keep their dark brown colour.',
'M09a': 'The two younger men stand still, their right hands stay clasped under the old man\'s hands from the first moment to the last; they slowly lower their angry eyes. No one steps and no hand lets go.',
'M10a': 'The man in the torn tunic takes two slow steps forward with his head up and his hands empty; the two men behind him stop in the gateway and let go of him. No dust.',
'M10b': 'The people walk slowly on along the path away from us, small steps, the same people in the same order. The sun stays exactly as it is painted: no rays, it does not grow. No dust.',
'M11a': 'The man on the stone speaks quietly, his lips barely part, and looks slowly from one side to the other. The men on the grass sit still, seen from behind; no one turns or picks anything up.',
'M11b': 'The young woman takes two slow steps with her eyes lowered; she does not look back. The three in the doorway stay in the doorway, laughing quietly, and touch no one.',
'M12a': 'The two men listen side by side with glad faces; the broad one breathes in and nods once. No one looks into the camera.',
'M12b': 'The old man breathes and stands firm, his bound wrists stay bound and his head stays as it is painted. The dark figure on the throne is part of the still painting and does not move at all.',
'M13a': 'The fingers rub gently together and only a few small grains of salt fall into the pot. No smoke, no steam and no glow.',
'M13b': 'Both hands stay where they are; the upper fingers rub slowly and a little dull grey powder sifts down. The lower hand never moves and the pile does not grow. No glow, no sparkle.',
'M13c': 'The feet press slowly on the grey salt; one foot lifts a little and sets down again in the same place. No faces are ever seen, no dust, no splash.',
'M14a': 'He speaks with quiet joy, his lips barely part, and nods once. His open hand stays empty and stays where it is.',
'M14b': 'A still life: only a few of the tiny golden lights flicker very faintly and stay the same size. No smoke, no fire and no new light appears.',
'M15a': 'The two hands hold the basket and lower it a very little toward the lamp and stop. The flame stays small, upright and the same size, and nothing catches fire.',
'M15b': 'The small flame flickers gently and stays the same size. The four people sit still and look at it, breathing; exactly two adults and two children to the end.',
'M16a': 'The man and the woman hold the bread and the pot out toward the old couple; the old woman bows her head a little in thanks. The bread stays in the basket and the pot stays in the woman\'s hands. Exactly four people.',
'M16b': 'A still life: only the grass and flowers in the foreground stir very slightly. The light and the sun stay exactly as they are painted: no rays, no beams.',
'M17a': 'He holds his hand up flat and shakes his head once slowly, then keeps still. His lips barely part. He stays seated. His mantle hangs still.',
'M17b': 'A still life: nothing moves; only the daylight in the room grows very slightly softer. The scroll does not roll, turn or change, and its faint marks stay as they are.',
'M18a': 'The hand with the reed pen hovers and sinks a very little until the tip almost touches the sheet, then stays. The sheet stays empty: no writing and no ink appears. The other hand lies still.',
'M18b': 'A still life: nothing moves; only the evening light grows very slightly softer. The clouds hang still and the lake is a flat painted surface.',
'M19a': 'The seated man speaks quietly and lets his open hand sink a little; he does not look at the scroll. The two boys sit still and listen; one blinks. The scroll does not move.',
'M19b': 'The man and the two boys hold the bundle together and raise it a very little; the old woman nods once. No one lets go and no one steps.',
'M19c': 'He speaks quietly, his lips barely part, and his empty hand stays stretched out toward the sky. His mantle hangs still.',
'M20a': 'Only the man on the stone moves: he speaks gravely, his lips barely part. The crowd sits quite still, seen from behind; not one of them turns, bows or stands up.',
'M20b': 'The three men stand and listen with closed lips; only the man in the middle moves: he lowers his eyes to the ground. Their robes hang still.',
'M38a': 'The two standing men keep pointing at each other and their empty hands shake a little with anger; the three old men sit still and look on gravely. No one steps, exactly five men.',
'M39a': 'He speaks calmly and firmly, his lips barely part: his mouth never opens wide and no teeth show. His dark eyes stay steady.',
'M39b': 'The man in brown stands still with his arms hanging at his sides and slowly turns his face a little further toward us. The man in the dark mantle keeps his hand low and still and touches no one. A clear gap stays between them. No one speaks.',
'M40a': 'The man in cream on the left holds the folded brown cloak out a little further; the man in blue on the right only looks down at it, astonished. Each man keeps what he holds to the end.',
'M41a': 'The soldier keeps his arm stretched out, pointing down the road. The villager settles the pack on his back and breathes heavily, standing on the same spot. The sword stays in its sheath and the helmet does not change.',
'M41b': 'The two men walk slowly toward us with small steps and stay the same distance away; the soldier turns his head a little to look at the villager. The helmet, the sword in its sheath and the blank stone do not change.',
'M42a': 'The standing man lays the bread in the old man\'s open hands and draws his own hands back empty; the seated old man holds the bread at the end. Exactly one loaf.',
'M42b': 'The upper hand lets the few coins rest in the worn palm; the worn fingers close slowly over them. No coin falls and no new coin appears.',
'M43a': 'The two men at the wall talk quietly with closed smiles; one glances sideways at the man on the road. The man on the road takes only a few slow steps and stays small and far away.',
'M44a': 'He speaks softly, his lips barely part: his mouth never opens wide and no teeth show. His eyes stay steady, dark and warm.',
'M44b': 'The kneeling man slowly draws the linen strip tight round the foot; the seated man lowers his eyes, ashamed. The linen stays clean and white.',
'M44c': 'Her lips move very slightly in silent prayer, her head stays bowed and her hands stay together. The small flame flickers gently and stays the same size.',
'M45a': 'A still life: the two farmers bend a very little over their work on the spot. The sun stays exactly as it is painted: it does not grow, no rays.',
'M45b': 'Fine grey rain falls softly and evenly on both fields; the two men stand with lifted faces and breathe. The clouds hang still, no lightning.',
'M46a': 'The two men laugh quietly together, their arms stay on each other\'s shoulders. The coins on the table lie still.',
'M46b': 'The hands press the closed pouch into the open palm and its fingers close slowly round it. The pouch stays the same size and stays closed; no coin falls out.',
'M47a': 'The two brothers on the left clasp hands and nod to each other; the stranger in yellow stands apart on the same spot and lowers his eyes. No one looks into the camera.',
'M47b': 'The two men hold their clasp of hands and nod once to each other; one donkey flicks an ear. Exactly two men and two donkeys. Their cloaks hang still.',
'M48a': 'He sits still and looks out toward the open sky, breathing slowly, his lips closed. The light does not change.',
'N01a': 'He speaks seriously, his lips barely part, and moves his lifted finger once. He stays seated. The men on the grass sit still, seen from behind; no one turns.',
'N01b': 'The man in blue keeps both empty hands raised high; only his eyes glance sideways to see who is watching. The four villagers stand still and look at him.',
'N01c': 'The two men listen; the one on the left frowns in thought and nods slowly once. Their lips stay closed.',
'N02a': 'The servant holds the long straight trumpet at his lips, his cheeks move a little; the trumpet stays the same length and shape. The man in blue keeps the coin held high and slowly looks round at the crowd. The beggar sits still.',
'N02b': 'The man in blue holds his hand over the bowl; two or three small coins drop into it and then no more. The men on the benches nod slowly and stay seated.',
'N02c': 'He breathes in with closed lips and slowly half closes his eyes, pleased with himself. No teeth show.',
'N03a': 'The right hand lowers the small bag into the open palm and lets go; the woman\'s fingers close slowly round it. The other hand stays hidden in the folds. No faces are ever seen.',
'N03b': 'She looks at the small bag in her open palm and breathes in, moved, her lips closed. The bag stays closed, in full view, the same size. Her face stays dry.',
'N04a': 'We see only his back the whole time: he sets the basket down on the step, lets go and stays bent over it. The door stays as it is and no light appears.',
'N04b': 'The mother breathes in with her hand on her heart and looks down at the bread; the two children stand still and look at it. No one steps, exactly one woman and two children.',
'N04c': 'A still life: nothing moves; only the dawn light grows very slightly softer. No sun disc, no rays, no smoke. The street stays deserted.'}
ids = [s['id'] for s in e['stills'] if not s['id'].startswith('REF')]
assert set(MOVE) == set(ids), set(ids) ^ set(MOVE)
for c in e['clips']: c['prompt'] = 'Animate this painting. ' + MOVE[c['from']] + END
st = {s['id']: s for s in e['stills']}
st['L12a']['prompt'] = ('Seen from behind and a little below, one man climbs alone up a steep, grassy hillside at dusk, going up and away from us: we see only his back and the back of his head. He is {JESUS}. '
  'The hillside rises before him to the dark top of the hill, high in the picture; the last light lies low in the sky. {ONE}. {NOHALO}. No buildings. Wide view.')
st['L14a']['prompt'] = ('Two brothers stand side by side, grave and attentive, both looking past us to the left, their lips closed, neither of them smiling: on the left {PETER}, and on the right {ANDREW}. {TWO}. {MOUNTBG}. Medium close view.')
e['style'] = e['style'].replace('Jewish people of that land, everyone fully dressed in simple tunics and mantles of wool or linen, tools of wood, stone, clay and iron, nothing man-made beyond what the scene describes.',
  'where people are described they are Jewish people of that land, fully dressed in simple tunics and mantles of wool or linen; no person and no thing is added that the scene does not describe.')
json.dump(e, open(P, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
