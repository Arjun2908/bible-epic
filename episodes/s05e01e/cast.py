"""Characters and blocks of s05e01e (1 Samuel 13-14)."""
import json
P = json.load(open('episodes/s05e01c/episode.json'))
C = {k: P['characters'][k] for k in ('SAMUEL_OLD', 'ARK')}
C['SAUL'] = dict(P['characters']['SAUL'], name='King Saul', voice='bm_lewis')
def ch(name, ref, voice, desc): return dict(name=name, ref=f'refs/REF-{ref}.jpg', voice=voice, desc=desc)
C['JONATHAN'] = ch('Jonathan', 'JONATHAN', 'am_puck -1', "Jonathan, the son of King Saul, a tall, athletic Israelite man of about twenty-eight with warm olive-brown skin, an open, fearless, warm-hearted face with a straight nose, thick dark brows and bright dark brown eyes, thick wavy black hair to the nape and a short, close-trimmed black beard, wearing a knee-length short-sleeved tunic of deep green wool with a narrow ochre-gold woven border, a sleeveless corselet of plain brown leather over it, a wide brown leather belt with a short sword in a plain leather scabbard at his left hip, and leather sandals laced to the shin")
C['BEARER'] = ch("Jonathan's armor-bearer", 'ARMOR-BEARER', 'am_liam', "Jonathan's armor-bearer, a wiry, sure-footed Israelite man of about twenty-two, a little shorter than Jonathan, with deep brown skin, a round, honest face with wide-set steady brown eyes and a thin first beard, and a mop of tight dark-brown curls, wearing a knee-length short-sleeved tunic of faded rust-orange wool with a rope belt, a plain round shield of brown leather over wood slung on his back by a strap, and worn leather sandals")
C['AHIJAH'] = ch('Ahijah the priest', 'AHIJAH', 'am_adam', "Ahijah the priest, a slender Israelite man of about forty with light-brown skin, a long, narrow, careful face with hollow cheeks and heavy-lidded dark eyes, and a long, straight black beard, wearing an ankle-length long-sleeved robe of white linen, over it a white linen ephod, a plain sleeveless knee-length over-garment tied at the waist with a white linen sash, and a plain wrapped white linen cap")
C['ABNER'] = ch('Abner', 'ABNER', 'am_onyx', "Abner, the commander of Saul's army, a thickset, powerful Israelite man of about forty-five with weathered brown skin, a broad, blunt face with a flat, once-broken nose and hard, watchful dark eyes, short-cropped black hair greying at the temples and a short, square black beard, wearing a knee-length tunic of dark grey wool, a corselet of thick black leather, a wide leather belt, a heavy dark-brown wool cloak and leather sandals laced to the shin")
C['MERAB'] = ch('Merab', 'MERAB', '', "Merab, King Saul's elder daughter, a tall, stately, unmistakably mature adult woman of about thirty-two with warm olive-brown skin, a long oval face with strong cheekbones, a straight nose, a firm jaw and calm dark eyes with fine lines at their corners, black hair pinned up under a cream linen head shawl, wearing an ankle-length long-sleeved dress of dark plum-purple wool closed to the neck, with a woven gold-coloured sash")
C['MICHAL'] = ch('Michal', 'MICHAL', 'af_bella', "Michal, King Saul's younger daughter, an unmistakably mature adult woman of about thirty with warm olive-brown skin, a square, lively face with strong cheekbones, a firm chin, thick dark brows, a proud mouth and quick, bright dark brown eyes with fine lines at their corners, dark-brown hair pinned up under a saffron-yellow linen head shawl, wearing an ankle-length long-sleeved dress of deep teal-green wool closed to the neck, with a red woven sash")

