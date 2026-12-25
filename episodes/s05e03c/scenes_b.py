"""2 Samuel 6 with parts of 1 Chronicles 15 and 16"""
from kit import S
from cast import B
B['CARTSOLID'] = "Each cart wheel is a solid, flat round disc of joined wooden planks, no spokes, no openings"
B['ARKSMALL'] = "The golden chest is only as long as a man's outstretched arms and reaches a man's hip"
V = '6:'
S('C01a', V+'1', 'T', ['DAVID_K'], "On open hills in early morning: in the foreground {DAVID_K}, stands on a rock, seen from behind, and before him the whole valley is filled with a vast, uncountable gathering of Israelite men in wool tunics of brown, cream and grey, with spears upright. No flags. Very wide view.",
  "The king stands still with his back to us; the great crowd stays far away and hardly moves. Every spear stays upright.")
S('C02a', V+'2', 'T', ['DAVID_K'], "On a road that winds up through green, wooded hills: {DAVID_K}, on foot, walks at the head of an endless, joyful column of Israelite men, coming toward us, many with garlands of green twigs in their hands. {UNARMED}. Wide view.",
  "The king takes a few slow steps toward us at the head of the column, staying the same size. No one new comes in.")
S('C02b', V+'2', 'T', ['ARK'], "In a dim, plain room of rough stone: {ARK}, stands alone on a wooden floor in one shaft of soft daylight from a small high window. {NOMAN}. Medium wide view.",
  "Nothing moves. The shaft of daylight stays exactly as it is painted.")
S('C02c', V+'2', 'T', ['ARK'], "Close view of the lid of {ARK}: the two small kneeling golden cherubim face each other with bowed heads, their wing tips almost meeting over the empty golden lid, and in the empty space between them rests a soft, formless glow. {FORMLESS}. {NOMAN}. Dark background.",
  "Nothing moves. The soft glow stays exactly as it is painted, without rays and without any centre.")
S('C03a', V+'3', 'T', ['ARK', 'UZZAH', 'AHIO'], "In front of a low, plain, flat-roofed house of rough field stone on the top of a hill: {CART}, and on its flat bed stands {ARK}. On the left of the cart stands {UZZAH}, on the right {AHIO}, both with a hand on the wooden side of the cart, not on the chest. {TWO}. {CARTSOLID}. {ARKSMALL}. Medium wide view.",
  "The two men stand beside the cart, breathing and looking at the chest with awe. The cart does not roll.")
S('C03b', V+'3', 'T', ['ARK'], "Seen from the side: four bearded Israelite men in clean cream wool tunics lift {ARK}, by its two long poles onto the flat bed of {CART}, in front of the open door of a house of rough field stone. {NOHANDS}. {CARTSOLID}. Medium view.",
  "The four men hold the poles steady; the chest rests just above the cart bed. No one lets go and no one touches the chest.")
S('C03c', V+'3', 'T', ['ARK', 'UZZAH', 'AHIO'], "Seen from the side on a road down a green hill: {OXEN}, pull {CART}, from left to right, and on the cart stands {ARK}; {AHIO}, walks in front of the oxen on the right, {UZZAH}, walks beside the cart on the left. {TWO}. {CARTSOLID}. {ARKSMALL}. Wide view.",
  "The oxen walk slowly on in side view and the solid wheels turn slowly on the ground; the two men walk with them at the same pace.")
S('C04a', V+'4', 'T', ['ARK', 'AHIO'], "Seen from the front on a hill road: in the foreground {AHIO}, walks toward us with a glad face; behind him come {OXEN}, and behind the oxen, on a cart of pale fresh wood, {ARK}. Exactly one man. Medium wide view.",
  "The man and the oxen come a few slow steps toward us, staying the same size. The chest stands firm on the cart.")
S('C05a', V+'5', 'T', ['DAVID_K'], "On a sunny hill road in the middle of {CROWD}: {DAVID_K}, sings with lifted face and plays a small wooden lyre held against his chest. People around him clap and sing. {UNARMED}. Medium view.",
  "The king plucks the strings gently and sings softly; the people around him sway on the spot.", 'L')
S('C05b', V+'5', 'T', [], "Medium view of five Israelite women of thirty to fifty in long-sleeved wool dresses of dull red, ochre and grey-blue with linen head scarves, walking and playing round hand drums of stretched hide without metal discs, their faces bright with joy. Behind them a crowd and green hills. {UNARMED}.",
  "The women tap the hide drums with their fingers and sway, staying in their places, lips closed in a smile. There are five women from beginning to end.")
