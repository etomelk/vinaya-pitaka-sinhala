"""Read a book of the Vinaya from CST's Roman XML (VipassanaTech/tipitaka-xml, romn, UTF-16) and cut it into this
site's pages (tools/books.py 'plan').

  python3 tools/cst_vin.py <book> [page]        needs CST_ROMN (printed by tools/setup.sh)

What the XML gives (read 2026-12-07): a book is a <div type="book"> (the Bhikkhunīvibhaṅga a "subbook" inside the
Pācittiyapāḷi's file); a kaṇḍa, khandhaka or Parivāra chapter is a <head rend="chapter"> inside its own div; a vagga
is <p rend="title">; a training rule or a section is <p rend="subhead"> (in the Pārājikapāḷi the rules are titles);
CST numbers its paragraphs through each file (<hi rend="paranum">), and one number covers every unnumbered paragraph
up to the next; the rule itself and the words the word-analysis takes up are <hi rend="bold">; variant readings are
<note>…</note>; <pb/> marks the printed editions' pages.

A page is returned as
  {'n', 'head': CST's chapter heading as given, 'name': the same without its number and "(bhikkhunīvibhaṅgo)",
   'group': the kaṇḍa's heading, on a page that is one vagga of it (books.py plan ('title', k, j): the page's 'head'
            is then the vagga's title),
   'units': [{'label': CST's paragraph number, 'title': the subhead it stands under (a rule's heading; only on the
              first unit of a rule), 'over': [a vagga's name given as a heading above the first rule's],
              'lines': [(rend, text)], 'pts': [PTS page marks]}],
   'close': [(rend, text)] the lines after the last rule's own closing line (the kaṇḍa's recitation formula and its
            closing line)}
In a line's text a variant note stands in round brackets, as in cstall/, and CST's bold is kept between ⟦ and ⟧
(tools/render.py shows it bold; every comparison drops the marks).
The reader stops on anything it has not been taught, so that nothing is placed by guess: extend it at each book's
text setup (and check that the pages already built come out unchanged).
"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS

B0, B1 = '⟦', '⟧'
CLOSE_RULE = re.compile(r'(samattaṃ|niṭṭhitaṃ|niṭṭhito|niṭṭhitā)\b')
CLOSE_VAGGA = re.compile(r'^\S+vaggo \S+\.$')           # "Lasuṇavaggo paṭhamo.": a vagga's own closing line
RECITE = re.compile(r'^Uddiṭṭh')                         # "Uddiṭṭhā kho, ayyāyo, …": a kaṇḍa's recitation formula
UDDANA = 'Tassuddānaṃ –'                                 # opens a vagga's summary verse (the bhikkhus' Pācittiya vaggas)
VAGGA_T = re.compile(r'^\d+\. \S+vaggo$')                # a vagga's title ("1. Cīvaravaggo")

def romn():
    d = os.environ.get('CST_ROMN')
    if not d:
        sys.exit('set CST_ROMN (bash tools/setup.sh prints it)')
    return d

def raw(name):
    d = romn()
    fn = [f for f in os.listdir(d) if f.startswith(name + '.')][0]
    return open(os.path.join(d, fn), 'rb').read().decode('utf-16')

def _text(body):
    """A paragraph's text: (label or None, text, PTS marks)."""
    pts = re.findall(r'<pb ed="P" n="([^"]*)"', body)
    body = re.sub(r'<pb [^>]*/>', '', body)
    body = re.sub(r'<note>(.*?)</note>', r'(\1)', body, flags=re.S)
    # a space between the number and its dot ("<hi rend="paranum">199</hi> <hi rend="dot">.</hi>", vin02m2 §199,
    # read 2026-12-13) is the same mark
    m = re.search(r'<hi rend="paranum">([^<]*)</hi>\s?(?:<hi rend="dot">\.</hi>|\.)\s*', body)
    label = None
    if m:
        if body[:m.start()].strip():
            sys.exit(f'CST: text before a paragraph number: {body[:80]}')
        label, body = m.group(1).strip(), body[m.end():]
    if B0 in body or B1 in body:
        sys.exit('CST: the text holds the bold marks this reader uses')
    body = re.sub(r'<hi rend="bold">(.*?)</hi>', B0 + r'\1' + B1, body, flags=re.S)
    if re.search(r'<hi rend="(?!bold)', body):
        sys.exit(f'CST: a <hi> this reader does not know: {body[:120]}')
    body = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', body))).strip()
    body = body.replace(B0 + B1, '')
    # a bold run that holds only a space ("yathā<hi rend="bold"> </hi>yeme", §420, read 2026-12-08) is a space of the text
    body = re.sub(B0 + r'\s+' + B1, ' ', body)
    # a space on both sides of a bold mark (CST's markup sometimes breaks one bold passage into several runs, with
    # the space inside the next run: "…paṭhamāpattikaṃ</hi> <hi rend="bold"> dhammaṃ…", §691) is one space of the text
    body = re.sub(' ' + B0 + ' ', ' ' + B0, body)
    body = re.sub(' ' + B1 + ' ', B1 + ' ', body)
    body = re.sub('^' + B0 + ' ', B0, body); body = re.sub(' ' + B1 + '$', B1, body)
    return label, body, pts

