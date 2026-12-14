"""The logs of errors found in the sources (data/source_errors/<source>.json): list them, print a report to send,
mark them reported, and check after a new download whether they have been fixed upstream.
Ported from the Khuddaka site (2026-12-14, autopilot), changed for this site's two logs: there is no de Zoysa here.

Errors are never fixed on the site: the text is shown as the source gives it, the error is logged here, and the
owner decides whether to report it. When the source is corrected and downloaded again, the pages are regenerated
from it (tools/sync_sources.py).

  python3 tools/source_errors.py list [source]                  every entry, with its status
  python3 tools/source_errors.py report tipitaka.lk|cst         the entries not yet reported, as a plain-text report
  python3 tools/source_errors.py mark reported CST-001 TLK-002 … set status (reported | fixed | waiting), with today's date
  python3 tools/source_errors.py check [--src=<folder of the clones>] [--write]
        counts each entry's “check” text in its source file again (the clones `bash tools/setup.sh` makes, by default
        ../sources); an entry whose count has dropped is reported as probably fixed upstream (with --write its status
        becomes “fixed”); read the source before trusting it. Exit code 0 always (it reports, it does not judge).
  python3 tools/source_errors.py add <source> [--src=…] book=bhi cst=663 file=… line=… where='…' given='…'
        expected='…' check='text copied from the file' [note='…']
        appends an entry with the next id, counting the check text in the source file itself.

Sources and where their “file” paths start:
  tipitaka.lk  TLK-…  <src>/tipitaka.lk          (Buddha Jayanthi, "public/static/text/vp-….json"; GitHub issues there)
  cst          CST-…  <src>/tipitaka-xml/romn    (the Pāli edition, "vin02m1.mul.xml"; UTF-16, the XML as it stands,
                                                  so a check text may hold markup such as <pb …/>)
"""
import sys, os, json, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'data', 'source_errors')
SOURCES = ('tipitaka.lk', 'cst')
PREFIX = {'tipitaka.lk': 'TLK', 'cst': 'CST'}
SUB = {'tipitaka.lk': ['tipitaka.lk'], 'cst': ['tipitaka-xml/romn', 'tipitaka-xml']}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS
BOOK = {k: v['pa'] for k, v in BOOKS.items()}


def load(src):
    return json.load(open(os.path.join(DIR, src + '.json'), encoding='utf-8'))


