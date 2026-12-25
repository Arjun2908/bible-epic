#!/usr/bin/env python3
"""Builds episodes/s06e01a/episode.json (1 Kings 12-13; a lite unit: 5 s clips from the Lite model for the scenes with action). Run from the repo root."""
import sys, json; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's06e01a'; j = L('s04e02c'); d = L('s05e06d')
C = {
 'REHOBOAM': {"name": "King Rehoboam", "ref": "refs/REF-REHOBOAM.jpg", "voice": "am_liam -1",
  "desc": "King Rehoboam, a soft, handsome Israelite man of about forty with light olive skin, a full, oval, spoiled face with heavy eyelids, a small, sulky mouth and pale brown eyes, curly, oiled brown hair to the neck and a short, carefully curled brown beard, a narrow plain gold band round his head, wearing an ankle-length robe of rich blue wool with a woven golden border and a wide purple-red sash"},
 'JEROBOAM': dict(d['characters']['JEROBOAM'], voice="am_eric -1"),
 'JEROBOAM_K': {"name": "King Jeroboam", "ref": "refs/REF-JEROBOAM-KING.jpg", "voice": "am_eric -1",
  "desc": "King Jeroboam, a strong Israelite man of about forty with sun-browned skin, a square face with a broad jaw, a short, straight nose, quick, wary grey-green eyes under thick, straight black brows, short, thick, straight black hair with the first grey at the temples and a short, dense black beard, a plain bronze-gold band round his head, wearing an ankle-length robe of rust-orange wool with a dark-green border and a wide dark-brown leather belt"},
 'MANOFGOD': {"name": "the man of God from Judah", "ref": "refs/REF-MAN-OF-GOD-JUDAH.jpg", "voice": "am_fenrir 1",
  "desc": "the man of God from Judah, a gaunt, tall Israelite man of about forty-five with dark olive skin, a long, hollow-cheeked face with a sharp nose, burning black eyes and deep furrows in his brow, cropped black hair and a short, rough, grey-streaked black beard, wearing a knee-length tunic of coarse undyed grey-brown wool, a rope belt, a short sheepskin cloak and worn sandals"},
 'OLDPROPHET': {"name": "the old prophet of Bethel", "ref": "refs/REF-OLD-PROPHET-BETHEL.jpg", "voice": "bm_lewis -2",
  "desc": "the old prophet of Bethel, a stooped old man of about seventy-five with pale, wrinkled skin, a round face with a bulbous nose, watery blue-grey eyes with heavy bags, thin, wispy white hair round a bald crown and a wide, tangled, yellowish-white beard, wearing an ankle-length robe of faded violet-brown wool and a patched ochre shawl over his shoulders"}}
