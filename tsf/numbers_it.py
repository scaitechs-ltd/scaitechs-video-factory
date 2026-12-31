"""listening check for Italian: the written lines against what an independent recogniser heard; numbers are left out because words and digits differ"""
import difflib, re, unicodedata, say_it
NUM = re.compile(r'^(\d+|[a-z]?\d+[a-z]?|[a-z]|uno|una|due|doppio|zero|punto|virgola|(?:venti|trent|quarant|cinquant|sessant|settant|ottant|novant|cento|mille|duecent|trecent|quattrocent|cinquecent|seicent|settecent|ottocent|novecent|\w*mila|\w*cento)\w*|tre|quattro|cinque|sei|sette|otto|nove|dieci|undici|dodici|tredici|quattordici|quindici|sedici|diciassette|diciotto|diciannove|per|percento)$')
fold = lambda s: re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')).split()
def words(s): return [w for w in fold(say_it.R.sub(' ', s)) if not NUM.match(w)]
def compare(L, heard):
    a, b = words(' '.join(l['say'] for l in L)), words(heard); o = difflib.SequenceMatcher(None, a, b, autojunk=False); ops = [x for x in o.get_opcodes() if x[0] != 'equal']
    hit = sum(x.size for x in o.get_matching_blocks()) / max(1, len(a)); gaps = [(' '.join(a[i:j]), ' '.join(b[x:y])) for _, i, j, x, y in ops if j - i >= 7]
    more = [' '.join(b[x:y]) for _, i, j, x, y in ops if y - x - (j - i) >= 5]
    return dict(match=round(hit, 3), gaps=gaps, more=more, red_flags=[], diff=[(' '.join(a[i:j]), ' '.join(b[x:y])) for _, i, j, x, y in ops][:80], heard=heard[:12000], **{'pass': hit >= .86 and not gaps and not more})