S('C05d', V+'5', 'T', [], "Close view of raised hands: one hand holds a sistrum, a small bronze loop on a wooden handle with three thin loose bars across it; beside it two hands hold a pair of small, dull bronze cymbals a little apart. {HANDS}. Blurred joyful crowd and blue sky behind.",
  "The hand shakes the small loop gently; the cymbals come together once and part. They keep their size and stay dull bronze.")
S('C05e', V+'5', 'T', ['ARK'], "Seen from a hillside above: along a winding road through green hills moves a great procession: in the middle, small, a cart with solid wheels drawn by two red-brown oxen carries {ARK}, and before and behind it stream {CROWD}. No flags. {UNARMED}. Very wide view.",
  "The procession moves slowly on along the road in the direction it already faces, staying small and far away.")
S('C06a', V+'6', 'T', ['ARK'], "On {NACON}, seen from the side: {OXEN}, stumble, the nearer one down on its front knees, its head low; behind them {CART}, tilts to one side, and on it {ARK}, leans. {NOMAN}. {CARTSOLID}. Medium wide view, a sudden shadowless grey light.",
  "The ox stays on its knees and strains its neck; the other ox pulls back its head. The cart stays tilted and the chest leans but does not fall.")
S('C06b', V+'6', 'T', ['ARK', 'UZZAH'], "On {NACON}: {UZZAH}, beside the tilted cart, has flung out his right arm and laid his open hand flat against the side of {ARK}, to hold it, his face full of alarm. {ONE}. {ARKSMALL}. Medium view.",
  "The man keeps his hand pressed against the side of the chest and leans toward it; the chest stays where it is.")
S('C06c', V+'6', 'T', ['ARK'], "Close view: a man's open right hand coming from a pale blue-grey wool sleeve is pressed flat against the plain golden side of {ARK}, just below its lid. Only the hand and the sleeve of one man, no face.",
  "The hand stays pressed flat against the gold and its fingers tighten a little. Nothing else moves.")
S('C07a', V+'7', 'T', ['ARK'], "On {NACON}: a hard, blinding white light fills the whole air over the tilted cart and {ARK}, bleaching all colours; at the edges of the picture people throw up their arms before their eyes and turn away. The light is only empty, hard, formless light: no lightning bolt, no flames, no figure, no face, no hand. Wide view.",
  "The people hold their arms before their eyes and shrink back. The white light stays exactly as it is painted: no rays, no bolt, no fire and no shape in it.")
S('C07b', V+'7', 'T', ['ARK', 'UZZAH'], "On {NACON}: beside the solid wooden wheel of the cart {UZZAH}, lies still on his side on the bare rock with closed eyes, as if asleep, one arm stretched out; above him on the cart stands {ARK}. {ONE}. {NOBLOOD}. Cold grey light. Medium wide view.",
  "Nothing moves at all. The man lies perfectly still and does not breathe, open his eyes or get up.")
S('C07c', V+'7', 'T', [], "Seen from the front: a crowd of Israelite men and women in cream, brown and dull red wool stands struck silent in horror, hands over their mouths, harps, lyres and hand drums hanging silent in their hands. {UNARMED}. Medium wide view, cold grey light.",
  "The people stand frozen; a few slowly lower their heads. No one speaks and no one smiles.")
S('C07d', V+'7', 'T', ['AHIO'], "Close view of {AHIO}, on his knees with both hands pressed to his head, staring down at something outside the frame in shock and grief. {ONE}. Behind him only bare pale rock. {NOHALO}.",
  "He stares down, his shoulders rising and falling. His face stays dry and calm in its shock. His lips stay closed.")
S('C08a', V+'8', 'T', ['DAVID_K'], "On a bare, windy hilltop of pale rock: {DAVID_K}, stands with clenched fists and a face of anger and pain, looking away to the right; the small wooden lyre lies on the ground at his feet. {ONE}. {OPENBG}. Medium view.",
  "He breathes hard, his fists tight, and turns his eyes slowly to the ground. He does not smile. His lips stay closed.")
