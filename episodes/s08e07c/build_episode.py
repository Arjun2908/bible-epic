#!/usr/bin/env python3
"""Builds episodes/s08e07c/episode.json (Matthew 26:36-75 with Luke 22:49, 51 in their place). Run from the repo root."""
import sys; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e07c'; u = L('s08e07a'); a = L('s08e01a')
C = {k: u['characters'][k] for k in ['JESUS', 'PETER', 'JAMES_Z', 'JOHN_Z', 'JUDAS_I', 'CAIAPHAS']}
B = {k: u['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'TASSEL', 'GRAVE', 'EMPTYH', 'JERUS', 'EMPTY', 'COUNCIL', 'CHALL', 'YARD', 'CHBG', 'NIGHTST']}
B.update({
 "GARDEN": "an old olive grove on a hillside by night: thick, twisted grey trunks and dark leaves, rough stones and thin grass, in dim blue-grey moonlight; no buildings, no lamps, no fire, no moon in the picture",
 "GBG": "Behind there are only dark olive trunks and deep blue night shadow, out of focus: no people, no lights",
 "MEN": "guards and servants of the high priest, bearded Jewish men of twenty-five to fifty in knee-length tunics of brown, grey, dull green and dark-blue wool with leather belts and plain cloth caps, some with short, plain iron swords in the belt, some with rough wooden clubs, a few with burning torches; no armour, no helmets, no shields, no spears, no Roman soldiers",
 "MALCH": "the servant of the high priest, a stout, clean-looking man of about thirty-five with short curly brown hair and a short brown beard, in a knee-length tunic of dull yellow wool with a dark belt",
 "BOUND": "his wrists tied together in front of him with a plain rope",
 "FIREBG": "Behind there is only a dark courtyard wall of pale limestone blocks in dim, reddish firelight, out of focus: no windows",
 "MAID1": "a servant girl of the house, a grown woman of about twenty-five with olive-brown skin, a sharp, lively face and dark hair pinned up under a plain cream head cloth, in an ankle-length long-sleeved dress of dull green wool",
 "MAID2": "another servant woman, a grown woman of about thirty-five with olive-brown skin, a broad face and black hair under a brown head cloth, in an ankle-length long-sleeved dress of rust-red wool",
 "STANDERS": "four servants and guards of the house, bearded men in plain wool tunics of brown, grey and dark blue",
 "SAD": "His face is full of sorrow, his lips are closed, he does not smile",
})
VO = {"JS": "am_adam 1", "PT": "am_onyx 1", "JU": "am_michael", "CP": "bm_fable -2", "DI": "am_eric", "FW": "am_echo", "CO": "bm_daniel", "GD": "am_fenrir", "M1": "af_nicole", "M2": "bf_emma", "BY": "am_liam"}
m = lambda v: ('MAT', 26, v)
SP = {m(v): 'JS' for v in (36, 38, 39, 40, 41, 42, 45, 46, 50, 52, 53, 54, 55, 56, 64, 75)}
SP.update({m(48): 'JU', m(49): 'JU', m(61): 'FW', m(62): 'CP', m(63): 'CP', m(65): 'CP', m(66): ['CP', 'CO'], m(68): 'GD', m(69): 'M1', m(70): 'PT', m(71): 'M2', m(72): 'PT', m(73): 'BY', m(74): 'PT', ('LUK', 22, 49): 'DI', ('LUK', 22, 51): 'JS'})
beats([('MAT', 26, 36, 50), ('LUK', 22, 49, 49), ('MAT', 26, 51, 51), ('LUK', 22, 51, 51), ('MAT', 26, 52, 75)], SP)
E1 = " Exactly one person."; E2 = " Exactly two people."; E3 = " Exactly three people."; F = FROZEN; P = lambda i, prompt, tag='T': author._stills.append({"id": i, "tag": tag, "refs": None, "prompt": prompt})

# ===== Gethsemane
S('A36a', "In {GARDEN}: {JESUS}, seen from the side, leads a small group of bearded men in plain mantles of brown, green and blue wool in among the trees and opens one hand toward the ground, bidding them sit. {TASSEL}. {SAD}. Wide view.",
  "He speaks quietly with his hand open toward the ground; the men begin to settle down. No one leaves." + F)
S('A37a', "In {GARDEN}: {JESUS}, on the left, has stopped with one hand against an olive trunk, bowed by grief; on the right {PETER}, {JAMES_Z}, and {JOHN_Z}, look at him with alarm. {GRAVE}. Medium-wide view.",
  "He breathes heavily and leans on the trunk; the three men stand still and look at him. Exactly four people." + MANT + F)
S('A38a', "Close view of the face of {JESUS}, by dim moonlight, full of deep sorrow and dread, his brow drawn, looking at someone beside him. {ONE}. {GBG}.",
  "He speaks a few low, heavy words; his face stays dry." + E1 + LIPS + EYES + MANT)
S('A39a', "In {GARDEN}: {JESUS}, has fallen face down on the bare ground: his knees, his forearms and his forehead are pressed to the earth, his face is hidden against the ground. {ONE}. Seen from the side, medium view.",
  "He lies with his forehead on the ground; only his back rises and falls with heavy breaths. He does not raise his head." + E1 + F)
S('A39b', "Close view: the two strong brown hands of a man in cream wool sleeves press into the dark earth between olive roots, the fingers dug into the soil. {HANDS}. Exactly two hands.",
  "The fingers tighten slowly in the earth and then open. Exactly two hands." + F, 'I')
S('A39c', "Close view from the side: {JESUS}, on his knees, his face lifted into the dim, even moonlight, his eyes open, his open hands resting on his thighs, praying in anguish and trust. {ONE}. {GBG}. No beam of light.",
  "He prays in a low voice, then lets his breath go and is still. No light grows or falls on him." + E1 + LIPS + EYES + MANT)
S('A40a', "In {GARDEN}: {PETER}, {JAMES_Z}, and {JOHN_Z}, lie and sit fast asleep against the roots of one great olive tree, wrapped in their mantles, their eyes closed. {THREE}. Medium view.",
  "They sleep; only their chests rise and fall. No one wakes." + E3 + F)
S('A40b', "In {GARDEN}: {JESUS}, kneels on the left and has laid one hand on the shoulder of {PETER}, who sits against a tree on the right and has just woken, ashamed. {TWO}. {SAD}. Medium view.",
  "He speaks quietly; the other man lifts his heavy eyes to him and lowers them again." + E2 + LIPS + MANT + F)
S('A41a', "Close view of the face of {PETER}, by dim moonlight, half awake, his eyes heavy, struggling to stay awake, ashamed. {ONE}. {GBG}.",
  "His eyelids sink and he forces them open again. His lips stay closed." + E1)
S('A42a', "Seen from behind, small between the dark trunks of {GARDEN}: {JESUS}, kneels alone with bowed head at a flat rock. {ONE}. Wide view.",
  "He kneels and slowly bows his head lower. He does not turn round." + E1 + F)
S('A43a', "In {GARDEN}: {JESUS}, seen half from behind on the left, stands and looks down at {PETER}, {JAMES_Z}, and {JOHN_Z}, who lie asleep on the ground on the right. Exactly four people. {SAD}. Medium-wide view.",
  "He stands still and looks at the sleeping men, then slowly lowers his head. They do not wake. Exactly four people." + MANT + F)
P('A44a', "{EMPTY}. {GARDEN}. The place under one old tree where the grass is pressed down and the earth is marked by a man's knees and hands. Medium view.", 'D')
S('A45a', "Close view of {JESUS}, standing upright now, calm and resolute, looking down at men out of the picture, the first reddish shine of far torches on the leaves behind him. {ONE}. {SAD}.",
  "He speaks quietly and firmly and lifts his eyes toward something in the distance." + E1 + LIPS + EYES + MANT)
S('A46a', "Seen from above between olive branches: far below on a dark path a long line of tiny torches comes winding up the hillside toward the grove. Night. No near figures. Very wide view.",
  "The tiny torch flames glimmer and creep a very little way up the path. They stay tiny and far away.")
# ===== the arrest
S('A47a', "In {GARDEN}: {JUDAS_I}, walks at the head of {MEN}, their torches lighting the trunks from behind. He carries nothing. Medium-wide view, from the front.",
  "They come one slow step nearer and stop. Everyone stays the same size." + F)
S('A48a', "Close view by torchlight: {JUDAS_I}, turns his head back over his shoulder and says something in a low voice to a bearded guard close behind him. {TWO}. {GBG}.",
  "He whispers a few words; the guard nods once." + E2 + LIPS)
S('A49a', "Close view by torchlight: {JUDAS_I}, on the right, kisses the cheek of {JESUS}, on the left, one hand on his shoulder; Jesus stands still and looks at him with open eyes. {TWO}. {GRAVE}. {GBG}.",
  "They stand quite still in this moment; only the torchlight on their faces wavers a little. Judas's hand stays on his shoulder." + E2 + EYES)
S('A50a', "In {GARDEN}: {JESUS}, stands in the middle with calm face and open, empty hands, while two of {MEN}, take hold of his arms from the left and from the right. {TASSEL}. Torchlight. {SAD}. Medium view.",
  "The two men hold his arms; he does not resist and stands still. No one strikes him." + MANT + F)
S('L49a', "In {GARDEN}, by torchlight: {PETER}, in front, and two other disciples in green and slate-blue tunics press forward with alarmed faces; Peter's hand is on the hilt of a short, plain iron sword at his belt. {THREE}. Medium view.",
  "They speak in alarm; his hand tightens on the hilt. The sword stays in its sheath." + E3 + F)
S('A51a', "By torchlight: a strong man's hand in a rust-brown sleeve swings a short, plain, dull iron sword past the head of {MALCH}, who ducks away and claps his right hand over his right ear, his face twisted with pain. No blood is seen. Medium-close view.",
  "Only the man in yellow moves: he presses his hand to his ear and sinks a little lower, away from the blade. The sword and the arm that holds it are a still painting and do not move. No blood.")
S('L51a', "By torchlight: {JESUS}, on the left, gently lays his hand over the right ear of {MALCH}, who kneels on the right and looks up at him in astonishment. {TWO}. No blood, no wound. {SAD}. {GBG}. Medium-close view.",
  "His hand rests quietly on the man's ear; the man's face slowly loosens. No light comes from the hand." + E2 + MANT + F)
S('A52a', "In {GARDEN}: {JESUS}, turns with a firm, lifted open hand to {PETER}, who stands before him with a short iron sword lowered in his hand. {TWO}. {GRAVE}. Medium view.",
  "He speaks firmly with his hand lifted; the other man lowers his eyes. The sword stays low at his side and does not move." + E2 + LIPS + MANT + F)
P('A52b', "A short, plain, dull iron sword lies on dark earth among olive roots and fallen leaves, in faint torchlight. {NOPEOPLE}. Close view.", 'D')
P('A53a', "High above the black tops of olive trees the whole night sky is filled with countless rows of small, still, pale lights in even ranks, reaching from horizon to horizon, silent and waiting. No figures, no wings, no faces. {EMPTY}. Very wide view.", 'I')
S('A54a', "Close view of the face of {JESUS}, by torchlight, speaking with quiet certainty. {ONE}. {GBG}. {SAD}.",
  "He speaks calmly and does not look away." + E1 + LIPS + EYES + MANT)
S('A55a', "In {GARDEN}: {JESUS}, stands in the middle, {BOUND}, and speaks to {MEN}, who stand round him with lowered eyes. {TASSEL}. Torchlight. Medium-wide view.",
  "He speaks to the men round him; two of them look at the ground. No one moves toward him." + LIPS + MANT + F)
S('A55b', "Painted as a memory in soft, pale daylight with the edges of the picture fading into haze: {JESUS}, sits teaching on a low stone step in a wide paved court of the temple, and men and women in plain wool clothes sit round him, listening in peace. {TASSEL}. Medium-wide view.",
  "He speaks and moves one open hand a little; the people listen." + LIPS + MANT + F, 'I')
S('A56a', "In {GARDEN}: seen from behind, five men in mantles of rust-brown, green, blue, wine-red and ochre run away from us between the dark trunks into the night in different directions. No one looks back. Wide view.",
  "The men run on, away from us, and grow a little smaller. No one turns round." + AIR + SKY)
P('A56b', "One oatmeal-coloured wool mantle lies dropped on the trampled ground of an empty olive grove by night. {NOPEOPLE}. Medium view.", 'D')
# ===== the council
S('A57a', "In {NIGHTST}, here lit by three torches: {JESUS}, {BOUND}, is led away from us up the street between {MEN}, seen from behind. {TASSEL}. Wide view.",
  "They walk slowly on, away from us, and no one turns round." + AIR + F)
S('A58a', "In {NIGHTST}: {PETER}, alone in the foreground, seen from behind and from the side, presses close to a wall in the shadow and looks after a small, far group with torches at the end of the street. Wide view.",
  "He stands pressed to the wall and breathes hard; the small far group is a still painting." + F)
S('A58b', "In {YARD}: {PETER}, sits down on the ground among {STANDERS}, round the small charcoal fire, pulling his dark-grey mantle close and looking toward the lit doorway. {EMPTYH}. Medium-wide view.",
  "He sits and holds out his hands a little toward the fire, his eyes on the doorway; the others look into the embers." + F)
S('A59a', "In {CHALL}, by night: {CAIAPHAS}, sits in the middle of the half circle among {COUNCIL}, and before them, small, stands {JESUS}, {BOUND}, seen from behind. {TASSEL}. Wide view.",
  "The seated men look at him and two bend their heads together; he stands still." + F)
S('A60a', "In {CHALL}: a nervous man in a patched brown mantle speaks and points with an outstretched arm; beside him another man in grey shakes his head and contradicts him; behind them wait three more. {GRAVE}. Medium view.",
  "The two men talk against each other; the ones behind look at the floor. Exactly five people." + F)
S('A61a', "In {CHALL}: two bearded men stand side by side, one in dull green and one in ochre, and testify, each with one hand raised. {TWO}. {CHBG}. Medium-close view.",
  "The man in green speaks; the man in ochre nods. Both hands stay raised." + E2 + LIPS + F)
P('A61b', "Painted as something only spoken of, in smoky amber light with the edges fading into darkness: {JERUS}, the great temple standing whole and unharmed above the walls. {EMPTY}. Wide view.", 'I')
S('A62a', "In {CHALL}: {CAIAPHAS}, has risen and stands on the right, leaning forward with one open hand, and questions {JESUS}, who stands on the left, {BOUND}, silent, looking at him. {TWO}. {GRAVE}. {CHBG}. Medium view.",
  "The high priest speaks sharply; the bound man looks at him with closed lips and says nothing." + E2 + LIPS + F)
S('A63a', "Very close view of the face of {JESUS}, by lamplight, silent, his lips closed, his eyes steady and sad. {ONE}. {CHBG}.",
  "He is silent; he only breathes and blinks once. His lips stay closed the whole time." + E1 + EYES)
S('A63b', "Close view of {CAIAPHAS}, by lamplight, his head raised, one hand lifted solemnly as for an oath, demanding an answer. {ONE}. {CHBG}.",
  "He speaks slowly and solemnly, his hand lifted." + E1 + LIPS + EYES)
S('A64a', "Close view of {JESUS}, by lamplight, his head raised, answering openly and without fear. {ONE}. {CHBG}. {SAD}.",
  "He speaks a few clear words and looks steadily ahead." + E1 + LIPS + EYES + MANT)
P('A64b', "High over a dark earth stand vast banks of cloud, and behind and above them one soft, even, golden-white brightness fills the whole height of heaven. The light is only empty, formless light: no figure, no throne, no face and no shape in it. {EMPTY}. Very wide view.", 'I')
S('A65a', "In {CHALL}: {CAIAPHAS}, stands and tears the neck of his cream-white linen robe with both hands, his undertunic showing beneath, his face dark with outrage. {ONE}. {CHBG}. Medium view.",
  "He pulls the torn cloth a little further apart with both hands and speaks. He stays fully dressed." + E1 + LIPS + F)
S('A66a', "In {CHALL}: along the stone bench {COUNCIL}, some raise one hand in judgment, some look grim, and two at the end look down and do not raise their hands. Medium-wide view.",
  "The raised hands stay up; the two men at the end look at the floor. No one stands up." + F)
S('A67a', "In {CHALL}: {JESUS}, {BOUND}, stands with bowed head and closed eyes, a cloth tied over his eyes, while the dark backs of three men close in round him. No blow is seen, no blood, no wounds. {GRAVE}. Medium view.",
  "The dark figures stand close; he stands bowed and still and does not defend himself. No one strikes." + F, 'I')
P('A67b', "On a wall of large pale limestone blocks, in low lamplight, falls the dark shadow of a raised open hand. Only the shadow, no person. {NOPEOPLE}. Close view.", 'D')
# ===== Peter's denial
S('A69a', "In {YARD}: {MAID1}, stands on the left and points at {PETER}, who sits by the charcoal fire on the right and looks up, caught. {TWO}. {FIREBG}. Medium view.",
  "She speaks and keeps pointing at him; he stiffens and shakes his head." + E2 + F)
S('A70a', "Close view of the face of {PETER}, lit from below by reddish firelight, forcing a puzzled look, his eyes afraid. {ONE}. {FIREBG}.",
  "He speaks quickly, shrugs and looks away." + E1 + LIPS + EYES)
S('A71a', "At the dark gateway of the courtyard: {PETER}, stands with his back against the gatepost, his mantle drawn up, and {MAID2}, a few paces away, points him out to {STANDERS}. {FIREBG}. Medium-wide view.",
  "The woman speaks to the men and points; they turn their eyes to him. He does not move." + F)
S('A72a', "Close view of {PETER}, one hand raised as for an oath, his face hard and desperate. {ONE}. {FIREBG}.",
  "He swears with his hand raised and shakes his head." + E1 + LIPS + EYES)
S('A73a', "In {YARD}: {STANDERS}, stand in a half circle close round {PETER}, looking into his face with suspicion by firelight. {GRAVE}. Medium view.",
  "One of the men speaks and nods toward him; Peter looks from one to the other. No one touches him." + F)
S('A74a', "Close view of {PETER}, his face flushed, shouting his denial, both hands thrust out before him as if to push the words away. {ONE}. {FIREBG}.",
  "He shouts and pushes with both hands, then stops short and listens, his mouth closing." + E1 + EYES)
S('A74b', "On top of a limestone courtyard wall, black against the first grey light before dawn, stands a rooster with its head thrown back, crowing. No people. Exactly one bird. Medium view.",
  "The rooster stretches its neck, crows once and lowers its head. Exactly one bird." + SKY)
S('A75a', "Very close view of the face of {PETER}, in grey light: his eyes wide with sudden, terrible understanding. {ONE}. {FIREBG}.",
  "He stands quite still; his eyes slowly close. His face stays as it is painted." + E1)
S('A75b', "Painted as a memory in soft, warm lamplight with the edges of the picture fading into darkness: {JESUS}, on the left, speaks sadly and kindly to {PETER}, on the right, who lays his hand on his own heart. {TWO}. {SAD}. Medium-close view.",
  "Jesus speaks a few quiet words; the other man listens and shakes his head slowly." + E2 + LIPS + MANT + F, 'I')
S('A75c', "Outside in {NIGHTST}, in the first grey light: {PETER}, has sunk down against the foot of a wall, his face buried in both his arms, weeping. {ONE}. Medium-wide view.",
  "His shoulders shake; his face stays hidden in his arms the whole time." + E1 + F)

notes = [
 "Text: Matthew 26:36-75 in full, and Luke 22:49 and 22:51 set where they belong in the event: Luke 22:49 after Matthew 26:50, then Matthew 26:51, then Luke 22:51. SKIPPED: Luke 22:50, because it tells the same sword stroke as Matthew 26:51 (each event is told once in season 8); its one added word, that it was the RIGHT ear, is shown in the pictures. Every other verse is complete, one beat per verse, cut from the BSB text by program. Read verse by verse in the local snapshot; no slips found.",
 "Speakers: N narrator, JS Jesus, PT Peter, JU Judas, CP Caiaphas, DI the disciples, FW the two false witnesses (one voice), CO the council, GD those who struck him, M1 and M2 the two servant girls, BY the bystanders.",
 "Still ids: A = Matthew 26, L = Luke 22, then verse number and letter; clips are V-<still id> (r = retake). Pictures in which nothing moves have no clip (budget). Tags: T from the text, I inferred, D dramatized.",
 "Sheets: JESUS, PETER, JAMES_Z, JOHN_Z, JUDAS_I and CAIAPHAS, word for word from the earlier units; no new sheets. Matthew does not name the disciple with the sword or the servant; John 18:10 does (Peter, Malchus), so the sleeve and the sword are Peter's (I); the servant is not named on screen.",
 "Matthew says the crowd came from the chief priests and elders: they are painted as guards and servants of the high priest, no Roman soldiers. The council are Jews among Jews, as are Jesus and all his disciples: individual, grave men, no caricatures; two of them do not raise their hands (I, from Luke 23:51 and John 7:50-51). 26:59 'false testimony' is spoken as written.",
 "26:39 'fell facedown' is shown so (T); the cup is a word and is not painted. The Father does not answer in the text and no light or figure is shown. 26:53 the legions are ranks of still lights (I). 26:64 the Son of Man at the right hand of Power is only formless light over clouds, no figure. 26:61 the temple stands unharmed.",
 "26:51 and 26:67-68: no blood, no wound and no blow landing are shown: a hand over an ear, a blindfold (Luke 22:64), backs that close in and the shadow of a hand. 26:74 the rooster crows before dawn (I). 26:75 Peter's weeping face is hidden.",
 "For assembly. A49a (the kiss), L51a (the ear healed) and A57a (led away) are paintings without a clip (budget). Cut: V-A39a after 1 s or hold the painting (he lifts his head, the text has him facedown), V-A62a after 3 s (his lips part, but he is silent), V-A56a after 3.5 s (five men become four), V-A59a after 3 s, V-A67a after 4 s, V-A69a after 1.5 s (a shout).",
 "Narration is not generated in this unit; shots are laid at assembly."]
author._clips[:] = [c for c in author._clips if c['from'] not in ('A49a', 'L51a', 'A57a')]
finish(ID, "The Upper Room to the Cross, part 3 of 5: Gethsemane and the high priest's house", "Matthew 26:36-75; Luke 22:49, 51", C, B, VO, notes,
       ["Every spoken word is Scripture: Matthew 26:36\u201375 with Luke 22:49 and 51.", "The imagery is artistic interpretation."], a['style'])
