"""Characters and blocks shared with s05e01a (copied from its episode file by program) and the ones derived from them here."""
import json
PHX = json.load(open('episodes/s03e01e/episode.json'))['characters']['PHARAOH_X']
SAMUEL_Y = {"name": "the boy Samuel", "ref": "refs/REF-SAMUEL-YOUTH.jpg", "voice": "af_nova 1",
  "desc": "Samuel, a slim, serious boy of about twelve with warm olive-brown skin, a heart-shaped face with a small straight nose and large, clear, deep dark-brown eyes, and thick, straight dark eyebrows, unmistakably a boy, his long uncut dark-brown hair drawn back tightly from his forehead and ears into one single thick braid that hangs down behind his back, wearing a plain white linen ephod, a simple sleeveless over-garment that ends above his knees, tied with a white linen sash, over a long-sleeved boy's tunic of soft blue wool that ends at his knees, with bare shins and bare feet"}
SAMUEL_M = {"name": "Samuel", "ref": "refs/REF-SAMUEL-MAN.jpg", "voice": "am_adam",
  "desc": "Samuel as a grown man of about thirty, tall, spare and broad-shouldered, with warm olive-brown skin, a long, strong face with a small straight nose, a firm jaw and large, clear, deep dark-brown eyes, very long, uncut dark-brown hair drawn back tightly from his forehead into one single thick braid that hangs down his back to his waist, and a long, full, untrimmed dark-brown beard to the middle of his chest, wearing an ankle-length long-sleeved tunic of undyed cream linen with a plain leather belt, a long dark-blue wool robe open at the front with a broad cream-and-brown woven hem, and simple leather sandals"}
def CAST(a):
    c = {'PHARAOH_X': PHX, 'SAMUEL_Y': SAMUEL_Y, 'SAMUEL_M': SAMUEL_M}
    for k in ('ELI', 'ELI_OLD', 'SAMUEL_B', 'HOPHNI', 'PHINEHAS'): c[k] = a['characters'][k]
    c['SAMUEL'] = json.load(open('episodes/s05e01c/episode.json'))['characters']['SAMUEL']   # Samuel at fifty, designed by s05e01c
    return c
SHEETS2 = [{"id": "REF-SAMUEL-YOUTH", "verses": "ref", "tag": "REF", "refs": ["SAMUEL_B"], "prompt": "Character reference sheet of {SAMUEL_Y}: a full-body front view standing and a head-and-shoulders portrait, side by side, calm, serious expression, plain warm-grey background. One person only, shown twice. He is the same boy as in the attached portrait three years later: taller and longer-limbed, about twelve, a sturdy country boy with a clearly boyish face, a squarer jaw, a broader nose and big hands and feet. No loose hair anywhere: from the front his hair looks short and swept back, and only the end of the braid shows behind his shoulder. The tunic is short, not a dress. Empty hands. {SHEETBG}. The skin is the same warm olive-brown in both views."},
 {"id": "REF-SAMUEL-MAN", "verses": "ref", "tag": "REF", "refs": ["SAMUEL"], "prompt": "Character reference sheet of {SAMUEL_M}: a full-body front view standing and a head-and-shoulders portrait, side by side, calm, grave expression, plain warm-grey background. One person only, shown twice. He is the man of the attached portrait twenty years younger, a mature man of thirty with the same long, grave face and high cheekbones and no grey in his hair or beard. His hair is not loose: it is braided back in one thick braid, which lies forward over one shoulder in the portrait. Empty hands. {SHEETBG}. The skin is the same warm brown in both views."}]
