"""Check every page in site/ against the sources. It must report BAD 0 before every push.

  python3 tools/check_site.py --bjt=<tipitaka.lk>/public/static/text [--site=<folder>]      needs CST_ROMN, cstall/

Every page: doctype, charset and viewport metas, the credits link, the reader navigation, no placeholder, every
relative link and #anchor, a lede of 150 words or fewer, and nothing outside the texts that names a sister site.
Every built text page, read back from its HTML:
  - the Pāli, line by line and in order (headings, paragraphs, the closing lines), against cstall/<file>.txt, which
    tools/cst_to_text.py makes from CST's XML without tools/cst_vin.py: an independent reading of the chapter; the
    row numbers and anchors against the paragraph numbers found there, and each number's first paragraph in its row;
  - CST's bold: the number of bold runs on the page against a plain count in the XML of the chapter;
  - the Buddha Jayanthi Sinhala: every non-empty entry of the page's part of tipitaka.lk's files, read here afresh,
    in order and nothing else, with the footnotes its marks call for, row by row; and a plain count of the entries;
  - the page's data file: every row the aligner flagged is recorded as read (tools/tr_spec.py).
The search index (tools/gen_search.py): exactly what the built pages give, every record's page and anchor there.
tools/plant_test.py plants errors of each kind in a copy of the site and expects this checker to find them.
"""
import html as H, json, os, re, sys
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS, ORDER
from tr_spec import SPEC
from translit import translit
import cst_vin, cstq_lines, bd_vin, add_sources_vin, gen_search

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SISTER = re.compile(r'Khuddaka(?!vatth)|Dīgha|Digha|Majjhima|Saṃyutta|Samyutta|Aṅguttara|Anguttara|Nikāya|(?<![\u0D80-\u0DFF])නිකාය|Zoysa|සොයිසා')
# a Sinhala-script word ending in නිකාය (Pāli "sañcetanikāya", Cūḷavagga page 3's quotes, 2026-12-09) is not the word නිකාය
# "Khuddakavatthukkhandhakaṃ" (the Cūḷavagga's fifth khandhaka, 2026-12-09) and its heading "Khuddakavatthūni" are the text's own names, not the sister site
PLACE = re.compile(r'TODO|TBD|XXX|lorem ipsum|PLACEHOLDER', re.I)

