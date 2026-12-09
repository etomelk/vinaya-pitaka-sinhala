"""Line up the Buddha Jayanthi (BJT) units of a page with CST's numbered paragraphs, by comparing the two Pāli texts.

The Khuddaka site's tools/align_kn.py (its prose line-up, written for the Nettippakaraṇa and used for its other prose
books), unchanged in method: both Pāli texts are reduced to bare Sinhala letters (CST through tools/translit.py;
punctuation, digits, quote marks, joiners, CST's variant notes and bold marks, BJT's footnote marks and emphasis and
the abbreviation mark "pe" removed). The units that carry a heading (CST's subhead of a training rule, BJT's heading
of the same rule) must open a group, so the page is lined up piece by piece between them, by dynamic programming (a
group is m BJT units against n CST paragraphs, scored by the likeness of its opening and of its ending, less the
difference in length); then each edge between two groups is moved by up to three BJT units either way where both
edges read better. Every row whose likeness is below 0.8 is reported, **to be read in both Pāli texts before the page
is published**; what is read is written in tools/tr_spec.py ('bjt_shift', 'bjt_join', 'bjt_groups', 'bjt_patch').
  python3 tools/align_vin.py <book> [page]  --bjt=<tipitaka.lk>/public/static/text      needs CST_ROMN
"""
import sys, os, re, math, unicodedata
from difflib import SequenceMatcher
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translit import translit
import cst_vin

def norm(s):
    s = unicodedata.normalize('NFC', s)
    s = re.sub(r'\((?:[^()]|\([^()]*\))*\)', '', s)     # variant notes (they may hold brackets)
    s = re.sub(r'\{[^}]*\}|\*\*', '', s)                 # BJT footnote marks, emphasis
    s = s.replace('පෙ', '')
    s = re.sub(r'[^඀-෿]', '', s).replace('්', '').replace('‍', '')
    return s.replace('ංම', 'ම').replace('ංඞ', 'ඞ').replace('ං', 'ම')

def cst_text(u):
    return norm(translit(cst_vin.plain(' '.join(t for _, t in u['lines']))))

def bjt_text(u):
    t = ' '.join(re.sub(r'^\s*[\d\-]+\s*\.+\s*', '', e['text']) for e in u['pali'] if e['type'] != 'centered')
    return norm(t)

def ratio(a, b):
    return SequenceMatcher(None, a, b, autojunk=False).ratio()

H = 40

def align(cs, bp, max_m=40, max_n=24):
    """cs: [(label, normalised text)] (CST); bp: [normalised text] (BJT). Returns [(BJT indexes, CST labels, likeness)]."""
    nb, nc = len(bp), len(cs)
    pb = [0]; pc = [0]
    for x in bp: pb.append(pb[-1] + len(x) + 1)
    for _, x in cs: pc.append(pc[-1] + len(x) + 1)
    hd, tl = {}, {}
    def h(i, j):
        if (i, j) not in hd: hd[i, j] = ratio(bp[i][:H], cs[j][1][:H])
        return hd[i, j]
    def t(i, j):
        if (i, j) not in tl: tl[i, j] = ratio(bp[i][-H:], cs[j][1][-H:])
        return tl[i, j]
    NEG = -1e18
    f = [[NEG] * (nc + 1) for _ in range(nb + 1)]; back = {}
    f[0][0] = 0
    for i in range(nb + 1):
        for j in range(nc + 1):
            if f[i][j] == NEG or (i == nb and j == nc):
                continue
            for m in range(1, max_m + 1):
                if i + m > nb: break
                for n in range(1, (max_n if m == 1 else 3) + 1):
                    if j + n > nc: break
                    if m > 3 and n > 1: break
                    L1, L2 = pb[i + m] - pb[i], pc[j + n] - pc[j]
                    sc = h(i, j) + t(i + m - 1, j + n - 1) - abs(math.log(L1 / L2)) - 0.05 * (m + n - 2)
                    if f[i][j] + sc > f[i + m][j + n]:
                        f[i + m][j + n] = f[i][j] + sc; back[i + m, j + n] = (i, j)
    if f[nb][nc] == NEG:
        sys.exit('no alignment found')
    groups, ij = [], (nb, nc)
    while ij != (0, 0):
        pi, pj = back[ij]; groups.append((list(range(pi, ij[0])), list(range(pj, ij[1])))); ij = (pi, pj)
    groups.reverse()
    return [(us, [cs[k][0] for k in ps], round(ratio(''.join(bp[k] for k in us), ''.join(cs[k][1] for k in ps)), 2))
            for us, ps in groups]

