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
  '102#2'     in the Cūḷavagga only: the second comment the Cūḷavagga-aṭṭhakathā numbers 102 (see cv_part)
The two books of khandhakas (Cūḷavagga, Mahāvagga) are read by kh_part: chapter headings the mūla's, the commentary's
own section headings ("…kathā") kept in the text, a label's 'rule' the section open at its number. In the
Mahāvagga-aṭṭhakathā (read 2026-12-13) 85 of its 129 section headings have no closing line, so a section is open until
the next heading or its own closing line; the Mahākhandhaka's three pages are cut at the first number of each. The Parivāra-aṭṭhakathā is read by pv_part (see
there): the mūla's numbers, the Soḷasamahāvāra's three pages cut at the first number of each, **no part on page 3**,
'nigamana' on page 20.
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
    if book == 'cv':
        # read 2026-12-09 (cv_part): the Cūḷavagga-aṭṭhakathā's chapter headings are the mūla's
        return head
    if book == 'mv':
        # read 2026-12-13 (kh_part): the Mahāvagga-aṭṭhakathā's ten chapter headings are the mūla's ("1. Mahākhandhakaṃ"
        # for the mūla's "1. Mahākhandhako")
        return re.sub(r'o$', 'aṃ', head)
    if book == 'pv':
        # read 2026-12-14 (pv_part): the Parivāra-aṭṭhakathā's eighteen chapter headings, one to one with the mūla's in
        # order, named otherwise in seven (its "Dutiyagāthāsaṅgaṇikaṃ" is the mūla's Aparagāthāsaṅgaṇikaṃ, its
        # "Aparadutiyagāthāsaṅgaṇikaṃ" the mūla's Dutiyagāthāsaṅgaṇikaṃ)
        return PV_CH.get(head, head)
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
    if len(hs) != 1: sys.exit(f'the commentary: "{x}" stands {len(hs)} times where it should stand once')
    return hs[0]

def _num_first(label):
    return int(label.split('#')[0].split('-')[0])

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

# The Cūḷavagga-aṭṭhakathā (vin02a3, read 2026-12-09). Its twelve chapter headings are the mūla's ("1. Kammakkhandhakaṃ"
# …), each closed by "<name>vaṇṇanā niṭṭhitā." ("Kammakkhandhakavaṇṇanā niṭṭhitā."); the last chapter's closing line
# stands after "Samantapāsādikāya vinayasaṃvaṇṇanāya" and is followed by the book's verses and "Cūḷavagga-aṭṭhakathā
# niṭṭhitā.". Inside a chapter its own section headings ("Tajjanīyakammakathā" …, subheads in the XML), each closed by
# "<heading> niṭṭhitā." (once "… ca niṭṭhitā.": the Sukkavissaṭṭhikathā holds three others); they are not the mūla's
# and stay in the text of the label they fall in; a label's 'rule' is the section heading open at its number (the
# innermost). Its numbers are the mūla's ('186-187'), but **102 stands twice** in the Samuccayakkhandhaka: first over
# a long account of parivāsa and mānatta, then again ("Idāni yā tāva … pāḷi vuttā, sā uttānatthāva."): the second is
# the label '102#2'. The Samuccayakkhandhaka's three pages are cut at the first number in each page's range, with the
# section headings standing straight before it.
CV_NAME = 'Samantapāsādikā, Cūḷavagga-aṭṭhakathā'
CV_BOOK_END = 'Cūḷavagga-aṭṭhakathā niṭṭhitā.'
CV_SEC = re.compile(r'^[^\s.,;‘’]+(?: [^\s.,;‘’]+){0,3}kathā$')      # a section heading
CV_SEC_END = re.compile(r'^(.+kathā)(?: ca)? niṭṭhitā\.$')
# section headings whose closing line spells them otherwise (CST-146: "Aññatrapaṭibhoga-" for the closing line's and
# the mūla heading's "Aññatraparibhoga-")
CV_SEC_SAME = {'Aññatraparibhogapaṭikkhepādikathā': 'Aññatrapaṭibhogapaṭikkhepādikathā'}
MV_NAME = 'Samantapāsādikā, Mahāvagga-aṭṭhakathā'
MV_BOOK_END = 'Mahāvagga-aṭṭhakathā niṭṭhitā.'
# closing lines that spell their section heading otherwise (CST-199 "Paṇḍavatthukathā niṭṭhitā." for the heading's and
# the mūla's "Paṇḍaka-", §109; CST-200 "Ubhatobyajjanaka-" for "Ubhatobyañjanaka-", §116)
MV_SEC_SAME = {'Paṇḍavatthukathā': 'Paṇḍakavatthukathā', 'Ubhatobyajjanakavatthukathā': 'Ubhatobyañjanakavatthukathā'}
CV_LOOSE_END = {'Iti sabbākārena paccayabhājanīyakathā niṭṭhitā.'}   # closes the whole account of sharing, no heading

