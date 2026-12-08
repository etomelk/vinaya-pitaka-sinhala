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
  'm…'        on the bhikkhunīs' pages 14 and 15 only: the Bhikkhuvibhaṅgavaṇṇanā's comment on the bhikkhus' Sekhiyas
              and Adhikaraṇasamathā, by the bhikkhus' paragraph numbers (see maha_part)
and 'rule' gives, for each label, the rule heading it stands under ("1. Paṭhamapārājikasikkhāpadavaṇṇanā").
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS
import cst_vin, cstq_lines

NUM = re.compile(r'^(\d+(?:-\d+)?) \. (.*)$')
HEAD = re.compile(r'^(?:\d+(?:-\d+)*\. )?\S+vaṇṇanā$')   # a rule's heading; unnumbered in the bhikkhunīs' Nissaggiya and Pāṭidesanīya
VAGGA = re.compile(r'^(\d+)\. \S+vaggo$')                  # a vagga's name, a line of its own ("7. Gabbhinivaggo")
TRAILER = re.compile(r'^Samantapāsādikāya vinayasaṃvaṇṇanāya|niṭṭhit(ā|aṃ|o)\.$')
SHORT_END = re.compile(r'^\S+\.$')                 # "Catutthapārājikaṃ.": a rule's own closing line

def comm_head(book, head):
    """The commentary's chapter heading for a mūla chapter heading."""
    if book == 'bhi':
        return head.replace('(bhikkhunīvibhaṅgo)', '(bhikkhunīvibhaṅgavaṇṇanā)')
    if book == 'pct':
        # read 2026-12-08: the Pācittiya-aṭṭhakathā's chapter headings are the mūla's ("5. Pācittiyakaṇḍaṃ" …), but the
        # last is "8. Sattādhikaraṇasamathā" for the mūla's "8. Adhikaraṇasamathā"
        return {'8. Adhikaraṇasamathā': MAHA_ADHI}.get(head, head)
    sys.exit(f'{book}: the commentary\'s chapter headings have not been read yet (tools/vin_text.py comm_head)')

# The Bhikkhunīvibhaṅgavaṇṇanā (read 2026-12-08) has chapter headings for kaṇḍas 1–5 only. After the Pāṭidesanīya's
# closing lines it has six verse lines that say the Sekhiyas and the Adhikaraṇasamathā are explained as in the
# Mahāvibhaṅga and get no comment of their own: those lines are the whole part ('intro') of pages 14 and 15.
BHI_LAST = '5. Pāṭidesanīyakaṇḍaṃ (bhikkhunīvibhaṅgavaṇṇanā)'
BHI_END = 'Pāṭidesanīyakaṇḍaṃ niṭṭhitaṃ.'
BHI_CLOSE = 'Samantapāsādikāya vinayasaṃvaṇṇanāya'

# The comment those verses point to (read 2026-12-08): the Bhikkhuvibhaṅgavaṇṇanā's "7. Sekhiyakaṇḍaṃ" (an opening
# verse after the first vagga's heading; paragraphs with the bhikkhus' numbers 576–653, some numbers without a comment,
# "596-8" over three; each vagga closed "Paṭhamo vaggo." …; after "Sattamo vaggo." a miscellany on the rules' origins)
# and its "8. Sattādhikaraṇasamathā" (one paragraph, 655). They are the labels 'm…' of the bhikkhunīs' pages 14 and
# 15: 'mintro', 'm576' … 'm653', 'mend'; 'm655'. The numbers are the Mahāvibhaṅga's, not the page's.
MAHA_SEKH, MAHA_SEKH_END, MAHA_ADHI, MAHA_ADHI_END = ('7. Sekhiyakaṇḍaṃ', 'Sekhiyavaṇṇanā niṭṭhitā.', '8. Sattādhikaraṇasamathā',
                                                      'Samantapāsādikāya vinayasaṃvaṇṇanāya')
MAHA_VHEAD = re.compile(r'^(\d)\. (\S+vaggavaṇṇanā)$')
MAHA_VEND = re.compile(r'^\S+ vaggo\.$')
MAHA_NAME = 'Samantapāsādikā, Bhikkhuvibhaṅgavaṇṇanā'