def save(src, d):
    with open(os.path.join(DIR, src + '.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def opts(args):
    return dict(a[2:].split('=', 1) for a in args if a.startswith('--') and '=' in a)


def src_root(args, src):
    base = opts(args).get('src') or os.path.join(ROOT, '..', 'sources')
    return os.path.join(base, SUB[src][0])


def src_path(args, src, file):
    """The file under the first of the source's roots that holds it (a bare name in CST's romn, a path with folders
    from the clone's root)."""
    base = opts(args).get('src') or os.path.join(ROOT, '..', 'sources')
    for sub in SUB[src]:
        p = os.path.join(base, sub, file)
        if os.path.exists(p):
            return p
    return os.path.join(base, SUB[src][0], file)


def read(path):
    """A source file as text: the CST XML is UTF-16 (with its byte-order mark), the others UTF-8."""
    b = open(path, 'rb').read()
    return b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8')


def cmd_list(args):
    for src in ([a for a in args if a in SOURCES] or SOURCES):
        d = load(src)
        counts = {}
        for e in d['errors']:
            counts[e['status']] = counts.get(e['status'], 0) + 1
        print(f'== {src}: ' + ', '.join(f'{n} {s}' for s, n in counts.items()))
        for e in d['errors']:
            when = e.get('reported') or ''
            print(f"  {e['id']}  {e['status']:<8} {when:<10} {e['book']:<10} §{e['cst'] or '–':<8} {e['file']}: "
                  f"{e['where']} · {e['given']}")


def cmd_report(args):
    src = args[0] if args and args[0] in SOURCES else sys.exit('report: name a source (tipitaka.lk or cst)')
    d = load(src)
    todo = [e for e in d['errors'] if e['status'] == 'waiting']
    if not todo:
        print('Nothing to report.')
        return
    print(f'Errors noticed in {src}, found while building a Vinaya Piṭaka reading site ({datetime.date.today()}).')
    print('Each entry gives the file, the place, the text as it stands and what it seems it should be.\n')
    book = None
    for e in todo:
        if e['book'] != book:
            book = e['book']
            print(f'— {BOOK.get(book, book)}')
        where = e['where'] + (f' (CST §{e["cst"]})' if e['cst'] else '')
        line = f', line {e["line"]}' if e.get('line') else ''
        print(f"  {e['file']}{line} · {where}")
        print(f"      now:       {e['given']}")
        if e['expected']:
            print(f"      should be: {e['expected']}")
        if e['note']:
            print(f"      note:      {e['note']}")
    print(f'\n{len(todo)} entries; ids for our log: {", ".join(e["id"] for e in todo)}')


def cmd_mark(args):
    if len(args) < 2 or args[0] not in ('reported', 'fixed', 'waiting'):
        sys.exit('mark: status (reported | fixed | waiting) and one or more ids')
    status, ids = args[0], set(args[1:])
    today = str(datetime.date.today())
    for src in SOURCES:
        d = load(src)
        changed = False
        for e in d['errors']:
            if e['id'] in ids:
                e['status'] = status
                changed = True
                ids.discard(e['id'])
                if status in ('reported', 'fixed'):
                    e[status] = today
                print(e['id'], '→', status)
        if changed:
            save(src, d)
    if ids:
        sys.exit(f'not found: {sorted(ids)}')


def cmd_check(args):
    write = '--write' in args
    today = str(datetime.date.today())
    for src in SOURCES:
        root = src_root(args, src)
        if not os.path.isdir(root):
            print(f'== {src}: skipped ({root} not found; run bash tools/setup.sh)')
            continue
        d = load(src)
        changed = False
        n_ok = n_manual = 0
        for e in d['errors']:
            if e['status'] == 'fixed':
                continue
            if not e.get('check'):
                n_manual += 1
                continue
            path = src_path(args, src, e['file'])
            if not os.path.exists(path):
                print(f"  {e['id']}: {e['file']} not found under {root}")
                continue
            now = read(path).count(e['check']['text'])
            if now < e['check']['count']:
                print(f"  {e['id']}: “{e['check']['text']}” now {now}×, was {e['check']['count']}× in {e['file']}: "
                      'probably fixed upstream (read it)')
                if write:
                    e['status'] = 'fixed'
                    e['fixed'] = today
                    changed = True
            else:
                n_ok += 1
                if now > e['check']['count']:
                    print(f"  {e['id']}: “{e['check']['text']}” now {now}×, was {e['check']['count']}× (read it)")
        print(f'== {src}: {n_ok} still in the source, {n_manual} to check by hand (no check text)')
        if changed:
            save(src, d)


def cmd_add(args):
    src = args[0] if args and args[0] in SOURCES else sys.exit('add: name a source (tipitaka.lk or cst)')
    kv = dict(a.split('=', 1) for a in args[1:] if '=' in a and not a.startswith('--'))
    for k in ('book', 'file', 'where', 'given', 'check'):
        if k not in kv:
            sys.exit(f'add: {k}= is needed')
    path = src_path(args, src, kv['file'])
    n = read(path).count(kv['check'])
    if n == 0:
        sys.exit(f'add: check text not found in {path}')
    d = load(src)
    nums = [int(e['id'].split('-')[1]) for e in d['errors']]
    e = {'id': f'{PREFIX[src]}-{max(nums or [0]) + 1:03d}', 'book': kv['book'], 'cst': kv.get('cst'),
         'file': kv['file'], 'line': int(kv['line']) if kv.get('line', '').isdigit() else kv.get('line'),
         'where': kv['where'], 'given': kv['given'], 'expected': kv.get('expected', ''), 'note': kv.get('note', ''),
         'check': {'count': n, 'text': kv['check']}, 'status': 'waiting', 'found': str(datetime.date.today()),
         'reported': None, 'fixed': None}
    d['errors'].append(e)
    save(src, d)
    print(e['id'], 'added:', e['where'], '·', e['given'], f"(check ×{n})")


if __name__ == '__main__':
    cmd, rest = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ('list', [])
    {'list': cmd_list, 'report': cmd_report, 'mark': cmd_mark, 'check': cmd_check,
     'add': cmd_add}.get(cmd, lambda a: sys.exit(__doc__))(rest)
