# exec'd by build_episode.py: second-pass prompts, selects and clip retakes
HAT = "a feather crown: a plain bronze head band from which one dense, even ring of short, stiff, upright reddish-brown feathers rises straight up all round the head like a tall brush with a flat top; no metal helmet, no crest, no plume, no loose long feathers"
B['PHIL'] = "Philistine soldiers, clean-shaven men with olive-brown skin, each wearing " + HAT + "; short-sleeved knee-length tunics of dull red or grey, plain brown leather corselets, long spears and round bronze shields"
B['PRED'] = "Philistine soldiers, clean-shaven men with olive-brown skin, each wearing " + HAT + "; short-sleeved knee-length tunics of dull red or grey and plain brown leather corselets"
B['ONEPHIL'] = "one Philistine soldier, a clean-shaven man with olive-brown skin, wearing " + HAT + "; a dull-red tunic and a plain brown leather corselet"
B['RULERS'] = "Philistine rulers, clean-shaven, hard-faced men with short dark or grey hair, each with a plain gold band round his head and an ankle-length robe with a fringed hem, one crimson, one deep blue and one ochre-yellow"
B['INLAND'] = "Behind there are only bare inland hills of pale rock: no sea, no water"
def setp(i, p, m=None):
    for s in stills:
        if s['id'] == i: s['prompt'] = p
def rep(i, a, b):
    s = next(s for s in stills if s['id'] == i); assert a in s['prompt'], i; s['prompt'] = s['prompt'].replace(a, b)
setp('A03c', "In front of a plain cloth tent, a dusty, clean-shaven young Philistine messenger in a torn grey tunic, bareheaded with short dark hair, kneels out of breath before three {RULERS}; they sit side by side and listen with growing anger. Exactly four people. Medium-wide view.")
setp('A05b', "A dense column of Philistine horsemen rides past at a walk, without stirrups or saddles: clean-shaven, beardless men, each wearing " + HAT + "; dull-red tunics and leather corselets, spears held upright. Brown and black horses shoulder to shoulder. {INLAND}. Medium-wide view from the side.")
setp('A14c', "{EMPTY}. A low, square altar of rough unhewn field stones on dry, cracked ground, its fire gone out: only grey ash and charred wood ends on top, and the long evening shadow of one standing man falls across the stones; the man himself is outside the picture. No smoke. {GILBG}. Low close view.")
setp('A19c', "Three {RULERS}, stand round a rough wooden table on which lie one short dull bronze sword and one bronze spearhead; the one in the middle lays his flat hand on them in a gesture of forbidding. Exactly three people. Behind them only a plain cloth tent wall. Medium view.")
setp('A21b', "Seen from above: on a rough wooden table lie side by side an iron plowshare, a mattock head, a wooden-handled pitchfork, an axe and a long wooden oxgoad with a metal point, all worn and dull, and beside them two small, rough, jagged broken lumps of silver, uneven like gravel, not round and not flat. No hands, no people, no coins.")
setp('B11b', "Exactly five {PHIL}, lean over a low breastwork of rough stones on a clifftop and point down into a dry gorge, laughing and calling to one another in surprise. {NOBLOOD}. {INLAND}. Medium view from below.")
setp('B11c', "Close view of {ONEPHIL}, grinning scornfully and pointing down over the edge of a rough stone wall. {ONE}. Behind him only sky.")
setp('B13c', "On a clifftop above a dry gorge, behind a low breastwork of rough stones, five {PRED}, stumble back in shock from the edge, their hands thrown up, the laughter gone from their faces. {INLAND}. No Israelites. {NOBLOOD}. Medium view.")
setp('B15c', "Close view of the terrified face of {ONEPHIL}, gripping a wooden spear shaft in both hands, his mouth closed. {ONE}. Behind him blurred cloth tents and running shapes.")
rep('B15a', '{NOBLOOD}. Wide view.', '{NOBLOOD}. {INLAND}. Wide view.')
if 'B14a' in [s['id'] for s in stills]: rep('B14a', '{NOBLOOD}. Wide view.', '{NOBLOOD}. {INLAND}. Wide view.')
SEL = dict(A01a=2,A01b=2,A02a=2,A02c=2,A03d=2,A03e=1,A04a=1,A04c=1,A05a=1,A05c=2,A06a=3,A06b=1,A06c=3,A07a=1,A07b=2,A07c=2,A08a=3,A08b=1,A08c=3,A08d=2,A09a=2,A09b=2,A09c=3,A11b=2,A11c=1,A12b=2,A13b=2,A13c=2,A14b=3,A15b=3,A16b=3,A17a=1,A17b=1,A18b=1,A19a=2,A20a=1,A20b=1,A21a=3,A22a=2,
 B02a=3,B02b=2,B03b=2,B03c=1,B04a=2,B04b=1,B05a=3,B06c=2,B12a=1,B14b=1,B15b=1,B15d=1,B16a=2,B16b=2,B17c=3,B18a=3,B20a=2,B20c=1,B21a=2,B21b=3,B22a=1,B22b=2,B23a=2,B24a=3,B24b=1,B24c=2,B25a=1,B25b=1,B26a=2,B26b=2,B27b=1,B28b=1,B30a=1,B31a=2,B31b=2,B32a=1,B32b=1,B33a=1,B33b=2,B33c=1,B34a=3,B34b=3,B34c=2,B35a=2,B35b=1,B36a=3,B36b=1,B37a=2,B37b=2,B37c=2,B38a=3,B39a=1,B39b=1,B40b=3,B41a=2,B41c=3,B42a=1,B44a=3,B45a=2,B45c=3,B46a=3,B46b=1,B47a=1,B47b=1,B47c=3,B47d=2,B47e=1,B48a=2,B48b=1,B50a=2,B51a=1,B52a=1,B52b=2,B52c=2)