def cv_part(n):
    return kh_part('cv', n)

def mv_part(n):
    return kh_part('mv', n)

# a book of khandhakas: its commentary's constants (cv read 2026-12-09, mv 2026-12-13)
KH = {'cv': dict(name=CV_NAME, end=CV_BOOK_END, same=CV_SEC_SAME, loose=CV_LOOSE_END, twice={'102'}, nch=12,
                 file='vin02a3', open_ok=False),
      'mv': dict(name=MV_NAME, end=MV_BOOK_END, same=MV_SEC_SAME, loose=set(), twice=set(), nch=10,
                 file='vin02a2', open_ok=True)}

def kh_part(book, n):
    K = KH[book]
    cfg = BOOKS[book]
    L = cstq_lines.lines(cfg['cst_a'])
    C = cst_vin.chapters(book)
    plan = cfg['plan'][n - 1]
    k = plan[1]
    heads = [_once(L, comm_head(book, C[i][0])) for i in range(len(C))]
    if heads != sorted(heads) or len(heads) != K['nch']: sys.exit(f"{K['file']}: the chapter headings are not in order")
    a = heads[k - 1]
    nxt = heads[k] if k < K['nch'] else _once(L, K['end']) + 1
    ch = re.sub(r'^\d+\. ', '', L[a])
    close = ch[:-1] + 'vaṇṇanā niṭṭhitā.' if ch.endswith('ṃ') else None
    ci = _once(L, close, a, nxt)
    body = [i for i in range(a + 1, nxt) if L[i].strip()]
    nums = [i for i in body if NUM.match(L[i])]
    if not nums or nums[-1] > ci: sys.exit(f"{K['file']} " f'{n}: a number after the chapter\'s closing line')
    tail = [i for i in body if i >= ci]
    cut0 = next((i for i in body if i > nums[-1] and (TRAILER.search(L[i]) and not CV_SEC_END.match(L[i]))), ci)
    # the sections, a stack
    stack, sec_at, last, seen = [], {}, 0, {}
    for i in body:
        if i >= cut0: break
        x = L[i]
        m = CV_SEC_END.match(x)
        if m:
            h = K['same'].get(m.group(1), m.group(1))
            if x in K['loose']: continue
            if h not in stack: sys.exit(f"{K['file']} " f'{n}: a closing line with no open heading: {x}')
            while stack.pop() != h: pass
            continue
        if CV_SEC.match(x):
            stack.append(x); continue
        mm = NUM.match(x)
        if mm:
            lab = mm.group(1)
            if lab in seen:
                if lab not in K['twice'] or seen[lab] > 1: sys.exit(f"{K['file']} " f'{n}: the number {lab} again')
                seen[lab] += 1; lab = lab + '#2'
            else:
                seen[lab] = 1
            f = _num_first(lab)
            if f < last: sys.exit(f"{K['file']} " f'{n}: the number {lab} out of order')
            last = f
            sec_at[i] = (lab, stack[-1] if stack else None)
    if stack and not K['open_ok']: sys.exit(f"{K['file']} " f'{n}: sections left open: {stack}')
    U = cst_vin.page(book, n)['units']
    lo, hi = _num_first(U[0]['label']), _num_first(U[-1]['label'])
    mine = [i for i in sec_at if lo <= _num_first(sec_at[i][0]) <= hi]
    if not mine: sys.exit(f"{K['file']} " f'{n}: no number in the page\'s range {lo}–{hi}')
    if mine != [i for i in sorted(sec_at) if mine[0] <= i <= mine[-1]]:
        sys.exit(f"{K['file']} " f'{n}: the numbers of the page do not stand together')
    def start_of(i):                # a number, with the section headings standing straight before it
        while i - 1 > a and CV_SEC.match(L[i - 1]): i -= 1
        return i
    s = a + 1 if plan[0] == 'chapter' or mine[0] == min(sec_at) else start_of(mine[0])
    later = [i for i in sorted(sec_at) if i > mine[-1]]
    e = start_of(later[0]) if later else cut0
    if plan[0] == 'chapter' and later: sys.exit(f"{K['file']} " f'{n}: numbers after the page\'s range in its own chapter')
    parts, rule, order, cur = {'intro': []}, {}, ['intro'], 'intro'
    for i in body:
        if i < s or i >= e: continue
        if i in sec_at:
            cur, r = sec_at[i]; parts[cur] = [NUM.match(L[i]).group(2)]; rule[cur] = r; order.append(cur)
        else:
            parts[cur].append(L[i])
    end = [L[i] for i in body if i >= cut0] if not later else []
    parts['end'] = end; order.append('end')
    P = {'parts': {x: '\n'.join(v) for x, v in parts.items()}, 'rule': rule, 'order': order, 'head': L[a], 'cite': {}}
    cname = close[:-len(' niṭṭhitā.')]                 # "Kammakkhandhakavaṇṇanā"
    P['cite']['intro'] = f"{K['name']}, " f'{cname}, the opening' if plan[0] == 'chapter' or s == a + 1 else \
        f"{K['name']}, " f'{cname}, before §{U[0]["label"]}'
    P['cite']['end'] = f"{K['name']}, " f'{cname}, the close'
    for x in order:
        if x not in ('intro', 'end'):
            lab = x.replace('#2', '').replace('-', '–')
            P['cite'][x] = f"{K['name']}, " f'{cname}, {rule[x]} §{lab}' + (' (the second comment so numbered)' if '#2' in x else '')
    return P

