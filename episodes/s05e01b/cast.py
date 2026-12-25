"""Characters and blocks shared with s05e01a (copied from its episode file by program) and the ones derived from them here."""
import json
PHX = json.load(open('episodes/s03e01e/episode.json'))['characters']['PHARAOH_X']
PENDING = {k: {"name": k, "ref": "refs/PENDING.jpg", "desc": k + " (pending: designed by s05e01a)"} for k in ('ELI', 'HOPHNI', 'PHINEHAS', 'SAMUEL_Y')}
def CAST(a):
    c = {'PHARAOH_X': PHX}
    if a is None: c.update(PENDING); return c
    raise SystemExit('fill in')
SHEETS2 = []
def BLOCKS2(a):
    b = {
 'BGPEOPLE': "Israelite villagers, the men bearded, in simple knee-length or ankle-length tunics of undyed cream, brown and grey wool, the women with wool head shawls",
 'SAMUELMAN': "Samuel grown into a young man of about twenty, the same person as on the attached sheet but taller and broad-shouldered, with long, uncut black hair falling past his shoulders and a first short black beard, wearing an ankle-length robe of cream wool with a brown leather belt",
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
 'HOLY': 'PENDING', 'HOUSE': 'PENDING',
    }
    if a is not None: raise SystemExit('fill in HOLY and HOUSE')
    return b