def plain(t):
    """A line without the bold marks (as cstall/ has it)."""
    return t.replace(B0, '').replace(B1, '')

def lines_of(name):
    """Every <p>, <head> and <trailer> of a file, in order: (tag, rend, label, text, pts)."""
    out = []
    for m in re.finditer(r'<(p|head|trailer)\b([^>]*)>(.*?)</\1>', raw(name), re.S):
        r = re.search(r'rend="([^"]*)"', m.group(2))
        label, text, pts = _text(m.group(3))
        out.append((m.group(1), r.group(1) if r else '', label, text, pts))
    return out

def book_lines(book):
    """The lines of a book: from its own heading (<head rend="book">) to the next book heading or the file's end."""
    cfg = BOOKS[book]
    L = lines_of(cfg['cst'])
    heads = [i for i, x in enumerate(L) if x[1] == 'book']
    i = next((i for i in heads if L[i][3] == cfg['cst_book']), None)
    if i is None:
        sys.exit(f'CST {cfg["cst"]}: no book heading "{cfg["cst_book"]}" (headings: {[L[i][3] for i in heads]})')
    j = next((k for k in heads if k > i), len(L))
    if j < len(L) and L[j - 1][1] == 'centre' and L[j - 1][3].startswith('Namo tassa'):
        j -= 1          # the Namo line that opens the next book of the file (before "Bhikkhunīvibhaṅgo", 2026-12-08)
    return L[i + 1:j]

def chapters(book):
    """[(heading, lines)] for each chapter heading of the book."""
    out, pre = [], []
    for x in book_lines(book):
        if x[1] == 'chapter':
            out.append((x[3], []))
        elif out:
            out[-1][1].append(x)
        elif x[1] == 'title' and x[0] == 'head' and BOOKS[book].get('parivara'):
            pre.append(x)       # the Parivāra (read 2026-12-14): "1. Bhikkhuvibhaṅgo", a title before the first chapter
                                # heading, opens the first chapter's lines
        elif not (x[1] == 'centre' and x[3].startswith('Namo tassa')):
            sys.exit(f'CST {book}: text before the first chapter: {x[3][:60]}')
    if pre:
        out[0][1][:0] = pre
    return out

def clean_name(head):
    return re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)\s*$', '', re.sub(r'^\d+\.\s*', '', head)).strip()

