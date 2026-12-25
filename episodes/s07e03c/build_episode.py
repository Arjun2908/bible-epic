#!/usr/bin/env python3
"""Builds episodes/s07e03c/episode.json (Haggai 1-2 and Ezra 9-10, selected; a paintings unit: no clips). Run from the repo root.
Needs episodes/s07e03a/episode.json (ZERUB, JESHUA) and, for the final version, episodes/s07e03b/episode.json (EZRA)."""
import sys, re, os; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e03c'; a = L('s07e03a'); b = L('s07e03b') if os.path.exists('episodes/s07e03b/episode.json') else None
C = {
 'HAGGAI': {"name": "the prophet Haggai", "ref": "refs/REF-HAGGAI.jpg", "voice": "am_adam -2",
  "desc": "the prophet Haggai, a short, thickset, vigorous old Judean man of about seventy-five with dark, sun-browned, deeply wrinkled skin, a wide, square face with a big, bulbous nose, bushy white eyebrows and keen black eyes, a bald crown with a fringe of curly white hair and a short, very curly, white beard, wearing an ankle-length robe of rust-brown wool with a rope belt and a rough grey wool mantle over his shoulders, and worn leather sandals"},
 'ZERUB': a['characters']['ZERUB'], 'JESHUA': a['characters']['JESHUA'],
 'EZRA': next(c for k, c in b['characters'].items() if k == 'EZRA') if b else {"name": "Ezra", "ref": "refs/REF-EZRA.jpg", "voice": "bm_daniel -1", "desc": "EZRA NOT READ FROM s07e03b YET"},
}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'NOBLOOD', 'JUDEANS', 'PRIESTS', 'FOUND', 'ALTARE', 'OLDP', 'RBG']}
B.update({
 "OLDFOUND": "a long, low, rectangular foundation of huge, squared, pale golden stones, long abandoned: thistles and grass grow between the stones and goats climb on it",
 "PANELH": "a handsome new house of smooth stone, its rooms lined with smooth, polished cedar boards",
 "HOUSE2": "the second temple: one plain, tall, long, flat-roofed house of pale golden stone, modest, without ornament and without free-standing columns, in a wide paved court with a square altar of field stones before it; no arches, no gable, no dome",
 "SQUARE": "the wide, open, paved square before the house of God in Jerusalem",
 "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 "TORN": "his tunic and his cloak torn open at the neckline, the undertunic beneath it whole",
 "WALLBG": "Behind there is only one plain wall of pale golden stone, out of focus",
 "WIVES": "grown women of the neighbouring peoples between twenty-five and forty with light-brown skin, in ankle-length long-sleeved dresses of dark green, rust and ochre stripes with fringed shawls over their hair",
})
VO = {"G": "bm_george -2", "HG": C['HAGGAI']['voice'], "EZ": C['EZRA']['voice'], "LE": "am_eric", "SH": "bm_lewis 1", "AS": "am_liam"}
n = 0
def say(bk, ch, v, out='N', q=None, open_=False):      # out = who speaks outside the double quotation marks, q = inside them; open_ = the quotation was opened in an earlier verse
    global n
    segs = []; inq = open_
    for part in re.split('([“”])', bsb.verse(bk, ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False
        elif part.strip():
            assert q or not inq, (bk, ch, v); segs.append({"sp": q if inq else out, "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"b{bk.lower()}{ch}_{v:02d}", "ref": {"book": bk, "ch": ch, "v": [v, v]}, "segs": segs})
H, Z, O = 'HAG', 'EZR', True
say(H, 1, 1); say(H, 1, 2, 'N', 'G'); say(H, 1, 4, 'N', 'G'); say(H, 1, 5, 'HG', 'G'); say(H, 1, 6, 'HG', 'G', O); say(H, 1, 8, 'HG', 'G', O); say(H, 1, 13, 'N', 'G'); say(H, 1, 14)
say(H, 2, 3, 'HG', 'G', O); say(H, 2, 4, 'HG', 'G', O); say(H, 2, 6, 'HG', 'G'); say(H, 2, 7, 'HG', 'G', O); say(H, 2, 9, 'HG', 'G', O)
say(Z, 9, 1, 'EZ', 'LE'); say(Z, 9, 2, 'EZ', 'LE', O); say(Z, 9, 3, 'EZ'); say(Z, 9, 5, 'EZ'); say(Z, 9, 6, 'EZ', 'EZ'); say(Z, 9, 8, 'EZ', 'EZ', O); say(Z, 9, 9, 'EZ', 'EZ', O); say(Z, 9, 15, 'EZ', 'EZ', O)
say(Z, 10, 1); say(Z, 10, 2, 'N', 'SH'); say(Z, 10, 3, 'N', 'SH', O); say(Z, 10, 5); say(Z, 10, 9); say(Z, 10, 10, 'N', 'EZ'); say(Z, 10, 11, 'N', 'EZ', O); say(Z, 10, 12, 'N', 'AS'); say(Z, 10, 17); say(Z, 10, 44)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-HAGGAI', "Character reference sheet of {HAGGAI}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: Haggai 1
P('A01a', "{OLDFOUND}, on a bare hill among broken walls, with poor new houses round it, in dull morning light. {NOPEOPLE}. Wide view.")
P('A01b', "{HAGGAI}, comes with firm steps up to {ZERUB}, and {JESHUA}, who stand talking in a street, and lifts one hand to stop them. {THREE}. {NOHALO}. {WALLBG}. Medium-wide view, from the side.")
P('A01c', "Close view of {HAGGAI}, speaking with great earnestness. {ONE}. {NOHALO}. {RBG}.")
P('A02a', "Three {JUDEANS}, all men, walk past {OLDFOUND}, with tools and boards on their shoulders; one shrugs his shoulders and points away from it to his own house. {THREE}. Medium-wide view.")
P('A04a', "In {PANELH}, a well-fed man sits comfortably on cushions and looks up at the shining cedar boards of his ceiling. {ONE}. No windows, no arches. Medium view.")
P('A04b', "Seen from inside a house lined with polished cedar boards through an open, square doorway: outside in the rain lies {OLDFOUND}. {NOPEOPLE}. Medium-wide view.")
P('A05a', "Close view of {ZERUB}, struck, thinking hard, his eyes lowered. {ONE}. {NOHALO}. {WALLBG}.")
P('A06a', "A farmer and his wife stand in a big, thin, poor field of barley and hold one single small sheaf between them. {TWO}. {GRAVE}. Medium-wide view.")
P('A06b', "A family of four sits round a clay bowl that is already empty, still hungry, wrapped in thin cloaks, their breath cold, a tiny fire. {FOUR}. {GRAVE}. Dim room with plain stone walls. Medium view.")
P('A06c', "Close view: a hand drops small, rough bits of silver into a worn leather bag, and through a hole in the bottom of the bag they fall out again onto the ground. {HANDS}: exactly two hands. {NOWRITE}.")
P('A08a', "On a wooded hillside ten {JUDEANS}, all men, cut down tall trees with bronze axes and drag long trunks downhill with ropes. {NOWRITE}. Wide view.")
P('A13a', "{HAGGAI}, stands on a big, squared stone among a crowd of {JUDEANS}, his arms opened toward them, and a wide, warm light falls over them all. {FORMLESS}. {NOHALO}. Medium-wide view.")
P('A14a', "{ZERUB}, and {JESHUA}, set their hands together to a wooden lever under a huge, squared stone, and all round them {JUDEANS}, take up ropes and tools. {NOHALO}. Medium-wide view.")
P('A14b', "Seen from above: on the hill the long foundation is swarming with hundreds of working men and women; thistles are torn out, new stones come on sledges, the first course of a wall rises. {NOWRITE}. Very wide view.")
P('A14c', "Close view: many different hands, old and young, men's and women's, push together against one big, rough block of stone. {HANDS}. {NOWRITE}.", 'I')
# ===== B: Haggai 2
P('B03a', "Two {OLDP}, sit on a fallen stone and look with wet eyes at the small, plain, half-built walls of a house. {TWO}. {GRAVE}. Medium view.")
P('B03b', "Painted as something remembered, pale, golden and hazy: the great first temple, tall and shining with gold in the sun of long ago. {NOPEOPLE}. {NOWRITE}. No arches, no dome, no gable. Wide view.")
P('B04a', "{HAGGAI}, stands before {ZERUB}, and {JESHUA}, on the building site and grips each of them by one arm to give them courage. {THREE}. {NOHALO}. {RBG}. Medium view.")
P('B04b', "Men and women haul a huge stone up a ramp of earth with ropes, all pulling together, leaning into it, full of new strength. {NOWRITE}. Medium-wide view, from the side.")
P('B06a', "{EMPTY}. The sky, the sea and the land are shaken at once: huge waves against dark cliffs, a mountain trembling, clouds torn across the sky. Very wide view.")
P('B07a', "From all sides long caravans of many nations with camels, donkeys and chests come over the hills toward one small house on a hill, from which a clear, golden brightness shines. {FORMLESS}. {NOHALO}. Very wide view.")
P('B09a', "{HOUSE2}, finished, quiet and clear in the light of morning, and over it a wide, soft, golden light in the sky. {FORMLESS}. {NOPEOPLE}. Wide view.")
P('B09b', "In the court before {HOUSE2}, old people sit in the sun, children play and doves peck between the paving stones, at peace. {NOHALO}. Medium-wide view.", 'I')
# ===== C: Ezra 9
P('C01a', "Four {JUDEANS}, all older men of rank with grave faces, come to {EZRA}, who sits over a scroll at a low table, and one of them speaks to him in a low voice. Exactly five men. {WALLBG}. {NOWRITE}. Medium view.")
P('C01b', "In a market place at the foot of Jerusalem Judean men and {WIVES}, stand and talk together at the well and among the stalls. {NOWRITE}. Medium-wide view.", 'I')
P('C02a', "A Judean man of rank in a fine blue mantle stands in the doorway of his house beside his foreign wife in a dark-green striped dress, a small child between them. Exactly three people. {GRAVE}. {WALLBG}. Medium view.")
P('C03a', "{EZRA}, {TORN}, sits on the bare paving stones with his hands in his hair, his face rigid with horror. {ONE}. {NOHALO}. {WALLBG}. Medium view.")
P('C05a', "In the last evening light {EZRA}, {TORN}, kneels on the pavement before {HOUSE2}, small, his hands spread out wide to heaven. {ONE}. {NOHALO}. Wide view, from behind and from the side.")
P('C05b', "Close view: {ALTARE}, the evening offering burning quietly on it, thin smoke in the dusk. {NOPEOPLE}. {NOBLOOD}.")
P('C06a', "Close view of {EZRA}, praying with his face turned down in shame, tears on his cheeks. {ONE}. {NOHALO}. Dusk behind him, out of focus.")
P('C06b', "{EMPTY}. A black flood rises in a dark valley higher and higher, up to the clouds, over the tops of the trees. Very wide view.", 'I')
P('C08a', "In a wide, burnt, black field one single, small, green olive shoot stands in a narrow beam of morning light beside a wooden tent peg driven firmly into the ground. {NOPEOPLE}. Close view.")
P('C08b', "Close view of an old, once blind-looking, weary exile's face, on which the first sunlight falls; his eyes open and become bright. {ONE}. {NOHALO}. The eyes are quite natural, without glow.", 'I')
P('C09a', "A long line of freed {JUDEANS}, with donkeys passes out of the shadow of a high brick palace into open, sunny land. {NOWRITE}. Wide view.")
P('C09b', "On a hill in Judah men set the last roof beam on {HOUSE2}, others mend broken walls round it. {NOWRITE}. Wide view.")
P('C15a', "{EZRA}, {TORN}, on his knees, has stretched himself forward until his forehead nearly touches the stones, his open hands empty before him. {ONE}. {NOHALO}. Dusk. {WALLBG}. Medium view, from the side.")
# ===== D: Ezra 10
P('D01a', "At nightfall a very large crowd of {JUDEANS}, men, women and children, has gathered round {EZRA}, who lies weeping on his face on the pavement; many hide their faces in their hands. {NOHALO}. {GRAVE}. Wide view, from above.")
P('D02a', "Shecaniah, a Judean man of about forty with a short, reddish-brown beard and a broad face in an ochre tunic, stands before the kneeling {EZRA}, one hand on his own breast, and speaks. {TWO}. {NOHALO}. {WALLBG}. Medium view, from the side.")
P('D03a', "Close view of the same speaker, Shecaniah, a man of about forty with a short, reddish-brown beard and a broad face in an ochre tunic, whose voice fails him, his eyes full of tears. {ONE}. {WALLBG}.")
P('D03b', "One of {WIVES}, sits at a window opening at dusk with a small boy asleep on her lap and looks out, anxious, as if she had heard something. Exactly two, the woman and the child. {WALLBG}. Medium view.", 'I')
P('D05a', "{EZRA}, on his feet again, stands before a half circle of {PRIESTS}, and other men, who all raise their right hands in an oath. {GRAVE}. {NOHALO}. {WALLBG}. Medium-wide view.")
P('D09a', "Heavy, cold rain pours down on {SQUARE}, where a great crowd of men sits close together on the wet ground, trembling, their cloaks over their heads. {GRAVE}. Wide view.")
P('D09b', "Close view: three soaked men sit side by side in the rain, shivering, water running from their hair and beards. {THREE}. {GRAVE}.")
P('D10a', "In the pouring rain {EZRA}, stands upright on a stone step before the sitting crowd, his wet cloak heavy on his shoulders, and speaks to them. {NOHALO}. Medium-wide view.")
P('D11a', "Close view of {EZRA}, in the rain, stern and full of pain at once, speaking. {ONE}. {NOHALO}. Grey rain behind him.")
P('D12a', "The whole crowd in the rain has risen to its feet and answers with one voice, hands on their hearts, wet faces. {GRAVE}. Medium-wide view, from slightly above.")
P('D17a', "In a plain hall with stone walls {EZRA}, and four elders sit at a long, low table; before them stand, with bowed heads, a man and his wife in a dark-green striped dress, a little apart from each other. Exactly seven people. {GRAVE}. {NOWRITE}. Wide view.")
P('D44a', "In a grey winter dawn a woman in an ochre striped dress and fringed shawl walks away along a country road with a bundle on her back, one child on her arm and one holding on to her skirt. Exactly three people, seen from behind. {NOHALO}. Wide view.")
P('D44b', "A Judean man stands alone in the open doorway of his house and holds a very small child's sandal in his hand. {ONE}. {GRAVE}. {WALLBG}. Medium view.", 'D')

NOTES = [
 "Text: selected, whole verses of Haggai 1-2 and Ezra 9-10; every word verbatim BSB, one beat per verse: Haggai 1:1-2, 4-6, 8, 13-14; 2:3-4, 6-7, 9. Ezra 9:1-3, 5-6, 8-9, 15; 10:1-3, 5, 9-12, 17, 44. Left out for length: Haggai 2:10-23, the rest of Ezra's prayer, the proclamation (10:6-8), 10:13-16 and the list of names (10:18-43). Paintings unit.",
 "Order: Haggai speaks in the second year of Darius (Ezra 5:1), Ezra comes to Jerusalem a long lifetime later (Ezra 7:7-8, a king named Artaxerxes). The film begins with Haggai's own date and then goes on to Ezra 9; what lies between is told in s07e03b.",
 "Speakers: N narrator, HG Haggai (his own words round the LORD's sayings), G the LORD, EZ Ezra, who tells chapter 9 himself in the first person, LE the leaders (9:1-2), SH Shecaniah (10:2-3), AS the assembly (10:12).",
 "Joshua son of Jehozadak in Haggai is the Jeshua son of Jozadak of Ezra 3: the same sheet as in s07e03a.",
 "Ezra 9-10: the text gives the reason (faithfulness to the God of Israel, 9:1, 11-12) and reports the sending away without describing it. The pictures neither approve nor accuse: they show Ezra's grief and also, with 10:44, that children were concerned. All women are grown and dressed; no scene of force is shown.",
 "Still ids: A = Haggai 1, B = Haggai 2, C = Ezra 9, D = Ezra 10, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheet: REF-HAGGAI (his age and looks are I; 2:3 has led many to think of him as an old man).",
]
finish(ID, "Consider Your Ways", "Haggai 1-2 and Ezra 9-10, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Haggai and of Ezra 9 and 10.", "The imagery is artistic interpretation."], a['style'].replace('Babylon and Judah', 'Judah'), takes=2)
M_ = {'A': 'hag1', 'B': 'hag2', 'C': 'ezr9', 'D': 'ezr10'}
from collections import Counter
c = Counter(f"b{M_[s['id'][0]]}_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(c) == {b['id'] for b in author._beats}, set(c) ^ {b['id'] for b in author._beats}
for x in author._beats:
    w = sum(len(s['text'].split()) for s in x['segs'])
    if not 8 <= w / c[x['id']] <= 24: print('  words per picture', x['id'], w, c[x['id']])
print(sum(c.values()), 'pictures', '' if b else '*** EZRA is only a placeholder: build again when s07e03b is there')