# The Parivāra-aṭṭhakathā (vin02a4, read 2026-12-14): after its front matter (the Namo line, "Vinayapiṭake",
# "Parivāra-aṭṭhakathā") eighteen chapter headings (rend "chapter"), the mūla's chapters in order (PV_CH); inside them
# section headings (rend "subhead": "Paññattivāravaṇṇanā", "(1) Kāyikādiāpattivaṇṇanā" …) and centred closing lines,
# kept in the text of the label they fall in; its numbers are the mūla's (1 … 501; '360-361', '406-7', '495-496'), every
# one on one page of its chapter, in order. The Soḷasamahāvāra's three pages are cut at the first number of each (a
# section heading standing straight before a number goes with it): the commentary has only §1–3 and §157, 188 there, so
# **page 3 (the Bhikkhunīvibhaṅga's sixteen vāras, §201–256) has no part**: §188 (page 2) says that the bhikkhunīs'
# sixteen vāras come "teneva nayena" and are to be understood by the pāḷi's own method; the chapter's closing lines
# ("Mahāvibhaṅge ca bhikkhunivibhaṅge ca / Soḷasamahāvāravaṇṇanā niṭṭhitā.") stand in page 2's 'end'. A page's 'intro'
# is what stands before its first number, its 'end' the centred lines after its last number's text; page 20 also has
# 'nigamana', the Samantapāsādikā's Nigamanakathā (from its title to the file's end). A label's 'rule' is the section
# heading open at its number (the last subhead of the chapter before it), or none where the chapter has none there.
PV_NAME = 'Samantapāsādikā, Parivāra-aṭṭhakathā'
PV_CH = {'Samuṭṭhānasīsasaṅkhepo': 'Samuṭṭhānasīsavaṇṇanā', 'Gāthāsaṅgaṇikaṃ': 'Paṭhamagāthāsaṅgaṇikaṃ',
         'Adhikaraṇabhedo': 'Adhikaraṇabhedaṃ', 'Aparagāthāsaṅgaṇikaṃ': 'Dutiyagāthāsaṅgaṇikaṃ',
         'Kathinabhedo': 'Kathinabhedaṃ', 'Atthāpattisamuṭṭhānaṃ': 'Āpattisamuṭṭhānavaṇṇanā',
         'Dutiyagāthāsaṅgaṇikaṃ': 'Aparadutiyagāthāsaṅgaṇikaṃ'}
