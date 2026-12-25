#!/usr/bin/env python3
"""Builds story-spine.json: the whole Bible in story order as seasons, episodes and sequences of about 8 minutes.
Each part of an episode is a list of chapter spans split into n sequences balanced by verse count. Edit EPISODES and re-run."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bsb
E = []   # (season, episode title, [(spans, n_sequences, note)], also)
def ep(season, title, parts, also=''): E.append((season, title, parts, also))
S = ['', 'Beginnings', 'Patriarchs', 'Exodus and Wilderness', 'Conquest and Judges', 'United Kingdom', 'Divided Kingdom and Prophets', 'Exile and Return', 'Gospels', 'Acts and Letters', 'Revelation']
ep(1, 'Creation and the Fall', [('GEN 1-3', 5, '')])
ep(1, 'Cain to the Flood', [('GEN 4-9', 5, '')])
ep(1, 'Babel and the Nations', [('GEN 10-11', 2, 'Genealogies as a map and family-tree montage.')])
ep(2, 'The Call of Abraham', [('GEN 12-17', 5, '')])
ep(2, 'Sodom and the Son of Promise', [('GEN 18-24', 6, '')])
ep(2, 'Jacob', [('GEN 25-36', 7, '')])
ep(2, 'Joseph', [('GEN 37-45', 6, '')])
ep(2, 'Israel in Egypt', [('GEN 46-50', 3, '')])
ep(2, 'Job', [('JOB 1-42', 4, 'Placement is a logged decision: set in the patriarchal age by tradition; the text gives no date. Speeches by selected verses.')])
ep(3, 'Moses and the Plagues', [('EXO 1-11', 6, '')])
ep(3, 'Passover and the Sea', [('EXO 12-18', 5, '')])
ep(3, 'Sinai', [('EXO 19-24, EXO 32-34', 5, '')])
ep(3, 'Tabernacle and Holiness', [('EXO 25-31, EXO 35-40', 2, 'Show the tabernacle being built to the pattern given.'), ('LEV 1-27', 2, 'Selected laws and the Day of Atonement; Nadab and Abihu.')])
ep(3, 'In the Wilderness', [('NUM 1-36', 7, 'Narrative chapters carry the story; censuses as montage.')])
ep(3, 'The Farewell of Moses', [('DEU 1-34', 4, 'Selected verses from the speeches; the death of Moses.')])
ep(4, 'Joshua', [('JOS 1-24', 6, 'Land allotments as a map montage.')])
ep(4, 'The Judges', [('JDG 1-12', 6, '')])
ep(4, 'Samson and the Days Without a King', [('JDG 13-21', 4, 'Chapters 19-21: violence implied, never shown.')])
ep(4, 'Ruth', [('RUT 1-4', 3, '')])
ep(5, 'Samuel and Saul', [('1SA 1-15', 6, '')])
ep(5, 'David Rises', [('1SA 16-31', 7, 'Reuse refs REF-DAVID, REF-SAUL, REF-GOLIATH and the pilot p02 material for chapter 17.')], also='Psalms tied to these events by their titles (e.g. PSA 34, 52, 54, 56, 57, 59).')
ep(5, 'David the King', [('2SA 1-10', 5, '')], also='1CH 11-17')
ep(5, 'David, Bathsheba and Absalom', [('2SA 11-24', 6, 'Bathsheba: implied, never shown.')], also='PSA 51, PSA 3; 1CH 21-29')
ep(5, 'Songs of Israel', [('PSA 1-150', 4, 'A selection of whole psalms across the five books (e.g. 1, 2, 8, 19, 22, 23, 27, 46, 90, 103, 110, 118, 121, 139, 150). Sung-poem feel: landscape and worship imagery.')])
ep(5, 'Solomon', [('1KI 1-11', 4, ''), ('PRO 1-31', 1, 'Selected proverbs as short vignettes.'), ('ECC 1-12, SNG 1-8', 1, 'Selected verses. Song of Songs: garden and vineyard imagery only.')], also='2CH 1-9')
ep(6, 'The Kingdom Divides; Elijah', [('1KI 12-22', 6, '')], also='2CH 10-20')
ep(6, 'Elisha and the Northern Kings', [('2KI 1-14', 6, ''), ('JON 1-4', 1, ''), ('AMO 1-9, HOS 1-14', 2, 'Selected oracles placed in the reign of Jeroboam II. Hosea: marriage told with restraint.')], also='2CH 21-25')
ep(6, 'The Fall of Israel; Isaiah and Hezekiah', [('2KI 15-20', 3, ''), ('ISA 1-39, MIC 1-7', 3, 'Selected oracles; Isaiah 6, 7, 9, 11; Micah 5-6.')], also='2CH 26-32')
ep(6, 'Comfort My People', [('ISA 40-66', 3, 'Selected passages including Isaiah 40, 52-53, 55, 61, 65.')])
ep(6, 'Josiah to the Fall of Jerusalem', [('2KI 21-25', 3, ''), ('JER 1-52', 3, 'Narrative chapters and selected oracles.'), ('JOL 1-3, NAM 1-3, HAB 1-3, ZEP 1-3, OBA 1', 1, 'One short selection from each. The date of Joel is uncertain; logged decision.'), ('LAM 1-5', 1, '')], also='2CH 33-36')
ep(7, 'Ezekiel by the River', [('EZK 1-48', 4, 'Visions in light and cloud; no face for God. Selected chapters 1-3, 10-11, 34, 36-37, 40-48.')])
ep(7, 'Daniel', [('DAN 1-12', 5, '')])
ep(7, 'The Return', [('EZR 1-10, HAG 1-2, ZEC 1-14', 5, 'Haggai and Zechariah placed at the temple rebuilding (Ezra 5-6).'), ('EST 1-10', 3, '')])
ep(7, 'The Wall and the Last Prophet', [('NEH 1-13, MAL 1-4', 4, 'End on the 400 silent years.')])
ep(8, 'The Word Became Flesh', [('LUK 1-2, MAT 1-2, JHN 1', 4, 'Harmony: Luke 1, Matthew 1, Luke 2, Matthew 2; John 1:1-18 as prologue.')])
ep(8, 'Baptism, Temptation, First Disciples', [('MAT 3-4, JHN 1-4, LUK 3-5', 5, '')])
ep(8, 'The Sermon on the Mount and Galilee', [('MAT 5-9, LUK 6-7', 5, '')])
ep(8, 'Parables and Wonders', [('MAT 10-15, MRK 4-7, LUK 8', 5, '')])
ep(8, 'Who Do You Say I Am', [('MAT 16-20, LUK 9-19, JHN 5-10', 6, '')])
ep(8, 'Lazarus and the Road to Jerusalem', [('JHN 11-12, MAT 21-25', 5, '')])
ep(8, 'The Upper Room to the Cross', [('JHN 13-19, MAT 26-27, LUK 22-23', 6, 'Crucifixion with restraint: no gore.')])
ep(8, 'He Is Risen', [('MAT 28, LUK 24, JHN 20-21, ACT 1', 4, 'Acts 1:1-11 for the ascension only.')])
ep(9, 'Pentecost and the First Church', [('ACT 1-7', 5, ''), ('JAS 1-5', 1, 'Selected verses, placed in the Jerusalem church.')])
ep(9, 'Saul on the Damascus Road', [('ACT 8-12', 4, '')])
ep(9, 'To the Ends of the Earth', [('ACT 13-18', 4, ''), ('GAL 1-6, 1TH 1-5, 2TH 1-3', 2, 'Selected verses, shown being written and read aloud in the churches.')])
ep(9, 'Ephesus to Rome', [('ACT 19-28', 4, ''), ('1CO 1-16, 2CO 1-13, ROM 1-16', 3, 'Selected passages (1 Corinthians 13, 15; Romans 1, 3, 5, 8, 12).')])
ep(9, 'The Last Letters', [('EPH 1-6, PHP 1-4, COL 1-4, PHM 1', 2, ''), ('1TI 1-6, TIT 1-3, 2TI 1-4, HEB 1-13', 2, ''), ('1PE 1-5, 2PE 1-3, 1JN 1-5, 2JN 1, 3JN 1, JUD 1', 2, '')])
ep(10, 'The Revelation', [('REV 1-22', 5, 'Show what John says he saw, without choosing an interpretive school.')])

# Season 8 (reworked 25 Dec 2026): a scene-level harmony of the four Gospels. Each event is told once, from the Gospel(s) named. Each entry is
# (episode title, [(verse passages, note), ...]). The order between the Gospels is a logged decision, not a claim about chronology.
H=[
('The Word Became Flesh',[
 ('JHN 1:1-5, LUK 1:5-38','Prologue, Zechariah in the temple, the angel and Mary.'),
 ('LUK 1:39-58, LUK 1:62-66, LUK 1:76-80, MAT 1:18-25','Mary and Elizabeth, the birth of John, Joseph\'s dream.'),
 ('LUK 2:1-40','The birth of Jesus, the shepherds, Simeon and Anna.'),
 ('MAT 2:1-23, LUK 2:41-52, JHN 1:14','The Magi, the flight to Egypt, the boy in the temple.')]),
('Baptism, Temptation, First Disciples',[
 ('MAT 3:1-17, MAT 4:1-11, JHN 1:29-34','John the Baptist, the baptism, the temptation.'),
 ('JHN 1:35-51, JHN 2:1-22','The first disciples, Cana, the first Passover (John places a cleansing of the temple here; Matthew\'s is in s08e06c. Both are shown where the text puts them).'),
 ('JHN 3:1-21, JHN 3:26-30, JHN 4:3-26','Nicodemus; the woman at the well.'),
 ('JHN 4:27-30, JHN 4:39-42, LUK 4:14-30, LUK 5:1-11, MRK 1:21-28','Samaria believes, Nazareth rejects him, the great catch of fish, Capernaum.')]),
('The Sermon on the Mount and Galilee',[
 ('MRK 1:29-45, MRK 2:1-17, MRK 3:1-6','Healings in Capernaum, the leper, the paralytic, Levi, the withered hand.'),
 ('LUK 6:12-16, MAT 5:1-20, MAT 5:38-48, MAT 6:1-4','The Twelve; the Sermon on the Mount, first half.'),
 ('MAT 6:5-15, MAT 6:19-34, MAT 7:1-14, MAT 7:24-29','The Sermon on the Mount, second half.'),
 ('MAT 8:5-13, LUK 7:11-23, LUK 7:36-50','The centurion, the widow of Nain, John\'s question, the woman who loved much.')]),
('Parables and Wonders',[
 ('MAT 12:22-28, MRK 3:31-35, MAT 13:1-9, MAT 13:18-33, MAT 13:44-50','Beelzebul, his mother and brothers, the parables by the lake.'),
 ('MRK 4:35-41, MRK 5:1-43','The storm, Legion, the woman who touched his cloak, Jairus\'s daughter.'),
 ('MRK 6:7-32, JHN 6:5-15, MAT 14:22-33','The Twelve sent out, the death of John the Baptist (never shown), the five thousand, walking on the water.'),
 ('JHN 5:1-18, JHN 6:24-40, JHN 6:60-69, MAT 15:21-31','The pool of Bethesda (John ties it to an unnamed feast), the bread of life, the Canaanite woman.')]),
('Who Do You Say I Am',[
 ('MRK 8:22-26, MAT 16:13-28, MAT 17:1-20','The blind man of Bethsaida, Peter\'s confession, the transfiguration (follow the text\'s own description), the boy healed.'),
 ('MAT 18:1-5, MAT 18:10-14, MAT 18:21-35, LUK 9:51-62, LUK 10:25-42','Greatness, the lost sheep, the unforgiving servant, the road to Jerusalem, the good Samaritan, Mary and Martha.'),
 ('JHN 8:2-12, JHN 8:31-36, JHN 9:1-17, JHN 9:24-38','The woman accused (BSB prints 7:53-8:11 with a note that early manuscripts lack it: log this in the notes), the light of the world, the man born blind.'),
 ('JHN 10:1-18, JHN 10:27-30, LUK 11:1-13, LUK 12:13-31','The good shepherd, teaching on prayer, the rich fool, the ravens and the lilies.'),
 ('LUK 13:10-17, LUK 14:15-24, LUK 15:1-32','The bent woman, the great banquet, the lost sheep, the lost coin, the lost son.'),
 ('LUK 16:19-31, LUK 17:11-19, LUK 18:9-17, MAT 19:16-26, MAT 20:1-16','The rich man and Lazarus, ten lepers, the Pharisee and the tax collector, the children, the rich young man, the vineyard workers.')]),
('Lazarus and the Road to Jerusalem',[
 ('JHN 11:1-53','The raising of Lazarus.'),
 ('MAT 20:17-28, LUK 18:35-43, LUK 19:1-10, JHN 12:1-8, LUK 19:28-44','The third warning, Bartimaeus, Zacchaeus, the anointing at Bethany, the entry into Jerusalem.'),
 ('MRK 11:12-19, MAT 21:33-46, MAT 22:15-22, MAT 22:34-40, MRK 12:41-44, MAT 23:1-12, MAT 23:37-39','The fig tree, the temple cleared, the tenants, taxes to Caesar, the greatest commandment, the widow\'s coins, the lament over Jerusalem.'),
 ('MAT 24:1-14, MAT 24:29-42, MAT 25:1-13, MAT 25:31-46','The Mount of Olives. Show what the words say; do not choose an interpretive school.')]),
('The Upper Room to the Cross',[
 ('MAT 26:3-5, MAT 26:14-16, LUK 22:7-20, JHN 13:1-30','Judas, the Passover prepared, the supper, the washing of feet.'),
 ('JHN 13:31-38, JHN 14:1-14, JHN 15:1-13, JHN 16:32-33, JHN 17:1-5, JHN 17:20-26','The farewell words and the prayer.'),
 ('MAT 26:36-75, LUK 22:49-51','Gethsemane, the arrest, the council, Peter\'s denial.'),
 ('MAT 27:1-10, JHN 18:28-40, LUK 23:6-12, JHN 19:1-16','Judas (his death is spoken, never pictured), Pilate, Herod, the sentence. Flogging implied, never shown.'),
 ('LUK 23:26-49, JHN 19:23-30, MAT 27:45-54, JHN 19:38-42, MAT 27:62-66','The crucifixion and burial, with restraint: no gore, no nails going in.')]),
('He Is Risen',[
 ('MAT 28:1-10, JHN 20:1-18, MAT 28:11-15, LUK 24:13-24','The empty tomb, Mary Magdalene, the guards, the road to Emmaus begins.'),
 ('LUK 24:25-43, JHN 20:21-31, JHN 21:1-14','Emmaus, the upper room, Thomas, the lakeshore. After the resurrection the wounds of John 20:27 are visible.'),
 ('JHN 21:15-25, MAT 28:16-20, ACT 1:3-11, LUK 24:52-53','Peter restored, the commission, the ascension.')]),
]
GNOTE = 'Speak only the listed verses (they are chosen, not to be widened): about 13 spoken words per still, at most about 85 stills.'
def harmony(units):
    out = []
    for e, (title, us) in enumerate(H, 1):
        for k, (p, n) in enumerate(us):
            ps, v = p.split(', '), 0
            for x in ps:
                b, c, a, z = re.match(r'(\w+) (\d+):(\d+)(?:-(\d+))?$', x).groups()
                v += len([i for i in range(int(a), int(z or a) + 1) if str(i) in bsb.db()[b][c]])
            out.append(dict(id=f's08e{e:02d}{chr(97 + k)}', season=8, season_title=S[8], episode=e, episode_title=title, part=f'{k + 1}/{len(us)}', passages=ps, verses=v, also='', notes=n + ' ' + GNOTE))
    i = next(i for i, u in enumerate(units) if u['season'] == 8)
    return units[:i] + out + [u for u in units[i:] if u['season'] != 8]

def chapters(spans):
    out = []
    for sp in [x.strip() for x in spans.split(',')]:
        m = re.match(r'(\w+) (\d+)(?:-(\d+))?$', sp); b, a, z = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
        for c in range(a, z + 1): out.append((b, c, len([k for k in bsb.db()[b][str(c)] if k != 'title'])))
    return out
def split(chs, n):
    total = sum(c[2] for c in chs); groups, cur, acc = [], [], 0
    for i, c in enumerate(chs):
        cur.append(c); acc += c[2]; left = len(chs) - i - 1; need = n - len(groups) - 1
        if need > 0 and (acc >= total * (len(groups) + 1) / n or left == need): groups.append(cur); cur = []
    groups.append(cur); return [g for g in groups if g]
def label(g):
    out = []; 
    for b, c, _ in g:
        if out and out[-1][0] == b and out[-1][2] == c - 1: out[-1][2] = c
        else: out.append([b, c, c])
    return [f'{b} {a}' + (f'-{z}' if z != a else '') for b, a, z in out]
units, ecount = [], {}
for season, title, parts, also in E:
    ecount[season] = ecount.get(season, 0) + 1; k = 0
    seqs = [(label(g), note, sum(c[2] for c in g)) for spans, n, note in parts for g in split(chapters(spans), n)]
    for passages, note, verses in seqs:
        units.append(dict(id=f's{season:02d}e{ecount[season]:02d}{chr(97 + k)}', season=season, season_title=S[season], episode=ecount[season], episode_title=title,
                          part=f'{k + 1}/{len(seqs)}', passages=passages, verses=verses, also=also, notes=note)); k += 1
units = harmony(units)
# Arjun, 11 Nov 2026: keep 1080p clips and cover fewer books. The credits pay for about 150 sequences, so the core story is queued
# first, in story order; everything else follows and is generated only if budget remains.
def core(u):
    s, e = u['season'], u['episode']
    return (s == 1 or s == 8 or s == 10 or (s == 2 and e <= 5) or (s == 3 and e <= 3) or (s == 5 and e <= 4)
            or (s == 9 and all(p.startswith('ACT') for p in u['passages'])))
for u in units: u['tier'] = 1 if core(u) else 2
order = [u for u in units if u['tier'] == 1] + [u for u in units if u['tier'] == 2]
json.dump(dict(units=order), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'story-spine.json'), 'w'), indent=1, ensure_ascii=False)
books = {p.split()[0] for u in units for p in u['passages']} | {b for u in units for b in re.findall(r'\b([1-3]?[A-Z]{2,3})\b', u['also'])}
print(sum(u['tier'] == 1 for u in units), 'core sequences of', len(units), 'sequences,', len({(u['season'], u['episode']) for u in units}), 'episodes | books not covered:', sorted(set(bsb.db()) - books))
