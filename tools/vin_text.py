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
  'gantha', 'nidana'  on the Pārājikapāḷi's page 1 only: the Samantapāsādikā's Ganthārambhakathā and
              Bāhiranidānakathā (see prj_part, which reads the whole Pārājikakaṇḍa-aṭṭhakathā, vin01a)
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
    if book == 'prj':
        # read 2026-12-08 (prj_part): the commentary's chapter headings are the mūla's but for the first
        return {'Verañjakaṇḍaṃ': PRJ_K['veranja']}.get(head, head)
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

# The Pārājikakaṇḍa-aṭṭhakathā (vin01a, read 2026-12-08: one file in two parts, "(paṭhamo bhāgo)" and "(dutiyo
# bhāgo)", the second opening before the third pārājika). Its headings are not the mūla's: the Ganthārambhakathā and
# Bāhiranidānakathā, then "Verañjakaṇḍavaṇṇanā", "1. Pārājikakaṇḍaṃ" with "1. Paṭhamapārājikaṃ" … "4.
# Catutthapārājikaṃ", "2. Saṅghādisesakaṇḍaṃ" with "1. Sukkavissaṭṭhisikkhāpadavaṇṇanā" … "13.
# Kuladūsakasikkhāpadavaṇṇanā" (named otherwise than the mūla's titles at 8, 10, 11: taken by number), "3.
# Aniyatakaṇḍaṃ", "4. Nissaggiyakaṇḍaṃ" with the vaggas "1. Cīvaravaggo" … under it. Inside a rule many section
# headings ("Sudinnabhāṇavāravaṇṇanā", "Paṭhamajjhānakathā", "Vinītavatthuvaṇṇanā") and their closing lines stand in
# the text; they are kept in the label they fall in. Its numbers are the mūla's (1–660; '43-44', '133-4').
PRJ_K = {'gantha': 'Ganthārambhakathā', 'nidana': 'Bāhiranidānakathā', 'veranja': 'Verañjakaṇḍavaṇṇanā',
         'para': '1. Pārājikakaṇḍaṃ', 'sangha': '2. Saṅghādisesakaṇḍaṃ', 'aniyata': '3. Aniyatakaṇḍaṃ',
         'niss': '4. Nissaggiyakaṇḍaṃ', 'book_end': 'Pārājikakaṇḍa-aṭṭhakathā niṭṭhitā.'}
# the second part's front matter, after the first part's closing lines (inside page 3's part): left out
PRJ_PART2 = ['Namo tassa bhagavato arahato sammāsambuddhassa', 'Vinayapiṭake', 'Pārājikakaṇḍa-aṭṭhakathā (dutiyo bhāgo)']
PRJ_RULE = re.compile(r'^(\d+)\. (\S+)$')                       # "1. Paṭhamapārājikaṃ", "1. Sukkavissaṭṭhisikkhāpadavaṇṇanā"
PRJ_END = re.compile(r'^(?:\S+vaṇṇanā niṭṭhitā\.|Samantapāsādikāya vinayasaṃvaṇṇanāya)$')   # opens a page's 'end'
PRJ_NAME = 'Samantapāsādikā, Pārājikakaṇḍa-aṭṭhakathā'

def _once(L, x, a=0, b=None):
    b = len(L) if b is None else b
    hs = [i for i in range(a, b) if L[i] == x]
    if len(hs) != 1: sys.exit(f'vin01a: "{x}" stands {len(hs)} times where it should stand once')
    return hs[0]

def _num_first(label):
    return int(label.split('-')[0])

