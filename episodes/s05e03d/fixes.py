# clip retakes: V-<id> is replaced by V-<id>r (the rejected mp4 stays in the release zips)
RE = {
 'A02a': "The king keeps his arm raised toward the beams the whole time and speaks two or three quiet words to the prophet; he never spreads his arms. The prophet listens with closed lips. Both stay where they stand." + LIPS + MANT,
 'A02c': "Nothing moves at all. The light does not change: no sunbeam, no bright patch and no new shadow appears. The golden chest, the cherubim and the tent cloth stay exactly as they are painted.",
 'A04b': "Only the one small lit window flickers very slightly. The sky stays exactly as it is painted: no cloud appears and no cloud moves, no new star appears." + FROZEN,
 'B04c': "Everyone stands still and only breathes; the captives look down. Exactly two guards with spears stand on the left from beginning to end; no one walks and nobody comes into the picture from the side." + FROZEN,
 'B05a': "The soldiers march slowly forward toward us, all facing us the whole time; nobody turns round and we never see their backs. Each man keeps his round shield and his upright spear in his hands.",
 'B13b': "Nothing moves. The air over the salt is clear and empty: no haze, no shimmer, no mist, no light and no shape rises from the ground or stands on the horizon." + FROZEN,
 'B18b': "Only the king moves: he turns his head slowly from one son to the next. The six boys keep looking at the king the whole time and never look at us. Exactly seven people. Mouths stay closed." + MANT,
 'B18c': "The king stands still and looks out; he never turns round. The sun has already set: no sun disc appears, and the sky grows no brighter. The small lamps stay the same." + MANT + FROZEN,
}
for c in clips:
    if c['from'] in RE: c['id'] += 'r'; c['prompt'] = "Animate this painting. " + RE[c['from']] + ST
