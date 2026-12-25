"""Characters and blocks of s05e03c (2 Samuel 4-6 with parts of 1 Chronicles 11, 14, 15, 16)."""
import json
L = lambda u: json.load(open(f'episodes/{u}/episode.json'))
a3, b1, b2, d2 = L('s05e03a'), L('s05e01b'), L('s05e02b'), L('s05e02d')
C = {k: a3['characters'][k] for k in ['DAVID_M', 'DAVID_K', 'JOAB', 'ISHB', 'AMAL']}
C['ARK'] = b1['characters']['ARK']; C['MICHAL'] = b2['characters']['MICHAL']; C['ABIATHAR'] = d2['characters']['ABIATHAR']; C['DAVID'] = b2['characters']['DAVID']
def N(key, name, ref, desc, voice=''): C[key] = {'name': name, 'ref': f'refs/{ref}.jpg', 'desc': desc, 'voice': voice}
N('DAVID_E', 'David', 'REF-DAVID-EPHOD', "David as king, a man of about thirty-five, of middle height, lean, strong and quick, with a ruddy, sun-flushed complexion, a handsome, open face with bright, clear eyes, dark auburn curly hair to the nape of his neck and a short, neat, dark auburn beard, bareheaded, wearing an ankle-length long-sleeved robe of fine white linen and over it a linen ephod, a plain sleeveless knee-length over-garment of thicker white linen tied round the waist with a white linen sash, and barefoot", 'am_puck')
N('RECHAB', 'Rechab', 'REF-RECHAB', "Rechab the son of Rimmon, a raider captain of about thirty-five, thickset and bull-necked, with sun-browned skin, a broad, flat face, small, hard dark eyes, close-cropped black hair and a wide, square black beard, wearing a knee-length tunic of dark ochre-brown wool, a wide black leather belt with a sheathed short sword, a dark grey wool cloak and laced leather sandals", 'am_fenrir')
N('BAANAH', 'Baanah', 'REF-BAANAH', "Baanah the son of Rimmon, a raider captain of about thirty, tall, thin and round-shouldered, with sun-browned skin, a long, pinched face, close-set, restless dark eyes, lank black hair to his collar and a thin, straggling black beard, wearing a knee-length tunic of dull moss-green wool, a brown leather belt with a sheathed dagger, a dark brown wool cloak and laced leather sandals")
N('UZZAH', 'Uzzah', 'REF-UZZAH', "Uzzah the son of Abinadab, a sturdy, willing Israelite man of about thirty-five with warm olive-brown skin, a broad, friendly face, curly black hair and a full, short black beard, wearing a clean ankle-length robe of pale blue-grey wool with a brown woven belt, bareheaded, and leather sandals")
N('AHIO', 'Ahio', 'REF-AHIO', "Ahio the son of Abinadab, a slim, cheerful Israelite man of about twenty-eight with warm olive-brown skin, a narrow, lively face, curly dark-brown hair and a short, thin beard, wearing a clean ankle-length robe of pale straw-yellow wool with a brown woven belt, bareheaded, and leather sandals")
N('OBED', 'Obed-edom', 'REF-OBED-EDOM', "Obed-edom the Gittite, a stocky, kindly man of about fifty-five with deep olive-brown skin, a round, weathered face with deep laugh lines, a bald crown with a ring of grey curls and a full, curly grey beard, wearing an ankle-length robe of warm russet wool with a cream woven belt and leather sandals")
N('ZADOK', 'Zadok', 'REF-ZADOK', "Zadok the priest, a tall, upright, broad-browed Israelite man of about thirty with warm olive-brown skin, calm, steady dark eyes, a straight nose, short black hair and a full, neatly trimmed black beard, wearing an ankle-length long-sleeved robe of white linen, over it a plain white linen ephod tied with a white linen sash, and a plain wrapped white linen cap, barefoot")
N('ASAPH', 'Asaph', 'REF-ASAPH', "Asaph the Levite singer, a lean Israelite man of about forty-five with warm olive-brown skin, a long, expressive face with a high forehead, deep-set, shining dark eyes, wavy dark hair to his shoulders with grey at the temples and a long, dark beard streaked with grey, wearing an ankle-length long-sleeved robe of white linen with a sash woven in blue and white, bareheaded, barefoot", 'bm_daniel')

