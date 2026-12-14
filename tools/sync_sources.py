"""Bring the site into step with its sources (tipitaka.lk's maintainer asks that the texts be kept in step by regular
pulls): regenerate every built page's text data from freshly downloaded CST (VRI) and tipitaka.lk (Buddha Jayanthi)
files, rebuild the pages, contents pages, home page and maps, run the checks, and write a plain report of what
changed, row by row. It never publishes: the monthly scheduled task commits the result to a branch of its own
(sync-YYYY-MM) for the owner to review and merge. Ported from the Khuddaka site's (2026-12-14, autopilot); this site
has no de Zoysa, so it takes only --bjt.

  bash tools/setup.sh --dpd             (downloads or updates the sources into ../sources, builds dpd/dpd.db if missing;
                                         prints BJT=… and the CST_ROMN export: export CST_ROMN before running this)
  python3 tools/sync_sources.py --bjt=<tipitaka.lk>/public/static/text
        [--report SYNC_REPORT.md] [--src=<folder of the clones, default ../sources>]

Exit code: 0 nothing changed (the report is printed, no file written unless --report is given); 10 the text of some
rows changed (report written, all checks pass); 1 a step failed or a check did not pass (the report says which; nothing
should be merged until it is read).
A change the report lists is a change upstream: rebuilding from unchanged sources leaves `git status` clean (tested
2026-12-14). Changes are expected from tipitaka.lk (its Buddha Jayanthi Pāli was corrected upstream more than once in
November 2026) and, rarely, from CST. Where a page's line-up changes, or gen_text stops on a row the aligner now
flags, read the rows it names in both Pāli texts (tools/align_view.py) and record them in tools/tr_spec.py before
merging.
"""
import sys, os, json, glob, subprocess, difflib, datetime, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS, ORDER

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_ROW = ('labels', 'likeness', 'edges')
SKIP_PAGE = ('rows',)
LABEL = {'cst': 'Pāli (CST)', 'bjt': 'Sinhala · Buddha Jayanthi (tipitaka.lk; its Pāli too, used for the line-up)',
         'end': 'closing lines', 'report': 'the aligner’s report (rows joined, low likeness): read them'}


def arg(name):
    for a in sys.argv:
        if a.startswith(name + '='):
            return a.split('=', 1)[1]
    return None


