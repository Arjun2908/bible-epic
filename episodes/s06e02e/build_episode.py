#!/usr/bin/env python3
"""Builds episodes/s06e02e/episode.json (2 Kings 11-12 with 2 Chronicles 24:15-22, condensed; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's06e02e'; t = L('s05e06c'); d = L('s06e02d'); f = L('s06e01f')
C = {'TEMPLE_P': t['characters']['TEMPLE_P'], 'AHAZ_J': d['characters']['AHAZ_J'], 'HAZAEL': L('s06e02c')['characters']['HAZAEL'],
 'ATHALIAH': {"name": "Athaliah the queen", "ref": "refs/REF-ATHALIAH.jpg", "voice": "bf_emma -1",
  "desc": "Athaliah, the queen mother of Judah, a tall, gaunt, commanding woman of about fifty with fair olive skin, a long, hard, handsome face with high, painted black brows, a narrow, curved nose, cold green-grey eyes and thin lips, jet-black hair with one white streak pinned up under a plain, wide gold circlet, wearing an ankle-length, long-sleeved robe of black-violet wool with a broad gold-coloured border and a dark-green mantle"},
 'JEHOIADA': {"name": "Jehoiada the priest", "ref": "refs/REF-JEHOIADA.jpg", "voice": "bm_lewis -2",
  "desc": "Jehoiada the priest, a very old but strong and upright Israelite man with warm olive-brown, deeply wrinkled skin, a broad, noble forehead, a large straight nose, clear dark eyes under thick white brows and a very long, thick, snow-white beard to his belt, wearing an ankle-length, long-sleeved robe of white linen, over it a plain, sleeveless, knee-length robe of blue wool, a woven sash of blue and scarlet and a wound turban of white linen, barefoot"},
 'JOASH_BOY': {"name": "Joash as a boy", "ref": "refs/REF-JOASH-BOY.jpg", "voice": "",
  "desc": "Joash, a small, delicate boy of seven with a pale olive skin from years indoors, a round face with a pointed chin, very large, serious dark-brown eyes, a small mole on his left cheek and soft, straight, dark-brown hair cut level with his ears, wearing a plain, ankle-length, long-sleeved tunic of cream wool with a blue belt, barefoot"},
 'JOASH': {"name": "Joash king of Judah", "ref": "refs/REF-JOASH-KING.jpg", "voice": "am_liam -1",
  "desc": "Joash king of Judah, a soft, slightly plump man of about forty with pale olive skin, a round, sensitive, uncertain face with a pointed chin, very large dark-brown eyes with shadows under them, a small mole on his left cheek, short, straight, dark-brown hair cut level above his ears with an even fringe on his forehead, and a clean-shaven face without any beard, wearing a narrow gold band round his head, an ankle-length robe of pale ochre linen and a long mantle of dark crimson wool with a blue border, leather sandals"}}
B = {k: t['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'THRONE', 'WORKM', 'OFFIC', 'PRIESTS', 'COURT', 'NOBLOOD']}
B['THALL'] = t['blocks']['THALL']; B['JERU'] = f['blocks']['JERU']; B['BTEMP'] = d['blocks']['BTEMP']
B.update({
 "TWALL": "Behind there is only one smooth, plain wall of large, squared, pale golden stone blocks that fills the whole background from edge to edge: no sky, no hills, no landscape, no columns",
 "BEDROOM": "a small, low, windowless storeroom for bedding with walls of plain pale stone, full of rolled mattresses, woollen blankets and folded linen, lit by one tiny, open clay oil lamp",
 "SIDEROOM": "a small, narrow side chamber of the temple with walls of plain cedar boards, one small, high window, a mat and a low bed",
 "GUARDS": "temple guards, strong bearded men of Judah between twenty-five and fifty in knee-length tunics of undyed cream and grey wool with plain brown leather corselets and plain round bronze caps",
 "COMM": "five commanders of the guard, hard, weather-beaten bearded men between thirty-five and fifty-five in brown leather corselets over dark-blue tunics, bareheaded",
 "JUD": "people of Judah, men with warm olive-brown skin and dark beards in knee-length wool tunics of cream, brown and grey and women in ankle-length long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves",
 "AUNT": "Jehosheba, a brave young noblewoman of about twenty-five with a fine oval face, dark, watchful eyes and dark-brown hair under a pale rose linen head shawl, in an ankle-length long-sleeved dress of rose-brown wool",
 "NURSE": "the nurse, a plump, kind woman of about forty in a grey dress and a white head scarf",
 "BABY": "a baby boy of about one year with soft dark hair, wrapped in a cream blanket",
 "ZECH": "Zechariah son of Jehoiada, a priest of about fifty with a broad, noble forehead, a straight nose, clear dark eyes and a full, grey-streaked black beard, in an ankle-length robe of white linen with a white sash and a white linen cap, barefoot",
 "CHEST": "a plain, sturdy, knee-high wooden chest with one round hole bored in the middle of its closed lid",
 "SILVER": "small, rough, broken lumps of raw silver, uneven like pebbles, no coins",
 "ARAM": "Aramean soldiers with curled black beards in knee-length tunics of dark red and ochre with scale corselets, pointed bronze caps and round shields",
})
VO = {"JH": "bm_lewis -2", "AT": "bf_emma -1", "CR": "am_echo", "JK": "am_liam -1", "Z": "am_eric", "ZG": "am_eric"}
K = '2KI'
def part(b, ch, x, y, sp={}, skip=()): beats([(b, ch, x, y)], {(b, ch, v): w for v, w in sp.items()}, skip={(b, ch, v) for v in skip})
def say(b, ch, v, who):      # a verse from the middle of a speech
    x = bsb.verse(b, ch, v).replace('“', '').replace('”', '').strip(); author._beats.append({"id": f"b{b.lower()}{ch}_{v:02d}", "ref": {"book": b, "ch": ch, "v": [v, v]}, "segs": [{"sp": who, "text": x}]})
def first(i, *keep):
    b = next(b for b in author._beats if b['id'] == i); full = bsb.verse(b['ref']['book'], b['ref']['ch'], b['ref']['v'][0]); assert all(k in full for k in keep), i; b['segs'] = [{"sp": 'N', "text": k} for k in keep]
part(K, 11, 1, 4)
beats([(K, 11, 5, 5)], {(K, 11, 5): 'JH'}); first('b2ki11_05', "and commanded them,")
say(K, 11, 8, 'JH'); part(K, 11, 9, 9); first('b2ki11_09', "So the commanders of hundreds did everything that Jehoiada the priest had ordered.")
part(K, 11, 10, 21, {12: 'CR', 14: 'AT', 15: 'JH'})
part(K, 12, 2, 2); part(K, 12, 4, 4, {4: 'JK'}); part(K, 12, 6, 7, {7: 'JK'})
first('b2ki12_04', "Then Joash said to the priests,") ; b4 = next(b for b in author._beats if b['id'] == 'b2ki12_04')
b4['segs'].append({"sp": 'JK', "text": "Collect all the money brought as sacred gifts into the house of the LORD"}); say(K, 12, 5, 'JK')
author._beats.insert([b['id'] for b in author._beats].index('b2ki12_04') + 1, author._beats.pop())
part(K, 12, 9, 12); part(K, 12, 15, 15)
part('2CH', 24, 15, 15); part('2CH', 24, 17, 22, {20: 'Z', 22: 'Z'})
part(K, 12, 17, 18); part(K, 12, 20, 21)
first('b2ki12_21', "And they buried him with his fathers in the City of David, and his son Amaziah reigned in his place.")
print(sum(len(s['text'].split()) for b in author._beats for s in b['segs']), 'words,', len(author._beats), 'beats')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
for k, r in [('ATHALIAH', 'REF-ATHALIAH'), ('JEHOIADA', 'REF-JEHOIADA'), ('JOASH_BOY', 'REF-JOASH-BOY'), ('JOASH', 'REF-JOASH-KING')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.", refs=[])

# ===== A: 2 Kings 11
P('A01a', "In {THALL}, at dusk: {ATHALIAH}, stands before a stretcher covered from end to end with a plain dark cloth, on which lies one plain, wide gold circlet; her face is stone. {ONE}. {NOWRITE}. {NOBLOOD}. Medium view.")
P('A01b', "Portrait of the face of {ATHALIAH}, half in shadow, cold and resolved, her eyes looking to the side. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. A dark wall behind her.")
P('A01c', "Night: armed men with torches, seen from behind as black shapes, hurry up a broad stone staircase of a palace toward a closed cedar door. {NOBLOOD}. {NOWRITE}. Medium-wide view.")
P('A02a', "In a dark palace passage {AUNT}, presses {BABY}, close against her under her shawl and looks back over her shoulder in fear; torchlight flickers far behind her on the wall. {TWO}: a woman and a baby. {NOBLOOD}. Medium view.")
P('A02b', "In {BEDROOM}: {NURSE}, sits on the floor behind a wall of rolled mattresses and holds {BABY}, asleep in her arms; {AUNT}, kneels beside her with a finger on her lips. {THREE}: two women and a baby. Medium view.")
P('A02c', "Close view through the narrow gap of a door: a dark stone passage in torchlight, the hem of a black-violet robe with a broad gold-coloured border just goes by. No face. {NOWRITE}.", 'I')
P('A03a', "{TEMPLE_P}, stands silent under a night sky; in one of the small chambers on its side burns one tiny light. {NOPEOPLE}. Wide view.")
P('A03b', "In {SIDEROOM}: a small boy of about four with dark hair in a cream tunic sits on the mat and plays with little wooden animals, while {NURSE}, mends a garment beside him. {TWO}: a boy and a woman. A beam of daylight from the small, high window. Medium view.", 'I')
P('A03c', "In {THALL}: {ATHALIAH}, sits upright on {THRONE}, alone, both hands on the arms of the chair; long rows of {OFFIC}, stand before her with bowed heads. {NOWRITE}. Wide view.")
P('A04a', "At night {COMM}, enter through a small side door into the temple court one after the other; {JEHOIADA}, holds the door and lets them in. One clay oil lamp. {GRAVE}. {TWALL}. Medium view.")
P('A04b', "In a room with walls of cedar boards {COMM}, lay their right hands together over a closed leather scroll that {JEHOIADA}, holds out to them, and swear. {GRAVE}. {NOWRITE}. Exactly six men. One small clay oil lamp. Medium view.")
P('A04c', "{JEHOIADA}, draws aside a plain woollen curtain, and behind it stands {JOASH_BOY}, holding on to the old man's robe and looking up; two bearded commanders in leather corselets sink to their knees, speechless. {FOUR}: an old priest, a small boy and two soldiers. {NOHALO}. Dim lamp light. Medium view.")
P('A08a', "{JEHOIADA}, speaks with a raised hand to {COMM}, who listen with set faces, their arms at their sides. Exactly six men. Dark cedar boards behind. {NOWRITE}. Medium view.")
P('A09a', "Grey Sabbath morning: long columns of {GUARDS}, come from two sides into {COURT}, and stand in ranks, in complete silence. No weapons yet. Seen from above. Wide view.")
P('A10a', "{JEHOIADA}, takes an old bronze-headed spear and a round, old bronze shield, dull with age, from a wall and hands them to a commander in a leather corselet, who receives them with both hands. {TWO}: two men. {NOWRITE}. Cedar boards behind. Medium view.")
P('A10b', "Close view: a row of old, dented round bronze shields and spears leans against a wall of cedar boards, one beam of morning light falls on them. {NOPEOPLE}. {NOWRITE}.", 'I')
P('A11a', "Before {TEMPLE_P}, a wide, dense half ring of {GUARDS}, with spears and round shields stands from one corner of the building to the other, facing outward. Seen from the front. Very wide view.")
P('A12a', "Out of a tall door overlaid with gold {JEHOIADA}, leads {JOASH_BOY}, by the hand into the morning light. {TWO}: an old priest and a small boy. {NOHALO}. {TWALL}. Medium-wide view.")
P('A12b', "{JEHOIADA}, bends down and lays a narrow gold crown on the dark hair of {JOASH_BOY}, who stands quite still with wide eyes. {TWO}. {NOHALO}. {TWALL}. Medium close view.")
P('A12c', "Close view: a small boy's two hands hold a closed leather scroll that is much too big for him against a plain cream tunic. {HANDS}: exactly two hands. {NOWRITE}.")
P('A12d', "A great crowd of {GUARDS}, and {JUD}, clap their hands and shout for joy, all looking up to the right to someone outside the picture. Morning sun on their faces. {NOHALO}. Medium-wide view.")
P('A13a', "{ATHALIAH}, on a terrace of the palace turns her head, listening, alarmed, one hand on the stone wall. {ONE}. Pale morning sky behind her. Medium view.")
P('A14a', "Beside one gigantic, round, smooth bronze pillar, of which only the lower part is seen, stands {JOASH_BOY}, small and upright with a narrow gold crown on his head; two commanders in leather corselets and two {PRIESTS}, with long, straight silver trumpets stand beside him. Exactly five people. {NOHALO}. {TWALL}. Medium-wide view.")
P('A14b', "Seen from behind: {ATHALIAH}, has stopped at the edge of a rejoicing crowd and stares over the heads toward a small crowned boy who stands far away beside a tall bronze pillar. Wide view.")
P('A14c', "{ATHALIAH}, tears the front of her black-violet robe with both hands and screams, her face twisted with rage. {ONE}. Out of focus behind her a wall of soldiers with spears. Medium close view.")
P('A15a', "{JEHOIADA}, stands on a high stone step, stretches out one arm and points away to the right, stern and calm; before him {COMM}, turn to obey. Exactly six men. {TWALL}. Medium-wide view.")
P('A15b', "Two long rows of {GUARDS}, with lowered eyes form a narrow lane, through which {ATHALIAH}, walks alone, upright, her torn robe trailing. {NOBLOOD}. {COURT}. Medium-wide view.")
P('A16a', "An empty stone gateway for horses beside a palace wall, straw on the paving, a frightened riderless horse, and on the ground one plain, wide gold circlet in the dust. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}. Medium view.")
P('A17a', "{JEHOIADA}, stands in the middle with both arms spread wide; on his right stands {JOASH_BOY}, with a narrow gold crown, on his left a dense crowd of {JUD}, all with lifted right hands. {NOHALO}. {TWALL}. Wide view.")
P('A18a', "In {BTEMP}: a crowd of men of Judah in brown and cream tunics pulls down the tall, dark stone pillar with ropes; it leans and breaks, dust fills the air. {NOBLOOD}. Medium-wide view.")
P('A18b', "The ruin of a dark temple hall under the open sky: broken, square pillars, smashed small altars and crushed bronze lamps in the dust. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}. Wide view.")
P('A19a', "A joyful procession comes down a broad stone street from the temple hill: in front {JEHOIADA}, and beside him {JOASH_BOY}, with a narrow gold crown, behind them {GUARDS}, and a countless crowd. {NOHALO}. Wide view.")
P('A19b', "{JOASH_BOY}, with a narrow gold crown, sits on {THRONE}, that is much too big for him, his bare feet hang far above the floor; {JEHOIADA}, stands beside him. {TWO}: an old priest and a small boy. {NOHALO}. {THALL}. Medium-wide view.")
P('A20a', "Evening peace over {JERU}: smoke from the hearths, children play in a quiet lane, an old woman sits before her door. Wide view.")
P('A21a', "Portrait of the face of {JOASH_BOY}, with a narrow gold crown, serious and shy, looking straight at us. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. {NOHALO}. Soft, dark background.")

# ===== B: 2 Kings 12
P('B02a', "In a quiet room {JEHOIADA}, sits on a bench with an open scroll, whose back is turned to us, and teaches a listening youth of about fifteen with dark-brown hair, a mole on his left cheek and a narrow gold band round his head. {TWO}. {NOWRITE}. {NOHALO}. Medium view.")
P('B04a', "{JOASH}, seated on {THRONE}, speaks to four {PRIESTS}, who stand before him and bow slightly. Exactly five men. {NOHALO}. {THALL}. Medium-wide view.")
P('B05a', "At a table before the temple a priest in white linen receives {SILVER}, from the hand of a farmer's wife in a grey-blue dress and lays it on a small wooden balance. {TWO}. {NOWRITE}. {TWALL}. Medium view.")
P('B06a', "Decay: a long crack runs through a smooth, pale golden stone wall, weeds grow in it, a cedar beam is split, rainwater stands on the paving. {NOPEOPLE}. {NOWRITE}. Grey light. Medium view.")
P('B07a', "{JOASH}, stands before a cracked stone wall, points at the damage and looks reproachfully at {JEHOIADA}, and three {PRIESTS}, who lower their eyes. Exactly five men. {NOHALO}. {GRAVE}. Medium view.")
P('B09a', "{JEHOIADA}, kneels behind a plain, closed wooden chest and taps with a small wooden mallet on a thin, straight bronze chisel, which he holds upright on the middle of the lid; one round hole is already half cut, small wood chips lie round it. {ONE}. No drill, no machine. {NOWRITE}. {TWALL}. Medium view.")
P('B09b', "{CHEST}, stands on pale paving slabs beside the foot of a huge bronze altar at the entrance of the court; a priest in white linen lets {SILVER}, fall through the hole. {ONE}. {NOWRITE}. Medium view.")
P('B09c', "A long line of {JUD}, old and young, waits patiently in {COURT}, each with a small bag or a closed fist, and the first, a small girl, holds something out to a priest in white linen beside {CHEST}. {NOWRITE}. Wide view.", 'I')
P('B10a', "Two men, a royal scribe in an olive-green robe and an old high priest in white linen and blue with a very long white beard, sit at a table with a great heap of {SILVER}, and tie up full leather bags. {TWO}: two men. {NOWRITE}. Medium view.")
P('B11a', "The overseer of the building, a broad man of about fifty in an ochre robe, lays a small leather bag into the hand of a dusty carpenter, while a mason and a stonecutter wait beside him. {FOUR}: four men. {NOWRITE}. {TWALL}. Medium view.")
P('B12a', "At {TEMPLE_P}, wooden scaffolds stand along the long side, and many small {WORKM}, repair the wall, set new stones and lift cedar beams with ropes. Clear morning light. Wide view.")
P('B12b', "Close view: the hands of a mason press fresh pale mortar into the joint between two smooth, squared stone blocks. {HANDS}: exactly two hands. {NOWRITE}.", 'I')
P('B15a', "At evening three {WORKM}, honest, tired men, put down their tools in a neat row beside a leather bag that lies open and untouched, and nod to one another. {THREE}: three men. {NOWRITE}. {TWALL}. Medium view.", 'I')

# ===== C: 2 Chronicles 24
P('C15a', "{JEHOIADA}, lies on a simple bed, very old, his hands folded, his eyes closed in peace; {JOASH}, kneels beside the bed and weeps into his hands. {TWO}: two men. {NOHALO}. {NOWRITE}. Dim lamp light. Medium view.")
P('C17a', "In {THALL}: six {OFFIC}, bow down to the floor with sly, smooth faces before {JOASH}, who sits on {THRONE}, leans forward and listens to them, flattered. Exactly seven men. {NOWRITE}. Medium-wide view.")
P('C18a', "On a bare hill under a great, dark-leaved tree people in wool robes kneel before one tall, carved wooden post and a small stone altar with smoke; far behind them, small and forsaken on another hill, stands {TEMPLE_P}. {NOWRITE}. Evening light. Wide view.")
P('C18b', "The front of {TEMPLE_P}, seen close: its great, rectangular double door is shut, dry leaves lie blown in heaps before it on the pale paving, the bronze of the pillars has become dull and green. {NOPEOPLE}. {NOWRITE}. Grey light. Medium view.", 'I')
P('C19a', "An old prophet in a rough brown cloak speaks with lifted hands in a street of Jerusalem; the {JUD}, turn their backs on him and go by, one man laughs. {NOHALO}. Medium-wide view.")
P('C20a', "{ZECH}, stands on a high stone step in {COURT}, above a crowd, and speaks fearlessly, one hand stretched out, his face lit by soft daylight. {NOHALO}. Medium-wide view from the crowd.")
P('C20b', "Portrait of the face of {ZECH}, speaking with deep sorrow and courage. {ONE}. Only one head and one pair of shoulders in the picture; no full figure anywhere. {NOHALO}. Pale sky behind.")
P('C21a', "In a shadowed room {JOASH}, with averted eyes, gives a small sign with his hand to three {OFFIC}, who lean close to him. {FOUR}: four men. {GRAVE}. {NOWRITE}. Medium view.")
P('C21b', "Seen from behind: a half circle of men in wool robes with stones in their raised hands stands in {COURT}; before them, small, kneels one man in white linen with lifted hands. {NOBLOOD}. No stone flies. Wide view.")
P('C22a', "{ZECH}, lies on the pale paving, raised on one elbow, looks up to the sky with his last strength and speaks; loose stones lie on the ground round him. {ONE}. {NOBLOOD}. {NOHALO}. Medium view.")
P('C22b', "{JOASH}, stands at a dark window opening of the palace, his back to the light, and stares at the floor, one hand over his mouth. {ONE}. {NOHALO}. Medium view.", 'I')

# ===== D: 2 Kings 12:17-21
P('D17a', "{HAZAEL}, now with grey at his temples, stands upright in an open two-wheeled chariot and points forward; behind him rides and marches a long army of {ARAM}, through a plain with a burning town far off. {NOBLOOD}. Wide view.")
P('D17b', "Seen from a hill in the evening: countless camp fires and tents of an army on the hills before {JERU}. {NOPEOPLE}. Very wide view.", 'I')
P('D18a', "{JOASH}, stands in a treasury room with cedar shelves, pale and ashamed, while servants carry out golden bowls, golden shields and silver vessels past him; the shelves are already half empty. {NOWRITE}. {NOHALO}. Medium-wide view.")
P('D18b', "A long train of donkeys loaded with golden vessels under brown cloths goes out of a city gate toward {ARAM}, who wait with folded arms. {NOWRITE}. Wide view.")
P('D20a', "Night in a bedroom with cedar posts: {JOASH}, ill, with a bandaged shoulder, sits up in bed and stares in terror at the door, where the long shadows of two men fall across the floor. {ONE}. {NOBLOOD}. One small clay oil lamp. Medium view.")
P('D20b', "A dark stone staircase and a door that stands wide open; on the lowest step lies a narrow gold band in the moonlight. {NOPEOPLE}. {NOBLOOD}. {NOWRITE}. Medium view.", 'I')
P('D21a', "In grey morning rain a silent procession of {JUD}, carries a bier covered with a deep-blue cloth to a rock tomb on a hillside below {JERU}. {NOWRITE}. Wide view.")
P('D21b', "A young man of about twenty-five with a short brown beard, a narrow gold band round his head and a dark-red mantle, stands alone before {THRONE}, in {THALL}, and looks at the empty chair. {ONE}. {NOHALO}. {NOWRITE}. Medium-wide view.")

NOTES = [
 "Text: 2 Kings 11:1-4, 5 (first words), 8, 9 (first sentence), 10-21; 12:2, 4 (shortened), 5-7, 9-12, 15; 2 Chronicles 24:15, 17-22; 2 Kings 12:17-18, 20, 21 (second sentence), one beat per verse, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: the posting of the guards (11:5-7, rest of 9), 12:1 (his forty years), 3 (the high places remained), the kinds of gifts in 12:4, 8, 13-14, 16, 19, the names of the murderers (12:21a).",
 "Speakers: N narrator; JH Jehoiada; AT Athaliah; CR the people; JK Joash; Z Zechariah (in 24:20 he speaks in the name of God).",
 "Still ids: A = 2 Kings 11, B = 2 Kings 12:2-15, C = 2 Chronicles 24, D = 2 Kings 12:17-21, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Order: 2 Chronicles 24:17-22 stands between the repairs and Hazael's attack, as Chronicles itself orders it (24:23 'in the spring the army of Aram went to war').",
 "New sheets: REF-ATHALIAH, REF-JEHOIADA, REF-JOASH-BOY, REF-JOASH-KING (looks are I; Jehoiada died at 130, 2 Chronicles 24:15). Jehosheba, the nurse and Zechariah are description blocks; that Jehosheba was Jehoiada's wife stands in 2 Chronicles 22:11.",
 "Violence: the murder of the heirs, the deaths of Athaliah, Mattan, Zechariah and Joash are spoken as written and never pictured as a blow or a body. The bandaged shoulder in D20a is 2 Chronicles 24:25 (he had been severely wounded; the BSB says he was killed on his bed; 2 Kings names Beth-millo).",
 "The kind of money is not described: broken silver, because coins came later (I).",
]
finish(ID, "The Hidden King", "2 Kings 11-12; 2 Chronicles 24 (selected verses)", C, B, VO, NOTES, ["Every spoken word is Scripture: verses from 2 Kings 11–12 and 2 Chronicles 24.", "The imagery is artistic interpretation."], d['style'], takes=2)
