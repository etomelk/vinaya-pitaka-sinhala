"""Build the two Digital Pāḷi Dictionary tables the study-guide tools read, from the DPD source repository.

  python3 tools/dpd_build.py <dpd-db clone>            writes dpd/dpd.db (or $DPD_DB)

The published dpd.db (a GitHub release asset) cannot be downloaded from the cloud build environment, but the
repository https://github.com/digitalpalidictionary/dpd-db can be cloned. It holds the headword table
(db/backup_tsv/dpd_headwords_part_*.tsv: id, lemma_1, pos, meanings, family_compound, stem, pattern) and the
inflection templates (db/inflections/inflection_templates.xlsx: sheet "index" names each pattern and its cell
range in sheet "declensions"; in a template, row 0 is the header, column 0 the case names, odd columns > 0 the
endings, several per cell separated by line breaks). An inflected form is stem + ending, as DPD's own
db/inflections/generate_inflection_tables.py makes it: a stem "-" means an indeclinable (the headword is its only
form), a stem holding "!" means the headword is already inflected, and "*" is dropped from a stem.

Tables written: dpd_headwords(id, lemma_1, pos, meaning_1, meaning_lit, meaning_2, family_compound) and
lookup(lookup_key, headwords) — headwords is a JSON list of ids, as in the published database — which is all
tools/bd_dpd.py reads. Keys (lower case): the headword, stem + every ending of its template, and the joined forms
DPD lists in "inflections_api_ca_eva_iti" (cittañca, cittanti, cittampi…). Not rebuilt: DPD's sandhi deconstructor
(computed by a separate program), so the lookup's deconstructor column is empty and bd_dpd.sandhi_parts finds nothing. Credit: Digital Pāḷi Dictionary,
CC BY-NC-SA (already credited on the contents pages).
"""
import csv, glob, json, os, re, sqlite3, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('DPD_DB') or os.path.join(ROOT, 'dpd', 'dpd.db')
csv.field_size_limit(10**8)

def col_index(letters):
    n = 0
    for c in letters:
        n = n * 26 + ord(c) - 64
    return n

def templates(xlsx):
    """{pattern: [endings…]} from the spreadsheet (DPD before 2026)."""
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    grid = [[('' if v is None else str(v)) for v in row] for row in wb['declensions'].iter_rows(values_only=True)]
    out = {}
    for name, rng, like in ((r[0], r[1], r[2]) for r in wb['index'].iter_rows(min_row=2, values_only=True) if r and r[0]):
        a, b = rng.split(':')
        (c1, r1), (c2, r2) = (re.match(r'([A-Z]+)(\d+)', x).groups() for x in (a, b))
        c1, c2, r1, r2 = col_index(c1), col_index(c2), int(r1), int(r2)
        ends = set()
        for r in range(r1 + 1, r2 + 1):          # rows after the header
            if r - 1 >= len(grid):
                break
            row = grid[r - 1]
            for c in range(c1 + 1, c2 + 1, 2):   # odd columns of the template: the endings
                if c - 1 < len(row):
                    for e in row[c - 1].split('\n'):
                        e = e.strip()
                        if e:
                            ends.add(e)
        out[name] = sorted(ends)
    return out

def strip_sense(lemma):
    return re.sub(r'\s*\d+(?:\.\d+)*$', '', lemma).strip()

def templates_tsv(folder):
    """{pattern: [endings…]} from the TSV templates DPD has used since 2026 (db/inflections/templates_index.tsv and
    templates/<pattern>.tsv: row 0 the header, column 0 the row names, odd columns the endings, several in a cell
    separated by ", ")."""
    out = {}
    with open(os.path.join(folder, 'templates_index.tsv'), encoding='utf-8', newline='') as f:
        pats = [r['pattern'] for r in csv.DictReader(f, delimiter='\t') if r.get('pattern')]
    for name in pats:
        ends = set()
        with open(os.path.join(folder, 'templates', name + '.tsv'), encoding='utf-8', newline='') as f:
            rows = list(csv.reader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
        for row in rows[1:]:
            for c in range(1, len(row), 2):
                for e in row[c].split(','):
                    e = e.strip()
                    if e:
                        ends.add(e)
        out[name] = sorted(ends)
    return out

def main(src):
    inf = os.path.join(src, 'db', 'inflections')
    xlsx = os.path.join(inf, 'inflection_templates.xlsx')
    tpl = templates(xlsx) if os.path.exists(xlsx) else templates_tsv(inf)
    files = sorted(glob.glob(os.path.join(src, 'db', 'backup_tsv', 'dpd_headwords_part_*.tsv')))
    if not files:
        sys.exit(f'no headword TSV files under {src}/db/backup_tsv')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    if os.path.exists(OUT):
        os.remove(OUT)
    con = sqlite3.connect(OUT)
    con.execute('create table dpd_headwords (id integer primary key, lemma_1 text, pos text, meaning_1 text, '
                'meaning_lit text, meaning_2 text, family_compound text, stem text, pattern text)')
    lookup = {}
    n = missing = 0
    for fn in files:
        with open(fn, encoding='utf-8', newline='') as f:
            for row in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_ALL):
                i = int(row['id'])
                con.execute('insert into dpd_headwords values (?,?,?,?,?,?,?,?,?)',
                            (i, row['lemma_1'], row['pos'], row['meaning_1'], row['meaning_lit'], row['meaning_2'],
                             row['family_compound'], row['stem'], row['pattern']))
                n += 1
                forms = {strip_sense(row['lemma_1']).lower()}
                stem, pat = row['stem'], row['pattern']
                if stem != '-' and '!' not in stem and pat:
                    if pat not in tpl:
                        missing += 1
                    else:
                        s = re.sub(r'[!*]', '', stem)
                        forms.update((s + e).lower() for e in tpl[pat])
                # the joined forms DPD lists for the headword (cittañca, cittanti, cittampi, cittameva…)
                forms.update(w.strip().lower() for w in row.get('inflections_api_ca_eva_iti', '').split(',') if w.strip())
                for w in forms:
                    lookup.setdefault(w, []).append(i)
    con.execute('create table lookup (lookup_key text primary key, headwords text, deconstructor text)')
    con.executemany('insert into lookup values (?,?,?)', ((k, json.dumps(v), '') for k, v in lookup.items()))
    con.commit()
    con.close()
    print(f'{OUT}: {n} headwords, {len(tpl)} templates, {len(lookup)} lookup keys'
          + (f', {missing} headwords with a pattern not in the templates' if missing else ''))

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
