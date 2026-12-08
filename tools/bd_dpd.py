"""Digital Pāḷi Dictionary lookup for the study guides.

  python3 tools/bd_dpd.py ekaka [--pages 1,5] [--first 1]     writes bd_work/<book>/<first>.dpd.json per group
  python3 tools/bd_dpd.py --word cittaṃ                        looks up one inflected form

Setup (not committed): download the latest release of https://github.com/digitalpalidictionary/dpd-db/releases
(the asset dpd.db.tar.xz), unpack it, and put dpd.db in dpd/ at the root of this repository (or point DPD_DB at
it). The database (docs.dpdict.net, Developer Docs): table `lookup` maps an inflected form (`lookup_key`) to a
JSON list of headword ids (`headwords`); table `dpd_headwords` has `id`, `lemma_1` (headword with its sense
number, e.g. "citta 1.1"), `pos`, `meaning_1` (contextual meaning), `meaning_lit`, `meaning_2` (Buddhadatta) and
`inflections` (comma-separated). Table and column names are checked when the database is opened.
DPD is CC BY-NC-SA 4.0: the site credits it on the Ones' contents page; this site is non-commercial.
"""
import os, re, sys, json, sqlite3, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.environ.get('DPD_DB') or os.path.join(ROOT, 'dpd', 'dpd.db')
QUOTES = re.compile(r'[‘’“”"\'`]+')          # dropped: CST's ‘‘…’’ti closes on the word ("upapajjantī’’ti")
PUNCT = re.compile(r'[.,;:!?()\[\]–—\-…]+')    # becomes a space
# the stock opening and closing words of a sutta: skipped in the DPD list when it keeps it short
STOCK = set('evaṃ me sutaṃ ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati jetavane anāthapiṇḍikassa ārāme tatra kho '
            'bhikkhū āmantesi bhikkhavo ti bhadante te bhagavato paccassosuṃ etadavoca paṭhamaṃ dutiyaṃ tatiyaṃ '
            'catutthaṃ pañcamaṃ chaṭṭhaṃ sattamaṃ aṭṭhamaṃ navamaṃ dasamaṃ'.split())

def available():
    return os.path.isfile(DB)

def words(text):
    text = unicodedata.normalize('NFC', text).lower()
    return PUNCT.sub(' ', QUOTES.sub('', text)).split()

def strip_sense(lemma):
    return re.sub(r'\s*\d+(?:\.\d+)*$', '', lemma).strip()