SELECTS.update(SEL)
GRAVE = "He is grave: his lips are closed, the corners of his mouth turn down, he does not smile and no teeth show"
B['GRAVE'] = GRAVE
setp('B29b', "In an oak wood, {JONATHAN}, stands and speaks earnestly to three tired bearded men in wool tunics who sit on the ground before him; one of his hands is open at chest height, the other holds a plain straight wooden staff. His face is serious and troubled, he does not smile. Exactly four people. {FORBG}. Medium view.")
setp('B42b', "{JONATHAN}, stands alone on a bare hilltop, a ring of silent bearded men in wool tunics far behind him, all looking at him. {GRAVE}. {NOHALO}. No tents, no buildings, grey overcast sky. Medium-wide view.")
setp('B43b', "Medium-close view of {JONATHAN}, facing someone outside the picture, holding {JSTAFF}, upright in one hand, honest and sad. {GRAVE}. {ONE}. {NOHALO}. {HILLBG}. Grey overcast light.")
setp('B44b', "Close view of {JONATHAN}, his eyes lowered, accepting a sentence of death, still. {GRAVE}. {ONE}. {NOHALO}. {HILLBG}. Grey overcast light.")
setp('B14a', "Seen from behind: in the foreground {JONATHAN}, and {BEARER}, stride forward side by side across a stony hilltop field; before them {PRED}, run away from them toward the far edge of the field, all of them seen from behind, showing only their backs, some stumbling, their spears dropped on the ground. {NOBLOOD}. {INLAND}. Wide view.")
SELECTS.update(dict(A02b=2,A03a=2,A10a=3,A10b=2,A11a=3,A13a=1,A14a=3,A15a=2,A16a=2,A22b=1,B01a=2,B01b=3,B03a=3,B06a=3,B06b=2,B07a=1,B08a=1,B09a=1,B09b=1,B10a=2,B10b=3,B11a=1,B12b=2,B13a=1,B13b=1,B13d=3,B17a=1,B17b=1,B18b=1,B19a=1,B19b=2,B27a=2,B27c=1,B28a=1,B29a=1,B30b=2,B36c=3,B40a=2,B41b=1,B41d=1,B43a=3,B45b=3,B45d=3,B49a=2,B49b=2,B50b=2))
B['OFFICER'] = "an unarmed old Israelite officer with a grey beard and a plain brown head cloth, in an ankle-length robe of dull-green wool with a rope belt and empty hands"
def refs(i, r): next(s for s in stills if s['id'] == i)['refs'] = r
refs('B17a', ['SAUL']); refs('B17b', [])
setp('B17a', "Under {POMTREE}: {SAUL}, on his feet, on the left, gives an order to {OFFICER}, who stands before him on the right. {TWO}. {NOWEAP}. {NOHALO}. {POMBG}. Medium view.")
setp('B17b', "{OFFICER}, walks along a line of standing {TROOPS}, counting them with his open hand. {NOWEAP}. No tents, no buildings. Medium-wide view.")
setp('B14a', "Seen from behind: in the foreground on the left {JONATHAN}, and on the right {BEARER}, stride forward side by side across a stony hilltop field; both are bareheaded with loose dark curly hair and wear nothing on their heads. Far in front of them a scattered band of small, distant {PRED}, runs away over the field, all of them seen from behind. Dropped spears lie on the ground between. {NOBLOOD}. {INLAND}. Wide view.")
SELECTS.update(dict(A03b=1,A03c=2,A05b=2,A05d=2,A12a=2,A14c=2,A18a=2,A19b=1,A19c=3,A21b=3,A23a=2,B11b=3,B11c=3,B13c=3,B15a=2,B15c=2,B20b=1,B17a=3,B17b=1,B29b=1,B42b=3,B43b=1,B44b=1))
def mot(i, new, old=None):   # replace the motion sentence(s) of a clip
    c = next(c for c in clips if c['from'] == i); m = next(x[4] for x in S if x[0] == i); assert m in c['prompt'], i; c['prompt'] = c['prompt'].replace(m, new)