S('C08b', V+'8', 'T', [], "Perez-uzzah: {NACON}, empty, under a heavy grey sky, with one straight mark where a wheel has slid across the rock and a scatter of dropped green twigs. {NOMAN}. No cart. Wide view.",
  "Almost nothing moves: only a few straws on the ground stir. The sky stays exactly as it is painted.")
S('C09a', V+'9', 'T', ['DAVID_K'], "Close view from the chest up in three-quarter profile of {DAVID_K}, afraid and shaken, looking toward something outside the frame that he does not dare to go near. {ONE}. Behind him only a grey sky. {NOHALO}.",
  "He speaks a few quiet, shaken words, looking to the left.", 'L')
S('C09b', V+'9', 'T', ['DAVID_K', 'ARK'], "Seen from the side on a bare hilltop: on the far left stands the cart with {ARK}; on the far right, a long distance away, {DAVID_K}, stands alone and looks at it, small under a wide grey sky. {ONE}. Very wide view.",
  "The king stands still far away from the chest and does not come nearer. The sky stays as it is painted.")
S('C10a', V+'10', 'T', ['ARK'], "At evening on a path to {OHOUSE}: four bearded Israelite men in clean cream wool tunics carry {ARK}, by its two long poles on their shoulders, two men in front and two behind, walking carefully from left to right toward the door. {NOHANDS}. No cart, no oxen. {ARKSMALL}. Wide view.",
  "The four men walk a few slow, careful steps in side view. There are four men from beginning to end and the chest stays level.")
S('C10b', V+'10', 'T', ['DAVID_K', 'OBED'], "Before {OHOUSE}: {DAVID_K}, on the left, speaks gravely to {OBED}, who stands on the right before his open door and bows his head, one hand on his heart. {TWO}. {UNARMED}. Medium view, evening light.",
  "The king speaks a few low, grave words; the older man keeps his head bowed and his hand on his heart, his lips closed.", 'L')
S('C10c', V+'10', 'I', ['DAVID_K'], "Seen from behind: {DAVID_K}, walks away from us alone down a darkening road through the hills with bowed head, his people a silent, scattered line far ahead of him. {UNARMED}. Wide view at dusk.",
  "The king walks a few slow steps away from us, his head bowed. He never turns round.")
S('C11a', V+'11', 'T', ['ARK', 'OBED'], "In a clean, plain room of pale stone with a small window: at the far end stands {ARK}, and near the door, at a respectful distance, {OBED}, and behind him his wife, a grey-haired woman in a brown wool dress and cream head scarf, kneel with bowed heads. {TWO}. Quiet morning light. Medium wide view.",
  "The two people kneel still with bowed heads, breathing quietly. The light stays as it is painted.")
S('C11b', V+'11', 'T', ['OBED'], "On a sunlit hillside beside {OHOUSE}: {OBED}, stands among tall, heavy golden barley and vines loaded with dark grapes and looks at them in wonder, one hand touching the ears. {ONE}. Medium wide view.",
  "He passes his hand gently over the ears of barley; the barley sways a little. The grapes stay on the vine.")
S('C11c', V+'11', 'T', ['OBED'], "In the yard of {OHOUSE}: {OBED}, sits on a bench under the fig tree with his large, happy household around him: his wife, grown sons and their wives, and children, one little child on his knee; a table with bread, figs and grapes before them. {UNARMED}. Medium wide view, warm evening.",
  "The family sits together; the old man rocks the child on his knee a little. The others stay in their places, lips closed in quiet smiles.")
S('C12a', V+'12', 'T', ['DAVID_K'], "In {PALROOM}: on the left a young bearded messenger in a brown wool tunic, warm from the road, bends his head and tells good news with open hands; on the right {DAVID_K}, leans forward from a simple cedar chair, his face lighting up. {TWO}. {UNARMED}. Medium view.",
  "The messenger speaks gladly, his hands open; the king listens, his lips closed, his brow lifting.", 'L')
S('C12b', V+'12', 'T', ['DAVID_K'], "Close view from the chest up of {DAVID_K}, hope returning to his face, soft, even daylight on him. {ONE}. {PALBG}. {NOHALO}.",
  "He breathes in slowly and lifts his head. His lips stay closed.")

W = '1CH 15:'
S('D02a', W+'2', 'T', ['DAVID_K', 'ZADOK', 'ABIATHAR'], "In {PALROOM}: {DAVID_K}, on the right, speaks earnestly with one hand raised; on the left {ZADOK}, and beside him {ABIATHAR}, listen. {THREE}. {UNARMED}. Medium view.",
  "The king speaks earnestly, his raised hand steady; the two priests listen with closed lips.", 'L')
