"""Characters and blocks of s08e03d (Matthew 8:5-13; Luke 7:11-23, 36-50)."""
import json
def L(u): return json.load(open(f'episodes/{u}/episode.json'))
A, D, E3, BP = L('s08e01a'), L('s08e02d'), L('s08e03a'), L('s08e02a')
STYLE = A['style']
C = {'JESUS': A['characters']['JESUS'], 'PETER': D['characters']['PETER'], 'JOHN_B': BP['characters']['JOHN_B'],
     'ABRAHAM': L('s02e01e')['characters']['ABRAHAM'], 'ISAAC_ELDER': L('s02e03a')['characters']['ISAAC_ELDER'], 'JACOB_147': L('s02e05a')['characters']['JACOB_147']}
def ch(name, ref, voice, desc): return dict(name=name, ref=f'refs/REF-{ref}.jpg', voice=voice, desc=desc)
C['CENT'] = ch('the centurion', 'CENTURION-CAPERNAUM', 'bm_daniel', "the centurion of Capernaum, a solid, upright Roman army officer of about forty-five with a weathered light-olive face, a straight nose, a firm mouth, honest grey-brown eyes with deep lines at their corners and close-cropped iron-grey hair, clean-shaven and bareheaded, wearing a knee-length off-white wool tunic, a shirt of dull iron mail to the hips with a wide brown leather belt, a plain dark-red wool cloak fastened on the right shoulder with a bronze pin, and heavy brown leather sandals")
C['WIDOW'] = ch('the widow of Nain', 'WIDOW-NAIN', '', "the widow of Nain, a Galilean Jewish woman of about fifty with olive-brown skin, a thin, worn, gentle face with hollow cheeks, deep-set dark eyes and many fine lines, dark hair streaked with grey under a long black wool head shawl, wearing an ankle-length long-sleeved dress of plain dark-grey wool closed to the neck with a rope belt")
C['SIMON_P'] = ch('Simon the Pharisee', 'SIMON-PHARISEE', 'am_echo -2', "Simon the Pharisee, a well-to-do, dignified Galilean Jewish man of about fifty-five with olive-brown skin, a long, smooth, well-fed face with arched grey eyebrows, a narrow nose and cool, appraising brown eyes, a carefully combed, long grey-black beard, a neatly wound cream cloth round his head, wearing an ankle-length tunic of fine white wool, a long dark-blue mantle with wide borders and long tassels at its corners, and a wide striped sash")
C['WOMAN'] = ch('the woman who loved much', 'WOMAN-WHO-LOVED', '', "the woman, an unmistakably mature Galilean Jewish woman of about forty with olive-brown skin, a strong, tired, once-proud face with high cheekbones, a firm jaw, fine lines round her large dark eyes and a few grey strands in her very long, dark-brown wavy hair, wearing an ankle-length long-sleeved dress of faded plum-red wool closed to the neck, a wide cloth belt and a dull saffron-brown head shawl")
B = {k: E3['blocks'][k] for k in ('HANDS', 'ONE', 'TWO', 'THREE', 'FOUR', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'FORMLESS', 'IMAGINED', 'NOWRITE', 'CROWD', 'CAPER', 'STREET', 'GALILEE', 'GBG')}
B.update({k: D['blocks'][k] for k in ('JFOLL', 'EMPTY')})
B.update(
 ONLYJ="Jesus is the only man in a cream mantle and the only one with short black hair",
 STBG="Behind there is only a plain wall of rough black basalt stone, out of focus: no people, no signs",
 SERV="the centurion's servant, a slender young man of about twenty-five with light-brown skin, curly brown hair and a clean-shaven, open face, in a plain knee-length tunic of pale-grey wool",
 SROOM="inside a plain, tidy room with walls of black basalt stone partly whitewashed, a low wooden bed, a clay jar and one small high window; no pictures, no writing",
 SOLDIERS="soldiers in knee-length off-white and rust-coloured wool tunics, plain shirts of dull iron mail, simple round iron helmets without any crest or plume and wide leather belts",
 NAIN="Nain, a small walled village of low, flat-roofed houses of pale limestone on the slope of a green hill, with one plain square opening in its low stone wall for a gate; no towers, no domes, no arches, no church",
 NAINBG="Behind there are only a green slope and a low wall of pale field stones, out of focus: no towers, no domes",
 BIER="a plain, flat, open wooden bier with two long carrying poles",
 SHROUDED="a body completely covered by one long white linen cloth, only its shape to be seen",
 BEARERS="four bearded Galilean men in brown, grey, dull-green and ochre wool tunics",
 YOUNG="the widow's son, a young man of about twenty with olive-brown skin, his mother's deep-set dark eyes, tousled black hair and a first thin beard, in an ankle-length tunic of plain white linen",
 MOURN="mourners of the village, men and women with olive-brown skin in ankle-length wool clothes of dark brown, grey and dull blue, the women with dark head shawls",
 CELL="a bare, dark prison cell cut in rough brown rock, with one small barred opening high in the wall that lets in a little grey daylight; no pictures, no writing, no chains on the wall",
 TWOD="two disciples of John the Baptist, lean, sunburnt, bearded Jewish men in rough knee-length tunics, the first about forty with a grey-flecked beard, in dark brown with a black cord belt, the second about twenty-five with a short reddish beard, in undyed grey with a sheepskin over his shoulder",
 SICK="sick people, Jewish men and women in worn wool clothes: a blind old man with closed eyes and a stick, a lame man leaning on a wooden crutch, a pale woman lying on a mat, a mother with a feverish child in her arms; no wounds and no sores",
 PROOM="the dining room of a well-to-do house: plain cream-plastered walls, a floor of flat limestone slabs, a ceiling of dark wooden beams, two clay oil lamps on tall wooden stands, and an open doorway to a dim courtyard; no pictures, no statues, no columns, no writing",
 PBG="Behind there is only a plain cream-plastered wall in warm lamplight, out of focus: indoors, no windows, no pictures, no writing",
 TABLE="round one long, low wooden table with bread, clay bowls of stew, olives and clay cups, the guests recline on low cushioned couches, each man lying on his left side, leaning on his left elbow toward the table, with his bare feet stretched out behind him away from the table",
 GUESTS="well-dressed Jewish men with full, combed grey and black beards, in ankle-length tunics and tasselled mantles of dark green, brown, grey and dull blue wool, some with cloth wound round their heads",
 JFEET="the bare, dusty feet of a man who reclines on a low cushioned couch, with the hem of a cream wool mantle above them",
 ALAB="a small, narrow-necked, rounded jar of smooth, creamy, translucent alabaster stone, as tall as a hand",
 MLEND="a moneylender, a stout Jewish man of about sixty with a short white beard, in a good brown robe and a dark cap",
 DEBT1="a tall, worried farmer of about forty-five with a black beard, in a green wool tunic",
 DEBT2="a short, thin potter of about thirty with a brown beard, in a grey clay-stained tunic",
 MODEST="She is fully and modestly dressed, closed to the neck",
 GRAVE="No one smiles and no teeth show",
)
