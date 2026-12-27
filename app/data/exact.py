"""The words on the screen, letter for letter as printed. The scripts of the films dropped quotation marks, and in 14 passages the films leave words out,
because the first copy of the text was damaged there. tables/bsb.json.gz is a clean copy of the Berean Standard Bible (public domain, CC0), checked against
a second one: github.com/BibleAquifer/BereanStandardBible. usage: segs(book, chapter, (first, last), [spoken text, ...]) -> [printed text, ...]"""
import re,json,gzip,os,difflib,collections
REF=json.load(gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tables','bsb.json.gz'),'rt',encoding='utf-8'))
WORD=re.compile(r"[A-Za-z0-9]+(?:[’'][A-Za-z0-9]+)*[’']?"); stats=collections.Counter()
norm=lambda w:w.lower().replace('’',"'").strip("'")
def words(t): return [(m.start(),m.end(),norm(m[0])) for m in WORD.finditer(t)]
def verse(b,c,v): return REF[b][f'{c}:{v}']
def verses(b,c,a,z): return re.sub(r'\s+',' ',' '.join(REF[b].get(f'{c}:{v}','') for v in range(a,z+1))).strip()
def cut(t,ws,i): # where word i begins, with the marks that open before it
    if i>=len(ws): return len(t)
    k=ws[i][0]
    while k>0 and t[k-1] in '“‘([': k-=1
    return k
# seven passages where the damaged first copy, and so the voice, says something the BSB never said: the screen shows the printed words
MEND={('1SA',10,11),('1SA',14,21),('1SA',25,26),('2SA',24,22),('2KI',8,1),('ACT',11,18),('REV',1,19)}
def segs(b,c,v,spoken,older=None):
    if any((b,c,x) in MEND for x in range(v[0],v[1]+1)): older=None
    S=[[w for *_,w in words(s)] for s in spoken]; flat=[w for s in S for w in s]
    for name,t in (('printed',verses(b,c,*v)),('older',older or '')):
        ws=words(t); W=[w for *_,w in ws]; n=len(flat)
        for a in range(0,len(W)-n+1):
            if W[a:a+n]==flat:
                stats[name]+=1; out=[]; k=a
                for s in S: out.append(t[cut(t,ws,k):cut(t,ws,k+len(s))].strip()); k+=len(s)
                return out
    # the voice leaves words out or says them wrongly: show the whole verse; what is not spoken stays with the words before it
    t=verses(b,c,*v); ws=words(t); W=[w for *_,w in ws]; stats['restored']+=1; at=[None]*len(flat)
    for op,i,j,k,l in difflib.SequenceMatcher(None,flat,W,autojunk=False).get_opcodes():
        if op=='equal': at[i:j]=range(k,l)
        elif op=='replace': at[i:j]=[k]*(j-i)
    out=[]; q=0; n=0; prev=0
    for s in S:
        n+=len(s); e=len(W) if n>=len(flat) else next((x for x in at[n:] if x is not None),len(W)); out.append(t[cut(t,ws,prev) if prev else 0:cut(t,ws,e)].strip()); prev=e
    return out
