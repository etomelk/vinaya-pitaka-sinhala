"""Show both Pāli texts of a page's rows, for reading the rows the line-up flags (AUTOPILOT.md, "Text, part N").

  python3 tools/align_view.py <book> <page> [<§> …] [--full] --bjt=<tipitaka.lk>/public/static/text     needs CST_ROMN

Without a § it shows every row tools/gen_text.py would flag (likeness below 0.8, or an opening or ending below 0.6)
and every row that holds more than one CST paragraph. For each row: CST's Pāli in Sinhala script and Buddha Jayanthi's
Pāli, entry by entry; the opening and the ending of each (--full: the whole text), and the row before and after in
one line each, so that a misplaced entry can be seen. Nothing is written: what is read goes into tools/tr_spec.py.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translit import translit
from tr_spec import SPEC
import cst_vin, bjt_vin, align_vin, gen_text

def cut(t, full, n=260):
    return t if full or len(t) <= 2 * n else t[:n] + ' […] ' + t[-n:]

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    bjt = next(a[6:] for a in sys.argv if a.startswith('--bjt='))
    full = '--full' in sys.argv
    book, n, want = args[0], int(args[1]), args[2:]
    ch, bt = cst_vin.page(book, n), bjt_vin.page(bjt, book, n)
    sp = SPEC.get((book, n), {})
    g = align_vin.page_align(ch, bt, sp.get('bjt_groups'), sp.get('bjt_patch'), True, sp.get('bjt_shift'), sp.get('bjt_split'))
    unit = {u['label']: u for u in ch['units']}
    def one(us, labs):
        c = ' / '.join(translit(cst_vin.plain(t)) for l in labs for _, t in unit[l]['lines'])
        b = ' / '.join(e['text'].replace('\n', ' ') for k in us for e in bt['units'][k]['pali'])
        return c, b
    for i, (us, labs, r) in enumerate(g):
        e = gen_text.edges(ch, bt, us, labs)
        flagged = r < 0.8 or min(e) < 0.6 or len(labs) > 1
        if (want and not set(want) & set(labs)) or (not want and not flagged):
            continue
        print(f'=== §{",".join(labs)}  likeness {r}, opening {e[0]}, ending {e[1]}; BJT units {us[0] + 1}–{us[-1] + 1}'
              + (f'; heading "{unit[labs[0]]["title"]}"' if 'title' in unit[labs[0]] else ''))
        if i:
            c, b = one(*g[i - 1][:2]); print(f'  (before, §{g[i - 1][1][-1]} ends)  CST: …{c[-90:]}\n                         BJT: …{b[-90:]}')
        c, b = one(us, labs)
        print('  CST:', cut(c, full)); print('  BJT:', cut(b, full))
        if i + 1 < len(g):
            c, b = one(*g[i + 1][:2]); print(f'  (after, §{g[i + 1][1][0]} begins)  CST: {c[:90]}…\n                         BJT: {b[:90]}…')
