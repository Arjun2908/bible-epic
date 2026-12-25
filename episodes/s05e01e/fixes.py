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
