#!/usr/bin/env python3
"""Builds episodes/s07e01b/episode.json (Ezekiel 17-26 selected; a paintings unit: no clips). Ezekiel is read from s07e01a: rebuild when that file is there. Run from the repo root."""
import sys, json, os; sys.path.insert(0, 'pipeline')
from author import *
import author
ID = 's07e01b'; q = L('s06e05b'); t = L('s04e02c')
C = {'WIFE': {"name": "the wife of Ezekiel", "ref": "refs/REF-EZEKIELS-WIFE.jpg", "voice": "", "desc": "the wife of Ezekiel, a grown Judean woman of about thirty-three with warm olive-brown skin, a round, gentle face with full cheeks, a small, slightly hooked nose, warm, laughing dark-brown eyes under thick straight brows and dark-brown hair pinned up under a plain apricot-coloured linen head scarf, wearing an ankle-length long-sleeved dress of faded blue-grey wool with a brown woven belt"}}
try: a = L('s07e01a'); C['EZEKIEL'] = next(v for k, v in a['characters'].items() if 'Ezekiel' in v['name']); EZV = a['voices'].get('EZ') or C['EZEKIEL'].get('voice') or 'bm_lewis 1'
except (OSError, StopIteration): C['EZEKIEL'] = {"name": "Ezekiel", "ref": "refs/REF-EZEKIEL.jpg", "voice": "", "desc": "Ezekiel"}; EZV = 'bm_lewis 1'; print('WARNING: s07e01a has no Ezekiel yet: rebuild before generating')
B = {k: t['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS']}
B.update({k: q['blocks'][k] for k in ['NOHALO', 'FORMLESS', 'NOPEOPLE', 'NOWRITE', 'SHEETBG', 'EMPTY', 'GRAVE', 'BABYLON', 'BABSOL', 'JERU']})
B.update({
 "KEBAR": "the Kebar canal, a broad, slow, green-brown water between flat banks with reeds, willows and date palms on the endless plain of Babylonia, with low huts of reed and mud brick",
 "EXILES": "exiles of Judah, men with warm olive-brown skin and dark or grey beards in knee-length and ankle-length wool tunics of brown, ochre, cream and grey-green, women in long-sleeved dresses of dull red, brown and grey-blue with plain linen head scarves",
 "EXROOM": "a small, plain room with walls of tan mud brick, a low table and woven reed mats",
 "WALLBG": "Behind there is only one plain wall of tan mud brick from the left edge to the right edge, with nothing hanging on it",
 "EAGLE": "a gigantic eagle with immense, broad wings and long feathers of many colours, gold, copper, blue-green, white and dark red",
 "TYRE": "Tyre, a rich, crowded walled city of white stone with flat-roofed, many-storeyed houses on a rocky island close to the coast, its harbour full of big wooden sailing ships; no domes, no arches",
 "CEDARS": "the snowy mountains of Lebanon with dark forests of giant cedars",
})
VO = {"EZ": EZV, "G": "bm_george -2", "PE": "am_echo"}
n = 0
def v(ch, x, y, who='G', lead='EZ'):      # Ezekiel tells the book himself; `who` speaks what stands inside the quotation marks and every verse without any
    global n
    for i in range(x, y + 1):
        s = bsb.verse('EZK', ch, i); k = s.find('“'); segs = []
        if k > 0: segs = [{"sp": lead, "text": s[:k].strip()}, {"sp": who, "text": s[k + 1:].replace('”', '').strip()}]
        else: segs = [{"sp": lead if '“' not in s and who == 'EZ' or s.rstrip().endswith('saying,') else who, "text": s.replace('“', '').replace('”', '').strip()}]
        n += len(s.split()); author._beats.append({"id": f"bezk{ch}_{i:02d}", "ref": {"book": 'EZK', "ch": ch, "v": [i, i]}, "segs": segs})
