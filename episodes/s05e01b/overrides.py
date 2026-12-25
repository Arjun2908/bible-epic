# Clip retakes: still id -> (suffix, new motion prompt). The rejected mp4s stay in the release zips; use only the clips listed in episode.json.
RETAKES = {
 'C04a': ('b', "This is a still life. Nothing moves: the broken stones are solid rock, no stone finger bends, and everything lies exactly where it is. The light stays as painted: no sunbeams, no rays, no dust. " + ARKST),
 'D07a': ('b', "The kneeling man presses the solid wooden wheel firmly into place with both hands and stays kneeling where he is for the whole clip: he does not stand up and his head stays in the picture. The wheel stays a solid flat disc with no spokes."),
 'D08c': ('b', "Nothing moves at all: the golden chest, the wooden box, the cart and the green hillside behind them stay exactly as they are painted. The background is only the painted green hillside: no sky, no cloud, no smoke and nothing white ever comes into it. " + ARKST),
 'D21b': ('b', "The arms of both messengers stay exactly where they are painted: the pointing arm keeps pointing to the left, down toward the valley. Only the front messenger's lips barely move as he speaks, and the listeners look at him without moving. No one new comes."),
 'A13a': ('c', "Only two things move: the steam above the pot drifts a little, and the big bearded man slowly turns the fork in the meat. Every face stays exactly as it is painted, with the same mouth and the same grave look, from beginning to end; no face changes its expression. Exactly three people."),
 'A18a': ('b', "Only the boy speaks, quietly, grave and anxious: his brow stays drawn together and the corners of his mouth stay down, with no teeth showing. The old man listens with closed lips and slowly bows his head lower. " + NC('two')),
 'A21a': ('b', "Only three things move: the man's shoulders rise and fall as he breathes, the seven small lamp flames waver, and the curtain stirs very slightly. The room stays exactly as dim as it is painted from beginning to end; no new light appears anywhere, and the curtain and the wall behind his head stay dark and plain. He keeps his back to us."),
 'A14a': ('b', "Nothing moves except the dark clouds, which drift almost unnoticeably. The altar is one solid, rigid, heavy block of metal: its sides stay flat, straight and closed, and nothing on it bends, opens, lifts or flaps. No fire, no spark and no smoke."),
 'C04b': ('b', "This is a still life of dead stone. The stone head and the two stone hands are solid rock: no finger bends or moves, the eyes and mouth do not move, and nothing changes its shape or place. Only the cold light grows very slightly paler."),
 'C02b': ('b', "The four men bend lower and set the golden chest gently down until its feet rest on the floor; it goes only downward and is never lifted. The priests stand still and watch. The statue is stone and never moves. " + CARRY),
 'C03a': ('b', "Nothing moves. The fallen statue lies on its face, whole, and stays exactly as it is painted. The light stays the same: no beams, no rays, no dust. " + ARKST),
 'C07b': ('b', "Only the small far men in the doorway shift a little. The light stays exactly as painted: no sunbeams, no rays, no dust, no smoke. " + ARKST),
 'C09a': ('b', "Only the people already painted against the walls tremble and press closer to the walls. No other man or woman comes into the picture from any side. " + ARKST),
 'C11b': ('b', "The tiny people already painted move a little in the lanes. The flat roofs stay dark and empty: no lamp, no flame and no light appears on them or anywhere new. The brightness of the town stays as dim as it is painted."),
 'B02b': ('b', "The fleeing men run away toward the hills on the right, seen from behind, and grow a little smaller. No one turns round, no one stops and no one faces us or the far line. Every shield keeps its size and its dull brown colour, and the shield on the ground stays there. The far line of soldiers stays far away."),
 'B06b': ('b', "Only the young man in blue moves: he keeps one arm stretched toward the hills and speaks. The three soldiers stand almost still and listen in alarm with closed lips; they hold only what is painted in their hands: no sword, no blade and no new weapon appears. Exactly four people from beginning to end."),
}
def _apply():
    for n, c in enumerate(ep['clips']):
        if c['from'] in RETAKES:
            suf, mot = RETAKES[c['from']]
            ep['clips'][n] = dict(c, id='V-' + c['from'] + suf, prompt="Animate this painting. " + mot + ST + T)
_apply()