class DPD:
    def __init__(self, path=DB):
        self.con = sqlite3.connect(f'file:{path}?mode=ro', uri=True)
        cur = self.con.cursor()
        tables = {r[0] for r in cur.execute("select name from sqlite_master where type='table'")}
        for t in ('lookup', 'dpd_headwords'):
            if t not in tables:
                raise SystemExit(f'DPD: table {t} not in {path}; tables: {sorted(tables)[:20]}. Check docs.dpdict.net.')
        cols = {r[1] for r in cur.execute('pragma table_info(dpd_headwords)')}
        for c in ('id', 'lemma_1', 'pos', 'meaning_1', 'meaning_lit', 'meaning_2', 'family_compound'):
            if c not in cols:
                raise SystemExit(f'DPD: column dpd_headwords.{c} not found; columns: {sorted(cols)}')
        lcols = {r[1] for r in cur.execute('pragma table_info(lookup)')}
        if not {'lookup_key', 'headwords'} <= lcols:
            raise SystemExit(f'DPD: lookup needs lookup_key and headwords; columns: {sorted(lcols)}')
        self.cache = {}

    def headwords(self, form):
        """[{'id','headword','lemma','pos','meaning'}] for one inflected form (lower case, no punctuation)."""
        if form in self.cache:
            return self.cache[form]
        cur = self.con.cursor()
        row = cur.execute('select headwords from lookup where lookup_key=?', (form,)).fetchone()
        out = []
        if row and row[0]:
            ids = json.loads(row[0])
            if ids:
                q = ','.join('?' * len(ids))
                for i, lemma, pos, m1, mlit, m2, fam in cur.execute(
                        f'select id, lemma_1, pos, meaning_1, meaning_lit, meaning_2, family_compound from dpd_headwords where id in ({q})', ids):
                    meaning = m1 or m2 or ''
                    if mlit:
                        meaning += f' (lit. {mlit})'
                    out.append({'id': i, 'headword': strip_sense(lemma), 'lemma': lemma, 'pos': pos, 'meaning': meaning,
                                'members': [re.sub(r'\d+$', '', m) for m in (fam or '').split()]})   # family_compound
        self.cache[form] = out
        return out

    def headwords_in(self, text):
        """{headword: set of forms of the text that DPD gives it} — for the checker. A compound's members
        (DPD's family_compound, e.g. itthi and rūpa for itthirūpaṃ) count as headwords of the text too."""
        out = {}
        for w in set(words(text)):
            for f in [w] + self.sandhi_parts(w):      # 'pabhassaramidaṃ' = pabhassaraṃ + idaṃ
                for h in self.headwords(f):
                    out.setdefault(h['headword'].lower(), set()).add(w)
                    for m in h['members']:
                        out.setdefault(m.lower(), set()).add(w)
        return out

    def sandhi_parts(self, form):
        """The words DPD's deconstructor splits a form into (every reading), without the form itself."""
        row = self.con.execute('select deconstructor from lookup where lookup_key=?', (form,)).fetchone()
        parts = set()
        if row and row[0]:
            for reading in json.loads(row[0]):
                parts.update(x.strip() for x in reading.split('+'))
        parts.discard(form)
        return sorted(parts)

    def entries(self, text, skip_stock=True):
        """The DPD list for a group: [{form, headword, pos, meaning}], one per (form, headword), in order of first
        occurrence; forms DPD does not know are listed with headword None."""
        seen = set(); out = []
        for w in words(text):
            if w in seen or (skip_stock and w in STOCK):
                continue
            seen.add(w)
            hs = self.headwords(w)
            if not hs:
                out.append({'form': w, 'headword': None, 'pos': '', 'meaning': ''})
            for h in hs:
                e = {'form': w, 'headword': h['lemma'], 'pos': h['pos'], 'meaning': h['meaning']}
                if len(h['members']) > 1:
                    e['members'] = ' + '.join(h['members'])
                out.append(e)
        return out

def write_group_lists(book, pages=None, first=None):
    import bd_render
    dpd = DPD()
    G = bd_render.units(book)
    outdir = os.path.join(ROOT, 'bd_work', book); os.makedirs(outdir, exist_ok=True)
    n = 0
    for page, gs in G.items():
        pn = int(re.search(r'\d+', page).group(0))
        if pages and pn not in pages:
            continue
        for g in gs:
            if first and g['first'] != first:
                continue
            text = bd_render.group_text(book, page, g['first'])
            ent = dpd.entries(text)
            if len(ent) > 400:        # long groups keep the stock words out; short ones may keep them
                ent = dpd.entries(text, skip_stock=True)
            with open(os.path.join(outdir, f'{g["first"]}.dpd.json'), 'w', encoding='utf-8') as f:
                json.dump(ent, f, ensure_ascii=False, indent=0)
            n += 1
            unknown = sum(1 for e in ent if e['headword'] is None)
            print(f'{page} {g["first"]}: {len(ent)} entries, {unknown} forms unknown to DPD')
    print(f'{n} DPD lists written to bd_work/{book}/')

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--word' in a:
        w = a[a.index('--word') + 1]
        for h in DPD().headwords(words(w)[0]):
            print(h)
        sys.exit()
    if not available():
        sys.exit(f'DPD database not found at {DB}: see the note at the top of tools/bd_dpd.py')
    pages = [int(x) for x in a[a.index('--pages') + 1].split(',')] if '--pages' in a else None
    first = a[a.index('--first') + 1] if '--first' in a else None
    book = next((x for x in a if not x.startswith('--') and not x.replace(',', '').isdigit()), 'ekaka')
    write_group_lists(book, pages, first)