PV_FRONT = ['Namo tassa bhagavato arahato sammāsambuddhassa', 'Vinayapiṭake', 'Parivāra-aṭṭhakathā']
PV_NIG = 'Nigamanakathā'
_pv = {}

def _pv_read():
    """The commentary's lines with their rends, its chapter heading indices and its numbers (checked once)."""
    if _pv: return _pv
    cfg = BOOKS['pv']
    X = cst_vin.lines_of(cfg['cst_a']); L = cstq_lines.lines(cfg['cst_a'])
    if L and L[-1] == '': L = L[:-1]
    if len(X) != len(L): sys.exit('vin02a4: the XML and cstall/ do not hold the same lines')
    for x, l in zip(X, L):
        t = cst_vin.plain(x[3])
        if (f'{x[2]} . {t}' if x[2] else t) != l: sys.exit(f'vin02a4: the XML and cstall/ differ: {l[:60]}')
    if [x[3] for x in X[:3]] != PV_FRONT: sys.exit('vin02a4: the front matter is not as read')
    C = cst_vin.chapters('pv')
    heads = [i for i, x in enumerate(X) if x[1] == 'chapter']
    if [X[i][3] for i in heads] != [comm_head('pv', h) for h, _ in C]:
        sys.exit('vin02a4: the chapter headings are not the mūla\'s, in order (PV_CH)')
    nig = [i for i, x in enumerate(X) if x[1] == 'title']
    if [X[i][3] for i in nig] != [PV_NIG] or nig[0] < heads[-1]: sys.exit('vin02a4: the Nigamanakathā is not as read')
    nums = [i for i, x in enumerate(X) if x[2]]
    firsts = [_num_first(X[i][2]) for i in nums]
    if firsts != sorted(set(firsts)): sys.exit('vin02a4: the numbers are not in order, each once')
    _pv.update(X=X, L=L, heads=heads + [nig[0]], nums=nums)
    return _pv

