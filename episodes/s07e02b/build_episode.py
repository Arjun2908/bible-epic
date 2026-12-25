#!/usr/bin/env python3
"""Builds episodes/s07e02b/episode.json (Daniel 4-5, condensed; a lite unit). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline'); sys.argv += ['', '', '']; sys.path.insert(0, 'episodes/s07e02b')
import author; from author import *
ID = 's07e02b'; a = L('s04e01a'); nb = L('s06e05b')
def ch(name, ref, voice, desc): return {"name": name, "ref": f"refs/REF-{ref}.jpg", "voice": voice, "desc": desc}
C = {'NEBUCH': nb['characters']['NEBUCH'],
 "NEB_50": ch("Nebuchadnezzar at fifty-five", "NEBUCHADNEZZAR-FIFTY", "am_fenrir -2", "Nebuchadnezzar at about fifty-five, the king of Babylon, a tall, massive, broad-shouldered Mesopotamian man with light-brown, lined skin, a square, hard face with a strong hooked nose, heavy grey-black brows and cold, clever black eyes, thick iron-grey hair set in tight rows of curls down to his neck and a long, square-cut iron-grey beard in tight, even rows of curls, wearing a tall, plain, pointed cap of cream felt with one gold band, an ankle-length robe of deep blue wool covered with rows of small gold rosettes and edged with long dark-red fringes, a broad gold belt and leather sandals"),
 "NEB_F": ch("Nebuchadnezzar in the fields", "NEBUCHADNEZZAR-FIELD", "", "Nebuchadnezzar in his madness, a tall, massive, big-boned man of about sixty with sunburnt, dirty light-brown skin, a square face with a strong hooked nose and wide, empty black eyes under heavy grey brows, a huge, wild, matted grey mane that hangs in long, stiff, feather-like strands over his shoulders and back, an uncombed grey beard to his waist, very long, curved, claw-like fingernails, covered from his shoulders to his shins in the ragged, colourless remains of a long robe, barefoot"),
 "DANIEL_50": ch("Daniel at fifty", "DANIEL-FIFTY", "am_michael", "Daniel at about fifty, a slender, upright Judean man with light olive-brown skin, a long, narrow, oval face with a high forehead, high cheekbones, a slender, straight nose, calm, very attentive brown eyes under level dark brows and a small mole on the left cheek, short, neatly cut, wavy black hair greying at the temples and a short, trimmed, black beard with grey in it, wearing an ankle-length long-sleeved robe of plain dark-blue wool with a narrow silver-grey border, a wide cream sash and simple leather shoes"),
 "DANIEL_80": L('s07e02c')['characters']['DANIEL_O'], "DARIUS": L('s07e02c')['characters']['DARIUS'],
 "BELSH": ch("Belshazzar", "BELSHAZZAR", "am_liam", "Belshazzar, the king in Babylon, a handsome, soft, spoiled Mesopotamian man of about thirty-five with light-brown skin, a round, smooth face with a short straight nose, full lips and large, heavy-lidded dark eyes, long black hair in oiled ringlets to his shoulders and a short, square, curled black beard, wearing an ankle-length robe of bright crimson wool with golden stars and white fringes, a golden collar and a golden headband set with blue stones"),
 "QUEENB": ch("the queen", "QUEEN-BABYLON", "bf_emma -1", "the queen of Babylon, a tall, composed Mesopotamian woman of about sixty with light-brown skin, a long, proud face with a fine curved nose, arched grey brows and clear, wise dark eyes, silver-grey hair braided round her head under a thin veil of dark violet, wearing an ankle-length, long-sleeved, high-necked robe of dark violet wool with silver fringes and a narrow silver headband")}
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'NOGORE', 'GRAVE', 'FORMLESS']}
B.update({"NOWRITE": "No writing, no letters and no signs anywhere",
 "BABYLON": L('s06e04a')['blocks']['BABYLON'], "BABSOL": nb['blocks']['BABSOL'],
 "PAL": "a high palace room in Babylon with plain, smooth, cream-plastered walls, a broad band of deep-blue glazed bricks along the foot of the wall, a ceiling of palm beams and woven red-brown hangings; no arches, no round columns, no statues, no writing",
 "PALBG": "Behind there is only a plain, smooth, cream-plastered wall, out of focus",
 "FEASTH": "the great banquet hall of the palace of Babylon: a very wide, high room with plain, smooth, cream-plastered walls and a band of deep-blue glazed bricks, tall bronze lampstands with many small open flames, long low tables; no arches, no round columns, no statues, no writing",
 "WISEB": "wise men of Babylon, five grave men of different ages in ankle-length fringed robes of white, ochre and dark blue, some with long curled beards, some shaven-headed, with tall rounded felt caps",
 "BNOB": "nobles of Babylon, men with curled black beards in long, fringed robes of blue, ochre and crimson, and women in long, fringed, long-sleeved dresses with shawls",
 "TREE": "one gigantic, single tree with an immense, round, dark-green crown full of leaves and golden fruit, so tall that its top touches the clouds, standing alone in the middle of a wide plain",
 "WATCHER": "a tall, solemn figure in a long, plain, shining white robe, seen from behind, the head covered with a white cloth so that no face is seen; no wings",
 "MEADOW": "a wide, green river meadow with grazing oxen under a big sky; no buildings near",
 "GVESS": "golden and silver cups and bowls, plain, wide and old",
 "THEHAND": "a man's hand, only the hand to the wrist, grey-pale, ending at the wrist in soft shadow, no arm and no body"})
VO = {"NE": C['NEB_50']['voice'], "DA": "am_michael", "DO": "am_michael -1", "BE": "am_liam", "QU": "bf_emma -1", "V": "bm_george -2"}
n = 0
def say(c, v, base='N', quotes=(), open_=False, part=None):      # as in s06e03d; part = only this excerpt of the verse
    global n
    t = part or author.bsb.verse('DAN', c, v); segs = []; inq = open_; q = 0; quotes = [quotes] if isinstance(quotes, str) else list(quotes)
    for p in re.split('([“”])', t):
        if p == '“': inq = True
        elif p == '”': inq = False; q += 1
        elif p.strip():
            assert quotes or not inq, (c, v); segs.append({"sp": quotes[min(q, len(quotes) - 1)] if inq else base, "text": p.strip()}); n += len(p.split())
    author._beats.append({"id": f"bdan{c}_{v:02d}", "ref": {"book": 'DAN', "ch": c, "v": [v, v]}, "segs": segs})
for x in [(4, 4, 'NE'), (4, 5, 'NE'), (4, 10, 'NE'), (4, 11, 'NE'), (4, 12, 'NE'), (4, 13, 'NE'), (4, 14, 'NE'), (4, 15, 'NE'), (4, 16, 'NE'), (4, 19, 'N', ('NE', 'DA', 'DA')),
          (4, 22, 'N', 'DA', 1), (4, 25, 'N', 'DA', 1), (4, 26, 'N', 'DA', 1), (4, 27, 'N', 'DA', 1), (4, 29), (4, 30, 'N', 'NE'), (4, 31, 'N', 'V'), (4, 33), (4, 34, 'NE', 'NE'), (4, 37, 'NE'),
          (5, 1), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7, 'N', 'BE'), (5, 8), (5, 10, 'N', 'QU'), (5, 11, 'N', 'QU', 1, "There is a man in your kingdom who has the spirit of the holy gods in him."), (5, 12, 'N', 'QU', 1, "Summon Daniel, therefore, and he will give you the interpretation."),
          (5, 13, 'N', 'BE'), (5, 16, 'N', 'BE', 1), (5, 17, 'N', 'DO'), (5, 18, 'N', 'DO', 1), (5, 20, 'N', 'DO', 1), (5, 22, 'N', 'DO', 1), (5, 23, 'N', 'DO', 1), (5, 24, 'N', 'DO', 1), (5, 25, 'N', 'DO', 1), (5, 26, 'N', 'DO', 1), (5, 27, 'N', 'DO', 1), (5, 28, 'N', 'DO', 1), (5, 29), (5, 30), (5, 31)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
SH = "full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background."
END = " One person only, shown twice, in the same clothes both times. The hands are empty, the lips are closed. {SHEETBG}."
REF('REF-NEBUCHADNEZZAR-FIFTY', "Character reference sheet of the same man twenty years older, {NEB_50}: " + SH + " The same face, bones, eyes and clothes as in the attached portrait, only aged: grey hair, grey beard, deep lines." + END, refs=['NEBUCH'])
REF('REF-NEBUCHADNEZZAR-FIELD', "Character reference sheet of the same man years later, living wild in the open fields, {NEB_F}: " + SH + " The same bones, hooked nose and eyes as in the attached portrait, but no cap, no gold, no curls, no blue robe." + END, refs=['NEBUCH'])
C['DANIEL'] = L('s07e02a')['characters']['DANIEL']
REF('REF-DANIEL-FIFTY', "Character reference sheet of the same man thirty years older, {DANIEL_50}: " + SH + " The same face, bones and eyes as in the attached portrait, only older." + END, refs=['DANIEL'])
REF('REF-BELSHAZZAR', "Character reference sheet of {BELSH}: " + SH + END)
REF('REF-QUEEN-BABYLON', "Character reference sheet of {QUEENB}: " + SH + END)
W = {1: 'Exactly one person', 2: 'Exactly two people', 3: 'Exactly three people', 4: 'Exactly four people', 6: 'Exactly six people'}
Q = " Nobody smiles and no teeth show."
def P(i, prompt, motion='', n=0, tag='T'):       # n = number of people (0 = a group)
    if motion: motion += (f" {W[n]} from the first frame to the last; nobody enters the picture and nobody leaves it." if n else " Nobody enters the picture and nobody is added.") + FROZEN
    S(i, prompt, motion, tag)
# ===== 4:4-16 the dream
P('A04a', "{BABYLON}, in golden evening light, seen from a hill. {NOPEOPLE}. Very wide view.")
P('A04b', "In {PAL}: {NEB_50}, sits at ease on a wide, low seat with cushions and looks out through a square window over his city. {ONE}. {NOHALO}. Medium-wide view.", "He sits quietly and breathes calmly, looking out.", 1)
P('A05a', "Night: {NEB_50}, without his cap, starts up in his bed of carved wood, both hands gripping the blanket, his eyes wide with fear, dim lamplight. {ONE}. {PALBG}. {NOHALO}. Medium view.", "He breathes heavily and stares before him; his hands grip the blanket." + Q, 1)
P('A08a', "In {PAL}: {DANIEL_50}, stands calmly on the left before {NEB_50}, who sits on a high-backed wooden throne on the right and leans forward, troubled. {TWO}. {NOHALO}. Medium-wide view.", "The king speaks quietly; the other man stands like a statue and listens." + Q, 2)
P('A10a', "A dream, painted in soft, unreal light: {TREE}. {NOPEOPLE}. Very wide view.")
P('A11a', "A dream: seen from its foot straight up, the huge trunk of a gigantic tree rises like a tower into the sky, its crown spreads out among the clouds. {NOPEOPLE}. Low angle.")
P('A12a', "A dream: in the broad shade under one gigantic tree rest deer, oxen, a lion, sheep and hares side by side in the grass, many birds in the lowest branches, golden fruit among the leaves. {NOPEOPLE}. Wide view.")
P('A12b', "Close view: two white doves sit by their nest between big green leaves and golden, round fruit on a thick branch in warm light. {NOPEOPLE}.", "One dove turns its head slowly; the leaves stir a little.", 0)
P('A13a', "A dream: {WATCHER}, comes down through a bright opening in dark clouds toward the top of one gigantic tree, small before the wide sky. {ONE}. Very wide view.")
P('A14a', "A dream: one gigantic tree is falling, its trunk cut through, leaves, fruit and broken branches fly through the air; deer and oxen run away, birds rise in a cloud. {NOPEOPLE}. Wide view.")
P('A15a', "A dream: the broad, low stump of a gigantic tree in fresh green grass, two plain bands, one of dark iron and one of bronze, lie tightly round it, dew glitters on the grass in the first light. {NOPEOPLE}. Medium view.")
P('A16a', "Close view of the face of an ox in the dusk beside the tall grass, a dark, quiet eye in which a far evening sky is mirrored. {NOPEOPLE}.", "The ox chews slowly and blinks once.", 0, 'I')
P('A16b', "Close view of {NEB_50}, telling his dream, his face heavy with dread, his eyes looking past us. {ONE}. {PALBG}. {NOHALO}.", "He speaks quietly, his eyes fixed on something far away." + Q, 1)
# ===== 4:19-27 the interpretation
P('B19a', "{DANIEL_50}, stands with lowered head, one hand before his mouth, shaken, unable to speak. {ONE}. {PALBG}. {NOHALO}. Medium view.", "He stands still and slowly lowers his eyes." + Q, 1)
P('B19b', "{NEB_50}, on the throne lifts one calming hand toward {DANIEL_50}, who stands before him. {TWO}. {PALBG}. {NOHALO}. Medium view.", "The king holds his hand lifted and speaks quietly; the other man stands like a statue." + Q, 2)
P('B22a', "Close view of {DANIEL_50}, who has lifted his face and speaks with courage and sorrow. {ONE}. {PALBG}. {NOHALO}. Head and shoulders.", "He speaks quietly, his eyes fixed on someone before him." + Q, 1)
P('B25a', "Close view of {NEB_50}, listening, his jaw set, his black eyes narrowed. {ONE}. {PALBG}. {NOHALO}.", "He listens without a word and breathes heavily." + Q, 1)
P('B26a', "A tender green shoot with two leaves grows out of the bark of an old, broad tree stump bound with one iron band, morning light. {NOPEOPLE}. Close view.")
P('B27a', "{DANIEL_50}, has gone down on one knee before the throne and holds out both open hands pleadingly to {NEB_50}, who looks away. {TWO}. {PALBG}. {NOHALO}. Medium-wide view.", "The kneeling man speaks and holds out his hands; the king sits like a statue and looks away." + Q, 2)
P('B27b', "A thin, poor family, a man, a woman and two children in patched grey wool clothes, sits in the dust outside a high palace wall of tan mud brick and looks up. {FOUR}. {NOHALO}. Medium-wide view.", "They sit still and look up; the woman draws one child closer.", 4, 'I')
# ===== 4:29-33 pride and fall
P('C29a', "Seen from behind and from the side: {NEB_50}, walks alone on the flat roof of his palace at sunset, below him {BABYLON}. {ONE}. {NOHALO}. Wide view.", "He walks slowly two steps on along the roof.", 1)
P('C30a', "{NEB_50}, stands at the edge of the roof with both arms spread over the city, his chin high, proud, the red sun behind him. {ONE}. {NOHALO}. Medium view from below.", "He holds his arms spread and speaks proudly; his robe hangs still." + Q, 1)
P('C31a', "Over the great stepped tower and the roofs of a wide mud-brick city the evening clouds tear open and one cold, white light falls down. {FORMLESS}. {NOPEOPLE}. Very wide view.")
P('C31b', "Close view of {NEB_50}, his mouth still half open, staring upward in sudden terror, cold white light on his face. {ONE}. Only dark evening sky behind him. {NOHALO}.", "He stares upward without moving; his eyes widen." + Q, 1)
P('C33a', "Seen from the side: {BABSOL}, exactly two, hold their spears crosswise before a plain, square palace gate, while the king, without his cap, his iron-grey hair and blue robe in disorder, stumbles away from it into the open field. {THREE}. {NOGORE}. Wide view.", "The man in the blue robe stumbles slowly on, away from the gate; the two soldiers stand like statues.", 3)
P('C33b', "In {MEADOW}: {NEB_F}, on his hands and knees in the wet grass among the oxen, his head bent down to the grass. {ONE}. Grey dawn, dew. Medium-wide view.", "He stays on his hands and knees and lowers his head slowly to the grass; the oxen graze.", 1)
P('C33c', "Close view: two dirty old hands with very long, curved, claw-like nails lie in green grass wet with big drops of dew. {HANDS}: exactly two hands.")
P('C33d', "Night rain over {MEADOW}: {NEB_F}, sits huddled alone under the open sky, his matted grey mane hanging over his face. {ONE}. Wide view.", "He sits huddled and still; thin rain falls.", 1)
# ===== 4:34-37 restored
P('C34a', "Close view of {NEB_F}, lifting his face to the morning sky; his eyes are clear and awake again, full of tears. {ONE}. Only soft morning sky behind him. {NOHALO}.", "He lifts his face a little and breathes deeply; a tear runs down." + Q, 1)
P('C34b', "Seen from behind: {NEB_F}, stands upright in the green meadow, small, both hands lifted toward an immense, golden sunrise. {ONE}. {NOHALO}. Very wide view.", "He stands still with lifted hands.", 1)
P('C36a', "In {PAL}: {NEB_50}, with a quiet, changed face sits on his throne again; before him {BNOB}, bow deeply. {NOHALO}. Medium-wide view.", "The nobles slowly bow a little lower; the king sits like a statue.", 0)
P('C37a', "{NEB_50}, has laid his cap on the floor beside him and kneels alone on the palace roof under a wide morning sky, his head bowed, his hands open. {ONE}. {NOHALO}. Medium-wide view.", "He kneels still and bows his head a little lower.", 1, 'I')
# ===== 5:1-9 the feast and the hand
P('D01a', "Night in {FEASTH}: hundreds of {BNOB}, sit and lie along the tables, eat and drink; at the far end on a raised seat a king in crimson. {NOHALO}. Very wide view from above.")
P('D01b', "{BELSH}, leans back on his raised seat with a full cup in his lifted hand, flushed and laughing, two nobles beside him. {THREE}. {PALBG}. {NOHALO}. Medium view.", "He slowly lifts the cup a little higher; the two others look at him.", 3)
P('D03a', "Servants in short tunics carry in {GVESS}, on wide trays, seen from the side, lamplight glitters on the gold. {FOUR}. {PALBG}. Medium view.", "They walk slowly on with the trays.", 4)
P('D03b', "Close view of {BELSH}, drinking from a wide, old, golden bowl, red wine on his lips, his eyes half closed. {ONE}. {PALBG}. {NOHALO}.", "He slowly lowers the bowl from his lips.", 1)
P('D04a', "Along a shelf in lamplight stand small idols of gold, silver, bronze, iron, wood and stone, stiff bearded figures and bulls with tall caps; before them many lifted hands with wine cups. None looks like a doll or a baby. No faces. {NOWRITE}. Medium view.")
P('D05a', "{THEHAND}, floats before a plain, smooth, cream-plastered wall in the light of a tall bronze lampstand, its forefinger touching the plaster. Nobody else, no arm, no body. The wall is blank. {NOWRITE}. Medium view.", "The hand moves slowly along the wall, its fingertip on the plaster; the wall stays blank. No arm appears.", 0)
P('D06a', "Close view of {BELSH}, his face white as chalk, his mouth open, his eyes wide with horror, staring at something beside us. {ONE}. {PALBG}. {NOHALO}.", "He stares without moving; his lips tremble." + Q, 1)
P('D06b', "Close view: a golden bowl has fallen on a stone floor, dark red wine runs out of it round the hem of a crimson robe. {NOPEOPLE}. No faces.", tag='I')
P('D07a', "{BELSH}, stands swaying, holds on to the table with one hand and points with the other to the wall outside the picture; before him {WISEB}, hurry in. Exactly six people. {PALBG}. {NOHALO}. Medium-wide view.", "The king points and speaks; the five others stand still." + Q, 6)
P('D08a', "{WISEB}, stand helplessly before a plain wall that lies outside the picture on the right, lamplight on their puzzled faces, one shakes his head, one holds his beard. Exactly five people. {NOWRITE}. {NOHALO}. Medium view.")
# ===== 5:10-16 the queen, Daniel
P('E10a', "Through a high, square doorway {QUEENB}, comes into the hall, calm and upright; frightened {BNOB}, make way for her. {NOHALO}. Medium-wide view.", "She walks two slow steps forward; the others stand still.", 0)
P('E11a', "Close view of {QUEENB}, speaking calmly and firmly. {ONE}. {PALBG}. {NOHALO}.", "She speaks quietly." + Q, 1)
P('E12a', "Night in a small, plain, whitewashed room: {DANIEL_80}, kneels by an open square window and prays; a messenger with a torch stands in the door behind him. {TWO}. {NOHALO}. Medium-wide view.", "The old man slowly lifts his head; the messenger stands like a statue.", 2, 'I')
P('E13a', "In {FEASTH}: {DANIEL_80}, walks in slowly and alone down the middle between the silent tables; all faces are turned to him. {NOHALO}. Wide view.", "He walks slowly on; the others sit still.", 0)
P('E13b', "{BELSH}, on the left, pale, leans forward from his seat and speaks to {DANIEL_80}, who stands quite calmly before him on the right. {TWO}. {PALBG}. {NOHALO}. Medium view.", "The king speaks; the old man stands like a statue: he never speaks." + Q, 2)
P('E16a', "Close view: a folded purple robe and on it a heavy golden chain lie on the two open hands of a kneeling servant, held out toward us. {HANDS}: exactly two hands.")
# ===== 5:17-28 the interpretation
P('F17a', "{DANIEL_80}, turns the purple robe and the golden chain away with one quiet, flat hand; a kneeling servant holds them. {TWO}. {PALBG}. {NOHALO}. Medium view.", "The old man holds his hand up quietly; the servant stays on his knees.", 2)
P('F18a', "Close view of {DANIEL_80}, speaking with calm, fearless dignity, lamplight on his white beard. {ONE}. {PALBG}. {NOHALO}. Head and shoulders.", "He speaks quietly." + Q, 1)
P('F20a', "Painted as something remembered, pale and hazy: a plain, square, block-shaped wooden throne with a low, flat-topped back stands empty in a great dark hall, a pointed cream felt cap with a gold band lies on the floor before it. No points, no spires, no arches, no columns. {NOPEOPLE}. Wide view.")
P('F22a', "{DANIEL_80}, stands upright and points with one stretched arm at {BELSH}, who shrinks back in his seat. {TWO}. {PALBG}. {NOHALO}. Medium view.", "The old man keeps his arm stretched out and speaks; the king sits still and pale." + Q, 2)
P('F23a', "Close view across a table: {GVESS}, half full of dark wine, among spilled fruit and bread, in dying lamplight. {NOPEOPLE}.")
P('F23b', "Close view of {BELSH}, his hand pressed on his own chest, breathing hard, sweat on his forehead. {ONE}. {PALBG}. {NOHALO}.", "He breathes heavily, his hand on his chest." + Q, 1, 'I')
P('F24a', "{DANIEL_80}, seen from behind, stands alone before a high, lamplit, cream-plastered wall and looks up at it; the wall lies in shadow above him and shows only a few faint, shapeless scratches. {ONE}. {NOWRITE}. {NOHALO}. Wide view.", "He stands still and looks up.", 1)
P('F25a', "Many faces of {BNOB}, in lamplight, all turned to the same side, silent, in dread, wine cups forgotten in their hands. {NOHALO}. Medium-close view.")
P('F26a', "Close view: the last grains of pale sand slip from an old, open hand onto a dark stone floor. {HANDS}: exactly one hand.", tag='I')
P('F27a', "Close view of a simple pair of bronze balance scales against darkness: the left pan has sunk deep under a grey stone weight, the right pan hangs high in the air and is empty. {NOPEOPLE}. {NOWRITE}.")
P('F28a', "Night: seen from the city wall of Babylon, a huge army with countless torches crosses the shallow bed of a broad river toward the city. {NOGORE}. Very wide view.")
# ===== 5:29-31
P('G29a', "{DANIEL_80}, stands grave and unmoved in a purple robe that two servants have laid over his shoulders, a golden chain round his neck. {THREE}. {PALBG}. {NOHALO}. Medium view.", "He stands like a statue; the two servants step back a little.", 3)
P('G30a', "Night in a palace corridor: {BABGUARD}, seen from behind, run with torches toward an open door; long shadows on the wall. {NOGORE}. Medium-wide view.")
P('G30b', "The banquet hall, empty and dark: overturned tables, a golden headband set with blue stones lies on the stone floor, the last lamp goes out with a thread of smoke. {NOPEOPLE}. {NOGORE}. Medium-wide view.")
P('G31a', "At daybreak {DARIUS}, walks up a broad flight of steps to an empty throne, between rows of soldiers with tall spears. {NOGORE}. {NOHALO}. Wide view.", "He walks slowly one step up; the soldiers stand like statues.", 0)
P('G31b', "Sunrise over {BABYLON}, quiet, under an immense, golden sky. {NOPEOPLE}. Very wide view.")
B['BABGUARD'] = "foreign soldiers, bearded men in long-sleeved tunics and soft felt caps with short spears"
# ===== compile phase: only existing paintings; the pictures that were never made are replaced under their own ids (see extras.py)
import extras as X
WHO = {'neb': 'Nebuchadnezzar', 'bel': 'Belshazzar', 'que': 'the queen', 'dan': 'Daniel in his old age', 'dar': 'King Darius'}; sel = json.load(open(f'episodes/{ID}/selects.json')); new = {}
for i, v in X.P.items(): new[i] = 'Portrait of ' + WHO[next(k for k in ('neb', 'bel', 'que', 'dan', 'dar') if v[0] is getattr(X, k, None) or any(v[0] is getattr(X, k + n, None) for n in '12'))] + ', cut from his or her character sheet (extras.py)'
for i, (s, k) in X.T.items(): new[i] = f'The other take of {s} (take {k}, extras.py)'
for i, s in X.B.items(): new[i] = f'Borrowed from s06e03e {s} (extras.py)'
new['D05c'] = 'The hand at the wall, cut from D05b (extras.py)'
author._stills[:] = [s for s in author._stills if s['id'] not in new and s['id'] in sel and s['id'] not in ('G30a',)]
for i, d in new.items(): S(i, d, '', 'I', refs=[])
author._stills.sort(key=lambda s: ('REF' not in s['id'], s['id'])); author._clips.clear(); sel.update({i: 1 for i in new}); json.dump(sel, open(f'episodes/{ID}/selects.json', 'w'))
notes = ["Text: Daniel 4:4-5, 10-16, 19, 22, 25-27, 29-31, 33-34, 37; 5:1, 3-8, 10, 11a, 12b, 13, 16-18, 20, 22-31; one beat per verse, cut from the BSB by program. Only 5:11 and 5:12 are partial. A condensed tier 2 unit (lite).",
 "COMPILE PHASE: generation ended before 38 of the 71 pictures and all clips were made. The film uses the 27 finished paintings, portraits cut from the character sheets, second takes and two landscapes of s06e03e. Nebuchadnezzar is shown as on his sheet (about thirty-five; Daniel 4 gives no date), Daniel's face only in chapter 5, where he is old.",
 "LEFT OUT: the greeting (4:1-3), the wise men who fail (4:6-7), 4:8-9, 17-18 and 20-21, 23-24 (repeat the dream), 28, 32 (repeats 25), 35-36; 5:2, 9, 14-15, 19, 21 (repeats chapter 4).",
 "Speakers: N narrator, NE Nebuchadnezzar (tells 4:4-16 and 34-37 himself, as in the text), DA Daniel at about fifty, V the voice from heaven, BE Belshazzar, QU the queen, DO Daniel at about eighty.",
 "Still ids: A = 4:4-16, B = 4:19-27, C = 4:29-37, D = 5:1-8, E = 5:10-16, F = 5:17-28, G = 5:29-31, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: NEB_50 and NEB_F (from REF-NEBUCHADNEZZAR of s06e05b), DANIEL_50 (from REF-DANIEL-YOUNG of s07e02a); DANIEL_80 is DANIEL_O and DARIUS is that of s07e02c, BELSH, QUEENB. Ages are I: Daniel 4 is not dated, Daniel 5 plays about sixty-six years after his exile.",
 "5:5 the hand is shown without a body and the wall without readable writing: the words are only spoken (5:25). 4:13 the watcher is seen from behind, without wings. 4:33 he is covered by rags. 5:2 'his father' is spoken as written; how the two kings are related is not discussed, nor who the queen and Darius the Mede are. 5:30: no killing is shown. 5:28: how the city fell is not told here; the army at the river is I.",
 "The seven times (4:16, 25) are not counted in the pictures."]
finish(ID, "The Writing on the Wall", "Daniel 4-5 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: from Daniel 4 and 5.", "Verses are selected.", "The imagery is artistic interpretation."], a['style'].replace("The land of Canaan in the time of Joshua, more than three thousand years ago: where people are described they are Israelites or Canaanites of that time", "Babylon more than two thousand five hundred years ago: where people are described they are people of that time and place"), takes=2)
