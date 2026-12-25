#!/usr/bin/env python3
"""Builds episodes/s09e03c/episode.json (Acts 16-17). Run from the repo root.
PAUL comes from s09e03a (Acts 13-14) and SILAS from s09e03b (Acts 15): their texts are read from those files, so run this script again after they have changed.
stillfixes.json, retakes.json and selects.json are read by pipeline/author.py. Borrowed pictures ("reuse") are fetched at assembly by pipeline/reuse.py."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's09e03c'; a = L('s08e01a'); d = L('s09e01d'); e1 = L('s09e01e')
def other(u, key, ref, name, desc):        # a sheet that another unit designs
    p = f'episodes/{u}/episode.json'
    if os.path.exists(p):
        ch = L(u)['characters']; hit = [k for k in ch if k == key or k.startswith(key + '_')]
        if hit: return ch[hit[0]]
    print('WAITING for', key, 'of', u); return {"name": name, "ref": ref, "desc": desc}
C = {'PAUL': other('s09e03a', 'PAUL', 'refs/REF-PAUL.jpg', 'Paul', e1['characters']['SAUL_T']['desc'].replace('a young Jewish man of about twenty-eight', 'about forty-five').replace('Saul of Tarsus', 'Paul')),
     'SILAS': other('s09e03b', 'SILAS', 'refs/REF-SILAS.jpg', 'Silas', 'Silas, a Jewish man of about forty')}
C['TIMOTHY'] = {"name": "Timothy", "ref": "refs/REF-TIMOTHY.jpg", "voice": "am_puck",
  "desc": "Timothy, a slender young man of about twenty-two, half Jewish and half Greek, with light olive skin, a thoughtful, oval face with a high, clear forehead, a straight nose and gentle grey eyes, soft, wavy light-brown hair to his ears and a first, short, fine light-brown beard, wearing a knee-length tunic of dull sky-blue wool with a cloth belt, an oat-coloured wool mantle and leather sandals"}
C['LYDIA'] = {"name": "Lydia", "ref": "refs/REF-LYDIA.jpg", "voice": "bf_isabella",
  "desc": "Lydia, a capable, well-to-do merchant woman of about forty-five from Asia with light olive skin, a broad, clear face with high cheekbones, firm mouth and warm, clever dark-brown eyes, dark-brown hair with a first grey strand, pinned up under a fine purple veil, wearing an ankle-length long-sleeved dress of cream wool and a purple-red mantle over her shoulders"}
C['JAILER'] = {"name": "the jailer of Philippi", "ref": "refs/REF-JAILER-PHILIPPI.jpg", "voice": "bm_george",
  "desc": "the jailer of Philippi, a burly man of about fifty, an old soldier, with sun-reddened, light olive skin, a square, scarred, weary face with a broken nose and small blue-grey eyes, cropped iron-grey hair and a stubbly grey beard, wearing a knee-length tunic of undyed coarse wool with a wide leather belt and heavy leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'NOWRITE']}; B.update({k: d['blocks'][k] for k in ['EMPTY', 'FOUR']})
B.update({
 "GRAVE": "Nobody smiles and nobody looks at the viewer",
 "LUKE": "the companion who writes this account, a lean man of about forty with a short brown beard in a plain fawn-coloured mantle, always seen from behind or half turned away",
 "HILLTOWN": "a small highland town of plain, flat-roofed grey stone houses on a green upland plain with bare mountains behind",
 "UPLAND": "a stony road over a wide, green, empty upland with far, bare mountains, under a cool, cloudy sky; no buildings",
 "PSTREET": "the main street of Philippi, a Roman town in Macedonia: broad stone paving between plain plastered and stone houses with low tiled roofs, wooded green mountains behind; no signs",
 "MARKET": "the paved market square of a Roman town with plain square stone pillars along its sides and a low, broad stone platform; no statues, no signs",
 "MAGIS": "two Roman magistrates, clean-shaven men of about fifty-five with short grey hair in white togas with a purple border",
 "OFFICERS": "two officers of the magistrates, clean-shaven, sturdy men in short dark-red tunics and leather belts, each with a bundle of plain wooden rods; no armour, no helmets",
 "TOWNSMEN": "townspeople of Macedonia, men mostly clean-shaven and women in long dresses, in tunics and cloaks of white, brown, green and dull red wool",
 "OWNERS": "two sleek, clean-shaven men of about forty-five in good tunics, one saffron-yellow, one dark-green, with full money pouches at their belts",
 "SLAVEG": "a slave woman of about twenty-five, clearly grown up, thin, with a drawn, hollow-eyed face, tangled dark hair and a plain, long, grey sleeved dress with an iron ring round one ankle",
 "RIVER": "the green bank of a quiet, clear river under tall plane trees outside a town, in soft morning light; no buildings near",
 "INNER": "the inner cell of a prison: a low, windowless vault of rough, damp stone blocks with straw on the floor",
 "STOCKS": "their ankles held fast between two long, heavy wooden beams with holes, lying on the floor",
 "WORN": "his tunic torn at the shoulder and his mantle gone, his face bruised; no open wounds, no blood",
 "JHOUSE": "the plain, clean main room of the jailer's house with whitewashed walls, by warm lamplight; no windows, no pictures",
 "TSYN": "a plain synagogue hall with whitewashed walls, square wooden pillars and stone benches along the sides, in daylight from high openings; no pictures, no writing on the walls",
 "SYNMENG": "bearded Jewish men in tasselled mantles, a few clean-shaven Greek men in plain cloaks, and several well-dressed women with veils",
 "THESS": "a big harbour city of white and ochre houses with tiled roofs on a slope above a deep-blue gulf; no domes, no modern ships",
 "ATHENS": "Athens: a city of white houses with tiled roofs round a steep, flat-topped rock, and high on the rock a great marble temple with a row of columns and a low gable; no domes, no ruins, everything whole",
 "IDOLS": "many marble and bronze statues of Greek gods, all fully robed, of different sizes, on stone bases",
 "ASTREET": "a broad street in Athens lined with statues of robed Greek gods on stone bases, in bright noon light; no writing",
 "AREO": "the Areopagus, a bare, uneven hill of pale-grey rock with low, worn stone benches cut into it, high above Athens under a wide blue sky; the great rock with the marble temple small in the distance behind",
 "AREOBG": "Behind there is only a wide, clear blue sky and far, hazy hills",
 "PHILOS": "Greek philosophers, dignified men between forty and seventy with well-kept short beards, in long white, grey and ochre cloaks draped over one shoulder above full tunics",
})
VO = {"PA": "bm_george 1", "MM": "am_eric", "LY": "bf_isabella", "SG": "af_sarah", "OW": "bm_fable", "JA": "bm_george -1", "PS": "am_adam -1", "MG": "bm_lewis", "MB": "am_michael", "PH": "bm_daniel"}
A = 'ACT'
SP = {(A, 16, 9): 'MM', (A, 16, 15): 'LY', (A, 16, 17): 'SG', (A, 16, 18): 'PA', (A, 16, 20): 'OW', (A, 16, 21): 'OW', (A, 16, 28): 'PA', (A, 16, 30): 'JA', (A, 16, 31): 'PS', (A, 16, 35): 'MG', (A, 16, 36): 'JA', (A, 16, 37): 'PA',
 (A, 17, 3): 'PA', (A, 17, 6): 'MB', (A, 17, 7): 'MB', (A, 17, 18): ['PH', 'PH'], (A, 17, 19): 'PH', (A, 17, 20): 'PH', (A, 17, 32): 'PH'}
SP.update({(A, 17, v): 'PA' for v in range(22, 32)})
beats([(A, 16, 1, 40), (A, 17, 1, 34)], SP)
_reuse = []
def R(ref, unit, still, tag='I'):          # a picture (and its clip) that is already banked in another unit; ref = chapter * 100 + verse
    e = L(unit); s = next(s for s in e['stills'] if s['id'] == still); take = e['selects'].get(still, 1)
    clip = [c['id'] for c in e['clips'] if c['from'] == still][-1:] or [None]
    n = sum(1 for r in _reuse if r['v'] == ref); _reuse.append({"id": f"R{ref}{'abcdef'[n]}", "v": ref, "unit": unit, "still": still, "take": take, "clip": clip[0], "tag": tag, "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
def P(i, prompt, tag='I'): S(i, prompt, '', tag)                             # a picture without a clip
SHUT = " Lips stay closed; the face stays as serious as it is painted."; THEIR = " Lips barely part: no mouth opens wide and no teeth show."
E1 = " Exactly one person from beginning to end."; E2 = " Exactly two people from beginning to end."; E3 = " Exactly three people from beginning to end."; E4 = " Exactly four people from beginning to end."
HOLD = " No one takes a step, no one new enters from any side."
WATER = " The water is a still painting and does not change at all."

REF('REF-TIMOTHY', "Character reference sheet of {TIMOTHY}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty. {SHEETBG}.")
REF('REF-LYDIA', "Character reference sheet of {LYDIA}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times, unmistakably a mature woman. Her hands are empty. {SHEETBG}.")
REF('REF-JAILER-PHILIPPI', "Character reference sheet of {JAILER}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes and colours both times. His hands are empty, no sword. {SHEETBG}.")

# ===== 16:1-10 Timothy; the road to Troas
S('A01a', "In the yard of a plain stone house in {HILLTOWN}: {PAUL}, on the right, clasps the forearm of {TIMOTHY}, on the left; behind the young man stand his mother, a Jewish woman of about forty-five in a cream head shawl and a brown dress, and his grandmother. {FOUR}. Medium view.",
  "The two men hold each other's forearms and look at each other; the two women do not move." + E4 + SHUT + FROZEN)
S('A02a', "Four bearded men of a village church in plain wool tunics stand together before a stone house and speak well of {TIMOTHY}, who stands beside them with lowered eyes; one of them lays a hand on his shoulder. Exactly five men. Medium view.",
  "The man with his hand on the young man's shoulder speaks and nods; the others stay still." + THEIR + HOLD + FROZEN)
P('A03a', "Early morning before the door of a plain stone house: a rolled blanket, two leather travelling bags, a water skin and three plain walking staffs stand ready against the wall. {NOPEOPLE}. {NOWRITE}.")
S('A04a', "In a plain, crowded room by lamplight {SILAS}, stands and reads aloud from an open letter of papyrus, whose written side is turned away from us, to about twelve men and women who sit on mats and listen gladly; {PAUL}, and {TIMOTHY}, sit among them. {NOWRITE}. Medium-wide view.",
  "The standing man reads quietly; the others listen, their lips stay closed." + THEIR + HOLD + FROZEN, 'T')
P('A05a', "In a village on the upland a large, glad crowd of men, women and children streams from several lanes toward the open door of one house in evening light, seen from a hill above. {NOWRITE}. Very wide view.", 'T')
S('A06a', "On {UPLAND}: {PAUL}, {SILAS}, and {TIMOTHY}, stand at a fork in the road; Paul has stopped with one hand raised, listening, his face turned from the road on the left. {THREE}. {NOHALO}. Wide view.",
  "He stands still and listens, then slowly shakes his head; the other two look at him." + E3 + SHUT + FROZEN)
S('A07a', "Seen from behind: {PAUL}, {SILAS}, and {TIMOTHY}, stand small on a ridge before a wide, dark-green land that lies under low clouds, and do not go on. {THREE}. Very wide view.",
  "The three stand with their backs to us and look at the land; only their mantles stir a very little." + E3 + FROZEN)
P('A08a', "A harbour town of plain white houses on a flat coast in evening light, small wooden sailing boats at the shore, and beyond the dark-blue sea a far, faint coast. {NOPEOPLE}. {NOWRITE}. Very wide view.", 'T')
S('A09a', "Night in a plain, bare upper room: {PAUL}, has sat up on his sleeping mat and stares at the figure of a man who stands before him in soft, pale light, a clean-shaven Macedonian of about forty in a short white tunic, a dark-red cloak and a broad, flat felt hat, both hands held out, pleading. {TWO}. {NOHALO}. Medium view.",
  "The man in the hat pleads with his hands held out; the other only stares at him, his lips stay closed." + E2 + THEIR + EYES + FROZEN, 'T')
S('A10a', "Grey early light in the same bare room: {PAUL}, stands and speaks with shining eyes and one hand pointed toward the sea; {SILAS}, {TIMOTHY}, and {LUKE}, get up from their mats and listen. {FOUR}. Medium view.",
  "He speaks and keeps his hand pointed; the other three look at him." + E4 + THEIR + FROZEN, 'T')
S('A11a', "On a dark-blue sea in strong, bright morning light sails a plain wooden ship with one big square cream sail, straight toward a high, steep mountain island. A few small men on deck. {NOWRITE}. Very wide view.",
  "The ship stays small and moves very slowly; the sail stays full and still." + WATER, 'T')
S('A12a', "On {PSTREET}: {PAUL}, {SILAS}, {TIMOTHY}, and {LUKE}, dusty from the road, with their bags, stand and look round them among passing {TOWNSMEN}. {NOWRITE}. Wide view.",
  "The four stand together and look round; the people in the background stay where they are." + SHUT + HOLD + FROZEN, 'T')
# ===== 16:13-18 Lydia; the slave woman
S('B13a', "On {RIVER}: {PAUL}, sits on the grass on the left and speaks to about seven grown women with veils, who sit in a half circle before him; {SILAS}, and {TIMOTHY}, sit behind him. {NOHALO}. Wide view.",
  "He speaks quietly with one open hand; the women listen without moving." + THEIR + HOLD + WATER + FROZEN, 'T')
S('B14a', "On {RIVER}: close view of {LYDIA}, sitting, who listens with parted lips and wide, wondering eyes, one hand on her heart. {ONE}. {NOHALO}. Green leaves behind her, out of focus.",
  "She listens, and slowly her face grows clear and glad, her lips closed." + E1 + EYES + FROZEN, 'T')
P('B14b', "Close view of a merchant's table: folded lengths of fine wool in deep purple and purple-red, a small open sea shell and a plain wooden measuring stick. {NOPEOPLE}. {NOWRITE}.", 'T')
S('B15a', "In the shallow, clear water before {RIVER}: {LYDIA}, fully dressed, stands waist-deep in the still water with wet hair and closed eyes, just risen from it, and {SILAS}, stands beside her with his hand under her arm; on the bank several men and women of her household wait. {NOHALO}. Medium-wide view.",
  "She stands still and breathes in deeply, her eyes closed; the others watch." + SHUT + WATER + HOLD + FROZEN, 'T')
S('B15b', "At the open door of a large, well-kept house: {LYDIA}, with both hands held out, urges {PAUL}, {SILAS}, and {TIMOTHY}, to come in. {FOUR}. Warm evening light. Medium view.",
  "She speaks warmly and keeps her hands held out; the three look at one another." + E4 + THEIR + FROZEN, 'T')
S('B16a', "On {PSTREET}: {SLAVEG}, stands in the middle and stares with fixed, wide eyes at something out of the picture, while behind her {OWNERS}, take silver coins from the hand of a rich woman. {FOUR}. {NOWRITE}. Medium view.",
  "She stares without blinking; the men behind her close their hands over the coins." + E4 + SHUT + EYES + FROZEN, 'T')
S('B17a', "On {PSTREET}: {SLAVEG}, follows a few steps behind {PAUL}, and {SILAS}, and points at them with a stretched arm, crying out to the {TOWNSMEN}, who turn their heads. {NOWRITE}. Medium-wide view.",
  "She cries out and keeps her arm stretched toward the two men; the others stay in their places." + THEIR + HOLD + FROZEN, 'T')
S('B18a', "On {PSTREET}: {PAUL}, has turned round, on the right, and looks past {SLAVEG}, on the left, with firm eyes and one hand raised in command; she stands stiff before him. {TWO}: the street behind them is empty. {NOHALO}. Medium view.",
  "He speaks a short command with his hand raised; she stands rigid and stares at him." + E2 + LIPS + EYES + FROZEN, 'T')
S('B18b', "Close view of {SLAVEG}, her face suddenly calm and clear, her eyes awake as if from a long, bad dream, one hand at her cheek. {ONE}. Behind her a plain plastered wall in sunlight.",
  "Her shoulders sink and she breathes out; her eyes grow quiet." + E1 + SHUT + EYES + FROZEN, 'T')
# ===== 16:19-24 seized, beaten, jailed
S('C19a', "On {MARKET}: {OWNERS}, red with anger, drag {PAUL}, and {SILAS}, by their mantles toward the low stone platform; {TOWNSMEN}, crowd round. {NOWRITE}. Medium-wide view.",
  "The two owners pull at the mantles; the two prisoners stand their ground. No one takes a step." + SHUT + FROZEN, 'T')
S('C20a', "On {MARKET}: {MAGIS}, sit on plain chairs on the low platform on the right; before them on the left {OWNERS}, point with stretched arms at {PAUL}, and {SILAS}, who stand between them. Exactly six men. {NOWRITE}. Medium-wide view.",
  "One of the owners speaks and points; the magistrates listen with cold faces." + THEIR + HOLD + FROZEN, 'T')
S('C21a', "Close view of one of the owners, a sleek, clean-shaven man of about forty-five in a saffron-yellow tunic, accusing someone with a scornful face and one pointing finger. {ONE}. Behind him, out of focus, a crowd in the sun.",
  "He speaks scornfully and keeps his finger pointed." + E1 + THEIR + FROZEN, 'T')
S('C22a', "On {MARKET}: a shouting crowd of {TOWNSMEN}, presses forward with raised, empty fists; behind them on the platform {MAGIS}, stand, and one of them stretches out his arm in command. {NOWRITE}. Medium-wide view.",
  "The people shout and shake their fists; each stays in his place." + HOLD + FROZEN, 'T')
S('C22b', "On {MARKET}, seen from behind the crowd: beyond the heads and shoulders of many people the {OFFICERS}, stand with their rods, and between them, half hidden, the bowed heads of {PAUL}, and {SILAS}. No blow is seen, no bare skin, no blood. Medium-wide view.",
  "The two prisoners in the middle stand with bowed heads and only breathe. The rods stay in the arms of the officers; nobody strikes. The crowd, seen from behind, does not move." + HOLD + FROZEN, 'T')
S('C23a', "At dusk in a dark stone gateway: two guards push {PAUL}, and {SILAS}, each {WORN}, in toward {JAILER}, who stands on the right with a ring of big iron keys in his hand. Exactly five men. {GRAVE}. Medium view.",
  "The jailer lifts the ring of keys a little and nods toward the dark inside." + SHUT + HOLD + FROZEN, 'T')
S('C24a', "In {INNER}, by the light of one small lamp: {JAILER}, kneels and presses down the upper beam of the stocks over the ankles of {PAUL}, and {SILAS}, who sit side by side on the straw, each {WORN}. {THREE}. Medium view.",
  "The jailer leans on the wooden beam with both hands; the two others look at him quietly." + E3 + SHUT + FROZEN, 'T')
# ===== 16:25-34 midnight
S('D25a', "Midnight in {INNER}: {PAUL}, and {SILAS}, sit side by side on the straw, {STOCKS}, each {WORN}, their faces lifted, and sing quietly together, one with closed eyes. {TWO}. {NOHALO}. Very low light from a crack in the door. Medium view.",
  "They sing softly together, their faces lifted; their feet stay still in the stocks." + E2 + THEIR + EYES + FROZEN, 'T')
S('D25b', "In a neighbouring dark prison room: five ragged prisoners with chains on their wrists sit on the floor and listen in wonder, their heads turned to the wall; one old man has laid his ear against the stones. {GRAVE}. Exactly five men. Medium-wide view.",
  "They listen without a sound; the old man closes his eyes." + SHUT + HOLD + FROZEN, 'T')
S('D26a', "Night in the vaulted passage of a prison: the floor has cracked, small stones and dust fall from the ceiling, and all along the passage the heavy wooden doors stand wide open. {NOPEOPLE}. Wide view.",
  "Fine dust sinks slowly from the ceiling. The doors stand open and do not move; nobody comes.", 'T')
P('D26b', "Very close view on straw: an open iron cuff with a broken-loose chain, and behind it the two long wooden beams of the stocks, sprung apart. {NOPEOPLE}. Dim, dusty light.", 'T')
S('D27a', "Night, before the wide-open, black doorway of the prison: {JAILER}, just woken, has sunk against the door post and stares into the dark with both empty hands clutched to his head, his face full of horror. {ONE}. No sword, no weapon anywhere. Medium view.",
  "He stares into the dark doorway and breathes heavily; his empty hands stay at his head." + E1 + SHUT + EYES + FROZEN)
S('D28a', "Out of the darkness of an open prison door {PAUL}, {WORN}, calls out with one hand stretched toward us, palm outward. {ONE}. {NOHALO}. Medium-close view.",
  "He calls out urgently and keeps his hand stretched out." + E1 + THEIR + EYES + FROZEN, 'T')
S('D29a', "In {INNER}, by the light of a torch that a servant holds in the doorway: {JAILER}, has fallen on both knees, trembling, before {PAUL}, and {SILAS}, who stand before him with free feet; his hands are empty. {FOUR}. Medium view.",
  "The kneeling man trembles and bows his head; the two men before him look down at him kindly. The torch flame stays the same size." + E4 + SHUT + FROZEN, 'T')
S('D30a', "In the prison yard under the stars: {JAILER}, on the left, lifts his ashen face and both open hands to {PAUL}, and {SILAS}, on the right, and asks. {THREE}. {NOHALO}. Medium view.",
  "He asks with trembling hands; the other two look at him, their lips stay closed." + E3 + THEIR + FROZEN, 'T')
S('D31a', "Close view of {PAUL}, and {SILAS}, side by side by torchlight, answering with great gladness and warmth. {TWO}. {NOHALO}. Behind them only a dark stone wall.",
  "The man on the left speaks warmly; the other nods slightly, his lips closed." + E2 + THEIR + EYES + FROZEN, 'T')
S('D32a', "In {JHOUSE}: {PAUL}, stands and speaks with open hands to {JAILER}, his wife, his old mother, two half-grown sons and two servants, who sit and stand close round him in their night clothes and listen. {SILAS}, stands beside him. {NOHALO}. Medium-wide view.",
  "He speaks warmly; all the others look at him from start to finish." + THEIR + HOLD + FROZEN, 'T')
S('D33a', "At night beside a stone water basin in a yard: {JAILER}, with a wet cloth, carefully washes the shoulder of {SILAS}, who sits on a bench with his torn tunic drawn over his chest; {PAUL}, sits beside him and waits. {THREE}. No blood, no open wound. Lamplight. Medium view.",
  "The jailer holds the cloth gently on the shoulder; no water drips." + E3 + SHUT + FROZEN, 'T')
S('D33b', "In the same yard by lamplight: {PAUL}, pours water from a clay jug that he holds over the bowed head of {JAILER}, who kneels with closed eyes at the stone basin, his hair already wet; his wife and his sons wait beside him with wet hair. {NOHALO}. Medium view.",
  "The pouring is already ending; the kneeling man stays bowed and breathes deeply." + SHUT + HOLD + FROZEN, 'T')
S('D34a', "In {JHOUSE}: at a table with bread, olives and bowls of soup sit {PAUL}, {SILAS}, and {JAILER}, with his wife and his sons, all with happy, tired faces; the jailer hands Silas a piece of bread. Medium-wide view.",
  "They eat and look at one another with quiet joy, lips closed." + HOLD + FROZEN, 'T')
# ===== 16:35-40 released
S('E35a', "Early morning at the prison gate: the {OFFICERS}, bring an order to {JAILER}, who listens with relief. {THREE}. Medium view.",
  "One of the officers speaks shortly; the jailer nods." + E3 + THEIR + FROZEN, 'T')
S('E36a', "In a plain prison yard in morning light: {JAILER}, with a glad face, points to the open gate and speaks to {PAUL}, who sits on a stone bench beside {SILAS}. {THREE}. Medium view.",
  "The jailer speaks gladly and keeps pointing to the gate; the two men look at him, their lips stay closed." + E3 + THEIR + FROZEN, 'T')
S('E37a', "In a plain prison yard: {PAUL}, stands upright with dignity, one finger raised, and speaks firmly to the {OFFICERS}, who look at each other, startled; {SILAS}, stands beside him. {FOUR}. Medium view.",
  "He speaks firmly with his finger raised; the officers glance at each other." + E4 + LIPS + FROZEN, 'T')
S('E37b', "Close view of {PAUL}, bruised and dusty, but with calm, unbending eyes, shaking his head. {ONE}. Behind him a sunlit stone wall.",
  "He speaks shortly and shakes his head once." + E1 + LIPS + EYES + FROZEN, 'T')
S('E38a', "In a bright room with plain plastered walls: {MAGIS}, have jumped up from their chairs, pale with alarm, at the news that is brought to them by {OFFICERS}, who stand before them with bowed heads. {FOUR}. {NOWRITE}. No statues. Medium view.",
  "The two magistrates stare at each other in alarm." + E4 + SHUT + FROZEN, 'T')
S('E39a', "At the open prison gate: {MAGIS}, bow slightly with apologizing, open hands before {PAUL}, and {SILAS}, and point out toward the street. {FOUR}. Medium view.",
  "The magistrates speak with bowed heads; the two others look at them calmly, their lips stay closed." + E4 + THEIR + FROZEN, 'T')
S('E40a', "In the large, plain room of a well-kept house: {PAUL}, and {SILAS}, take leave of about ten men and women of the young church and embrace them; {LYDIA}, and {JAILER}, stand among them. {NOHALO}. Medium-wide view.",
  "They hold one another by the shoulders and look at each other with love." + SHUT + HOLD + FROZEN, 'T')
# ===== 17:1-15 Thessalonica and Berea
P('F01a', "{EMPTY}. A straight, paved Roman road runs through a green plain between far mountains toward {THESS}, small in the distance. {NOWRITE}. Very wide view.", 'T')
S('F02a', "In {TSYN}: {PAUL}, stands at a wooden table with a large, open scroll, whose written side is turned away from us, and explains; {SYNMENG}, sit on the benches and listen, some leaning forward. {NOHALO}. Wide view.",
  "He speaks with one hand on the scroll; the people listen without moving." + THEIR + HOLD + FROZEN, 'T')
S('F03a', "Close view of {PAUL}, one hand flat on an open scroll, the other open before him, speaking with burning conviction. {ONE}. Behind him a plain, whitewashed wall. {NOWRITE}. {NOHALO}.",
  "He speaks with deep conviction; the hand on the scroll does not move." + E1 + LIPS + EYES + FROZEN, 'T')
S('F04a', "In front of a plain synagogue: {PAUL}, and {SILAS}, in the middle of a glad group of bearded Jewish men, clean-shaven Greeks and several well-dressed women with veils, who press their hands. {NOHALO}. Medium-wide view.",
  "The people look at the two men in the middle and nod quietly; all hands stay as they are painted." + SHUT + HOLD + FROZEN, 'T')
S('F05a', "In the shade at the edge of {MARKET}: two bearded men in dark tasselled mantles talk quietly with a knot of idle, rough, clean-shaven ruffians in short tunics and press a few coins into one man's hand. Exactly six men. Medium view.",
  "The hand closes over the coins; the ruffians nod to one another." + SHUT + HOLD + FROZEN, 'T')
S('F05b', "Night in a narrow street: an angry mob with torches beats with fists on the plank door of a plain house. No weapons. {NOWRITE}. Medium-wide view.",
  "Fists beat on the door; the torch flames stay the same size. The door stays shut." + HOLD + FROZEN, 'T')
S('F06a', "By torchlight in front of a public building with plain stone steps: angry men hold Jason, a grey-haired man of about fifty in a dark-green tunic, and two other men by the arms and shout up to three clean-shaven city officials in white cloaks, who stand on the steps. {NOWRITE}. Medium-wide view.",
  "One of the angry men shouts and points at the prisoner; the officials frown." + THEIR + HOLD + FROZEN, 'T')
S('F07a', "Close view of an angry, bearded man of about forty by torchlight, accusing someone with a raised finger. {ONE}. Behind him a dark street with a few points of torchlight, out of focus.",
  "He accuses loudly and keeps his finger raised." + E1 + THEIR + FROZEN, 'T')
S('F08a', "Three clean-shaven city officials in white cloaks stand on plain stone steps by torchlight and whisper to one another with worried faces. {THREE}. {NOWRITE}. Medium view.",
  "They whisper and look down at the crowd, disturbed." + E3 + THEIR + FROZEN, 'T')
P('F09a', "Close view of a leather bag of silver coins, tipped out on a stone table by torchlight, and a clean-shaven man's hand laid flat over them. {HANDS}. Exactly one hand. {NOWRITE}.", 'T')
S('F10a', "Night outside a city: {PAUL}, and {SILAS}, wrapped in their mantles, take hurried leave of three men at a dark roadside and turn to a road that leads to far mountains under the stars. Exactly five people. Wide view.",
  "They look at one another in farewell and nod once; all arms stay as they are painted. The flame stays small." + SHUT + HOLD + FROZEN, 'T')
S('F11a', "In a plain synagogue with whitewashed walls: about ten bearded men and several women with veils bend eagerly over three open scrolls on wooden tables, one following the lines with his finger; {PAUL}, stands beside them and waits, smiling with closed lips. The written sides are turned away from us. {NOHALO}. Medium-wide view.",
  "They read and look at one another with growing joy; each stays in his place." + SHUT + HOLD + FROZEN, 'T')
P('F12a', "In a green mountain town with running water beside the street a large, glad group of men and women, Jews and Greeks, some richly dressed, sits together under plane trees and listens to a man who stands among them, small in the picture. {NOWRITE}. Very wide view.", 'T')
S('F13a', "In a street of a mountain town a few dusty travellers in dark mantles stir up a crowd with raised arms; people begin to shout, others look on in doubt. {NOWRITE}. Medium-wide view.",
  "The men in dark mantles speak hotly; the crowd grows restless on the spot." + THEIR + HOLD + FROZEN, 'T')
S('F14a', "At a small harbour in grey morning light: {PAUL}, stands on the gangplank of a wooden ship with a bag on his shoulder and looks back at {SILAS}, and {TIMOTHY}, who stay on the quay with raised hands. {THREE}: nobody else near. Medium-wide view.",
  "They look at each other in farewell; the two on the quay keep their hands raised." + E3 + SHUT + WATER + FROZEN, 'T')
P('F15a', "Seen from a ship at sea in golden evening light: {ATHENS}. {NOPEOPLE}. {NOWRITE}. Very wide view.", 'T')
# ===== 17:16-34 Athens
S('G16a', "On {ASTREET}: {PAUL}, stands alone, small among the tall statues, and looks from one to the other, deeply troubled. {ONE}. Wide view.",
  "He turns his head slowly from one statue to the next. The statues are solid stone and do not move." + E1 + SHUT + FROZEN, 'T')
S('G16b', "Close view of {PAUL}, his face full of pain and anger held back, one hand clenched in the cloth of his mantle over his heart. {ONE}. Behind him the blurred, pale shapes of statues.",
  "He breathes heavily; the hand clenches harder." + E1 + SHUT + EYES + FROZEN, 'T')
S('G17a', "In the shady colonnade of a market in Athens, plain round columns behind: {PAUL}, talks with one open hand to a potter, a fishwife with a basket, two students and an old soldier, who have stopped to listen. {NOWRITE}. Medium-wide view.",
  "He speaks in a friendly way; the others listen, one scratches his head." + THEIR + HOLD + FROZEN, 'T')
S('G18a', "In the same colonnade: four {PHILOS}, stand round {PAUL}, one smiling mockingly behind his hand to his neighbour, one stroking his beard in thought. Exactly five men. {NOWRITE}. Medium view.",
  "The mocking one whispers to his neighbour; the man in the middle stands calmly and looks at them." + THEIR + HOLD + FROZEN, 'T')
S('G18b', "Close view of two {PHILOS}, one white-bearded, one black-bearded, the first with raised brows saying something to the other. {TWO}. Behind them plain round columns, out of focus.",
  "The white-bearded man speaks with raised brows; the other shrugs slightly, his lips closed." + E2 + THEIR + FROZEN, 'T')
S('G19a', "Up a stony path with worn rock steps {PAUL}, walks among several {PHILOS}, all seen from behind, going up and away from us toward {AREO}. Wide view.",
  "They walk slowly on the spot, all seen from behind; nobody turns round." + FROZEN, 'T')
S('G20a', "On {AREO}: a white-bearded philosopher in a long white cloak, seated on a stone bench, leans forward and invites {PAUL}, who stands before him, to speak, with one open hand. {TWO}. Medium view.",
  "The old man speaks courteously and holds out his open hand; the other listens, his lips stay closed." + E2 + THEIR + FROZEN, 'T')
P('G21a', "In a sunny square in Athens small groups of men in long cloaks stand and sit everywhere on steps and benches, talking and gesturing, with nothing in their hands. {NOWRITE}. Very wide view.", 'T')
S('G22a', "On {AREO}: {PAUL}, stands upright in the middle of a wide circle of about twenty seated {PHILOS}, and begins to speak, one hand held out. {NOHALO}. Wide view.",
  "He speaks with one hand held out; the seated men look at him from start to finish." + THEIR + HOLD + FROZEN, 'T')
P('G23a', "At the edge of a dusty street stands a small, square, weathered altar of plain stone, half overgrown with dry grass, with nothing on it, a faint, worn, unreadable band of old scratches across its front. No statue. {NOPEOPLE}. No readable letters. Medium view.", 'T')
S('G23b', "Close view of {PAUL}, speaking warmly and wide awake, one hand pointing back down toward the city. {ONE}. {AREOBG}. {NOHALO}.",
  "He speaks warmly and keeps his hand pointed." + E1 + LIPS + EYES + FROZEN, 'T')
R(1724, 's01e01a', 'E8'); R(1724, 's01e01a', 'D5')
S('G24b', "On {AREO}: seen from behind, {PAUL}, points across the valley toward the great marble temple on its high rock and slowly shakes his head; several {PHILOS}, turn to look. {NOHALO}. Wide view.",
  "He keeps his arm pointed at the far temple; the others look that way." + SHUT + HOLD + FROZEN, 'T')
R(1725, 's01e01b', 'G4'); R(1725, 's01e01a', 'D9')
R(1726, 's01e03b', 'I3'); R(1726, 's01e03b', 'H2')
S('G27a', "Night on a hilltop: a lone man in a plain cloak, seen from the side, stretches out both hands before him into the darkness like a blind man who feels his way, while close behind him, unnoticed, a soft, golden light lies on his shoulders. {FORMLESS}. {ONE}. No halo, no rays. Medium-wide view.",
  "He feels his way with stretched hands on the spot; the light behind him stays exactly as it is painted." + E1 + SHUT + EYES + FROZEN)
P('G28a', "At first light a mother in a plain brown dress sits in a doorway and holds her sleeping newborn child close against her, her breath and his almost touching. {TWO}. Soft morning light. Close view.")
S('G29a', "In a sculptor's yard a clean-shaven craftsman in a dusty tunic rests his wooden mallet and looks up at a half-finished marble statue of a robed god, whose face is still only rough, blank stone. {ONE}. {NOWRITE}. Medium view.",
  "The craftsman sits, breathes and looks up at the blank stone face, thoughtful; his hands rest. The stone does not move." + E1 + SHUT + FROZEN, 'T')
S('G30a', "Close view of {PAUL}, earnest, both open hands held out to all his listeners. {ONE}. {AREOBG}. {NOHALO}.",
  "He speaks earnestly; his open hands stay where they are." + E1 + LIPS + EYES + FROZEN, 'T')
R(1731, 's08e08a', 'A02b')
S('G31b', "On {AREO}: the seated {PHILOS}, seen from the front, listen: one leans forward in astonishment, one frowns, one has lowered his eyes. {GRAVE}. Exactly five men. Medium view.",
  "They listen; the frowning one slowly lifts his head." + SHUT + EYES + HOLD + FROZEN, 'T')
S('G32a', "On {AREO}: three {PHILOS}, on the left laugh and wave their hands scornfully; on the right two others, serious, come closer to {PAUL}, who stands between them. Exactly six men. Medium-wide view.",
  "One laughs behind his hand; one of the serious men speaks to the man in the middle." + THEIR + HOLD + FROZEN, 'T')
S('G33a', "{PAUL}, goes down the stony path from the hill alone, seen from behind, going down and away from us toward the white city in late, golden light. {ONE}. Wide view.",
  "He walks slowly on the spot, always seen from behind." + E1 + FROZEN, 'T')
S('G34a', "In a small courtyard with a grapevine in evening light: {PAUL}, sits and speaks with Dionysius, a dignified grey-bearded man of about sixty in a long white cloak, Damaris, a woman of about forty-five in a dark-blue dress with a white veil, and three other people, who sit close round him. Exactly six people. {NOHALO}. Medium view.",
  "He speaks quietly; the others listen with glad, serious faces." + THEIR + HOLD + FROZEN, 'T')

NOTES = ["Text: Acts 16 and 17 complete, 74 verses, every word spoken, one beat per verse, cut from the BSB by program (pipeline/author.py). Speakers: N narrator, PA Paul, MM the man of Macedonia, LY Lydia, SG the slave woman, OW the owners, JA the jailer, PS Paul and Silas together, MG the magistrates, MB the accusers in Thessalonica, PH the philosophers.",
 "Still ids: A = 16:1-12, B = 16:13-18, C = 16:19-24, D = 16:25-34, E = 16:35-40, F = 17:1-15, G = 17:16-34, then verse and letter; clips are V-<still id>. Pictures without a clip are held with a slow move at assembly. Tags: T from the text, I inferred, D dramatized.",
 "BORROWED ART (\"reuse\", ids R17<verse><letter>): creation, the nations and the open tomb for Paul's speech in 17:24-31 come from s01e01a, s01e01b, s01e03b and s08e08a; run pipeline/reuse.py before assembly.",
 "New sheets: REF-TIMOTHY (needed in Acts 18-20 and the letters), REF-LYDIA and REF-JAILER-PHILIPPI (this unit only). PAUL is designed by s09e03a (Acts 13-14) and SILAS by s09e03b (Acts 15); their texts are read from those files. Luke, the 'we' from 16:10 to 16:17, is only a man seen from behind (block LUKE): the text does not name him.",
 "16:3 the circumcision is spoken only: packed bags stand for it. 16:6-7 how the Spirit prevented them is not said, so no figure or light is shown. 16:9 the man in the vision is an ordinary Macedonian. 16:16 the slave woman is a grown woman; the spirit is not pictured.",
 "16:22-23 stripped and beaten with rods is spoken as written and shown only from behind the crowd: no blow, no bare skin, no blood. 16:27 is spoken as written, but the sword is not pictured at all: only his horror before the open doors, then Paul's call. Assembly must not add anything to that. 16:33 the washing covers a shoulder with a cloth.",
 "16:15 and 16:33 baptism: Lydia stands in the river, the jailer kneels at a basin at night; the text does not say how it was done, and no practice is argued for. 'Household' shows people of several ages.",
 "17:5 and 17:13 'the Jews': Paul, Silas and Timothy's mother are Jews, and so are many who believe in Thessalonica and Berea (17:4, 17:11-12); accusers and believers are dressed alike.",
 "17:23 the inscription is spoken; the picture shows an altar with a worn, unreadable band and no letters, because no writing may appear in the pictures. 17:18 the two schools are not told apart. Athens stands whole, no ruins; the statues of gods are fully robed.",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "Come Over and Help Us", "Acts 16-17", C, B, VO, NOTES, ["Every spoken word is Scripture: Acts 16–17, complete.", "The imagery is artistic interpretation."], d['style'].replace('Judea and Galilee in the first century, two thousand years ago: where people are described they are Jewish people of that land', 'Asia Minor, Macedonia and Greece in the first century, two thousand years ago: where people are described they are people of that time and land'))
J = json.load(open(f'episodes/{ID}/episode.json')); J['reuse'] = _reuse; json.dump(J, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
have = {r['v'] for r in _reuse} | {(1700 if s['id'][0] in 'FG' else 1600) + int(s['id'][1:3]) for s in J['stills'] if not s['id'].startswith('REF')}; want = {1600 + v for v in range(1, 41)} | {1700 + v for v in range(1, 35)}
assert have == want, (want - have, have - want); print(len(_reuse), 'borrowed pictures; people from there:', 'people of that time' in J['style'])