def prj_part(n):
    """The Pārājikakaṇḍa-aṭṭhakathā's part on page n of the Pārājikapāḷi (labels as comm_part's; page 1 also
    'gantha', the Ganthārambhakathā, and 'nidana', the Bāhiranidānakathā)."""
    cfg = BOOKS['prj']
    L = cstq_lines.lines(cfg['cst_a'])
    K = {k: _once(L, v) for k, v in PRJ_K.items()}
    order_ok = [K[k] for k in ('gantha', 'nidana', 'veranja', 'para', 'sangha', 'aniyata', 'niss', 'book_end')]
    if order_ok != sorted(order_ok): sys.exit('vin01a: the chapter headings are not in order')
    kind, k = cfg['plan'][n - 1][0], cfg['plan'][n - 1][1]
    P = {'parts': {}, 'rule': {}, 'order': [], 'cite': {}}
    if n == 1:
        a, b = K['veranja'], K['para']; rname = 'Verañjakaṇḍavaṇṇanā'
        for lab, x, y, nm in (('gantha', K['gantha'], K['nidana'], 'Ganthārambhakathā'),
                              ('nidana', K['nidana'], K['veranja'], 'Bāhiranidānakathā')):
            P['parts'][lab] = '\n'.join(z for z in L[x + 1:y] if z.strip()); P['order'].append(lab)
            P['cite'][lab] = f'Samantapāsādikā, {nm}'
        heads = []
    elif kind == 'rule':
        ka, kb = (K['para'], K['sangha']) if k == 2 else (K['sangha'], K['aniyata'])
        heads = [i for i in range(ka + 1, kb) if PRJ_RULE.match(L[i]) and
                 (L[i].endswith('pārājikaṃ') if k == 2 else L[i].endswith('sikkhāpadavaṇṇanā'))]
        if [int(PRJ_RULE.match(L[i]).group(1)) for i in heads] != list(range(1, len(heads) + 1)) or len(heads) != (4 if k == 2 else 13):
            sys.exit(f'vin01a: the rule headings of chapter {k} are not numbered in order')
        j = cfg['plan'][n - 1][2]
        if heads[0] != ka + 1: sys.exit(f'vin01a: text before the first rule heading of chapter {k}')
        a = heads[j - 1]; b = heads[j] if j < len(heads) else kb
        if k == 2:
            # a pārājika's heading is "1. Paṭhamapārājikaṃ"; its name in the citation is its own closing line's
            nm = [x for x in L[a:b] if re.match(r'^\S+pārājikavaṇṇanā niṭṭhitā\.$', x)]
            if len(set(nm)) != 1: sys.exit(f'vin01a {n}: the pārājika\'s closing line is not found once ({nm})')
            rname = nm[0].split()[0]
        else:
            rname = PRJ_RULE.match(L[a]).group(2)
        heads = []
    elif kind == 'chapter':          # page 19, the Aniyatakaṇḍa: two rules
        a, b = K['aniyata'], K['niss']; rname = None
        heads = [i for i in range(a + 1, b) if PRJ_RULE.match(L[i])]
    else:                            # pages 20–22, the Nissaggiya's vaggas
        vs = [i for i in range(K['niss'] + 1, K['book_end']) if VAGGA.match(L[i])]
        if [int(VAGGA.match(L[i]).group(1)) for i in vs] != [1, 2, 3] or vs[0] != K['niss'] + 1:
            sys.exit('vin01a: the Nissaggiya\'s vagga names are not 1–3 in order')
        v = cfg['plan'][n - 1][2]
        a = vs[v - 1]; b = vs[v] if v < 3 else K['book_end'] + 1
        rname = None
        heads = [i for i in range(a + 1, b) if PRJ_RULE.match(L[i]) and L[i].endswith('sikkhāpadavaṇṇanā')]
        if [int(PRJ_RULE.match(L[i]).group(1)) for i in heads] != list(range(1, 11)):
            sys.exit(f'vin01a {n}: the vagga\'s rule headings are not 1–10')
    body = list(range(a + 1, b))
    if n == 3:
        i = _once(L, PRJ_PART2[0], a, b)
        if L[i:i + 3] != PRJ_PART2 or L[i - 2:i] != ['Pārājikakaṇḍa-aṭṭhakathāya', 'Paṭhamo bhāgo niṭṭhito.']:
            sys.exit('vin01a: the second part\'s front matter is not where it was read')
        body = [x for x in body if not i <= x < i + 3]
    elif any(L[x] in PRJ_PART2 for x in body):
        sys.exit(f'vin01a {n}: the second part\'s front matter on another page')
    body = [i for i in body if L[i].strip()]
    nums = [i for i in body if NUM.match(L[i])]
    cut = next((i for i in body if i > nums[-1] and PRJ_END.match(L[i])), None)
    if cut is None: sys.exit(f'vin01a {n}: no closing line after the last number')
    U = cst_vin.page('prj', n)['units']
    lo, hi = _num_first(U[0]['label']), _num_first(U[-1]['label'])
    parts, cur, cur_rule, order = {'intro': []}, 'intro', rname, ['intro']
    last = 0
    for i in body:
        if i >= cut: break
        x = L[i]
        if i in heads:
            cur_rule = PRJ_RULE.match(x).group(2); continue
        m = NUM.match(x)
        if m:
            cur = m.group(1); f = _num_first(cur)
            if cur in parts or not (lo <= f <= hi) or f <= last:
                sys.exit(f'vin01a {n}: the number {cur} is out of the page\'s range {lo}–{hi} or out of order')
            last = f
            parts[cur] = [m.group(2)]; P['rule'][cur] = cur_rule; order.append(cur)
        else:
            parts[cur].append(x)
    parts['end'] = [L[i] for i in body if i >= cut]; order.append('end')
    for kx in order: P['parts'][kx] = '\n'.join(parts[kx])
    P['order'] += order
    head = rname or (cst_vin.clean_name(L[a]) if kind == 'title' else 'Aniyatavaṇṇanā')
    P['head'] = head
    P['cite']['intro'] = f'{PRJ_NAME}, {head}, the opening'
    P['cite']['end'] = f'{PRJ_NAME}, {head}, the close'
    for kx in order:
        if kx not in ('intro', 'end'):
            P['cite'][kx] = f'{PRJ_NAME}, {P["rule"][kx]} §{kx.replace("-", "–")}'
    return P

def comm_part(book, n):
    cfg = BOOKS[book]
    if book == 'prj':
        return prj_part(n)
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
