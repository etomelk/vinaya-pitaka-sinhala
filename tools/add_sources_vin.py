"""Copy the quotations of the pages (tools/q/<book><N>.py) out of the CST files into sources.json.

A quote is never typed. Each entry names a CST file, where in it the passage stands, and the first and last words of
the passage (several (first, last) pairs for a quote with omissions, shown joined by " … "):
    KEY: (file, where, (first words, last words))  or  (file, where, [(first, last), …])  [, citation]
The script copies the text from the first words to the last exactly as cstall/ has it, drops the bracketed notes
(CST's variant readings and its references), joins the lines, puts it in Sinhala script and writes it with its
citation. It stops if the first words are not found exactly once in the region, or the last words do not follow
them, or the passage is over 1500 letters. (The Khuddaka site's tools/add_sources_kn.py, written afresh and short.)
  - the book's commentary (BOOKS[book]['cst_a'], the Samantapāsādikā): where = (book, page, label), label as
    tools/vin_text.py gives it ('656', '657-8', 'intro', 'end'). Cited "Samantapāsādikā, Bhikkhunīvibhaṅgavaṇṇanā,
    Paṭhamapārājikasikkhāpadavaṇṇanā §656". Keys SP<page>_<k>.
  - the book's own text (BOOKS[book]['cst']): where = (book, page, CST label), from the page's data file. Cited
    "Bhikkhunīvibhaṅga, Pārājikakaṇḍa §657". Keys end _<BOOK><page> (e.g. BHI1_657_BHI1).
  - any other converted file: where = its CST paragraph number; the entry must give its own citation.
  python3 tools/add_sources_vin.py                  add or refresh every part
  python3 tools/add_sources_vin.py --check          check that every entry is still copied exactly (no writing)
  python3 tools/add_sources_vin.py --dry <file>     copy and print one part; writes nothing
  python3 tools/add_sources_vin.py --only <file>    add one part (once its claims are read)
A key may appear once in all the parts; a key in sources.json with other text is refused unless its part is re-added.
"""
import sys, json, re, os, glob, importlib.util, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translit import translit
from books import BOOKS
import vin_text, cstq_lines, cst_vin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'sources.json')
NOTE = re.compile(r'\s*\((?:[^()]|\([^()]*\))*\)')
COMM_NAME = {'vin01a': 'Samantapāsādikā', 'vin02a1': 'Samantapāsādikā', 'vin02a2': 'Samantapāsādikā',
             'vin02a3': 'Samantapāsādikā', 'vin02a4': 'Samantapāsādikā'}
COMM_BOOK = {'bhi': 'Bhikkhunīvibhaṅgavaṇṇanā',
             'pct': 'Bhikkhuvibhaṅgavaṇṇanā',     # its own closing line: "Bhikkhuvibhaṅgavaṇṇanā niṭṭhitā." (vin02a1)
             'prj': 'Pārājikakaṇḍa-aṭṭhakathā',   # vin01a's own heading; every prj label carries its citation (vin_text.prj_part)
             'cv': 'Cūḷavagga-aṭṭhakathā',        # vin02a3's own heading; every cv label carries its citation (vin_text.cv_part)
             'mv': 'Mahāvagga-aṭṭhakathā',        # vin02a2's own heading; every mv label carries its citation (vin_text.kh_part)
             'pv': 'Parivāra-aṭṭhakathā'}         # vin02a4's own heading; every pv label carries its citation (vin_text.pv_part)
_c = {}

def flat(s):
    return re.sub(r'\s+', ' ', NOTE.sub('', unicodedata.normalize('NFC', s))).strip()

