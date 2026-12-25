# Clip retakes: still id -> (suffix, new motion prompt). The rejected mp4s stay in the release zips; use only the clips listed in episode.json.
RETAKES = {
 'A13a': ('b', "The two priests in white glance at each other with a contemptuous sneer; the forks and the meat stay where they are. The man in brown behind them does not smile: his mouth stays closed, its corners turned down, and he keeps his troubled, unhappy face and lowers his eyes. The fire keeps its size. Exactly three people from beginning to end."),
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
