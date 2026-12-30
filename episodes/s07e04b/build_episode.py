#!/usr/bin/env python3
"""Builds episodes/s07e04b/episode.json (Nehemiah 7-9, selected verses). Run from the repo root. New pictures by the free painter; the prayer of chapter 9 retells Genesis to Kings and borrows the pictures of those films."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e04b'; C = {}; a = L('s07e04a'); B = {k: a['blocks'][k] for k in ['NEH', 'HANANI', 'TOWNJ', 'JUDS']}
B.update({
 "EZRA": "Ezra the priest and scribe, a Judean man of about fifty with olive-brown skin, a high forehead, a strong, straight nose and a full, wavy, dark beard with two broad grey streaks, wearing a plain, wound, cream linen head cloth, an ankle-length robe of dark-brown wool, a cream sash and a cream mantle with a narrow blue border",
 "SQUARE": "a wide square of beaten earth before a high wall of rough, pale limestone blocks with one plain, rectangular gateway under a flat stone beam, low, flat-roofed, windowless stone houses at the sides",
 "PLAT": "a high, plain platform of fresh wooden beams",
 "LEVS": "Levites, bearded men in ankle-length robes of plain white linen with woven sashes and white head cloths",
 "SACK": "Judeans in rough, dark-brown sackcloth with grey dust on their hair and faces",
 "SCR": "a large leather scroll rolled on two plain wooden rods",
})
VO = {"NE": "am_michael", "PE": "am_echo", "LV": "bm_fable -1", "LW": "am_liam"}
Q = {('NEH', 8, 6): 'PE', ('NEH', 8, 9): 'NE', ('NEH', 8, 10): 'NE', ('NEH', 8, 15): 'LW'}; Q.update({('NEH', 9, v): 'LV' for v in range(5, 39)})
beats([('NEH', 7, 1, 2), ('NEH', 7, 4, 4), ('NEH', 8, 1, 3), ('NEH', 8, 5, 6), ('NEH', 8, 8, 10), ('NEH', 8, 12, 12), ('NEH', 8, 14, 17), ('NEH', 9, 1, 3), ('NEH', 9, 5, 7), ('NEH', 9, 9, 9), ('NEH', 9, 11, 13), ('NEH', 9, 15, 15),
       ('NEH', 9, 17, 19), ('NEH', 9, 21, 21), ('NEH', 9, 24, 24), ('NEH', 9, 26, 27), ('NEH', 9, 30, 33), ('NEH', 9, 38, 38)], Q)
for b in author._beats:
    for s in b['segs']:
        if s['sp'] == 'N' and b['id'].startswith('bneh7'): s['sp'] = 'NE'
def P(i, prompt, tag='T'): S(i, prompt, '', tag)

# ===== A: chapter 7
P('A01a', "Early morning: two gatekeepers with wooden staffs stand before a tall new double door of cedar planks in a strong gateway of golden limestone. Two men. Medium-wide view.")
P('A01b', "A choir of twelve {LEVS}, stands on a stone stair and sings, two of them with small wooden harps. Medium-wide view.")
P('A02a', "{NEH}, lays a big wooden key on a cord into the hands of {HANANI}, in a stone gateway. Two men. Medium view.")
P('A02b', "Close view of an older Judean commander of about fifty-five with a grey beard, honest, steady eyes and a plain leather cap, one hand on his heart. One man.")
P('A04a', "Inside the new wall: a wide, almost empty hill town, grass growing between the ruins of houses, only a few smoking hearths. Evening light. Very wide view.")
P('A04b', "One small Judean family carries bundles through a silent lane of roofless stone houses. Four people. Wide view.", 'I')

# ===== B: chapter 8
P('B01a', "From all sides crowds of {JUDS}, stream into {SQUARE}, in the pale light before sunrise. Very wide view.")
P('B01b', "Three old men of Judah lift their hands toward {EZRA}, and beg him for something with shining eyes. Four men. Medium view.")
P('B01c', "Close view: the hands of a scribe in cream sleeves lift {SCR}, out of a long clay jar.")
P('B02a', "{EZRA}, carries {SCR}, in both arms like a child through a lane that opens in the crowd; everyone turns to him. Medium-wide view.")
P('B02b', "Close view of a row of listening faces: a grandmother, a young father with a little girl on his shoulders and a boy of ten. Four people. First sunlight.")
P('B03a', "{EZRA}, stands on {PLAT}, high above a great crowd in {SQUARE}, and reads from the open scroll in the golden light of sunrise. Wide view.")
P('B03b', "Close view: the finger of a scribe moves along the inside of a leather scroll that lies turned away from us in the sun.")
P('B03c', "High noon: the same great crowd still stands in {SQUARE}, silent and unmoving, short shadows at their feet. Seen from high above. Very wide view.")
P('B05a', "Low view: {EZRA}, on {PLAT}, spreads his arms and opens {SCR}, against a bright morning sky. One man.")
P('B05b', "Thousands of {JUDS}, rise to their feet all at once in {SQUARE}. Wide view.")
P('B06a', "A forest of lifted, open hands in the morning sun, and above them, small on his platform, {EZRA}. Wide view.")
P('B06b', "{JUDS}, kneel and bow down with their foreheads on the paving stones, row behind row. Medium-wide view.")
P('B08a', "Four {LEVS}, walk among the seated crowd; one of them kneels beside an old woman and explains something to her with gentle hands. Medium view.")
P('B08b', "Close view of the face of a young Judean shepherd in the moment when he understands: wide eyes, parted lips. One person.")
P('B09a', "{JUDS}, weep in the crowd, a mother covers her face, an old man leans on his son's shoulder. Medium view.")
P('B09b', "{NEH}, on the left, and {EZRA}, on the right, stand side by side on {PLAT}, and stretch out calming hands to the people. Two men. Medium view.")
P('B09c', "Close view: a Levite in white linen gently wipes the tears from the cheek of an old Judean woman with his sleeve. Two people.")
P('B10a', "{NEH}, bends down from the platform with a warm smile and lifts up a weeping old man by the hand. Two men. Medium view.")
P('B10b', "Close view of the kind, joyful face of {NEH}, in full sunlight. One man.")
P('B10c', "A Judean mother carries a covered bowl of steaming food to the low door of a poor widow, who stretches out both hands. Two women. Medium view.", 'I')
P('B12a', "Long rows of {JUDS}, sit on mats in {SQUARE}, with bread, figs, roasted meat and clay cups, and laugh together. Wide view.")
P('B12b', "Close view: hands of old and young people pass round a flat loaf of bread and a bunch of dark grapes.")
P('B14a', "{EZRA}, sits on a stone bench with an open scroll on his knees, and eight grey-bearded family fathers bend round him and look in with astonishment. Medium view.")
P('B14b', "Close view of an old family father who lifts his eyes from a scroll with a sudden smile and points out of the window to a green tree. One man.")
P('B15a', "A young Levite in a white linen robe stands on a stone step in a village lane and calls out to the people with a hand at his mouth. Medium-wide view.")
P('B15b', "Men, women and children cut green branches from old olive trees and palm trees on a sunny hillside. Wide view.")
P('B15c', "Close view: a bronze knife cuts a branch of glossy green myrtle; a child's hands hold the bundle.")
P('B16a', "A happy procession of {JUDS}, comes in through the city gate, so loaded with green branches that they look like a walking wood. Medium-wide view.")
P('B16b', "On the flat roof of a stone house a father and three children bind green branches into a small leafy hut. Four people. Medium view.")
P('B17a', "Evening: {TOWNJ}, green leafy huts on every flat roof and small lamps burning in all of them. Very wide view.")
P('B17b', "Night inside a leafy hut: a Judean family sits round a small clay lamp, the children asleep, stars shining through the leaves. Five people. Medium view.")
P('B17c', "Close view of an old, blind man of Judah who touches the leaves above his head and smiles with wet eyes. One man.", 'I')

# ===== C: chapter 9
P('C01a', "Under a grey sky a great crowd of {SACK}, stands silent in {SQUARE}. Wide view.")
P('C01b', "Close view: a hand lets grey earth fall on the bowed, dark hair of a man in rough sackcloth.")
P('C02a', "A row of {SACK}, men and women, stand with bowed heads, one hand on the breast. Medium view.")
P('C02b', "Close view of a proud old man of Judah whose face breaks in shame, tears running into his white beard. One man.")
P('C03a', "{SACK}, kneel close together on the paving, while one Levite in white linen reads from an open scroll before them. Medium-wide view.")
P('C03b', "Evening: a Judean father and his son kneel side by side in sackcloth and bow until their foreheads touch the stone. Two people. Medium view.")
P('C05a', "Eight {LEVS}, stand in a row on a stone stair, lift their hands and call out over the crowd; the first sunbeam breaks through the grey clouds. Medium-wide view.")
P('C05b', "Low view of the old leader of the Levites with a long white beard and a white linen head cloth, his face lifted, his mouth open in praise. One man. Bright sky behind.")
R('C06a', 's01e01a', 'B2'); R('C06b', 's01e01b', 'D1'); R('C06c', 's01e01a', 'E2'); R('C06d', 's01e01a', 'G3')
R('C07a', 's02e01a', 'A1'); R('C07b', 's02e01a', 'D2')
R('C09a', 's03e01a', 'A11c'); R('C09b', 's03e02b', 'M19c')
R('C11a', 's03e02b', 'M16b'); R('C11b', 's03e02b', 'M22a'); R('C11c', 's03e02b', 'M27c')
R('C12a', 's03e02c', 'P22b'); R('C12b', 's03e05e', 'E21a')
R('C13a', 's03e03a', 'A20a'); R('C13b', 's03e03d', 'A15a')
R('C15a', 's03e02d', 'P14a'); R('C15b', 's03e02d', 'Q06c'); R('C15c', 's02e01c', 'R2')
P('C17a', "Close view of three hard, stubborn faces of men in dusty desert clothes who turn away with folded arms. Three men. Hot desert light.")
R('C17b', 's03e02c', 'P24b')
P('C17c', "Night in the desert: a wide camp of brown tents sleeps, and over all of it lies a soft, golden, formless light like a wide blanket. Very wide view.")
R('C18a', 's03e03d', 'A04e'); R('C18b', 's03e03d', 'A06d')
R('C19a', 's03e05b', 'F17b'); R('C19b', 's03e02b', 'M19b')
P('C21a', "Close view: worn but whole leather sandals on strong brown feet walk over hot desert gravel.")
P('C21b', "An old Israelite man and his grown grandson in dusty wool mantles walk side by side through an endless desert at sunrise. Two men. Wide view.")
R('C24a', 's04e01a', 'E18a'); R('C24b', 's04e01a', 'G20b')
P('C26a', "A rich man of ancient Israel throws a leather scroll over his shoulder behind him and walks away laughing with two friends. Three men. Medium view.")
P('C26b', "An old prophet in a rough, dark mantle is pushed back by an angry crowd before a stone gate, his hands lifted in warning. Medium view.")
R('C27a', 's04e02c', 'A01b'); R('C27b', 's04e02e', 'A10a'); R('C27c', 's04e02c', 'B22b')
P('C30a', "An old prophet stands alone in the rain in an empty street and calls; all the doors and shutters are closed. One man. Wide view.")
R('C30b', 's06e05c', 'A09c')
R('C31a', 's06e05b', 'B14a')
P('C31b', "A tiny green shoot grows out of the burnt stump of an old olive tree in soft morning light. Close view.")
P('C32a', "{LEVS}, and behind them {SACK}, stretch out their hands to the sky with pleading faces. Medium-wide view.")
R('C32b', 's06e03a', 'B20b')
P('C32c', "Close view of a tired old Judean man in sackcloth, a scar on his cheek, looking straight at us. One man.")
P('C33a', "{SACK}, kneel in long rows with their faces to the ground under a clearing evening sky. Wide view.")
P('C38a', "{NEH}, sits at a wooden table and presses his seal into a small lump of wet clay on a rolled leather document; priests and nobles stand waiting round him. Medium view.")
P('C38b', "Close view from above: a rolled leather document tied with cord, and on the cord a long row of small clay seals.")

NOTES = [
 "Text: selected whole verses of Nehemiah 7-9, cut from the BSB by program: 7:1-2, 7:4, 8:1-3, 8:5-6, 8:8-10, 8:12, 8:14-17, 9:1-3, 9:5-7, 9:9, 9:11-13, 9:15, 9:17-19, 9:21, 9:24, 9:26-27, 9:30-33, 9:38. The register of chapter 7, the lists of names and the rest of the prayer are left out.",
 "NE Nehemiah (who tells chapter 7 himself), N the narrator, PE the people, LW the message of 8:15, LV the Levites of 9:5, who pray 9:5-38.",
 "The prayer of chapter 9 retells the story from creation to the exile. Its pictures are borrowed from the films of those chapters (list \"reuse\"); the clips belong to them.",
 "9:17 'a leader to return them': spoken, not painted. God is never pictured: light, cloud, fire. Still ids: A = chapter 7, B = 8, C = 9, then verse and letter.",
]
finish(ID, "The Joy of the LORD", "Nehemiah 7-9", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Nehemiah 7 to 9.", "Faces, clothing and some gestures are dramatized."], a['style'], takes=1)
json.dump({"letters": {"A": "bneh7_", "B": "bneh8_", "C": "bneh9_"}, "sort": True,
 "cues": {"tension": ["C26b", "C30b"], "swell": ["B06a", "C06a"], "strike": "C11c", "resolve": "C38b"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