def BLOCKS2(a):
    b = {
 'BGPEOPLE': "Israelite villagers, the men bearded, in simple knee-length or ankle-length tunics of undyed cream, brown and grey wool, the women with wool head shawls",
 'PMAN1': "Philistine man, clean-shaven, with white hair and a deeply lined face, in an ankle-length robe of dull blue wool with a fringed hem",
 'EGYPTIANS': "Egyptian men and women with reddish-brown skin, the men clean-shaven, all fully dressed in long white linen tunics",
 'NOWRITE': "No writing, no hieroglyphs, no signs and no pictures on anything",
 'PCOMMANDER': "a Philistine commander, a broad, clean-shaven man of about fifty in a tall headdress of upright stiff reddish feathers with a wide bronze band, a stiff leather breastplate over a deep-red tunic with a tasselled hem, and a dark-blue cloak",
 'ELISLEEVES': "long sleeves of white linen",
 'PHWIFEP': "the wife of Phinehas, a mature adult woman of about thirty-two, heavily pregnant, with warm brown skin, strong cheekbones, a firm jaw, dark brown eyes, thick black eyebrows and long black hair pinned up under a dark-green wool head shawl, wearing a long, loose, long-sleeved dress of thick cream wool with a narrow dark-green border, closed to the neck",
 'WOMAN1': "a sturdy Israelite midwife of about fifty with a kind, lined face, in a brown wool dress and a grey head shawl",
 'WOMAN2': "a thin old Israelite woman with a deeply wrinkled face, in a dull-blue wool dress and a cream head shawl",
 'ISR2': "bearded Israelite men in knee-length belted tunics of brown, cream and grey wool with cloth head wraps and empty hands",
 'ELIROOM2': "a small, bare room with plain mud-plastered walls and a low wooden bed with wool blankets, lit by pale morning light from the doorway",
 'DIVINERS2': "Philistine priests, clean-shaven men in long, straight robes of dark purple-brown wool with fringed hems and low round felt caps",
 'DIVINERS2C': "Two priests in dark purple-brown robes and low round felt caps direct them with anxious gestures",
 'DIVINER1': "an old Philistine priest, a clean-shaven man of about seventy with a deeply lined, hollow-cheeked face and white eyebrows, in a long, straight robe of dark purple-brown wool with a fringed hem and a low round felt cap",
 'TUMORS': "exactly five smooth, plain, rounded lumps of solid gold, each the size of a fig and shaped like a simple swelling, laid side by side in one single straight row with a clear gap between each and the next: five in all and no more",
 'RATS': "exactly five small figures of rats made of solid gold, each as long as a finger, with a pointed nose and a thin tail, set side by side in one single straight row with a clear gap between each and the next: five in all and no more",
 'SMITH': "a Philistine goldsmith, a clean-shaven man of about sixty with grey hair and strong hands, in a brown-red tunic with a leather apron",
 'CARPENTER': "a Philistine carpenter, a clean-shaven man of about forty with short dark hair, in a knee-length ochre tunic with a leather belt",
 'COWS2': "two reddish-brown milk cows with short curved horns and full udders",
 'NOARK': "There is no golden chest anywhere in the picture",
 'FARHILLS': "a line of low, rounded green and grey limestone hills in the distance",
 'RULERSB': "five men seen from behind walking side by side, the five rulers of the Philistines, with short hair, plain gold bands round their heads and ankle-length robes with fringed hems, one crimson, one deep blue, one ochre-yellow, one dark green and one cream",
 'BSHELDER': "an old man of Beth-shemesh, an Israelite with warm brown skin, a long grey beard and a brown wool mantle drawn over his head",
 'HOLY': "inside the sanctuary tent at Shiloh: straight, flat walls of tall, smooth, upright wooden boards covered with gold and a hanging curtain woven in blue, purple and scarlet; dim and quiet, no statues, no pictures",
 'HOUSE': "the sanctuary at Shiloh: one long, high tent covered with dark red-brown hides, its entrance framed by two tall squared wooden doorposts with a hanging curtain woven in blue, purple and scarlet",
 'NIGHTELI': "In the night the old man wears only a long, plain white linen robe without a sash, and his head is bare, with thin white hair",
 'INSIDE': "inside the sanctuary tent at Shiloh: straight, flat walls of tall, smooth, upright wooden boards covered with gold, a hanging curtain woven in blue, purple and scarlet, and one golden lampstand shaped like a tree, with seven curved branches that end side by side in one straight row, each with one small oil flame; dim and quiet, no reeds, no straw, no statues, no pictures",
 'ALTARC': "The altar: a large, square, plain altar covered with dull bronze, chest high, with a small horn at each of its four corners",
    }
    return b