def region(file, where):
    """(the region's text with notes dropped, the citation or None)."""
    if isinstance(where, tuple) and where[0] in BOOKS:
        book, n, label = where
        cfg = BOOKS[book]
        if file == cfg['cst_a']:
            if ('a', book, n) not in _c: _c['a', book, n] = vin_text.comm_part(book, n)
            P = _c['a', book, n]
            if label not in P['parts']: sys.exit(f'{file} {where}: no such label (labels: {P["order"]})')
            if label in P.get('cite', {}): return flat(P['parts'][label]), P['cite'][label]
            rule = P['rule'].get(label)
            cite = f'{COMM_NAME[file]}, {COMM_BOOK[book]}, ' + (re.sub(r'^\d+(?:-\d+)*\. ', '', rule) + f' §{label.replace("-", "–")}' if rule
                                                           else cst_vin.clean_name(P['head']) + ('' if label == 'intro' else ', the close'))
            return flat(P['parts'][label]), cite
        if file == cfg['cst']:
            d = json.load(open(os.path.join(ROOT, 'data', book, f'{cfg["page"]}-{n}.json'), encoding='utf-8'))
            u = next((u for r in d['rows'] for u in r['cst'] if u['label'] == label), None)
            if u is None: sys.exit(f'{file} {where}: no such paragraph on the page')
            name = re.sub("khandhako$", "khandhaka", re.sub("vaggo$", "vagga", re.sub(r" \(\d+\)$", "", d["name"]).rstrip("ṃ")))
            if book == 'pv': name = re.sub("o$", "a", name)     # the Parivāra's chapters: "Soḷasamahāvāro" → "Soḷasamahāvāra"
            return flat(cst_vin.plain(' '.join(t for st in u['stanzas'] for _, t in st))), f'{cfg["pa"]}, {name} §{label}'
        sys.exit(f'{file} {where}: not the book\'s text or commentary')
    L = cstq_lines.lines(file)
    out, on = [], False
    for x in L:
        m = re.match(r'^(\d+(?:-\d+)?) \. (.*)$', x)
        if m:
            on = m.group(1) == str(where)
            if on: out.append(m.group(2))
        elif on:
            out.append(x)
    if not out: sys.exit(f'{file}: no paragraph {where}')
    return flat(' '.join(out)), None

def copy(key, entry):
    file, where, spans = entry[0], entry[1], entry[2]
    text, cite = region(file, where)
    if len(entry) > 3: cite = entry[3]
    if not cite: sys.exit(f'{key}: an entry from {file} must give its own citation')
    if isinstance(spans, tuple): spans = [spans]
    pieces, pos = [], 0
    for first, last in spans:
        first, last = flat(first), flat(last)
        if text.count(first) != 1: sys.exit(f'{key}: the first words stand {text.count(first)} times in the region: "{first}"')
        a = text.index(first)
        if a < pos: sys.exit(f'{key}: the pieces are not in order')
        b = text.find(last, a)
        if b < 0: sys.exit(f'{key}: the last words do not follow the first: "{last}"')
        pieces.append(text[a:b + len(last)]); pos = b + len(last)
    ro = ' … '.join(pieces)
    if len(ro) > 1500: sys.exit(f'{key}: the passage has {len(ro)} letters (1500 at most)')
    si = translit(ro)
    return {'ro': ro, 'si': si, 'disp': si, 'cite': cite, 'file': file}

def parts():
    return sorted(glob.glob(os.path.join(ROOT, 'tools', 'q', '*.py')))

def load_part(path):
    spec = importlib.util.spec_from_file_location('q_' + os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.Q

def check():
    """[problems]: every entry of every part re-copied and compared with sources.json."""
    S = json.load(open(SRC, encoding='utf-8')) if os.path.exists(SRC) else {}
    bad, seen = [], set()
    for p in parts():
        for k, e in load_part(p).items():
            if k in seen: bad.append(f'{k}: the key stands in two parts')
            seen.add(k)
            if S.get(k) != copy(k, e): bad.append(f'{k} ({os.path.basename(p)}): sources.json does not hold the passage as CST has it now')
    for k in S:
        if k not in seen: bad.append(f'{k}: in sources.json but in no part')
    return bad

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--check' in args:
        bad = check()
        print('\n'.join(bad) or 'every quote is copied exactly'); sys.exit(1 if bad else 0)
    if '--dry' in args:
        for k, e in load_part(args[args.index('--dry') + 1]).items():
            q = copy(k, e); print(f'{k}  [{q["cite"]}]\n   {q["ro"]}\n')
        sys.exit(0)
    S = json.load(open(SRC, encoding='utf-8')) if os.path.exists(SRC) else {}
    todo = [args[args.index('--only') + 1]] if '--only' in args else parts()
    n = 0
    for p in todo:
        for k, e in load_part(p).items():
            S[k] = copy(k, e); n += 1
    json.dump(S, open(SRC, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(n, 'quotes written;', len(S), 'in sources.json')
