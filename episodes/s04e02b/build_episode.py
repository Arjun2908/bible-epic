#!/usr/bin/env python3
"""Builds episodes/s04e02b/episode.json (Judges 4-5, Deborah, Barak and Jael). Run from the repo root. Lite unit: clips from the Lite model at 720p (art_mode).
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e02b'; e3 = L('s03e03e'); c1 = L('s04e01c')
C = {}
def CH(k, name, ref, voice, desc): C[k] = {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
CH('DEBORAH', 'Deborah', 'REF-DEBORAH', 'bf_emma', "Deborah the prophetess, an Israelite woman of about fifty-five, tall and upright, with warm olive-brown skin, a strong, long, dignified face with high cheekbones, a straight nose, deep lines beside a firm mouth and clear, calm, commanding dark eyes, thick black hair with two broad grey streaks, parted in the middle and drawn back under a plain cream linen head scarf, wearing an ankle-length long-sleeved dress of deep madder-red wool with a woven ochre belt and a dark-blue wool mantle")
CH('BARAK', 'Barak', 'REF-BARAK', 'am_michael', "Barak son of Abinoam, an Israelite man of about thirty-eight, big and broad-shouldered, with sun-darkened olive-brown skin, a wide, open, rugged face with a broken nose, heavy black brows and honest, troubled dark-brown eyes, short, thick, curly black hair and a full, curly black beard, wearing a knee-length tunic of moss-green wool with a broad brown leather belt, a short brown hide cloak on one shoulder and leather sandals")
CH('JAEL', 'Jael', 'REF-JAEL', 'af_heart', "Jael, the wife of Heber the Kenite, a tent-dwelling woman of about thirty-five, lean and strong, with dark, sun-browned skin, a narrow, watchful face with a small scar through the left eyebrow, wide-set amber-brown eyes and a closed, firm mouth, long black hair in one thick braid over the shoulder, a dark-purple wool shawl laid loosely over her head, wearing an ankle-length long-sleeved dress of ochre-yellow wool with a dark woven belt and thin bronze bracelets")
CH('SISERA', 'Sisera', 'REF-SISERA', 'am_onyx', "Sisera, the Canaanite commander, a heavy, powerful man of about fifty with olive skin, a hard, square, pock-marked face, cold grey-green eyes, a hooked nose and a thick, black, square-cut beard streaked with grey, shoulder-length oiled black hair, bareheaded, wearing a knee-length shirt of overlapping dull bronze scales over a dark-red wool tunic, a wide studded leather belt with an empty sword sheath, and high leather sandals")
B = {n: e3['blocks'][n] for n in ['HANDS', 'EMPTY', 'ONE', 'TWO', 'THREE', 'NOHALO', 'NOPEOPLE', 'NOWRITE', 'NOBLOOD', 'FORMLESS']}
B.update({n: c1['blocks'][n] for n in ['CHARS', 'CARMY', 'HAZOR']}); B['SHEETBG'] = L('s03e03c')['blocks']['SHEETBG']
B.update({
 "VOL": "Israelite volunteers, farmers and shepherds with warm olive-brown skin and dark beards in knee-length wool tunics of cream, brown and grey, some with short plain bronze swords, most with clubs, sickles and slings; no spears, no shields, no helmets, no armour",
 "ISR": "Israelites, men with warm olive-brown skin and dark beards in knee-length wool tunics of cream, brown and grey and women in ankle-length long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves",
 "PALM": "one single tall, old date palm on a stony, grassy ridge in wide, olive-green hill country",
 "TABOR": "Mount Tabor, a single, steep, round, dome-shaped green mountain that rises alone out of a wide, flat plain",
 "KISHON": "the River Kishon, a narrow, winding river with reeds on a wide, flat green plain",
 "FLOOD": "the River Kishon in flood, a broad, brown, raging torrent over a wide, flat plain, under black storm clouds and driving rain",
 "KTENT": "one long, low, wide black goat-hair tent of the desert kind, held up by poles and ropes, beside one huge old oak tree in dry, golden grass",
 "TENTIN": "inside a low, dim tent of black goat-hair cloth with wooden poles, woven rugs and cushions on the ground and a few goat-skin bags hanging",
 "TENTBG": "Behind there is only the dim, dark-brown cloth of a tent wall, out of focus",
 "HILLBG": "Behind there are only olive-green hills under the open sky, out of focus: no people, no buildings",
 "MOTHERS": "the mother of Sisera, a richly dressed Canaanite woman of about seventy with olive skin, a sharp, painted, anxious face, white hair under a narrow gold band and an ankle-length robe of deep purple wool with a fringed hem",
 "GRAVE": "Nobody smiles",
})
VO = {'DB': C['DEBORAH']['voice'], 'BK': C['BARAK']['voice'], 'JA': C['JAEL']['voice'], 'SI': C['SISERA']['voice']}
SP = {('JDG', 4, 6): 'DB', ('JDG', 4, 7): 'DB', ('JDG', 4, 8): 'BK', ('JDG', 4, 9): 'DB', ('JDG', 4, 14): 'DB', ('JDG', 4, 18): 'JA', ('JDG', 4, 19): 'SI', ('JDG', 4, 20): 'SI', ('JDG', 4, 22): 'JA'}
SP.update({('JDG', 5, v): 'DB' for v in range(2, 32)}); SP.update({('JDG', 5, v): 'BK' for v in range(19, 24)})
beats([('JDG', 4, 1, 24), ('JDG', 5, 1, 31)], SP)
END = " Everything else in the picture is a still painting and stays exactly as it is painted."
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people', 5: 'five people'}
def V(i, prompt, motion, n=0, tag='T'):       # n = exact number of people, 0 = a crowd or none
    S(i, prompt, motion + (f" Exactly {NUM[n]} from beginning to end; nobody enters the picture." if n else " Nobody enters the picture.") + END, tag)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
SHUT = " Lips stay closed; the face stays as serious as it is painted."
SAY = " The lips barely part: the mouth never opens wide and no teeth show."
SH = "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times, the whole head with some space above it in both. The hands are empty, the lips are closed. {SHEETBG}."
for k, r in [('DEBORAH', 'REF-DEBORAH'), ('BARAK', 'REF-BARAK'), ('JAEL', 'REF-JAEL'), ('SISERA', 'REF-SISERA')]: REF(r, SH % k)

# ===== Judges 4
V('A01a', "At dusk on a hill a group of {ISR}, seen from behind, bow down before a crude, small stone pillar with a fire bowl in front of it. {NOWRITE}. {NOBLOOD}. Wide view.", "The people stay bowed down and do not move; the small flame stays small.")
P('A02a', "{HAZOR}. Heavy evening clouds over it. {EMPTY}. Very wide view.")
V('A02b', "{SISERA}, stands on the platform of a light two-wheeled wooden chariot, one hand on its rail, and looks down with cold contempt. {ONE}. Dark sky behind. Seen from below, medium view.", "He stands still on the chariot and slowly turns his eyes to us." + SHUT, 1)
V('A03a', "In endless rows on a wide, dusty plain stand {CHARS}, their wheels and rails bound with dark iron, hundreds of them, with drivers in bronze caps. Seen from above. Very wide view.", "The horses toss their heads a little; the chariots stand still in their rows. No dust.")
V('A03b', "In a burned village an Israelite farmer of about forty in a torn brown tunic and his wife in a grey dress kneel beside their trampled wheat and stretch their hands to the sky. {TWO}. {NOBLOOD}. Medium view.", "They kneel and hold their hands up; the man slowly bows his head." + SHUT, 2)
V('A04a', "Close portrait of {DEBORAH}, listening with complete attention, her calm dark eyes on someone outside the picture. {ONE}. {HILLBG}. {NOHALO}.", "She listens; her eyes move slowly from one side to the other." + SHUT, 1)
V('A05a', "Under {PALM}, {DEBORAH}, sits on a low stone and judges; before her stand two men who quarrel, and in a long line up the ridge other {ISR}, wait their turn. {GRAVE}. Wide view.", "Deborah sits still and listens; the man with the staff speaks to her. The others wait.")
P('A05b', "{EMPTY}. {PALM}, at sunrise, its shadow long over the grass. Wide view.")
V('A06a', "Under the palm {DEBORAH}, stands upright on the left and speaks to {BARAK}, who stands on the right, dusty from the road, and listens with a bowed head. {TWO}. {HILLBG}. {NOHALO}. Medium view.", "Deborah speaks with one open hand; Barak listens." + SAY, 2)
P('A06b', "{EMPTY}. {TABOR}. Clear morning light, very wide view from the air.")
P('A07a', "{EMPTY}. {KISHON}, in quiet evening light, hills on the far horizon. Very wide view.")
V('A08a', "Close portrait of {BARAK}, his brow furrowed, speaking earnestly and afraid of what he is asked to do. {ONE}. {HILLBG}. {NOHALO}.", "He speaks a few earnest words and looks up." + SAY, 1)
V('A09a', "Close portrait of {DEBORAH}, answering without hesitation, a trace of sadness in her eyes. {ONE}. {HILLBG}. {NOHALO}.", "She speaks calmly; her head stays as it is painted." + SAY, 1)
V('A09b', "Seen from the side: {DEBORAH}, with a plain staff, and {BARAK}, beside her walk along a stony hill road from left to right in morning light. {TWO}. Wide view.", "The two walk slowly toward us, side by side, each on the spot where he is painted." + AIR, 2)
V('A10a', "On a green mountainside {BARAK}, blows a long, curved ram's horn; from all sides over the hills come streams of {VOL}, small and many. Wide view.", "Barak holds the horn at his lips; the men round him stay in their places and look up at him.")
V('A10b', "{VOL}, thousands of them, climb in long lines up the green slope of a round mountain; in front of them go a tall woman in a red dress with a blue mantle and a big man in a green tunic, small, seen from behind. Very wide view.", "The long lines move slowly up the slope, seen from behind.")
P('A11a', "{EMPTY}. {KTENT}. A few goats graze. Late afternoon light. Wide view.")
V('A12a', "In a courtyard with mud-brick walls a dusty messenger in a grey tunic kneels on one knee and points back over his shoulder; {SISERA}, turns his head sharply to him. {TWO}. Medium view.", "The messenger speaks and keeps his arm pointed; Sisera looks at him." + SAY, 2)
V('A13a', "{CHARS}, a huge host of them, roll over a flat green plain toward us in a wide front, Canaanite drivers in bronze caps on them, {CARMY}, marching behind. Seen from a little above. Very wide view.", "The horses trot steadily on; the chariots keep their distance from each other. The air stays clear.")
V('A14a', "On a bare mountain top at dawn {DEBORAH}, stands with one arm stretched out down to the plain and calls to {BARAK}, who looks where she points, his hand on the hilt of a short sword. {TWO}. {NOHALO}. Medium view.", "Both keep their arms stretched out; she speaks, his lips stay closed." + SAY, 2)
V('A14b', "{BARAK}, runs down a steep green slope toward us at the head of a flood of {VOL}, with clubs and sickles raised. {NOBLOOD}. Wide view.", "Barak and the men run on down the slope toward us, each in his place." + AIR)
V('A15a', "Black storm clouds and driving rain over the plain: {CHARS}, stand in confusion, their wheels sunk to the axles in brown mud, the horses rearing. {NOBLOOD}. No dead, no wounded. Wide view.", "The horses struggle and pull; the wheels stay stuck in the mud. The rain falls straight and thin.")
V('A15b', "{SISERA}, in the rain, jumps down from a tilted chariot stuck in the mud and looks back over his shoulder in fear. {ONE}. {NOBLOOD}. Medium view.", "He holds on to the wheel and looks back over his shoulder; rain falls." + SHUT, 1)
P('A16a', "The plain after the battle at evening: empty, broken wooden chariots stand and lie in the mud as far as the eye sees, scattered bronze caps and round shields between them. {NOPEOPLE}. {NOBLOOD}. No bodies, no horses. Very wide view.")
V('A17a', "{SISERA}, alone, muddy and stumbling, drags himself through high, dry, golden grass toward {KTENT}, far off. {ONE}. He is seen from the side. Wide view.", "He takes slow, heavy steps in the direction he already faces." + AIR, 1)
V('A18a', "Before the entrance of a black goat-hair tent {JAEL}, holds the door cloth open with one hand and beckons with the other to {SISERA}, who stands exhausted before her on the left. {TWO}. Medium view.", "She keeps one hand on the cloth and the other held out, and speaks quietly; he breathes heavily." + SAY, 2)
V('A18b', "{TENTIN}: {JAEL}, spreads a thick, dark-brown wool blanket over {SISERA}, who has lain down on a rug, only his head and one hand uncovered. {TWO}. Medium view.", "She draws the blanket slowly up to his shoulders; he does not move." + SHUT, 2)
V('A19a', "{TENTIN}: {JAEL}, kneels and pours white milk from a goat-skin bag into a wide bowl. {ONE}. Medium close view.", "The white milk runs in one thin stream into the bowl; she keeps the bag still." + SHUT, 1)
P('A19b', "{TENTIN}: {SISERA}, half sitting under the blanket, drinks greedily from a wide bowl that he holds with both hands. {ONE}. Medium close view.")
V('A20a', "Portrait of the face of {SISERA}, lying back on a cushion, speaking with heavy, half closed eyes. {ONE}. {TENTBG}. Close view.", "He speaks a few tired words and his eyes sink closed." + SAY, 1)
V('A20b', "{JAEL}, stands in the entrance of the tent, seen from inside, dark against the evening light, and looks out over the empty grassland. {ONE}. Medium view.", "She stands quite still and looks out; the edge of the door cloth stirs a little.", 1)
V('A21a', "Very close view: a woman's brown hand with thin bronze bracelets, coming from an ochre-yellow sleeve, closes round a long, pointed wooden tent peg in the ground beside a rope. {HANDS}: exactly one hand. Evening light.", "The hand closes slowly and firmly round the peg.")
V('A21b', "{TENTIN}, almost dark: {JAEL}, stands upright, a wooden tent peg in her left hand and a heavy wooden hammer in her right hand hanging down at her side, and looks down, breathless, at something below the picture. {ONE}. Medium view.", "She stands still and breathes deeply; her hands do not move and the hammer is not lifted." + SHUT, 1)
P('A21c', "The outer wall of a black goat-hair tent at nightfall, lit from inside: on the cloth falls the large, dark shadow of one kneeling woman with one arm raised high. {NOPEOPLE} outside. {NOBLOOD}. Wide view.", 'D')
P('A21d', "Close view on the dark rug of a tent: an empty bowl lies overturned, a last trace of white milk running from it. {NOPEOPLE}. {NOBLOOD}. Dim light.", 'I')
V('A22a', "At first light before the black tent {JAEL}, lifts the door cloth with one hand and with the other shows the way inside to {BARAK}, who has come up, wet and out of breath, a short sword in his hand. {TWO}. {GRAVE}. Medium view.", "She holds the cloth up and speaks quietly; he stands still and looks at the entrance." + SAY, 2)
V('A22b', "Inside the dim tent {BARAK}, stands in the entrance with the light behind him and lets his sword sink, looking down in silence at a long shape on the ground that is wholly covered with a dark-brown blanket. {ONE} standing. {NOBLOOD}. Medium view.", "He stands still and slowly lowers his head. The covered shape does not move.")
V('A23a', "Morning after the storm: {VOL}, many of them, stand on a hillside with lifted open hands toward a clearing sky; swords and clubs lie in the grass. {NOHALO}. Wide view.", "They stand with lifted hands; the clouds are a still painting.")
P('A24a', "{HAZOR}, seen from far off across a plain, under dark clouds; in the foreground on a ridge, seen from behind, stands a line of Israelite men and looks at it. {NOBLOOD}. Very wide view.")

# ===== Judges 5, the song
V('B01a', "Before a great crowd of {ISR}, on a green hillside {DEBORAH}, and {BARAK}, stand side by side with lifted faces and sing. {NOHALO}. Morning light, wide view.", "The two sing, their hands open; the people behind them stand and listen." + SAY)
V('B02a', "A row of Israelite men, old and young, a chief in a dark-blue mantle first, step forward out of a crowd and lay their hands on their hearts. {GRAVE}. {HILLBG}. Medium view.", "The men stand with their hands on their hearts; the old chief nods once." + SHUT)
V('B03a', "Portrait of the face of {DEBORAH}, singing with shining eyes, the wind in the edge of her head scarf. {ONE}, only one head and one pair of shoulders. {HILLBG}. {NOHALO}.", "She sings; her head stays as it is painted." + SAY, 1)
P('B04a', "{EMPTY}. Above bare, dark-red desert mountains the sky breaks open in one mighty storm; sheets of rain fall and streams of water rush down the rocks. {FORMLESS}. Very wide view.")
P('B05a', "{EMPTY}. One massive, bare, dark mountain in a wilderness, wrapped in thick cloud, fire glowing deep inside it, great boulders breaking from its sides. {FORMLESS}. Wide view.")
P('B06a', "{EMPTY}. A broad old highway, overgrown with weeds, runs deserted through brown hills under a grey sky. Wide view.")
V('B06b', "At dusk a small family with a donkey creeps along a hidden goat path between thorn bushes, looking round in fear: a man, a woman and a child. {THREE}. Medium-wide view.", "They stand still among the bushes and listen; the man looks round." + SHUT, 3)
P('B07a', "{NOPEOPLE}. An abandoned village of mud-brick houses with broken doors; a loom stands idle in a yard, grass grows on the threshold. Grey light. Medium-wide view.")
V('B07b', "{DEBORAH}, stands in the middle of a village lane with one arm round a frightened girl of about eight and one hand on the shoulder of a boy of about ten. {THREE}. {NOHALO}. Warm light. Medium view.", "She holds the two children close; the girl leans her head against her." + SHUT, 3)
P('B08a', "Close view: a small, crude bronze idol on a stone in the village gate, and far behind it, out of focus, a line of chariots on the horizon. {NOPEOPLE}. {NOWRITE}.")
V('B08b', "Three Israelite farmers stand before an empty wooden weapon rack in a poor mud-brick house and hold up their bare hands. {THREE}. {GRAVE}. Medium view.", "The three stand still; one slowly shakes his head." + SHUT, 3)
V('B10a', "A well-dressed merchant on a white donkey with a woven saddle blanket rides along an open sunny road, and beside him two travellers on foot with bundles. {THREE}. Side view. Wide view.", "The donkey walks steadily on in side view; the two men walk beside it." + AIR, 3)
V('B11a', "At a stone well under trees Israelite women with clay jars and a shepherd with a small harp sing together, with glad faces, lips barely parted; sheep drink from a trough. Medium-wide view.", "The shepherd moves his fingers on the strings; the women stand still and sing softly." + SAY)
V('B12a', "At night by a fire {DEBORAH}, lifts her head like someone who has been called awake, the firelight on her face, open sky behind. {ONE}. {NOHALO}. Medium close view.", "She slowly lifts her head and opens her eyes wide." + SHUT, 1)
V('B12b', "{BARAK}, walks upright at the head of a long line of captive Canaanite soldiers without weapons, their hands tied in front, across a green plain. {NOBLOOD}. Side view. Wide view.", "The bound men walk slowly on with bowed heads; Barak stands still and looks at them." + AIR)
V('B13a', "Small bands of {VOL}, come down from many hills at once into one wide green valley and join. Seen from above. Very wide view.", "The small far bands walk slowly on into the valley.")
P('B14a', "Three tribal leaders of Israel stand side by side on a ridge: one with a plain commander's staff, one with a sling, one with a bow, with other mantles, brown, grey and dark blue. {THREE}. Medium view.")
V('B15a', "{VOL}, rush down into a valley close behind a big man in a moss-green tunic, seen from behind. Wide view.", "They run on down, seen from behind the whole time." + AIR)
V('B16a', "A bearded shepherd in a grey mantle sits among sheepfolds of field stones and plays a small reed pipe, looking uneasily over his shoulder at far-off hills. {ONE}. Sheep round him. Medium view.", "He holds the pipe at his lips and looks at the far hills; the sheep stand still." + SHUT, 1)
P('B17a', "Broad wooden boats lie at anchor in a calm little harbour, nets hung up to dry; two fishermen sit on the quay and look out to sea. {TWO}. {NOWRITE}. Wide view.")
V('B18a', "On a rocky height in storm light a small band of {VOL}, stand shoulder to shoulder against the wind, resolute. {NOBLOOD}. Medium view.", "They stand firm; their hair and tunics stir a little in the wind." + SHUT)
P('B19a', "Six Canaanite kings with narrow gold bands stand on chariots side by side on a plain and look toward a dark sky. {NOBLOOD}. Wide view.")
P('B20a', "{EMPTY}. A night sky full of blazing stars that stream in long, curved paths of light over a dark plain on which, tiny, a host of chariots stands. Very wide view.")
P('B21a', "{EMPTY}. {FLOOD}. Broken wheels, shafts and round shields whirl in the brown water. No bodies, no horses. Wide view.")
P('B22a', "Close, low view of the pounding hooves and legs of many brown horses, galloping through mud and spray. {NOPEOPLE}. {NOBLOOD}.")
P('B23a', "The closed wooden gate of a small walled Israelite town in rain; on the wall above it a few men turn their faces away. {NOWRITE}. Wide view.")
V('B24a', "Portrait of the face of {JAEL}, in quiet evening light, grave, looking straight ahead. {ONE}, only one head and one pair of shoulders. {TENTBG}. {NOHALO}.", "She looks straight ahead and breathes slowly." + SHUT, 1)
P('B25a', "Very close view: two woman's hands with thin bronze bracelets hold out a wide, finely worked bronze bowl full of thick white curds. {HANDS}: exactly two hands. {TENTBG}.")
P('B26a', "Close view on dark cloth: a heavy wooden workman's hammer and one long wooden tent peg lie side by side. {NOPEOPLE}. {NOBLOOD}. Side light.")
P('B27a', "{TENTIN}: seen from behind, {JAEL}, stands dark against the light of the entrance; before her feet on the ground lies a long, still shape under a dark-brown blanket. {ONE} standing. {NOBLOOD}. Medium-wide view.")
V('B28a', "Behind a lattice of carved wooden slats {MOTHERS}, peers out through the gaps, stripes of light on her anxious face, one ringed hand on the slats. {ONE}. Close view.", "She moves her eyes along the gaps and looks out; her hand stays on the slats." + SHUT, 1)
P('B28b', "{EMPTY}. Seen from a high window: a long, straight, empty road through a plain, in the last evening light. No chariot, no rider. Very wide view.")
V('B29a', "In a rich room with woven hangings two ladies in fringed ochre and green robes bend to {MOTHERS}, who sits on a cushioned bench and talks to herself, twisting her rings. {THREE}. {NOWRITE}. Medium view.", "The old woman speaks quietly to herself; the two ladies stay bent toward her." + SAY, 3)
P('B30a', "Close view: a heap of dyed and embroidered cloths in blue, red and purple on an empty chair by a window. {NOPEOPLE}. {NOWRITE}. Evening light.", 'I')
P('B31a', "{EMPTY}. The sun rises in full strength over the green hills and the wide plain of a land at peace. Very wide view.")
V('B31b', "Years later in peaceful evening light: {DEBORAH}, her hair now almost white, sits under the tall palm, and children play in the grass before her. {NOHALO}. Wide view.", "She sits still and looks on; one child runs a few steps and stands. The palm stirs a little.", 0, 'I')

NOTES = ["Text: Judges 4-5 complete, 55 verses, every word spoken, one beat per verse, cut from the BSB by program. Speakers: N narrator; DB Deborah; BK Barak; JA Jael; SI Sisera. 5:1 says both sang the song: Barak's voice takes 5:19-23 (the battle and Meroz), Deborah's the rest, because 5:7 is 'I, Deborah' (a choice, D). The last sentence of 5:31 is the narrator's.",
 "The killing of Sisera (4:21, 5:26-27) is not pictured: a shadow on the tent wall, an overturned bowl, a covered shape. The BSB words are spoken in full. No blood, no wound, no dead man's face anywhere. 5:30 'a girl or two for each warrior' is spoken; the picture is a heap of cloths.",
 "5:8 'Not a shield or spear was found among forty thousand in Israel': Barak's men carry no spears and no shields (T, as far as the song tells it), but clubs, sickles, slings and short swords (4:16 speaks of the sword).",
 "The rain and flood of 4:15 are from the song (5:4, 5:20-21). 5:4-5 God's coming from Seir and Sinai is storm and cloud without any figure. 5:20 the fighting stars are paths of light in the sky.",
 "4:4 'the wife of Lappidoth': he does not appear and is not pictured. 4:11 Heber is not pictured. The land of 4:2 and 5:19 names Jabin and 'the kings of Canaan'; six kings in B19a are only 'kings' (I). 5:14-18 the tribes are unnamed men; which tribe is which is told by the words.",
 "New sheets: REF-DEBORAH, REF-BARAK (Hebrews 11:32), REF-JAEL, REF-SISERA. The text gives no looks (I). Lite unit: clips from the Lite model at 720p. Pictures without a clip are held with camera moves.",
 "Still ids: A = Judges 4, B = Judges 5, then verse and letter; clips V-<still id>."]
finish(ID, "Deborah", "Judges 4-5", C, B, VO, NOTES, ["Every spoken word is Scripture: Judges 4 and 5, complete.", "The imagery is artistic interpretation."], c1['style'].replace('in the time of Joshua', 'in the time of the judges'), takes=2)
