#!/usr/bin/env python3
"""Builds episodes/s08e07b/episode.json (John 13:31-38, 14:1-14, 15:1-13, 16:32-33, 17:1-5, 17:20-26). Run from the repo root."""
import sys, os; sys.path.insert(0, 'pipeline')
import author; from author import *
ID = 's08e07b'; a = L('s08e07a')
C = {k: a['characters'][k] for k in ['JESUS', 'PETER', 'ANDREW', 'JAMES_Z', 'JOHN_Z', 'THOMAS', 'JAMES_A', 'SIMON_Z', 'JUDAS_J', 'MATTHEW', 'PHILIP', 'NATHANAEL']}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'NOWRITE', 'GRAVE', 'EMPTYH', 'JERUS', 'EMPTY', 'UPPER', 'UBG', 'RECLINE', 'IMAG']}
B.update({"FOUR": "Exactly four people in the picture, no one else",
 "ROOF": "the wide, flat, empty roof of a plain stone house in Jerusalem at night: a smooth lime-plastered floor and a low, plain stone parapet, deep blue shadow and faint silver moonlight, beyond it only dark flat roofs and a deep blue night sky with a few tiny stars; no domes, no towers, no arches, no furniture, no plants",
 "RBG": "Behind there is only a deep blue night sky and the low, dark line of flat roofs, out of focus, darker than the face: no moon, no lamps, no towers, no domes",
 "VINE": "an old grapevine with a thick, gnarled, dark-brown trunk growing out of stony earth, its long branches with broad green leaves resting on low stones and forked sticks",
 "VBG": "Behind there is only a sunlit vineyard slope of low vines, stony earth and a pale morning sky, out of focus: no buildings, no fences",
 "NOFIGLIGHT": "The light is only empty light: no figure, no face, no shape of any kind is in it"})
VO = {"JS": "am_adam 1", "PT": "am_onyx 1", "PH": "am_puck 1", "TH": "am_echo"}
SP = {('JHN', c, v): 'JS' for c in (13, 14, 15, 16, 17) for v in range(1, 39)}
SP.update({('JHN', 13, 36): ['PT', 'JS'], ('JHN', 13, 37): 'PT', ('JHN', 14, 5): 'TH', ('JHN', 14, 8): 'PH'})
beats([('JHN', 13, 31, 38), ('JHN', 14, 1, 14), ('JHN', 15, 1, 13), ('JHN', 16, 32, 33), ('JHN', 17, 1, 5), ('JHN', 17, 20, 26)], SP)
END = " Everything else in the picture is a still painting and stays exactly as it is painted. No one new enters and no new thing appears."
def P(i, prompt, tag='I'): S(i, prompt, '', tag); author._clips.pop()       # a picture without a clip
def V(i, prompt, motion, tag='T', dur=6, refs=None): S(i, prompt, motion + END, tag, dur, refs)
SPEAK = " His lips barely part: his mouth never opens wide and no teeth show."; SHUT = " Lips stay closed; the faces stay as serious as they are painted, no one smiles."
exec(open(f'episodes/{ID}/pictures.py').read())
NOTES = ["Text: John 13:31-38, 14:1-14, 15:1-13, 16:32-33, 17:1-5 and 17:20-26 exactly as listed in the spine, every word spoken, one beat per verse, cut from the BSB by program. Not spoken here: John 14:15-31, 15:14-16:31 and 17:6-19 (left out by the spine for length). Speakers: N narrator, JS Jesus, PT Peter, TH Thomas, PH Philip.",
 "Place: chapters 13 and 14 stay in the upper room of s08e07a. In John 14:31 Jesus says 'Get up! Let us go on from here', and only in 18:1 does He go out across the Kidron. Where chapters 15 to 17 were spoken is not said; they are pictured on the open flat roof beside the upper room at night (I), because 17:1 has Him lift His eyes to heaven. The full moon of Passover is only implied by its light.",
 "Still ids: A = John 13, B = John 14, C = John 15, D = John 16, E = John 17, then verse and letter; clips are V-<still id>. Pictures without a clip (objects, places) are held with a slow move at assembly. Tags: T from the text, I inferred.",
 "No new sheets. Judas Iscariot has gone out (13:31) and is in no picture: at most eleven disciples are ever seen.",
 "God the Father is never shown as a figure. 14:2 the Father's house is a wide hillside house of many lit doorways, empty of people, painted as something spoken of. 15:1-2 the keeper of the vineyard is not shown at all, only the vine, the cut branches and the pruned vine with fruit. 17:5 and 17:24 the glory before the world existed is formless light over darkness.",
 "13:38 the denial is spoken of and not shown: only a silent rooster before daybreak and Peter's face. 14:3 the coming again is shown only as an open door with light: how it happens is not interpreted. 14:6 a path. 14:10-12 the works are painted as memories (a sick man raised by the hand) and as a thing to come (disciples on several roads). 15:6 the burned branches are branches only; no person is pictured as being meant. 16:32 the scattering is painted as something to come, among olive trees. 17:20-23 those who will believe are people of several peoples and ages; no church building, no cross, no symbol.",
 "Narration is not generated in this unit; shots are laid at assembly."]
finish(ID, "The Farewell and the Prayer", "John 13:31-38; 14:1-14; 15:1-13; 16:32-33; 17:1-5, 20-26", C, B, VO, NOTES, ["Every spoken word is Scripture: John 13:31–38; 14:1–14; 15:1–13; 16:32–33; 17:1–5, 20–26.", "The imagery is artistic interpretation."], a['style'])
