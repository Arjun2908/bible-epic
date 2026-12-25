#!/usr/bin/env python3
"""Builds episodes/s09e02c/episode.json (Acts 11). Run from the repo root. REBUILD before generating: SAUL_T is read from s09e01e (word for word) as soon as that file exists."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's09e02c'; a = L('s08e01a'); b = L('s08e02b'); m = L('s08e05b'); s1 = L('s09e01a'); s2 = L('s09e01b')
C = {'PETER': b['characters']['PETER'], 'JOHN_Z': b['characters']['JOHN_Z'], 'JAMES_B': s1['characters']['JAMES_B'], 'BARNABAS': s2['characters']['BARNABAS']}
try: C['SAUL_T'] = L('s09e01e')['characters']['SAUL_T']
except (OSError, KeyError):
    C['SAUL_T'] = {"name": "Saul of Tarsus", "ref": "refs/REF-SAUL-TARSUS.jpg", "voice": "", "desc": "Saul of Tarsus"}; print('WARNING: s09e01e has no SAUL_T yet: rebuild before generating')
C['AGABUS'] = {"name": "Agabus", "ref": "refs/REF-AGABUS.jpg", "voice": "bm_daniel",
  "desc": "Agabus the prophet, a Judean Jewish man of about fifty-five, small, wiry and weather-beaten, with olive-brown skin, a thin, sharp, deeply lined face with a hooked nose and large, burning dark eyes under heavy grey brows, a bald crown with a fringe of long, thin grey hair and a thin, forked grey beard, in an ankle-length tunic of coarse, dark-brown wool with a wide plain leather belt, a short, faded slate-grey mantle and worn leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'IMAGINED', 'NOWRITE']}
B.update({k: m['blocks'][k] for k in ['EMPTY', 'FOUR', 'GRAVE']}); B.update({k: s2['blocks'][k] for k in ['ROOM', 'RBG', 'BELIEVERS']}); B['STREET'] = s1['blocks']['STREET']
B.update({
 "CIRC": "believers of Jerusalem who hold strictly to the law of Moses: bearded Jewish men between forty and seventy with olive-brown skin, in ankle-length tunics of brown, charcoal and dark green wool with long tasselled mantles and wound head cloths, all with empty hands",
 "SIX": L('s09e02b')['blocks']['SIXJ'],
 "ANTIOCH": "Antioch in Syria in the first century, a great city of pale stone houses with flat and red-tiled roofs spread along a broad, quiet green river at the foot of a long, steep, bare mountain, with one long, straight main street lined with plain round columns; no domes, no minarets, no church, no crosses",
 "ASTREET": "a broad, paved street in Antioch lined with plain, round, pale stone columns under a flat roof, in clear daylight; no statues, no writing, no signs",
 "ABG": "Behind there are only plain, round, pale stone columns in daylight, out of focus: no statues, no writing",
 "GREEKS": "Greek townspeople, men with short curly hair, most of them clean-shaven, and women with pinned-up hair, with skin from fair olive to brown, in knee-length and ankle-length tunics and draped wool mantles of cream, dull red, ochre and dull blue",
 "AHOUSE": "the open, plain inner court of a large house in Antioch with smooth, pale ochre walls and a floor of flat stones, in soft daylight; no statues, no pictures, no writing, no fountain",
 "CHURCHA": "a mixed gathering, sitting close together: bearded Jewish men in tasselled mantles, clean-shaven Greek men in draped mantles, dark-skinned North Africans, women, old people and children, in simple wool clothes of many colours",
 "CYPR": "two bearded Jewish men, one from Cyprus, sun-browned, in a sea-blue tunic, and one from Cyrene in North Africa, dark-brown-skinned, in a cream-and-red striped mantle",
 "PLISTEN": "All of them look only at the speaker, and their hands are empty",
})
VO = {"PE": "am_onyx 1", "CI": "bm_fable -1", "BE": "am_michael 1"}
beats([('ACT', 11, 1, 30)], {('ACT', 11, 3): 'CI', **{('ACT', 11, v): 'PE' for v in range(5, 18)}, ('ACT', 11, 18): 'BE'})
KEEP = " Lips stay closed. The number of people stays the same. No one new enters from any side."

REF('REF-AGABUS', "Character reference sheet of {AGABUS}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice. His hands are empty. {SHEETBG}.")

# ===== 11:1-18 Peter answers in Jerusalem (his vision and the house of Cornelius are borrowed from s09e02b)
S('A01a', "In a Judean village lane between low limestone houses, in clear forenoon light, a dusty traveller in a grey tunic, a staff in his hand, tells news to five {BELIEVERS}, who stand round him amazed. Exactly six people. {PLISTEN}. Medium-wide view.",
  "The traveller speaks a few words; the five others listen without moving. Exactly six people." + LIPS + AIR)
S('A02a', "In {STREET}, seen from behind: {PETER}, a travel bag over his shoulder, walks up to a large, plain house, and {SIX}, follow behind him. All backs to us. Exactly seven men. Wide view.",
  "The seven men walk slowly on toward the house, seen from behind the whole time. Exactly seven men." + AIR + SKY)
S('A03a', "In {ROOM}: {PETER}, stands on the right; before him on the left stand four {CIRC}, with stern, reproachful faces; the one in front, a grey-bearded man in charcoal, holds out one open hand toward him and speaks. Exactly five men. Medium view.",
  "The grey-bearded man speaks a few stern words, his hand staying where it is; Peter listens with closed lips, both his arms hanging at his sides. Exactly five men. They do not touch." + LIPS)
S('A04a', "In {ROOM}: {PETER}, sits on a low wooden stool in the middle and begins to explain calmly with both hands open on his knees; in a half circle round him sit {CIRC}, and among them {JAMES_B}, and {JOHN_Z}. {PLISTEN}. Medium-wide view.",
  "Peter speaks quietly; all the others sit still and listen with closed lips." + LIPS + " The number of people stays the same.")
S('A05a', "Close view of the face of {PETER}, telling something he can still see before him, his eyes wide and fixed on a point in the air. {ONE}. {RBG}. {NOHALO}.",
  "He speaks a few quiet words, his eyes fixed on the same point." + LIPS + EYES)
S('A06a', "Three {CIRC}, side by side on a mat, listen with raised brows and drawn-back heads, uneasy at what they hear. {THREE}: three men. {RBG}. Medium view.",
  "The three men listen; one draws his brows together. Their heads stay where they are. Exactly three men. Lips stay closed.")
S('A08a', "{PETER}, seated, shakes his head and lays one hand flat before his closed mouth, as he tells how he refused. {ONE}. {RBG}. Medium-close view.",
  "He keeps his hand before his closed mouth and shakes his head once, slowly. Exactly one man.")
S('A10a', "{PETER}, alone, seen from the front, holds up his right hand with exactly three fingers raised, the thumb laid over the little finger, and looks at us gravely. His left hand rests on his knee. {ONE}. {RBG}. Medium view.", "")
S('A12a', "In {ROOM}: {PETER}, stands on the left and points with his open hand to {SIX}, who stand in one row on the right, side by side, none hidden behind another, and look at him in agreement. Exactly seven men. Medium-wide view.",
  "Peter speaks a few words, his open hand staying where it is; the six men stand still in their row. Exactly seven men." + LIPS)
S('A14a', "Close view of an old, white-bearded believer in a dark-green tunic and a wound head cloth, his stern face beginning to soften, his eyes moist and wide. {ONE}. {RBG}. {NOHALO}.",
  "He listens and breathes in slowly; his lips stay closed and his face stays as it is painted." + EYES)
S('A17a', "In {ROOM}: {PETER}, has risen from the stool and stands with both empty hands held open before him, asking his last question of {CIRC}, who sit before him on the floor, seen from behind. {PLISTEN}. Medium-wide view.",
  "Peter speaks a few earnest words, his open hands staying where they are; the men on the floor sit still, seen from behind the whole time." + LIPS)
S('A18a', "In {ROOM}: {CIRC}, about eight of them, sit in complete silence, some looking at the floor, some at one another, their reproach gone. {GRAVE}. Medium-wide view.",
  "The men sit in silence and only breathe; each keeps the posture he is painted in." + KEEP)
S('A18b', "In {ROOM}: {CIRC}, and {PETER}, in their midst, have risen and stand with faces lifted and open hands held at their breasts, praising God together with quiet joy; the grey-bearded man in charcoal has laid his arm round Peter's shoulders. Medium-wide view.",
  "They stand together with open hands and speak softly; no one raises his arms. The number of people stays the same." + LIPS)

# ===== 11:19-26 Antioch
S('B19a', "Seen from behind: Jewish families with bundles on their backs, a donkey and small children walk away along a coast road between dry hills and a calm blue sea, in clear daylight. All backs to us. No soldiers. Wide view.",
  "They walk slowly on along the road, seen from behind the whole time, all staying in their places. The sea is a flat painted surface and does not move." + AIR + SKY)
S('B19b', "{NOPEOPLE} near us. On a calm, deep-blue sea a small, plain wooden merchant ship with one broad, undyed square sail heads for a long, mountainous island in the distance, in clear daylight. {NOWRITE}. Very wide view.", "", 'I')
S('B20a', "{ANTIOCH}, seen from a hill in clear morning light. {NOWRITE}. Very wide view.", "")
S('B20b', "In {ASTREET}: {CYPR}, stand on the left and speak to six {GREEKS}, who have stopped to listen on the right. Exactly eight people. {PLISTEN}. Medium-wide view.",
  "The man in sea-blue speaks a few friendly words with one open hand; the others listen with closed lips and stay where they are. Exactly eight people." + LIPS)
S('B21a', "In {AHOUSE}: {CHURCHA}, about thirty of them, listen with awakened, glad faces; {CYPR}, stand before them. {PLISTEN}. Wide view.",
  "The people sit still and listen; here and there a head nods." + KEEP)
S('B21b', "Close view: a clean-shaven Greek man of about forty in a dull-red mantle, his eyes closed in prayer, both hands crossed on his breast, tears of relief on his cheeks. {ONE}. {ABG}. {NOHALO}.",
  "He breathes slowly with closed eyes; his hands stay on his breast. The face stays exactly as wet as it is painted.", 'I')
S('B22a', "In {ROOM}: {JAMES_B}, and {PETER}, on the left, lay a hand on the shoulders of {BARNABAS}, on the right, who stands ready for a journey with a plain straight staff and a travel bag. {THREE}: three men. Medium view.",
  "James speaks a few quiet words; the two others look at him with closed lips. The hands stay where they are. Exactly three men." + LIPS)
S('B23a', "At the open entrance of {AHOUSE}: {BARNABAS}, seen half from behind on the left, has stopped with his staff and looks at {CHURCHA}, about twenty of them, who share bread together in the court. Medium-wide view.",
  "Barnabas stands still and looks at them; his shoulders rise with a deep breath. The people stay in their places." + KEEP)
S('B23b', "Close view of the face of {BARNABAS}, full of quiet joy, his eyes bright, the laugh lines deep, lips closed. {ONE}. {ABG}. {NOHALO}.",
  "He looks slowly from left to right and breathes deeply; his lips stay closed." + EYES)
S('B23c', "In {AHOUSE}: {BARNABAS}, stands in the middle and encourages {CHURCHA}, who sit round him, one hand laid on his own heart. {PLISTEN}. Medium-wide view.",
  "Barnabas speaks warmly, his hand staying on his heart; all the others listen with closed lips and do not move. The number of people stays the same." + LIPS)
S('B24a', "In {ASTREET}: {BARNABAS}, has sat down on the pavement beside an old, poor, blind Greek man in a patched grey tunic and holds his hand in both of his own. {TWO}. Medium view.",
  "The two sit quietly side by side; Barnabas says a few words, the old man listens and stares straight ahead with unseeing eyes. Exactly two men." + LIPS, 'D')
S('B25a', "{BARNABAS}, walks alone with staff and bag on a stony road through a high mountain pass with pine trees and snow on the far peaks, in clear, cold morning light, seen from the side. {ONE}. Wide view.",
  "He walks steadily on in the direction he already faces, seen from the side the whole time, staying the same size. Exactly one man." + AIR + SKY, 'I')
S('B25b', "In a busy lane of workshops in Tarsus, between plain pale stone houses in daylight, {BARNABAS}, on the left, asks an old weaver with a grey beard on the right, who points along the lane. {TWO}. {NOWRITE}. Medium view.",
  "Barnabas listens with closed lips; the old man says a few words, his arm staying stretched out. Exactly two men." + LIPS, 'I')
S('B26a', "In a small, plain workshop with bare walls {SAUL_T}, sits on a low stool with a piece of dark goat-hair tent cloth over his knees and looks up in astonishment at {BARNABAS}, who stands before him on the left and holds out both hands to him. {TWO}. Soft daylight. Medium view.",
  "The seated man looks up and does not move; Barnabas stands with outstretched hands and nods once. Exactly two men. They do not touch.", 'I')
S('B26b', "Seen from behind: {BARNABAS}, on the left and {SAUL_T}, on the right, walk side by side with staffs down a road toward {ANTIOCH}, far below in evening light. {TWO}. All backs to us. Wide view.",
  "The two walk slowly on, side by side, seen from behind the whole time. Exactly two men." + AIR + SKY)
S('B26c', "In {AHOUSE}: {SAUL_T}, stands and teaches with one raised hand; {BARNABAS}, sits beside him on the right; before them sit {CHURCHA}, about thirty of them. {PLISTEN}. Wide view.",
  "The standing man speaks, his hand staying where it is; all the others listen with closed lips and do not move. The number of people stays the same." + LIPS)
S('B26d', "In {ASTREET}: two {GREEKS}, a man and a woman, stand in the foreground on the left and look across the street; he says a word to her behind his hand. On the other side, small, a group of Jews and Greeks walk out of a house together, arm in arm. {NOWRITE}. Medium-wide view.",
  "The man in the foreground says one word behind his hand; the woman looks at the group. The people across the street stay small and stay where they are." + LIPS)

# ===== 11:27-30 the famine
S('C27a', "Seen from behind: {AGABUS}, with a plain straight staff, walks at the head, and three bearded men in grey, brown and ochre tunics walk beside and behind him, down a road between olive trees toward {ANTIOCH}, which lies ahead of them in the distance. All backs to us, all walking away from us toward the city. {FOUR}: four men. Clear daylight. Medium-wide view.",
  "The four men walk slowly on toward the city, seen from behind the whole time. Exactly four men." + AIR + SKY)
S('C28a', "In {AHOUSE}: {AGABUS}, stands upright among {CHURCHA}, who sit round him, and speaks with one open hand held out and burning eyes. {PLISTEN}. Medium view.",
  "The standing man speaks solemnly, his hand staying where it is; all the others listen with closed lips and do not move. The number of people stays the same." + LIPS + EYES)
S('C28b', "{EMPTY}. {IMAGINED}, but in dull grey-brown tones. Wide, terraced fields to the horizon with thin, dead, yellow stalks and deep cracks in the dry earth under a hard, white sky. Very wide view.", "")
S('C28c', "{NOPEOPLE}. Close view, from above: an open, round storage bin of clay is empty to the ground; at its bottom lie only a few grains of wheat. {NOWRITE}.", "", 'I')
S('C28d', "Seen from behind: a man in a plain white toga with a broad purple border stands alone on a high marble terrace and looks out over the roofs of a vast ancient city on hills at dusk. {ONE}. We never see his face. {NOWRITE}. Wide view.", "", 'I')
S('C29a', "In {AHOUSE}: {CHURCHA}, come one behind the other to a plain wooden chest on the ground; an old woman lays one small bronze coin in it, behind her a well-dressed Greek man holds a full leather purse. {BARNABAS}, stands beside the chest. Medium view.",
  "The old woman holds her hand over the chest and lets it rest there; the others wait behind her without moving." + KEEP)
S('C29b', "Close view: five hands of different people, old and young, with olive, brown and dark-brown skin, coming from wool sleeves of different colours, lay a ring, a small coin, a silver bracelet, a loaf and a folded cloth on one brown wool mantle spread on the ground. {HANDS}. {NOWRITE}.", "", 'I')
S('C30a', "Seen from the side: {BARNABAS}, and {SAUL_T}, walk along a stony road through dry hills in clear daylight, each with a staff, and lead one donkey that carries two plain leather bags. {TWO}. Wide view.",
  "The two men and the donkey walk slowly on in the direction they already face, seen from the side, staying the same size. Exactly two men, one donkey." + AIR + SKY)
S('C30b', "In {ROOM}: {BARNABAS}, and {SAUL_T}, on the left, set down two plain leather bags before three old, white-bearded Jewish elders in brown and grey mantles on the right, who hold out their hands to them, deeply moved. Exactly five men. Medium view.",
  "The man in dark grey holds the bag, which stands on the floor, and lifts his head to the elders; the man in green nods; the three elders hold out their hands and stay where they stand. Exactly five men. Lips stay closed.")

NOTES = {
 "T": "Everything the verses name: the news in Judea, the reproach in Jerusalem, Peter's account, the six brothers, the silence and the praise, the scattered believers, Antioch, the men from Cyprus and Cyrene, the Greeks, Barnabas sent, his joy, Tarsus and Saul, the year of teaching, the name Christians, the prophets, Agabus standing up, the famine, the relief sent with Barnabas and Saul.",
 "I": "All faces and dress. James, the brother of Jesus, and John are among the hearers (Acts 12:17; Galatians 2:9). The house and court in Antioch, the mountain road to Tarsus, the ship to Cyprus. Saul at tent cloth in Tarsus (from Acts 18:3).",
 "D": "Barnabas beside a blind man (B24a), for 'a good man'.",
 "choices": "Acts 11 is spoken complete. Verses 5-17 retell Acts 10: the sheet from heaven, the three men, the angel in the house and the falling of the Spirit are borrowed from s09e02b, so that the vision has one look in both chapters. Whether 'Greeks' in 11:20 means Greek speakers or Gentiles is not decided beyond the BSB text. Who gave the name Christians is not said: townspeople are shown talking. 'Across the whole world' is spoken as written; the picture shows one dry land. Claudius is seen only from behind.",
}
finish(ID, "First Called Christians", "Acts 11", C, B, VO, [k + ': ' + v for k, v in NOTES.items()],
       ["Every spoken word is Scripture: Acts 11, complete.", "The imagery is artistic interpretation."], a['style'])
# Pictures borrowed from other units (the generator ignores this key).
ART = {'(Acts 10:11)': 'A11a', '(10:12)': 'A12a', '(10:13-14)': 'A13a', '(10:16)': 'A16a', '(10:17-21)': 'A18a', '(10:23-25)': 'A27a', '(10:3, 30)': 'A30b', '(10:44)': 'A44a', '(2:3)': 'B03c', '(1:5)': 'A04a', 'John baptizes in the Jordan': 'A11a', 'Stephen before his accusers': 'N51a'}
P = f'episodes/{ID}/episode.json'; ep = json.load(open(P))
ep['borrowed'] = [{"unit": u, "art": next(a for k, a in ART.items() if k in w), "shows": w, "beat": f"bact11_{v:02d}"} for u, w, v in [
 ("s09e02b", "the great sheet let down by its four corners (Acts 10:11)", 5), ("s09e02b", "the animals in the sheet (10:12)", 6), ("s09e02b", "Peter on the roof hears the voice (10:13-14)", 7),
 ("s09e02b", "the sheet taken back up (10:16)", 10), ("s09e02b", "the three men at the gate (10:17-21)", 11), ("s09e02b", "Peter and the brothers enter the house (10:23-25)", 12), ("s09e02b", "the angel before Cornelius (10:3, 30)", 13),
 ("s09e02b", "the Spirit falls on the household (10:44)", 15), ("s09e01a", "the upper room at Pentecost (2:3)", 15), ("s08e08c", "the risen Jesus speaks of the baptism with the Spirit (1:5)", 16), ("s08e02a", "John baptizes in the Jordan", 16), ("s09e01e", "Stephen before his accusers", 19)]]
json.dump(ep, open(P, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