class Page(HTMLParser):
    """The texts of a text page: rows [{id, ancs, gut, pali: [(kind, text)], bjt: [...], bold}], vend likewise."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows, self.vend, self.cur, self.pane, self.item, self.skip, self.depth = [], None, None, None, None, 0, 0
        self.ids, self.hrefs, self.lede = [], [], None
        self._lede = False
    def handle_starttag(self, tag, a):
        a = dict(a); cls = (a.get('class') or '').split()
        if 'id' in a: self.ids.append(a['id'])
        if tag == 'a' and 'href' in a: self.hrefs.append(a['href'])
        if tag == 'p' and 'lede' in cls: self._lede = True; self.lede = ''
        if tag == 'div' and 'row' in cls and self.cur is None and self.vend is None:
            self.cur = {'id': a.get('id'), 'ancs': [], 'gut': '', 'pali': [], 'bjt': [], 'notes': [], 'bold': 0}; self.depth = 0
        elif tag == 'section' and 'vend' in cls:
            self.vend = self.cur = {'id': 'vend', 'ancs': [], 'gut': '', 'pali': [], 'bjt': [], 'notes': [], 'bold': 0}; self.depth = 0
        if self.cur is None: return
        if tag in ('div', 'section'): self.depth += 1
        if tag == 'div' and 'pane' in cls: self.pane = 'pali' if 'pali' in cls else 'bjt'
        if tag == 'span' and 'anc' in cls: self.cur['ancs'].append(a.get('id'))
        if tag == 'a' and 'pn' in cls: self.item = ('gut', '')
        if tag == 'span' and ('lang' in cls or 'pl' in cls): self.skip += 1
        if tag in ('p', 'h4') and self.item is None:
            kind = 'h4' if tag == 'h4' else ('fn' if 'fn' in cls else 'sinote' if 'sinote' in cls
                                             else 'note' if 'joinnote' in cls else 'p')
            self.item = (kind, '')
        elif self.item and not self.skip:
            if tag == 'br': self.item = (self.item[0], self.item[1] + '\n')
            if tag == 'sup': self.item = (self.item[0], self.item[1] + '{')
            if tag == 'b':
                if self.pane == 'pali': self.cur['bold'] += 1
                else: self.item = (self.item[0], self.item[1] + '**')
    def handle_endtag(self, tag):
        if tag == 'p' and self._lede: self._lede = False
        if self.cur is None: return
        if tag == 'span' and self.skip: self.skip -= 1; return
        if self.item and not self.skip:
            if tag == 'sup': self.item = (self.item[0], self.item[1] + '}')
            if tag == 'b' and self.pane != 'pali': self.item = (self.item[0], self.item[1] + '**')
        if self.item and ((tag in ('p', 'h4') and self.item[0] != 'gut') or (tag == 'a' and self.item[0] == 'gut')):
            k, t = self.item; self.item = None
            if k == 'gut': self.cur['gut'] = t
            elif k == 'note': self.cur['notes'].append(t)
            elif self.pane: self.cur[self.pane].append((k, t))
            else: self.cur['notes'].append(t)
        if tag in ('div', 'section'):
            self.depth -= 1
            if self.depth == 1: self.pane = None
            if self.depth == 0:
                if self.cur is not self.vend: self.rows.append(self.cur)
                self.cur = None
    def handle_data(self, d):
        if self._lede: self.lede += d
        if self.item is not None and not self.skip: self.item = (self.item[0], self.item[1] + d)

def cst_chapter(book, n):
    """The chapter's lines from cstall (not through cst_vin's units): [(label or None, text)], and the XML's bold count."""
    cfg = BOOKS[book]
    C = cst_vin.chapters(book)                      # only the chapter headings and vagga titles are taken from here
    plan = cfg['plan'][n - 1]
    k = plan[1]
    head = C[k - 1][0]
    nxt = C[k][0] if k < len(C) else None
    L = cstq_lines.lines(cfg['cst'])
    hs = [i for i, x in enumerate(L) if x == head]
    if len(hs) != 1:
        return None, f'the heading "{head}" stands {len(hs)} times in cstall/{cfg["cst"]}.txt'
    i0, j = hs[0], len(L)
    if nxt is not None:
        js = [i for i, x in enumerate(L) if x == nxt and i > hs[0]]
        if not js: return None, f'no next heading "{nxt}" in cstall'
        j = js[0]
    raw = cst_vin.raw(cfg['cst'])
    a = raw.index('>' + H.escape(head, quote=False) + '</head>'); b = raw.index('>' + H.escape(nxt, quote=False) + '</head>', a) if nxt else len(raw)
    if nxt is None:
        # the book's last chapter: where another book follows in the same file (the Bhikkhunīvibhaṅgo after the
        # bhikkhus' Adhikaraṇasamathā), the chapter ends before that book's heading and the Namo line that opens it
        later = [i for o in BOOKS.values() if o['cst'] == cfg['cst'] and o is not cfg
                 for i, x in enumerate(L) if x == o['cst_book'] and i > i0]
        if later:
            j = min(later); bk = L[j]
            if L[j - 1].startswith('Namo tassa'): j -= 1
            b = raw.index('>' + H.escape(bk, quote=False) + '</head>', a)
    if plan[0] in ('title', 'rule'):
        # a vagga page: from the vagga's title (a line of its own in cstall, <p rend="title"> in the XML) to the next
        # vagga's title or the kaṇḍa's end; the first vagga's title must be the kaṇḍa's first line. A rule page (the
        # Pārājikapāḷi's pārājikas and saṅghādisesas, 2026-12-08) likewise from its rule's title to the next; in its
        # Nissaggiyakaṇḍa the rules are titles too, so a vagga page counts only the vagga titles
        ts = [x[3] for x in C[k - 1][1] if x[1] == 'title' and (plan[0] == 'rule' or cst_vin.VAGGA_T.match(x[3]))]
        t, tn = ts[plan[2] - 1], (ts[plan[2]] if plan[2] < len(ts) else None)
        ii = [i for i in range(i0 + 1, j) if L[i] == t]
        if len(ii) != 1: return None, f'the vagga title "{t}" stands {len(ii)} times in the chapter in cstall'
        if plan[2] == 1 and ii[0] != i0 + 1: return None, f'text between the heading "{head}" and its first vagga title in cstall'
        i0 = ii[0]
        a = raw.index('<p rend="title">' + H.escape(t, quote=False) + '</p>', a)
        if tn is not None:
            jj = [i for i in range(i0 + 1, j) if L[i] == tn]
            if len(jj) != 1: return None, f'the vagga title "{tn}" stands {len(jj)} times in the chapter in cstall'
            j = jj[0]
            b = raw.index('<p rend="title">' + H.escape(tn, quote=False) + '</p>', a + 1)
    elif plan[0] == 'heads':
        # a long khandhaka's part (the Samuccayakkhandhaka, 2026-12-09): from its numbered heading a (a line of its
        # own in cstall, <p rend="subhead">a. … in the XML) to heading b + 1 or the chapter's end; part 1 must open
        # with the chapter's first line
        hl = [x[3] for x in C[k - 1][1] if x[1] == 'subhead' and cst_vin.NUM_HEAD.match(x[3])]
        a_, b_ = plan[2], plan[3]
        t, tn = hl[a_ - 1], (hl[b_] if b_ < len(hl) else None)
        ii = [i for i in range(i0 + 1, j) if L[i] == t]
        if len(ii) != 1: return None, f'the heading "{t[:40]}" stands {len(ii)} times in the chapter in cstall'
        if a_ == 1 and ii[0] != i0 + 1: return None, f'text between the heading "{head}" and its first numbered heading in cstall'
        i0 = ii[0] - 1          # the heading itself is a line of the page (the title of its first unit)
        a = raw.index(f'<p rend="subhead">{a_}. ', a)
        if tn is not None:
            jj = [i for i in range(i0 + 1, j) if L[i] == tn]
            if len(jj) != 1: return None, f'the heading "{tn[:40]}" stands {len(jj)} times in the chapter in cstall'
            j = jj[0]
            b = raw.index(f'<p rend="subhead">{b_ + 1}. ', a)
    elif plan[0] == 'titles':
        # the Parivāra's Soḷasamahāvāra (2026-12-14), divided at its own titles a–b: each title a line of its own in
        # cstall (<p rend="title"> in the XML), found in order from the chapter heading (several stand more than once:
        # "1. Katthapaññattivāro" over the bhikkhus' vāras and again over the paccayavāras); the first, "1.
        # Bhikkhuvibhaṅgo", stands before the chapter heading (<head rend="title">) and opens page 1
        ts = [x[3] for x in C[k - 1][1] if x[1] == 'title']
        pre = ts[0] if L[i0 - 1] == ts[0] else None
        if pre is None: return None, f'no title "{ts[0]}" before the heading "{head}" in cstall'
        pos, at, ra = [i0 - 1], i0, [raw.rindex('>' + H.escape(pre, quote=False) + '</head>', 0, a)]
        rp = a
        for t in ts[1:]:
            at = next((i for i in range(at + 1, j) if L[i] == t), None)
            if at is None: return None, f'the title "{t}" not found in order in the chapter in cstall'
            pos.append(at)
            rp = raw.index('<p rend="title">' + H.escape(t, quote=False) + '</p>', rp + 1); ra.append(rp)
        a_, b_ = plan[2], plan[3]
        lead = [pre] if a_ == 1 else []
        i0 = i0 if a_ == 1 else pos[a_ - 1] - 1
        a = a if a_ == 1 else ra[a_ - 1]
        if b_ < len(ts):
            j, b = pos[b_], ra[b_]
    elif plan[0] != 'chapter':
        return None, f'a page of kind {plan[0]} is not checked yet'
    out = [(None, x) for x in (lead if plan[0] == 'titles' else [])]
    if j == len(L) and L and L[-1] == '':
        j -= 1                                      # the file's last line break
    pend = None
    for x in L[i0 + 1:j]:
        if re.match(r'^\d+ \.$', x):
            # a number alone on its line (the Mahāvagga's §39 and §131, <p rend="hangnum">, 2026-12-13): the number of
            # the verse lines after it, the first of which opens its paragraph
            if pend: return None, f'two numbers alone in a row in cstall ({pend}, {x})'
            pend = x.split()[0]; continue
        m = re.match(r'^(\d+(?:-\d+)?) \. (.*)$', x)
        if pend:
            if m: return None, f'a number alone in cstall before a numbered line ({pend})'
            out.append((pend, x)); pend = None; continue
        out.append((m.group(1), m.group(2)) if m else (None, x))
    if pend: return None, f'a number alone at the end of the page in cstall ({pend})'
    bold = len([m for m in re.finditer(r'<hi rend="bold">(.*?)</hi>', raw[a:b], re.S) if re.sub(r'<[^>]+>', '', m.group(1)).strip()])
    return (out, bold), None

