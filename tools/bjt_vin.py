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
    out = []
    for a, b in pr[hs[idx] + 1:]:
        if a['type'] == 'heading' and a['level'] >= lv:
            break
        if a['type'] == 'heading' and a['level'] == 3:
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

def page(bjt_dir, book, n):
    cfg = BOOKS[book]
    k, j = cfg['bjt_plan'][n - 1]
    S = sections(bjt_dir, book)
    (ha, hb), pr = S[k - 1]
    group = None
    if j is not None:
        # a vagga of a kaṇḍa (2026-12-08): from its heading of level 2 to the next; the kaṇḍa's heading is the 'group'
        vs = [i for i, (a, _) in enumerate(pr) if a['type'] == 'heading' and a['level'] == 2]
        if not vs or vs[0] != 0:
            sys.exit(f'BJT {book} {n}: the kaṇḍa "{ha["text"]}" does not open with a vagga heading')
        if j > len(vs):
            sys.exit(f'BJT {book} {n}: the kaṇḍa has {len(vs)} vagga headings, not {j}')
        if not pr[vs[j - 1]][0]['text'].strip().startswith(f'{j}. '):
            sys.exit(f'BJT {book} {n}: the vagga heading "{pr[vs[j - 1]][0]["text"]}" is not number {j}')
        group = (ha, hb)
        (ha, hb) = pr[vs[j - 1]]
        pr = pr[vs[j - 1] + 1:vs[j] if j < len(vs) else len(pr)]
    # a page with no rule heading at all (the bhikkhunīs' Sekhiyakaṇḍa and Adhikaraṇasamathā): the text begins at once
    bare = not any(a['type'] == 'heading' for a, _ in pr)
    body, title, started = [], None, bare
    for a, b in pr:
        at = a['text'].strip()
        if a['type'] == 'heading':
            if a['level'] != 1:
                sys.exit(f'BJT {book} {n}: a heading of level {a["level"]} inside the page: not read yet ("{at}")')
            if title is not None:
                sys.exit(f'BJT {book} {n}: two headings with no text between: {title[0]["text"]}')
            title = (a, b); started = True
            continue
        if a['type'] == 'centered' and ID.match(at) and at == b['text'].strip():
            continue                                    # "1. 1." …: BJT's id of the rule, not shown
        if not started and a['type'] == 'centered' and at.startswith('නමො තස්ස'):
            continue                                    # the Namo line, not shown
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
    if not bare:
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
    if end and end[-1][0]['type'] == 'gatha' and j is None:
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
