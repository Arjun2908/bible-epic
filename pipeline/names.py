"""How the names of the Bible are spoken. The voice model guesses names by English spelling rules (Job like a job, Leah as Lee, Pilate as pill-ate);
names.txt says them as British readers do. phon(text, lang) gives the sounds of a whole line with its names put right, for Kokoro's create(..., is_phonemes=True)."""
import os, re
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__)); NAMES = dict(l.split() for l in open(os.path.join(HERE, 'names.txt'), encoding='utf-8') if l.strip())
FIND = re.compile(r"\b(" + '|'.join(sorted(map(re.escape, NAMES), key=len, reverse=True)) + r")(['’]s?)?(?!\w)")
@lru_cache(None)
def _tok():
    from kokoro_onnx.tokenizer import Tokenizer
    return Tokenizer()
@lru_cache(None)
def _raw(t, lang): return _tok().phonemize(t, lang).strip()
def _loose(p): return '[ˈˌ]?'.join(re.escape(c) for c in re.sub('[ˈˌ]', '', p))
def phon(text, lang='en-gb', missed=None):
    """The line is spoken as a whole, and each name is then found in it by its wrong sound, in order. Where that fails, the line is spoken in pieces around the name."""
    M = list(FIND.finditer(text)); p = _raw(text, lang); at = 0
    for m in M:
        w = _raw(m[1], lang); right = NAMES[m[1]]; q = re.search('(?<![a-zɑ-ʒː])[ˈˌ]?' + _loose(w), p[at:])
        if not q: break
        s = at + q.start(); p = p[:s] + right + p[at + q.end():]; at = s + len(right)
    else: return p
    if missed is not None: missed.append(m[0])
    out = []; z = 0
    for m in M:
        a = text[z:m.start()]; out += [_say(a, lang), NAMES[m[1]]]; z = m.end(1)
        if m[2] and m[2][1:]: out.append('ɪz' if re.search('[szʃʒ]$', NAMES[m[1]]) else 's' if re.search('[ptkfθ]$', NAMES[m[1]]) else 'z'); z = m.end()
    return re.sub(r' +([,.;:!?])', r'\1', ''.join(out + [_say(text[z:], lang)])).strip()
def _say(a, lang):
    if not re.search(r'\w', a): return a
    return (' ' if a[0] == ' ' else '') + _raw(a, lang) + (' ' if a[-1] == ' ' else '')