mot('A21b', "The tools and the two rough lumps of silver lie perfectly still. Nothing moves but a faint shift of shadow at the edge of the table.")
RETAKES = {}
setp('B14a', "Seen from behind: in the foreground on the left {JONATHAN}, and on the right {BEARER}, stride forward side by side across a stony hilltop field. Far in front of them a scattered band of small, distant enemy soldiers in dull-red and grey tunics and brown leather corselets, all bareheaded with short dark hair, runs away over the field, all of them seen from behind. Dropped spears and round bronze shields lie on the ground between. No one wears anything on his head: no hats, no crowns, no feathers, no helmets. {NOBLOOD}. {INLAND}. Wide view.")
SELECTS['A20a'] = 3
RETAKES.update({
 'A06c': ["The three men far down in the dark cistern stand still and look up; one slowly draws his arms closer to his body. The rock walls stay solid and dark from beginning to end: no opening, no window, no light and no patch of sky ever appears in them."],
 'A14c': ["Only the shadow on the ground grows very slowly a little longer. Everything else is a still painting and stays exactly as it is: the stones, the grey ash, the charred wood, the cracked empty ground. The place stays deserted from beginning to end: nobody is seen and nobody comes."],
 'A20a': ["Seen from behind, the men walk slowly on down the road away from us, toward the green plain and the sea. Their tools stay resting on their shoulders the whole time. No one turns round, no one stops."],
})
RETAKES.update({
 'B04a': ["Everything is a still painting and stays exactly as it is: the cliffs, the stones and the sky. Only the dry grass at the front stirs a little. The clouds do not move, change or grow and no new cloud, smoke or vapour appears."],
 'B11a': ["The two men stand side by side with their arms at their sides, then slowly lift their faces and look up. The younger man carries only the round shield on his back: no sword and no hilt ever appears behind him."],
 'B12b': ["Only the man in green speaks, looking back over his shoulder; his lips barely part. The man in orange listens with closed lips from beginning to end and nods once."],
 'B13d': ["He stands on the clifftop and slowly turns his head to look across the field. His arms stay as they are painted. The sword stays short and dull, dark bronze-brown the whole time: it never shines, flashes, grows longer or turns white or silver."],
 'B21a': ["The bearded men take one slow step toward us and stop, their hands open. Their faces stay serious and their mouths stay closed from beginning to end. The camp and the soldiers behind stay exactly as they are painted."],
 'B22a': ["The men stand at the mouth of the cave and among the thorn bushes and look down the hill; the one in front lifts his head. The same men stay in the same places at the same size, with the same things in their hands from beginning to end. The dark cave stays dark."],
 'B26b': ["The closed fist trembles a little and stays where it is, beside the honeycomb, from beginning to end. The honey hangs in its drops and does not fall."],
 'B27a': ["He stands still and looks down at the honeycomb; his arm presses the staff down a very little. The honeycomb stays exactly the same size and shape on the dry leaves: no honey flows out over the ground and nothing glows."],
})
SELECTS['B14a'] = 2
SKY = " The sky is a still painting and does not change from the first frame to the last."
RETAKES.update({
 'B36b': ["The four men sit still by the fire; one lowers his eyes. Their heads do not move and their mouths stay closed. The fire stays exactly the same size and brightness, and the light on their faces does not grow brighter."],
 'B39b': ["The men stand in silence with lowered eyes; a few shoulders rise and fall with their breath. All mouths stay closed." + SKY],
 'B41b': ["He holds the closed pouch still in both hands and looks down at it. The pouch stays closed and the same size." + SKY],
 'B42b': ["He stands still with his arms at his sides and looks straight ahead; he breathes slowly and blinks once. His head does not tilt back. The men behind him stay where they are." + SKY],
 'B46a': ["The same soldiers walk very slowly on, away from us, only a few steps, each keeping his flat-topped feather crown. No one new comes into the picture from any side, and the front of the picture on the left stays empty ground."],
 'B46b': ["The king stands still, facing us, his head sinking slowly; he does not walk and does not turn, and we never see his back. The men behind him stand still with hanging heads. His mantle hangs still against his body, keeps its dusty dark colour and does not spread like a cape."],
 'B47b': ["The soldiers move slowly on along the slope in the direction they already face, away from the left side of the picture. No one turns round, no one stops and no one raises a shield or a spear."],
})
