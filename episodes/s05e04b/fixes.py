# prompts changed after review (executed by build_episode.py)
def P(i, prompt=None, motion=None):
    if prompt: next(s for s in stills if s['id'] == i)['prompt'] = prompt
    if motion: next(c for c in clips if c['from'] == i)['prompt'] = "Animate this painting. " + motion + ST + T
P('E13c', "{MEMORY}. {ABSALOM}, stands alone at evening beside a low wall of black basalt stones on a bare hilltop, his back half turned to us, looking toward empty far-off hills. {ONE}. No town, no tower, no buildings and no cloths anywhere. {NOHALO}. Wide view.")
P('E32a', "One single scene, one man seen only once: {ABSALOM}, stands in the middle of the picture, from the waist up, one open hand held out, answering with cool insistence. {ONE}: he is not shown a second time and there is no other figure. Behind him there is only one bare, smooth, pale stone wall. {NOHALO}. Medium view.")
P('F01a', "Seen from the side on a broad road before a high wall of huge, rough, pale boulders, everything moves from left to right. On the right half of the picture, in front of the horses, {RUNNERS}, run ahead and lead the way. On the left half, behind the runners, comes {CHARIOT}, and in it stands {ABSALOM}, holding the reins. Nobody is behind the chariot: the road on the left of it is empty. Exactly one chariot. Very wide view.")
P('E09a', None, "The woman speaks low, her hand on her own breast; the king sits still, looks at her and listens. They do not touch." + LIPS + CAPE)
P('F13b', None, "The kneeling messenger speaks; the king sits still, his hands on the arms of the chair, and listens." + LIPS + CAPE)
P('F05a', None, "The long-haired man holds the countryman's hand and keeps him from bowing; both stay where they are.")
# 'in flight' in the character text made David fly through the air (F34b, P07a t1): the text now says 'driven from his city'
P('F34b', "Head and shoulders of {DAVID_F}, who stands still and upright, his face quiet and intent, a plan taking shape behind his tired eyes. {ONE}. {OLIVEBG}. {NOHALO}. Close view, only his head and shoulders are seen.")
P('F30c', "Seen from behind and from below: a long line of {FOLK}, goes up the stony path on {OLIVES}, away from us toward the top; every one of them has a cloth or a mantle drawn over the head and is bowed in grief. The first of them, highest up on the path, is {DAVID_F}, also seen from behind. We see only backs. {ONLYD}. Very wide view.",
  "The people climb very slowly, away from us, and stay in the picture; all heads stay covered." + BACKS + CALM)
P('E01c', None, "Only his chest moves a little as he breathes. His long hair hangs straight down and does not stir. Everything else in the picture, land, sea and sky, is a still painting and stays exactly as it is painted." + SHUT)
# clip retakes after review of batches 2 and 3
P('E28b', None, "A still life: nothing moves. The whole picture, the door, the steps, the tree, the path and the sky, is a still painting and does not change at all from the first frame to the last. Nothing falls and nothing flows.")
P('E30b', None, "The two men kneel and hold their torches still. The two small painted fires stay exactly as they are painted, each joined to its own torch, the same size and in the same place; no new flame appears anywhere.")
P('E22a', None, "Only the king's head moves a very little as he looks down. His mantle and both men's clothes are still painted cloth and do not move at all. The commander stays facedown on the floor.")
P('F28a', None, "A still life: nothing moves. The whole picture, hills, river, reeds, stones and sky, is a still painting and does not change at all from the first frame to the last. The river is a flat painted surface.")
