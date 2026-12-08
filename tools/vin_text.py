"""A page's commentary, cut from the Samantapāsādikā by CST's own paragraph numbers.

  python3 tools/vin_text.py text <book> <page> [<§>]    the page's CST Pāli, paragraph by paragraph
  python3 tools/vin_text.py comm <book> <page>          the labels of the page's part, with each one's first words
  python3 tools/vin_text.py comm <book> <page> <label>  one label's text

The commentary (tools/books.py 'cst_a'; read here from cstall/) follows the mūla's chapters and carries the mūla's
paragraph numbers (read 2026-12-07 for the Bhikkhunīvibhaṅgavaṇṇanā's Pārājikakaṇḍa: 656, 657-8, 659, 660, 662, 663,
664 … 676; some numbers have no comment, and "657-8" covers two). The part of a page is the text from the commentary's
chapter heading of the same number as the mūla's to its next chapter heading. Inside it
  'intro'     what stands before the first numbered paragraph (opening verses, the first rule's heading)
  '<label>'   a numbered paragraph with the unnumbered paragraphs after it, up to the next number or rule heading
  'end'       what stands after the last rule's own closing line (the comment on the kaṇḍa's recitation formula)
and 'rule' gives, for each label, the rule heading it stands under ("1. Paṭhamapārājikasikkhāpadavaṇṇanā").
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS
import cst_vin, cstq_lines

NUM = re.compile(r'^(\d+(?:-\d+)?) \. (.*)$')
HEAD = re.compile(r'^\d+(?:-\d+)*\. \S*vaṇṇanā$')
SHORT_END = re.compile(r'^\S+\.$')                 # "Catutthapārājikaṃ.": a rule's own closing line

def comm_head(book, head):
    """The commentary's chapter heading for a mūla chapter heading."""
    if book == 'bhi':
        return head.replace('(bhikkhunīvibhaṅgo)', '(bhikkhunīvibhaṅgavaṇṇanā)')
    sys.exit(f'{book}: the commentary\'s chapter headings have not been read yet (tools/vin_text.py comm_head)')

def comm_part(book, n):
    cfg = BOOKS[book]
    C = cst_vin.chapters(book)
    k = cfg['plan'][n - 1][1]
    if cfg['plan'][n - 1][0] != 'chapter':
        sys.exit(f'{book} {n}: the commentary of a page of this kind is not read yet')
    L = cstq_lines.lines(cfg['cst_a'])
    h = comm_head(book, C[k - 1][0])
    hs = [i for i, x in enumerate(L) if x == h]
    if len(hs) != 1:
        sys.exit(f'{cfg["cst_a"]}: the heading "{h}" stands {len(hs)} times')
    nxt = comm_head(book, C[k][0]) if k < len(C) else None
    j = next((i for i in range(hs[0] + 1, len(L)) if L[i] == nxt), None) if nxt else len(L)
    if j is None:
        sys.exit(f'{cfg["cst_a"]}: no next heading "{nxt}"')
    body = [x for x in L[hs[0] + 1:j] if x.strip()]
    ends = [i for i, x in enumerate(body) if SHORT_END.match(x) and not NUM.match(x)]
    cut = ends[-1] + 1 if ends else len(body)
    parts, rule, cur, cur_rule, order = {'intro': []}, {}, 'intro', None, ['intro']
    for x in body[:cut]:
        if HEAD.match(x):
            cur_rule = x
            if cur == 'intro':
                continue
            cur = None
            continue
        m = NUM.match(x)
        if m:
            cur = m.group(1)
            if cur in parts:
                sys.exit(f'{cfg["cst_a"]} {book} {n}: the number {cur} twice')
            parts[cur] = [m.group(2)]; rule[cur] = cur_rule; order.append(cur)
        elif cur is None:
            sys.exit(f'{cfg["cst_a"]} {book} {n}: text between a rule heading and its first number: {x[:50]}')
        else:
            parts[cur].append(x)
    parts['end'] = body[cut:]; order.append('end')
    return {'parts': {k: '\n'.join(v) for k, v in parts.items()}, 'rule': rule, 'order': order, 'head': h}

def page_text(book, n, label=None):
    """The page's CST Pāli from its data file, paragraph by paragraph (variant notes kept, bold marks dropped)."""
    import json
    cfg = BOOKS[book]
    d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', book,
                                    f'{cfg["page"]}-{n}.json'), encoding='utf-8'))
    out = []
    for r in d['rows']:
        for u in r['cst']:
            if label and u['label'] != label: continue
            if u.get('title'): out.append(f'== {u["title"]}')
            out.append(f'§{u["label"]} ' + ' / '.join(cst_vin.plain(t) for st in u['stanzas'] for _, t in st))
    if not label: out.append('CLOSING: ' + ' / '.join(d['end']['pali']))
    return '\n'.join(out)

if __name__ == '__main__':
    if sys.argv[1] == 'text':
        print(page_text(sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else None)); sys.exit(0)
    P = comm_part(sys.argv[2], int(sys.argv[3]))
    if len(sys.argv) > 4:
        print(P['parts'][sys.argv[4]])
    else:
        for k in P['order']:
            print(f'{k:8} {P["rule"].get(k) or "":44} {len(P["parts"][k].split()):5} words  {P["parts"][k][:60]}')
