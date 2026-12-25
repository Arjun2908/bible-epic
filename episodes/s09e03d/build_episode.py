#!/usr/bin/env python3
"""Builds episodes/s09e03d/episode.json (Acts 18). Run from the repo root. REBUILD before generating: TIMOTHY is read from s09e03c as soon as that file holds him."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's09e03d'; a = L('s08e01a'); q = L('s09e01b'); p = L('s09e01a'); t = L('s09e03a'); w = L('s09e02a')
C = {'PAUL': t['characters']['PAUL'], 'SILAS': L('s09e03b')['characters']['SILAS']}
try: C['TIMOTHY'] = next(v for k, v in L('s09e03c')['characters'].items() if 'TIMOTHY' in k)
except (OSError, StopIteration): C['TIMOTHY'] = {"name": "Timothy", "ref": "refs/REF-TIMOTHY.jpg", "voice": "", "desc": "Timothy, a slim young man of about twenty-two"}; print('WARNING: s09e03c has no TIMOTHY yet: rebuild before generating')
C['AQUILA'] = {"name": "Aquila", "ref": "refs/REF-AQUILA.jpg", "voice": "bm_daniel",
  "desc": "Aquila, a Jewish tentmaker from Pontus of about forty-five, stocky and strong-armed, with light olive skin, a broad, honest, slow face with a wide nose, heavy eyelids and calm blue-grey eyes, thick, straight, ash-brown hair cut round the head and a short, broad, ash-brown beard, wearing a knee-length tunic of dull brick-red wool with the sleeves pushed up, a leather work apron and leather sandals"}
C['PRISCILLA'] = {"name": "Priscilla", "ref": "refs/REF-PRISCILLA.jpg", "voice": "af_sarah",
  "desc": "Priscilla, a mature woman of about forty with fair olive skin, an alert, clever, oval face with high cheekbones, a narrow, straight nose, fine lines round her quick brown eyes and a firm, humorous mouth, dark-brown hair with a few grey threads pinned up in a plain knot under a pale yellow linen head shawl, wearing an ankle-length, long-sleeved dress of slate-green wool with a woven brown belt"}
C['APOLLOS'] = {"name": "Apollos", "ref": "refs/REF-APOLLOS.jpg", "voice": "bm_lewis 1",
  "desc": "Apollos, a Jewish scholar from Alexandria of about thirty-five, tall, slender and graceful, with warm brown skin, a fine, long, noble face with a high, smooth forehead, a long straight nose, full lips and large, glowing black eyes, a cap of short, tight black curls and a short, carefully trimmed black beard, wearing an ankle-length tunic of fine white linen, a long mantle of deep saffron-orange wool with tassels at its corners and leather sandals"}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'NOSMILE']}
B['EMPTYH'] = p['blocks']['EMPTYH']; B.update({k: t['blocks'][k] for k in ['SYNP', 'SYNPBG', 'LISTEN', 'SHIP', 'GREEKS', 'GRAVE', 'MROAD', 'ANTROOM', 'CHURCHA']})
B.update({
 "CORINTH": "Corinth, a big, busy city of cream-coloured, tile-roofed houses on a plain between two blue seas, at the foot of one huge, steep, bare, flat-topped rock mountain; no domes, no towers",
 "STREETC": "a paved street in Corinth between plain, two-storey houses of cream-coloured plaster with tiled roofs, in clear daylight; no signs, no statues, no arches",
 "SHOP": "a tentmaker's workshop, a deep, plain room open to the street, with rolls of brown goat-hair cloth and tan leather, a low wooden work bench and hemp cords; no signs, no pictures",
 "SHOPBG": "Behind there are only rolls of brown goat-hair cloth against a plain plastered wall, out of focus",
 "CRISPUS": "Crispus, the leader of the synagogue, a stately Jewish man of about sixty with a full, wavy silver beard, in a long cream tunic and a dark-blue tasselled mantle",
 "TITUS": "Titus Justus, a friendly, clean-shaven, round-faced Roman of about fifty with short grey hair, in a long white tunic and a moss-green mantle",
 "GALLIO": "Gallio, the Roman proconsul, a clean-shaven man of about fifty with a pale, cultivated, weary face, thin lips and short, brushed-forward grey hair, in a white tunic with two narrow purple stripes and a plain white wool toga",
 "SEAT": "a high, broad, plain platform of pale blue-grey marble blocks in the open market place of Corinth, with a few steps and one plain, backless ivory-coloured folding chair on it; no statues, no writing, no canopy",
 "ACCUS": "four bearded Jewish men in long brown, grey and blue tasselled mantles",
 "SOSTH": "Sosthenes, a thin, balding Jewish man of about fifty-five with a grizzled, pointed beard in a grey tunic and a dark-red tasselled mantle",
 "ROMSOLD": "Roman soldiers in rust-brown tunics, plain iron mail and round iron helmets without crests, with wooden staffs",
 "NIGHTR": "a small, plain, plastered bedroom at night with a low bed, a woollen blanket and a stool; no windows, no pictures",
 "EPH": "Ephesus, a great harbour city of white and cream-coloured houses with tiled roofs between two green hills at the end of a calm, blue bay; no domes, no towers",
 "ROOFR": "a simple upper room in Ephesus with whitewashed walls, woven mats, a low table and one small clay oil lamp, in the evening; no windows, no pictures",
})
B['PAULS'] = C['PAUL']['desc'].replace("short, straight black hair greying at the sides and receded far back from the forehead, and a full", "a completely shaved, smooth, bald head with no hair at all, and a full"); assert 'shaved' in B['PAULS']      # after 18:18; no sheet attached
VO = {"PL": "bm_george 1", "JS": "am_adam 1", "AC": "am_echo", "GA": "bm_fable 1"}
SP = {('ACT', 18, 6): 'PL', ('ACT', 18, 9): 'JS', ('ACT', 18, 10): 'JS', ('ACT', 18, 13): 'AC', ('ACT', 18, 14): 'GA', ('ACT', 18, 15): 'GA', ('ACT', 18, 21): 'PL'}
beats([('ACT', 18, 1, 28)], SP)
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN + " No one new enters from any side."

for k, r in [('AQUILA', 'REF-AQUILA'), ('PRISCILLA', 'REF-PRISCILLA'), ('APOLLOS', 'REF-APOLLOS')]:
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: 18:1-11 Corinth
S('A01a', "Seen from behind, {PAUL}, alone, a bundle on his shoulder, walks down a dusty road toward {CORINTH}. {ONE}. Hazy afternoon light. Wide view.",
  "He walks slowly on down the road, away from us, seen from behind the whole time. Exactly one man." + AIR + SKY)
S('A02a', "In {SHOP}: {AQUILA}, on the left and {PRISCILLA}, on the right look up from their work and welcome {PAUL}, who stands in the open front with his bundle. {THREE}. Medium view.",
  "Aquila speaks a few friendly words; the two others stand still with closed lips. Exactly three people." + LIPS + FR)
P('A02b', "Painted as a memory in dim, amber light: seen from behind, Jewish families with bundles, old people and children walk away from us along a paved road, out of a great city of tiled roofs on low hills. {NOWRITE}. No domes, no soldiers. Wide view.")
S('A03a', "In {SHOP}: {PAUL}, and {AQUILA}, sit side by side on low stools and sew one large piece of brown goat-hair cloth, that lies across both their knees; {PRISCILLA}, behind them cuts a hemp cord. {THREE}. Medium view.",
  "The two men hold the cloth on their knees and look at the seam; their hands rest on it. Exactly three people. Lips stay closed." + FR)
P('A03b', "Close view of a man's weathered hands, coming from dark-grey wool sleeves, pushing a big bone needle with a thick cord through coarse brown goat-hair cloth. {HANDS}: exactly two hands. No metal.")
S('A04a', "In {SYNP}: {PAUL}, stands in the middle and reasons, one open hand held out, with {LISTEN}, on the benches; {CRISPUS}, sits in the first place and strokes his beard thoughtfully. Wide view.",
  "Paul speaks, his hand held out; the others sit still and listen." + LIPS + FR)
S('A05a', "In {STREETC}: {SILAS}, and {TIMOTHY}, dusty travellers with bundles, reach {PAUL}, who spreads his arms to them, overjoyed. {THREE}: three men. Medium view.",
  "The three men stand on their places and look at one another, glad; their hands stay open as they are painted. Exactly three men. Lips stay closed, no teeth show." + FR)
S('A05b', "Close view of {PAUL}, in {SYNP}, testifying with all his heart, both open hands held out before him. {ONE}. {SYNPBG}. {NOHALO}.",
  "He speaks with all his heart, his hands held still." + LIPS + EYES + FR)
S('A06a', "In {SYNP}: three men on a bench have jumped up, shouting and waving {PAUL}, away, who stands on the left, upright and silent. {FOUR}: four men. {EMPTYH}. Medium view.",
  "The three men speak angrily, each in the posture he is painted in; Paul stands still with closed lips. No one touches him. Exactly four men." + LIPS + FR)
S('A06b', "{PAUL}, at the door of the synagogue, holds the edge of his plum-brown mantle in both hands and shakes it out before him, grave and sorrowful. {ONE}. {SYNPBG}. Medium view.",
  "He holds the edges of his mantle in his two hands and looks down at the cloth, which trembles very slightly. It does not fly up, swing or spread. His lips stay closed. Exactly one man." + LIPS + EYES + FR)
S('A07a', "In {STREETC}: two plain doors side by side; from the left one {PAUL}, has come out, and before the right one stands {TITUS}, and invites him in with an open hand. {TWO}. Medium-wide view.",
  "The friendly man holds his open hand toward his door; Paul stands and looks at him. Exactly two men. Lips stay closed." + FR)
S('A08a', "In a well-kept house {CRISPUS}, his wife, a grey-haired woman in a dark-blue shawl, two grown sons, a daughter of about thirty and two servants kneel together, moved, before {PAUL}, who stands on the right with lifted hands. Exactly eight people. {NOHALO}. Medium-wide view.",
  "The family kneels still and looks at Paul; Paul prays quietly, his hands held as they are painted. No light grows. Exactly seven people." + FR)
S('A08b', "On the flat, pebbly shore of a quiet bay {SILAS}, stands waist-deep in calm water beside a clean-shaven Corinthian man in a long cream tunic, wet and radiant; on the shore {GREEKS}, fully dressed, wait. Medium-wide view.",
  "The two men stand still in the water; the people on the shore wait. The water is a flat painted surface that does not move." + FR)
S('A09a', "In {NIGHTR}: {PAUL}, has sat up in bed in a plain undertunic and looks up, listening, toward a soft, white-golden brightness that falls from outside the picture above. {ONE}. {FORMLESS}. {NOHALO}. Medium view.",
  "He sits still and listens; the brightness stays exactly the same size, shape and strength from the first frame to the last. His lips stay closed. Exactly one man." + EYES + FR)
P('A10a', "Night over the roofs of Corinth: in many of the dark houses, near and far, one small, warm light shines in a doorway. {NOPEOPLE}. {NOWRITE}. The dark, flat-topped rock mountain behind, a few small stars. Very wide view from above.")
S('A11a', "In the inner courtyard of a plain house {PAUL}, sits and teaches; {AQUILA}, {PRISCILLA}, and {TITUS}, sit among some fifteen {GREEKS}, rich and poor, slaves and free, round him on mats. {EMPTYH}. Autumn light. Medium-wide view.",
  "Paul speaks quietly with one open hand; the people sit still and listen." + LIPS + FR)

# ===== B: 18:12-17 Gallio
S('B12a', "In a street {ACCUS}, hold {PAUL}, by the arms and hurry him along toward the right, while others press behind. {GRAVE}. Medium view.",
  "The men hold his arms fast; every man stays on his place as he is painted, breathing hard; Paul looks straight ahead with closed lips. No one strikes." + FR)
S('B12b', "In the market place of Corinth: on {SEAT}, sits {GALLIO}, above; below before the steps stand {PAUL}, on the left, and {ACCUS}, on the right; two {ROMSOLD}, stand at the sides. Wide view.",
  "The proconsul sits still and looks down; the men below stand still. No one goes up the steps." + SKY + FR)
S('B13a', "{ACCUS}, look up to the left and accuse; the foremost, grey-bearded, points with a stretched-out arm to the side. {FOUR}: four men. Behind them only blue-grey marble blocks. Medium view.",
  "Only the foremost man speaks, loudly, his arm still; the three others keep their lips closed. Exactly four men." + LIPS + FR)
S('B14a', "Close view of {PAUL}, who has just lifted his hand and opened his mouth to speak, and stops, surprised, looking up to the right. {ONE}. Behind him only blue-grey marble blocks. {NOHALO}.",
  "He holds his hand lifted and does not speak; he looks up to the right. His lips close." + EYES + FR)
S('B14b', "{GALLIO}, seated on his folding chair on the high platform, seen from below, cuts off the talk with one lifted flat hand, bored and firm. {ONE}. Open sky and the flat-topped rock mountain behind. Medium view.",
  "He speaks calmly and coldly, his flat hand held still." + LIPS + EYES + SKY + FR)
S('B15a', "Close view of {GALLIO}, one eyebrow raised, turning his face a little away with a tired, dismissive look. {ONE}. Pale sky behind.",
  "He speaks one dismissive sentence and looks to the side; his head stays as it is painted." + LIPS + EYES + FR)
S('B16a', "Before the steps of {SEAT}: two {ROMSOLD}, with their staffs held crosswise push {ACCUS}, back from the platform. Exactly six men. Medium-wide view.",
  "The two soldiers hold their staffs crosswise before them; the four men lean away from them and stay where they are. The seated man does not move. No one strikes. Exactly seven men." + FR)
S('B17a', "In the market place an angry crowd of men, seen from behind, closes round {SOSTH}, who lifts both arms before his face; only his arms, his forehead and his dark-red mantle are still seen. No sticks, no blood. Medium view.",
  "The backs of the crowd stand close round him; he holds his arms before his face. No one strikes a blow." + FR)
S('B17b', "On {SEAT}: {GALLIO}, sits and looks calmly at a wax tablet that a secretary, a clean-shaven young man in a plain tunic, holds out to him, his back half turned to the noise below; far below, small, the crowd. {NOWRITE}. Medium view.",
  "He looks at the blank tablet and does not turn his head. The two on the platform stay as they are. The crowd below is a still painting." + FR)

# ===== C: 18:18-23 the journey back
S('C18a', "On the plain stone quay of a small harbour near Corinth: about ten {GREEKS}, men and women, embrace {PAUL}, {SILAS}, and others in farewell, some in tears. {EMPTYH}. Medium-wide view.",
  "The people hold one another; each keeps the posture he is painted in. Lips stay closed." + SKY + FR)
S('C18b', "In a small, plain barber's room in the harbour town {PAUL}, sits on a stool with bowed head, half of his head already shaved, while an old, clean-shaven barber stands behind him with a small bronze razor held away from him and dark hair lies on the floor. {TWO}. Medium view.",
  "The old man slowly moves the small cloth over the back of the shaved head; the sitting man keeps still, his head bowed as it is painted, his eyes closed. The head stays smooth and bald. Exactly two men." + FR)
S('C18c', "On the deck of {SHIP}: {PAULS}, stands at the rail with {PRISCILLA}, and {AQUILA}, and looks out over the open blue sea. {THREE}. Medium view.",
  "The three stand still and look out over the sea. Paul's head stays smooth and shaved. The sea is a still painting. Exactly three people. Lips stay closed." + SKY + FR)
P('C19a', "{EMPTY}. {EPH}. Seen from a ship far out in the bay in morning light. Very wide view.")
S('C19b', "In a synagogue room with walls of white limestone {PAULS}, on the left, talks with six attentive bearded Jewish men in tasselled mantles, who sit on a bench on the right. Exactly seven men. Medium-wide view.",
  "Paul speaks with one open hand; the six others listen, sitting still. Exactly seven men." + LIPS + FR)
S('C20a', "At the door of a synagogue two bearded men in tasselled mantles hold {PAULS}, kindly by the sleeve and ask him to stay; he lays his hand on his breast and gently shakes his head. {THREE}: three men. A white limestone wall behind. Medium view.",
  "The two men, one on each side, hold his sleeves and look at him with closed lips; Paul keeps his hand on his breast and slowly shakes his head once. Exactly three men." + FR)
S('C21a', "At the harbour of Ephesus {PAULS}, already on the plank of a ship on the right, turns back and speaks with lifted hand to {PRISCILLA}, and {AQUILA}, who stand on the quay on the left. {THREE}. Medium-wide view.",
  "Paul speaks with lifted hand; the two on the quay stand still and look at him. The ship and the water are a still painting. Exactly three people." + LIPS + SKY + FR)
P('C22a', "{EMPTY}. {SHIP}, small under a wide evening sky, sails toward a long, flat, sandy coast with a harbour town of cream-coloured houses. Very wide view from above.")
S('C22b', "In a plain, whitewashed upper room in Jerusalem {PAULS}, kisses an old, grey-bearded elder on the cheek in greeting; other bearded elders in brown and grey mantles stand round them. {NOSMILE}. Medium view.",
  "The two men in the middle stand quite still, cheek beside cheek, with closed eyes; the others look on. No one steps back." + FR)
S('C23a', "Seen from the side, {PAUL}, alone with a plain, straight staff, walks through a wide, dry, brown highland under great clouds, from left to right. {ONE}. Very wide view.",
  "He walks steadily on in side view, in the direction he already faces; the staff stays straight. Exactly one man." + AIR + SKY)
S('C23b', "In a small mud-brick house in Galatia {PAUL}, sits among eight country people in rough wool cloaks, men, women and a boy, and lays his hand on an old man's arm to strengthen him. Exactly nine people. One small lamp. Medium view.",
  "Paul speaks quietly, his hand resting on the old man's arm; the others sit still and listen. The small lamp flame stays small. The same ten people from beginning to end." + LIPS + FR)

# ===== D: 18:24-28 Apollos
S('D24a', "Down the plank of a ship at the harbour of Ephesus comes {APOLLOS}, a leather case for scrolls under his arm, and looks up at the city with bright eyes. {ONE}. Morning light. Medium view.",
  "He stands on the plank and looks up at the city. The ship and the water are a still painting. Exactly one man. Lips stay closed." + SKY + FR)
P('D24b', "Close view: a dark-brown leather scroll case stands open on a wooden table, with six closed scrolls of pale parchment tied with cords in it. {NOPEOPLE}. {NOWRITE}. Side light.", 'I')
S('D25a', "Close view of {APOLLOS}, speaking with fire and beauty, his eyes glowing with zeal, one hand lifted. {ONE}. Behind him only a white limestone wall. {NOHALO}.",
  "He speaks with fire, his hand still. His head stays as it is painted." + LIPS + EYES + FR)
R25 = "Painted as a memory in dim, amber light: at a river between bare hills a lean, long-haired, bearded man in a rough camel-hair garment stands in the water, seen from behind, and lays his hand on a young man's shoulder. {TWO}. Wide view."
P('D25b', R25, 'I')
S('D26a', "In a synagogue room with walls of white limestone {APOLLOS}, speaks boldly in the middle to a full room; in the foreground, seen half from behind, {PRISCILLA}, and {AQUILA}, sit and look at one another. Medium-wide view.",
  "Apollos speaks with one open hand; the two in the foreground exchange one look and sit still." + LIPS + FR)
S('D26b', "In {ROOFR}: {PRISCILLA}, on the left, explains something to {APOLLOS}, who sits in the middle and listens humbly, his chin on his hand; {AQUILA}, on the right, nods and lays bread on the table. {THREE}. Medium view.",
  "Priscilla speaks, one open hand held out; the two men listen with closed lips. Exactly three people." + FR)
S('D26c', "Close view of {APOLLOS}, by lamplight, as something becomes clear to him: his eyes wide, moved, a hand at his breast, his lips closed. {ONE}. A whitewashed wall behind. {NOHALO}.",
  "He sits still like a portrait and breathes deeply. No light appears." + EYES + FR, 'I')
P('D27a', "Close view of a man's hand, coming from a brick-red sleeve, that ties a flax cord round one small, rolled papyrus letter on a wooden table by lamplight. {HANDS}: exactly two hands. {NOWRITE}.")
S('D27b', "In {STREETC}: {TITUS}, and {CRISPUS}, read a small unrolled letter whose back is turned to us, and beside them {APOLLOS}, waits; Crispus holds out his hand to him in welcome. {THREE}: three men. {NOWRITE}. Medium view.",
  "Crispus holds out his open hand; the others look at the tall man kindly. Exactly three men. Lips stay closed." + FR)
S('D28a', "In the open market place of Corinth: {APOLLOS}, stands on a low step with a closed scroll in one hand and argues powerfully; before him four bearded men in tasselled mantles have fallen silent, and behind them {GREEKS}, listen in a dense crowd. Wide view.",
  "Apollos speaks powerfully, the closed scroll still in his hand; the people stand still and look at him." + LIPS + SKY + FR)
S('D28b', "Close view of {APOLLOS}, seen from slightly below, one open hand on a closed scroll, his face full of joy and certainty. {ONE}. Pale sky and the flat-topped rock mountain behind, out of focus. {NOHALO}.",
  "He speaks one clear sentence, his hand resting on the scroll." + LIPS + EYES + SKY + FR)

NOTES = [
 "Text: Acts 18:1-28, complete, one beat per verse, cut from the BSB by program (pipeline/author.py). Read verse by verse; no slips found.",
 "Speakers: N narrator; PL Paul; JS the Lord (18:9-10, the risen Jesus: the voice of Jesus, as in Acts 9); AC the accusers; GA Gallio.",
 "Still ids: A = 18:1-11, B = 18:12-17, C = 18:18-23, D = 18:24-28, then verse and letter; clips V-<still id>. Tags: T from the text, I inferred, D dramatized. Lean unit (budget): things and places have no clip.",
 "PAUL is the sheet of s09e03a, SILAS of s09e03b, TIMOTHY of s09e03c. New sheets: AQUILA and PRISCILLA (Romans 16, 1 Corinthians 16, 2 Timothy 4 name them again) and APOLLOS (1 Corinthians 1-4, 16). The text gives no looks (I). Crispus, Titus Justus, Gallio and Sosthenes are description blocks.",
 "18:2 the expulsion from Rome is a road with families, no violence. 18:6 is spoken as written; his face is sorrowful, and the next verses show the synagogue leader himself believing. 18:9 the Lord is formless light. 18:12-17 Gallio's seat is the open-air platform; who beat Sosthenes ('the crowd') is not decided, the crowd is seen from behind and no blow is shown.",
 "18:18 the BSB can be read of Paul or of Aquila; the sentence is about Paul and the film shows Paul. From C18c to C22b he has a shaved head (block PAULS, described in words: without his sheet, which would bring the hair back); in Galatia (18:23) it has grown again (I). 18:22 'went up and greeted the church': the BSB adds Jerusalem, shown as an upper room there.",
 "18:25 'the baptism of John' is a memory of a man at a river seen from behind. 18:26 Priscilla is named first and teaches together with Aquila, as the text says.",
]
finish(ID, "Corinth and Ephesus", "Acts 18", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 18, complete.", "The imagery is artistic interpretation."], a['style'])