ID = re.compile(r'^\d+\.(\s*\d+\.)*(\s*\d+\s*-\s*\d+\.)?$')   # also "4. 9. 8-10.": one id over three rules (bhi page 12)
def bjt_expected(bjt_dir, book, n):
    """The page's Sinhala entries as tipitaka.lk gives them, read afresh: [(kind, text, [footnotes])], and a count."""
    cfg = BOOKS[book]
    lv, idx = cfg['bjt_start']; k, j = cfg['bjt_plan'][n - 1][:2]
    # books.py bjt_plan's third member (the bhikkhus' Sekhiyakaṇḍa and Adhikaraṇasamathā under one heading): 'upto' /
    # 'after' the one centred entry with that Pāli; 'inner': the vagga headings (level 2) are headings inside the
    # page, and the headings of level 1, which stand after each rule there, are shown as lines of the text
    opts = cfg['bjt_plan'][n - 1][2] if len(cfg['bjt_plan'][n - 1]) > 2 else {}
    inner, cutat, passed = opts.get('inner', False), opts.get('upto') or opts.get('after'), False
    if opts.get('kh'):
        return bjt_expected_kh(bjt_dir, book, n, opts)
    if opts.get('pv'):
        return bjt_expected_pv(bjt_dir, book, n)
    seq = []
    for fn in cfg['bjt']:
        d = json.load(open(os.path.join(bjt_dir, fn), encoding='utf-8'))
        for pg in d['pages']:
            for a, b in zip(pg['pali']['entries'], pg['sinh']['entries']):
                seq.append((a, b, pg['sinh'].get('footnotes', [])))
    hs = [i for i, (a, _, _) in enumerate(seq) if a['type'] == 'heading' and a.get('level') == lv]
    out, kk, jj, started = [], 0, 0, False
    for a, b, fns in seq[hs[idx] + 1:]:
        if a['type'] == 'heading' and a.get('level', 0) >= lv: break
        if a['type'] == 'heading' and a.get('level') == 3:
            kk += 1; jj = 0; continue
        if kk != k: continue
        at, bt = a.get('text', '').strip(), b.get('text', '')
        if cutat:
            here = a['type'] == 'centered' and at == cutat
            if ('upto' in opts and passed) or ('after' in opts and not passed):
                passed = passed or here; continue
            passed = passed or here
        if a['type'] == 'heading' and a.get('level') == 2 and not inner:    # a vagga's heading: the page's own name, not in a row
            jj += 1; continue
        if j is not None and (jj or 1) != j: continue           # what stands before the first vagga heading opens vagga 1
        if a['type'] == 'centered' and ID.match(at): continue
        if not started and a['type'] == 'centered' and at.startswith('නමො තස්ස'): continue
        started = True
        if not bt.strip(): continue
        notes = [f['text'] for lab in re.findall(r'\{([^}]+)\}', bt) for f in fns
                 if f.get('text', '').startswith(lab + '.') or f.get('text', '').startswith(lab + ' ')]
        # tipitaka.lk's editorial mark "$$…$$" (the Pārājikapāḷi's "$$සුදින්නභාණවාරො$$") is not shown (tools/render.py)
        out.append(('h4' if a['type'] == 'heading' and a.get('level') == (2 if inner else 1) else 'p',
                    bt.replace('\r\n', '\n').replace('$$', ''), notes))
    return out