v(17, 1, 7); v(17, 22, 24); v(18, 1, 4); v(18, 21, 23); v(18, 30, 32); v(20, 34, 34); v(20, 41, 42); v(22, 30, 30); v(24, 1, 2); v(24, 15, 17); v(24, 18, 18, 'EZ'); v(24, 19, 19, 'PE'); v(24, 24, 27); v(26, 1, 5)
print(len(author._beats), 'beats', n, 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
REF('REF-EZEKIELS-WIFE', "Character reference sheet of {WIFE}. On the left the whole figure from the top of her head down to her feet stands completely inside the picture, small enough that there is empty background above her head and below her feet; on the right the head-and-shoulders portrait of the same woman. Plain warm-grey background. One person only, shown twice. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: 17 the two eagles
P('A01a', "{EZEKIEL}, sits alone on the bank of {KEBAR}, at dawn, and lifts his head, listening. {ONE}. {NOHALO}. Wide view.")
P('A02a', "{EZEKIEL}, sits on the ground under a willow and with one lifted finger begins to tell a riddle to a half circle of curious {EXILES}. {KEBAR}. Medium-wide view.")
P('A03a', "{EAGLE}, sails with spread wings over {CEDARS}. {NOPEOPLE}. Very wide view.")
P('A03b', "Close view of the great claws of a gigantic eagle that grip the green top of a giant cedar and break it off, splinters and needles in the air. {NOPEOPLE}.")
P('A04a', "{EAGLE}, flies high over the plain with a small green cedar shoot in its beak; far below lies {BABYLON}. {NOPEOPLE}. Very wide view.")
P('A04b', "A small, green cedar shoot, freshly planted, stands in the paved court of a merchants' house between bales of cloth and big jars. {NOPEOPLE}. Medium view.")
P('A05a', "Close view of dark, wet, fertile earth beside a clear canal, in which one small seed has sprouted with two fresh leaves. {NOPEOPLE}.")
P('A06a', "A wide, low, spreading vine with fresh green leaves covers the ground beside a quiet canal, and all its shoots point upward to {EAGLE}, that sits on a rock above it. {NOPEOPLE}. Wide view.")
P('A07a', "A second gigantic eagle, dark brown and white with immense wings, hovers over a wide field; beneath it the shoots of a low vine all bend toward it. {NOPEOPLE}. Wide view.")
P('A07b', "Close view of thin, curling vine tendrils that stretch longingly out of the shadow toward one side, over dry, cracked soil. {NOPEOPLE}.")
P('A22a', "The topmost tip of a majestic cedar, high above all other trees, with one tender, light-green sprig, in a soft, warm brightness that comes from above. {NOPEOPLE}. {FORMLESS}. Close view.")
P('A22b', "One tiny, tender green sprig stands planted alone on the bare top of a high mountain, and a soft, white-golden brightness rests on it. {EMPTY}. {FORMLESS}. Wide view.")
P('A23a', "One immense, majestic cedar with wide, level branches stands on the high mountains of Israel, and birds of every kind fly in and out of its branches: storks, doves, sparrows, falcons, finches. {NOPEOPLE}. Wide view.")
P('A23b', "Close view of a dove on her nest with two young ones in the deep green shade of cedar branches. {NOPEOPLE}.")
P('A24a', "In a storm a proud, gigantic tree crashes down across a slope, while beside it a small, slender young tree stands unharmed in a ray of light. {EMPTY}. Wide view.")
P('A24b', "Close view of a grey, withered stump from which one strong green shoot with fresh leaves grows. {NOPEOPLE}.")

# ===== B: 18 repent and live
P('B01a', "{EZEKIEL}, stands at night at the edge of {KEBAR}, and looks up into the dark sky. {ONE}. {NOHALO}. Medium view.")
P('B02a', "An old, grey-bearded man bites into a bunch of small, green, sour grapes and screws up his whole face. {ONE}. {WALLBG}. Close view.")
P('B02b', "Two children of about eight, a boy and a girl in brown wool tunics, stand with squinting eyes and hands pressed to their cheeks, as if their teeth hurt. {TWO}: two children. {WALLBG}. Medium view.")
P('B03a', "{EZEKIEL}, stands before sitting {EXILES}, and with one flat, lifted hand firmly says no. {KEBAR}. Medium view.")
P('B04a', "A father of about sixty with a grey beard and his grown, black-bearded son stand side by side on a hill and look up into the wide morning sky; the same soft light lies on both faces. {TWO}: two men. {NOHALO}. Medium view.")
P('B04b', "A lonely man in a dark cloak walks away from us down a road into a black, stormy night. Seen from behind. {ONE}. Wide view.")
P('B21a', "On a road at dusk a man in a dark cloak has stopped, turned round and looks back, moved, toward the light of the evening sky, that falls on his face; behind his back the road runs into darkness. {ONE}. Medium view.")
P('B21b', "A shamefaced, bearded man in a dark cloak puts a folded blanket and a full sack into the arms of a poor, astonished old man at the door of a reed hut. {TWO}: two men. Medium view.")
P('B22a', "Seen from above: a calm, clear wave runs over a sandy shore and washes away a line of dark footprints. {NOPEOPLE}.")
P('B23a', "Close view of {EZEKIEL}, pleading, his brows raised, tears in his eyes. {ONE}. {WALLBG}. {NOHALO}.")
P('B23b', "An old father stands in the evening light in the open door of his house with wide-open arms, and up the path a ragged young man comes toward him. {TWO}: two men. Wide view.", 'I')
P('B30a', "A dense group of {EXILES}, sits on the ground and listens with bowed heads; one woman hides her face in her hands. {GRAVE}. Medium view.")
P('B31a', "A bearded man flings a handful of small clay idols far out into a broad, brown river. {ONE}. Reeds and evening light. Medium-wide view.")
P('B31b', "Close view of a dry, hard field stone that has split open, and out of the crack grows a fresh, bright-red wild flower. {NOPEOPLE}.", 'I')
P('B32a', "At sunrise men, women and children of the {EXILES}, stand on the bank of a canal, lift their faces to the light and breathe freely; a young father lifts his little daughter high into the air. Medium-wide view.")

# ===== C: 20 I will gather you
P('C34a', "Seen from a great height: on a hundred roads, from every side, small groups of people come over deserts, plains and mountains toward one land of green hills. Very wide view.")
P('C41a', "Families of Judah with bundles and donkeys come up the last hill and see the land of their fathers lie before them in the morning light; an old man stretches out both arms. Seen from the side. Wide view.")
P('C41b', "Astonished foreigners in many-coloured clothes of different lands stand at the roadside and watch a long, joyful procession pass. Medium-wide view.", 'I')
P('C42a', "An old woman of Judah in a brown dress kneels on a terraced hill among olive trees and lays both hands and her forehead on the earth. {ONE}. Morning light. Medium view.")

# ===== D: 22:30
P('D30a', "A great city wall of pale golden stone with one wide, broken gap in the middle, through which a dark, stormy sky is seen; no one stands in the gap. {EMPTY}. Wide view.")
P('D30b', "In a street of a city {EZEKIEL}, holds out his hand to the passing men, and one after the other they turn their faces away. A plain stone wall behind. Medium view.", 'I')

# ===== E: 24 the wife of Ezekiel
P('E01a', "{EZEKIEL}, wakes at night on his reed mat and sits up suddenly in the dark. {ONE}. {WALLBG}. {NOHALO}. Medium view.")
P('E02a', "By the light of one small, open clay bowl lamp {EZEKIEL}, writes with a reed on a wax tablet that he holds slantwise, so that only its wooden back is seen, his face deeply shaken. {ONE}. {NOWRITE}. {WALLBG}. Medium view.")
P('E02b', "On a grey winter morning a boundless army of {BABSOL}, closes like a dark ring round {JERU}. Very wide view.")
P('E15a', "{EZEKIEL}, stands in the door of his small mud-brick house in the early light and listens, one hand on the doorpost, while behind him in the room, small, {WIFE}, kneads bread. {TWO}: one man and one woman. Medium view.")
P('E16a', "In {EXROOM}: {WIFE}, puts a bowl of food on the low table and smiles at {EZEKIEL}, who sits there and looks at her with silent dread and tenderness. {TWO}: one man and one woman. Medium view.")
P('E16b', "Close view of {WIFE}, in warm light, laughing quietly, a strand of hair loose from her apricot-coloured scarf. {ONE}. {WALLBG}.")
P('E17a', "Close view of a man's hands that slowly tie the leather straps of a sandal on his foot. {HANDS}: exactly two hands. Dim light.")
P('E17b', "{EZEKIEL}, stands and winds a plain cream linen turban round his head with both hands, his face hard as stone, his eyes full of unshed tears. {ONE}. {WALLBG}. {NOHALO}. Close view.")
P('E18a', "In the morning light {EZEKIEL}, stands before a gathering of {EXILES}, and speaks. {KEBAR}. Medium-wide view.")
P('E18b', "Evening in {EXROOM}: a still figure lies on a mat, wholly covered by a blue-grey woollen cloth, an apricot-coloured scarf lies folded beside it; {EZEKIEL}, sits next to it on the floor, his hands empty on his knees. {ONE} is seen. No lamp, last daylight. Medium view.")
P('E18c', "{EZEKIEL}, with a cream linen turban on his head and sandals on his feet, comes out of the low door of his house into the bright morning, upright, dry-eyed and silent. {ONE}. Medium view.")
P('E19a', "{EXILES}, stand round {EZEKIEL}, in the cream linen turban, puzzled and uneasy, and one grey-bearded man asks him something with open hands. Medium view.")
P('E24a', "{EZEKIEL}, stands quite still like a statue among moving, whispering people, his eyes on the horizon. {KEBAR}. Medium-wide view.")
P('E25a', "The temple mountain of {JERU}, seen from an olive hill in the last golden evening light, beautiful and precious beyond words. {EMPTY}. Very wide view.")
P('E25b', "Close view of an old couple of the exiles who hold two small, empty children's sandals in their hands and look into the distance. {TWO}: one man and one woman. {WALLBG}.", 'I')
P('E26a', "An exhausted, ragged man with a torn cloak runs and stumbles alone across a boundless, flat plain toward a far line of palms. {ONE}. Evening. Wide view.")
P('E27a', "The ragged, dusty man has fallen on his knees before {EZEKIEL}, and holds on to his robe, telling him the news; {EZEKIEL}, looks up and opens his mouth to speak. {TWO}: two men. {KEBAR}. Medium view.")
P('E27b', "Close view of {EZEKIEL}, whose lips open after a long silence, his face full of pain and strength. {ONE}. Evening sky behind him. {NOHALO}.")

# ===== F: 26 Tyre
P('F01a', "{EZEKIEL}, stands on a small dam above the plain and looks to the far west, where dark clouds gather. {ONE}. {NOHALO}. Wide view.")
P('F02a', "{TYRE}, in bright sun, seen from the sea. Very wide view.")
P('F02b', "Three rich merchants of Tyre in purple and yellow robes with golden rings stand on a harbour quay, rub their hands and laugh with satisfaction. {THREE}: three men. {NOWRITE}. Medium view.")
P('F03a', "Gigantic, dark storm waves, one behind the other, roll against the white sea wall of an island city. {NOPEOPLE}. Wide view.")
P('F03b', "Warships of many nations with dark sails and armies of many peoples on the shore close in on {TYRE}. Very wide view.")
P('F04a', "The high white towers and walls of an island city break and fall into the foaming sea. {NOPEOPLE}. Wide view.")
P('F04b', "One bare, flat, wet, grey rock lies alone in the wide sea, washed by the surf, without a single stone of a house. {EMPTY}. Very wide view.")
P('F05a', "On a bare rock in the sea two fishermen in short brown tunics spread out large brown nets to dry in the evening sun. {TWO}: two men. Medium-wide view.")
P('F05b', "Close view of wet, brown fishing nets on bare grey rock, and one small broken piece of a carved white stone caught in them. {NOPEOPLE}.")

NOTES = [
 "Text: Ezekiel 17:1-7, 22-24; 18:1-4, 21-23, 30-32; 20:34, 41-42; 22:30; 24:1-2, 15-19, 24-27; 26:1-5, whole verses. Left out: 17:8-21, 18:5-20, 24-29, the rest of 20 and 22, 19, 21, 23, 24:3-14, 20-23, 25, 26:6-21.",
 "A paintings unit (tier 2): no clips; the camera moves carry the picture.",
 "Speakers: EZ Ezekiel, who tells the book himself ('the word of the LORD came to me'); G the LORD; PE the people.",
 "Still ids: A = chapter 17, B 18, C 20, D 22, E 24, F 26, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "17: the riddle is painted as a riddle; its explanation (17:11-21, the kings of Babylon and Egypt) is not spoken. 17:22-24 is painted without naming whom the sprig means. God is only a formless brightness; no hand is shown.",
 "18: the acts of the wicked man are not shown. 18:4 'die' is a road into the night.",
 "24:15-18: the death of Ezekiel's wife is shown only as a covered figure. Her looks and age are I. EZEKIEL is the sheet of s07e01a, a few years older here than in chapter 1 (not shown).",
 "26: how and when Tyre fell is not discussed; the text's own picture (bare rock, nets) is painted.",
]
finish(ID, "Repent and Live", "Ezekiel 17-26, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Ezekiel 17-26.", "The imagery is artistic interpretation."],
 "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, rich earthy palette of ochre, umber, olive and cream. The time of the exile in Babylon, about two thousand six hundred years ago: where people are described they are fully dressed in simple garments of wool or linen; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects.", takes=2)
e = json.load(open(f'episodes/{ID}/episode.json'))
for s in e['stills']:
    if s['tag'] != 'REF' and ('{EMPTY}' in s['prompt'] or '{NOPEOPLE}' in s['prompt']): s['takes'] = 1
json.dump(e, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
