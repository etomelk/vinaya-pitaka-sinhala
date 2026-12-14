"""Read the Buddha Jayanthi (BJT) text of a page from tipitaka.lk's files (public/static/text/vp-*.json).

  python3 tools/bjt_vin.py <book> <page> --bjt=<tipitaka.lk>/public/static/text

The files give the Pāli and the Sinhala in two parallel lists of entries per printed page, entry for entry (checked
here: the same number of entries and matching kinds), with the page's footnotes. In the Vinaya (read 2026-12-07): the
book's name is a heading of level 4 or 5 (the Bhikkhunīvibhaṅga's "භික්ඛුනීවිභඞ්ගො" level 4), a kaṇḍa a heading of
level 3, a vagga of level 2, a training rule of level 1; before each rule stands a centred id ("1. 1."), which is not
shown, as the Namo line and the Piṭaka's and book's names are not (as on the sister sites).

A page is returned as
  {'pali_title', 'si_title': the kaṇḍa's (or vagga's) heading in each stream, 'page': BJT's printed page,
   'file': the files read,
   'units': [{'n': BJT's own paragraph number or '', 'pali': [entry], 'si': [entry], 'si_notes': [footnote],
              'pali_title', 'si_title', 'si_title_notes' (only on the unit a rule's heading stands before)}],
   'end': {'pali': [entry], 'si': [entry]}}      the entries after the last rule's own closing line
A unit is one pair of entries (BJT's Pāli entry and the Sinhala entry beside it); tools/align_vin.py groups the units
under CST's numbered paragraphs by comparing the two Pāli texts. BJT numbers its paragraphs afresh in each rule, so
'n' is not unique on a page. The reader stops on anything it has not been taught.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS

MARK = re.compile(r'\{([^}]+)\}')
NUM = re.compile(r'^\s*(\d+(?:\s*-\s*\d+)?)\s*\.')
ID = re.compile(r'^\d+\.(\s*\d+\.)*(\s*\d+\s*-\s*\d+\.)?$')   # also "4. 9. 8-10.": one id over three rules (bhi page 12)
BODY = ('paragraph', 'unindented', 'gatha')
OPENING = 'ඉමෙ ඛො පනා'      # "ඉමෙ ඛො පනායස්මන්තො … ධම්මා උද්දෙසං ආගච්ඡන්ති.": the line that opens a kaṇḍa's recitation

def cut(book, n, pr, opts):
    """books.py bjt_plan's third member: the part of a kaṇḍa's entries a page takes ('upto' / 'after' the one centred
    entry whose Pāli is the text given: the bhikkhus' Sekhiyakaṇḍa and Adhikaraṇasamathā stand under one heading)."""
    t = opts.get('upto') or opts.get('after')
    if not t:
        return pr
    ks = [i for i, (a, _) in enumerate(pr) if a['type'] == 'centered' and a['text'].strip() == t]
    if len(ks) != 1:
        sys.exit(f'BJT {book} {n}: the centred entry "{t}" stands {len(ks)} times in the kaṇḍa')
    return pr[:ks[0] + 1] if 'upto' in opts else pr[ks[0] + 1:]

def _notes(text, page, lang):
    out = []
    for lab in MARK.findall(text):
        for f in page[lang].get('footnotes', []):
            ft = f.get('text', '')
            if (ft.startswith(lab + '.') or ft.startswith(lab + ' ')) and ft not in out:
                out.append(ft)
    return out

def pairs(bjt_dir, files):
    """Every (Pāli entry, Sinhala entry) of the files, in order."""
    out = []
    for fn in files:
        d = json.load(open(os.path.join(bjt_dir, fn), encoding='utf-8'))
        for pg in d['pages']:
            P, S = pg['pali']['entries'], pg['sinh']['entries']
            if len(P) != len(S):
                sys.exit(f'BJT {fn} page {pg["pageNum"]}: {len(P)} Pāli entries, {len(S)} Sinhala')
            for a, b in zip(P, S):
                if a['type'] != b['type'] and {a['type'], b['type']} - set(BODY):
                    sys.exit(f'BJT {fn} page {pg["pageNum"]}: entries out of step: {a["type"]} {a["text"][:30]} / {b["type"]} {b["text"][:30]}')
                mk = lambda e, lang: dict({'type': e['type'], 'text': e.get('text', ''), 'notes': _notes(e.get('text', ''), pg, lang),
                                           'pg': pg['pageNum'], 'file': fn},
                                          **({'level': e.get('level')} if e['type'] in ('heading', 'centered') else {}))
                out.append((mk(a, 'pali'), mk(b, 'sinh')))
    return out

def sections(bjt_dir, book):
    """The book's pairs cut at its kaṇḍa headings (level 3): [((heading pair), [pairs])], from the book's own heading
    (books.py 'bjt_start': level, index) on."""
    cfg = BOOKS[book]
    pr = pairs(bjt_dir, cfg['bjt'])
    lv, idx = cfg['bjt_start']
    hs = [i for i, (a, _) in enumerate(pr) if a['type'] == 'heading' and a.get('level') == lv]
    if idx >= len(hs):
        sys.exit(f'BJT {book}: no heading of level {lv} number {idx}')
    BOOK_HEAD[book] = pr[hs[idx]][0]['text'].strip()
    out = []
    for a, b in pr[hs[idx] + 1:]:
        if a['type'] == 'heading' and a['level'] >= lv:
            break
        if a['type'] == 'heading' and a['level'] == cfg.get('bjt_chapter', 3):
            out.append(((a, b), []))
        elif out:
            out[-1][1].append((a, b))
        elif not (a['type'] == 'centered'):
            sys.exit(f'BJT {book}: text before the first kaṇḍa heading: {a["text"][:40]}')
    return out

def _notes_of(entries):
    notes = []
    for e in entries:
        for f in e['notes']:
            if f not in notes: notes.append(f)
    return notes

FRONT = ('විනයපිටකෙ', '(දුතියො භාගො)')   # the Cūḷavagga's second volume's title page (with the book's name and the
                                          # Namo line), which stands between khandhakas 4 and 5: not shown
KH_END = 'ක්ඛන්ධක'                      # a khandhaka's closing line ("කම්මක්ඛන්ධකො නිට්ඨිතො පඨමො.")

def kh_skip(book, a, b):
    """An entry of a khandhaka page that is not shown: BJT's id ("1.", "5."), the Namo line, the volume's title page."""
    at = a['text'].strip()
    if a['type'] != 'centered':
        return False
    return (ID.match(at) and at == b['text'].strip()) or at.startswith('නමො තස්ස') or at in FRONT \
        or at == BOOK_HEAD.get(book)

BOOK_HEAD = {}

def kh_cut(book, n, pr, opts):
    """A long khandhaka's part (bjt_plan {'heads': (a, b)}): from its numbered heading of level 2 a to b + 1. Where
    Buddha Jayanthi has no heading there (the Mahāvagga, 2026-12-13): {'kh_after': t} the entries after the one centred
    entry whose Pāli is t, {'kh_upto': t} those up to and with it."""
    for key in ('kh_after', 'kh_upto'):
        if key in opts:
            ks = [i for i, (x, _) in enumerate(pr) if x['type'] == 'centered' and x['text'].strip() == opts[key]]
            if len(ks) != 1:
                sys.exit(f'BJT {book} {n}: the centred entry "{opts[key]}" stands {len(ks)} times in the khandhaka')
            pr = pr[ks[0] + 1:] if key == 'kh_after' else pr[:ks[0] + 1]
    if 'heads' not in opts:
        return pr
    a, b = opts['heads']
    hs = [i for i, (x, _) in enumerate(pr) if x['type'] == 'heading' and x['level'] == 2]
    for k in range(a, b + 1):
        if k > len(hs) or not pr[hs[k - 1]][0]['text'].strip().startswith(f'{k}. '):
            sys.exit(f'BJT {book} {n}: no numbered heading {k} of level 2 in its place')
    if a == 1 and any(not kh_skip(book, x, y) for x, y in pr[:hs[0]]):
        sys.exit(f'BJT {book} {n}: entries before the khandhaka\'s first numbered heading')
    return pr[hs[a - 1]:hs[b] if b < len(hs) else len(pr)]

def kh_page(bjt_dir, book, n, ha, hb, pr, opts):
    """A khandhaka page (the Cūḷavagga, read 2026-12-09). Buddha Jayanthi's headings inside a khandhaka are of level 2
    (CST's numbered headings, in khandhakas 1–4) and level 1 (some of CST's other headings, and some of its own); both
    are headings of the unit they stand before, and where two stand in a row the first is its 'over'. Many of CST's
    headings are centred entries in Buddha Jayanthi, shown as such. The closing entries begin at the khandhaka's own
    closing line, the first centred entry that names it ("කම්මක්ඛන්ධකො නිට්ඨිතො පඨමො."), as tools/cst_vin.py cuts
    CST; a page that is not the khandhaka's last part has none."""
    cfg = BOOKS[book]
    full = pr
    pr = kh_cut(book, n, pr, opts)
    last = ('heads' not in opts or pr[-1] is full[-1]) and 'kh_upto' not in opts
    body, heads = [], []
    for a, b in pr:
        at = a['text'].strip()
        if kh_skip(book, a, b):
            continue
        if a['type'] == 'heading':
            if a['level'] not in (1, 2):
                sys.exit(f'BJT {book} {n}: a heading of level {a["level"]} inside the page: not read yet ("{at}")')
            if len(heads) == 2:
                sys.exit(f'BJT {book} {n}: three headings in a row: not read yet ("{at}")')
            heads.append((a, b)); continue
        if heads:
            a = dict(a, title=heads[-1][0], over=[h[0] for h in heads[:-1]])
            b = dict(b, title=heads[-1][1], over=[h[1] for h in heads[:-1]]); heads = []
        body.append((a, b))
    if heads:
        sys.exit(f'BJT {book} {n}: a heading with no text after it')
    ks = [i for i, (a, _) in enumerate(body) if a['type'] == 'centered' and KH_END in a['text']]
    if last and not ks:
        sys.exit(f'BJT {book} {n}: no closing line of the khandhaka')
    if not last and ks:
        sys.exit(f'BJT {book} {n}: a khandhaka\'s closing line inside a page that is not its last part')
    if last and opts.get('end_from'):
        # the closing entries begin later than the khandhaka's closing line (bjt_plan 'end_from': the Mahākhandhaka,
        # whose summary verse CST numbers as a paragraph of the page)
        es = [i for i, (a, _) in enumerate(body) if i > ks[0] and a['type'] == 'centered'
              and a['text'].strip().startswith(opts['end_from'])]
        if len(es) != 1:
            sys.exit(f'BJT {book} {n}: the centred entry "{opts["end_from"]}…" stands {len(es)} times after the closing line')
        ks = es
    body, end = (body[:ks[0]], body[ks[0]:]) if last else (body, [])
    if end and end[-1][0]['type'] not in ('centered', 'gatha'):
        # a khandhaka's summary verse may be its last entry ("තස්සුද්දානං" … with no closing line after it)
        sys.exit(f'BJT {book} {n}: the khandhaka does not end with a centred entry or its summary verse')
    if any('title' in a for a, _ in end):
        sys.exit(f'BJT {book} {n}: a heading among the closing entries')
    units = []
    for a, b in body:
        if units and not a['text'].strip() and 'title' not in a:
            units[-1]['pali'].append(a); units[-1]['si'].append(b); continue
        m = NUM.match(a['text']) if a['type'] in BODY else None
        u = {'n': re.sub(r'\s+', '', m.group(1)) if m else '', 'pali': [a], 'si': [b]}
        if 'title' in a:
            u.update({'pali_title': a['title']['text'].strip(), 'si_title': b['title']['text'].strip(),
                      'si_title_notes': [f for h in b['over'] + [b['title']] for f in h['notes']]})
            if a['over']:
                u.update({'pali_over': [h['text'].strip() for h in a['over']],
                          'si_over': [h['text'].strip() for h in b['over']]})
        units.append(u)
    for u in units:
        for lang in ('pali', 'si'):
            u[lang] = [{'type': e['type'], 'text': e['text'], 'notes': e['notes']} for e in u[lang]]
        u['si_notes'] = _notes_of(u['si'])
    strip = lambda es: [{'type': e['type'], 'text': e['text'], 'notes': e['notes']} for e in es]
    return {'pali_title': ha['text'].strip(), 'si_title': hb['text'].strip(), 'page': pr[0][0]['pg'],
            'file': sorted({a['file'] for a, _ in pr}, key=cfg['bjt'].index), 'units': units,
            'end': {'pali': strip([a for a, _ in end]), 'si': strip([b for _, b in end])}}

PV_FRONT = ('විනයපිටකෙ', 'දුතියො භාගො')   # the Parivāra's second volume's title page, after the Antarapeyyāla: not shown
PV_CLOSER = re.compile(r'වග්ගො \S+\.$')    # a vagga's closing line given as a heading of level 1 ("කඨිනවග්ගො පඨමො.")
BARE = lambda t: re.sub(r'\{[^}]*\}|[*:\s]|\$\$', '', t)

def pv_start(book, pr, n):
    """The index in pr of page n's first heading (bjt_plan 'from', of level 'level', compared without tipitaka.lk's
    "$$" mark; 'nth' of 'of' where it stands more than once)."""
    o = BOOKS[book]['bjt_plan'][n - 1][2]
    t, lv = o['from'], o['level']
    ks = [i for i, (a, _) in enumerate(pr) if a['type'] == 'heading' and a.get('level') == lv
          and a['text'].strip().replace('$$', '') == t]
    if len(ks) != o.get('of', 1):
        sys.exit(f'BJT {book} {n}: the heading "{t}" of level {lv} stands {len(ks)} times')
    return ks[o.get('nth', 1) - 1]

def pv_entries(bjt_dir, book, n):
    """The pairs of a Parivāra page (read 2026-12-14): from its first heading (bjt_plan 'from') to the next page's."""
    cfg = BOOKS[book]
    pr = pairs(bjt_dir, cfg['bjt'])
    lv, idx = cfg['bjt_start']
    hs = [i for i, (a, _) in enumerate(pr) if a['type'] == 'heading' and a.get('level') == lv]
    BOOK_HEAD[book] = pr[hs[idx]][0]['text'].strip()
    a = pv_start(book, pr, n)
    b = pv_start(book, pr, n + 1) if n < len(cfg['bjt_plan']) else len(pr)
    if n == 1 and any(not kh_skip(book, x, y) for x, y in pr[hs[idx] + 1:a]):
        sys.exit(f'BJT {book} 1: entries between the book heading and the first page')
    return pr[a:b]

def pv_skip(book, a, b):
    return kh_skip(book, a, b) or (a['type'] == 'centered' and a['text'].strip() in PV_FRONT)

def pv_closer(a, prev):
    """A heading of level 1 that is a vagga's closing line (the Soḷasamahāvāra: "කඨිනවග්ගො පඨමො." after its text)."""
    return a['type'] == 'heading' and a.get('level') == 1 and PV_CLOSER.search(a['text'].strip()) \
        and prev is not None and prev['type'] != 'heading'

def pv_page(bjt_dir, book, n, opts):
    """A Parivāra page (read 2026-12-14). Buddha Jayanthi's headings are of levels 1–4 (the vibhaṅgas and two chapters
    level 4, the vāras and the other chapters level 3, kaṇḍas and sections level 2 and 1), not one to one with CST's.
    Where the page's first heading is its chapter's ('title': True) it is the page's heading; every other heading is
    the heading of the unit it stands before (up to three in a row, the first two its 'over'), as on a khandhaka page;
    a heading of level 1 that is a vagga's closing line (in the Soḷasamahāvāra) is a centred line of the text, as
    CST's "Kathinavaggo paṭhamo." is. BJT's ids, the Namo line, the book's name and the second volume's title page are
    not shown. The closing entries begin at the one entry 'end_from' names (or after the one 'end_after' names),
    compared without spaces, bold and footnote marks, so that they are cut where CST's are (tools/cst_vin.pv_close)."""
    cfg = BOOKS[book]
    pr = pv_entries(bjt_dir, book, n)
    ha = hb = None
    if opts.get('title'):
        (ha, hb), pr = pr[0], pr[1:]
    body, heads, prev = [], [], None
    for a, b in pr:
        at = a['text'].strip()
        if pv_skip(book, a, b):
            continue
        if pv_closer(a, prev):
            a, b = dict(a, type='centered', closer=True), dict(b, type='centered')
        elif a['type'] == 'heading':
            if a['level'] not in (1, 2, 3, 4):
                sys.exit(f'BJT {book} {n}: a heading of level {a["level"]} inside the page ("{at}")')
            if len(heads) == 3:
                sys.exit(f'BJT {book} {n}: four headings in a row: not read yet ("{at}")')
            heads.append((a, b)); prev = a; continue
        if heads:
            a = dict(a, title=heads[-1][0], over=[h[0] for h in heads[:-1]])
            b = dict(b, title=heads[-1][1], over=[h[1] for h in heads[:-1]]); heads = []
        body.append((a, b)); prev = a
    if heads:
        sys.exit(f'BJT {book} {n}: a heading with no text after it')
    key = 'end_from' if 'end_from' in opts else 'end_after'
    t = BARE(opts[key])
    ks = [i for i, (a, _) in enumerate(body) if BARE(a['text']) == t]
    if len(ks) != 1:
        sys.exit(f'BJT {book} {n}: the entry "{opts[key]}" stands {len(ks)} times on the page')
    kc = ks[0] + (1 if key == 'end_after' else 0)
    body, end = body[:kc], body[kc:]
    if not end or end[-1][0]['type'] not in ('centered', 'gatha'):
        sys.exit(f'BJT {book} {n}: the page does not end with a centred entry or a summary verse')
    if any('title' in a for a, _ in end):
        sys.exit(f'BJT {book} {n}: a heading among the closing entries')
    units = []
    for a, b in body:
        if units and not a['text'].strip() and 'title' not in a:
            units[-1]['pali'].append(a); units[-1]['si'].append(b); continue
        m = NUM.match(a['text']) if a['type'] in BODY else None
        u = {'n': re.sub(r'\s+', '', m.group(1)) if m else '', 'pali': [a], 'si': [b]}
        if 'title' in a:
            u.update({'pali_title': a['title']['text'].strip(), 'si_title': b['title']['text'].strip(),
                      'si_title_notes': [f for h in b['over'] + [b['title']] for f in h['notes']]})
            if a['over']:
                u.update({'pali_over': [h['text'].strip() for h in a['over']],
                          'si_over': [h['text'].strip() for h in b['over']]})
        units.append(u)
    for u in units:
        for lang in ('pali', 'si'):
            u[lang] = [{'type': e['type'], 'text': e['text'], 'notes': e['notes']} for e in u[lang]]
        u['si_notes'] = _notes_of(u['si'])
    strip = lambda es: [{'type': e['type'], 'text': e['text'], 'notes': e['notes']} for e in es]
    return {'pali_title': ha['text'].strip().replace('$$', '') if ha else '',
            'si_title': hb['text'].strip().replace('$$', '') if hb else '', 'page': pr[0][0]['pg'],
            'file': sorted({a['file'] for a, _ in pr}, key=cfg['bjt'].index), 'units': units,
            'end': {'pali': strip([a for a, _ in end]), 'si': strip([b for _, b in end])}}

def page(bjt_dir, book, n):
    cfg = BOOKS[book]
    if cfg.get('parivara'):
        return pv_page(bjt_dir, book, n, cfg['bjt_plan'][n - 1][2])
    k, j = cfg['bjt_plan'][n - 1][:2]
    opts = cfg['bjt_plan'][n - 1][2] if len(cfg['bjt_plan'][n - 1]) > 2 else {}
    inner = opts.get('inner', False)
    S = sections(bjt_dir, book)
    (ha, hb), pr = S[k - 1]
    if opts.get('kh'):
        return kh_page(bjt_dir, book, n, ha, hb, pr, opts)
    pr = cut(book, n, pr, opts)
    group = None
    if j is not None:
        # a vagga of a kaṇḍa (2026-12-08): from its heading of level 2 to the next; the kaṇḍa's heading is the 'group'
        vs = [i for i, (a, _) in enumerate(pr) if a['type'] == 'heading' and a['level'] == 2]
        # the bhikkhus' Pācittiyakaṇḍa (2026-12-08) has the kaṇḍa's opening line ("ඉමෙ ඛො පනායස්මන්තො ද්වෙනවුති
        # පාචිත්තියා ධම්මා උද්දෙසං ආගච්ඡන්ති.") before its first vagga heading: it opens the first vagga's page; its
        # vagga headings carry no number ("මුසාවාදවග්ගො"), so they are taken by their place
        lead = pr[:vs[0]] if vs else []
        # the Pārājikapāḷi's Pārājika- and Saṅghādisesakaṇḍa (2026-12-08), a rule a page (opts 'rule': the headings of
        # level 2 are the rules, those of level 1 their sections, "සුදින්නභාණවාරො", "විනීතවත්ථු"): before the first
        # rule's heading stand centred lines, the kaṇḍa's id ("2."), its opening ("[තත්රිමෙ චත්තාරො පාරාජිකා …]",
        # "ඉමෙ ඛො පනායස්මන්තො තෙරස …") and "තෙරසකං.": they open the first rule's page
        if not vs or any(not ((a['type'] in ('centered', 'paragraph') and a['text'].strip().startswith(OPENING))
                              or (opts.get('rule') and a['type'] == 'centered')) for a, _ in lead):
            sys.exit(f'BJT {book} {n}: the kaṇḍa "{ha["text"]}" does not open with a vagga heading')
        if j > len(vs):
            sys.exit(f'BJT {book} {n}: the kaṇḍa has {len(vs)} vagga headings, not {j}')
        vt = pr[vs[j - 1]][0]['text'].strip()
        if re.match(r'^\d', vt) and not vt.startswith(f'{j}. '):
            sys.exit(f'BJT {book} {n}: the vagga heading "{vt}" is not number {j}')
        if not re.match(r'^\d', vt) and any(re.match(r'^\d', pr[i][0]['text'].strip()) for i in vs):
            sys.exit(f'BJT {book} {n}: some of the kaṇḍa\'s vagga headings are numbered and some are not')
        group = (ha, hb)
        (ha, hb) = pr[vs[j - 1]]
        pr = (lead if j == 1 else []) + pr[vs[j - 1] + 1:vs[j] if j < len(vs) else len(pr)]
    # a page with no rule heading at all (the bhikkhunīs' Sekhiyakaṇḍa and Adhikaraṇasamathā): the text begins at once
    bare = not any(a['type'] == 'heading' for a, _ in pr)
    body, title, started = [], None, bare or opts.get('rule', False)     # a rule page's text begins at once
    for a, b in pr:
        at = a['text'].strip()
        if inner and a['type'] == 'heading' and a['level'] == 1:
            # the bhikkhus' Sekhiyakaṇḍa (2026-12-08): the headings of level 1 stand after each rule's text and are
            # its closing line ("පඨමසික්ඛාපදං." / "ප්‍රථම ශික්ෂාපද යි."), where CST has "Paṭhamasikkhāpadaṃ
            # niṭṭhitaṃ."; they are kept as centred entries of the text, marked 'closer'
            if title is not None or not body:
                sys.exit(f'BJT {book} {n}: a rule\'s closing heading with no text before it ("{at}")')
            body.append((dict(a, type='centered', closer=True), dict(b, type='centered')))
            continue
        if a['type'] == 'heading':
            if a['level'] != (2 if inner else 1):
                sys.exit(f'BJT {book} {n}: a heading of level {a["level"]} inside the page: not read yet ("{at}")')
            if title is not None:
                sys.exit(f'BJT {book} {n}: two headings with no text between: {title[0]["text"]}')
            title = (a, b); started = True
            continue
        if a['type'] == 'centered' and ID.match(at) and at == b['text'].strip():
            continue                                    # "1. 1." …: BJT's id of the rule, not shown
        if (not started or not body) and a['type'] == 'centered' and at.startswith('නමො තස්ස'):
            continue                                    # the Namo line, not shown (also on a page whose text begins
                                                        # at once: the Pārājikapāḷi's Verañjakaṇḍa, 2026-12-08)
        if not started and not body and a['type'] in ('centered', 'paragraph') and at.startswith(OPENING):
            body.append((a, b))                         # the kaṇḍa's opening line, before the first heading
            continue
        if not started:
            sys.exit(f'BJT {book} {n}: text before the first rule heading: not read yet ("{at[:40]}")')
        if title is not None:
            a = dict(a, title=title[0]); b = dict(b, title=title[1]); title = None
        body.append((a, b))
    if title is not None:
        sys.exit(f'BJT {book} {n}: a heading with no text after it')
    # the page's closing lines: what follows the last rule's own closing line (the first centred entry after the last
    # rule heading), as tools/cst_vin.py cuts CST
    first = lambda e: NUM.sub('', e['text']).strip()
    bare_t = lambda e: re.sub(r'[*:\s]', '', e['text'])
    if 'end_from' in opts or 'end_after' in opts:
        # where Buddha Jayanthi's closing entries begin is given by books.py bjt_plan, so that they are cut where CST's
        # are (the Pārājikapāḷi, 2026-12-08: CST numbers the kaṇḍa's recitation formula as a paragraph of its own and
        # keeps it, and the kaṇḍa's closing line for the pārājikas, in the rows; 'end_from': the one entry whose Pāli,
        # without spaces, bold marks and colons, is the text given, opens the closing block; 'end_after': the entries
        # after that one)
        t = bare_t({'text': opts.get('end_from') or opts['end_after']})
        ks = [i for i, (a, _) in enumerate(body) if bare_t(a) == t]
        if len(ks) != 1:
            sys.exit(f'BJT {book} {n}: the entry "{t}" stands {len(ks)} times on the page')
        kc = ks[0] + (1 if 'end_after' in opts else 0)
        body, end = body[:kc], body[kc:]
    elif opts.get('rule'):
        # a rule a page: the rule's closing line ("පඨමපාරාජිකං සමත්තං.") stays in its last unit, as CST's does
        end = []
    elif inner:
        # the last rule's closing line is the last heading of level 1 (see above)
        kc = max((i for i, (a, _) in enumerate(body) if a.get('closer')), default=None)
        if kc is None:
            sys.exit(f'BJT {book} {n}: no rule\'s closing heading on the page')
        body, end = body[:kc + 1], body[kc + 1:]
    elif not bare:
        lt = max(i for i, (a, _) in enumerate(body) if 'title' in a)
        kc = next((i for i in range(lt, len(body)) if body[i][0]['type'] == 'centered'), None)
        if kc is None:
            sys.exit(f'BJT {book} {n}: the last rule has no closing line')
        body, end = body[:kc + 1], body[kc + 1:]
    else:
        # no rule heading: the page's tail is its last run of centred lines, summary verses and recitation formulas
        # ("උද්දිට්ඨා ඛො අය්යායො …"); a centred line that opens the tail is the last rule's own closing line and
        # stays in the text, as tools/cst_vin.py cuts CST
        t = len(body)
        while t > 0 and (body[t - 1][0]['type'] in ('centered', 'unindented', 'gatha') or first(body[t - 1][0]).startswith('උද්දිට්ඨ')):
            t -= 1
        if t == len(body) or t == 0:
            sys.exit(f'BJT {book} {n}: no closing lines found at the end of the page')
        if body[t][0]['type'] == 'centered':
            t += 1
        body, end = body[:t], body[t:]
    if end and end[-1][0]['type'] not in ('centered', 'gatha'):
        sys.exit(f'BJT {book} {n}: the page does not end with a centred closing line or a summary verse')
    if end and end[-1][0]['type'] == 'gatha' and j is None and not opts:
        sys.exit(f'BJT {book} {n}: a kaṇḍa page that ends with a verse: not read yet')
    units = []
    for a, b in body:
        if units and not a['text'].strip() and 'title' not in a:
            units[-1]['pali'].append(a); units[-1]['si'].append(b); continue
        m = NUM.match(a['text']) if a['type'] in BODY else None
        u = {'n': re.sub(r'\s+', '', m.group(1)) if m else '', 'pali': [a], 'si': [b]}
        if 'title' in a:
            u.update({'pali_title': a['title']['text'].strip(), 'si_title': b['title']['text'].strip(),
                      'si_title_notes': b['title']['notes']})
        units.append(u)
    for u in units:
        for lang in ('pali', 'si'):
            u[lang] = [{'type': e['type'], 'text': e['text'], 'notes': e['notes']} for e in u[lang]]
        u['si_notes'] = _notes_of(u['si'])
    strip = lambda es: [{'type': e['type'], 'text': e['text'], 'notes': e['notes']} for e in es]
    if 'after' in opts:
        # the part after the cut has no heading of its own in Buddha Jayanthi (the bhikkhus' Adhikaraṇasamathā)
        ha, hb = dict(ha, text='', pg=pr[0][0]['pg']), dict(hb, text='')
    return {'pali_title': ha['text'].strip(), 'si_title': hb['text'].strip(), 'page': ha['pg'],
            **({'group_pali': group[0]['text'].strip(), 'group_si': group[1]['text'].strip()} if group else {}),
            'file': sorted({a['file'] for a, _ in pr}, key=cfg['bjt'].index), 'units': units,
            'end': {'pali': strip([a for a, _ in end]), 'si': strip([b for _, b in end])}}

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    bjt = next(a[6:] for a in sys.argv if a.startswith('--bjt='))
    p = page(bjt, args[0], int(args[1]))
    print(p['pali_title'], '|', p['si_title'], '| BJT page', p['page'], '|', len(p['units']), 'units |',
          [u['pali_title'] for u in p['units'] if 'pali_title' in u], '|', len(p['end']['si']), 'closing entries',
          '| empty Sinhala:', sum(1 for u in p['units'] for e in u['si'] if not e['text'].strip()))