def _full(u):
    """A BJT unit's Pāli, all its entries (centred ones too), normalised: for comparing the edges of prose groups."""
    return norm(' '.join(re.sub(r'^\s*[\d\-]+\s*\.+\s*', '', e['text']) for e in u['pali']))

CLOSE_WORDS = [norm(w) for w in ('නිට්ඨිත', 'සමත්ත')]

def is_head(u):
    """A BJT unit that is only centred entries none of which is a closing line (the khandhakas' headings)."""
    if not u['pali'] or not all(e['type'] == 'centered' for e in u['pali']):
        return False
    t = _full(u)
    return bool(t) and not any(w in t for w in CLOSE_WORDS)

def is_close(u):
    """A BJT unit that is only centred entries, the last a closing line ("… නිට්ඨිතං", "… සමත්තා")."""
    if not u['pali'] or not all(e['type'] == 'centered' for e in u['pali']):
        return False
    t = norm(u['pali'][-1]['text'])
    return any(w in t for w in CLOSE_WORDS)

def head_text(u, side):
    if side == 'cst':
        return norm(translit(cst_vin.plain(' '.join(u.get('over', []) + [u['title']]))))
    return norm(' '.join(u.get('pali_over', []) + [u['pali_title']]))

def match_heads(cu, bu, ct, bt, floor=0.7):
    """The titled units of CST (ct) and of BJT (bt) paired in order where their headings read alike: ([CST unit
    indexes], [BJT unit indexes]) of the pairs. A heading is compared with its numbers left out ("1. Tajjanīyakammaṃ"
    against "1. තජ්ජනීයකම්මං"), and also by its last part alone where one edition gives a heading over another."""
    A = [head_text(cu[k], 'cst') for k in ct]; B = [head_text(bu[k], 'bjt') for k in bt]
    def sim(x, y):
        if not x or not y: return 0
        return ratio(x, y)
    n, m = len(A), len(B)
    f = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            r = sim(A[i], B[j])
            f[i][j] = max(f[i + 1][j], f[i][j + 1], (r + f[i + 1][j + 1]) if r >= floor else -1)
    out, i, j = [], 0, 0
    while i < n and j < m:
        r = sim(A[i], B[j])
        if r >= floor and abs(f[i][j] - (r + f[i + 1][j + 1])) < 1e-9:
            out.append((ct[i], bt[j])); i += 1; j += 1
        elif f[i][j] == f[i + 1][j]:
            i += 1
        else:
            j += 1
    # a pair that would leave text on one side only before it (the Samuccayakkhandhaka's first page: Buddha Jayanthi
    # gives its "1. සුක්කවිසට්ඨි" and "1. අපටිච්ඡන්නමානත්තං" both before §97's text, CST its "Appaṭicchannamānattaṃ"
    # before §98) is not an anchor: the text between is lined up by likeness
    keep, pa, pb = [], 0, 0
    for a, b in out:
        if (a == pa) != (b == pb):
            continue
        keep.append((a, b)); pa, pb = a, b
    return [a for a, _ in keep], [b for _, b in keep]