def run(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def built_books():
    return [b for b in ORDER if BOOKS[b].get('built')]


def snapshot():
    """Per page its own fields, per row its fields, from data/<book>/<page>-N.json of the built pages."""
    pages, rows = {}, {}
    for b in built_books():
        for n in BOOKS[b]['built']:
            f = os.path.join(ROOT, 'data', b, f"{BOOKS[b]['page']}-{n}.json")
            if not os.path.exists(f):
                continue
            d = json.load(open(f, encoding='utf-8'))
            pages[(b, n)] = {k: v for k, v in d.items() if k not in SKIP_PAGE}
            for r in d.get('rows', []):
                key = '–'.join(str(x) for x in r.get('labels', [])) or 'text'
                rows[(b, n, key)] = {k: v for k, v in r.items() if k not in SKIP_ROW}
    return pages, rows


def flat(v):
    """A field as plain text strings, for comparing and showing."""
    if v is None:
        return []
    if isinstance(v, (int, float, bool)):
        return [str(v)]
    if isinstance(v, str):
        return [v]
    if isinstance(v, dict):
        out = []
        for k, x in v.items():
            out += [f'{k}:'] + flat(x)
        return out
    out = []
    for x in v:
        out += flat(x)
    return out


def word_diff(a, b, room=12):
    """The changed places between two texts, each with a few words around it."""
    aw, bw = a.split(), b.split()
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, aw, bw, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        before = ' '.join(aw[max(0, i1 - 4):i1])
        out.append(f"…{before} [{' '.join(aw[i1:i2]) or '—'}] → [{' '.join(bw[j1:j2]) or '—'}]…")
        if len(out) >= room:
            out.append('… (more changes in this text)')
            break
    return out or ['(the same words; the structure of the entry changed: footnotes, line kinds or headings)']


def main():
    bjt = arg('--bjt')
    report = arg('--report') or os.path.join(ROOT, 'SYNC_REPORT.md')
    if not bjt:
        sys.exit(__doc__)
    old_pages, old = snapshot()
    problems = []
    books = built_books()

    # 1. the text data of every built page, from the downloaded sources
    for b in books:        # one process per book (the readers load the book's sources once); it stops at the first page
        code, msg = run(['python3', 'tools/gen_text.py', b] + [str(n) for n in BOOKS[b]['built']]
                        + [f'--bjt={bjt}'])
        if code:
            problems.append(f'Regenerating {b} stopped (a source changed its units or paragraphs; read it and update '
                            f'tools/tr_spec.py by hand, in both Pāli texts; the pages after it were not regenerated): '
                            f'{msg[-500:]}')
    # 2. the pages, contents pages, home page and maps (every number on a map is computed from CST), then the shared parts
    code, msg = run(['python3', 'tools/build_site.py'] + books)
    if code:
        problems.append(f'build_site.py: {msg[-400:]}')
    for b in books:
        if BOOKS[b].get('maps'):
            code, msg = run(['python3', 'tools/gen_maps.py', b])
            if code:
                problems.append(f'gen_maps.py {b} (a read result asserted on the maps no longer holds): {msg[-600:]}')
    for t in ('ux_nav.py', 'credit_link.py'):
        code, msg = run(['python3', f'tools/{t}'])
        if code:
            problems.append(f'{t}: {msg[-300:]}')

    # 3. what changed, page by page and row by row
    new_pages, new = snapshot()
    changes = []

    def bk(k):
        return (ORDER.index(k[0]),) + tuple(k[1:2])
    for key in sorted(set(old_pages) | set(new_pages), key=bk):
        o, n_ = old_pages.get(key, {}), new_pages.get(key, {})
        for f in sorted(set(o) | set(n_)):
            a, c = flat(o.get(f)), flat(n_.get(f))
            if a != c:
                changes.append(((key[0], key[1], 'page'), LABEL.get(f, f), word_diff(' '.join(a), ' '.join(c))))
    for key in sorted(set(old) | set(new), key=lambda k: bk(k) + (k[2],)):
        o, n_ = old.get(key), new.get(key)
        if o is None or n_ is None:
            changes.append((key, 'the row itself', ['added (the line-up changed)' if o is None
                                                    else 'removed (the line-up changed)']))
            continue
        for f in sorted(set(o) | set(n_)):
            a, c = flat(o.get(f)), flat(n_.get(f))
            if a != c:
                changes.append((key, LABEL.get(f, f), word_diff(' '.join(a), ' '.join(c))))

    # 4. the checks: the site against the sources (check_site also re-copies every quote from CST and runs the study
    #    guides' check; plant_test is for changes to the tools, not run here), the logged errors against the sources
    code, msg = run(['python3', 'tools/check_site.py', f'--bjt={bjt}'])
    last = msg.strip().splitlines()[-1] if msg.strip() else 'no output'
    if code or not re.search(r'BAD 0\b', last):
        bad = [l for l in msg.splitlines() if re.search(r'BAD|FAIL|differ|missing|stale', l, re.I)]
        problems.append('check_site: ' + last + '\n' + '\n'.join(bad)[:3000])
    src_opt = [f'--src={arg("--src")}'] if arg('--src') else []
    code, fixed = run(['python3', 'tools/source_errors.py', 'check'] + src_opt)
    heads = {d: run(['git', '-C', os.path.join(arg('--src') or os.path.join(ROOT, '..', 'sources'), d), 'log', '-1',
                     '--format=%h %ci'])[1] for d in ('tipitaka-xml', 'tipitaka.lk')}

    # 5. the report
    today = datetime.date.today().isoformat()
    L = [f'# Source sync, {today}', '', 'Sources checked: ' + '; '.join(f'{d} {h}' for d, h in heads.items()), '']
    if problems:
        L += ['**Something needs attention before this is merged:**', ''] + [f'- {p}' for p in problems] + ['']
    if changes:
        places = {k for k, _, _ in changes}
        L += [f'**{len(places)} place{"s" * (len(places) != 1)} changed upstream** ({len(changes)} text'
              f'{"s" * (len(changes) != 1)}). Nothing is published until this branch is merged into `main`.', '']
        cur = None
        for key, label, diffs in changes:
            if key != cur:
                b, n, where = key
                where = 'the page' if where == 'page' else f'row §{where}'
                L += ['', f"## {BOOKS[b]['pa']} · {BOOKS[b]['page']}-{n}.html · {where}"]
                cur = key
            L.append(f'- **{label}**')
            L += [f'  - {d}' for d in diffs]
    else:
        L += ['No text changed upstream since the last build.', '']
    L += ['', '## Logged errors and the sources', '', '```', fixed[-4000:] if fixed else '(no output)', '```']
    if changes or problems or arg('--report'):
        open(report, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        print(f'{len(changes)} changed texts, {len(problems)} problems; report: {os.path.relpath(report, ROOT)}')
    else:              # nothing to review: no report file, so the working tree stays clean
        print('\n'.join(L))
    sys.exit(1 if problems else (10 if changes else 0))


if __name__ == '__main__':
    main()