S('D02b', W+'2', 'T', ['ARK'], "{IMAGINED}: {FOURL}, carry {ARK}, by its poles over an open plain toward the light. {NOHANDS}. No cart. Wide view from the side.",
  "The four men come a few slow steps toward us, staying the same size; the poles stay on their shoulders and the chest stays level. There are four men from beginning to end.")
S('D512a', W+'12', 'T', ['DAVID_K'], "In the courtyard of a stone house: {DAVID_K}, seen from behind on the right, speaks to a half circle of six grave heads of families, {LEVITES}, who stand facing him and us. {UNARMED}. Medium wide view.",
  "The king stands with his back to us and moves one hand a little; the men in white listen and nod slightly.")
S('D512b', W+'12', 'T', ['ZADOK'], "Close view from the chest up of {ZADOK}, listening with grave attention, his head slightly bowed. {ONE}. Behind him only a pale stone wall out of focus. {NOHALO}.",
  "He listens and slowly bows his head a little. His lips stay closed.")
S('D512c', W+'12', 'T', [], "On a level open place inside a small stone town: {BUILDERS}, raise {TENT}, pulling its cords tight; the tent stands almost finished and empty. {UNARMED}. Wide view, clear daylight.",
  "The men hold the cords tight, each in his own place. The tent stays standing exactly as it is painted.")
S('D16b', W+'16', 'T', [], "Close view of hands and instruments: a wooden harp, a small wooden lyre and a pair of small, dull bronze cymbals, each held in the hands of men with white linen sleeves. {HANDS}. Warm sunlight on pale stone.",
  "The fingers pluck the strings gently; the cymbals stay a little apart. The instruments keep their shape.")
S('D13a', W+'13', 'T', ['DAVID_K'], "Close view from the chest up of {DAVID_K}, speaking with regret and honesty, one hand on his chest. {ONE}. Behind him only a pale stone wall out of focus. {NOHALO}.",
  "He speaks quietly and seriously, his hand resting on his chest.", 'L')
S('D13b', W+'13', 'T', [], "{MEMORY}: on a bare rock floor on a hilltop stands an empty cart of pale wood with two solid plank wheels, tilted to one side, its yoke lying on the ground, under a cold grey sky. {NOMAN}. {CARTSOLID}. Wide view.",
  "Nothing moves. The cart stays exactly as it is painted.")
S('D14a', W+'14', 'T', ['ZADOK'], "At dawn beside a spring in a rocky valley: {LEVITES}, five of them, wash their hands and forearms in a stone basin, and in front of them {ZADOK}, holds up his clean, wet hands. {UNARMED}. Medium wide view.",
  "The priest holds his hands up; the others rub their forearms quietly over the basin. The water stays still and flat, and nothing drips.")
S('D14b', W+'14', 'I', [], "Close view: two men's hands wash each other under clear, shallow water in a basin of pale stone, white linen sleeves pushed back to the elbows. {HANDS}. Cool morning light.",
  "The hands move slowly under the water. The water stays clear and calm, without rings and without splashes.")
S('D16a', W+'16', 'T', ['ASAPH'], "In a sunny stone courtyard: {ASAPH}, stands and leads a choir: before him in two rows stand {LEVITES}, singing, some with wooden harps and lyres, two with small dull bronze cymbals. {UNARMED}. Medium wide view.",
  "The leader lifts one hand gently; the singers sing softly and pluck their strings, each in his place.", 'L')
S('C12c', V+'12', 'T', ['DAVID_E', 'OBED'], "Before {OHOUSE}, in bright morning: {DAVID_E}, takes both hands of {OBED}, and the two men look at each other with joy; behind them wait {LEVITES}. {UNARMED}. Medium view.",
  "The two men hold each other's hands and nod, their faces glad, lips closed. The men in white stand still.")
S('D15a', W+'15', 'T', ['ARK'], "Seen from the side in clear morning light on a road between green fields: {FOURL}, walk from left to right carrying {ARK}, high on their shoulders by its two long poles. {NOHANDS}. No cart, no oxen. {ARKSMALL}. Medium wide view.",
  "The four men come a few slow steps toward us in step, staying the same size; the poles stay on their shoulders and the chest stays level. There are four men from beginning to end.")