def prose_align(chapter, text):
    """A prose book (the Nettippakaraṇa, 2026-11-24): CST's numbered paragraphs hold many BJT entries each. The units
    that carry a title (CST's subhead, BJT's heading: the hārasampāta's sixteen parts) must open a group, so the page is
    aligned piece by piece between them; then each edge between two groups is moved by up to three BJT units either
    way where that makes the earlier group end, and the later begin, more like their CST paragraphs (a short entry such
    as "ඉදං පරවචනං." can fall on the wrong side). Groups are one CST paragraph each; where a BJT entry runs over the
    start of a CST paragraph, the two rows are joined by hand (tr_spec 'bjt_join', read in both Pāli texts)."""
    cu, bu = chapter['units'], text['units']
    ct = [k for k, u in enumerate(cu) if u.get('title')]
    bt = [k for k, u in enumerate(bu) if u.get('si_title')]
    if not bt:
        ct = []                     # titles in CST only (the Niddesa's "Hārasaṅkhepo" …): nothing to anchor on
    if len(ct) != len(bt):
        # the Cūḷavagga's khandhakas (2026-12-09): CST's headings and Buddha Jayanthi's are not one to one (many of
        # CST's are centred entries in Buddha Jayanthi, some of Buddha Jayanthi's are not in CST), so the page is
        # anchored only where both have a heading of the same words: the two lists of headings are matched in order
        # (dynamic programming over the likeness of their letters, a pair counted only at 0.7 or more), and the
        # units of every matched pair open a group. (On the Khuddaka site, where CST's sections and BJT's headings were
        # not one to one, nothing was anchored; no page of the Vinaya built before the Cūḷavagga has such a case.)
        ct, bt = match_heads(cu, bu, ct, bt); unequal = True
    else:
        unequal = False
    lead = 0
    if ct and bt and ct[0] == 0 and bt[0] > 0:
        # the bhikkhus' Pācittiya, Pāṭidesanīya and Sekhiya (2026-12-08): Buddha Jayanthi gives the kaṇḍa's opening
        # line ("ඉමෙ ඛො පනායස්මන්තො …") before the first heading, CST after it, in the first rule's first paragraph:
        # those units open the first group, whose heading is then its second (or later) unit
        lead = bt[0]; bt = [0] + bt[1:]
    cuts = list(zip([0] + ct, [0] + bt)) + [(len(cu), len(bu))]
    g = []
    for (c0, b0), (c1, b1) in zip(cuts, cuts[1:]):
        if c0 == c1 and b0 == b1:
            continue
        if c0 == c1 or b0 == b1:
            sys.exit('prose_align: a title with no text on one side')
        cs = [(u['label'], cst_text(u)) for u in cu[c0:c1]]
        bp = [bjt_text(u) for u in bu[b0:b1]]
        sub = align(cs, bp) if len(cs) > 1 else [(list(range(len(bp))), [cs[0][0]], 0)]
        g += [([b0 + x for x in us], labs, r) for us, labs, r in sub]
    full = [_full(u) for u in bu]
    lab = {u['label']: cst_text(u) for u in cu}
    def edge(a, b):
        A = ''.join(full[x] for x in a[0]); Bt = ''.join(full[x] for x in b[0])
        ca = ''.join(lab[l] for l in a[1]); cb = ''.join(lab[l] for l in b[1])
        return ratio(A[-H:], ca[-H:]) + ratio(Bt[:H], cb[:H])
    titled = {k for k in bt} | set(range(lead + 1))
    for i in range(len(g) - 1):
        best = edge(g[i], g[i + 1]); moved = True
        while moved:
            moved = False
            a, b = g[i], g[i + 1]
            for d in (1, 2, 3):
                cands = []
                if len(a[0]) > d and not any(x in titled for x in a[0][-d:]):
                    cands.append(((a[0][:-d], a[1], 0), (a[0][-d:] + b[0], b[1], 0)))
                if len(b[0]) > d and not any(x in titled for x in b[0][1:d + 1]) and b[0][0] not in titled:
                    cands.append(((a[0] + b[0][:d], a[1], 0), (b[0][d:], b[1], 0)))
                for na, nb in cands:
                    e = edge(na, nb)
                    if e > best + 1e-9:
                        best, g[i], g[i + 1], moved = e, na, nb, True
    if unequal:
        # the Cūḷavagga (2026-12-09, text part 1): where a CST heading is a centred entry in Buddha Jayanthi (not a
        # heading of its own, so nothing anchors it, and the edges above do not see it: centred entries have no text
        # for bjt_text), the aligner leaves it at the end of the row before ("… ආකඞ්ඛමානඡක්කං නිට්ඨිතං. /
        # අට්ඨාරසවත්තං"). Read in both Pāli texts on page 1: every centred entry that ends a row and is not a closing
        # line ("… නිට්ඨිතං", "… සමත්තං") is a heading of what follows it in Buddha Jayanthi (CST's own heading there,
        # or one CST puts at the next paragraph, or Buddha Jayanthi's bracketed "[ඡන්නස්ස භික්ඛුනො සම්මාවත්තනං]"), so
        # such a trailing run goes to the next row, which it opens.
        # And the other way: Buddha Jayanthi closes many sections with a centred line ("අපටිච්ඡන්නමානත්තං
        # නිට්ඨිතං.") where CST has none; the edges above, which compare the last letters, may then push that line
        # into the next row. A row that opens with such a closing line gives it back to the row before.
        for i in range(1, len(g)):
            us = g[i][0]; k = 0
            while k < len(us) - 1 and is_close(bu[us[k]]):
                k += 1
            if k:
                g[i - 1], g[i] = (g[i - 1][0] + us[:k], g[i - 1][1], 0), (us[k:], g[i][1], 0)
        for i in range(len(g) - 1):
            us = g[i][0]; k = len(us)
            while k > 1 and is_head(bu[us[k - 1]]):
                k -= 1
            if k < len(us):
                g[i], g[i + 1] = (us[:k], g[i][1], 0), (us[k:] + g[i + 1][0], g[i + 1][1], 0)
    def score(us, labs):
        return round(ratio(''.join(bjt_text(bu[k]) for k in us), ''.join(cst_text(next(u for u in cu if u['label'] == l)) for l in labs)), 2)
    return [(us, labs, score(us, labs)) for us, labs, _ in g]

