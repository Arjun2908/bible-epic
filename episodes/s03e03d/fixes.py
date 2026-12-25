# prompts changed after review (executed by build_episode.py)
B['PILLARF'] = a('s03e02b')['blocks']['PILLARF']
B['TABLETS'] = B['TABLETS'].replace('with squared edges', 'with a straight flat top edge and square corners, not rounded and not arched')
def P(i, prompt, motion=None):
    next(s for s in stills if s['id'] == i)['prompt'] = prompt
    if motion: next(c for c in clips if c['from'] == i)['prompt'] = "Animate this painting. " + motion + ST + T
P('A07a', "Seen from the side, in profile: {MOSES}, kneels on both knees on the left on a ledge of red-brown granite, his empty hands on his knees, and faces to the right, listening. Far on the right edge of the picture a soft, formless golden-white radiance shines out of dense grey cloud; behind the man there is only dark grey cloud. {ONE}. {NOHALO}. Wide view.")
P('A10b', "{IMAGINED}: {MOSES}, stands on the left on a green hill, seen from behind, and looks out over a broad, sunlit land in which a great nation lives: far below, tiny, countless families of men, women and children among their flocks and tents, to the horizon. {ONE} near us. Very wide view.",
  "The old man looks out over the land and never turns round. The tiny people far below hardly move." + CAPE)
P('A14a', "Close under the summit of a bare red-brown granite mountain: the dark storm cloud has thinned to soft, pale, calm mist that lies over the wet rock, and mild daylight comes through it. {FORMLESS}. {EMPTY}. Only rock and pale cloud: no valley, no river, no lake, no tents.")
P('A19a', "Night at the edge of the camp: on the left in the foreground {MOSES}, seen from behind, stops short; he holds {TABLETS}, both clasped together against his chest under his left arm. Far off, small, in the red light of a fire, a crowd of tiny figures in long wool clothes dances in a ring around {CALF}; seen from this distance the golden statue is tiny. Exactly two slabs. {NOHALO}. Wide view.")
P('A19c', "Dusk, dark blue sky and red firelight from one side: {MOSES}, his face full of anger, stands on the rocks at the base of the mountain with both arms raised high above his head and holds {TABLETS}, one in each hand over his head, about to throw them down. {ONE}. Exactly two slabs. Behind him only the dark, steep mountainside: no tents, no buildings. Medium-wide view, from the side.")
P('A22b', "{AARON}, worried and ashamed, his brows drawn together, his mouth turned down, not smiling at all, turns half away from us and gestures with one open hand toward the camp behind him, where a sullen crowd of Israelites stands far off, small. He is the only person near us. {NOSWORD}. {CAMPBG}. Medium view, his face in profile.",
  "The old man speaks and keeps his open hand toward the camp; the far crowd stands still and stays small." + LIPS + " He does not smile: his brow stays furrowed and the corners of his mouth stay down." + CAPE)
P('A24b', "On the left {AARON}, shrugs helplessly, both empty palms turned up in front of him at the height of his chest, his brows raised in worry, his mouth turned down, not smiling; on the right {MOSES}, looks at him in silence, stern and unmoved, his arms hanging at his sides. {TWO}. {ROCKBG}. Medium view.",
  "The white-haired man holds his empty palms up and slowly lets them sink a little; the grey-bearded man looks at him without moving. Both mouths stay closed and nobody smiles. They do not touch.")
P('B05b', "Seen from below: one enormous, dense, dark storm cloud that hides the whole top of a bare, dark, cold red-brown mountain; only deep inside the cloud there is a dull red-golden glow, like embers behind smoke. The rock of the mountain is dark and cold: no fire, no lava and no glow on the mountain itself; it is not a volcano. {FORMLESS}. {EMPTY}. Wide view.")
P('B09a', "Seen straight from the front: {TOM}, alone on the plain, and before the middle of it, hiding its entrance, {CLOUDDOOR}, much taller than the tent and exactly as wide as the entrance, so that the dark tent is seen on the left and on the right of the white column. {EMPTY}. Wide view.")
P('B16b', "Deep night over a wide, dark, empty desert, seen from high above: far below one great camp of hundreds of small cloth tents, and over it {PILLARF}; all the rest of the earth to the horizon lies in darkness. {EMPTY}. Very wide view from the air.",
  "The pillar of fire stays one upright column of the same size in the same place; its flames move softly upward inside it. No sparks, no explosion, nothing else catches fire. Everything else stays exactly as it is painted.")