def pv_part(n):
    cfg = BOOKS['pv']
    R = _pv_read(); X, L, heads, nums = R['X'], R['L'], R['heads'], R['nums']
    plan = cfg['plan']
    k = plan[n - 1][1]
    a, b = heads[k - 1], heads[k]
    ch = X[a][3]
    pages = [m for m in range(1, len(plan) + 1) if plan[m - 1][1] == k]
    rng = {}
    for m in pages:
        U = cst_vin.page('pv', m)['units']
        rng[m] = (_num_first(U[0]['label']), _num_first(U[-1]['label']), int(U[-1]['label'].split('-')[-1]))
    def page_of(i):
        lab = X[i][2]; f = _num_first(lab); last = int(lab.split('-')[-1])
        if '-' in lab and last < f:                     # "406-7"
            last = int(str(f)[:-len(lab.split('-')[-1])] + lab.split('-')[-1])
        hit = [m for m in pages if rng[m][0] <= f and last <= rng[m][2]]
        if len(hit) != 1: sys.exit(f'vin02a4: the number {lab} is on no page of its chapter ({ch})')
        return hit[0]
    mine = [i for i in nums if a < i < b]
    for i in mine: page_of(i)
    on = {m: [i for i in mine if page_of(i) == m] for m in pages}
    def start_of(i):                # a number, with the section headings standing straight before it
        while i - 1 > a and X[i - 1][1] == 'subhead': i -= 1
        return i
    cite0 = f'{PV_NAME}, {ch}'
    if not on[n]:
        if n != 3: sys.exit(f'vin02a4: no number on page {n} (only page 3 was read to have none)')
        return {'parts': {}, 'rule': {}, 'order': [], 'head': ch, 'cite': {}, 'span': None, 'none':
                'The Parivāra-aṭṭhakathā has no comment on this page: its comment on §188 (page 2) says the '
                'Bhikkhunīvibhaṅga\'s sixteen vāras follow the same method.'}
    later = [i for m in pages if m > n for i in on[m]]
    s = a + 1 if not any(on[m] for m in pages if m < n) else start_of(on[n][0])
    e = start_of(later[0]) if later else b
    last = on[n][-1]
    tail = e                        # the centred lines that close the page, after its last number's text
    while tail - 1 > last and X[tail - 1][1] == 'centre': tail -= 1
    parts, rule, order, cur, sec, pend = {'intro': []}, {}, ['intro'], 'intro', None, []
    for i in range(a + 1, s):
        if X[i][1] == 'subhead': sec = X[i][3]
    for i in range(s, e):
        if i >= tail:
            if cur != 'end': cur = 'end'; parts['end'] = []; order.append('end')
            parts['end'].append(L[i]); continue
        if i in on[n]:
            cur = X[i][2]; parts[cur] = pend + [NUM.match(L[i]).group(2)]; pend = []; rule[cur] = sec; order.append(cur)
        elif X[i][1] == 'subhead':
            sec = X[i][3]
            if start_of(next((j for j in range(i, e) if X[j][1] != 'subhead'), e)) <= i and \
                    next((j for j in range(i, e) if X[j][1] != 'subhead'), e) in on[n]:
                pend.append(L[i])   # a section heading standing straight before a number goes with it
            else:
                parts[cur].append(L[i])
        else:
            parts[cur].append(L[i])
    if pend: sys.exit(f'vin02a4 {n}: a heading left over')
    if 'end' not in parts: parts['end'] = []; order.append('end')
    if n == len(plan):
        parts['nigamana'] = [L[i] for i in range(b, len(L))]; order.append('nigamana')
    P = {'parts': {x: '\n'.join(v) for x, v in parts.items()}, 'rule': rule, 'order': order, 'head': ch, 'cite': {},
         'span': (s, e)}
    P['cite']['intro'] = f'{cite0}, the opening' if s == a + 1 else f'{cite0}, before §{X[on[n][0]][2]}'
    P['cite']['end'] = f'{cite0}, the close'
    P['cite']['nigamana'] = 'Samantapāsādikā, Nigamanakathā'
    for x in order:
        if x not in ('intro', 'end', 'nigamana'):
            P['cite'][x] = f'{cite0}, ' + (f'{rule[x]} ' if rule[x] else '') + f'§{x.replace("-", "–")}'
    return P

def pv_cover():
    """[problems]: every line of vin02a4 but its front matter and chapter headings in exactly one page's part."""
    R = _pv_read(); X, heads = R['X'], R['heads']
    seen = [0] * len(X)
    for i in list(range(len(PV_FRONT))) + heads[:-1]: seen[i] += 1
    seen_n = len(BOOKS['pv']['plan'])
    for m in range(1, seen_n + 1):
        P = pv_part(m)
        if P['span']:
            for i in range(*P['span']): seen[i] += 1
    for i in range(heads[-1], len(X)): seen[i] += 1      # page 20's 'nigamana'
    return [f'line {i + 1} in {c} parts: {X[i][3][:50]}' for i, c in enumerate(seen) if c != 1]

def comm_part(book, n):
    cfg = BOOKS[book]
    if book == 'pv':
        return pv_part(n)
    if book == 'prj':
        return prj_part(n)
    if book in KH:
        return kh_part(book, n)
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