def page_align(chapter, text, fix=None, patch=None, prose=False, shift=None, split=None):
    """chapter: a CST chapter (tools/cst_kn.py); text: the BJT text (tools/bjt_kn.py); fix: tr_spec's 'bjt_groups' for
    the page, [(BJT unit indexes, CST labels)] given in full by hand, which replaces the computed line-up; patch:
    tr_spec's 'bjt_patch', [(BJT unit numbers as BJT prints them, CST labels)] read by hand for part of the page: the
    computed groups that share a unit with the patch are replaced by it, and they must cover exactly the same units."""
    cs = [(u['label'], cst_text(u)) for u in chapter['units']]
    bp = [bjt_text(u) for u in text['units']]
    lab = dict(cs)
    def score(us, labs):
        return round(ratio(''.join(bp[k] for k in us), ''.join(lab[l] for l in labs)), 2)
    if fix:
        return [(us, labs, score(us, labs)) for us, labs in fix]
    if prose:
        g = prose_align(chapter, text)
        # tr_spec 'bjt_shift' (the Paṭisambhidāmagga, 2026-11-25): {CST label: k}, the first k BJT units of that
        # label's row (a centred closing line of the section before, "ලක්ඛණත්තිකනිදෙදසො.", read in both Pāli texts)
        # belong to the row before it
        # (a negative k: the last -k BJT units of the row before go to that label's row: a heading and the opening of
        # a section the aligner left in the row before, where no title anchors it)
        # tr_spec 'bjt_split' (the Bhikkhunīvibhaṅga's page 4, 2026-12-08): {first CST label: [k1, k2, …]}: a group in
        # which the aligner put several CST paragraphs (a one-line rule, "Talaghātake pācittiya"nti, with the paragraph
        # before it) although Buddha Jayanthi has entries for each; read in both Pāli texts, the group is divided, the
        # first k1 BJT units to the first paragraph, the next k2 to the second …
        for l, k in (shift or {}).items():
            i = next(i for i, x in enumerate(g) if x[1][0] == l)
            if k > 0:
                assert i > 0 and len(g[i][0]) > k, f'bjt_shift: row {l} cannot give up {k} units'
                g[i - 1] = (g[i - 1][0] + g[i][0][:k], g[i - 1][1], 0)
                g[i] = (g[i][0][k:], g[i][1], 0)
            else:
                assert i > 0 and len(g[i - 1][0]) > -k, f'bjt_shift: the row before {l} cannot give up {-k} units'
                g[i] = (g[i - 1][0][k:] + g[i][0], g[i][1], 0)
                g[i - 1] = (g[i - 1][0][:k], g[i - 1][1], 0)
            g[i - 1] = (g[i - 1][0], g[i - 1][1], score(*g[i - 1][:2])); g[i] = (g[i][0], g[i][1], score(*g[i][:2]))
        # (2026-12-09, the Cūḷavagga's page 6) the shifts are applied before the splits, so that a split can divide a
        # row the shifts have filled; on the pages that had both before (pct 1) they touch other rows, the same result
        for l, ks in (split or {}).items():
            i = next(i for i, x in enumerate(g) if x[1][0] == l)
            us, labs, _ = g[i]
            assert len(ks) == len(labs) and sum(ks) == len(us) and min(ks) > 0, f'bjt_split: {l} does not fit its group'
            new, at = [], 0
            for lb, k in zip(labs, ks):
                part = us[at:at + k]; at += k
                # a part that is only centred entries (the one-line rule) has no text for score(): compare all of it
                r = score(part, [lb]) if any(bp[x] for x in part) else \
                    round(ratio(''.join(_full(text['units'][x]) for x in part), lab[lb]), 2)
                new.append((part, [lb], r))
            g[i:i + 1] = new
        return g
    if len(cs) == 1:
        return [(list(range(len(bp))), [cs[0][0]], round(ratio(''.join(bp), cs[0][1]), 2))]
    g = align(cs, bp)
    if not patch:
        return g
    ns = [u['n'] for u in text['units']]
    pg = []
    for bn, labs in patch:
        us = []
        for n in bn:
            assert ns.count(n) == 1, f'bjt_patch: BJT unit {n!r} is not on the page exactly once'
            us.append(ns.index(n))
        pg.append((us, labs))
    pu = {k for us, _ in pg for k in us}; pl = {l for _, labs in pg for l in labs}
    hit = [x for x in g if set(x[0]) & pu or set(x[1]) & pl]
    assert {k for x in hit for k in x[0]} == pu and {l for x in hit for l in x[1]} == pl, \
        'bjt_patch: the patch does not cover exactly the computed groups it replaces'
    out = [x for x in g if x not in hit] + [(us, labs, score(us, labs)) for us, labs in pg]
    order = {l: i for i, (l, _) in enumerate(cs)}
    out.sort(key=lambda x: order[x[1][0]])
    # a patch row may hold no BJT unit at all (the Apadāna's pages 58 and 61, 2026-11-17: verses Buddha Jayanthi does
    # not have); the order is checked over the rows that hold some
    full = [x for x in out if x[0]]
    for a, b in zip(full, full[1:]):
        assert max(a[0]) < min(b[0]), 'bjt_patch: BJT units out of order'
    return out

if __name__ == '__main__':
    import bjt_vin, tr_spec
    from books import BOOKS
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    bjt = next(a[6:] for a in sys.argv if a.startswith('--bjt='))
    cfg = BOOKS[args[0]]
    for k in ([int(args[1])] if len(args) > 1 else cfg['built']):
        C = cst_vin.page(args[0], k); B = bjt_vin.page(bjt, args[0], k)
        sp = tr_spec.SPEC.get((args[0], k), {})
        g = page_align(C, B, sp.get('bjt_groups'), sp.get('bjt_patch'), True, sp.get('bjt_shift'), sp.get('bjt_split'))
        print(f'— {k}. {C["name"]}')
        for us, labs, r in g:
            flag = '' if r >= 0.8 else '   <-- read'
            print(f"  CST §{','.join(labs):<8} BJT units {us[0] + 1}–{us[-1] + 1} ({len(us)}; BJT's numbers {[B['units'][x]['n'] for x in us if B['units'][x]['n']]})  {r}{flag}")