S('D15b', W+'15', 'T', ['ARK'], "Close view: a long gold-covered pole lies on the white linen shoulder of a bearded Levite, his hand steadying it, his face solemn and glad; behind his shoulder a corner of {ARK}. {ONE}.",
  "The man breathes and looks ahead; the pole stays on his shoulder. His lips stay closed.")
S('C13a', V+'13', 'T', ['ARK'], "On an open road: {FOURL}, have stopped after their first few steps and stand still with {ARK}, on their shoulders; behind them a great crowd of Israelites holds its breath and watches. {NOHANDS}. {UNARMED}. Wide view from the side.",
  "Everyone stands still; the four men breathe under the poles. The chest stays level and no one steps forward.")
S('C13b', V+'13', 'T', ['DAVID_E'], "Beside {ALTAR}: {DAVID_E}, stands with open, lifted hands; on his left stand one big red-brown ox and one plump cream-coloured fattened calf, alive and calm, held on ropes by two bearded men in white linen robes. {THREE}. {NOSWORD}. Medium wide view.",
  "The animals stand calmly; the king stands with lifted hands. The fire burns steadily and stays the same size.")
S('C14a', V+'14', 'T', ['DAVID_E'], "On an open road in golden sunlight: {DAVID_E}, dances with all his might, both arms thrown wide, one foot off the ground, his white robe swinging round his ankles, his face radiant with joy. His whole body is covered by the long white robe and the ephod. {ONE}. Behind him, out of focus, a cheering crowd at a distance. Full-figure view.",
  "He dances joyfully on the spot, stepping from one foot to the other with his arms wide, always fully in the picture. The long white robe keeps him covered to the ankles.")
S('C14b', V+'14', 'T', ['DAVID_E'], "Close view from the waist up of {DAVID_E}, turning as he dances, arms raised, head thrown back a little, laughing for joy toward the sky. {ONE}. Behind him only a blurred bright sky and hills. {NOHALO}.",
  "He sways with raised arms, smiling with closed lips, eyes half closed. His robe stays closed at the neck.")
S('C14c', V+'14', 'T', ['DAVID_E', 'ARK'], "Seen from the side: on the right {DAVID_E}, leaps and dances in front of the procession; behind him on the left {FOURL}, carry {ARK}, toward him. {NOHANDS}. {ARKSMALL}. {UNARMED}. Wide view.",
  "The king dances on the spot, stepping lightly from foot to foot; the four men stand and hold the poles. The chest stays level.")
S('C15a', V+'15', 'T', [], "Medium view of three bearded priests in white linen robes and plain wrapped white linen caps blowing long, curved, dark ram's horns, their cheeks full, raised to the sky; behind them a shouting, joyful crowd. {UNARMED}.",
  "The three men keep blowing the ram's horns; the horns keep their shape and size. There are three men from beginning to end.")
S('C15b', V+'15', 'T', ['ARK'], "Up the steep road to {CITY}: a great, joyful procession of {CROWD}, with green branches, climbs toward the gate, and in its middle {FOURL}, carry {ARK}. {UNARMED}. Very wide view from below, bright noon light.",
  "The procession moves slowly up the road in the direction it already faces, staying small.")
S('C16a', V+'16', 'T', ['ARK'], "Seen from inside a town: through the wide open gate, a square opening under one great flat stone beam, no arch, {FOURL}, carry {ARK}, into the street, while people line the walls on both sides with joy. {NOHANDS}. {UNARMED}. Medium wide view.",
  "The four men come a few slow steps in through the gate, staying the same size. The poles stay on their shoulders and the chest stays level.")
S('C16b', V+'16', 'T', ['MICHAL'], "Seen from the street below: high up in {WINDOW}, stands {MICHAL}, looking down, alone and unsmiling. {ONE}. Medium wide view.",
  "She stands still at the window and looks down; only her eyes move slowly. Her shawl stays over her hair.")
S('C16c', V+'16', 'T', ['MICHAL', 'DAVID_E'], "Seen from inside a shadowed upper room, over the shoulder of {MICHAL}, who stands with her back to us at an open window without glass: far down in the sunny street, small, {DAVID_E}, leaps and dances among a cheering crowd. Wide view.",
  "The woman stands still with her back to us; far below the small figure dances on the spot, staying small.")