B = {k: a3['blocks'][k] for k in ['HANDS', 'NOHALO', 'ONE', 'TWO', 'THREE', 'NOBLOOD', 'HILLSJ', 'EMPTY', 'NOMAN', 'SHEETBG', 'FORMLESS', 'DMEN', 'ARMS', 'MEMORY', 'IMAGINED', 'HEBRON', 'JELDERS', 'MAHANAIM', 'GHALL', 'OPENBG', 'UNARMED', 'PHIL', 'ZIKBG', 'DROOM', 'AHINOAM']}
B['CART'] = b1['blocks']['CART']
B.update({
 'HHALL': "a plain hall of pale rough field stone with a beamed wooden ceiling, a floor of flat stones and a simple high-backed wooden chair on one low step; no carving, no pictures, no writing, no arches",
 'HHALLBG': "Behind there is only a plain wall of pale rough field stone in shadow: indoors, no windows, no animals, no tents, no furniture",
 'IHOUSE': "a two-storey house of rough brown field stone with a flat roof and a plain wooden door",
 'SACK': "a coarse, dark brown wool sack, tied shut at the neck with cord, its contents not seen",
 'JEBUS': "Jebus, that is Jerusalem: a small, strong old town on a narrow, steep, rocky ridge between two deep valleys, closed in by one high wall of huge, rough, pale boulders, with low flat-roofed stone houses packed close behind the wall; no domes, no arches, no pointed roofs, no battlements, no flags, no great temple",
 'CITY': "the City of David: a small walled town on a narrow, steep ridge between two deep valleys, with low flat-roofed houses of pale stone behind a high wall of huge, rough boulders, and stepped stone terraces down its slope; no domes, no arches, no pointed roofs, no battlements, no flags, no great temple",
 'JEBMEN': "Jebusites, townsmen and guards with olive-brown skin and short pointed black beards, in ankle-length robes and tunics striped in dull purple and yellow-ochre, with tall, plain, round felt caps",
 'WALLTOP': "on top of a high wall of huge, rough, pale boulders",
 'WALLBG': "Behind there is only a wall of huge, rough, pale boulders and sky: no tents, no animals",
 'SHAFT': "a narrow, steep, natural shaft in wet grey rock, with dark water at the bottom",
 'BUILDERS': "Israelite builders, bearded men with warm olive-brown skin in knee-length wool tunics of cream, brown and grey",
 'TYRE': "envoys of Hiram king of Tyre, dignified Phoenician men with olive skin, neat, curled black beards and long hair, in ankle-length robes of deep sea-purple and white with fringed hems and tall, plain, round purple caps",
 'PALACE': "David's new house: a large, plain two-storey house of smooth, squared pale stone with beams, posts and doors of red-brown cedar wood; no columns of marble, no arches, no domes, no carving",
 'PALROOM': "a plain, spacious room with walls of smooth pale stone and a ceiling and posts of red-brown cedar wood; no carving, no pictures, no writing, no arches",
 'PALBG': "Behind there are only a smooth pale stone wall and one cedar-wood post in soft shadow: indoors, no windows, no animals, no tents",
 'REPHAIM': "the Valley of Rephaim, a long, broad, shallow valley of yellow grain fields between low limestone hills",
 'PCAMP': "a wide camp of low, dull-red and grey cloth shelters with many small figures of soldiers and round shields",
 'BALSAM': "a grove of balsam trees: low, grey-green, small-leaved trees with slender, twisting pale trunks",
 'IDOLS': "small, crude idols of baked clay and dull bronze, a hand or two high: stiff little standing figures in long robes with blank faces",
 'OXEN': "two strong red-brown oxen with short curved horns, side by side under one wooden yoke",
 'CROWD': "Israelites in festive joy: bearded men with warm olive-brown skin and curly dark hair in wool tunics of cream, brown and dull red, and women in ankle-length long-sleeved wool dresses of dull red, ochre and grey-blue with plain linen head scarves",
 'MUSIC': "wooden harps and lyres and hand drums of stretched hide, without metal discs",
 'NACON': "a threshing floor: a wide, flat, round floor of bare, pale rock and trodden earth with a little straw, on a windy hilltop",
 'OHOUSE': "a low, wide, flat-roofed farmhouse of pale field stone with a fig tree and a grape vine beside the door",
 'LEVITES': "Levites, bearded Israelite men with warm olive-brown skin, all alike in ankle-length long-sleeved robes of white linen with white linen sashes, bareheaded and barefoot",
 'FOURL': "exactly four Levites, bearded Israelite men in ankle-length long-sleeved robes of white linen, two in front and two behind, with the long gold poles resting on their shoulders",
 'NOHANDS': "Only the poles are touched: no hand touches the golden chest",
 'TENT': "a large, plain, square tent of thick cream-white linen and goat-hair cloth with straight sides, held up by wooden poles and cords, its front curtain tied back; no flags, no pointed peaks, no stripes",
 'TENTIN': "inside a large, plain tent with walls of heavy cream-white cloth hanging from wooden poles, a floor of clean earth, no lamps, no furniture, no animals",
 'ALTAR': "a low, square altar of rough, unhewn field stones with split wood burning on it in a steady golden fire",
 'WINDOW': "a square upper window that is only an empty opening in a smooth pale stone wall, with a plain cedar-wood frame, without bars and without glass",
 'MAIDS': "servant women, grown women of thirty to fifty with warm olive-brown skin, in ankle-length long-sleeved dresses of plain brown, grey-blue and cream wool with linen head scarves",
 'NURSE': "the nurse, a strong Israelite woman of about forty with warm brown skin, an anxious, kind face and dark hair under a cream linen head scarf, in an ankle-length long-sleeved dress of dull brick-red wool",
 'MEPHI': "Mephibosheth, a boy of five with warm olive-brown skin, big dark eyes and thick, wavy black hair, in a knee-length tunic of soft green wool",
 'NOBODY': "No one is hurt or dead in the picture",
 'NOSWORD': "No drawn weapon anywhere",
})
VOICES = {'D': 'am_puck', 'G': 'bm_george -2', 'R': 'am_fenrir', 'T': 'bm_fable -2', 'J': 'am_onyx -1', 'M': 'af_bella', 'H': 'am_liam', 'A': 'bm_daniel'}