KH_FRONT = ('විනයපිටකෙ', '(දුතියො භාගො)')
def bjt_expected_kh(bjt_dir, book, n, opts):
    """A khandhaka page (the Cūḷavagga, 2026-12-09), read afresh: the entries of the k-th heading of level 3 after the
    book's heading, cut at the numbered headings of level 2 a and b + 1 for a long khandhaka's part; its headings of
    level 1 and 2 are headings of the page (h4), BJT's ids, the Namo line and the second volume's title page are not
    shown."""
    cfg = BOOKS[book]
    lv, idx = cfg['bjt_start']; k = cfg['bjt_plan'][n - 1][0]
    seq = []
    for fn in cfg['bjt']:
        d = json.load(open(os.path.join(bjt_dir, fn), encoding='utf-8'))
        for pg in d['pages']:
            for a, b in zip(pg['pali']['entries'], pg['sinh']['entries']):
                seq.append((a, b, pg['sinh'].get('footnotes', [])))
    hs = [i for i, (a, _, _) in enumerate(seq) if a['type'] == 'heading' and a.get('level') == lv]
    bookname = seq[hs[idx]][0]['text'].strip()
    part, kk = [], 0
    for a, b, fns in seq[hs[idx] + 1:]:
        if a['type'] == 'heading' and a.get('level', 0) >= lv: break
        if a['type'] == 'heading' and a.get('level') == cfg.get('bjt_chapter', 3):
            kk += 1; continue
        if kk == k: part.append((a, b, fns))
    # the Mahāvagga's Mahākhandhaka (2026-12-13): no headings in Buddha Jayanthi, its parts cut after / up to a
    # centred entry
    for key in ('kh_after', 'kh_upto'):
        if key in opts:
            ks = [i for i, (a, _, _) in enumerate(part) if a['type'] == 'centered' and a.get('text', '').strip() == opts[key]]
            if len(ks) != 1:
                return [('p', f'the centred entry {opts[key]} stands {len(ks)} times', [])]
            part = part[ks[0] + 1:] if key == 'kh_after' else part[:ks[0] + 1]
    if 'heads' in opts:
        x, y = opts['heads']
        h2 = [i for i, (a, _, _) in enumerate(part) if a['type'] == 'heading' and a.get('level') == 2]
        part = part[h2[x - 1]:h2[y] if y < len(h2) else len(part)]
    out = []
    for a, b, fns in part:
        at, bt = a.get('text', '').strip(), b.get('text', '')
        if a['type'] == 'centered' and ((ID.match(at) and at == bt.strip()) or at.startswith('නමො තස්ස')
                                        or at in KH_FRONT or at == bookname):
            continue
        if not bt.strip(): continue
        notes = [f['text'] for lab in re.findall(r'\{([^}]+)\}', bt) for f in fns
                 if f.get('text', '').startswith(lab + '.') or f.get('text', '').startswith(lab + ' ')]
        out.append(('h4' if a['type'] == 'heading' else 'p', bt.replace('\r\n', '\n').replace('$$', ''), notes))
    return out

