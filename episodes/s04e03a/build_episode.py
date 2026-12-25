#!/usr/bin/env python3
"""Builds episodes/s04e03a/episode.json (Judges 13-15, Samson; a lite unit: 720p clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's04e03a'; g = L('s04e02c'); ph = L('s05e01e')
C = {
 'SAMSON': {"name": "Samson", "ref": "refs/REF-SAMSON.jpg", "voice": "am_onyx 1",
  "desc": "Samson, a young Israelite man of about twenty-five, not a giant but broad, powerful and restless, with warm brown skin, a wide, bold face with a flat, broad nose, thick black eyebrows and bold dark-brown eyes, coal-black hair that has never been cut, all of it plaited tightly back from the forehead into exactly seven thick braids that hang down his back to his belt, and a full, wild, coal-black beard, wearing a knee-length short-sleeved tunic of rust-orange wool with a broad dark leather belt and leather sandals"},
 'MANOAH': {"name": "Manoah, the father of Samson", "ref": "refs/REF-MANOAH.jpg", "voice": "bm_lewis",
  "desc": "Manoah, a small, stooped, anxious Israelite farmer of about fifty-five with weathered olive-brown skin, a thin, honest face with a pointed nose, raised, questioning brows and mild brown eyes, thin grey hair cropped short and a short, thin, grey beard, wearing an ankle-length tunic of plain brown wool with a cord belt and a dark-green wool mantle over one shoulder"},
 'MWIFE': {"name": "the wife of Manoah", "ref": "refs/REF-MANOAH-WIFE.jpg", "voice": "af_heart -1",
  "desc": "the wife of Manoah, a mature Israelite woman of about forty-five with warm olive-brown skin, a calm, broad face with strong cheekbones, fine lines round large, wise dark eyes and dark hair with grey strands pinned up under a sand-coloured linen head scarf, wearing an ankle-length long-sleeved dress of faded violet-brown wool with a woven cream belt"},
 'TIMNITE': {"name": "the woman of Timnah", "ref": "refs/REF-WOMAN-TIMNAH.jpg", "voice": "af_bella",
  "desc": "the Philistine woman of Timnah, an unmistakably mature adult woman of about thirty with light olive skin, a long, elegant face with strong cheekbones, a firm jaw, fine lines at the eyes and dark, heavy-lidded eyes, black hair pinned up high with a plain bronze band, wearing an ankle-length, long-sleeved, high-necked dress of deep-blue and cream striped linen with a red woven belt"},
 'ANGEL': {**g['characters']['STRANGER'], "name": "the stranger", "desc": g['characters']['STRANGER']['desc'].replace('the stranger under the oak', 'the stranger')},
}
B = {k: g['blocks'][k] for k in ['ONE', 'TWO', 'THREE', 'FOUR', 'HANDS', 'NOPEOPLE', 'NOHALO', 'GRAVE', 'HEBREWS', 'HILLS', 'HILLBG', 'VILL', 'NOWRITE', 'EMPTY', 'SHEETBG', 'FORMLESS']}
B.update({k: ph['blocks'][k] for k in ['PHIL', 'PRED']})
B.update({
 "PCIV": "Philistine townspeople, light olive-skinned, clean-shaven men with short black hair and uncovered heads in knee-length tunics of cream and dull-red striped linen",
 "COMP": "young Philistine men, clean-shaven, with short black hair and uncovered heads, in knee-length tunics of striped linen in cream, dull red and dark blue",
 "PFATHER": "the father of the woman, a stout, clean-shaven Philistine man of about sixty with a bald head and a fleshy face, in an ankle-length robe of dark-red striped linen",
 "TIMNAH": "Timnah, a small Philistine town of low, flat-roofed houses of pale mud brick on a low rise among vineyards; no domes, no arches, no columns",
 "VINES": "a wide vineyard with low vines and dry stone walls in a gentle green valley",
 "FHALL": "a low, cool room with plain mud-brick walls, woven mats and low tables with clay jugs, bread and fruit, lit by a few small, flat, open clay lamps; no glass, no chairs",
 "ROOMBG": "Behind there is only one plain, dim mud-brick wall with nothing on it",
 "FIELDBG": "Behind there are only green fields and low hills, far off and out of focus: no buildings",
 "GROCK": "a flat, waist-high grey rock on open ground",
 "LION": "a strong young lion with a short, tawny-brown mane",
 "WHEAT": "wide fields of ripe, golden wheat with sheaves and stacks of cut grain",
 "FOXES": "foxes, slender, long-legged, reddish-brown foxes with bushy tails, unhurt",
 "ETAM": "a high, steep, pale limestone cliff with one dark cave mouth halfway up",
 "JUDAH": "men of Judah, bearded Israelite men with dark hair in knee-length wool tunics of brown, cream and grey, with plain spears held upright, without helmets and without armour",
 "ROPES": "two thick, new, pale-yellow ropes",
 "JAWB": "the long, curved, white jawbone of a donkey with its row of teeth",
 "NOGORE": "No blood, no wounds and no dead bodies anywhere",
 "NIGHT": "It is deep night with a dark blue sky",
})
VO = {"SA": C['SAMSON']['voice'], "MA": C['MANOAH']['voice'], "MW": C['MWIFE']['voice'], "TW": C['TIMNITE']['voice'], "AN": C['ANGEL']['voice'], "CO": "am_liam -1", "PF": "bm_fable -1", "PH": "am_echo -2", "JU": "am_eric", "WI": "am_puck -1"}
n = 0
def say(ch, v, who=None, open_=False):      # words inside the double quotation marks go to who (a list: one speaker per quotation); open_ = the quotation was opened in an earlier verse
    global n
    segs = []; inq = open_; q = 0
    for part in re.split('([“”])', bsb.verse('JDG', ch, v)):
        if part == '“': inq = True
        elif part == '”': inq = False; q += 1
        elif part.strip():
            assert who or not inq, (ch, v); w = who if not isinstance(who, list) else who[min(q, len(who) - 1)]
            segs.append({"sp": w if inq else 'N', "text": part.strip()}); n += len(part.split())
    author._beats.append({"id": f"bjdg{ch}_{v:02d}", "ref": {"book": 'JDG', "ch": ch, "v": [v, v]}, "segs": segs})
import bsb
for x in [(13, 1), (13, 2), (13, 3, 'AN'), (13, 5, 'AN', 1), (13, 6, 'MW'), (13, 8, 'MA'), (13, 9), (13, 10, 'MW'), (13, 11, ['MA', 'AN']), (13, 15, 'MA'), (13, 16, 'AN'), (13, 17, 'MA'), (13, 18, 'AN'), (13, 19), (13, 20), (13, 21), (13, 22, 'MA'), (13, 23, 'MW'), (13, 24), (13, 25),
          (14, 1), (14, 2, 'SA'), (14, 3, ['MA', 'SA']), (14, 4), (14, 5), (14, 6), (14, 8), (14, 9), (14, 10), (14, 12, 'SA'), (14, 13, ['SA', 'CO', 'CO'], 1), (14, 14, 'SA'), (14, 15, 'CO'), (14, 16, ['TW', 'SA', 'SA']), (14, 17), (14, 18, ['CO', 'SA']), (14, 19), (14, 20),
          (15, 1, 'SA'), (15, 2, 'PF'), (15, 3, 'SA'), (15, 4), (15, 5), (15, 6, ['PH', 'WI', 'WI']), (15, 8), (15, 10, ['JU', 'PH']), (15, 11, ['JU', 'SA']), (15, 12, ['JU', 'SA']), (15, 13, 'JU'), (15, 14), (15, 15), (15, 16, 'SA'), (15, 18, 'SA'), (15, 19), (15, 20)]: say(*x)
print(len(author._beats), 'beats', n, 'words')
NUM = {1: 'one person', 2: 'two people', 3: 'three people', 4: 'four people'}
SHUT = " All lips stay closed; nobody smiles."
def M(i, prompt, motion, k=None, tag='T'):      # k people: the count is said to the video model; k=0 nobody
    if motion: motion += (f" Exactly {NUM[k]} from beginning to end; nobody enters the picture." if k else " Nobody enters the picture." if k is None else " No person appears.") + " Nobody turns to look at the viewer." + FROZEN
    S(i, prompt, motion, tag)
for k, r in (('SAMSON', 'REF-SAMSON'), ('MANOAH', 'REF-MANOAH'), ('MWIFE', 'REF-MANOAH-WIFE'), ('TIMNITE', 'REF-WOMAN-TIMNAH')):
    REF(r, "Character reference sheet of {" + k + "}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, in the same clothes both times. The whole head and the feet are in the picture. The hands are empty, the lips are closed. {SHEETBG}.")

# ===== A: Judges 13, the birth of Samson
M('A01a', "A column of {PHIL}, marches along a road past {VILL}, whose people, {HEBREWS}, stand at the roadside with bowed heads. {NOGORE}. Dull, grey light. Wide view.", "")
M('A01b', "Close view: a bronze-shod sandal of a soldier stands on a trampled sheaf of ripe grain; behind it, out of focus, an old farmer in a brown tunic kneels. Low view.", "", tag='I')
M('A02a', "{MANOAH}, and {MWIFE}, sit apart from each other before their small fieldstone house at evening, silent. {TWO}. {GRAVE}. Medium-wide view.", "The two sit still; only the woman slowly lowers her eyes." + SHUT, 2)
M('A02b', "Close view: an empty wooden cradle in the corner of a dim fieldstone room, dust in a narrow beam of light. {NOPEOPLE}.", "", tag='I')
M('A03a', "In an open field, {MWIFE}, has let her basket sink and stands before {ANGEL}, who has come toward her and speaks. {TWO}. {FIELDBG}. {NOHALO}. Clear morning light. Medium-wide view, from the side.", "Only the tall man in the white robe speaks, quietly; the woman listens, motionless." + SHUT, 2)
M('A03b', "Close view of {MWIFE}, startled, one hand at her throat, hope rising in her eyes. {ONE}. {FIELDBG}.", "She breathes in slowly; her eyes stay wide open and natural." + SHUT, 1)
M('A05a', "Close view of {ANGEL}, speaking gravely. {ONE}. {FIELDBG}. {NOHALO}.", "He speaks calmly and slowly, his head still." + LIPS, 1)
M('A05b', "Close view: a plain bronze razor lies unused on a folded linen cloth on a wooden shelf, a cobweb across it. {NOPEOPLE}. {NOWRITE}.", "", tag='I')
M('A06a', "{MWIFE}, out of breath, tells {MANOAH}, who has risen from his work bench, what she has seen, her hands spread before her. {TWO}. {ROOMBG}. Medium view, from the side.", "Only the woman speaks, eagerly, her hands moving a little; the man listens with closed lips.", 2)
M('A06b', "Close view of {MANOAH}, listening with raised brows and open wonder. {ONE}. {ROOMBG}.", "", 1)
M('A08a', "{MANOAH}, kneels alone in the dust behind his house at dusk, his face and both open hands lifted. {ONE}. {NOHALO}. {HILLBG}. Medium-wide view.", "He prays quietly, his lips moving a little; his hands stay where they are.", 1)
M('A08b', "Close view: two big, work-worn hands of a farmer hold a very small, newly sewn child's tunic of cream wool. {HANDS}: exactly two hands. {ROOMBG}.", "", tag='I')
M('A09a', "{MWIFE}, sits alone on a stone at the edge of a wide barley field, and far behind her on the path {ANGEL}, small, comes toward her. {TWO}. {NOHALO}. Wide view.", "", 2)
M('A09b', "Close view of {MWIFE}, turning her head, recognising someone, her lips parted. {ONE}. {FIELDBG}.", "", 1)
M('A10a', "{MWIFE}, runs along a field path from left to right, holding her long dress, her scarf slipping back. {ONE}. {FIELDBG}. Seen from the side. Medium-wide view.", "She runs on toward the right with short, quick steps.", 1)
M('A11a', "{MANOAH}, on the left stands before {ANGEL}, on the right and asks him, looking up at the much taller man; {MWIFE}, stands behind her husband. {THREE}. {FIELDBG}. {NOHALO}. Medium view, from the side.", "Only the small man in the green mantle speaks; the two others stand still." + LIPS, 3)
M('A15a', "{MANOAH}, invites {ANGEL}, eagerly with one hand toward a small white goat kid that stands tied to a post behind him. {TWO}. {NOHALO}. {FIELDBG}. Medium-wide view.", "The small man points to the kid; the tall man stands quite still." + SHUT, 2)
M('A16a', "Close view of {ANGEL}, slowly shaking his head, one open hand raised in calm refusal. {ONE}. {FIELDBG}. {NOHALO}.", "He speaks calmly, his hand still." + LIPS, 1)
M('A16b', "{ANGEL}, points with an outstretched arm upward to the wide, bright sky, and {MANOAH}, looks up at him, without understanding. {TWO}. {FIELDBG}. {NOHALO}. Medium-wide view.", "", 2)
M('A17a', "Close view of {MANOAH}, looking up, puzzled and friendly, asking a question. {ONE}. {FIELDBG}.", "He speaks, his brows lifted, his head still." + LIPS, 1)
M('A18a', "Very close view of the calm face of {ANGEL}, a soft light on it, his eyes deep and clear. {ONE}. The eyes are quite natural, without glow. {NOHALO}. Behind him only a pale, wide sky.", "", 1)
M('A19a', "{MANOAH}, kneels before {GROCK}, and lays a bowl of flour beside a small fire of dry branches that burns on the bare rock; {MWIFE}, stands behind him, and on the far side of the rock stands {ANGEL}. {THREE}. {NOGORE}. {NOHALO}. Low evening light. Medium-wide view.", "The small fire burns low and steady. The three stay where they are." + SHUT, 3)
M('A20a', "One tall, narrow, golden flame rises from {GROCK}, straight up into a dusky sky, and high in the flame, seen from behind and dissolving into the light, rises a tall figure in a long white robe, without wings. {NOHALO}. No one else in the picture. Wide view, from below.", "")
M('A20b', "{MANOAH}, and {MWIFE}, lie side by side facedown on the ground, their foreheads and hands on the earth, before the bright foot of a golden flame on a rock. {TWO}. Medium-wide view.", "The two lie still, their faces to the ground; only their backs move with their breath.", 2)
M('A21a', "{GROCK}, bare and empty in the last light, a thin thread of smoke over it, ash on the stone. {NOPEOPLE}. Medium view.", "")
M('A22a', "Close view of {MANOAH}, on his knees, terrified, his hands in his thin hair, looking at someone on the right. {ONE}. Dusk. {HILLBG}.", "He speaks in fear, his hands still." + LIPS, 1)
M('A23a', "{MWIFE}, kneels before {MANOAH}, and holds both his hands in hers, calm and sure, and speaks to him. {TWO}. Dusk. {HILLBG}. Medium view, from the side.", "Only the woman speaks, quietly; she keeps holding his hands. The man listens.", 2)
M('A23b', "Close view of {MWIFE}, clear-sighted and full of trust, speaking. {ONE}. Dusk. {HILLBG}.", "She speaks calmly, her head still." + LIPS, 1)
M('A24a', "{MWIFE}, radiant and tired, sits on a bed of mats and holds a newborn child wrapped in cream cloth in her arms; {MANOAH}, bends over them. Exactly three, with the child. Soft lamplight. {ROOMBG}. {NOHALO}. Medium view.", "The mother looks down at the child; nobody else moves." + SHUT)
M('A24b', "A sturdy boy of about ten with long black braids down his back, in a short rust-orange tunic, carries a big, heavy stone in both arms across a farm yard, laughing; {MANOAH}, looks after him in surprise. {TWO}. Medium-wide view.", "The boy stands still and holds the stone; the man behind him stands still." + SHUT, 2, 'I')
M('A25a', "{SAMSON}, stands alone on a hill between two villages, a strong wind in the grass around him, and looks to the west with a troubled, awakened face. {ONE}. {NOHALO}. Dramatic sky. Medium-wide view.", "The grass stirs a little; he stands still and looks into the distance." + SHUT, 1)

# ===== B: Judges 14, the wedding at Timnah
M('B01a', "{SAMSON}, strides down a road between vineyards toward {TIMNAH}. {ONE}. Seen from behind. Wide view.", "He walks on slowly toward the town, seen from behind the whole time.", 1)
M('B01b', "At the town well of a Philistine town {TIMNITE}, lifts a clay jar to her shoulder and looks aside; far behind her, small, {SAMSON}, has stopped in the street. {TWO}. Medium-wide view.", "The woman stands still with the jar; the man in the distance stands still." + SHUT, 2)
M('B02a', "{SAMSON}, stands in the doorway of a fieldstone house and speaks to {MANOAH}, and {MWIFE}, who sit at a low table. {THREE}. {ROOMBG}. Medium view.", "Only the young man with the braids speaks; the two old people look at him." + LIPS, 3)
M('B03a', "Close view of {MANOAH}, and {MWIFE}, side by side, dismayed, the father holding up one hand. {TWO}. {ROOMBG}.", "The father shakes his head slowly; the mother sits still." + SHUT, 2)
M('B03b', "Close view of {SAMSON}, stubborn, his chin forward, pointing over his shoulder with his thumb. {ONE}. {ROOMBG}.", "He speaks shortly, his hand still." + LIPS, 1)
M('B04a', "A Philistine camp of plain tents on a hilltop with one watch fire looks down on small, dark Israelite villages in a wide valley at dusk; over all of it a huge, heavy bank of cloud with one bright seam. {NOPEOPLE}. {FORMLESS}. Very wide view.", "")
M('B05a', "{SAMSON}, walks alone on a path between {VINES}, his father and mother far ahead of him on the road, tiny. Seen from behind. Wide view.", "He walks slowly on, seen from behind.")
M('B05b', "{LION}, leaps out from behind a dry stone wall between vines, its jaws open, roaring, straight toward the left. No people. Wide, dynamic view, from the side.", "The lion roars, its mane shaking; its feet stay where they are.", 0)
M('B06a', "{SAMSON}, stands on a path between vines, his feet planted apart, and holds the jaws of {LION}, wide open with his two bare hands, the lion reared up against him. {ONE}. {NOGORE}. Dust. Medium-wide view, from the side.", "Man and lion strain against each other, almost motionless; the braids hang down his back.", 1)
M('B06b', "{SAMSON}, stands breathing hard and looks at his own two open, empty hands in amazement; the vines beside him are trampled. {ONE}. {NOGORE}. No animal. Medium view.", "He breathes hard and looks at his hands." + SHUT, 1)
M('B08a', "{SAMSON}, has left the road and bends down over a dry, bleached lion skeleton with remains of tawny hide among tall grass and thistles; bees hum round it. {ONE}. {NOGORE}. Medium-wide view.", "A few tiny bees circle; the man bends and looks.", 1)
M('B08b', "Very close view: between dry, white ribs hangs a golden honeycomb full of honey, covered with bees. {NOPEOPLE}. {NOGORE}.", "The bees crawl slowly over the comb.", 0)
M('B09a', "{SAMSON}, walks along the road, a piece of golden honeycomb in his cupped hands, and eats, honey in his beard, delighted like a boy. {ONE}. {FIELDBG}. Medium view.", "He chews slowly; the honeycomb stays in his hands.", 1)
M('B09b', "{SAMSON}, holds out a piece of honeycomb to {MANOAH}, and {MWIFE}, who take of it gladly; he looks aside with a secret on his face. {THREE}. {FIELDBG}. Medium view.", "", 3)
M('B10a', "In {FHALL}, {SAMSON}, sits at the head of a long, low table, a clay cup of water before him, and on both sides sit many {COMP}, watching him with sidelong looks. Wide view.", "The men sit still; the small flames of the lamps stay as they are." + SHUT)
M('B12a', "Close view of {SAMSON}, leaning forward with a sly, challenging smile, one finger raised. {ONE}. Warm lamplight from the side. {ROOMBG}.", "He speaks slowly, his finger raised.", 1)
M('B12b', "Close view: neatly folded linen garments and colourful festive robes lie in high stacks on a woven mat. {NOPEOPLE}.", "")
M('B13a', "Several {COMP}, lean over a low table with bread and clay jugs and call out to someone on the left, mocking and sure of themselves. {FHALL}. Medium view.", "One man in the middle speaks and spreads his hands; the others sit still.")
M('B14a', "{SAMSON}, stands at the table, both fists on it, and looks from one to another; the faces of {COMP}, are blank and puzzled. {FHALL}. Medium-wide view.", "Only the man with the braids speaks, slowly; the others sit still." + LIPS)
M('B14b', "Late at night three {COMP}, sit with their heads in their hands round a low table with one small clay lamp, at a loss. {THREE}. {ROOMBG}. Medium view.", "", 3)
M('B15a', "In a dark, narrow lane at night three {COMP}, have closed in on {TIMNITE}, who stands with her back against a mud-brick wall, frightened; one man holds a burning torch. Nobody touches her. {FOUR}. Medium view.", "Only the man with the torch speaks, quietly; the woman does not move. The flame stays the same size.", 4)
M('B15b', "Close view of {TIMNITE}, terror in her eyes, the light of a torch on one side of her face. {ONE}. Dark, plain mud-brick wall behind her.", "", 1)
M('B16a', "{TIMNITE}, kneels weeping on a mat, her hands before her face, and {SAMSON}, sits beside her, helpless, one hand half raised. {TWO}. Both fully dressed. {ROOMBG}. Medium view.", "The woman's shoulders shake a very little; the man looks at her." + SHUT, 2)
M('B16b', "Close view of {SAMSON}, turning his face away, annoyed, his brows drawn together. {ONE}. {ROOMBG}. Lamplight.", "", 1)
M('B17a', "{SAMSON}, sits with bowed head, worn down, and speaks with half-closed eyes, while {TIMNITE}, sits close behind his shoulder and listens, tears still on her cheeks. {TWO}. Both fully dressed. {ROOMBG}. Medium view.", "Only the man speaks, tired; the woman listens, motionless.", 2)
M('B17b', "{TIMNITE}, whispers in a doorway at dusk to two {COMP}, who bend their heads to her. {THREE}. {ROOMBG}. Medium view.", "Only the woman whispers; the two men listen.", 3)
M('B18a', "Before sunset, in {FHALL}: a group of {COMP}, stand in a row with folded arms, triumphant, before {SAMSON}, who has half risen from the table on the right. Medium-wide view, from the side.", "One man in front speaks; the others stand with folded arms.")
M('B18b', "Close view of {SAMSON}, who understands; the laughter is gone from his face, his eyes burn with anger. {ONE}. The eyes are quite natural, without glow. {ROOMBG}.", "He speaks low and bitterly, his head still." + LIPS, 1)
M('B19a', "{SAMSON}, storms alone along a coast road at night toward the far lights of a Philistine city by the sea, his braids flying, storm clouds above. {ONE}. Seen from behind. Wide view.", "He strides on toward the city, seen from behind the whole time.", 1)
M('B19b', "Close view: a big heap of linen garments and striped robes is thrown down on a floor before the feet of several men. No faces. {NOGORE}.", "")
M('B19c', "{SAMSON}, comes up to his father's fieldstone house at dawn, his fists clenched, his face dark with anger; {MANOAH}, stands in the doorway. {TWO}. Medium-wide view.", "", 2)
M('B20a', "{PFATHER}, lays the hand of {TIMNITE}, into the hand of a clean-shaven young Philistine man in a dark-blue striped tunic; she looks at the ground. {THREE}. {ROOMBG}. {GRAVE}. Medium view.", "The three stand still; the woman looks at the ground." + SHUT, 3)

# ===== C: Judges 15, foxes, ropes and a jawbone
M('C01a', "{SAMSON}, comes along a road through {WHEAT}, a young goat across his shoulders, in good spirits. {ONE}. Bright summer light. Medium-wide view.", "He walks slowly toward us; the kid on his shoulders lies still.", 1)
M('C01b', "{PFATHER}, stands with spread arms in the doorway of a mud-brick house and blocks the way of {SAMSON}, who stands before him with a young goat under his arm. {TWO}. Medium view, from the side.", "The stout man shakes his head; the other stands still." + SHUT, 2)
M('C02a', "Close view of {PFATHER}, sweating, with a nervous, placating look, both hands raised. {ONE}. {ROOMBG}.", "He speaks quickly and nervously, his hands still." + LIPS, 1)
M('C02b', "Close view of {SAMSON}, stunned, the young goat forgotten under his arm. {ONE}. {FIELDBG}.", "", 1)
M('C03a', "Close view of {SAMSON}, cold with anger, looking down at someone. {ONE}. Bright, hard light. {FIELDBG}.", "He speaks low, his head still." + LIPS, 1)
M('C04a', "A great many {FOXES}, tied loosely in pairs by cords, crowd together in a shallow, walled sheep pen at dusk, and {SAMSON}, stands among them. {ONE}. Wide view.", "")
M('C04b', "Close view: two strong hands tie a dry wooden torch, not burning, with cord between the bushy tails of two foxes, which stand still with their backs to each other. {HANDS}: exactly two hands.", "")
M('C05a', "{NIGHT}. From very high above: dozens of small, bright points of fire race in zigzag lines through wide, dark grain fields and leave glowing trails. No animals can be made out. Very wide view.", "")
M('C05b', "{NIGHT}. {WHEAT}, burn in a long, high wall of flame, sparks and heavy smoke above it. {NOPEOPLE}. No animals. Wide view.", "The flames burn on and stay the same height; the smoke drifts slowly.", 0)
M('C05c', "{NIGHT}. Old olive trees and rows of vines stand black against a wall of orange fire. {NOPEOPLE}. Medium-wide view.", "")
M('C06a', "In the grey morning {PCIV}, stand in a wide, black, burnt field, furious, and question a frightened farmhand, who points toward the hills. {NOGORE}. Medium-wide view.", "The farmhand points; the others stand still.")
M('C06b', "Dusk. Far away, behind the dark silhouettes of a crowd of men with torches, seen from behind, one house in a small town burns. No victims are seen. {NOGORE}. Very wide view.", "")
M('C08a', "Against a dusty red sky {SAMSON}, seen from behind and dark against the light, stands on the crest of a hill, his hands empty, and far below him a crowd of small, dark figures with spears flees down the slope. {NOGORE}. No fighting. Wide view.", "The man in front stands still, seen from behind; the small figures far below run on, away from us.")
M('C08b', "{ETAM}. {SAMSON}, small, sits alone in the cave mouth, his arms round his knees. {ONE}. Wide view.", "", 1)
M('C10a', "Three {JUDAH}, stand anxiously before two {PHIL}, whose long column fills the road behind them. {NOGORE}. Medium-wide view, from the side.", "One bearded man speaks with open hands; the soldiers stand still.")
M('C11a', "{ETAM}. Below it a huge crowd of {JUDAH}, thousands of them, climbs up the slope toward the cave, seen from behind. Very wide view.", "")
M('C11b', "Before the cave mouth stand three {JUDAH}, reproachful, and across from them {SAMSON}, sits on a rock and answers with a shrug. {FOUR}. Medium view, from the side.", "Only the man in the middle of the three speaks; the man with the braids lifts his shoulders a little.", 4)
M('C12a', "Close view of {SAMSON}, looking up from under his brows, serious and quiet, asking for an oath. {ONE}. Behind him only pale rock.", "He speaks quietly, his head still." + LIPS, 1)
M('C13a', "Close view: {ROPES}, are wound tightly round two strong, crossed wrists by the hands of other men. {HANDS}. {NOGORE}.", "")
M('C13b', "{SAMSON}, his arms bound tightly to his body with {ROPES}, walks upright down a rocky path between two rows of {JUDAH}, who do not look at him. {GRAVE}. Wide view.", "He walks slowly on; the men beside him stand still with lowered eyes." + SHUT)
M('C14a', "Seen from behind the bound {SAMSON}: a great crowd of {PHIL}, rushes shouting toward him across an open plain, spears raised. {NOGORE}. Wide view.", "The soldiers in the distance shout and shake their spears; the man in front stands still, seen from behind.")
M('C14b', "{SAMSON}, throws his arms apart with all his strength, his face lifted, and round his wrists burnt, blackened strands of rope fall to pieces like charred flax. {ONE}. {NOGORE}. Dusty light. Medium view.", "The black strands fall away; his arms stay spread.", 1)
M('C15a', "Close view: a strong hand grips {JAWB}, that lies in the dust among stones. {HANDS}: exactly one hand. {NOGORE}.", "The hand closes round the bone and holds still.", 0)
M('C15b', "{SAMSON}, stands with planted feet, {JAWB}, raised in his right hand, in a whirl of dust, and before him dark, blurred shapes of soldiers with feather crowns recoil in fear. {NOGORE}. Medium-wide view, from below.", "The man in front stands still with raised arm and does not strike; the soldiers crouch and hold still. The bone stays the same size and shape.")
M('C15c', "An empty, wide, dusty field in evening light, strewn with round bronze shields, spears and feather crowns, thrown into heaps. {NOPEOPLE}. {NOGORE}. Very wide view.", "")
M('C16a', "{SAMSON}, stands alone on a rocky rise before a red evening sky, {JAWB}, in his lowered hand, and calls out over the plain. {ONE}. {NOGORE}. Wide view, from below.", "He calls out, his chest heaving; his arm stays lowered.", 1)
M('C18a', "{SAMSON}, has sunk to his knees on cracked, dry ground, his lips parched, his empty hands lifted to a burning white sky. {ONE}. {NOHALO}. Medium view.", "He prays hoarsely; his hands tremble a very little.", 1)
M('C19a', "Clear water springs up out of a hollow in dry, pale rock and fills it, glittering, with cracked earth all around. {NOPEOPLE}. Close view.", "The water wells up quietly in the hollow.", 0)
M('C19b', "{SAMSON}, lies on his chest at a small spring in a rock hollow and drinks from his cupped hands, water in his black beard, life coming back into his face. {ONE}. Medium view.", "He holds his cupped hands at his mouth and drinks slowly.", 1)
M('C20a', "{SAMSON}, somewhat older, sits on a stone under a tree before a village, and {HEBREWS}, stand before him and lay a dispute before him; on a far ridge stand small Philistine tents. {NOHALO}. Wide view.", "The man with the braids listens; one man before him speaks quietly." + SHUT)

NOTES = [
 "Text: selected, whole verses of Judges 13 to 15; every word verbatim BSB, one beat per verse. Left out: 13:4, 7, 12-14; 14:7, 11; 15:7, 9, 17. Nothing is summed up. Lite unit (art_mode), clips at 720p.",
 "Speakers: N narrator, AN the angel of the LORD, MA Manoah (also 14:3, said by father and mother), MW his wife, SA Samson, TW the woman of Timnah, CO the companions and men of the city, PF her father, PH the Philistines, WI those who answer in 15:6, JU the men of Judah.",
 "Still ids: A = chapter 13, B = 14, C = 15, then verse and letter. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-SAMSON (uncut hair in seven braids, from 13:5 and 16:13; the rest of his looks is I), REF-MANOAH, REF-MANOAH-WIFE, REF-WOMAN-TIMNAH (the text names neither woman; both are painted as mature adults). The angel is the sheet of s04e02c (Judges 6), dressed so that Manoah can take him for a man (13:16).",
 "13:20 the angel ascends in the flame, seen from behind, without wings. 13:19 the goat is only named; its offering is not shown.",
 "Violence is spoken and not shown: 14:19 only the clothes, 15:6 a far house on fire without victims, 15:8 and 15 silhouettes, recoiling shapes, empty shields. 15:4-5 the foxes are painted unhurt, the burning torches only as far points of light.",
 "At his wedding Samson has water before him: whether he kept away from wine there is not said (13:4 binds his mother; 14:10 only says he prepared a feast), so nobody is shown drinking wine (I). That he touched a dead body (14:9) is spoken as written and not commented.",
]
finish(ID, "Out of the Strong", "Judges 13-15, selected verses", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Judges 13 to 15.", "The imagery is artistic interpretation."], g['style'], takes=2)
from collections import Counter
k = Counter(f"bjdg{ {'A': 13, 'B': 14, 'C': 15}[s['id'][0]] }_{s['id'][1:3]}" for s in author._stills if s['tag'] != 'REF'); assert set(k) == {b['id'] for b in author._beats}, set(k) ^ {b['id'] for b in author._beats}
for b in author._beats:
    w = sum(len(s['text'].split()) for s in b['segs'])
    if not 8 <= w / k[b['id']] <= 30: print('  words per picture', b['id'], w, k[b['id']])
