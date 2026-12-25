#!/usr/bin/env python3
"""Builds episodes/s04e03d/episode.json (Judges 21, complete; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's04e03d'; c = L('s04e03c')
C = {}
B = {k: c['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'ISRM', 'HILLS', 'HILLBG', 'VILL', 'NOWRITE', 'EMPTY', 'PEOPLEJ', 'NOGORE', 'BENJ', 'ASSEMB', 'ALTARJ', 'RIMMON']}
B.update({
 "ELDERSJ": "elders of Israel, grave, grey-bearded Israelite men between fifty-five and seventy-five with olive-brown skin, in ankle-length wool robes of brown, ochre, grey and dull green",
 "SURV": "exhausted Benjamite survivors, lean, bearded Israelite men between twenty-five and forty with hollow cheeks and torn, dusty knee-length tunics of dark-green and dark-red wool, without weapons",
 "WOMEN": "grown Israelite women of about twenty-five with olive-brown skin, in plain ankle-length long-sleeved wool dresses of dull red, brown and grey-blue with cream linen head scarves",
 "SHILOH": "Shiloh, a small village of low, flat-roofed fieldstone houses in a green valley with one long, brown, box-shaped tent sanctuary beside it, ringed by hills with vineyards",
 "JABESH": "Jabesh-gilead, a small walled town of low, flat-roofed fieldstone houses on a green, wooded hillside above a river valley",
 "VINEY": "a wide vineyard with high, dense, leafy vines on a stony slope",
})
VO = {"PE": "am_echo", "IS": "am_liam", "EL": "bm_lewis"}
def beat(v, *sp):
    t = bsb.verse('JDG', 21, v); parts = [p.strip() for p in re.split('[“”]', t) if p.strip()]; assert len(parts) == len(sp), (v, parts)
    author._beats.append({"id": f"bjdg21_{v:02d}", "ref": {"book": "JDG", "ch": 21, "v": [v, v]}, "segs": [{"sp": s, "text": p} for s, p in zip(sp, parts)]})
N = 'N'
for v, sp in {1: (N, 'IS'), 2: (N,), 3: ('PE', N, 'PE'), 4: (N,), 5: (N, 'PE', N), 6: (N, 'PE'), 7: ('PE',), 8: (N, 'PE', N), 9: (N,), 10: (N, 'EL'), 11: ('EL',), 12: (N,), 13: (N,), 14: (N,), 15: (N,), 16: (N, 'EL'), 17: (N, 'EL'), 18: ('EL', N, 'IS'), 19: ('EL', N, 'EL'), 20: (N, 'EL'), 21: ('EL',), 22: ('EL',), 23: (N,), 24: (N,), 25: (N,)}.items(): beat(v, *sp)
print(len(author._beats), 'beats', sum(len(s['text'].split()) for x in author._beats for s in x['segs']), 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
P('A01a', "On {ASSEMB}, under a dark, heavy sky a great ring of {ISRM}, stands with right hands raised in an oath. {GRAVE}. {NOGORE}. Wide view.")
P('A01b', "Close view of a bearded Israelite man of about forty in a brown wool tunic, his jaw hard, his right hand raised, swearing in anger. {ONE}. {HILLBG}.")
P('A02a', "Evening: {PEOPLEJ}, sits on the bare ground {ASSEMB}, bowed and weeping, many with their hands over their faces. {GRAVE}. Wide view.")
P('A02b', "Close view of an old Israelite man with a white beard and torn neckline, weeping with closed eyes, ash on his grey hair. {ONE}. {HILLBG}.")
P('A03a', "A crowd of {HEBREWS}, on their knees, lifts open hands and tear-stained faces to a dark evening sky. {NOHALO}. Medium-wide view from slightly above.")
P('A03b', "Eleven plain wooden staffs stand upright side by side in the stony ground, and beside them, at the end of the row, lies one single broken staff in the dust. {NOPEOPLE}. {NOWRITE}. Low evening light. Medium view.", 'I')
P('A04a', "Grey early morning: six {HEBREWS}, all men, carry rough field stones and build {ALTARJ}. Exactly six men. {NOGORE}. {HILLBG}. Medium-wide view.")
P('A04b', "At sunrise {ALTARJ}, stands {ASSEMB}, and far behind it, small, the silent people wait. {NOGORE}. Wide view.")
P('A05a', "Four {ELDERSJ}, stand close together and look searchingly over a crowd out of the picture, one with his hand shading his eyes. {FOUR}. {HILLBG}. {GRAVE}. Medium view.")
P('A05b', "Seen from above: groups of {ISRM}, stand in separate blocks on a stony hilltop with lanes between them, and one place among them is left empty, bare ground. {NOGORE}. Very wide view.", 'I')
P('A06a', "Two {ELDERSJ}, sit on stones at a small dying fire at dusk; one hides his face in his hands, the other stares into the embers. {TWO}. {HILLBG}. Medium view.")
P('A06b', "{EMPTY}. A burnt-out, deserted village of low fieldstone houses with black, roofless walls and an open, broken gate under a pale sky, thin smoke over it. {NOGORE}. Wide view.", 'I')
P('A07a', "Close view of an Israelite father of about fifty who holds his grown daughter of about twenty-five protectively by the shoulders; both look troubled to the right. {TWO}. {HILLBG}. {GRAVE}.", 'I')
P('A08a', "An Israelite man of about thirty with a tally stick stands before four {ELDERSJ}, and shakes his head, one open hand held out, empty. Exactly five men. {HILLBG}. {GRAVE}. Medium view.")
P('A08b', "{EMPTY}. {JABESH}, seen from across the valley in quiet morning light. {NOWRITE}. Very wide view.")
P('A09a', "Close view: an old man's hand cuts one more notch into a long wooden tally stick with a small bronze knife. {HANDS}: exactly two hands. {NOWRITE}.", 'I')
P('A10a', "Seen from behind: a long, dark column of {ISRM}, marches away from us down into a river valley at dusk, their spears against a red sky. {NOGORE}. Nobody looks back. Very wide view.")
P('A10b', "Close view of a young Israelite soldier in a grey tunic, listening to an order, sick with horror, his eyes wide. {ONE}. {HILLBG}. {NOGORE}.", 'D')
P('A11a', "{EMPTY}. {JABESH}, at night, all dark and silent, its gate standing open, under a heavy black sky. {NOGORE}. Wide view.", 'I')
P('A11b', "On an empty, moonlit village street lie an overturned clay jug, a dropped shawl and one small wooden toy cart. {NOPEOPLE}. {NOGORE}. Low, close view.", 'I')
P('A12a', "Under a grey sky a long line of {WOMEN}, walks bowed and close together along a stony road, holding one another's hands; a few {ISRM}, walk beside them with lowered eyes. {GRAVE}. {NOGORE}. Wide view.")
P('A12b', "Close view of two {WOMEN}, sisters, leaning their foreheads together, grieving. {TWO}. {HILLBG}. {GRAVE}.")
P('A13a', "Three {ELDERSJ}, with empty, open hands held up in peace, stand small at the foot of {RIMMON}, and call up to it. {THREE}. Wide view.")
P('A13b', "In a dark cave mouth high in a pale cliff crouch five {SURV}, and look down with fear and disbelief. Exactly five men. Medium view.")
P('A14a', "{SURV}, climb down a steep, pale cliff path one behind the other, blinking in the sunlight. {NOGORE}. Medium-wide view.")
P('A14b', "In a camp of low tents {SURV}, stand on the left and a silent group of {WOMEN}, on the right, a wide empty space between them; nobody looks at anybody. {GRAVE}. Wide view.")
P('A15a', "{PEOPLEJ}, stands with bowed heads round a wide gap in their ring, where nobody stands. {GRAVE}. {HILLBG}. Wide view from slightly above.", 'I')
P('A16a', "Night: six {ELDERSJ}, sit in a ring round a low fire and take counsel with worried faces. Exactly six men. {GRAVE}. Medium view.")
P('A17a', "Close view by firelight of one of the elders, about seventy, with a long grey beard and an ochre robe, arguing earnestly with one open hand. {ONE}. Darkness behind.")
P('A18a', "Close view by firelight of another elder, about sixty, with a square grey beard and a brown robe, shaking his head, his eyes closed in distress. {ONE}. Darkness behind.")
P('A18b', "Very close view of many raised right hands of men, dark against a stormy sky. No faces. {NOWRITE}.", 'I')
P('A19a', "{EMPTY}. {SHILOH}, in warm late summer light. Very wide view.")
P('A19b', "By firelight an elder in an ochre robe draws with a stick in the dust and points, while two other elders bend over to look. {THREE}. {NOWRITE}. Medium view.", 'I')
P('A20a', "Four {ELDERSJ}, on the left speak in low voices to three {SURV}, on the right, at night beside a tent. Exactly seven men. {GRAVE}. Medium view.")
P('A20b', "{VINEY}, in dusk: between the leaves, half hidden, the watching faces of several {SURV}. {GRAVE}. Medium view.")
P('A21a', "On a green meadow before a village a wide ring of {WOMEN}, dances hand in hand in golden evening light, with hand drums, their hair covered, glad and dignified. {HILLBG}. Wide view.")
P('A21b', "Close view of an Israelite woman of about twenty-five in a dull-red dress and cream head scarf, dancing with a hand drum, laughing with closed lips, not knowing that anyone is watching. {ONE}. Green vines behind her, out of focus.")
P('A21c', "Seen from inside a dark vineyard between big leaves: far off, small and bright in the sun, a ring of dancing women on a meadow. No faces near us. Wide view.")
P('A22a', "Two angry, grieving Israelite fathers in brown and grey tunics stand before three {ELDERSJ}, and hold out their empty hands; the elders look away. Exactly five men. {GRAVE}. {HILLBG}. Medium view.")
P('A22b', "Close view of a grey-bearded Israelite father, his eyes full of tears, clutching a cream linen head scarf in both hands. {ONE}. {HILLBG}.", 'D')
P('A23a', "Dusk on an empty, trampled meadow: hand drums, a dropped cream head scarf and scattered flowers lie in the grass. {NOPEOPLE}. {NOGORE}. Low, close view.", 'I')
P('A23b', "Seen from far away: small, dark figures of men and women hurry in pairs over a hill crest away from us under a red evening sky. Very wide view.")
P('A23c', "{SURV}, now washed, rebuild the black, broken wall of a small hill town with rough field stones; a grown woman in a brown dress stands apart, seen from behind, and looks into the distance. {HILLBG}. Medium-wide view.")
P('A24a', "Many small groups of {HEBREWS}, with bundles and donkeys separate on a wide hilltop and walk down different paths into different valleys, seen from behind. Very wide view.")
P('A24b', "An Israelite man of about forty in a grey tunic comes home at evening to a small fieldstone house and stops, tired, at the door, his spear lowered, his face dark with memory. {ONE}. {HILLBG}. Medium view.", 'D')
P('A25a', "A single, plain, empty stone seat stands on a bare hilltop in wind and fading light. No crown. {NOPEOPLE}. {NOWRITE}. Wide view.", 'I')
P('A25b', "{EMPTY}. {HILLS}, in the last light, under an immense, dark, restless sky, with a few tiny separate lights of villages far apart. Very wide view.", 'I')
notes = ["Text: Judges 21 complete, 25 verses, every word spoken, one beat per verse, cut from the BSB by program. Speakers: N narrator, IS the oath, PE the people, EL the congregation's leaders and elders.",
 "Still ids: A, then verse number and letter. Tags: T from the text, I inferred, D dramatized. No sheets: the chapter names no person.",
 "The chapter tells wrongs without approving them; 21:25 is its own judgment. Nothing is softened in the words and nothing violent is pictured: the attack on Jabesh-gilead is a marching column and a silent, dark, empty town; the seizing at Shiloh is the dance, the watchers, and afterwards the empty meadow. All the women are painted as grown women of about twenty-five, fully dressed, with dignity and grief; no couple is shown as happy. Assembly must not add anything.",
 "21:3 the missing tribe is a broken staff beside eleven (I, after Numbers 17:2). 21:19 the road names are spoken, no map. 21:25 'no king' is an empty stone seat (I).",
 "A paintings unit: shots with autoshots.py, no view over 6 seconds."]
finish(ID, "No King in Israel", "Judges 21", C, B, VO, notes, ["Every spoken word is Scripture: Judges 21, complete.", "The imagery is artistic interpretation."], c['style'], takes=2)
json.dump({"letters": {"A": "bjdg21_"}, "cues": {"swell": ["A03a", "A04a"], "strike": None, "resolve": "END"}}, open(f'episodes/{ID}/layout.json', 'w'), indent=1)