S('C16d', V+'16', 'T', ['MICHAL'], "Close view, head and shoulders, of {MICHAL}, looking down out of an open window, half her face in shadow, her lips pressed together, her eyes cold with contempt. {ONE}. {NOHALO}.",
  "Her eyes follow something below; the corners of her mouth turn down a little. She does not smile. Her lips stay closed.")
S('C17a', V+'17', 'T', ['ARK'], "On a level open place inside the town: {TENT}, and toward its open front {FOURL}, carry {ARK}, seen from behind and from the side; a silent, reverent crowd at a distance. {NOHANDS}. {UNARMED}. Wide view.",
  "The four men stand under the poles and breathe; the poles stay on their shoulders. The crowd stands still.")
S('C17b', V+'17', 'T', ['ARK'], "{TENTIN}: in the middle {ARK}, stands in its place on the ground, its poles resting in their rings, in soft, cream-coloured daylight that comes through the cloth. {NOMAN}. Medium wide view.".replace('{TENTIN}: in', 'The scene is {TENTIN}. In'),
  "Nothing moves. The cloth walls hang still and the soft daylight stays exactly as it is painted.")
S('C17c', V+'17', 'T', ['DAVID_E', 'ZADOK'], "In front of {TENT}: beside {ALTAR}, stand {DAVID_E}, on the right with lifted, open hands and {ZADOK}, on the left with bowed head. {TWO}. No animals. {NOSWORD}. Medium wide view, late afternoon.",
  "The two men stand still beside the altar; the fire burns steadily and stays the same size.")
S('C18a', V+'18', 'T', ['DAVID_E'], "Seen over the heads of a great kneeling crowd that has its backs to us: {DAVID_E}, stands on a low stone step in front of a large cream-white tent with both arms stretched out over the people in blessing. {UNARMED}. Wide view, golden evening light. {NOHALO}.",
  "The king keeps his arms stretched out over the people and speaks softly. The crowd stays kneeling with their backs to us.")
S('C18b', V+'18', 'T', ['DAVID_E'], "Close view from the chest up of {DAVID_E}, his hands lifted in blessing, his face tired, glad and gentle. {ONE}. Behind him only plain cream-white tent cloth. {NOHALO}.",
  "He speaks a few gentle words, his hands lifted.", 'L')
S('C19a', V+'19', 'T', ['DAVID_E'], "Behind a long, low wooden table heaped with round flat loaves of bread, brown date cakes and dark raisin cakes: {DAVID_E}, puts a loaf into the hands of an old woman in a grey-blue dress and linen head scarf, while men, women and children wait beside her with glad faces. {UNARMED}. Medium view.",
  "The old woman holds the loaf in both her hands from start to finish; the king lets go of it and nods to her. The food on the table stays the same.")
S('C19b', V+'19', 'T', [], "Close view: two cupped, work-worn hands hold together exactly three things: one round flat loaf of bread, one round brown date cake and one dark, wrinkled cake of pressed raisins. {HANDS}. Warm evening light, a blurred crowd behind.",
  "The hands hold the bread and the two cakes still. Nothing falls and nothing changes shape.")
S('C19c', V+'19', 'T', [], "On the open place inside the town at evening: families sit together on the ground in groups and eat bread and cakes, men, women and children in cream, brown, dull red and grey-blue wool, peaceful and glad. {UNARMED}. Wide view.",
  "The people sit and eat quietly in their places; a child leans on its mother. No one stands up.")

X = '1CH 16:'
S('D67a', X+'7', 'T', ['DAVID_E', 'ASAPH'], "In front of plain cream-white tent cloth: {DAVID_E}, on the left, hands a small wooden lyre to {ASAPH}, who stands on the right and receives it with both hands. {TWO}. Medium view.",
  "The singer on the right holds the lyre in both hands from start to finish; the king lets go of it and his hands sink, empty. No one bows.")
S('D68a', X+'8', 'T', ['ASAPH'], "Close view from the chest up of {ASAPH}, singing with lifted face, a small wooden lyre against his shoulder. {ONE}. Behind him only plain cream-white cloth. {NOHALO}.",
  "He sings softly with lifted face and plucks the strings.", 'L')