def _units(book, n, L):
    """Lines of a page with rules under subheads → units and closing lines.
    Read at the Bhikkhunīvibhaṅga's text setup (2026-12-08): a vagga's name given as a subhead straight before the
    first rule's subhead (the Nissaggiyakaṇḍa's "1. Pattavaggo") is kept as the unit's 'over' (a heading shown above
    the rule's); a vagga title inside a page that is a whole kaṇḍa (the Sekhiyakaṇḍa's "1. Parimaṇḍalavaggo",
    "7. Pādukavaggo") is the title of the unit it stands before, as a subhead is; a page may have no heading at all
    (the Adhikaraṇasamathā).
    Read at the bhikkhus' Pācittiya's text setup (2026-12-08): the Pāṭidesanīyakaṇḍa's rules are titles, read as rule
    headings; the Sekhiyakaṇḍa's seven vagga titles are the titles of the units they stand before, its 79 numbered
    paragraphs the units, each rule's and vagga's closing line a line of its unit; a vagga of the Pācittiyakaṇḍa
    closes with "Tassuddānaṃ –" and a summary verse (below)."""
    units, title, lead, over = [], None, [], []
    for tag, rend, label, text, pts in L:
        if rend in ('subhead', 'title'):
            if title is not None and lead and units and all(r.startswith('gatha') for r, _ in lead):
                # the Pārājikapāḷi (read 2026-12-08): a section's summary verse under its own subhead
                # ("Vinītavatthuuddānagāthā") stands between a section's last numbered paragraph and the next
                # subhead ("Vinītavatthu"): the subhead and its verse are lines of the paragraph before (the subhead
                # shown centred, as the Khuddaka site's inner subheads were)
                units[-1]['lines'] += [('subhead', title)] + lead; title, lead = None, []
            if title is not None and not lead and not units and rend == 'subhead' and re.search(r'vaggo$', title):
                over.append(title); title = text
                continue
            if title is not None or lead:
                sys.exit(f'CST {book} {n}: two headings with no numbered paragraph between ("{title}", "{text}"): not read yet')
            title = text
            continue
        if rend not in ('bodytext', 'centre', 'gatha1', 'gatha2', 'gatha3', 'gathalast', 'indent', 'unindented', 'hangnum'):
            sys.exit(f'CST {book} {n}: a line of a kind this reader does not know: {rend} "{text[:60]}"')
        if label is not None:
            if rend != 'bodytext':
                sys.exit(f'CST {book} {n}: a number on a {rend} line (§{label}): not read yet')
            u = {'label': label, 'lines': lead + [(rend, text)], 'pts': list(pts), 'lead': len(lead)}
            if title is not None:
                u['title'] = title
            if over:
                u['over'] = over
            units.append(u); title, lead, over = None, [], []
        elif title is not None or not units:
            lead.append((rend, text))           # lines between a heading and its first numbered paragraph
        else:
            units[-1]['lines'].append((rend, text)); units[-1]['pts'] += pts
    if title is not None or lead:
        sys.exit(f'CST {book} {n}: a heading or lines with no numbered paragraph after them at the end of the page')
    labs = [u['label'] for u in units]
    if len(set(labs)) != len(labs):
        sys.exit(f'CST {book} {n}: a paragraph number twice: {[l for l in labs if labs.count(l) > 1]}')
    # the closing lines: what follows the last rule's own closing line (the first centred line after its numbered
    # paragraph); where the recitation formula ("Uddiṭṭhā kho, ayyāyo, …") comes before any such line (the
    # Adhikaraṇasamathā, which has no rule heading and no rule's closing line), the closing lines begin with it
    last = units[-1]
    k = next((i for i, (r, t) in enumerate(last['lines']) if r == 'centre' and i > last['lead']), None)
    ud_close = False
    if k is not None and plain(last['lines'][k][1]) == UDDANA:
        # the Pārājikapāḷi's Aniyatakaṇḍa (read 2026-12-08): its recitation formula is a numbered paragraph of its own
        # (§458), followed at once by "Tassuddānaṃ –", the summary verse and the kaṇḍa's closing line: those are the
        # closing lines, and the paragraph keeps only its text
        k -= 1; ud_close = True
    elif k is not None and not CLOSE_RULE.search(plain(last['lines'][k][1])):
        # a sentence of the text marked as a centred line before the rule's closing line (the Pārājikapāḷi's §282,
        # "Tena kho pana samayena aññataro bhikkhu itthiṃ gahessāmīti …", read 2026-12-08, logged): the closing line
        # is the first centred line that is one
        k = next((i for i, (r, t) in enumerate(last['lines']) if r == 'centre' and i > k
                  and CLOSE_RULE.search(plain(t))), k)
    q = next((i for i, (r, t) in enumerate(last['lines']) if i > last['lead'] and r == 'bodytext' and RECITE.match(plain(t))), None)
    if q is not None and (k is None or q < k):
        if any('title' in u for u in units):
            sys.exit(f'CST {book} {n}: the recitation formula before the last rule\'s closing line: not read yet')
        k = q - 1
    elif not ud_close and (k is None or not CLOSE_RULE.search(plain(last['lines'][k][1]))):
        sys.exit(f'CST {book} {n}: the last unit (§{last["label"]}) has no closing line of the kind this reader knows')
    close = last['lines'][k + 1:]
    last['lines'] = last['lines'][:k + 1]
    # a vagga of the bhikkhus' Pācittiyakaṇḍa (read 2026-12-08) closes with its closing line, the centred line
    # "Tassuddānaṃ –" and its summary verse (verse lines), so such a page may end with a verse line
    ud = [i for i, (r, t) in enumerate(close) if r == 'centre' and plain(t) == UDDANA]
    verse_end = bool(close) and close[-1][0].startswith('gatha') and len(ud) == 1 and \
        all(r.startswith('gatha') for r, _ in close[ud[0] + 1:]) and \
        (ud[0] == 0 or CLOSE_VAGGA.match(re.sub(r' \((?:[^()]|\([^()]*\))*\)', '', plain(close[ud[0] - 1][1]))))
    if close and not verse_end and not (close[-1][0] == 'centre' and (CLOSE_RULE.search(plain(close[-1][1])) or CLOSE_VAGGA.match(plain(close[-1][1])))):
        sys.exit(f'CST {book} {n}: the page does not end with a closing line: "{close[-1][1][:60]}"')
    for u in units:
        del u['lead']
    return units, close

