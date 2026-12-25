"""Rewritten stills (after review) and clip retakes. STILL[id] = new prompt; CLIP = [(new id, from, motion sentence)] replaces the clip of that still."""
SH = "Seen from the front: four bearded Israelite men in ankle-length long-sleeved white linen robes come toward us, two in front and two behind, upright, and carry on top of their shoulders, close beside their necks, two long gold-covered poles, their raised hands steadying the poles at the height of their ears. On these poles, high between them, rides {ARK}: the whole golden chest is above the men's shoulders, its lid higher than their heads. Nobody carries a pole at the hip or in lowered hands, and there are no other poles. Exactly four men in white. "
STILL = {
 'D02b': "{IMAGINED}. " + SH + "Around them only an open plain in pale light. Wide view.",
 'D15a': SH + "They walk on a road between green fields in clear morning light. No cart, no oxen, no one else. Medium wide view.",
 'C13a': SH + "They have just stopped on an open road and stand still; behind them a great crowd of Israelites in brown, cream and grey wool stands and watches. {UNARMED}. Wide view.",
 'C16a': SH + "They come in through the wide open gate of a town, a square opening under one great flat stone beam, no arch, while people line the street on both sides with joy. {UNARMED}. Medium wide view.",
 'C17a': SH + "Behind them on a level open place stands {TENT}; they carry the chest past us toward it, while a silent, reverent crowd stands on both sides at a distance. {UNARMED}. Wide view.".replace("carry the chest past us toward it", "have come to the place before it"),
 'C14c': "In the foreground {DAVID_E}, leaps and dances on the road with both arms lifted. Behind him, " + SH.replace('Seen from the front: four', 'at some distance and seen from the front, four') + "{UNARMED}. Wide view.",
 'C06c': "Close view: a man's open right hand coming from a pale blue-grey wool sleeve is pressed flat against the plain golden side of {ARK}, just below its lid. The golden chest stands tilted on the flat bed of a cart of pale fresh wood. Only the hand and the sleeve of one man, no face. Behind there is only an empty pale rock floor and a grey sky: no people, no houses, no trees, no jars.",
 'C20e': "Close view of a deep blue wool mantle with a dark-blue woven border laid aside, folded, on a cedar-wood stool, and lying on top of it one plain, narrow gold head circlet, as wide as a man's head, like a simple crown; it is far too large for a finger or an arm. No ring. {NOMAN}. Quiet evening light, plain stone wall behind.",
}
CLIP = []
def apply(st, cl, kit):
    for s in st:
        if s['id'] in STILL: s['prompt'] = STILL[s['id']]
    for new, frm, motion in CLIP:
        c = next(c for c in cl if c['from'] == frm); st0 = next(s for s in st if s['id'] == frm)
        c['id'] = new; c['prompt'] = 'Animate this painting. ' + motion + (' Camera holds perfectly steady: no zoom, no push-in, no pull-back. Keep the oil-painting look and the same faces. No new people or objects appear.')