def maha_part(L, k, P):
    """Adds the Bhikkhuvibhaṅgavaṇṇanā's Sekhiya (k = 6) or Adhikaraṇasamatha (k = 7) part to P, labels 'm…'."""
    for h in (MAHA_SEKH, MAHA_ADHI):
        if L.count(h) != 1: sys.exit(f'vin02a1: the heading "{h}" stands {L.count(h)} times')
    if k == 7:
        a = L.index(MAHA_ADHI); b = L.index(MAHA_ADHI_END, a)
        body = [x for x in L[a + 1:b] if x.strip()]
        m = NUM.match(body[0]) if len(body) == 1 else None
        if not m or m.group(1) != '655': sys.exit('vin02a1: the Sattādhikaraṇasamathā part is not the one paragraph 655')
        P['parts']['m655'] = m.group(2); P['order'].append('m655')
        P['cite']['m655'] = f'{MAHA_NAME}, Sattādhikaraṇasamathā §655'
        return P
    a = L.index(MAHA_SEKH); b = L.index(MAHA_SEKH_END, a)
    if b > L.index(MAHA_ADHI): sys.exit('vin02a1: the Sekhiya part does not end before the Adhikaraṇasamathā')
    cur, vh, nv, ended = 'mintro', None, 0, 0
    parts = {'mintro': []}; order = ['mintro']
    for x in L[a + 1:b]:
        if not x.strip(): continue
        m = MAHA_VHEAD.match(x)
        if m:
            nv += 1
            if int(m.group(1)) != nv or (nv > 1 and ended != nv - 1): sys.exit(f'vin02a1: the Sekhiya vagga headings are out of order at "{x}"')
            vh = m.group(2); continue
        if MAHA_VEND.match(x):
            ended += 1
            if ended != nv: sys.exit(f'vin02a1: a vagga closing line out of place: "{x}"')
            cur = 'mend' if nv == 7 else None
            if cur: parts[cur] = []; order.append(cur)
            continue
        m = NUM.match(x)
        if m:
            if cur == 'mend': sys.exit('vin02a1: a number after the seventh vagga\'s closing line')
            cur = 'm' + m.group(1)
            if cur in parts: sys.exit(f'vin02a1: the number {cur} twice')
            parts[cur] = [m.group(2)]; order.append(cur)
            P['cite'][cur] = f'{MAHA_NAME}, Sekhiyakaṇḍa, {vh} §{m.group(1).replace("-", "–")}'
        elif cur is None:
            sys.exit(f'vin02a1: text between a vagga heading and its first number: {x[:50]}')
        else:
            parts[cur].append(x)
    if nv != 7 or ended != 7: sys.exit(f'vin02a1: {nv} Sekhiya vagga headings, {ended} closing lines (7 expected)')
    P['cite']['mintro'] = f'{MAHA_NAME}, Sekhiyakaṇḍa, the opening verse'
    P['cite']['mend'] = f'{MAHA_NAME}, Sekhiyakaṇḍa, the close'
    for kx in order: P['parts'][kx] = '\n'.join(parts[kx])
    P['order'] += order
    return P

def comm_part(book, n):
    cfg = BOOKS[book]
    C = cst_vin.chapters(book)
    kind, k = cfg['plan'][n - 1][0], cfg['plan'][n - 1][1]
    if kind not in ('chapter', 'title'):
        sys.exit(f'{book} {n}: the commentary of a page of this kind is not read yet')
    L = cstq_lines.lines(cfg['cst_a'])
    if book == 'bhi' and k > 5:
        i = L.index(BHI_LAST); a = L.index(BHI_END, i); b = L.index(BHI_CLOSE, a)
        P = {'parts': {'intro': '\n'.join(x for x in L[a + 1:b] if x.strip())}, 'rule': {}, 'order': ['intro'], 'head': None,
             'cite': {'intro': 'Samantapāsādikā, Bhikkhunīvibhaṅgavaṇṇanā, after the Pāṭidesanīyakaṇḍa'}}
        return maha_part(L, k, P)
    if book == 'pct' and k in (3, 4):
        # the bhikkhus' own Sekhiyakaṇḍa and Adhikaraṇasamathā (2026-12-08): the parts maha_part reads for the
        # bhikkhunīs' pages 14 and 15, here under their plain labels ('intro', '576' … '653', 'end'; '655'); the
        # Sekhiya's 'rule' is the commentary's vagga heading, which stands in the citation
        P = maha_part(L, 6 if k == 3 else 7, {'parts': {}, 'rule': {}, 'order': [], 'cite': {}})
        un = lambda x: x[1:]
        return {'parts': {un(x): v for x, v in P['parts'].items()}, 'rule': {}, 'order': [un(x) for x in P['order']],
                'cite': {un(x): v for x, v in P['cite'].items()}, 'head': comm_head(book, C[k - 1][0])}
    h = comm_head(book, C[k - 1][0])
    hs = [i for i, x in enumerate(L) if x == h]
    if len(hs) != 1:
        sys.exit(f'{cfg["cst_a"]}: the heading "{h}" stands {len(hs)} times')
    if book == 'bhi' and k == 5:
        j = L.index(BHI_END, hs[0]) + 1
    else:
        nxt = comm_head(book, C[k][0]) if k < len(C) else None
        j = next((i for i in range(hs[0] + 1, len(L)) if L[i] == nxt), None) if nxt else len(L)
        if j is None:
            sys.exit(f'{cfg["cst_a"]}: no next heading "{nxt}"')
    i0 = hs[0]
    if kind == 'title':
        # a vagga page: from the vagga's name (a line of its own; the commentary's spelling may differ from the
        # mūla's, "Gabbhinivaggo") to the next vagga's name or the kaṇḍa's end
        v = cfg['plan'][n - 1][2]
        vs = [i for i in range(i0 + 1, j) if VAGGA.match(L[i])]
        if [int(VAGGA.match(L[i]).group(1)) for i in vs] != list(range(1, len(vs) + 1)) or v > len(vs):
            sys.exit(f'{cfg["cst_a"]} {book} {n}: the vagga names are not numbered 1–{len(vs)} in order')
        if vs[0] != i0 + 1:
            sys.exit(f'{cfg["cst_a"]} {book} {n}: text before the first vagga name')
        i0 = vs[v - 1]; j = vs[v] if v < len(vs) else j
        h = L[i0]
    body = [x for x in L[i0 + 1:j] if x.strip()]
    if any(VAGGA.match(x) for x in body):
        sys.exit(f'{cfg["cst_a"]} {book} {n}: a vagga name inside the page')
    ends = [i for i, x in enumerate(body) if SHORT_END.match(x) and not NUM.match(x)]
    cut = ends[-1] + 1 if ends else len(body)
    nums = [i for i, x in enumerate(body) if NUM.match(x)]
    tr = next((i for i, x in enumerate(body) if nums and i > nums[-1] and TRAILER.search(x)), None)
    if tr is not None and tr < cut:
        cut = tr                    # no rule's closing line after the last number (the Pāṭidesanīya): the trailer opens 'end'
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
        elif cur is None and order == ['intro']:
            parts['intro'].append(x)    # the kaṇḍa's opening verses, where they stand after the first rule's heading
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