PV_FRONT = ('විනයපිටකෙ', 'දුතියො භාගො')
def bjt_expected_pv(bjt_dir, book, n):
    """A Parivāra page (2026-12-14), read afresh: the entries from the page's first heading (bjt_plan 'from', of its
    'level', the 'nth' of those with that text) to the next page's; its headings are headings of the page (h4) but the
    page's own (opts 'title', not in a row) and a level-1 heading after a text entry that is a vagga's closing line
    ("කඨිනවග්ගො පඨමො."), shown as a line of the text; BJT's ids, the Namo line, the book's name and the second
    volume's title page are not shown."""
    cfg = BOOKS[book]
    seq = []
    for fn in cfg['bjt']:
        d = json.load(open(os.path.join(bjt_dir, fn), encoding='utf-8'))
        for pg in d['pages']:
            for a, b in zip(pg['pali']['entries'], pg['sinh']['entries']):
                seq.append((a, b, pg['sinh'].get('footnotes', [])))
    lv, idx = cfg['bjt_start']
    bookname = [a for a, _, _ in seq if a['type'] == 'heading' and a.get('level') == lv][idx]['text'].strip()
    def start(m):
        o = cfg['bjt_plan'][m - 1][2]
        ks = [i for i, (a, _, _) in enumerate(seq) if a['type'] == 'heading' and a.get('level') == o['level']
              and a.get('text', '').strip().replace('$$', '') == o['from']]
        return ks[o.get('nth', 1) - 1]
    i, e = start(n), (start(n + 1) if n < len(cfg['bjt_plan']) else len(seq))
    opts = cfg['bjt_plan'][n - 1][2]
    if opts.get('title'): i += 1
    out, prev = [], None
    for a, b, fns in seq[i:e]:
        at, bt = a.get('text', '').strip(), b.get('text', '')
        if a['type'] == 'centered' and ((ID.match(at) and at == bt.strip()) or at.startswith('නමො තස්ස')
                                        or at == bookname or at in PV_FRONT):
            continue
        h = a['type'] == 'heading' and not (a.get('level') == 1 and re.search(r'වග්ගො \S+\.$', at)
                                            and prev is not None and prev['type'] != 'heading')
        prev = a
        if not bt.strip(): continue
        notes = [f['text'] for lab in re.findall(r'\{([^}]+)\}', bt) for f in fns
                 if f.get('text', '').startswith(lab + '.') or f.get('text', '').startswith(lab + ' ')]
        out.append(('h4' if h else 'p', bt.replace('\r\n', '\n').replace('$$', ''), notes))
    return out

