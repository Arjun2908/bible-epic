#!/usr/bin/env python3
"""Builds episodes/s07e03b/episode.json (Ezra 5-8, condensed; a paintings unit: no clips). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's07e03b'; a = L('s07e03a')
def ch(name, ref, voice, desc): return {"name": name, "ref": f"refs/{ref}.jpg", "voice": voice, "desc": desc}
C = {"EZRA": ch("Ezra the priest and scribe", "REF-EZRA", "bm_daniel", "Ezra the priest and scribe, a composed, scholarly Judean man of about fifty with olive-brown skin, a broad, open forehead, a slightly long face with a strong, straight nose, kind, tired, very attentive dark-brown eyes with fine wrinkles and a full, wavy, dark beard with two broad grey streaks beside the chin, his hair covered by a plain, wound, cream linen head cloth, wearing an ankle-length long-sleeved robe of dark-brown wool, a wide sash of cream linen and a cream mantle with a narrow blue border over his shoulders, and plain leather sandals"),
 "ZECHARIAH_P": ch("the young prophet Zechariah", "REF-ZECHARIAH-PROPHET", "am_puck 1", "Zechariah son of Iddo, the prophet, a slim, lively Judean man of about twenty-four with light olive-brown skin, a round face with a small, straight nose, big, bright, dark eyes under curved brows and a gap between his front teeth, thick, curly black hair cut short over the ears and a short, soft, black beard, wearing a calf-length tunic of olive-green wool with a cord belt and a short, rust-brown mantle"),
 "DARIUS_P": ch("Darius king of Persia", "REF-DARIUS-PERSIA", "bm_fable -2", "Darius the great king of Persia, a tall, broad-shouldered man of about thirty-five with light-brown skin, a strong, handsome, severe face with a hooked nose, heavy straight brows and almond-shaped dark eyes, dark hair in tight curls at the nape and a long, full, black beard in rows of small curls cut straight at the bottom, wearing a tall, plain, fluted gold crown without points and an ankle-length, wide-sleeved robe of crimson with a broad white and gold border"),
 "TATTENAI": ch("the governor Tattenai", "REF-TATTENAI", "am_onyx -1", "Tattenai, the Persian governor, a stout, correct, watchful official of about fifty-five with light-brown skin, a square face with heavy cheeks, a short, broad nose and small, sharp, dark eyes, short grey hair under a low, round felt cap of dark blue and a trimmed, square, grey beard, wearing an ankle-length robe of blue-grey wool with a dark-red border, a wide leather belt and a bronze chain of office")}
C.update({k: a['characters'][k] for k in ('ZERUB', 'JESHUA', 'CYRUS')}); h = L('s07e03c') if os.path.exists('episodes/s07e03c/episode.json') else None
C['HAGGAI'] = h['characters']['HAGGAI'] if h else ch("Haggai the prophet", "REF-HAGGAI", "bm_lewis", "Haggai the prophet (waits for s07e03c)")
B = {k: a['blocks'][k] for k in ['SHEETBG', 'EMPTY', 'RUIN', 'BABYLON', 'BHALL', 'JUDEANS', 'PRIESTS', 'TRAIN', 'ALTARE', 'FOUND', 'OLDP']}
B.update({"HANDS": "Only hands and forearms are in the frame, no faces", "ONE": "Exactly one person in the picture, no one else", "TWO": "Exactly two people in the picture, no one else", "THREE": "Exactly three people in the picture, no one else", "FOUR": "Exactly four people in the picture, no one else",
 "NOHALO": "No halo, no rays and no glow around any person", "NOPEOPLE": "No people anywhere", "NOWRITE": "No writing, no letters, no signs and no pictures on anything", "NOBLOOD": "No blood and no slaughter", "GRAVE": "Every face is grave, the lips closed; nobody smiles",
 "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 "SITEBG": "Behind there are only half-built walls of big, squared, pale golden stones and open sky, out of focus: no columns, no arches",
 "HILLBG": "Behind there are only pale limestone hills with olive trees, far off and out of focus: no buildings",
 "SITE": "the building site of the second temple on its bare hill: straight, half-high walls of huge, squared, pale golden stones, wooden ladders and scaffolds of poles, heaps of cut stone and long cedar beams; no columns, no arches, no gable",
 "TEMPLE2": "the finished second temple: one plain, long, rectangular, flat-roofed house of squared, pale golden stone with a high, square doorway closed by two plain wooden doors, in a wide, paved court with a low wall; no pillars, no columns, no gable, no arches, no dome, no towers",
 "WORKERS": "Judean builders, bearded men in short, dusty wool tunics of brown, cream and grey with rolled-up sleeves",
 "OFFIC": "Persian officials, bearded men with light-brown skin in ankle-length robes of ochre, dark green and dull red with low, round felt caps",
 "SCROLLR": "a thick, rolled-up leather scroll tied with a cord, its outside blank",
 "AHAVA": "a broad, calm canal with reeds and date palms on a wide, flat, green plain, and beside it a camp of many low brown and cream tents",
 "VESSELS": "bowls, basins and jugs of old, plain, dull gold and silver without ornament",
 "ROAD": "a long, lonely road through a wide, dry, tawny land of low hills beside a far, thin, green river strip"})
VO = {"TA": C['TATTENAI']['voice'], "EL": "bm_lewis -1", "CY": C['CYRUS']['voice'], "DK": C['DARIUS_P']['voice'], "AX": "bm_george 1", "EZ": C['EZRA']['voice']}
def sp(c, m): return {('EZR', c, v): w for v, w in m.items()}
S5 = sp(5, {3: 'TA', 11: 'EL', 12: 'EL', 13: 'EL', 14: 'EL', 15: ['EL', 'CY'], 16: 'EL'})
def part(c, x, y, s={}, whole=None):      # whole: this speaker says the words outside the quotation marks too (letters and decrees, Ezra's own account)
    n0 = len(author._beats); beats([('EZR', c, x, y)], s)
    if whole:
        for b in author._beats[n0:]:
            for g in b['segs']:
                if g['sp'] == 'N': g['sp'] = whole
part(5, 1, 3, S5); part(5, 5, 6); part(5, 8, 8, whole='TA'); part(5, 11, 13, {k: 'EL' for k in S5}, whole='TA')
part(5, 17, 17, whole='TA'); part(6, 1, 2); part(6, 3, 3, whole='CY'); part(6, 6, 8, whole='DK'); part(6, 12, 12, whole='DK'); part(6, 13, 16); part(6, 19, 19); part(6, 22, 22)
part(7, 1, 1); part(7, 6, 6); part(7, 9, 10); part(7, 12, 13, whole='AX'); part(7, 27, 28, whole='EZ'); part(8, 15, 15, whole='EZ'); part(8, 21, 23, {('EZR', 8, 22): 'EZ'}, whole='EZ')
part(8, 25, 25, whole='EZ'); part(8, 28, 29, {('EZR', 8, 28): 'EZ', ('EZR', 8, 29): 'EZ'}, whole='EZ'); part(8, 31, 33, whole='EZ'); part(8, 35, 35)
def split(i, head, sp1, sp2):      # the first words of a verse belong to another speaker
    b = next(b for b in author._beats if b['id'] == i); g = b['segs'][0]; assert g['text'].startswith(head), g['text']
    b['segs'][0:1] = [{"sp": sp1, "text": head}, {"sp": sp2, "text": g['text'][len(head):].strip()}]
split('bezr6_06', 'Therefore Darius decreed:', 'N', 'DK')
def cut(i, keep):
    b = next(b for b in author._beats if b['id'] == i); g = b['segs'][-1]; k = g['text'].index(keep) + len(keep); g['text'] = g['text'][:k]
cut('bezr8_33', 'Meremoth son of Uriah, the priest.')
print(len(author._beats), 'beats', sum(len(g['text'].split()) for b in author._beats for g in b['segs']), 'words')
def P(i, prompt, tag='T'): S(i, prompt, '', tag)
sheet = " On the left the whole figure from the hair of the head down to the feet stands completely inside the picture, on the right a head-and-shoulders portrait of the same person. {SHEETBG}."
for k in ('EZRA', 'ZECHARIAH_P', 'DARIUS_P', 'TATTENAI'): REF(C[k]['ref'][5:-4], "Character reference sheet of {" + k + "}, standing, his lips closed." + sheet)
# ===== 5 the work begins again
P('A01a', "{FOUND}, abandoned for years: thistles and grass between the stones, one forgotten wooden ladder. {EMPTY}. Grey morning light. Wide view.", 'I')
P('A01b', "{HAGGAI}, and {ZECHARIAH_P}, stand side by side on a big squared stone and speak urgently to a crowd of {JUDEANS}, who look up at them, awakened. {NOHALO}. {SITEBG}. Medium-wide view.")
P('A02a', "{ZERUB}, on the left, and {JESHUA}, on the right, have rolled up their sleeves and lift together one end of a heavy cedar beam. {TWO}. {NOHALO}. {SITEBG}. Medium view.")
P('A02b', "{SITE}, full of life in the morning: {WORKERS}, pull a huge stone on wooden rollers with ropes, others climb ladders. Wide view.")
P('A02c', "{ZECHARIAH_P}, hands a jug of water up to a sweating builder on a ladder; {HAGGAI}, stands beside them and points up the wall, encouraging. {THREE}. {NOHALO}. {SITEBG}. Medium view.", 'I')
P('A03a', "{TATTENAI}, on a brown horse, and behind him four mounted {OFFIC}, stop before the building site and look up at it with narrowed eyes. {GRAVE}. {SITEBG}. Medium-wide view.")
P('A03b', "{TATTENAI}, on the left, questions {ZERUB}, on the right with a pointing hand; both stand among cut stones. {TWO}. {GRAVE}. {SITEBG}. Medium view.")
P('A05a', "Six white-bearded Judean elders in plain brown and cream robes stand calmly side by side in soft morning light, unafraid, while behind them the work goes on. {FORMLESS}. {NOHALO}. {SITEBG}. Medium view.")
P('A06a', "{TATTENAI}, sits at a low table and presses his seal into a small lump of clay on {SCROLLR}, while a mounted courier waits behind him. {TWO}. Medium view.")
P('A08a', "Close view: a mason's hands with a bronze chisel and a wooden mallet work the edge of a huge, squared, pale golden stone. {HANDS}: exactly two hands. {NOWRITE}.")
P('A08b', "Long cedar beams are laid across a high wall of pale golden stone by {WORKERS}, against a bright sky. Seen from below. Medium-wide view.")
P('A11a', "Close view of a white-bearded Judean elder with a deeply wrinkled face and a brown mantle, his hand on his heart, answering quietly and with dignity. {ONE}. {NOHALO}. {SITEBG}.")
P('A11b', "Painted as a memory in soft golden haze: the temple of Solomon in its glory, one tall, long, flat-roofed house of pale golden stone with two free-standing bronze pillars before its doorway, on a hill in evening light. {EMPTY}. No gable, no rows of columns. Wide view.")
P('A12a', "Painted as a memory under a red, smoky sky: broken walls of golden stone burn on a hill, and a long, dark line of captives moves away into the distance. {NOBLOOD}. Very wide view.")
P('A13a', "{CYRUS}, sits on a high wooden seat and gives an order with an open hand to a kneeling scribe with a blank clay tablet. {TWO}. {BHALL}. {NOWRITE}. Medium view.")
P('A17a', "A courier in a short, dusty, ochre tunic and a felt cap gallops alone over an endless steppe at sunrise. {ONE}. Seen from the side. Wide view.")
# ===== 6 the search and the decree
P('B01a', "Officials with small, flat, open clay lamps search in a long, dark storeroom with shelves of mud brick full of clay tablets and leather scrolls. {NOWRITE}. {GRAVE}. Medium-wide view.")
P('B02a', "A mountain fortress of pale brown brick with seven rings of plain, straight walls on a green hill before a high, snowy mountain range: Ecbatana. {EMPTY}. No domes, no arches. Very wide view.")
P('B02b', "Close view: two old hands blow the dust from {SCROLLR}, and lift it out of a clay jar. {HANDS}: exactly two hands. {NOWRITE}.")
P('B03a', "{CYRUS}, seen from the side, stands at a wide opening of his palace and looks to the west into the evening light. {ONE}. {NOHALO}. Medium view.")
P('B06a', "{DARIUS_P}, sits upright on a high, plain wooden throne in {BHALL}, and speaks, his hand stretched out commandingly; before him bow {OFFIC}. {NOWRITE}. Medium-wide view.")
P('B06b', "Close view of {DARIUS_P}, stern, his eyes straight ahead, speaking his decision. {ONE}. Plain wall of dark-blue brick behind him. {NOWRITE}.")
P('B07a', "{SITE}: on the top of the wall {WORKERS}, set a stone into place, and nobody disturbs them; doves on the scaffold. Golden light. Medium-wide view.", 'I')
P('B08a', "Mules and camels loaded with sacks and wooden chests come in a long line up the road to {SITE}. {NOWRITE}. Seen from the side. Wide view.")
P('B08b', "Close view: a stream of small, rough, uneven, broken lumps of silver pours from a leather sack onto a wooden balance pan. {NOPEOPLE}. {NOWRITE}. No coins.")
P('B12a', "{DARIUS_P}, seen from the side, presses the signet ring on his hand into soft clay on {SCROLLR}, his face resolute. {ONE}. {NOWRITE}. Dark-blue brick wall behind him. Medium-close view.")
P('B13a', "{TATTENAI}, reads from an open scroll, seen only from its blank back, before {OFFIC}, his brows raised in astonishment. {NOWRITE}. {SITEBG}. Medium view.")
P('B14a', "Close view of {HAGGAI}, and {ZECHARIAH_P}, looking up at the growing wall, joy on their faces, their lips closed. {TWO}. {NOHALO}. {SITEBG}.")
P('B14b', "{WORKERS}, on the highest scaffold lay the last long roof beam in the evening light; {ZERUB}, stands below with lifted face. Wide view.")
P('B15a', "{TEMPLE2}, new and clean in the first spring morning, almond trees in blossom on the slope below. {EMPTY}. Wide view.")
P('B16a', "Before {TEMPLE2}, a great crowd of {JUDEANS}, celebrates with lifted hands and wooden lyres, children on their fathers' shoulders. Wide view.")
P('B16b', "{PRIESTS}, eight of them, stand in one row before {ALTARE}, and blow long, straight silver trumpets. {NOHALO}. Medium-wide view.")
P('B19a', "Evening in a stone house: a Judean family of six sits on the floor round a low table with roasted lamb, flat bread and green herbs; the father speaks a blessing over the bread. Exactly six people. {NOBLOOD}. One tiny, flat, open clay lamp. Medium view.")
P('B22a', "In a street of new, plain stone houses {JUDEANS}, dance in a ring in the light of the full moon, laughing. Wide view.")
P('B22b', "A very old Judean woman with a dark head scarf stands with both hands laid flat on the new, pale golden temple wall, her eyes closed, happy. {ONE}. Medium-close view.", 'D')
# ===== 7 Ezra
P('C01a', "Many years later: {BABYLON}, in evening light, a palm garden on the river bank in front. {EMPTY}. Very wide view.")
P('C06a', "{EZRA}, sits at a low table in a plain room with mud-brick walls, an open leather scroll before him, seen from behind the scroll, and reads with a finger on the line. {ONE}. {NOWRITE}. {NOHALO}. Daylight from the side. Medium view.")
P('C06b', "Close view of {EZRA}, reading, wholly absorbed, daylight on his forehead. {ONE}. {NOHALO}. Bare mud-brick wall behind him.")
P('C09a', "Seen from behind: {EZRA}, with a staff walks at the head of {TRAIN}, out of a green plain toward far, tawny hills. {NOHALO}. Very wide view.")
P('C10a', "Under a date palm {EZRA}, sits on the ground with an old man, a young mother and two boys round him and explains the Law, one hand on a rolled scroll. Exactly five people. {NOWRITE}. {NOHALO}. Medium view.")
P('C12a', "Artaxerxes, the great king, a slender man of about forty with a long, narrow face, a brown, curled beard, a tall, plain gold crown without points and a purple, wide-sleeved robe, sits on his throne and holds out {SCROLLR}, to {EZRA}, who takes it with a deep bow. {TWO}. {BHALL}. {NOWRITE}. Medium view.")
P('C13a', "In a street of mud-brick houses {JUDEANS}, old and young, come out of their doors with bundles and look at each other with shining faces. Medium-wide view.")
P('C27a', "{EZRA}, alone on a flat roof at night, his hands open and his face lifted in thanks, the first stars above him. {ONE}. {NOHALO}. Medium view.")
P('C28a', "{EZRA}, stands among ten Judean family heads with dark and grey beards in brown and cream robes, his hand on the shoulder of one of them; all look at him with trust. {NOHALO}. Medium view.")
# ===== 8 the journey
P('D15a', "{AHAVA}, seen from a low rise in the evening, small fires between the tents. {NOWRITE}. Very wide view.")
P('D15b', "{EZRA}, walks between the tents, looks searchingly into the faces of a waiting group of {JUDEANS}, and finds nobody he seeks. {GRAVE}. {NOHALO}. Medium view.")
P('D21a', "On the bank of a broad, calm canal {JUDEANS}, men, women and children, kneel close together with bowed heads; {EZRA}, kneels in front of them. {GRAVE}. {NOHALO}. Wide view.")
P('D21b', "Close view of a Judean mother of about thirty-five with a brown head scarf, praying with closed eyes, both arms round her two small children. {THREE}. {NOHALO}.")
P('D22a', "Persian horsemen with spears and round felt caps ride past in the distance along the horizon in dust; {EZRA}, stands in front with his back to us and lets them ride by. Wide view.", 'I')
P('D23a', "Soft, warm morning light falls through the reeds onto the calm water of a canal and the quiet tents beside it. {EMPTY}. {FORMLESS}. Wide view.")
P('D25a', "In an open tent {EZRA}, holds up a wooden balance with two bronze pans, and twelve {PRIESTS}, stand round and watch; before them on a cloth lie {VESSELS}. {NOWRITE}. {NOHALO}. No coins. Medium-wide view.")
P('D28a', "{EZRA}, lays a plain, old gold basin into the hands of a priest in white linen and looks earnestly into his eyes. {TWO}. {NOHALO}. Brown tent cloth behind them. Medium view.")
P('D29a', "Close view: strong hands wrap a dull gold bowl in cream linen cloth and lay it into a wooden chest beside others. {HANDS}: exactly two hands. {NOWRITE}.")
P('D31a', "{ROAD}, and on it, small, {TRAIN}, without soldiers, without spears, in the early light. Seen from high above. Very wide view.")
P('D31b', "Dusk in a rocky pass: three armed robbers with dark cloths before their faces lie hidden behind boulders above the road, and one of them holds the other back and shakes his head. {THREE}. Medium view.", 'D')
P('D31c', "Night camp beside the road: two Judean fathers keep watch at a small fire, behind them sleep their families under blankets beside the resting donkeys; a wide, starry sky. Wide view.")
P('D32a', "Seen from behind: at the top of a ridge {TRAIN}, has stopped, and all look down at a walled, still half-ruined Jerusalem with {TEMPLE2}, on its hill in evening light. Wide view.")
P('D32b', "In a courtyard of rough stone walls tired Judean travellers sleep in the shade, a small boy leaning on his grandfather's knee. Medium-wide view.")
P('D33a', "In a plain, stone chamber of the temple a grey-bearded priest in white linen weighs {VESSELS}, on a balance, and {EZRA}, and another priest look on. {THREE}. {NOWRITE}. {NOHALO}. Medium view.")
P('D35a', "Before {TEMPLE2}, stands {ALTARE}, its smoke rising straight into a clear morning sky, and round it kneels a great crowd of {JUDEANS}. {NOBLOOD}. Wide view.")
P('D35b', "Close view of {EZRA}, among the kneeling people, tears in his eyes, looking at the house of God, his lips closed. {NOHALO}. Warm morning light.")
notes = ["Text: Ezra 5:1-3, 5-6, 8, 11-13, 17; 6:1-3, 6-8, 12-16, 19, 22; 7:1, 6, 9-10, 12-13, 27-28; 8:15, 21-23, 25, 28-29, 31-33 (first sentence), 35; one beat per verse, cut from the BSB by program. A condensed tier 2 unit (paintings, no clips).",
 "LEFT OUT: 5:4, 7, 9-10, 14-16 (the names asked for, the greeting, the vessels and Sheshbazzar), 6:4-5, 9-11 (the measures, the daily supplies, the penalty), 6:17-18, 20-21 (the numbers of the offerings, the divisions, the Passover lambs), 7:2-5, 7-8, 11, 14-26 (Ezra's line of fathers, the rest of the king's letter), 8:1-14, 16-20, 24, 26-27, 30, 34, 36 (the lists of names, the Levites from Casiphia, the weights).",
 "Speakers: N narrator, TA Tattenai (5:3 and his letter), EL the Jewish elders (5:11-13), CY Cyrus (the memorandum of 6:3), DK Darius, AX Artaxerxes (his letter), EZ Ezra (his own account in the first person, 7:27 to 8:33).",
 "Still ids: A = chapter 5, B = 6, C = 7, D = 8, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "Sheets: new are REF-EZRA, REF-ZECHARIAH-PROPHET (young, because Zechariah 2:4 speaks to 'that young man', which may or may not mean him: I), REF-DARIUS-PERSIA and REF-TATTENAI. Zerubbabel, Jeshua and Cyrus are those of s07e03a, Haggai that of s07e03c. This Darius is not Darius the Mede of Daniel. Artaxerxes is a description only.",
 "The second temple is painted as a plain house without the two bronze pillars; its look is I. 5:8 names large stones and timbers. The letter of 5:6 went to Darius; whether by a mounted courier is I. 8:31 the robbers are D, the protection is T. Offerings are shown as smoke, no slaughter. 6:22 'the king of Assyria' is spoken as written.",
 "Shots are laid with autoshots.py (paintings mode: no view over 6 seconds)."]
finish(ID, "The Hand of Our God", "Ezra 5-8 (selected verses)", C, B, VO, notes, ["Every spoken word is Scripture: verses from Ezra 5–8.", "The imagery is artistic interpretation."], a['style'], takes=2)
have = {f"bezr{ {'A': 5, 'B': 6, 'C': 7, 'D': 8}[s['id'][0]] }_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'}; ids = {b['id'] for b in author._beats}; print('beats without picture', sorted(ids - have), 'pictures without beat', sorted(have - ids))
