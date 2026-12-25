#!/usr/bin/env python3
"""Builds episodes/s09e04c/episode.json (Acts 24-26). Run from the repo root. Rebuild before generating: PAUL is read from s09e03a, borrowed takes from their units.
Paul's story of the Damascus road (26:9-20) is carried by pictures of s09e01e, s09e01b and s09e02a (list "reuse", fetched at assembly by pipeline/reuse.py)."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e04c'; a = L('s08e01a'); q = L('s09e01b'); g3 = L('s09e03a')
C = {'PAUL': next(c for c in g3['characters'].values() if c['ref'].endswith('REF-PAUL.jpg'))}
C['ANANIAS_H'] = {"name": "Ananias the high priest", "ref": "refs/REF-ANANIAS-HIGH-PRIEST.jpg", "voice": "bm_fable -1",
  "desc": "Ananias the high priest, a heavy, richly fed Jewish man of about sixty with olive-brown skin, a broad, florid face with thick lips, a wide, flat nose, small, hard dark eyes and a full, square white beard, in an ankle-length robe of fine white linen, a long mantle of deep blue wool with tassels and a wound white turban"}
C['FELIX'] = {"name": "Felix the governor", "ref": "refs/REF-FELIX.jpg", "voice": "bm_daniel",
  "desc": "Antonius Felix, the Roman governor, a thickset man of about fifty-five with light olive skin, a clean-shaven, fleshy, shrewd face with a double chin, a short, broad nose, full lips and heavy-lidded brown eyes, thinning, oiled dark-brown hair combed forward, wearing a long white wool tunic with two narrow purple stripes, a dark-red mantle over the left shoulder and a big gold ring"}
C['FESTUS'] = {"name": "Porcius Festus the governor", "ref": "refs/REF-FESTUS.jpg", "voice": "bm_lewis 1",
  "desc": "Porcius Festus, the Roman governor, a wiry, upright, businesslike man of about forty-five with fair, sun-reddened skin, a clean-shaven, bony, long face with a cleft chin, a thin, high-bridged nose and pale-blue eyes, short, sandy-grey hair, wearing a long white wool tunic with two narrow purple stripes and a large, plain white wool toga folded over his left shoulder"}
C['AGRIPPA'] = {"name": "King Agrippa", "ref": "refs/REF-AGRIPPA.jpg", "voice": "am_michael",
  "desc": "King Agrippa the younger, a slim, elegant Jewish king of about thirty-two with olive skin, a smooth, fine-featured, clever face with arched black brows, an aquiline nose and thoughtful dark eyes, wavy, well-oiled black hair and a very short, carefully trimmed black beard, wearing an ankle-length purple robe with a gold-woven border, a gold belt and a narrow, plain gold band round his head"}
C['BERNICE'] = {"name": "Bernice", "ref": "refs/REF-BERNICE.jpg", "voice": "bf_emma",
  "desc": "Bernice, the sister of King Agrippa, a stately Jewish woman of about thirty-one with olive skin, an oval, proud face with arched black brows, large dark eyes and a small, closed mouth, shining black hair pinned up under a thin, gold-edged veil of cream silk, wearing an ankle-length, long-sleeved, high-necked gown of deep emerald green and one heavy gold necklace"}
B = {k: q['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'FORMLESS', 'NOWRITE', 'SHEETBG', 'EMPTY', 'COURTB']}
B.update({
 "EMPTYH": "All hands are empty: no tools, no sticks, no weapons",
 "GRAVE": "Every face is serious; every mouth is closed; nobody smiles and nobody looks at the viewer",
 "CAES": "Caesarea by the sea, a harbour city of pale stone with low, tiled and flat roofs, long stone moles reaching out into the blue sea, in clear daylight; no domes, no minarets, no lighthouse",
 "HALLC": "the audience hall in Herod's Praetorium at Caesarea, with high, plain walls plastered in cream and dull red, a floor of large, pale stone slabs and one broad, square opening with daylight on the left; no statues, no eagles, no pictures, no writing",
 "HBG": "Behind there is only a high, plain wall of cream plaster in daylight, out of focus",
 "SEAT": "a plain, high-backed judgment seat of dark wood on a low stone platform",
 "AUD": "the great auditorium at Caesarea, a wide, high, daylit hall with plain cream walls and rows of low wooden benches on both sides and two gilded, high-backed chairs on a low platform; no statues, no eagles, no pictures, no writing",
 "ROOMC": "a simple guard room at Caesarea with bare walls of pale stone, a low bed with a grey blanket, a small wooden table and one small, square window opening with a view of the blue sea; no bars like a modern jail",
 "RCBG": "Behind there is only a bare wall of pale stone in soft daylight, out of focus",
 "ELDERSJ": "elders of Jerusalem, grave Jewish men between fifty and seventy with full grey beards in long brown, dark-green and grey tunics with tasselled mantles and wound head cloths",
 "TERT": "Tertullus the lawyer, a smooth, well-groomed man of about forty with a clean-shaven, narrow face and short, curled brown hair in a white tunic and a pale-grey mantle",
 "SOLDP": "one Roman soldier, a clean-shaven man in a knee-length rust-brown wool tunic, a plain shirt of dull iron mail and a wide leather belt, bareheaded",
 "CENTC": "a Roman centurion of about forty-five, a clean-shaven, weathered man with short grey hair in a knee-length off-white tunic, a plain shirt of dull iron mail and a brown cloak, bareheaded",
 "CHAINP": "a plain iron chain hangs from Paul's left wrist",
 "GRANDEES": "commanders in off-white tunics and brown cloaks and leading men of the city, clean-shaven or short-bearded, in white, blue and ochre mantles",
 "DAYL": "Clear forenoon light under a pale blue sky with a few thin clouds",
})
VO = {"TE": "bm_fable 1", "PL": "bm_george 1", "FX": "bm_daniel", "FS": "bm_lewis 1", "AG": "am_michael", "AL": "am_eric"}
def rng(ch, x, y, who): return {('ACT', ch, v): who for v in range(x, y + 1)}
SP = {**rng(24, 2, 8, 'TE'), **rng(24, 10, 21, 'PL'), **rng(24, 22, 25, 'FX'), **rng(25, 4, 5, 'FS'), ('ACT', 25, 8): 'PL', ('ACT', 25, 9): 'FS', **rng(25, 10, 11, 'PL'), ('ACT', 25, 12): 'FS', **rng(25, 14, 21, 'FS'),
      ('ACT', 25, 22): ['AG', 'FS'], **rng(25, 24, 27, 'FS'), ('ACT', 26, 1): 'AG', **rng(26, 2, 23, 'PL'), ('ACT', 26, 24): 'FS', **rng(26, 25, 27, 'PL'), ('ACT', 26, 28): 'AG', ('ACT', 26, 29): 'PL', ('ACT', 26, 31): 'AL', ('ACT', 26, 32): 'AG'}
beats([('ACT', 24, 1, 27), ('ACT', 25, 1, 27), ('ACT', 26, 1, 32)], SP, skip={('ACT', 24, 7)})      # 24:7 stands only in a footnote of the BSB
_reuse = []
def R(ch, v, unit, still, tag='T'):       # a picture (and its clip) of another unit; the take is read from that unit's selects, so rebuild after that unit is banked
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['id'].startswith(f'R{ch}_{v:02d}')); _reuse.append({"id": f"R{ch}_{v:02d}{'abcdef'[n]}", "v": v, "unit": unit, "still": still, "take": e['selects'].get(still, 1), "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='T'): S(i, prompt, '', tag)     # a picture without a clip (budget)
FR = FROZEN + " No one new enters from any side."

for i, k in (('REF-ANANIAS-HIGH-PRIEST', 'ANANIAS_H'), ('REF-FELIX', 'FELIX'), ('REF-FESTUS', 'FESTUS'), ('REF-AGRIPPA', 'AGRIPPA'), ('REF-BERNICE', 'BERNICE')):
    REF(i, "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. Empty hands, closed lips. {SHEETBG}." % k)

# ===== A: Acts 24 before Felix
S('A01a', "On the paved road into {CAES}: {ANANIAS_H}, walks in front, behind him four {ELDERSJ}, and {TERT}, with a closed scroll case under his arm. Exactly six men. {GRAVE}. {DAYL}. Medium-wide view.",
  "The six men stand still in their places and look ahead with closed lips; only their chests rise and fall. Exactly six men." + AIR + SKY)
S('A02a', "In {HALLC}: {FELIX}, sits on {SEAT}, on the right; {TERT}, stands before him and bows with one hand on his breast; on the left, some way off, stands {PAUL}, beside {SOLDP}. {CHAINP}. {FOUR}: four men. Medium-wide view.",
  "The lawyer bows a very little and speaks smoothly; the governor listens; Paul and the soldier stand still. Exactly four men." + LIPS + FR)
S('A03a', "Close view of {TERT}, flattering, one hand laid on his breast, his smile thin and his lips just parted. {ONE}. {HBG}.",
  "He speaks smoothly, his hand on his breast. His head stays as it is painted." + LIPS + FR)
S('A04a', "Close view of {FELIX}, listening to a flatterer with heavy, half-closed eyes, unmoved, his chin on his fist, his lips closed. {ONE}. {HBG}.",
  "He listens without moving; his eyes blink once, slowly. His lips stay closed." + EYES + FR)
S('A05a', "{TERT}, points with a stretched-out arm at {PAUL}, who stands on the right, his chained hands before him, and looks at him calmly. {CHAINP}. {TWO}. {HBG}. Medium view.",
  "The lawyer speaks accusingly, his arm still; Paul stands upright and silent with closed lips. Exactly two men." + LIPS + FR)
R(24, 6, 's09e04a', 'C28a')
S('A08a', "{FELIX}, seated on {SEAT}, turns his head from {TERT}, who stands on the right with one inviting open hand, to {PAUL}, who stands on the left, quiet and upright. {CHAINP}. {THREE}: three men. {HBG}. Medium view.",
  "The lawyer finishes speaking, his open hand still; the governor slowly turns his eyes to the prisoner. Exactly three men." + LIPS + FR)
S('A09a', "In {HALLC}: {ANANIAS_H}, and three {ELDERSJ}, stand close together, nod grimly and look to the right. {FOUR}: four men. Medium view.",
  "The four men look to the right; one nods a very little. Their lips stay closed. Exactly four men." + FR)
S('A10a', "{FELIX}, seated on {SEAT}, on the left, holds out one hand and gives a sign to {PAUL}, who steps forward on the right, his open right hand lifted a little. {CHAINP}. {TWO}. {HBG}. Medium view.",
  "The governor keeps his hand stretched out; Paul speaks, his open hand still, and does not take another step. Exactly two men." + LIPS + FR)
P('A11a', "{EMPTY}. A dusty pilgrim road climbs through bare hills toward a small, walled city of pale limestone on a ridge, whose roofs are all low and flat, with one plain, square-fronted white temple building in its middle. The hills behind are empty. No towers, no spires, no domes, no minarets. Early summer light, pale blue sky. Wide view.")
R(24, 11, 's09e04a', 'C15a')
S('A12a', "In {COURTB}: {PAUL}, stands alone and quiet in prayer with open hands beside a square white pillar; other worshippers walk past far behind him. No chain. {DAYL}. Medium-wide view.",
  "He stands quietly in prayer and breathes. The far people are a still painting." + SKY)
S('A13a', "In {HALLC}: {ANANIAS_H}, and three {ELDERSJ}, seen from the side in one row, stand silent with closed lips and hard faces and look to the left at a speaker outside the picture. {FOUR}: four men, all empty-handed. {GRAVE}. Medium view.",
  "The four men stand silent; one lowers his eyes to the floor. Their lips stay closed. Exactly four men." + FR)
S('A14a', "Close view of {PAUL}, speaking openly and frankly, one open hand before him. {ONE}. {HBG}.",
  "He speaks frankly, his open hand still. His head stays as it is painted." + LIPS + EYES + FR)
P('A14b', "Several closed old scrolls of parchment, tied with plain cords, lie on a plain wooden table in warm side light, one of them partly unrolled with its blank back turned to us. {NOPEOPLE}. {NOWRITE}. Close view.")
P('A15a', "{EMPTY}. First light over a quiet hillside of old rock tombs, their low, square doorways dark, a pale golden strip of dawn at the horizon. {FORMLESS}. No crosses. Wide view.", 'I')
S('A16a', "Close view of {PAUL}, silent for a moment, looking straight and openly at the judge outside the picture on the right, one hand laid flat on his own breast. {ONE}. {HBG}.",
  "He stands quite still like a portrait, his hand on his breast, and breathes slowly. His lips stay closed." + EYES + FR)
S('A17a', "In a plain room in Jerusalem {PAUL}, lays a heavy, closed leather bag into the hands of an old, white-bearded Jewish elder in a brown mantle, while a poor widow in a grey shawl looks on. No chain. {THREE}: three people. A bare whitewashed wall behind. Medium view.",
  "Paul lets go of the bag and the old man holds it with both hands and looks at him, moved. The bag stays closed. Exactly three people." + FR)
R(24, 18, 's09e04a', 'C26a')
P('A19a', "In {HALLC}: a wide, empty stretch of pale stone floor before {SEAT}, where the accusers ought to stand; daylight falls across the empty floor from the left. {NOPEOPLE}. Wide view.", 'I')
S('A20a', "{PAUL}, turns his head and holds out his open hand toward four {ELDERSJ}, on the left, who look away or at the floor. {CHAINP}. Exactly five men. {HBG}. Medium-wide view.",
  "Paul speaks calmly, his hand held toward them; the four men stand still and say nothing. Exactly five men." + LIPS + FR)
R(24, 21, 's09e04b', 'B06a')
S('A22a', "{FELIX}, has risen from {SEAT}, and closes the hearing with one raised, flat hand; his face is thoughtful and gives nothing away. {ONE}. {HBG}. Medium view.",
  "He speaks one short sentence, his raised hand still." + LIPS + FR)
R(24, 22, 's09e04a', 'C38a')
S('A23a', "In {ROOMC}: {PAUL}, sits on the low bed and takes the hands of two friends, a bearded man in a brown mantle and a woman with a cream head shawl, who have brought bread and a folded cloak; at the door stands {CENTC}. {FOUR}: four people. Medium-wide view.",
  "Paul holds his friends' hands and speaks quietly; the centurion stands still at the door. Exactly four people." + LIPS + FR)
S('A24a', "In a plain, richly carpeted private room: {FELIX}, reclines on a couch on the right beside his wife Drusilla, a very young, beautiful Jewish woman in a high-necked, long-sleeved rose-coloured gown and a thin veil; before them on the left stands {PAUL}, speaking. {CHAINP}. {THREE}: three people. Plain cream walls. Medium-wide view.",
  "Paul speaks earnestly; the two on the couch listen without moving, their lips closed. Exactly three people." + LIPS + FR)
S('A25b', "Close view of {PAUL}, speaking of the judgment to come, grave and full of urgency, his free hand open before him. {ONE}. Dark, plain wall behind.",
  "He speaks low and urgently, his open hand still. His head stays as it is painted." + LIPS + EYES + FR)
S('A25a', "Close view of {FELIX}, his eyes wide with sudden fear, his hand gripping the edge of his mantle. {ONE}. Dark, plain wall behind.",
  "He breathes hard and swallows; his hand tightens on the mantle. His lips stay closed." + EYES + FR)
S('A26a', "By evening light in a small room {FELIX}, sits on the right, rubs thumb and fingers together under the edge of the table and looks at {PAUL}, who sits opposite on the left and holds his empty hands open. {CHAINP}. {TWO}. A bare wall behind. Medium view.",
  "The governor waits with a thin smile and closed lips; Paul's empty hands stay open. Exactly two men." + FR)
S('A27a', "In {ROOMC}: {PAUL}, stands alone at the small window opening, seen from the side, and looks out at the grey winter sea. {CHAINP}. {ONE}. Medium view.",
  "He stands quietly and breathes, his eyes on the sea. The sea is a flat painted surface that does not move." + FR)

# ===== B: Acts 25 Festus and Agrippa
S('B01a', "{FESTUS}, rides a brown horse at a walk up a stony road into bare hills, seen from the side the whole way, followed by two riders in brown cloaks. {THREE}: three men on three horses. {DAYL}. Wide view.",
  "The three horses walk slowly on, seen from the side the whole time. Exactly three riders." + AIR + SKY)
S('B02a', "In a plain hall of pale limestone in Jerusalem: {ANANIAS_H}, and three {ELDERSJ}, stand on the left and speak urgently to {FESTUS}, who sits on a plain chair on the right and listens coolly. Exactly five men. Medium-wide view.",
  "One elder speaks urgently with an open hand; the governor sits still and listens. Exactly five men." + LIPS + FR)
S('B03a', "Night: six men wrapped in dark cloaks crouch behind boulders above a narrow road between bare hills and watch the empty road. Their faces are in shadow. Exactly six men. {NOWRITE}. Pale night sky, no moon. Wide view.",
  "The men crouch behind the boulders and keep quite still, watching the road. The road stays empty." + SKY + FR)
S('B04a', "Close view of {FESTUS}, answering briefly, matter-of-fact, one hand raised to end the talk. {ONE}. A plain limestone wall behind.",
  "He speaks briefly, his hand still. His head stays as it is painted." + LIPS + FR)
S('B05a', "In a plain hall of pale limestone in Jerusalem: {FESTUS}, has risen from a plain chair on the right and holds out his open hand toward the door, as an invitation; three {ELDERSJ}, on the left look at one another, displeased. {FOUR}: four men. {EMPTYH}. Medium view.",
  "The governor speaks briefly, his open hand held toward the door; the three men look at one another and keep silent. Exactly four men." + LIPS + FR)
S('B06a', "In {HALLC}: {FESTUS}, sits upright on {SEAT}, both hands on its arms, and gives an order with a small movement of his head to {CENTC}, who stands before him on the left. {TWO}. Medium view.",
  "The governor nods once; the centurion stands upright and listens. Exactly two men." + LIPS + FR)
S('B07a', "In {HALLC}: {FESTUS}, sits on {SEAT}, in the middle; before him stands {PAUL}, and in a half circle round Paul six {ELDERSJ}, all speaking at once and pointing at him. {CHAINP}. Exactly eight men. Wide view.",
  "The elders speak all at once with small movements of their hands; Paul stands quite still in their midst. No one touches him. No new man appears." + LIPS + FR)
S('B08a', "{PAUL}, stands upright before the judgment seat and answers with one hand laid on his breast. {CHAINP}. {ONE}. {HBG}. Medium-close view.",
  "He speaks firmly and quietly, his hand on his breast." + LIPS + EYES + FR)
S('B09a', "{FESTUS}, leans forward on {SEAT}, and asks {PAUL}, who stands below him on the left, a question, glancing sideways at the elders whose shoulders are seen at the right edge. {CHAINP}. Medium view.",
  "The governor asks his question; Paul listens with closed lips. Everyone keeps the place he is painted in." + LIPS + FR)
S('B10a', "In {HALLC}, seen from the side: {PAUL}, stands small and upright on the wide, empty floor and points with his open hand to the judgment seat on the right, on which {FESTUS}, sits. {CHAINP}. {TWO}. Wide view.",
  "Paul speaks, his open hand held toward the seat; the governor sits still. Exactly two men." + LIPS + FR)
S('B11a', "Close view of {PAUL}, his head high, his chained hand raised, at the moment of a great and final decision. {CHAINP}. {ONE}. {HBG}.",
  "He speaks one clear sentence, his hand raised and still. His head stays as it is painted." + LIPS + EYES + FR)
S('B12a', "{FESTUS}, on {SEAT}, bends to two advisers in plain white togas who stand beside him and speak low into his ear. {THREE}: three men. {HBG}. Medium view.",
  "One adviser whispers; the governor listens and nods once a very little. Exactly three men." + LIPS + FR)
P('B12b', "{EMPTY}. Beyond a stone harbour mole the wide blue sea lies open under a high, pale morning sky, and far out one very small trading ship with one square cream sail stands toward the west. No sun disc. Wide view.", 'I')
S('B13a', "At the harbour gate of Caesarea {FESTUS}, on the right, welcomes {AGRIPPA}, and {BERNICE}, who come toward him from the left, with two servants far behind them. {DAYL}. Medium-wide view.",
  "The king and the woman stand still; the governor bows his head a very little. The sea and the ships far behind are a still painting. Everyone stays where he stands." + SKY + FR)
S('B14a', "On a flat, shaded roof terrace above the sea: {FESTUS}, {AGRIPPA}, and {BERNICE}, sit on low couches round a small table with fruit; Festus explains something with spread hands. {THREE}: three people. {DAYL}. Medium view.",
  "The governor explains, his hands spread; the two others listen with closed lips. Exactly three people." + LIPS + SKY + FR)
S('B16a', "Close view of {FESTUS}, explaining, one finger laid in his other palm as if naming a rule. {ONE}. A pale sky and a plain white wall behind.",
  "He explains calmly; his hands stay where they are." + LIPS + SKY + FR)
S('B18a', "{AGRIPPA}, and {BERNICE}, sit side by side on a low couch in front of a plain white wall and listen to someone outside the picture on the left; the king leans forward a little. {TWO}. Lips closed. Medium-close view.",
  "The two listen without moving; the king's eyes narrow a very little in thought. Their lips stay closed. Exactly two people." + FR)
S('B19a', "Close view of {AGRIPPA}, who has stopped with a grape between his fingers and looks up, suddenly interested. {ONE}. A plain white wall behind.",
  "He looks up attentively and stays quite still; his lips are closed." + EYES + FR)
S('B20a', "{FESTUS}, shrugs with open, empty hands, at a loss, while {AGRIPPA}, opposite him, thinks with his hand at his chin. {TWO}. A plain white wall behind. Medium view.",
  "The governor speaks, his open hands still; the king listens, his hand at his chin. Exactly two men." + LIPS + FR)
S('B21a', "In {ROOMC}: {PAUL}, sits on the edge of the low bed in evening light, his folded hands on his knees, and waits. {CHAINP}. {ONE}. Medium view.",
  "He sits quite still and breathes slowly; his lips are closed. The sea outside is a flat painted surface that does not move." + FR, 'I')
S('B22a', "Close view of {AGRIPPA}, and {BERNICE}, side by side; the king says one sentence with quiet eagerness, the woman looks at him. {TWO}. A plain white wall behind.",
  "The king speaks; the woman listens with closed lips. Exactly two people." + LIPS + FR)
S('B23a', "In {AUD}: {AGRIPPA}, and {BERNICE}, walk side by side in great splendour down the middle toward the two gilded chairs, seen from the front, while on both sides {GRANDEES}, stand and bow. Wide view.",
  "The two stand side by side in the middle, stately and still, and look ahead; the people on both sides hold their bow." + FR)
S('B23b', "In {AUD}: through a plain square doorway at the back {SOLDP}, leads in {PAUL}, small, plain and upright in his dark-grey tunic between the rows of {GRANDEES}. {CHAINP}. Wide view.",
  "Paul and the soldier behind him stand still; the people on both sides turn only their eyes to him." + FR)
S('B24a', "In {AUD}: {FESTUS}, stands on the platform beside the seated {AGRIPPA}, and {BERNICE}, and points with his open hand to {PAUL}, who stands below on the left. {CHAINP}. {FOUR}: four people in front. Medium-wide view.",
  "The governor speaks, his open hand held toward Paul; the others are still. Exactly four people." + LIPS + FR)
R(25, 24, 's09e04a', 'C34a')
S('B25a', "Close view of {FESTUS}, speaking to a great assembly outside the picture, dry and a little embarrassed, one open palm turned upward. {ONE}. {HBG}.",
  "He speaks drily, his open palm still. His head stays as it is painted." + LIPS + FR)
P('B26a', "Close view on a plain wooden table: one blank, unrolled sheet of papyrus, quite empty, a reed pen laid beside it and a small, dark inkwell. {NOPEOPLE}. {NOWRITE}: the sheet is completely bare. Soft daylight.")
S('B27a', "In {AUD}: {FESTUS}, stands beside the gilded chair of {AGRIPPA}, bends to him a little and speaks, one open hand held out; the king listens and strokes his short beard. {TWO} in front. {HBG}. Medium view.",
  "The governor speaks; the king nods once, slowly. Their faces stay a full arm's length apart. Exactly two men." + LIPS + FR)

# ===== C: Acts 26 Paul before Agrippa
S('C01a', "In {AUD}: {AGRIPPA}, seated, gives leave with a small movement of his open hand; {PAUL}, before him on the left, stretches out his right arm to speak, the chain hanging from his other wrist. {TWO}. Medium view.",
  "Paul's arm stays stretched out and he begins to speak; the king sits still and listens, his lips closed. The short chain hangs still. Exactly two men." + LIPS + FR)
S('C02a', "Close view of {PAUL}, speaking with warmth and respect, his eyes on the king outside the picture on the right. {ONE}. {HBG}.",
  "He speaks warmly and keeps his eyes on the same place." + LIPS + EYES + FR)
S('C03a', "Close view of {AGRIPPA}, listening attentively, his chin on his hand, his clever eyes on the speaker outside the picture on the left, his lips closed. {ONE}. {HBG}.",
  "He listens without moving; only his eyes narrow a very little. His lips stay closed." + EYES + FR)
S('C04a', "Remembered in soft golden light: a Jewish boy of about ten with straight black hair sits on the floor at the feet of an old, white-bearded teacher in a plain room in Jerusalem, a closed scroll on the old man's knees. {TWO}. {NOWRITE}. A bare whitewashed wall behind. Medium view.",
  "The old man speaks quietly and the boy listens with his eyes on him. Exactly two people." + LIPS + FR, 'I')
R(26, 5, 's09e04b', 'A03b')
R(26, 6, 's09e01b', 'B25a')
S('C07a', "At dawn men and women of Israel, twelve families of them on a hillside, stand in prayer with open hands and look toward the brightening east. {NOWRITE}. A pale rose and gold sky without a sun. Wide view.",
  "The people stand in prayer; each keeps the posture he is painted in." + SKY + FR, 'I')
S('C08a', "{PAUL}, turns with open hands to the rows of listeners, {GRANDEES}, on the right, and asks them a question; some of them look at each other. {CHAINP}. Medium-wide view in {AUD}.",
  "Paul asks his question, his hands open and still; two listeners exchange a glance. No one gets up." + LIPS + FR)
R(26, 9, 's09e02a', 'A01a'); R(26, 10, 's09e02a', 'A03a'); R(26, 10, 's09e01e', 'N58b'); R(26, 11, 's09e02a', 'A03b')
S('C11a', "Close view of {PAUL}, his eyes lowered, his face full of old grief as he confesses what he once did. {ONE}. {HBG}.",
  "He speaks low, his eyes lowered. His head stays as it is painted. No tear runs." + LIPS + FR)
R(26, 12, 's09e02a', 'D02b'); R(26, 13, 's09e02a', 'D03a'); R(26, 13, 's09e02a', 'D03b'); R(26, 14, 's09e02a', 'D04a'); R(26, 15, 's09e02a', 'D05a')
P('C14a', "Close view: a farmer's long, plain wooden goad with a blunt tip leans against a wooden ox yoke beside a stone wall in evening light. {NOPEOPLE}. No animal.", 'I')
R(26, 16, 's09e02a', 'D05b'); R(26, 16, 's09e02a', 'D06a')
S('C16a', "Close view of {PAUL}, telling it as if he saw it again, his lifted face full of wonder, in plain, soft daylight. {ONE}. {HBG}.",
  "He speaks quietly and in wonder. His head stays as it is painted. The light does not change." + LIPS + EYES + FR)
R(26, 17, 's09e03a', 'C44a'); R(26, 17, 's09e03a', 'E12a')
S('C18a', "Out of a dark, square doorway in a rock wall people of many lands step one after another into clear morning light, a dark-skinned man, a fair woman, an old man led by a child, shading their eyes. {NOWRITE}. Wide view.",
  "The people stand on the threshold in the light; each keeps the place he is painted in and breathes. The doorway stays dark." + SKY + FR, 'I')
R(26, 18, 's09e02a', 'E18b'); R(26, 19, 's09e02a', 'F20b'); R(26, 20, 's09e02a', 'F20a'); R(26, 20, 's09e02a', 'F28a'); R(26, 20, 's09e03a', 'B14a')
S('C20a', "In a plain street of a Greek-speaking city {PAUL}, without chains, speaks with an open hand to a small, mixed group: two Jewish men in tasselled mantles, a Greek couple in white and blue, a slave boy. {DAYL}. Medium view.",
  "Paul speaks, his open hand still; the others listen with closed lips. Everyone stays where he stands." + LIPS + SKY + FR)
R(26, 20, 's09e03a', 'C43a')
R(26, 21, 's09e04a', 'C30a')
S('C22a', "In {AUD}: {PAUL}, stands small in the middle of the wide floor, seen from the side, one hand lifted, before great and small: {AGRIPPA}, and {BERNICE}, on their gilded chairs on the right, soldiers and servants at the wall. {CHAINP}. Wide view.",
  "Paul speaks, his lifted hand still; the listeners do not move." + FR)
R(26, 22, 's09e01b', 'B22a'); R(26, 22, 's09e01b', 'B24a'); R(26, 23, 's09e01b', 'B15a')
P('C23a', "{EMPTY}. Broad, soft morning light spreads over hill after hill down to a far, shining sea. {FORMLESS}. No sun disc, no buildings. Very wide view.", 'I')
S('C24a', "{FESTUS}, has started up from his chair, his hand thrown out, and calls loudly at {PAUL}, who stands on the left and turns to him calmly. {CHAINP}. {TWO}. {HBG}. Medium view.",
  "The governor calls out, his hand still in the air; Paul stands quite calm with closed lips. Exactly two men." + FR)
S('C25a', "Close view of {PAUL}, answering calmly and politely, one open palm before him. {ONE}. {HBG}.",
  "He answers calmly, his palm still." + LIPS + EYES + FR)
S('C26a', "In {AUD}: {PAUL}, stands before the platform on the left and holds his open hand toward {AGRIPPA}, who sits on his gilded chair on the right and suddenly looks down; {FESTUS}, stands behind the king with folded arms. {CHAINP}. {THREE}: three men. Medium-wide view.",
  "Paul speaks, his open hand held toward the king; the king looks down and does not move; the governor stands still. Exactly three men." + LIPS + FR)
S('C27a', "{PAUL}, on the left, has stepped one pace nearer and looks {AGRIPPA}, who sits on the right, straight in the face; the king's hand has closed on the arm of his chair. {CHAINP}. {TWO}. Medium-close view. {HBG}.",
  "Paul asks a quiet question; the king does not move and holds his look, his lips closed. Exactly two men." + LIPS + EYES + FR)
S('C28a', "Close view of {AGRIPPA}, half ironic, half struck, one eyebrow raised, answering. {ONE}. {HBG}.",
  "He speaks one sentence; one eyebrow stays raised. He does not smile." + LIPS + EYES + FR)
S('C29a', "{PAUL}, lifts both hands with the iron chain hanging between his wrists and looks at all the people with great warmth. {ONE}. {HBG}. Medium-close view.",
  "He speaks warmly and holds up his chained hands, quite still; the chain hangs without swinging." + LIPS + EYES + FR)
S('C30a', "In {AUD}: {AGRIPPA}, {BERNICE}, and {FESTUS}, have risen and walk away to the right, talking quietly with one another, while far behind them {PAUL}, stands alone beside {SOLDP}. {CHAINP}. Exactly five people. Medium-wide view.",
  "The three on the right stand close together and talk low; nobody takes a step; Paul and the soldier are a still painting. Exactly five people." + LIPS + FR)
S('C31a', "In a plain corridor three of {GRANDEES}, stand with their heads close together and talk quietly, one shaking his head. {THREE}: three men. A plain cream wall behind. Medium view.",
  "One man speaks low; another shakes his head once, slowly; each keeps his place. Exactly three men." + LIPS + FR)
S('C32a', "In a plain corridor {AGRIPPA}, says a last word to {FESTUS}, over his shoulder and looks back, thoughtful. {TWO}. A plain cream wall behind. Medium-close view.",
  "The king speaks quietly; the governor listens and nods once a very little. Exactly two men." + LIPS + FR)

NOTES = [
 "Text: Acts 24:1-27, 25:1-27 and 26:1-32, every verse of the BSB main text complete, one beat per verse, cut from the BSB by program (pipeline/author.py). Acts 24:7 stands only in a footnote of the BSB and is not spoken. Read verse by verse; no slips found.",
 "Speakers: N narrator, TE Tertullus, PL Paul, FX Felix, FS Festus, AG Agrippa, AL those going out together (26:31). The words of the Lord inside Paul's speech (26:14-18) stay in Paul's voice.",
 "Still ids: A = chapter 24, B = 25, C = 26, then verse and letter; clips V-<still id>. The list 'reuse' borrows pictures of s09e01b, s09e01e, s09e02a and s09e03a for 26:6-23; ids R26_<verse><letter>. Tags: T from the text, I inferred, D dramatized. Lean unit (budget).",
 "New sheets: FELIX, FESTUS, AGRIPPA, BERNICE, and ANANIAS_H (the high priest of Acts 23-24; s09e04b uses this sheet). Faces are I. Bernice is painted as Agrippa's sister; the text does not say how they are related, and nothing is suggested. Drusilla is a description only.",
 "24:5-6 the accusations are spoken, not pictured as true. 24:26 the hoped-for bribe is a gesture and no money is shown. 25:3 the ambush is men lying in wait, no weapon. The accusers are single leaders; Paul himself is a Jew who speaks of 'our people' (26:7, 26:23). 26:14 the goad is an object. 26:18 darkness and light are painted as spoken, Satan is not shown. 26:23 the resurrection is the empty tomb of s09e01b.",
 "26:14 has 'We all fell to the ground' while 9:7 says the companions stood; both are spoken where they stand, and the borrowed picture of the road shows men staggering. 26:28 may be read as irony or as earnest; the king's face leaves it open.",
]
STYLE = a['style'].replace('olive and deep blue', 'olive and cream'); assert 'deep blue' not in STYLE      # 'deep blue' in the palette paints blue panels and sleeves into plain rooms
finish(ID, "Ephesus to Rome", "Acts 24-26", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 24, 25 and 26, complete.", "The imagery is artistic interpretation."], STYLE)
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(_reuse), 'reused pictures,', sum(1 for r in _reuse if r['clip']), 'with a clip')