KH_END = 'kkhandhak'      # a khandhaka's closing line ("Kammakkhandhako paṭhamo.", "Samathakkhandhakaṃ niṭṭhitaṃ catutthaṃ.")
KH_END1 = re.compile(r'^Mahākhandhako ')   # the Mahāvagga's first ("Mahākhandhako paṭhamo.": one k, 2026-12-13)
KH_REND = ('bodytext', 'centre', 'gatha1', 'gatha2', 'gatha3', 'gathalast', 'indent')
# the Mahāvagga (read 2026-12-13): 'indent' a line of prose closing a passage (§53 "Bhagavato adhiṭṭhānena …", §177's
# count of the cases), shown as a line of the text; 'hangnum' a numbered paragraph that is only its number, the verse
# lines after it its text (§39, §131)
NUM_HEAD = re.compile(r'^(\d+)\. ')

def numbered_heads(L):
    """The indexes of a khandhaka's numbered headings ("1. Tajjanīyakammaṃ", subheads that open with a number)."""
    return [i for i, x in enumerate(L) if x[1] == 'subhead' and NUM_HEAD.match(x[3])]

def pv_close(book, n, L):
    """Where a Parivāra page's closing lines begin (read 2026-12-14): after the page's last numbered paragraph, at its
    first trailer (the chapter's own closing line, "Khandhakapucchāvāro niṭṭhito paṭhamo.") or at the line after its
    first centred line, whichever comes first. That first centred line is the last section's own closing line
    ("Pādukavaggo sattamo.", "Samuccayavāro niṭṭhito aṭṭhamo.", "Bhajativāro niṭṭhito ekavīsatimo."), which stays in
    its unit as a rule's does; what follows it (the kaṇḍa's or chapter's closing lines and summary verses) is the
    page's closing block, as on the Vibhaṅgas' pages."""
    ln = max(i for i, x in enumerate(L) if x[2] is not None)
    for i in range(ln + 1, len(L)):
        if L[i][0] == 'trailer':
            return i
        if L[i][1] == 'centre':
            if i + 1 == len(L):
                sys.exit(f'CST {book} {n}: nothing after the last section\'s closing line')
            return i + 1
    sys.exit(f'CST {book} {n}: no closing line after the last numbered paragraph')

