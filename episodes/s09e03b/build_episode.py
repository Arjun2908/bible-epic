#!/usr/bin/env python3
"""Builds episodes/s09e03b/episode.json (Acts 15). Run from the repo root. REBUILD before generating: PAUL is read from s09e03a, MARK from s09e02d and the borrowed pictures from s09e02b as soon as those files hold them."""
import sys; sys.path.insert(0, 'pipeline')
from author import *
ID = 's09e03b'; a = L('s08e01a'); m = L('s08e05b'); g = L('s09e02c'); mk = L('s09e02d')
C = {k: g['characters'][k] for k in ['PETER', 'JOHN_Z', 'JAMES_B', 'BARNABAS']}
C['MARK'] = next(v for k, v in mk['characters'].items() if 'MARK' in k)
try: C['PAUL'] = next(v for k, v in L('s09e03a')['characters'].items() if 'PAUL' in v['ref'])
except (OSError, StopIteration):
    C['PAUL'] = {"name": "Paul", "ref": "refs/REF-PAUL.jpg", "voice": "bm_george 1", "desc": "Paul the apostle"}; print('WARNING: s09e03a has no PAUL yet: rebuild before generating')
C['SILAS'] = {"name": "Silas", "ref": "refs/REF-SILAS.jpg", "voice": "am_eric", "desc": "Silas, a Jewish man of Jerusalem of about thirty-eight, of middle height, sturdy and quick, with olive-brown skin, a square, cheerful face with a broad chin, a snub nose with a small scar across its bridge and light-brown eyes, short, tightly curled dark-brown hair and a short, thick, dark-brown beard, wearing an ankle-length tunic of brick-orange wool with a leather belt, a dark-green wool mantle over one shoulder and strong leather sandals"}
C['BARSAB'] = {"name": "Judas called Barsabbas", "ref": "refs/REF-JUDAS-BARSABBAS.jpg", "voice": "", "desc": "Judas called Barsabbas, a Jewish man of Jerusalem of about fifty-five, tall, thin and slightly stooped, with olive-brown skin, a long, mild face with deep folds beside the mouth, a long, thin nose and grey eyes, a high bald forehead with straight, silver-grey hair behind the ears and a long, straight, silver-grey beard, wearing an ankle-length tunic of cream wool with a blue-grey sash, a slate-blue mantle with tassels at its corners and leather sandals"}
B = {k: a['blocks'][k] for k in ['HANDS', 'ONE', 'TWO', 'THREE', 'NOPEOPLE', 'NOHALO', 'SHEETBG', 'IMAGINED', 'NOWRITE']}
B.update({k: g['blocks'][k] for k in ['EMPTY', 'FOUR', 'GRAVE', 'RBG', 'BELIEVERS', 'STREET', 'CIRC', 'ANTIOCH', 'AHOUSE', 'CHURCHA']})
B.update({
 "TEACH": "three strict teachers from Judea, bearded Jewish men of about fifty with olive-brown skin and serious, honest faces, in ankle-length tunics of charcoal, brown and dark green wool, long tasselled mantles and wound cream head cloths, with empty hands",
 "ELDERS": "elders of the church, twelve bearded Jewish men between thirty and seventy with olive-brown skin, in ankle-length wool tunics and mantles of brown, grey, ochre, dull green and dull blue",
 "HALL": "a large, plain upper room in Jerusalem with bare, whitewashed walls, a flat ceiling of wooden beams and long, low wooden benches along the walls, in soft daylight from the left; no windows, no pictures, no curtains",
 "AHBG": "Behind there is only a smooth, plain, pale ochre wall in soft daylight, out of focus: no windows, no pictures, no writing",
 "GENT": "Gentile believers, clean-shaven Greek and Syrian men with short curly hair and women with pinned-up hair, with skin from fair olive to brown, in simple knee-length and ankle-length wool tunics of cream, dull red, ochre and dull blue",
 "COASTR": "a stony coast road between green hills and a wide, calm, blue sea under a pale blue sky; no buildings, no ships",
 "LETTER": "one small, rolled letter of pale papyrus tied with a plain flax cord",
 "RUIN": "a small, fallen shelter of old wooden poles and torn, faded brown tent cloth on a bare hilltop",
 "HARBOR": "a small harbour with a plain stone quay and one broad, round-bellied wooden merchant ship with one big square cream sail, on a calm blue sea; no towers, no statues",
 "MOUNTR": "a steep mountain road through a wild, rocky gorge with pine trees, under a pale morning sky; no buildings",
})
VO = {"TE": "bm_fable -1", "PH": "bm_lewis -2", "PE": "am_onyx 1", "JB": "bm_daniel", "PA": C['PAUL'].get('voice') or "bm_george 1"}
SP = {('ACT', 15, 1): 'TE', ('ACT', 15, 5): 'PH', ('ACT', 15, 36): 'PA'}
SP.update({('ACT', 15, v): 'PE' for v in range(7, 12)}); SP.update({('ACT', 15, v): 'JB' for v in range(13, 22)})
beats([('ACT', 15, 1, 41)], SP, skip={('ACT', 15, 34)})
REST = " Nobody turns to look at the viewer. No one new enters and no new thing appears. Everything else in the picture, the sky too, is a still painting and stays exactly as it is painted."
def K(i, prompt, motion, tag='T'): S(i, prompt, motion + REST, tag)
def P(i, prompt, tag='I'): S(i, prompt, '', tag)        # a picture without a clip
F = " His lips barely part: his mouth never opens wide and no teeth show."
SH = "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. One person only, shown twice, empty hands. {SHEETBG}."
REF('REF-SILAS', SH % 'SILAS'); REF('REF-JUDAS-BARSABBAS', SH % 'BARSAB')
exec(open(f'episodes/{ID}/pictures.py').read())
_reuse = []; ten = L('s09e02b')
def R(v, still):       # a picture of Acts 10 that Peter retells here (s09e02b); take and clip are filled in by a rebuild once that unit is banked
    s = next(x for x in ten['stills'] if x['id'] == still); clip = [c['id'] for c in ten['clips'] if c['from'] == still][-1:]
    _reuse.append({"id": f"R{v:02d}{'abcdef'[sum(1 for r in _reuse if r['v'] == v)]}", "v": v, "unit": 's09e02b', "still": still, "take": ten['selects'].get(still), "clip": (clip or [''])[0], "tag": 'T', "shows": re.sub(r'[{}]', '', s['prompt'])[:140]})
