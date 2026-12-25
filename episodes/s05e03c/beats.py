"""Beats: cut from the BSB by program: narrator outside the double quotation marks, the listed speakers inside, in order."""
import sys, re
sys.path.insert(0, 'pipeline'); import bsb
BEATS = []; opened = [False, None]
def cut(b, c, v, sp=(), a=None, z=None, sfx=''):
    """sp: speakers of the quotations of this verse in order; a/z: verbatim words where the excerpt starts / stops (inclusive)"""
    t = bsb.verses(b, c, v, v); full = t
    i = t.index(a) if a else 0; j = t.index(z) + len(z) if z else len(t)
    sp = list(sp); cur = opened[1] if opened[0] else None; segs = []; buf = ''; start = 0
    if a and '“' in t[:i] and t[:i].count('“') > t[:i].count('”'): cur = sp.pop(0) if sp else cur
    def flush():
        nonlocal buf
        s = buf.strip(); buf = ''
        if s: segs.append({'sp': cur or 'N', 'text': s})
    for ch in t[i:j]:
        if ch == '“': flush(); cur = sp.pop(0)
        elif ch == '”': flush(); cur = None
        else: buf += ch
    flush(); opened[0] = cur is not None and j == len(t); opened[1] = cur
    assert not sp, (b, c, v, sp)
    BEATS.append({'id': f"{ {'2SA': 'b', '1CH': 'c'}[b]}{c}_{v:02d}{sfx}", 'ref': {'book': b, 'ch': c, 'v': [v, v]}, 'segs': segs})
S2 = lambda c, v, *sp, **k: cut('2SA', c, v, sp, **k)
CH = lambda c, v, *sp, **k: cut('1CH', c, v, sp, **k)
for v in range(1, 8): S2(4, v)
S2(4, 8, 'R'); S2(4, 9, 'D'); S2(4, 10); S2(4, 11); S2(4, 12)
S2(5, 1, 'T'); S2(5, 2); [S2(5, v) for v in (3, 4, 5)]; S2(5, 6, 'J', 'J'); S2(5, 7); S2(5, 8, 'D', 'N')
CH(11, 6, 'D')
for v in range(9, 19): S2(5, v)
S2(5, 19, 'D', 'G', 'G'); S2(5, 20, 'D'); S2(5, 21); CH(14, 12); S2(5, 22); S2(5, 23, 'G'); S2(5, 24); S2(5, 25)
for v in range(1, 9): S2(6, v)
S2(6, 9, 'D'); S2(6, 10); S2(6, 11); S2(6, 12, 'H', z='because of the ark of God.”', sfx='a')
CH(15, 2, 'D'); CH(15, 12, 'D'); CH(15, 13); CH(15, 14); CH(15, 16)
S2(6, 12, a='So David went', sfx='b'); CH(15, 15); S2(6, 13); S2(6, 14); S2(6, 15); S2(6, 16); S2(6, 17); S2(6, 18)
S2(6, 19, z='and a raisin cake.', sfx='a')
CH(16, 7); CH(16, 8, 'A'); CH(16, 9); CH(16, 10); 
opened[:] = [True, 'A']
for v in (23, 24, 31, 32, 33, 34): CH(16, v)
CH(16, 36, 'T', 'T')
S2(6, 19, a='And all the people departed', sfx='b')
S2(6, 20, 'M', 'M'); S2(6, 21, 'D'); S2(6, 22); S2(6, 23)
# every word of 2 Samuel 4-6 is spoken
def words(s): return re.findall(r"[A-Za-z’\-]+", s)
said = {}
for b in BEATS:
    r = b['ref']; said.setdefault((r['book'], r['ch'], r['v'][0]), []).extend(w for s in b['segs'] for w in words(s['text']))
for (b, c, v), w in said.items():
    assert w == words(bsb.verses(b, c, v, v)), (b, c, v)
for c, n in ((4, 12), (5, 25), (6, 23)):
    for v in range(1, n + 1): assert ('2SA', c, v) in said, (c, v)
if __name__ == '__main__':
    for b in BEATS: print(b['id'], [(s['sp'], s['text']) for s in b['segs']])
    print(sum(len(s['text'].split()) for b in BEATS for s in b['segs']), 'words')
