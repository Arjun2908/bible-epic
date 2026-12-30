#!/usr/bin/env python3
"""Builds episodes/s07e04c/episode.json (Nehemiah 10-12, selected verses). Run from the repo root. New pictures by the free painter."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's07e04c'; C = {}; a = L('s07e04b'); B = dict(a['blocks'])
B["WALL"] = "the broad top of a new, golden limestone city wall, high above the hill town of Jerusalem and green valleys"
B["CHOIR"] = "Levite singers, bearded men in ankle-length white linen robes with coloured sashes and white head cloths, with small wooden harps, lyres and little bronze cymbals"
VO = {"NE": "am_michael", "PE": "am_echo"}
Q = {('NEH', 10, v): 'PE' for v in range(28, 40)}
beats([('NEH', 10, 28, 32), ('NEH', 10, 35, 35), ('NEH', 10, 39, 39), ('NEH', 11, 1, 2), ('NEH', 12, 27, 28), ('NEH', 12, 30, 31), ('NEH', 12, 38, 38), ('NEH', 12, 40, 40), ('NEH', 12, 43, 44)], Q)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
P('A28a', "{JUDS}, whole families, stand close together in {SQUARE}, and all lift the right hand. Wide view.")
P('A28b', "Close view of a grave young Judean mother with a boy of ten before her, her hands on his shoulders. Two people.")
P('A28c', "Priests in white linen, gatekeepers with staffs and singers with small harps stand in one row on a stone stair. Medium-wide view.")
P('A29a', "An old nobleman of Judah in a dark-blue mantle and a barefoot shepherd stand side by side and speak an oath with lifted hands. Two men. Medium view.")
P('A29b', "Close view: a plain bronze seal is pressed into a row of small wet clay lumps on a rolled leather document.")
P('A30a', "A father of Judah and his grown daughter stand at the door of their stone house, and he gently shakes his head to a richly dressed foreign suitor. Three people. Medium view.")
P('A31a', "Foreign traders with loaded donkeys stand before a closed city gate in quiet morning light. Medium-wide view.")
P('A31b', "A family rests under a fig tree beside an unploughed, flowering field; the plough leans on the wall. Four people. Wide view.")
P('A31c', "A lender breaks a small clay debt tablet in two before a poor man, who covers his face with his hands. Two men. Medium view.")
P('A32a', "Close view: hands of many people let small weighed pieces of silver fall into a wooden chest.")
P('A35a', "A long line of {JUDS}, with baskets of grapes, figs, pomegranates and first ears of grain on their shoulders climbs the hill to Jerusalem. Wide view.")
P('A35b', "A little girl proudly carries one single red pomegranate in both hands. One child. Close view.")
P('A39a', "In a cool stone storeroom Levites in white linen fill rows of tall clay jars with golden grain and oil. Medium-wide view.")
P('A39b', "A plain, rectangular, flat-roofed house of pale stone stands on a wide paved court, smoke rises from the altar before it, priests in white linen walk across. Wide view.")
P('A39c', "Close view of an old gatekeeper with a staff and a big wooden key, content, at evening. One man.")
P('B01a', "Leaders of Judah in long mantles stand round a clay bowl and shake small marked pebbles in it. Medium view.")
P('B01b', "Close view: one small white pebble falls out of a clay bowl onto a cloth beside nine dark ones.")
P('B01c', "A family with a loaded donkey says goodbye to its green home village, the grandmother weeping. Wide view.")
P('B02a', "In a lane of Jerusalem {JUDS}, wave and call blessings from the flat roofs to newly arriving families with bundles and children. Medium-wide view.")
P('C27a', "Out of a village between vineyards singers with small harps come running from their houses and greet each other. Medium-wide view.")
P('C27b', "{CHOIR}, walk in a long line over sunny green hills toward {TOWNJ}. Very wide view.")
P('C28a', "Close view of an old singer who tunes the strings of a small wooden lyre, his ear close to it. One man.")
P('C30a', "Priests in white linen wash their hands and feet at a stone basin in the early light. Four men. Medium view.")
P('C30b', "A priest sprinkles clear water from a bunch of green twigs over the stones of a tall new city gate. One man. Medium view.")
P('C31a', "{NEH}, leads the leaders of Judah up a steep stone stair to {WALL}. Medium-wide view.")
P('C31b', "{CHOIR}, move in a long, bright procession along {WALL}, in full sunlight. Very wide view.")
P('C31c', "Low view from the valley: high up on the golden wall against the blue sky walks a row of white singers. Very wide view.")
P('C38a', "{NEH}, walks behind the second choir on {WALL}, one hand gliding over the new stones, deeply moved. Medium view.")
P('C38b', "Seen from above: two long white processions go round the whole hill town on its wall, one to the right and one to the left. Very wide view.")
P('C40a', "The two choirs meet in the court before a plain, rectangular, flat-roofed house of pale stone and fill it from side to side. Wide view.")
P('C43a', "{CHOIR}, sing with all their might, heads thrown back, cymbals lifted, in golden light. Medium view.")
P('C43b', "Women and children dance hand in hand in a ring in {SQUARE}, their coloured mantles flying. Medium-wide view.")
P('C43c', "Far out on the hills in evening light a shepherd stops, turns toward a small golden town on the horizon and listens. One man, seen from behind. Very wide view.")
P('C44a', "Four trusted men with lists of wood and clay receive baskets and jars at the door of a storeroom. Medium view.")
P('C44b', "Farmers from the villages laugh with white-robed Levites over a cart full of grain sacks and wine jars. Medium-wide view.")
P('C44c', "Night: {TOWNJ}, its new wall closed all round, lamps burn in all the houses, and above it stand quiet stars. Very wide view.")
NOTES = ["Text: selected whole verses of Nehemiah 10-12, cut from the BSB by program; the lists of names (10:1-27, 11:3-12:26 and others) are left out.",
 "PE the people, who speak their promise (10:28-39); NE Nehemiah, who tells 12:31-40 himself; N the narrator.",
 "The faces, families and small scenes are dramatized."]
import author
for b in author._beats:
    if b['id'] in ('bneh12_31', 'bneh12_38', 'bneh12_40'):
        for s in b['segs']: s['sp'] = 'NE'
finish(ID, "The Song on the Wall", "Nehemiah 10-12", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Nehemiah 10 to 12.", "Faces, clothing and some gestures are dramatized."], a['style'], takes=1)
json.dump({"letters": {"A": "bneh10_", "B": "bneh11_", "C": "bneh12_"}, "sort": True,
 "cues": {"tension": ["B01c"], "swell": ["C31b", "C43a"], "strike": "C38b", "resolve": "C44c"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