def check_text_page(book, n, site, bjt_dir, bad):
    cfg = BOOKS[book]
    fn = os.path.join(site, book, f'{cfg["page"]}-{n}.html')
    if not os.path.exists(fn):
        bad(f'{book} {n}: the page is in books.py "built" but not in site/'); return
    P = Page(); P.feed(open(fn, encoding='utf-8').read())
    w = f'{book} {n}'
    # --- Pāli
    exp, err = cst_chapter(book, n)
    if err: bad(f'{w}: {err}'); return
    lines, xml_bold = exp
    page_pali = [t for r in P.rows for _, t in r['pali']] + [t for _, t in (P.vend or {'pali': []})['pali']]
    exp_pali = [translit(t) for _, t in lines]
    if page_pali != exp_pali:
        i = next((i for i, (x, y) in enumerate(zip(page_pali, exp_pali)) if x != y), min(len(page_pali), len(exp_pali)))
        bad(f'{w}: the Pāli differs from cstall at line {i + 1} of {len(exp_pali)} (page has {len(page_pali)}): '
            f'page "{(page_pali[i] if i < len(page_pali) else "")[:50]}" / CST "{(exp_pali[i] if i < len(exp_pali) else "")[:50]}"')
    labs = [l for l, _ in lines if l]
    page_labs = [x for r in P.rows for x in ([r['id'][1:]] if (r['id'] or '').startswith('p') else []) + [a[1:] for a in r['ancs']]]
    if page_labs != labs:
        bad(f'{w}: the rows\' numbers are not CST\'s paragraph numbers in order ({len(page_labs)} on the page, {len(labs)} in CST)')
    first = {l: translit(t) for l, t in lines if l}
    for r in P.rows:
        rl = ([r['id'][1:]] if (r['id'] or '').startswith('p') else []) + [a[1:] for a in r['ancs']]
        body = [t for k, t in r['pali'] if k == 'p']
        for l in rl:
            if first.get(l) not in body:
                bad(f'{w} §{l}: the paragraph CST numbers {l} is not in the row of that number')
        want = rl[0] if len(rl) == 1 else (f'{rl[0]}–{rl[-1]}' if rl else '')
        if r['gut'] != want:
            bad(f'{w} row {r["id"]}: the number shown is "{r["gut"]}", not "{want}"')
    nb = sum(r['bold'] for r in P.rows) + (P.vend['bold'] if P.vend else 0)
    if nb != xml_bold:
        bad(f'{w}: {nb} bold runs in the Pāli on the page, {xml_bold} in CST\'s XML of the chapter')
    # --- Buddha Jayanthi
    eb = bjt_expected(bjt_dir, book, n)
    rows = P.rows + ([P.vend] if P.vend else [])
    page_bjt = [(k, t) for r in rows for k, t in r['bjt'] if k in ('h4', 'p')]
    if page_bjt != [(k, t) for k, t, _ in eb]:
        i = next((i for i, (x, y) in enumerate(zip(page_bjt, eb)) if x != (y[0], y[1])), min(len(page_bjt), len(eb)))
        bad(f'{w}: the Buddha Jayanthi Sinhala differs from tipitaka.lk at entry {i + 1} of {len(eb)} (page has {len(page_bjt)}): '
            f'page "{(page_bjt[i][1] if i < len(page_bjt) else "")[:50]}" / source "{(eb[i][1] if i < len(eb) else "")[:50]}"')
    else:
        i = 0
        for r in rows:
            k = len([1 for kk, _ in r['bjt'] if kk in ('h4', 'p')])
            want = []
            for _, _, notes in eb[i:i + k]:
                for f in notes:
                    if f not in want: want.append(f)
            got = [t for kk, t in r['bjt'] if kk == 'fn']
            if got != want:
                bad(f'{w} row {r["id"]}: the footnotes shown ({len(got)}) are not those its marks call for ({len(want)})')
            if not k and not any(kk == 'sinote' for kk, _ in r['bjt']) and r is not P.vend:
                bad(f'{w} row {r["id"]}: an empty Sinhala pane that does not say so')
            i += k
    # --- the data file's flags
    d = json.load(open(os.path.join(ROOT, 'data', book, f'{cfg["page"]}-{n}.json'), encoding='utf-8'))
    read = SPEC.get((book, n), {}).get('read', {})
    for labs_, lk, ed in d['report']['low']:
        if not all(l in read for l in labs_):
            bad(f'{w} §{labs_}: flagged by the aligner (likeness {lk}, edges {ed}) and not recorded as read')
    if not rows or not P.rows:
        bad(f'{w}: no rows on the page')