B = {k: j['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HILLS', 'HILLBG', 'NOWRITE', 'EMPTY', 'SHEETBG', 'FORMLESS']}
B.update({
 "ISR": "Israelites of the northern tribes, bearded men in knee-length tunics of brown, grey, ochre and cream wool with plain cloaks, and women in ankle-length dresses with linen head shawls",
 "ELDERS": "old counsellors with long white and grey beards in ankle-length robes of brown, grey and dark-green wool, wise and worried faces",
 "YOUNGM": "rich, idle men of about forty with oiled, curled hair and trimmed beards in ankle-length robes of yellow, crimson and turquoise wool with golden arm rings",
 "SHECHEM": "the open plain before Shechem, a town of flat-roofed grey stone houses between two green mountains",
 "HALLS": "a plain royal audience room with walls of smooth ochre plaster, a low wooden dais and one carved cedar chair",
 "HALLBG": "Behind there is only one plain wall of smooth ochre plaster with nothing hanging on it",
 "CALF": "a statue of a standing young bull, as big as a real calf, all of plain polished gold, on a square stone base",
 "SHRINE": "the high place of Bethel: an open court of rough paving on a hilltop, with a big, square, waist-high altar of cut grey stone blocks",
 "ALTARF": "a big, square, waist-high altar of cut grey stone blocks on which a wood fire burns among grey ashes",
 "PRIESTSJ": "newly appointed priests, ordinary men with uneasy faces in ill-fitting plain white linen robes",
 "OAK": "one big, spreading oak beside a dusty country road",
 "OROOM": "a small, plain room of mud brick with a low table, woven mats and a clay oil lamp",
 "SONSP": "two grown sons of the old prophet, bearded men of about forty in brown and dark-green tunics",
 "JERUS": "Jerusalem, a small walled hill city of cream-coloured stone houses with flat roofs on a ridge between two valleys; no domes, no towers, no spires",
})
VO = {"RE": "am_liam -1", "JE": "am_eric -1", "EL": "bm_lewis 1", "YM": "am_puck -1", "PE": "am_echo", "G": "bm_george -2", "MG": "am_fenrir 1", "OP": "bm_lewis -2"}
def b(ch, x, y, **sp): beats([('1KI', ch, x, y)], {('1KI', ch, int(k[1:])): v for k, v in sp.items()})
b(12, 1, 1); b(12, 3, 8, v4='PE', v5='RE', v6='RE', v7='EL'); b(12, 10, 10, v10='YM'); b(12, 13, 14, v14='RE'); b(12, 16, 16, v16='PE'); b(12, 18, 18); b(12, 20, 24, v23='G', v24='G'); b(12, 26, 26, v26='JE'); b(12, 28, 29, v28='JE'); b(12, 33, 33)
b(13, 1, 11, v2='MG', v3='MG', v4='JE', v6='JE', v7='JE', v8='MG', v9='MG'); b(13, 14, 16, v14=['OP', 'MG'], v15='OP', v16='MG'); b(13, 18, 22, v18='OP', v21='OP', v22='OP'); b(13, 24, 24); b(13, 29, 30, v30='OP'); b(13, 33, 33)
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people'}
def M(i, prompt, motion='', k=None, tag='T'):
    end = '' if motion == '' else (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + FROZEN
    S(i, prompt, motion + end if motion else '', tag, 5)
F = " Their mouths stay closed."; LP = " The lips barely part."

SH = "}. On the left the whole figure from the hair of his head down to his feet stands completely inside the picture, small enough that there is empty background above his head and below his feet; on the right the head-and-shoulders portrait of the same man. Plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}."
for k, r in [('REHOBOAM', 'REF-REHOBOAM'), ('MANOFGOD', 'REF-MAN-OF-GOD-JUDAH'), ('OLDPROPHET', 'REF-OLD-PROPHET-BETHEL')]: REF(r, "Character reference sheet of {" + k + SH)
REF('REF-JEROBOAM-KING', "Character reference sheet of " + C['JEROBOAM_K']['desc'] + SH[1:], ['JEROBOAM'])

# ===== A: 12
M('A01a', "{REHOBOAM}, rides on a white mule at the head of a splendid train of courtiers toward {SHECHEM}. Wide view.", "The mule stands and lifts its head; the king looks proudly ahead. The train stands still.")
M('A01b', "An immense gathering of {ISR}, fills {SHECHEM}. Seen from a hillside. Very wide view.")
M('A03a', "{JEROBOAM}, walks in front of a great crowd of {ISR}, all coming toward us with serious faces. {HILLS}. Medium-wide view.", "He and the first men come slowly toward us." + F)
M('A04a', "{JEROBOAM}, stands before {REHOBOAM}, who sits on a carved cedar chair on a low dais, and speaks for the people, one open hand pointing back to the crowd behind him. Medium view.", "Jeroboam speaks, his hand held still; the king sits and listens with closed lips." + LP)
M('A04b', "Painted as a memory: exhausted Israelite workmen, bent double, drag a huge block of cream stone on a wooden sledge with ropes over their shoulders, while an overseer with a stick stands beside them. Medium-wide view.", "The men lean into the ropes and strain; the stone does not move.")
M('A05a', "Close view of {REHOBOAM}, who holds up one hand with three fingers and looks bored. {ONE}. {HALLBG}.")
M('A06a', "In {HALLS}: {REHOBOAM}, sits on the chair, and round him stand four of the {ELDERS}. Exactly five men. Medium-wide view.", "The king asks something and looks up at them; the old men stand still and look at him.", 5)
M('A07a', "Close view of one of the {ELDERS}, the oldest, with a long white beard, who speaks earnestly and kindly, both hands folded on the top of a plain stick. {ONE}. {HALLBG}.", "He speaks slowly and kindly; his head stays still." + LP, 1)
M('A07b', "Painted as an imagined picture in warm light: a king in a blue robe kneels and with his own hands gives water to an old, tired workman sitting on a stone. {TWO}: two men. Medium view.", '', tag='I')
M('A08a', "{REHOBOAM}, on the left turns his back on two of the {ELDERS}, and smiles at three of the {YOUNGM}, who lounge on cushions on the right with cups of wine. Medium-wide view.", "The king looks at his friends; the two old men lower their heads.")
M('A10a', "One of the {YOUNGM}, in a crimson robe, leans forward and mockingly holds up his little finger, while two others in yellow and turquoise laugh behind him. {THREE}: three men. {HALLBG}. Medium view.", "He holds up his little finger and speaks scornfully; the two others grin.", 3)
M('A10b', "Close view of {REHOBOAM}, who listens with half-closed eyes and slowly begins to smile, flattered. {ONE}. {HALLBG}.", "He listens; the corner of his mouth lifts a very little.", 1)
M('A13a', "{REHOBOAM}, stands on a high stone step before the crowd, his chin raised, his fist clenched before his chest, and speaks harshly. {ONE} on the step; in the foreground the heads of the crowd, seen from behind. Medium-wide view.", "He speaks harshly, his fist still; the heads of the crowd do not move." + LP)
M('A14a', "Close view of {REHOBOAM}, his face hard and haughty, his mouth open in anger. {ONE}. Grey sky behind him.", "He speaks with cold anger; his head stays still." + LP, 1)
M('A14b', "Close view of a knotted leather whip that lies on a stone step, and beside it, on the sunny stone, a big black scorpion with a raised sting. {NOPEOPLE}.", '', tag='I')
M('A16a', "A dense crowd of {ISR}, shouts in anger; in front a broad, grey-bearded farmer throws up both arms in refusal. Medium view.", "The grey-bearded man shouts, his arms raised; the others shake their heads." + LP)
M('A16b', "Seen from a hill: in long streams the {ISR}, turn away from a small stone platform on which one tiny figure in blue is left standing alone, and go off to the hills on all sides. Evening. Very wide view.", "The far people walk slowly away; the tiny figure in blue stands still.")
M('A18a', "Before an angry crowd with raised arms stands an elderly official in a long grey robe, frightened, and holds his empty hands out before him. {HILLS}. Medium-wide view. No stones in the air, no blood.", "The old official holds his hands out and shakes his head; the crowd stands still.")
M('A18b', "An empty place in the evening: a long grey robe lies on the ground under many scattered, fist-sized stones, and a broken staff beside it. {NOPEOPLE}. No body, no blood. Low view.")
M('A18c', "{REHOBOAM}, stands in a light two-wheeled wooden chariot drawn by two galloping brown horses and looks back over his shoulder in terror; the driver bends over the reins. {TWO}: two men. Medium-wide view.", "The horses gallop, the wheels turn; the king holds on to the rail and looks back.", 2)
M('A20a', "{JEROBOAM}, stands on a flat rock amid a cheering crowd of {ISR}, and an old man with a white beard puts a plain bronze-gold band on his head. {HILLS}. Medium-wide view.", "The old man's hands hold the band on his head; the crowd looks up at him.")
M('A20b', "Seen from a great height: green hill country, and through the middle of the land a deep, dark, crooked ravine; on its northern side many towns, on its southern side a single walled city on a ridge. {EMPTY}. {NOWRITE}. Very wide view.", '', tag='I')
M('A21a', "Before the gate of {JERUS}, a great army of men with spears and round leather shields stands in ranks, and {REHOBOAM}, in the blue robe rides on a mule along the front. Wide view.", "The army stands; the mule takes one slow step.")
M('A22a', "An old, barefoot man in a rough camel-brown cloak with a long grey beard stands alone in the middle of the road and lifts one open hand to stop a whole army, whose first ranks of spears are seen before him from behind. Medium-wide view.", "He stands with lifted hand, his beard stirring; the ranks do not move.")
M('A23a', "Close view of the same prophet, Shemaiah, a man of about seventy with a long grey beard, a rough camel-brown cloak and calm, dark eyes, speaking. {ONE}. Pale morning sky behind him. {NOHALO}.", "He speaks firmly; his head stays still. His eyes stay natural." + LP, 1)
M('A24a', "Two young fighters look at one another; one lowers his spear and lays his hand on the other's shoulder with relief. {TWO}: two men. {HILLBG}. Medium view.", "They look at one another; the hand rests on the shoulder." + F, 2, 'I')
M('A24b', "Seen from behind, a great army with shields on their backs walks home along many roads into the evening hills. Very wide view.", "The far men walk slowly on, away from us.")
M('A26a', "{JEROBOAM_K}, stands at night at a window opening of a stone tower and looks out into the dark, his hand on the wall, worried. {ONE}. Moonlight. Medium view.", "He looks out into the dark and breathes slowly; his eyes move." + F, 1)
M('A26b', "Pilgrim families of the {ISR}, with lambs and baskets climb a road toward {JERUS}. Seen from behind. Wide view.")
M('A28a', "{JEROBOAM_K}, sits at a low table with three whispering advisers in dark robes, their heads close together over one small golden figure of a calf. {FOUR}: four men. {HALLBG}. Medium view.", "One adviser whispers; the king looks at the little calf." + F, 4)
M('A28b', "A goldsmith and his helper hammer thin sheets of gold over the head of {CALF}, by the glow of a furnace. {TWO}: two men. Medium view.", "The goldsmith holds the hammer against the gold; the furnace glows quietly and does not change.", 2)
M('A28c', "{JEROBOAM_K}, stands beside {CALF}, and presents it with a sweeping arm to a crowd of {ISR}, who sink to their knees. Medium-wide view.", "The king speaks, his arm held out; the people in front bow their heads. The golden bull is a dead statue and does not move." + LP)
M('A29a', "On a green hilltop at sunrise stands {CALF}, alone before a wide valley. {NOPEOPLE}. Wide view.")
M('A29b', "{CALF}, at the foot of a high, snow-capped mountain beside a rushing spring, and far below on the road small groups of people coming. Wide view.")
M('A33a', "In {SHRINE}: {JEROBOAM_K}, goes up a few low steps to the altar, on which a fire burns; four {PRIESTSJ}, stand behind him, and beside the altar stands {CALF}. Medium-wide view.", "The king stands on the steps before the fire; the priests stand still. The fire stays the same size.")
M('A33b', "Close view of a man's hand that strews grey incense grains from a small bronze bowl on glowing coals; thin white smoke rises. {HANDS}: exactly one hand.")

# ===== B: 13
M('B01a', "{MANOFGOD}, comes through a festive crowd of {ISR}, who step aside in surprise; his eyes are fixed on something in front of him. Medium view.", "He stands in the gap between the people and looks straight ahead; the people look at him." + F)
M('B02a', "In {SHRINE}: {MANOFGOD}, on the left stretches out his arm and cries out against the altar with its fire in the middle; {JEROBOAM_K}, on the right behind it stands with a bronze bowl in his hand, frozen. {TWO}: two men. Medium-wide view.", "The man on the left cries out, his arm outstretched and still; the king stands frozen. The fire stays the same size.", 2)
M('B02b', "Close view of {MANOFGOD}, crying out with all his strength, a storm in his eyes. {ONE}. Dark sky behind him. {NOHALO}.", "He cries out; his head stays still. His eyes stay natural and do not glow.", 1)
M('B02c', "Painted as a dim vision: a young king with short dark hair and a white robe, seen from behind, stands before the broken altar on a bare hilltop, and wind blows ashes over the ground. {ONE}. Wide view.", '')
M('B03a', "Close view of the grey stone side of an altar, over which one thin, dark, crooked crack begins to run; hot ashes glow above. {NOPEOPLE}.")
M('B04a', "{JEROBOAM_K}, behind the altar stretches out his right arm with a pointing hand and shouts an order, his face red with rage. {ONE}. Smoke and grey sky behind him. Medium view.", "He holds his arm stretched out and shouts; the arm does not move.", 1)
M('B04b', "Close view of a man's outstretched forearm and hand from a rust-orange sleeve: the hand is thin, grey, dry and stiff like a dead branch. {HANDS}: exactly one hand. No blood, no wound.")
M('B04c', "Close view of {JEROBOAM_K}, who stares in horror at his own grey, withered right hand, which he holds up stiffly before him. {ONE}. {HILLBG}.", "He stares at the stiff hand and breathes fast; the hand does not move." + F, 1)
M('B05a', "The big stone altar in {SHRINE}, has burst apart into two halves with a wide gap between them, and glowing ashes pour out of it over the steps; frightened priests in white start back. Medium-wide view.", "The priests stand and shield their faces; the ashes lie on the steps. Nothing falls.")
M('B06a', "{JEROBOAM_K}, has fallen on his knees and holds his stiff right arm with his left hand, pleading; before him stands {MANOFGOD}, with lifted hands and closed eyes and prays. {TWO}: two men. {NOHALO}. Medium view.", "The standing man prays quietly with closed eyes; the kneeling king looks up at him." + F, 2)
M('B06b', "Close view of a man's healthy, sun-browned hand from a rust-orange sleeve, which opens and spreads its fingers before the sky. {HANDS}: exactly one hand.")
M('B07a', "{JEROBOAM_K}, on the left invites {MANOFGOD}, with a friendly open hand toward a rich house in the background; the man of God stands on the right, unmoved, his arms at his sides. {TWO}: two men. Medium view.", "The king speaks, his open hand still; the other looks at him with closed lips." + LP, 2)
M('B08a', "Close view of {MANOFGOD}, shaking his head, stern and clear. {ONE}. {HILLBG}. {NOHALO}.", "He slowly shakes his head once and speaks." + LP, 1)
M('B09a', "On a low table a loaf of bread, grapes and a jug of water stand untouched in the sunlight, and in the background, out of focus, a man in a grey-brown tunic walks away through the door. {ONE}. Medium view.")
M('B10a', "Seen from behind, {MANOFGOD}, walks away alone along a narrow path over a bare hill, his cloak round his shoulders. {ONE}. Late light. Wide view.", "He walks slowly on, away from us, always seen from behind.", 1)
M('B11a', "In {OROOM}: {OLDPROPHET}, sits on a mat and listens with wide eyes to {SONSP}, who tell him something with excited hands. {THREE}: three men. Medium view.", "The two sons speak with moving hands; the old man listens and does not move.", 3)
M('B11b', "Close view of {OLDPROPHET}, who strokes his tangled beard, a sudden longing in his eyes, thinking hard. {ONE}. A dark mud-brick wall behind him.", "He strokes his beard slowly and thinks." + F, 1, 'I')
M('B14a', "{OAK}. Under it {MANOFGOD}, sits on the ground, tired, his back against the trunk; {OLDPROPHET}, comes toward him from the right on a grey donkey. {TWO}: two men. Wide view.", "The donkey stands and turns an ear; the two men look at one another.", 2)
M('B15a', "{OLDPROPHET}, has got off his donkey and bends to {MANOFGOD}, who sits under the oak; he smiles kindly and points back along the road. {TWO}: two men. Medium view.", "The old man speaks, his pointing hand still; the other looks up at him." + LP, 2)
M('B16a', "Close view of {MANOFGOD}, tired and hungry, his lips dry, saying no, but with a longing look to the side. {ONE}. The trunk of an oak behind him.", "He speaks and shakes his head very slightly; his eyes go to the side." + LP, 1)
M('B18a', "{OLDPROPHET}, stands before {MANOFGOD}, one finger lifted to the sky, his other hand on his breast, and speaks solemnly; his eyes look aside. {TWO}: two men. The oak behind them. Medium view.", "The old man speaks solemnly, his finger lifted and still; the other listens." + LP, 2)
M('B18b', "Close view of {OLDPROPHET}, whose watery eyes slide guiltily to the side. {ONE}. {HILLBG}.", "He stands still; only his eyes move to the side and down." + F, 1)
M('B19a', "In {OROOM}: {MANOFGOD}, sits at the low table and breaks a loaf of bread, a clay cup of water before him; {OLDPROPHET}, sits opposite and watches him. {TWO}: two men. Medium view.", "He lifts a piece of bread to his mouth; the old man watches him.", 2)
M('B20a', "Close view of {OLDPROPHET}, by lamplight, as his face suddenly changes: his eyes wide, his mouth half open, pale. {ONE}. A dark mud-brick wall behind him. {NOHALO}.", "He stares before him and trembles; his head stays still.", 1)
M('B21a', "In {OROOM}: {OLDPROPHET}, has risen and cries out with an outstretched arm at {MANOFGOD}, who sits at the table with the bread in his hand, deathly pale. {TWO}: two men. Medium view.", "The old man cries out, his arm still; the sitting man stares at him and does not move.", 2)
M('B21b', "{MANOFGOD}, lets the bread fall from his fingers onto the table and stares at it. {ONE}. Dark mud-brick wall behind. Medium view.", "")
M('B22a', "Close view of a half-eaten piece of bread and an overturned clay cup on a wooden table; spilled water runs over the edge. {NOPEOPLE}. Dim lamplight.")
M('B22b', "Close view of {MANOFGOD}, by lamplight, who understands and bows his head; his eyes are closed. {ONE}. Dark wall behind.", "He sits still with closed eyes and breathes deeply." + F, 1)
M('B24a', "{MANOFGOD}, rides on a grey donkey through a narrow, lonely valley with thorn bushes at dusk, seen from the side; the donkey pricks its ears and stands stock still. {ONE}. Wide view.", "The donkey stands still with pricked ears; the man lifts his head and listens.", 1)
M('B24b', "Close view of a great lion with a dark mane, half hidden between rocks and dry grass, its yellow eyes looking straight at us. {NOPEOPLE}.", "The lion lowers its head a little and looks; the grass stirs.", 0)
M('B24c', "On a dusty road in the evening a still shape lies covered by a sheepskin cloak, and beside it stand quietly, side by side, a great lion and a grey donkey. No blood, no wound, no face is seen. Wide view.", "The lion and the donkey stand quietly side by side; the donkey's ear turns. The covered shape does not move.", 0)
M('B29a', "Seen from the side, {OLDPROPHET}, walks bent beside a grey donkey that carries a long shape wrapped in a cloak across its back, along a road in the last light. {ONE}. Wide view.", "He walks slowly on beside the donkey, his hand on the wrapped shape.", 1)
M('B30a', "At the mouth of a small rock tomb {OLDPROPHET}, and {SONSP}, kneel beside a long shape wrapped in white linen, mourning, the old man with his hands over his face. {THREE}: three men. Medium view.", "The three kneel and mourn; the old man rocks a very little." + F, 3)
M('B30b', "Close view of a trembling, wrinkled old hand laid on white linen cloth. {HANDS}: exactly one hand. Dim light of a tomb.")
M('B33a', "In {SHRINE}, by torchlight, {JEROBOAM_K}, puts a plain white linen robe on the shoulders of a grinning young man, while others wait in a row behind him; {CALF}, gleams at the back. Medium-wide view.", "The king lays the robe on his shoulders; the others wait. The golden bull is a dead statue.")
M('B33b', "Night over the hill of Bethel: small in the dark, the golden statue of a young bull shines in the light of dying fires, and a storm comes up behind the hills. {EMPTY}. Very wide view.")

NOTES = [
 "Text: 1 Kings 12:1, 3-8, 10, 13-14, 16, 18, 20-24, 26, 28-29, 33; 13:1-11, 14-16, 18-22, 24, 29-30, 33, whole verses. Left out: 12:2, 9, 11-12, 15, 17, 19, 25, 27, 30-32; 13:12-13, 17, 23, 25-28, 31-32, 34. The advice of 12:10-11 is heard to the end in the king's own words in 12:14.",
 "A lite unit (tier 2): 5 s clips from the Lite model for the scenes with action, pictures for the rest.",
 "Speakers: N narrator; PE the assembly; RE Rehoboam; EL the elders; YM the young men; G the LORD through Shemaiah (12:23-24, over the prophet's picture); JE Jeroboam; MG the man of God from Judah; OP the old prophet.",
 "Still ids: A = chapter 12, B = chapter 13, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Rehoboam is forty-one (14:21); his 'young men' had grown up with him and are painted as of the same age. JEROBOAM is the sheet of s05e06d; as king he is about ten years older (I).",
 "12:18: the stoning is not shown, only before and after. 13:24: no attack is shown; the dead man is a covered shape, the lion and the donkey stand beside it, as the text says.",
 "13:2: Josiah is a dim figure seen from behind; the bones are spoken and not shown. 13:18: the narrator says that the old prophet was lying; why he did it the text does not say, and the film does not explain it.",
 "Whether the calves were meant as gods or as pedestals of the LORD is not decided; the king's words are spoken as written.",
]
finish(ID, "The Kingdom Divides", "1 Kings 12-13, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: 1 Kings 12-13, shortened by whole verses.", "The imagery is artistic interpretation."],
 "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. The hill country of Israel in the time of the kings, almost three thousand years ago: where people are described they are Israelites of that time, fully dressed in garments of wool or linen; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects.", takes=2)
e = json.load(open(f'episodes/{ID}/episode.json'))
for s in e['stills']:
    if s['tag'] != 'REF' and ('{EMPTY}' in s['prompt'] or '{NOPEOPLE}' in s['prompt']): s['takes'] = 1
json.dump(e, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