B = {k: P['blocks'][k] for k in ('HANDS', 'EMPTY', 'SHEETBG', 'NOHALO', 'ONE', 'TWO', 'THREEP', 'OPENBG', 'NOBLOOD', 'IMAGINED', 'HILLBG', 'PHIL', 'RULERS', 'PEOPLE', 'STAFF', 'NOLIGHTFIG', 'CHARIOT', 'SILVER')}
B.update(
 TROOPS="Israelite farmers called up as soldiers, grown bearded men with warm brown skin and curly dark hair, in plain knee-length wool tunics of undyed cream, brown and grey, carrying only wooden clubs, slings and farm tools, with no swords, no spears, no armour, no helmets and no shields",
 MEN="grown bearded Israelite men with warm brown skin and curly dark hair, in plain knee-length wool tunics of undyed cream, brown and grey, with empty hands and no weapons",
 GILGAL="the wide, flat, dry plain of the Jordan valley at Gilgal, with a low ring of rough waist-high field stones standing on the ground and hazy brown mountains far behind",
 GILBG="Behind there is only the flat dry plain and hazy brown mountains: no tents, no walls, no buildings, no animals",
 ALTAR="a low, square altar of rough unhewn field stones",
 HILLS="the bare, rolling limestone hill country of Benjamin, with dry grass, thorn bushes and scattered oaks",
 MICHMASH="the Philistine camp on a broad, bare limestone ridge: rows of plain low tents of undyed cloth, cooking fires and parked chariots",
 PASS="a deep, narrow, dry gorge between two steep cliffs of pale, broken limestone that face each other, one on each side",
 ROCKBG="Behind there is only pale broken rock and sky: no tents, no walls, no buildings, no animals",
 OUTPOST="a small Philistine outpost, a low breastwork of rough stones on the very edge of the clifftop",
 PRED="Philistine soldiers, clean-shaven men with tall, stiff headdresses of upright reddish-brown feathers held by a bronze band, short-sleeved knee-length tunics of dull red and grey and leather corselets",
 POMTREE="one old, wide pomegranate tree with dark-green leaves and round red fruit",
 POMBG="Behind there is only the pomegranate tree and bare hillside: no tents, no walls, no buildings, no animals",
 FOREST="an old oak wood on a rocky hillside, with thick grey trunks, dry leaves and warm shafts of afternoon light",
 FORBG="Behind there are only oak trunks and leaves: no tents, no buildings, no animals",
 COMB="a piece of golden-brown wild honeycomb with dark amber honey seeping out of its cells",
 JSTAFF="a plain, straight wooden staff as long as he is tall, its ends cut off plain, with no crook and no blade",
 BIGSTONE="one large, flat-topped, rough grey boulder, waist high and as long as a man",
 NIGHT="Night, dark sky with a few small stars, lit by the warm light of small fires on the ground and a few wooden torches",
 LOTS="two small, smooth, plain stones, one pale and one dark, with no marks on them",
 FORGE="a small smith's workshop with rough stone walls and a stone hearth",
 TALLS="Saul is a head taller than everyone else and the only man with a gold circlet and a red mantle",
 NOWEAP="No swords, no spears and no blades anywhere in the picture",
 STONEHALL="a plain hall with walls of rough field stone and a ceiling of wooden beams, lit by daylight from an open door; bare walls with nothing on them",
 KING1="an unnamed king with a long braided black beard, a tall rounded felt cap and a fringed robe of dark blue and red wool",
 MOAB="Moabite soldiers, bearded men with cloth headbands, in knee-length striped kilts and tunics of dull orange and brown, with spears and small round shields",
 AMMON="Ammonite soldiers, bearded men in ankle-length dark-green and grey belted robes with cloth caps, with spears and bows",
 EDOM="Edomite soldiers, ruddy, red-bearded men in rough dark-red tunics and goatskin capes, with spears",
 AMALEK="Amalekite raiders, desert men in loose sand-coloured and black robes with cloth wrapped round their heads, riding camels",
 ISHVI="Ishvi, a lean man of about twenty-five with a short brown beard, in a dull-blue tunic",
 MALCHI="Malchishua, a stocky man of about twenty-two with a round face and a thin black beard, in an ochre tunic",
 AHINOAM="Ahinoam, Saul's wife, a dignified, mature woman of about fifty with a kind, lined face and greying hair under a white linen head shawl, in an ankle-length long-sleeved dress of dark-red wool",
 KISHMAN="Kish, a tall, thickset man of about sixty with short grey hair and a broad, square grey beard, in an ankle-length robe of russet-brown wool with a dark-green sash",
 NERMAN="Ner, a broad, blunt-faced man of about fifty-five with a grizzled black beard, in an ankle-length robe of dark-grey wool with an ochre sash",
 ABIELMAN="Abiel, a very old man of about eighty-five with a long white beard, in an ankle-length robe of undyed cream wool",
)