def check_all(site, bjt_dir):
    BAD = []
    bad = BAD.append
    pages = {}
    for dp, _, files in os.walk(site):
        for f in files:
            if f.endswith('.html'):
                p = os.path.join(dp, f); pages[os.path.relpath(p, site)] = open(p, encoding='utf-8').read()
    ids = {}
    for rel, t in pages.items():
        P = Page(); P.feed(t); ids[rel] = (set(P.ids), P.hrefs, P.lede)
    for rel, t in sorted(pages.items()):
        if not t.startswith('<!doctype html>'): bad(f'{rel}: no doctype')
        if '<meta charset="utf-8">' not in t or 'name="viewport"' not in t: bad(f'{rel}: charset or viewport meta missing')
        if rel != 'credits.html' and '<!--credline-->' not in t: bad(f'{rel}: no credits link')
        if rel != 'credits.html' and 'id="ux-nav"' not in t: bad(f'{rel}: no reader navigation')
        outside = re.sub(r'<!-- BEGIN TEXT -->.*?<!-- END TEXT -->', '', t, flags=re.S)
        outside = re.sub(r'<style.*?</style>|<script.*?</script>', '', outside, flags=re.S)
        vis = re.sub(r'<[^>]+>', ' ', outside)
        m = PLACE.search(vis)
        if m: bad(f'{rel}: a placeholder ("{m.group(0)}")')
        m = SISTER.search(vis)
        if m: bad(f'{rel}: names a sister site or a source this site does not show ("{m.group(0)}")')
        own, hrefs, lede = ids[rel]
        if lede and len(lede.split()) > 150: bad(f'{rel}: the lede has {len(lede.split())} words (150 at most)')
        for h in hrefs:
            if re.match(r'^(https?:|mailto:)', h): continue
            path, _, frag = h.partition('#')
            tgt = os.path.normpath(os.path.join(os.path.dirname(rel), path)) if path else rel
            if tgt not in pages: bad(f'{rel}: link to a page that is not there: {h}'); continue
            if frag and frag not in ids[tgt][0]: bad(f'{rel}: link to an anchor that is not there: {h}')
    for book in ORDER:
        cfg = BOOKS[book]
        for n in cfg['built']:
            check_text_page(book, n, site, bjt_dir, bad)
        if cfg['built'] and os.path.join(book, 'index.html') not in pages:
            bad(f'{book}: no contents page')
        for n in cfg['built']:
            if f'href="{cfg["page"]}-{n}.html"' not in pages.get(os.path.join(book, 'index.html'), ''):
                bad(f'{book} {n}: the contents page does not link the page')
    # --- the bands: every quote block as sources.json has it, every note labelled; the quotes re-copied from CST
    SRCF = os.path.join(ROOT, 'sources.json')
    S = json.load(open(SRCF, encoding='utf-8')) if os.path.exists(SRCF) else {}
    for rel, t in sorted(pages.items()):
        for m in re.finditer(r'<blockquote class="q" data-src="([^"]+)"><p>(.*?)</p><cite>(.*?)</cite></blockquote>', t, re.S):
            k = m.group(1)
            if k not in S: bad(f'{rel}: a quote with a key that is not in sources.json ({k})')
            elif H.unescape(m.group(2)) != S[k]['disp'] or H.unescape(m.group(3)) != S[k]['cite']:
                bad(f'{rel}: the quote {k} is not as sources.json has it')
        if '<!--Q:' in re.sub(r'<!--Q:[A-Za-z0-9_,]+--><blockquote', '', t): bad(f'{rel}: a quote marker that is not filled')
        band = re.search(r'<section class="band".*?</section>', t, re.S)
        if band:
            for b in re.findall(r'<div class="block">(.*?)</div>', band.group(0), re.S):
                for note in re.findall(r'<p class="note">(.*?)</p>', b, re.S):
                    if 'class="strength st-' not in note: bad(f'{rel}: a note in the band without a strength label')
                if '<blockquote class="q"' not in b: bad(f'{rel}: a block of the band without a quotation')
    for x in add_sources_vin.check(): bad(f'quotes: {x}')
    # --- the study guides
    for x in bd_vin.check_all(): bad(f'guides: {x}')
    # --- the search index (2026-12-14): exactly what the built pages give, every record's link resolving
    for x in gen_search.check(site): bad(f'search: {x}')
    for book in ORDER:
        for n in BOOKS[book]['built']:
            t = pages.get(os.path.join(book, f'{BOOKS[book]["page"]}-{n}.html'), '')
            for gid in bd_vin.load(book, n):
                if t.count(f'id="bd-{gid}"') + t.count(f'aria-controls="bd-{gid}"') == 0 and gid not in t:
                    bad(f'{book} {n}: the guide {gid} is not on the page')
    return BAD, len(pages)

if __name__ == '__main__':
    bjt = next(a[6:] for a in sys.argv if a.startswith('--bjt='))
    site = next((a[7:] for a in sys.argv if a.startswith('--site=')), os.path.join(ROOT, 'site'))
    BAD, n = check_all(site, bjt)
    for b in BAD: print('BAD', b)
    print(f'{n} pages checked · BAD {len(BAD)}')
    sys.exit(1 if BAD else 0)