def _kh_units(book, n, L, last):
    """A khandhaka page (the Cūḷavagga, read 2026-12-09). Every unit is one CST numbered paragraph with the unnumbered
    paragraphs after it; CST's headings are subheads, numbered ("1. Tajjanīyakammaṃ") or not ("Adhammakammadvādasakaṃ"),
    each standing straight before a numbered paragraph, whose 'title' it is; where two stand in a row (a numbered
    heading and the first section's: "2. Parivāso", "Agghasamodhānaparivāso"), the first is the unit's 'over'. A
    section's own closing line ("Adhammakammadvādasakaṃ niṭṭhitaṃ.") and the centred sentences of the text stay in
    their unit. The closing lines begin at the khandhaka's own closing line, the first centred line or trailer that
    names it ("Kammakkhandhako paṭhamo.", the Samatha's "Samathakkhandhakaṃ niṭṭhitaṃ catutthaṃ."), and hold its count
    of subjects, its summary verse and its last lines; a page that is not the khandhaka's last part (the
    Samuccayakkhandhaka's first two pages) has none."""
    pv = BOOKS[book].get('parivara')
    ks = [pv_close(book, n, L)] if pv else \
        [i for i, x in enumerate(L) if x[1] == 'centre' and (KH_END in plain(x[3]) or KH_END1.match(plain(x[3])))]
    if last and not ks:
        sys.exit(f'CST {book} {n}: no closing line of the khandhaka')
    if not last and ks:
        sys.exit(f'CST {book} {n}: a khandhaka\'s closing line inside a page that is not its last part')
    body, close = (L[:ks[0]], L[ks[0]:]) if last else (L, [])
    if close and any(x[2] is not None for x in close):
        # the Mahākhandhaka (read 2026-12-13): after its closing line "Mahākhandhako paṭhamo." its summary verse stands
        # under the numbered heading "67. Tassuddānaṃ" as a numbered paragraph (§131, a number alone, the verse lines
        # after it). The closing line then stays in the unit before, the heading and the verse are a unit of their own,
        # and the closing lines begin at the first centred line after that unit's verse ("Imamhi khandhake vatthūni …")
        lastnum = max(i for i, x in enumerate(close) if x[2] is not None)
        if close[lastnum][1] != 'hangnum':
            sys.exit(f'CST {book} {n}: a numbered paragraph after the khandhaka\'s closing line that is not a verse\'s number')
        e = next((i for i in range(lastnum + 1, len(close)) if not close[i][1].startswith('gatha')), None)
        if e is None or close[e][1] != 'centre':
            sys.exit(f'CST {book} {n}: no centred line after the numbered summary verse')
        body, close = body + close[:e], close[e:]
    units, title, over, lead = [], None, [], []
    for tag, rend, label, text, pts in body:
        if tag == 'trailer' and pv and rend == 'centre':
            tag = 'p'           # the Parivāra's Uposathādipucchāvissajjanā (2026-12-14): its trailer stands before §334
        if tag != 'p' and not (tag == 'head' and pv and rend == 'title'):
            sys.exit(f'CST {book} {n}: a <{tag}> inside the text: "{text[:60]}"')
        if rend == 'subhead' or (pv and rend == 'title'):
            # the Parivāra (2026-12-14): its titles ("1. Katthapaññattivāro", "Samathabhedo") are headings as its
            # subheads are, and up to three stand in a row ("1. Bhikkhuvibhaṅgo", "1. Katthapaññattivāro",
            # "1. Pārājikakaṇḍaṃ"): the first two the unit's 'over'
            if title is not None:
                if len(over) == (2 if pv else 1):
                    sys.exit(f'CST {book} {n}: {len(over) + 2} headings in a row ("{over[0]}", "{title}", "{text}"): not read yet')
                over = over + [title]
            title = text
            continue
        if rend == 'hangnum':
            if label is None or text:
                sys.exit(f'CST {book} {n}: a hangnum line that is not a number alone: "{text[:60]}"')
            u = {'label': label, 'lines': list(lead), 'pts': list(pts)}
            if title is not None:
                u['title'] = title
            if over:
                u['over'] = over
            units.append(u); title, over, lead = None, [], []
            continue
        if rend not in KH_REND:
            sys.exit(f'CST {book} {n}: a line of a kind this reader does not know: {rend} "{text[:60]}"')
        if label is not None:
            if rend != 'bodytext':
                sys.exit(f'CST {book} {n}: a number on a {rend} line (§{label}): not read yet')
            u = {'label': label, 'lines': lead + [(rend, text)], 'pts': list(pts)}
            if title is not None:
                u['title'] = title
            if over:
                u['over'] = over
            units.append(u); title, over, lead = None, [], []
        elif title is not None:
            # a section whose text is unnumbered (the Mahāvagga, read 2026-12-13: "45. Apalāḷanavatthu", its story
            # and its closing line between §107 and the next number): the heading and its text are lines of the unit
            # before, the heading a line of rend 'subhead' (shown centred, listed among the page's sections)
            if not units:
                sys.exit(f'CST {book} {n}: an unnumbered section "{title}" before the page\'s first numbered paragraph')
            units[-1]['lines'] += [('subhead', t) for t in over + [title]] + [(rend, text)]
            units[-1]['pts'] += pts
            title, over = None, []
        elif not units:
            lead.append((rend, text))           # lines before the page's first numbered paragraph
        else:
            units[-1]['lines'].append((rend, text)); units[-1]['pts'] += pts
    if title is not None or lead or not units:
        sys.exit(f'CST {book} {n}: a heading or lines with no numbered paragraph after them at the end of the page')
    labs = [u['label'] for u in units]
    if len(set(labs)) != len(labs):
        sys.exit(f'CST {book} {n}: a paragraph number twice: {[l for l in labs if labs.count(l) > 1]}')
    if close and not pv and not (close[-1][1] == 'centre' and close[-1][0] == 'trailer'):
        sys.exit(f'CST {book} {n}: the khandhaka does not end with a trailer: "{close[-1][3][:60]}"')
    return units, [(r, t) for _, r, _, t, _ in close]