R(7, 'A34a'); R(8, 'A44a'); R(8, 'A46b'); R(9, 'A48a'); R(14, 'A47a')
NOTES = ["Text: Acts 15:1-33 and 35-41, every word spoken, one beat per verse, cut from the BSB by program. The BSB prints no verse 34 (it stands in a footnote), so the count is 40 verses; that Silas is in Antioch again at 15:40 is not explained in the text and not explained here. Read verse by verse; no slips found. Speakers: N narrator (also the letter of 15:23-29, which many wrote together), TE the men from Judea, PH the believers of the party of the Pharisees, PE Peter, JB James, PA Paul.",
 "Still ids: A, then verse and letter; clips are V-<still id>. Pictures without a clip are held with a slow move at assembly. Tags: T from the text, I inferred, D dramatized.",
 "New sheets: REF-SILAS (returns in Acts 16-18, also the Silvanus of the letters) and REF-JUDAS-BARSABBAS (this chapter only; not the Joseph Barsabbas of 1:23). Their looks are I. PAUL is the sheet of s09e03a, MARK that of s09e02d, JAMES_B of s09e01a, BARNABAS of s09e01b, PETER and JOHN_Z of s08e02b.",
 "Peter's words of 15:7-9 and James's of 15:14 borrow the pictures of Acts 10 (list \"reuse\", unit s09e02b). Rebuild this file after that unit is banked, so that the chosen takes are filled in; before assembly run pipeline/reuse.py.",
 "15:1 and 15:5 the question of circumcision is spoken as written and never pictured; those who ask for it are painted as serious, sincere believers. How this meeting relates to Galatians 2 is not decided. 15:10 the yoke is a wooden ox yoke (I). 15:16-18 the fallen tent of David is a fallen tent that stands again (T, the words of Amos 9), and which building or time is meant is not said. 15:20 and 15:29 the four things are spoken in full; pictured is only a bowl put aside. 15:39 the disagreement is two grave men, no shouting faces and no judgment who was right.",
 "In the film the borrowed pictures R08a and R09a and the stills A08a and A14a are left out (layout.json) so that no picture is too short; A31b likewise. Peter at 15:4 stands for the church, apostles and elders who welcome them (I)."]
finish(ID, 'It Seemed Good to the Holy Spirit', 'Acts 15', C, B, VO, NOTES, ['Every spoken word is Scripture: Acts 15:1–41.', 'The imagery is artistic interpretation.'], m['style'].replace('Judea and Galilee in the first century', 'Judea and Syria in the first century').replace('they are Jewish people of that land, fully dressed', 'they are people of those lands, fully dressed'))
E2 = json.load(open(f'episodes/{ID}/episode.json')); E2['reuse'] = _reuse; json.dump(E2, open(f'episodes/{ID}/episode.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
