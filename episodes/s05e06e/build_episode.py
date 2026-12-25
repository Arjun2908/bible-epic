#!/usr/bin/env python3
"""Builds episodes/s05e06e/episode.json (Proverbs, selected; a paintings unit: no clips). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's05e06e'
C = {'SOLOMON': L('s05e06a')['characters']['SOLOMON']}
B = {
 "ONE": "Exactly one person in the picture, no one else", "TWO": "Exactly two people in the picture, no one else", "THREE": "Exactly three people in the picture, no one else", "FOUR": "Exactly four people in the picture, no one else",
 "HANDS": "Only hands and forearms are in the frame, no faces", "NOPEOPLE": "No people and no human figures anywhere, not even small or far away",
 "NOHALO": "No halo, no rays and no glow around any person", "NOWRITE": "No letters, no signs and no writing anywhere",
 "FORMLESS": "The light is formless light with no figure, no face, no hand, no wings, no bird and no human shape in it",
 "GRAVE": "Every face is serious, every mouth is closed, nobody looks at the viewer",
 "FATHER": "an Israelite father of about forty-five with olive-brown skin, a calm, furrowed face and a full, grey-streaked dark beard, in an ankle-length tunic of brown wool and a dull-green mantle",
 "MOTHER": "an Israelite mother of about forty with olive-brown skin and a warm, firm face, in an ankle-length, long-sleeved dress of dull-red wool and a cream linen head shawl",
 "SON": "their son, a boy of about eleven with short, curly black hair and lively dark eyes, in a knee-length tunic of undyed cream wool",
 "WISDOM": "a tall, dignified woman of about fifty with olive-brown skin, silver-streaked dark hair under a white linen shawl and a clear, strong, kind face, in a plain ankle-length, long-sleeved robe of white wool with a narrow blue border",
 "FOOL": "a careless man of about twenty-five with a flushed, handsome, clean-trimmed face and long, oiled black hair, in a showy tunic of bright-yellow wool with a wide red sash",
 "SLACKER": "a heavy, sleepy man of about thirty with a short, untidy brown beard, in a crumpled grey tunic",
 "WIFE": "an Israelite woman of about thirty-eight with olive-brown skin, a strong, bright face, fine lines at her eyes and dark hair pinned up under a deep-blue linen shawl, in an ankle-length, long-sleeved dress of cream wool with a purple woven belt",
 "POOR": "a thin old widow in a patched, faded brown dress and a grey shawl",
 "TOWN": "a hill town of pale limestone in ancient Israel, with narrow streets and flat-roofed houses; no arches, no domes, no towers",
 "WALLBG": "Behind there is only a plain, pale limestone house wall in daylight, out of focus",
 "ROOM": "a plain room with bare, whitewashed walls, a low ceiling of wooden beams and woven mats on the floor; the only lamp is one tiny, flat, open clay bowl with a small bare flame; no glass, no chairs",
}
VO = {"SO": "am_michael 1", "WI": "bf_emma", "AG": "bm_lewis", "MO": "bf_isabella"}
P_ = 'PRO'; LIST = [(1, 1, 1), (1, 5, 5), (1, 7, 8), (1, 20, 23), (1, 33, 33), (3, 5, 6), (3, 13, 15), (3, 17, 17), (4, 18, 18), (4, 23, 23), (6, 6, 11), (8, 22, 23), (8, 27, 27), (8, 29, 31), (10, 12, 12), (11, 1, 1), (11, 24, 25), (12, 10, 10), (12, 18, 18), (12, 25, 25), (13, 20, 20), (14, 30, 31), (15, 1, 1), (15, 17, 17), (16, 9, 9), (16, 18, 18), (16, 24, 24), (17, 17, 17), (17, 22, 22), (18, 10, 10), (19, 17, 17), (20, 27, 27), (22, 1, 1), (22, 6, 6), (25, 11, 11), (25, 21, 22), (26, 20, 20), (27, 17, 17), (30, 5, 5), (30, 8, 8), (30, 24, 28), (31, 8, 10), (31, 13, 13), (31, 15, 15), (31, 20, 20), (31, 25, 26), (31, 30, 30)]
def who(c, v):
    if c == 1 and v == 1: return 'N'
    if c == 1 and v >= 22 or c == 8: return 'WI'
    if c == 30: return 'AG'
    if c == 31 and v < 10: return 'MO'
    return 'N' if c == 31 or (c == 1 and v in (20, 21)) else 'SO'
W = 0
for c, a, b in LIST: W += beats([(P_, c, a, b)], {(P_, c, v): who(c, v) for v in range(a, b + 1)})
for b in author._beats:                       # Proverbs is printed mostly without quotation marks: the speaker is set by chapter and verse
    for s in b['segs']: s['sp'] = who(b['ref']['ch'], b['ref']['v'][0])
print('spoken words', W)
def P(i, prompt, tag='I'): S(i, prompt, '', tag)          # paintings unit: no clips

# ===== chapters 1-9 (A = 1, C = 3, D = 4, F = 6, H = 8)
P('A01a', "{SOLOMON}, sits on a plain cedar chair beside a wide, open window at evening and speaks, one hand lifted a little; a scribe with a grey beard sits on the floor at his feet with a blank sheet of papyrus on his knee. {TWO}. {NOWRITE}. {NOHALO}. Medium view.", 'T')
P('A05a', "In the shade of an old olive tree five men and women of different ages sit in a half circle on the grass and listen intently to an old, white-bearded man. Exactly six people. {GRAVE}. Medium-wide view.")
P('A07a', "A shepherd kneels alone on a hilltop under an immense night sky full of small stars, his head bowed, very small. {ONE}. No moon. Very wide view.")
P('A07b', "In a street {FOOL}, turns his back with a wave of his hand on an old teacher in a grey mantle, who holds out his open hand to him. {TWO}. {WALLBG}. Medium view.")
P('A08a', "On a flat roof at evening {FATHER}, and {MOTHER}, sit on a mat with {SON}, between them; the father speaks, the boy looks up at him. {THREE}. Medium view.")
P('A20a', "In the crowded street of {TOWN}, stands {WISDOM}, on a stone step, calling out with one lifted hand; people with baskets and donkeys pass by, some turn their heads. Medium-wide view.", 'T')
P('A21a', "At the wide, square gate opening of a walled hill town, under one straight stone beam, {WISDOM}, stands and speaks to elders on benches and to farmers with donkeys. No arches. Wide view.", 'T')
P('A22a', "Close view of {WISDOM}, calling out with grief and urgency, her hand open before her. {ONE}. {WALLBG}. {NOHALO}.", 'T')
P('A22b', "Three young men on a street corner laugh and point with scornful faces, in the middle {FOOL}. {THREE}. {WALLBG}. Medium view.")
P('A23a', "Close view: clear water poured from a big clay jug falls into two cupped, waiting hands. {HANDS}. Warm daylight, a stone wall behind.")
P('A33a', "Night: a small, flat-roofed stone house alone on a hill, warm light in its one small window, sheep lying quietly round it; far off a storm over dark mountains. {NOPEOPLE}. Wide view.")
P('C05a', "Seen from behind: {FATHER}, holds {SON}, by the hand and leads him along a narrow path on a steep mountainside into morning mist. {TWO}. Wide view.")
P('C05b', "Close view: a small boy's hand lies trustingly in the big, brown, work-worn hand of a man. {HANDS}: exactly two hands. Soft light.")
P('C06a', "Seen from above: one straight, pale road runs through a wild, tangled, dark valley of thorns and rocks toward a bright horizon; one tiny traveller walks on it. {ONE}. Very wide view.")
P('C13a', "A young man on his knees in a dim cave lifts up an old, closed scroll in both hands like a treasure, his face lit softly from the right. {ONE}. {NOWRITE}. {NOHALO}. Medium view.")
P('C14a', "Close view: a small balance scale, a plain wooden beam on a cord held by a hand; in one hanging pan a heap of silver and gold pieces, in the other one small, closed scroll, and the pan with the scroll hangs lower. {HANDS}: exactly one hand. {NOWRITE}.")
P('C15a', "Close view of dark-red, uncut rubies scattered on a plain wooden table beside a small burning clay lamp. {NOPEOPLE}.")
P('C17a', "A quiet path winds through a flowering spring meadow with almond trees in blossom; two old friends walk on it side by side, seen from behind. {TWO}. Wide view.")
P('D18a', "Before sunrise: a hill road in grey-blue dusk, the first thin gold line of dawn on the horizon; one man with a staff walks toward it, seen from behind. {ONE}. No sun disc. Wide view.")
P('D18b', "The same kind of hill road in full, bright midday light, green fields on both sides, a man with a staff walking on it far off. {ONE}. Wide view.")
P('D23a', "Clear water wells up between mossy stones out of a spring and runs as a small brook into a green garden. {NOPEOPLE}. Medium view.")
P('D23b', "Close view: a man's hand laid flat over his heart on a tunic of brown wool. {HANDS}: exactly one hand. Soft light, dark behind.")
P('F06a', "{SLACKER}, lies stretched out on his side on a mat under a fig tree at bright noon; close beside his face, on the bare ground, runs a line of ants. {ONE}. Medium view.", 'T')
P('F06b', "Very close view of many small black ants in a long line, each carrying a grain of wheat larger than itself over sandy ground. {NOPEOPLE}.", 'T')
P('F07a', "Seen from very close: ants pull together at one ear of barley from all sides. {NOPEOPLE}. Sandy ground, low sunlight.", 'T')
P('F08a', "Close view: small golden grains lie heaped round the little round hole of an ants' nest, ants going in and out; ripe wheat stands behind, out of focus. {NOPEOPLE}.", 'T')
P('F09a', "In a dim room {MOTHER}, holds open the door cloth so that bright daylight falls on {SLACKER}, who lies on his mat and pulls the blanket over his head. {TWO}. Medium view.")
P('F10a', "Close view of {SLACKER}, asleep on his back with folded hands on his chest, mouth a little open. {ONE}. Dim light.", 'T')
P('F11a', "A field overgrown with thorns and thistles, its stone wall fallen down, a rusty-brown wooden plough lying in the weeds; behind it a house with an open, empty doorway. {NOPEOPLE}. Grey evening light. Wide view.")
P('F11b', "By night a hooded man with a covered face climbs over a broken stone wall toward a dark house. {ONE}. No weapon. Medium-wide view.", 'T')
P('H22a', "{FORMLESS}: soft golden light glows deep within an endless, still darkness. {NOPEOPLE}. No stars, no sun, no ground.")
P('H23a', "Dark, formless mist and deep, still, black water without any shore, touched from above by the first soft light. {FORMLESS}. {NOPEOPLE}. No sun, no land. Very wide view.")
P('H27a', "Seen from very high: the dark sea reaches to one great, perfectly curved horizon, above it the first blue band of sky under masses of cloud. {NOPEOPLE}. No land, no sun disc. Very wide view.", 'T')
P('H29a', "Great dark-blue waves run up against a long shore of high cliffs and stop there in white foam. {NOPEOPLE}. Morning light. Wide view.", 'T')
P('H29b', "The roots of mighty mountains stand in mist, immense walls of bare rock rising out of the deep, in first light. {NOPEOPLE}. Very wide view.", 'T')
P('H30a', "A young green world in morning light: rivers, forests and flowering meadows between hills, birds rising over the water, deer at the edge of a wood. {NOPEOPLE}. Very wide view.")
P('H31a', "On a green hillside children of about six to ten run and dance hand in hand in a ring, laughing, grandparents watching from the grass. Everyone in simple wool tunics and dresses of ancient Israel. Golden light. Medium-wide view.")

# ===== chapters 10-29 (J = 10, K = 11, L = 12, M = 13, N = 14, O = 15, Q = 16, R = 17, S = 18, T = 19, U = 20, V = 22, X = 25, Y = 26, Z = 27)
P('J12a', "In a village lane two men shout at each other with lifted fists over a broken clay jar, neighbours pulling them back. Exactly five people. No weapons. {WALLBG}. Medium view.")
P('J12b', "The same kind of lane at evening: a man lays his own mantle round the shoulders of another man, who stands with bowed head beside the shards of a clay jar. {TWO}. Medium view.")
P('K01a', "At a market stall a merchant with narrow eyes weighs grain on a hand-held balance scale and secretly presses one pan down with his finger, while a poor woman watches his face. {TWO}. Medium-close view.", 'T')
P('K01b', "Close view: a hand-held wooden balance scale with two small hanging pans, exactly level; in one pan smooth stone weights, in the other golden grain. {HANDS}: exactly one hand holds the cord.", 'T')
P('K24a', "{FATHER}, pours a full measure of golden grain into the open sack of {POOR}, and behind him his own storeroom is full of sacks. {TWO}. Medium view.", 'T')
P('K24b', "A thin, richly dressed man sits alone in a dark, empty room and holds a closed chest tight in his arms. {ONE}. Medium view.", 'T')
P('K25a', "At a village well in the midday heat a young woman gives a drink from her jar to an old traveller; the well's edge is one low ring of rough stones. {TWO}. Medium view.")
P('L10a', "At dusk a farmer kneels in the straw of a stable and binds a cloth round the leg of a tired brown ox, which looks round at him. {ONE}. Medium view.", 'T')
P('L18a', "Close view of a woman who turns away, her hand at her breast, hurt by the words of an angry man behind her, out of focus. {TWO}. {WALLBG}.")
P('L18b', "An old woman with a kind face holds both hands of a weeping young woman and speaks softly to her on a doorstep. {TWO}. Medium-close view.")
P('L25a', "A man sits bent on a stone in grey rain-light, a huge, heavy bundle on his back, his face in his hands. {ONE}. Medium view.")
P('L25b', "The same man lifts his head: a friend in an ochre tunic sits beside him, one hand on his shoulder, and speaks; sunlight breaks over the wet field behind them. {TWO}. No sun disc. Medium view.")
P('M20a', "Three men of different ages walk along a road deep in talk, in the middle an old teacher with a white beard, at his side a young man who listens. {THREE}. Clear light. Medium view.")
P('M20b', "By night {FOOL}, and two other young men with wine cups in their hands stagger, arms round one another, toward the dark edge of a stone quarry. {THREE}. Medium-wide view.")
P('N30a', "An old man sits at rest before his small house among vines, his hands in his lap, his face quiet and content in the evening sun. {ONE}. Medium view.")
P('N30b', "Through a gap in a wall a haggard, hollow-cheeked man stares with narrowed eyes at his neighbour's fine, laden fig tree. {ONE}. Medium-close view.")
P('N31a', "A foreman with a stick stands over bent, ragged labourers who carry heavy stones in the heat; far above them the wide, silent sky. No blow. Medium-wide view.", 'T')
P('N31b', "{MOTHER}, kneels in the dust of a street before {POOR}, and puts a round loaf of bread into her hands. {TWO}. {WALLBG}. Medium view.", 'T')
P('O01a', "In a courtyard a red-faced man with a clenched fist leans forward in rage; facing him a calm man in a grey tunic holds both open hands low and speaks quietly. {TWO}. Medium view.", 'T')
P('O17a', "By the light of one tiny clay lamp a poor family of four sits round one bowl of green vegetables on a mat and looks at one another with love. {FOUR}. In {ROOM}. Medium view.", 'T')
P('O17b', "At a long, low, rich table with a whole roast ox four finely dressed people sit far apart and turn their backs on one another. {FOUR}. Dim, cold light. Medium-wide view.", 'T')
P('Q09a', "At a crossing of two roads in open hills a traveller with a staff points along the one road, while a sudden rock slide lies across it; the other road leads into golden light. {ONE}. {FORMLESS}. Wide view.")
P('Q18a', "A proud man in a purple mantle walks with his chin high along the top of a wall and does not see that the wall ends one step before him. {ONE}. Seen from the side. Wide view.")
P('Q24a', "Close view: thick golden honey runs from a piece of honeycomb in a clay bowl beside a loaf of bread, a bee on its edge. {NOPEOPLE}. Warm light.", 'T')
P('R17a', "In a night of driving rain a man carries his injured friend on his back over a stony field toward a small lighted house. {TWO}. No blood. Medium-wide view.")
P('R22a', "An old grandfather laughs with his whole face while a small girl puts a wreath of field flowers on his white hair. {TWO}. Bright spring light. Medium-close view.")
P('R22b', "A cracked, dry field without one green blade; in its middle a man sits with hanging arms and an empty face. {ONE}. Wide view.")
P('S10a', "A mighty, square tower of pale stone stands alone on a rock under dark storm clouds; a father, a mother and a child run up the path into its open, lighted doorway. {THREE}. Seen from behind. Wide view.", 'T')
P('T17a', "Close view: a man's hand lays a loaf and a few small pieces of silver into the thin, open hand of a beggar; soft light falls on both hands from above. {HANDS}: exactly two hands. {FORMLESS}.", 'T')
P('U27a', "Close view of a young man's thoughtful face in darkness, lit from below by one tiny clay lamp that he holds in his hand. {ONE}. {NOHALO}. Behind him only darkness.")
P('V01a', "An old man in a plain grey mantle walks through a town gate and all the people there, rich and poor, rise from their benches and bow their heads to him. Medium-wide view.")
P('V06a', "{FATHER}, stands behind {SON}, and guides the boy's hands on the wooden handle of a plough drawn by one ox across a field. {TWO}. Morning light. Medium view.")
P('V06b', "Many years later: a white-bearded old man guides the hands of a small boy on the handle of the same wooden plough at evening. {TWO}. Medium view.")
P('X11a', "Close view: three apples of gold lie in a shallow bowl of finely worked silver on dark cloth. {NOPEOPLE}. {NOWRITE}.", 'T')
P('X21a', "At the door of a stone house a man holds out bread and a clay cup of water to his enemy, a worn, suspicious man with a bandaged arm who sits against the wall. {TWO}. No blood. Medium view.", 'T')
P('X22a', "Close view of the worn man's face, bread in his hand, his eyes lowered in shame and wonder. {ONE}. {WALLBG}.")
P('Y20a', "A camp fire that has burnt down to grey ash and a few last dull embers on dark ground, no wood beside it, a thin thread of smoke. {NOPEOPLE}. Night. Close view.", 'T')
P('Z17a', "Close view: a man's two hands draw one plain iron blade along the edge of another iron blade over a wooden block; a few small sparks. {HANDS}: exactly two hands. Dark workshop behind.", 'T')
P('Z17b', "Two men sit face to face on a bench under a tree in earnest, friendly debate, each with one hand lifted. {TWO}. Medium view.")

# ===== chapters 30-31 (AA = 30, AB = 31)
P('AA05a', "A traveller crouches safe behind a huge, shield-shaped rock while a sandstorm sweeps past on both sides. {ONE}. Wide view.")
P('AA08a', "Close view of two open, empty hands of an old man, lying side by side, and on them one small, round loaf of bread. {HANDS}: exactly two hands. Soft light, dark behind.", 'T')
P('AA24a', "{SON}, lies on his stomach in the grass, his chin in his hands, and watches something very small on the ground with wide eyes. {ONE}. Bright light. Close view.")
P('AA25a', "Very close view of ants carrying grains of wheat into a small hole in the earth in hot summer light. {NOPEOPLE}.", 'T')
P('AA26a', "Four rock badgers, small, round, brown, furry animals with tiny round ears and no tail, sit on a ledge in a high wall of cracked rock. {NOPEOPLE}. Medium-close view.", 'T')
P('AA27a', "An immense swarm of locusts flies in one broad, dense front over green fields under a yellow sky. {NOPEOPLE}. Very wide view.", 'T')
P('AA28a', "Close view: a small, pale lizard sits on the gilded cedar panelling of a palace wall beside a purple curtain. {NOPEOPLE}. {NOWRITE}.", 'T')
P('AB08a', "In a small, plain hall a queen mother of about sixty with a thin gold band on her grey hair and a plum-coloured robe speaks earnestly to her son, a young king with a short black beard, who listens with bowed head. {TWO}. {NOHALO}. Medium view.")
P('AB09a', "At a town gate a young king with a short black beard and a plain gold band has risen from his seat and stands between {POOR}, and a rich man who points at her. {THREE}. {GRAVE}. Medium view.")
P('AB10a', "Morning: {WIFE}, opens the door of her stone house and steps out into the light, a basket on her arm. {ONE}. {NOHALO}. Medium view.", 'T')
P('AB13a', "{WIFE}, sits among baskets of white wool and bundles of flax and draws a thread on a hand spindle, her hands quick, her eyes bright. {ONE}. Medium view.", 'T')
P('AB15a', "Before dawn in {ROOM}: {WIFE}, kneels at a low hearth and lays flat loaves on hot stones; two serving women and two children still sleep on mats behind her. Exactly five people. Medium-wide view.", 'T')
P('AB20a', "At her open door {WIFE}, stretches out both arms to {POOR}, and a ragged boy. {THREE}. {WALLBG}. Medium view.", 'T')
P('AB25a', "{WIFE}, stands on a flat roof in the wind of evening, upright, and laughs quietly as she looks out over far hills. {ONE}. {NOHALO}. Medium view.", 'T')
P('AB26a', "{WIFE}, sits with her daughter and her young son on a mat and teaches them, one finger lifted; both children look up at her. {THREE}. Warm light. Medium view.", 'T')
P('AB30a', "Close view: a polished bronze hand mirror and a string of beads lie forgotten on a window ledge beside faded flowers. {NOPEOPLE}. Evening light.")
P('AB30b', "An old {WIFE}, now white-haired, sits before her house at evening; her grown children, her husband and small grandchildren stand round her and look at her with love. {NOHALO}. Medium-wide view.")

NOTES = [
 f"Text: selected whole verses of Proverbs ({W} words), one beat per verse, cut from the BSB by program, in the order of the book. Spoken: " + '; '.join(f'{c}:{a}' + (f'-{b}' if b != a else '') for c, a, b in LIST) + ". Everything else is left out; two-line proverbs are never split.",
 "Speakers: N narrator (1:1, 1:20-21 and 31:10-30), SO Solomon (chapters 1-29), WI Wisdom (1:22-33 and chapter 8), AG Agur (chapter 30), MO the mother of King Lemuel (31:8-9). The voices follow the headings in the text (1:1, 10:1, 25:1, 30:1, 31:1).",
 "Still ids: A = 1, C = 3, D = 4, F = 6, H = 8, J = 10, K = 11, L = 12, M = 13, N = 14, O = 15, Q = 16, R = 17, S = 18, T = 19, U = 20, V = 22, X = 25, Y = 26, Z = 27, AA = 30, AB = 31, then verse and letter. T = the picture shows what the verse names, I = a scene invented to illustrate it. PAINTINGS unit: no clips.",
 "Wisdom is painted as a woman in 1:20-23 because the text itself speaks of her so. In 8:22-31 no figure is shown, only the making of the world: whether this Wisdom is a picture or more than that is not decided.",
 "The villagers, the father and his son, the fool, the slacker and the wife are imagined people without sheets, described in words. 'Fear of the LORD' is a man kneeling under the stars; God is never pictured. Promises such as 22:6 and 19:17 are spoken as proverbs, without comment.",
]
STYLE = "Classical oil painting on canvas, visible expressive brushstrokes and palette-knife texture, dramatic chiaroscuro, warm light, rich earthy palette of ochre, umber, olive and cream. Israel in the time of King Solomon, about three thousand years ago: where people are described they are Israelites of that time, fully dressed in simple garments of linen or wool; no person and no thing is added that the scene does not describe. Cinematic 16:9 landscape composition. No text, no letters, no borders, no watermark, no crosses, no modern objects."
finish(ID, "The Beginning of Wisdom", "Proverbs", C, B, VO, NOTES, ["Every spoken word is Scripture: selected verses of Proverbs.", "The scenes that illustrate them are imagined."], STYLE, takes=2)