def page(book, n):
    cfg = BOOKS[book]
    if n > len(cfg['plan']):
        sys.exit(f'{book} {n}: the page is not in books.py\'s plan yet (its text setup has not been done)')
    p = cfg['plan'][n - 1]
    C = chapters(book)
    head, L = C[p[1] - 1]
    if cfg.get('parivara'):
        # the Parivāra (read 2026-12-14): a chapter a page, read as a khandhaka page is (its headings, titles and
        # subheads, each straight before a numbered paragraph; the closing lines by pv_close); the Soḷasamahāvāra
        # divided at its own titles (books.py plan ('titles', k, a, b): its titles a–b, counting "1. Bhikkhuvibhaṅgo",
        # which stands before the chapter heading, as the first)
        if p[0] == 'chapter':
            units, close = _kh_units(book, n, L, True)
            return {'n': n, 'head': head, 'name': clean_name(head), 'units': units, 'close': close, 'khandhaka': True}
        if p[0] != 'titles':
            sys.exit(f'{book} {n}: a Parivāra page of kind {p[0]!r}')
        ts = [i for i, x in enumerate(L) if x[1] == 'title']
        a, b = p[2], p[3]
        if a == 1 and ts[0] != 0:
            sys.exit(f'CST {book} {n}: lines before the chapter\'s first title')
        if b > len(ts):
            sys.exit(f'CST {book} {n}: the chapter "{head}" has {len(ts)} titles, not {b}')
        parts = [q for q in cfg['plan'] if q[0] == 'titles' and q[1] == p[1]]
        i = parts.index(p) + 1
        units, close = _kh_units(book, n, L[ts[a - 1]:ts[b] if b < len(ts) else len(L)], True)
        return {'n': n, 'head': head, 'name': f'{clean_name(head)} ({i})', 'units': units, 'close': close,
                'khandhaka': True, 'part': [i, len(parts)], 'titles': [a, b]}
    if cfg.get('khandhaka') and p[0] == 'chapter':
        units, close = _kh_units(book, n, L, True)
        return {'n': n, 'head': head, 'name': clean_name(head), 'units': units, 'close': close, 'khandhaka': True}
    if cfg.get('khandhaka') and p[0] == 'heads':
        # a long khandhaka divided at CST's own numbered headings (owner, 2026-12-07; books.py plan ('heads', k, a, b):
        # its headings a–b, the page the khandhaka's part 'part' [i, of])
        hs = numbered_heads(L)
        a, b = p[2], p[3]
        if b > len(hs) or any(int(NUM_HEAD.match(L[hs[x - 1]][3]).group(1)) != x for x in range(a, b + 1)):
            sys.exit(f'CST {book} {n}: the chapter "{head}" has no numbered headings {a}–{b} in order')
        if a == 1 and hs[0] != 0:
            sys.exit(f'CST {book} {n}: lines before the chapter\'s first numbered heading')
        parts = [q for q in cfg['plan'] if q[0] == 'heads' and q[1] == p[1]]
        i = parts.index(p) + 1
        units, close = _kh_units(book, n, L[hs[a - 1]:hs[b] if b < len(hs) else len(L)], b == len(hs))
        return {'n': n, 'head': head, 'name': f'{clean_name(head)} ({i})', 'units': units, 'close': close,
                'khandhaka': True, 'part': [i, len(parts)], 'heads': [a, b]}
    if p[0] == 'chapter':
        units, close = _units(book, n, L)
        return {'n': n, 'head': head, 'name': clean_name(head), 'units': units, 'close': close}
    if p[0] == 'rule':
        # the Pārājikapāḷi (read 2026-12-08): a pārājika or saṅghādisesa a page, from the rule's title (a <p
        # rend="title"> inside the kaṇḍa) to the next rule's title (or the kaṇḍa's end); its sections ("Sudinnabhāṇavāro",
        # "Vinītavatthu") are subheads, the headings of the units they stand before; 'group' is the kaṇḍa's heading
        ts = [i for i, x in enumerate(L) if x[1] == 'title']
        if not ts or ts[0] != 0 or any(VAGGA_T.match(L[i][3]) for i in ts):
            sys.exit(f'CST {book} {n}: the chapter "{head}" does not open with a rule title, or has vagga titles')
        if p[2] > len(ts):
            sys.exit(f'CST {book} {n}: the chapter "{head}" has {len(ts)} rule titles, not {p[2]}')
        a = ts[p[2] - 1]; b = ts[p[2]] if p[2] < len(ts) else len(L)
        rhead = L[a][3]
        if not re.match(r'^%d\. \S+$' % p[2], rhead):
            sys.exit(f'CST {book} {n}: the title "{rhead}" is not rule {p[2]}')
        units, close = _units(book, n, L[a + 1:b])
        return {'n': n, 'head': rhead, 'name': clean_name(rhead), 'group': head, 'units': units, 'close': close}
    if p[0] == 'title':
        # a vagga of a kaṇḍa: from its title to the next title (or the kaṇḍa's end); 'group' is the kaṇḍa's heading.
        # In the Pārājikapāḷi's Nissaggiyakaṇḍa (2026-12-08) the rules are titles too: only the vagga titles count
        ts = [i for i, x in enumerate(L) if x[1] == 'title' and VAGGA_T.match(x[3])]
        if not ts or ts[0] != 0:
            sys.exit(f'CST {book} {n}: the chapter "{head}" does not open with a vagga title')
        if p[2] > len(ts):
            sys.exit(f'CST {book} {n}: the chapter "{head}" has {len(ts)} vagga titles, not {p[2]}')
        a = ts[p[2] - 1]; b = ts[p[2]] if p[2] < len(ts) else len(L)
        vhead = L[a][3]
        if not re.match(r'^%d\. \S+vaggo$' % p[2], vhead):
            sys.exit(f'CST {book} {n}: the title "{vhead}" is not vagga {p[2]}')
        units, close = _units(book, n, [x for x in L[a + 1:b]])
        if any(x[1] == 'title' and VAGGA_T.match(x[3]) for x in L[a + 1:b]):
            sys.exit(f'CST {book} {n}: a title inside a vagga page')
        return {'n': n, 'head': vhead, 'name': clean_name(vhead), 'group': head, 'units': units, 'close': close}
    sys.exit(f'{book} {n}: a page of kind {p[0]!r} is not read yet (extend tools/cst_vin.py at its text setup)')

def stanzas(unit):
    """A unit's lines in groups: a verse from a gatha1 line to a gathalast line; any other line a group of its own."""
    out = []
    for rend, t in unit['lines']:
        if not rend.startswith('gatha') or rend == 'gatha1' or not out or not out[-1][-1][0].startswith('gatha') \
                or out[-1][-1][0] == 'gathalast':
            out.append([])
        out[-1].append((rend, t))
    return out

def words(t):
    return len([w for w in plain(re.sub(r'\((?:[^()]|\([^()]*\))*\)', '', t)).split() if re.search(r'[A-Za-zāīūṅñṭḍṇḷṃ]', w)])

if __name__ == '__main__':
    book = sys.argv[1]
    for n in ([int(sys.argv[2])] if len(sys.argv) > 2 else range(1, len(BOOKS[book]['plan']) + 1)):
        p = page(book, n)
        labs = [u['label'] for u in p['units']]
        print(n, p['head'], '|', len(labs), 'units', f'§{labs[0]}–{labs[-1]}', '|', 'rules:',
              [u['title'] for u in p['units'] if 'title' in u], '|',
              sum(words(t) for u in p['units'] for _, t in u['lines']), 'words |', len(p['close']), 'closing lines')