P('B17a', "On open desert ground a gigantic upright column of dense white cloud, as straight as the trunk of a tree and as wide as a house, rises from the ground out of the top of the picture; it is not a small puff, not smoke and not a tornado. Close before it, small beside it, {MOSES}, stands and lifts his face to it, listening. {ONE}. {FORMLESS}. {NOHALO}. No tents. Wide view, from the side.")
P('B20a', "{MOSES}, has pulled the edge of his grey mantle up with both hands and holds the cloth in front of his whole face: his eyes, nose and mouth are completely hidden behind the grey cloth and only his iron-grey hair is seen above it. A brightness comes from the side, from outside the frame. {ONE}. {NOHALO}. Behind him only bare rock. Medium-close view.")
# clip retakes after the frame check: new ids ending in r replace the first takes (which stay in the release zips)
SKY = " The sky and every cloud in it stay exactly as they are painted: no new cloud, no cloud with a bright outline, no white streak and no line crosses the sky. The light does not grow or brighten."
STILL = "A still life: nothing moves. Only the light dims very slightly."
def R(i, motion):
    c = next(c for c in clips if c['from'] == i); c['id'] = 'V-' + i + 'r'
    c['prompt'] = "Animate this painting. " + motion + ST + T
R('A02a', "The old man speaks low and uneasily, his open empty hand held out and still. He does not smile: his brow stays furrowed and the corners of his mouth stay down." + LIPS + CAPE)
R('A04d', STILL + " No reflection, no glint and no band of light passes over the metal." + IDOL + SKY)
R('A12b', STILL + " Every shelter and every cloth hangs dead still, collapsed exactly as it is painted; no cloth lifts, blows or opens." + SKY)
R('A19d', STILL + " The broken stones lie exactly where they are painted. The sun is not seen." + SKY)
R('A20a', "The fire burns steadily around the golden statue and stays the same size. The statue stands stiff on its four legs exactly as it is painted; its legs do not bend, it does not kneel and does not lower its head. No white smoke, no steam and no breath comes from it. It is a lifeless metal statue. No sparks.")
R('A21a', "The grey-bearded man on the left speaks low, his open hand still; the white-haired man on the right keeps his eyes lowered and his arms at his sides. They do not touch. The burned-out logs and ashes between them are cold and dead: no fire, no flame, no glow and no smoke rises from them." + LIPS)
R('A28b', "The three dark shadows sway only a very little, each on its own spot; no shadow walks, none leaves the cloth and none disappears. Exactly three shadows from beginning to end. The short straight blades stay lowered, straight and the same size. The cloth hangs still.")
R('A28c', STILL + " Every tent cloth hangs dead still; no flap falls, lifts or closes, and the dark openings stay open exactly as they are painted. The drum, the broken cup and the sandal lie where they are." + SKY)
R('B01b', STILL + " The hills and the far green land stay exactly as they are painted." + SKY)
R('B01c', "The old man stands with his back to us and breathes quietly; he never turns round. The small far animals go on grazing where they are and stay small and far away; no animal comes nearer and no new animal appears." + CAPE + SKY)
R('B05c', "Each person stands still and slowly moves only the fingers on his or her own ring or bracelet; nobody reaches toward another person and no hands meet. All faces stay downcast and sorrowful, the corners of every mouth down: nobody smiles.")
R('B07b', "The old man stays bent over exactly as he is painted, keeps both hands on the taut rope and pulls it a little tighter; he does not stand up, does not let go and does not look at us. The rope stays the same rope. The tent stands firm and its cloth hangs still." + CAPE)
R('B08a', "The old man stands in the middle of the way and breathes, looking ahead; he does not come nearer. The people stand at their tents and watch him, their hands empty: no staff, no pole and no spear appears anywhere in the picture, also not at its edges." + CAPE)
R('B19a', STILL + " The golden light lies softly on the rocks." + SKY)
R('B21a', STILL + " The rocks and the dark cleft stay exactly as they are painted." + SKY)
R('B21b', "The old man stands still upon the rock and breathes. The haze behind him stays as thin as it is painted: no mist and no fog drifts in." + SHUT + CAPE + SKY)
R('B22b', STILL + " The dark shadow in the cleft and the golden light around the rock stay exactly as they are painted." + SKY)
# second retakes: naming a "white streak" or "line" in SKY painted streaks across the sky in three clips; these leave the sky's faults unnamed
def R2(i, motion):
    R(i, motion); next(c for c in clips if c['from'] == i)['id'] = 'V-' + i + 'r2'
CALM = " The painted sky is a still painting and stays exactly as it is."
R2('A04d', "A still life: the golden statue stands in even, dull daylight and nothing moves." + IDOL + CALM)
R2('A12b', "A still life: the abandoned shelters lie in the warm haze and nothing moves; every cloth hangs dead still." + CALM)
R2('A19d', "A still life: the broken stones lie exactly where they are painted and nothing moves. The dusk stays as dim as it is painted." + CALM)
R2('B05c', "A silent, sorrowful moment: everyone stands almost still with bowed head and closed lips, grave and ashamed; only their fingers move a little on the rings and bracelets in their own hands." + CALM)
