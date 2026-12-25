#!/usr/bin/env python3
"""Builds episodes/s07e03g/episode.json (Esther 4-7, selected; a lite unit: 720p clips). Run from the repo root. Needs episodes/s07e03f/episode.json (ESTHER, MORDECAI, XERXES, HAMAN)."""
import sys, re; sys.path.insert(0, 'pipeline')
import author, bsb; from author import *
ID = 's07e03g'; f = L('s07e03f'); a = L('s07e03a')
C = {k: f['characters'][k] for k in ('ESTHER_Q', 'MORDECAI', 'XERXES', 'HAMAN')}
C.update({
 'ZERESH': {"name": "Zeresh, the wife of Haman", "ref": "refs/REF-ZERESH.jpg", "voice": "bf_isabella -1",
  "desc": "Zeresh, the wife of Haman, a stately, hard-faced mature woman of about fifty with light-brown skin, a long, bony face with a pointed chin, a thin mouth, arched, painted brows and cool grey eyes, dark hair with a white streak pinned up high under a small, round, dark-violet cap with a short veil at the back, wearing an ankle-length, long-sleeved, high-necked robe of dark-violet wool with a silver border and a heavy silver necklace"},
 'HATHACH': {"name": "Hathach the eunuch", "ref": "refs/REF-HATHACH.jpg", "voice": "am_eric",
  "desc": "Hathach, a servant of the queen, a tall, plump, soft-featured, beardless man of about forty-five with dark-brown skin, a round, discreet, kindly face, a small mouth and attentive black eyes, a clean-shaven head under a plain, white, folded linen cap, wearing an ankle-length, long-sleeved robe of pale-grey linen with a wide turquoise sash and soft leather shoes"},
})
B = {k: a['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'GRAVE', 'NOBLOOD', 'SHEETBG']}
B.update({k: f["blocks"][k] for k in ["PPAL", "PBG", "KGATE", "GUARDP"]})
B.update({
 "THRONEX": "a high, straight-backed chair of plain, dark, gilded wood on two low steps, with a footstool",
 "QROOM": "the queen's quiet chamber with plain, cream-coloured walls, woven rugs and one low couch",
 "GATEBG": "Behind there is only a high, plain wall of tan brick, out of focus",
 "BANQ": "a private banquet room with ochre and turquoise brick walls, two low couches with cushions, a low table with fruit and golden cups, and soft evening light",
 "POST": "one single, extremely tall, bare, straight wooden post, as high as a palace, standing upright in the ground, without any crossbeam, without a rope and without anything on it",
 "HHOUSE": "the rich house of Haman with plain walls of dark-red plaster, thick rugs and low seats",
 "HBG": "Behind there is only one plain wall of dark-red plaster, out of focus",
 "MORDS": "Mordecai, a Jewish man of about fifty-five, lean, straight-backed and dignified, with warm olive-brown skin, a narrow, intelligent face with a high, lined forehead, a long, straight nose and kind, watchful brown eyes, short, wavy grey hair and a full, neat, grey beard, wearing only a coarse, dark-brown sackcloth robe, his head bare, grey ashes on his hair and forehead",
 "MORDR": "Mordecai, a Jewish man of about fifty-five, lean, straight-backed and dignified, with warm olive-brown skin, a narrow, intelligent face with a high, lined forehead, a long, straight nose and kind, watchful brown eyes, short, wavy grey hair and a full, neat, grey beard, bareheaded, wearing a splendid robe of deep purple wool with very wide, pleated sleeves and a broad golden-yellow border",
 "XNIGHT": "Xerxes king of Persia, a tall, heavy-shouldered man of about thirty-eight with light-brown skin, a long, proud face with a high-bridged, curved nose, heavy-lidded dark eyes and thick arched brows, black hair in rows of tight curls to his neck and a long, square-cut black beard in rows of tight curls, bareheaded, in a plain white linen night robe",
 "SCEPTER": "a long, slender, plain golden scepter with a small round knob",
 "MAIDS": "maidens of the queen, grown women of about thirty in plain, long-sleeved, ankle-length dresses of cream and pale-green linen with hair pinned up",
})
VO = {"ES": C['ESTHER_Q']['voice'], "MO": C['MORDECAI']['voice'], "XE": C['XERXES']['voice'], "HA": C['HAMAN']['voice'], "ZE": C['ZERESH']['voice'], "AT": "am_liam", "HB": "bm_fable"}
n = 0
def say(ch, v, q=None, open_=False):      # q = who speaks inside the double quotation marks (a list: one per quotation); open_ = the quotation was opened in an earlier verse
    global n
    segs = []; inq = open_; i = 0
    for part in re.split('([“”])', bsb.verse('EST', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; i += 1
        elif part.strip():
            assert q or not inq, (ch, v); w = q if not isinstance(q, list) else q[min(i, len(q) - 1)]
            segs.append({"sp": w if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"best{ch}_{v:02d}", "ref": {"book": 'EST', "ch": ch, "v": [v, v]}, "segs": segs})
for x in [(4, 1), (4, 2), (4, 4), (4, 5), (4, 8), (4, 10), (4, 11, 'ES'), (4, 13, 'MO'), (4, 14, 'MO', 1), (4, 15), (4, 16, 'ES'),
          (5, 1), (5, 2), (5, 3, 'XE'), (5, 4, 'ES'), (5, 5, 'XE'), (5, 6, 'XE'), (5, 7, 'ES'), (5, 8, 'ES', 1), (5, 9), (5, 14, 'ZE'),
          (6, 1), (6, 2), (6, 3, ['XE', 'AT']), (6, 4, 'XE'), (6, 5, ['AT', 'XE']), (6, 6, ['XE', 'HA']), (6, 7, 'HA'), (6, 8, 'HA', 1), (6, 10, 'XE'), (6, 11, 'HA'), (6, 12),
          (7, 1), (7, 2, 'XE'), (7, 3, 'ES'), (7, 4, 'ES', 1), (7, 5, 'XE'), (7, 6, 'ES'), (7, 7), (7, 8, 'XE'), (7, 9, ['HB', 'XE']), (7, 10)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people'}
SHUT = " All lips stay closed; nobody smiles."
HLIPS = " Her lips barely part: her mouth never opens wide and no teeth show."
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
for k, r in (('ZERESH', 'REF-ZERESH'), ('HATHACH', 'REF-HATHACH')):
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: Esther 4
M('A01a', "{MORDS}, walks alone down the middle of a street in Susa between tan brick houses, his arms half lifted, crying out in grief; at the edges people stand still and look at him. {NOHALO}. {NOWRITE}. Medium-wide view.", "He takes one slow step and cries out in grief, his arms staying where they are; the people at the edges stand still.")
M('A01b', "Close view of {MORDS}, his eyes full of tears. {ONE}. {GATEBG}. {NOHALO}.", "He breathes heavily; his face does not change." + SHUT, 1)
M('A02a', "{MORDS}, sits on the ground outside {KGATE}, and two {GUARDP}, stand on both sides of the opening and bar the way. {THREE}. {GRAVE}. Wide view.", "", 3)
M('A04a', "In {QROOM}, two {MAIDS}, stand before {ESTHER_Q}, and bring her news; she has risen from the couch, one hand at her heart, distressed. {THREE}. {NOHALO}. Medium-wide view.", "One of the women on the left speaks quietly; the queen stands still, her hand at her heart.", 3)
M('A04b', "{MORDS}, sits on the ground and turns away with raised hand a neatly folded robe of fine blue cloth that a servant woman in a cream dress holds out to him. {TWO}. {GATEBG}. {NOHALO}. Medium view.", "He slowly shakes his head; the woman stands still and holds the robe.", 2)
M('A05a', "{ESTHER_Q}, speaks in a low, urgent voice to {HATHACH}, who bows his head and listens. {TWO}. {PBG}. {NOHALO}. Medium view, from the side.", "Only the queen speaks, quietly; the man listens with closed lips." + HLIPS, 2)
M('A08a', "{MORDS}, on the left holds out a small, rolled, sealed parchment to {HATHACH}, on the right and speaks to him in earnest. {TWO}. {GATEBG}. {NOWRITE}. {NOHALO}. Medium view, from the side.", "Only the man in sackcloth speaks; both hold still, the parchment stays between their hands.", 2)
M('A08b', "Close view: two dark-brown hands in pale-grey sleeves hold a half-opened, blank parchment roll with a broken red wax seal. {HANDS}: exactly two hands. {NOWRITE}.", "")
M('A10a', "{HATHACH}, stands before {ESTHER_Q}, who sits on the edge of a low couch, the rolled parchment in her lap, pale. {TWO}. {PBG}. {NOHALO}. Medium-wide view.", "", 2)
M('A11a', "Close view of {ESTHER_Q}, afraid, speaking quickly and low. {ONE}. {PBG}. {NOHALO}.", "She speaks low and anxiously, her head still." + HLIPS, 1)
M('A11b', "Seen from a dark, wide, empty hall of {PPAL}: far away at the end, small in a pool of light, sits {XERXES}, on {THRONEX}, two {GUARDP}, with spears beside him. {THREE}. {NOWRITE}. Very wide view.", "", 3)
M('A11c', "Close view: {SCEPTER}, lies untouched across the knees of a king in a purple and gold robe, his ringed hand beside it. No face. {NOWRITE}.", "")
M('A13a', "Close view of {MORDS}, speaking gravely, looking straight at someone on the right. {ONE}. {GATEBG}. {NOHALO}.", "He speaks slowly and gravely, his head still." + LIPS, 1)
M('A14a', "{MORDS}, stands upright before {HATHACH}, and lifts one hand toward the palace high above them. {TWO}. {GATEBG}. {NOHALO}. Medium-wide view.", "Only the man in sackcloth speaks; his raised hand stays still.", 2)
M('A14b', "Very close view of the thoughtful face of {ESTHER_Q}, half in shadow, as she hears words that change everything. {ONE}. Dark room behind her. {NOHALO}. The eyes are quite natural, without glow.", "She breathes in slowly; a decision comes into her still face." + SHUT, 1)
M('A15a', "{ESTHER_Q}, stands at a square window opening at dusk with her back half to us and looks out over the roofs of Susa. {ONE}. {NOHALO}. Plain cream wall. Medium view.", "She stands still and looks out; only her breath moves her shoulders.", 1, 'I')
M('A16a', "Jewish men, women and children sit on the floor of a dim, plain room with bowed heads and folded hands, an empty bowl before them. {GRAVE}. {NOWRITE}. Wide view.", "They sit still with bowed heads; one old man slowly rocks a little.")
M('A16b', "{ESTHER_Q}, kneels on the bare floor among three {MAIDS}, all with bowed heads; bread and a jug stand untouched on a table behind them. {FOUR}. {NOHALO}. {GRAVE}. Medium-wide view.", "The four women kneel still with bowed heads." + SHUT, 4)
M('A16c', "Close view of {ESTHER_Q}, her head lifted, calm and resolved, ready to die. {ONE}. {PBG}. {NOHALO}.", "She speaks quietly and firmly, her head still." + HLIPS, 1)
# ===== B: Esther 5
M('B01a', "{ESTHER_Q}, stands alone and small at the entrance of a vast, pillared inner court of {PPAL}. {ONE}. {NOHALO}. Wide view, from behind and from the side.", "She stands quite still; her long robe hangs still.", 1)
M('B01b', "{XERXES}, sits on {THRONEX}, facing us, and looks up from under heavy brows. {ONE}. {PBG}. Medium-wide view.", "He slowly raises his head and looks ahead." + SHUT, 1)
M('B02a', "{XERXES}, on the left leans forward from {THRONEX}, and holds out {SCEPTER}, toward {ESTHER_Q}, on the right, who stands before the steps with lowered eyes. {TWO}. {PBG}. {NOHALO}. Medium-wide view, from the side.", "The king holds the scepter still; the queen stands still before him." + SHUT, 2)
M('B02b', "Close view: the fingertips of a woman's hand from a sleeve of deep blue silk with silver embroidery touch the round golden knob of a long, slender scepter. {HANDS}: exactly one hand. {NOWRITE}.", "", tag='T')
M('B03a', "Close view of {XERXES}, his stern face softened, asking. {ONE}. {PBG}.", "He speaks calmly, his head still." + LIPS, 1)
M('B04a', "Close view of {ESTHER_Q}, answering with quiet dignity. {ONE}. {PBG}. {NOHALO}.", "She speaks calmly, her head still." + HLIPS, 1)
M('B05a', "{HAMAN}, hurries through a hall of {PPAL}, behind a servant in a cream robe, flattered, one hand straightening his robe. {TWO}. Seen from the side, going from left to right. Medium-wide view.", "The two walk on to the right with quick steps.", 2)
M('B06a', "In {BANQ}, {XERXES}, reclines on the left couch with a golden cup, {HAMAN}, on the right couch, and {ESTHER_Q}, sits upright between them. {THREE}. {NOHALO}. Wide view.", "The king turns his cup a little in his hand; the two others sit still." + SHUT, 3)
M('B07a', "{ESTHER_Q}, sits at the banquet and begins to speak, then hesitates, her eyes lowered. {ONE}. {PBG}. {NOHALO}. Medium view.", "She lowers her eyes slowly and holds still." + SHUT, 1)
M('B08a', "Close view: over the rim of his golden cup {HAMAN}, looks from one to another with a proud, satisfied face. {ONE}. {PBG}.", "", 1)
M('B08b', "Close view of {ESTHER_Q}, with a courteous face that hides fear. {ONE}. {PBG}. {NOHALO}.", "She speaks courteously, her head still." + HLIPS, 1)
M('B09a', "{HAMAN}, strides out through {KGATE}, in high spirits, while the men on both sides bow deeply before him. Medium-wide view.", "He walks two slow steps toward us; the bowing men stay bowed.")
M('B09b', "{MORDECAI}, in his own clothes, sits upright and unmoved beside the gate and looks calmly ahead, while the shadow of a standing man falls over him. {ONE}. {GATEBG}. {NOHALO}. Medium view.", "He sits quite still; only his eyes move." + SHUT, 1)
M('B09c', "Close view of {HAMAN}, his joy turned to cold rage, his jaw set hard. {ONE}. {GATEBG}.", "He stands still and breathes hard through his nose; his skin stays exactly as painted." + SHUT, 1)
M('B14a', "In {HHOUSE}, {ZERESH}, sits upright on the left and speaks coolly to {HAMAN}, who sits brooding on the right; two friends in dark-green robes listen behind him. {FOUR}. Medium view.", "Only the woman speaks, coolly, her hands still; the three men listen.", 4)
M('B14b', "Close view of {ZERESH}, with a cold, thin smile, her lips closed, one finger lifted. {ONE}. {HBG}.", "", 1)
M('B14c', "Night. By the light of torches six workmen pull {POST}, upright with long ropes in the yard of a rich house. {NOBLOOD}. Wide view, from below.", "")
# ===== C: Esther 6
M('C01a', "Night. {XNIGHT}, sits awake on the edge of a wide, low bed, his head in his hand. {ONE}. {PBG}. One tiny open clay lamp. Medium-wide view.", "He sits still and rubs his forehead slowly with one hand.", 1)
M('C01b', "A thin old reader in a brown robe sits on the floor and reads aloud from a thick parchment roll by the light of a small open clay lamp. {ONE}. {PBG}. The parchment is turned away from us: no writing is seen. Medium view.", "He reads quietly, only his lips and his eyes move.", 1)
M('C02a', "Painted as something remembered, in dim light: {MORDECAI}, in his own clothes, stands hidden beside a pillar and listens, while two doorkeepers in ochre robes whisper together with dark faces, a dagger half hidden in a sleeve. {THREE}. {NOBLOOD}. {NOHALO}. Medium-wide view.", "Only the two men whisper; the listener beside the pillar does not move.", 3)
M('C03a', "Close view of {XNIGHT}, suddenly wide awake, asking a question. {ONE}. Night, dark plain wall.", "He speaks, his head still." + LIPS, 1)
M('C03b', "Two young attendants in cream robes stand before the king's bed and shake their heads, their open hands empty. {TWO}. {PBG}. Night. Medium view.", "", 2)
M('C04a', "In the grey first light {HAMAN}, stands alone in the wide, empty outer court of {PPAL}, impatient, his hands clasped behind his back. {ONE}. Wide view.", "He stands still and lifts his chin a little." + SHUT, 1)
M('C05a', "A young attendant in a cream robe opens a tall wooden door and beckons to {HAMAN}, who steps forward. {TWO}. {PBG}. Medium view.", "", 2)
M('C06a', "{XERXES}, sits on the left on {THRONEX}, and asks {HAMAN}, who stands before him on the right with folded hands. {TWO}. {PBG}. Medium-wide view, from the side.", "Only the king speaks; the other man stands still and listens.", 2)
M('C06b', "Very close view of {HAMAN}, his eyes lighting up with secret vanity, the corners of his mouth lifting, his lips closed. {ONE}. {PBG}.", "He draws himself up a very little; his lips stay closed.", 1)
M('C07a', "{HAMAN}, stands before the throne and paints a splendid picture with both spread hands, carried away by his own words. {ONE}. {PBG}. Medium view.", "He speaks eagerly; his spread hands stay where they are." + LIPS, 1)
M('C08a', "Painted as an imagined picture with soft, hazy edges: {HAMAN}, himself in a shining purple and gold royal robe on a magnificent white horse with a golden ornament on its head, above a crowd of bowing people. {NOWRITE}. Medium-wide view, from below.", "", tag='I')
M('C10a', "Close view of {XERXES}, decided and cheerful, pointing with his open hand toward the door. {ONE}. {PBG}.", "He speaks firmly, his hand still." + LIPS, 1)
M('C10b', "Close view of {HAMAN}, thunderstruck, all colour gone from his face, his eyes wide. {ONE}. {PBG}.", "He stands frozen; only his eyes move." + SHUT, 1)
M('C11a', "{HAMAN}, on foot, leads a magnificent white horse with a golden ornament on its head by the bridle through a wide street of Susa, and on the horse sits {MORDR}, upright and grave; on both sides crowds of people. {NOHALO}. {NOWRITE}. Wide view, from the side.", "The horse walks slowly one step on; the rider sits still and upright; the people at the sides stand still.")
M('C11b', "Close view of {HAMAN}, walking before the head of a white horse, calling out with a bitter, humiliated face. {ONE}. Tan brick wall behind him, out of focus.", "He calls out, his eyes on the ground.", 1)
M('C11c', "Close view of {MORDR}, on horseback, humble, without triumph. {ONE}. Pale sky behind him. {NOHALO}.", "He sits still and looks ahead." + SHUT, 1)
M('C12a', "{HAMAN}, hurries home close along a wall, his mantle drawn over his head, bent. {ONE}. {GATEBG}. Seen from the side, going from left to right. Medium-wide view.", "He hurries on to the right with short steps.", 1)
# ===== D: Esther 7
M('D01a', "In {BANQ}, by evening, {ESTHER_Q}, stands and receives {XERXES}, and {HAMAN}, who come in. {THREE}. {NOHALO}. Wide view.", "", 3)
M('D02a', "{XERXES}, reclines on a couch, a golden cup in his hand, and turns warmly to {ESTHER_Q}, who sits across from him. {TWO}. {PBG}. {NOHALO}. Medium view, from the side.", "Only the king speaks; the queen sits still and looks at him.", 2)
M('D03a', "{ESTHER_Q}, has sunk to her knees before the couch of {XERXES}, and lifts her folded hands to him. {TWO}. {PBG}. {NOHALO}. Medium view, from the side.", "Only the kneeling queen speaks; the king looks at her, motionless." + HLIPS, 2)
M('D04a', "Close view of {ESTHER_Q}, her voice nearly failing, tears in her eyes. {ONE}. {PBG}. {NOHALO}.", "She speaks with a trembling voice, her head still; her face stays exactly as wet as it is painted." + HLIPS, 1)
M('D04b', "A frightened Jewish family of four sits close together in a dark room and listens toward the door, the mother holding her little daughter tight. {FOUR}. {GRAVE}. Medium view.", "They sit still and listen." + SHUT, 4, 'I')
M('D05a', "{XERXES}, has sprung up from his couch and stands dark and threatening in the lamplight, his cup overturned on the table. {ONE}. {PBG}. Medium view.", "He speaks with suppressed anger, his body still." + LIPS, 1)
M('D06a', "{ESTHER_Q}, stands on the left and points with outstretched arm at {HAMAN}, on the right, who shrinks back on his couch; between them stands {XERXES}. {THREE}. {PBG}. {NOHALO}. Medium-wide view.", "The queen's arm stays outstretched; the man on the couch stares at her; nobody else moves.", 3)
M('D06b', "Close view of {HAMAN}, in naked terror. {ONE}. {PBG}.", "He stares, breathing fast." + SHUT, 1)
M('D07a', "Night. {XERXES}, walks with clenched fists in a dark palace garden among tall cypresses. {ONE}. {NOHALO}. Medium-wide view.", "He stands still, breathing hard, his fists clenched.", 1)
M('D07b', "In the banquet room {HAMAN}, kneels on the floor and begs with raised hands; {ESTHER_Q}, sits upright on her couch and turns her face away. {TWO}. {PBG}. {NOHALO}. Medium view, from the side.", "The kneeling man begs; the queen sits still, her face turned away.", 2)
M('D08a', "Seen from the open doorway: {HAMAN}, has fallen forward with both hands on the foot end of the couch on which {ESTHER_Q}, sits drawn back; in the doorway stands {XERXES}, seen from behind. {THREE}. {PBG}. Medium-wide view.", "", 3)
M('D08b', "Two {GUARDP}, throw a dark cloth over the head of a kneeling man in rich robes. {THREE}. {NOBLOOD}. {PBG}. Medium view.", "", 3)
M('D09a', "Harbonah, an old, thin, beardless servant of the king in a blue robe with a white cap, stands with calm face and points through a square window opening at the night sky. {ONE}. {PBG}. Medium view.", "He speaks calmly; his pointing arm stays still." + LIPS, 1)
M('D09b', "Seen through a square window opening: far off above the dark roofs of Susa {POST}, against the moonlit sky. {NOPEOPLE}. {NOBLOOD}. Wide view.", "", tag='I')
M('D10a', "Dawn over the roofs of Susa; far away, small and black against the red sky, {POST}. {NOPEOPLE}. {NOBLOOD}. Very wide view.", "")
M('D10b', "{XERXES}, stands at a window opening in the first light, his anger gone, tired; behind him, a little apart, stands {ESTHER_Q}. {TWO}. {GRAVE}. {NOHALO}. Medium view.", "The two stand still in the first light." + SHUT, 2)

NOTES = [
 "Text: selected, whole verses of Esther 4 to 7; every word verbatim BSB, one beat per verse. Left out: 4:3, 6-7, 9, 12, 17; 5:10-13; 6:9, 13-14. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, ES Esther, MO Mordecai, XE King Xerxes, HA Haman, ZE Zeresh (5:14 is said by her and all his friends), AT the king's attendants, HB Harbonah.",
 "Still ids: A = chapter 4, B = 5, C = 6, D = 7, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "ESTHER_Q, MORDECAI, XERXES and HAMAN are the sheets of s07e03f. New: REF-ZERESH, REF-HATHACH; their looks are I. Where Mordecai wears sackcloth or the king's robe, and the king his night robe, they are described in words without the sheet (a sheet keeps its costume).",
 "5:14, 7:9-10 the gallows of fifty cubits: one bare, very tall post, seen small and far away. The execution is spoken and not shown in any way; assembly must not add anything to that.",
 "7:8 is spoken as written; Haman is shown fallen with his hands on the end of the couch, Esther drawn back, both dressed and not touching.",
 "Haman's plan against the Jews is told as the text tells it; nothing in the pictures mocks or marks any people.",
]
finish(ID, "For Such a Time as This", "Esther 4-7, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Esther 4 to 7.", "The imagery is artistic interpretation."], f['style'], takes=2)
from collections import Counter
c = Counter(f"best{ {'A': 4, 'B': 5, 'C': 6, 'D': 7}[s['id'][0]] }_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(c) == {b['id'] for b in author._beats}, set(c) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / c[b['id']] <= 24: print('  words per picture', b['id'], w, c[b['id']])
print(sum(c.values()), 'pictures')