S('D68b', X+'8', 'I', [], "Seen from a high pass at sunrise: a single Israelite man in a brown wool mantle stands with his back to us and looks out over endless ranges of hills, plains and a far silver sea, the lands of many nations. {ONE}. {OPENBG}. Very wide view.",
  "He stands still with his back to us; only the grass at his feet stirs. The far lands stay exactly as they are painted.")
S('D69a', X+'9', 'T', ['ASAPH'], "In front of a large cream-white tent: {ASAPH}, in the middle, and on both sides of him in one row six {LEVITES}, singing together with wooden harps and lyres, two with small dull bronze cymbals. Medium wide view, golden evening light.",
  "The singers sing softly and pluck their strings, each in his place.", 'L')
S('D610a', X+'10', 'T', [], "Close group of listening faces in warm evening light: an old white-bearded man with closed eyes, a grown woman in an ochre head scarf looking up, a young bearded man smiling quietly. {THREE}. Behind them only a blurred crowd. {NOHALO}.",
  "The three people listen and breathe; the young man lifts his eyes. Their lips stay closed.")
S('D623a', X+'23', 'T', [], "At dawn on a hilltop: a small group of Israelite men, women and children stand with lifted faces and open hands, singing toward the first light over wide lands. {UNARMED}. Wide view from behind and from the side.",
  "The people sing softly, each keeping his own posture. The dawn light stays exactly as it is painted: no sun disc and no rays.")
S('D624a', X+'24', 'I', [], "{IMAGINED}: in a busy seaside market of a foreign land a bearded Israelite traveller in a brown mantle tells his tale with open hands to a ring of listeners from many peoples, dark-skinned Cushites in white cotton, Phoenicians in purple caps, desert men in striped wool. {UNARMED}. Medium wide view.",
  "The traveller speaks with open hands; the others listen with closed lips and stay in their places.", 'L')
S('D631a', X+'31', 'T', [], "A wide morning sky of soft gold and clear blue over a green, flowering earth of rolling hills after rain. {EMPTY}. Very wide view.",
  "Almost nothing moves: only the flowers in the foreground sway gently. The sky stays exactly as it is painted: no sun disc and no rays.")
S('D632a', X+'32', 'T', [], "A dark-blue sea in strong, thickly painted oil-paint waves under a bright windy sky, and leaping out of the water far off three small dolphins. {EMPTY}. Very wide view.",
  "The dark, thickly painted sea heaves slowly; no wave curls or breaks. The dolphins stay small and far away.")
S('D632b', X+'32', 'T', [], "A broad field of ripe golden barley bending in the wind, with red poppies at its edge, a hare among the stems and small birds sitting on the ears. {EMPTY}. Medium wide view.",
  "The golden barley sways in the wind in long, gentle movements. The hare and the birds stay where they are.")
S('D633a', X+'33', 'T', [], "Seen from below: the tall trunks and wide, dark-green level branches of great old cedars of a mountain forest, sunlight between them. {EMPTY}. Wide view.",
  "The branches sway gently in the wind. The sunlight stays as it is painted: no rays and no beams.")
S('D634a', X+'34', 'T', ['DAVID_E'], "In a crowd at evening: {DAVID_E}, stands among his people like one of them, singing with closed eyes, a small child standing at his knee holding his hand. Men and women around them sing too. {UNARMED}. Medium view. {NOHALO}.",
  "The king sings softly with closed eyes; the child holds his hand and looks up at him.", 'L')
S('D636a', X+'36', 'T', [], "Seen from a low height at dusk: the whole crowd on the open place of a stone town before a large cream-white tent lifts its hands and answers with one voice, hundreds of Israelite men and women. {UNARMED}. Wide view.",
  "The people hold their hands lifted and answer softly, each keeping his own posture.")
S('D636b', X+'36', 'T', ['ASAPH'], "In front of plain cream-white tent cloth: {ASAPH}, stands with both hands lifted and closed eyes, the last note of the song dying away, white-robed singers dim behind him. Medium view. {NOHALO}.",
  "He stands with lifted hands and breathes out slowly. His lips stay closed.")

S('C19d', V+'19', 'T', [], "At nightfall: families walk away from us down the terraced road from the gate of {CITY}, sleeping children on their shoulders, small clay lamps in some hands, toward the dark hills. We see only their backs. Wide view.",
  "The families walk slowly on, away from us. The small lamps burn steadily. No one turns round.")
