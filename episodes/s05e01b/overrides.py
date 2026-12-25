# Clip retakes: still id -> (suffix, new motion prompt). The rejected mp4s stay in the release zips; use only the clips listed in episode.json.
RETAKES = {
 'B02b': ('b', "The fleeing men run away toward the hills on the right, seen from behind, and grow a little smaller. No one turns round, no one stops and no one faces us or the far line. Every shield keeps its size and its dull brown colour, and the shield on the ground stays there. The far line of soldiers stays far away."),
 'B06b': ('b', "Only the young man in blue moves: he keeps one arm stretched toward the hills and speaks. The three soldiers stand almost still and listen in alarm with closed lips; they hold only what is painted in their hands: no sword, no blade and no new weapon appears. Exactly four people from beginning to end."),
}
def _apply():
    for n, c in enumerate(ep['clips']):
        if c['from'] in RETAKES:
            suf, mot = RETAKES[c['from']]
            ep['clips'][n] = dict(c, id='V-' + c['from'] + suf, prompt="Animate this painting. " + mot + ST + T)
_apply()