S('C20a', V+'20', 'T', ['DAVID_E'], "In a street of pale stone at evening: {DAVID_E}, walks home toward us alone, tired and happy, toward the light of an open cedar-wood door. {ONE}. Medium wide view.",
  "He comes a few slow steps nearer and stops, staying the same size, lips closed in a small smile.")
S('C20b', V+'20', 'T', ['DAVID_E', 'MICHAL'], "Before the open door of {PALACE}: on the right {MICHAL}, has come out and stands straight in his way; on the left {DAVID_E}, stops, his glad face growing still. {TWO}. Medium wide view, dusk.",
  "The two stand facing each other and do not come closer. She lifts her chin a little; he looks at her. Their lips stay closed.")
S('C20c', V+'20', 'T', ['MICHAL'], "Close view from the chest up of {MICHAL}, speaking with bitter scorn, one eyebrow raised, looking to the left. {ONE}. Behind her only a smooth pale stone wall at dusk. {NOHALO}.",
  "She speaks a few cutting words, her chin raised. She does not smile. Her shawl stays over her hair.", 'L')
S('C20d', V+'20', 'T', ['DAVID_E'], "{MEMORY}: in the sunny street {DAVID_E}, dances with lifted arms, fully clothed in the long white robe and ephod; along the wall stand a few {MAIDS}, clapping and watching with respect and joy. Medium wide view.",
  "The king dances lightly on the spot; the women clap softly, staying along the wall.")
S('C20e', V+'20', 'I', [], "Close view of a deep blue wool mantle with a gold pin and a plain narrow gold band laid aside, folded, on a cedar-wood stool. {NOMAN}. Quiet lamp-less evening light, plain stone wall behind.",
  "Nothing moves. The mantle and the gold circlet stay exactly as they are painted.")
S('C21a', V+'21', 'T', ['DAVID_E'], "Close view from the chest up of {DAVID_E}, answering calmly and firmly, his eyes bright, looking to the right. {ONE}. Behind him only a dusky pale stone wall. {NOHALO}.",
  "He speaks calmly and firmly, looking to the right.", 'L')
S('C21b', V+'21', 'T', ['DAVID'], "{MEMORY}: {DAVID}, kneels on the floor of a plain farmhouse room with bowed head while an old man's hand, coming from a dark-blue sleeve, holds a ram's horn above him and a thin thread of golden oil runs onto his hair. No other face is seen. Medium view. {NOHALO}.",
  "The youth stays kneeling with bowed head; the hand holds the horn still. Nothing drips and nothing falls beside him.")
S('C21c', V+'21', 'T', ['DAVID_E', 'MICHAL'], "In the dusk before a cedar-wood door: {DAVID_E}, on the left, points with one open hand back toward a large cream-white tent that glows softly far behind him on the open place, and speaks; {MICHAL}, on the right, listens with crossed arms and a closed face. {TWO}. Medium view.",
  "He speaks quietly, his open hand pointing back; she listens with closed lips and her arms stay crossed.", 'L')
S('C22a', V+'22', 'T', ['DAVID_E'], "Inside the dim evening, before the front of a large cream-white tent: {DAVID_E}, kneels alone with his forehead on the ground and his arms stretched out before him, small and humble. {ONE}. Wide view.",
  "He stays bowed with his forehead on the ground and breathes. Nothing else moves.")
S('C22b', V+'22', 'T', ['DAVID_E'], "In a courtyard by daylight: {DAVID_E}, walks past a group of {MAIDS}, who stand with water jars and baskets and bow their heads to him with real respect; he nods to them kindly. {UNARMED}. Medium wide view.",
  "The king stands and nods kindly to the women; they bow their heads a little. No water spills.")
S('C23a', V+'23', 'T', ['MICHAL'], "Many years later in a quiet upper room of pale stone: {MICHAL}, now older, with grey in her hair and lines in her face, sits alone on a stool by an open window without glass, her empty hands in her lap, looking out. {ONE}. Cool afternoon light. Medium wide view.",
  "She sits still, her hands in her lap, and breathes slowly, looking out. Her lips stay closed.")
S('C23b', V+'23', 'I', [], "Seen from high above through an open window with a cedar-wood frame: far below in a sunny courtyard five small children play with a ball of rags; on the window sill in the foreground lies one empty, folded saffron-yellow linen shawl. No one else. Wide view.",
  "The small children far below run a few steps, staying small. The folded shawl lies still.")
