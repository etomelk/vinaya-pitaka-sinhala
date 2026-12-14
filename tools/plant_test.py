"""Plant one error of each kind in a copy of the site and expect tools/check_site.py to find every one.

  python3 tools/plant_test.py --bjt=<tipitaka.lk>/public/static/text      needs CST_ROMN, cstall/
It works on the first built page of the first book that has one, or on the pages named with --pages=bhi:4,bhi:12 (a
text run plants in one page of each new kind). Run it after any change to check_site.py, render.py or the readers; the count it prints ("N of N planted errors caught") goes into the log.
"""
import os, re, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS, BUILD_ORDER
import check_site, gen_search

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def sub1(pat, rep, t, flags=re.S):
    u, k = re.subn(pat, rep, t, count=1, flags=flags)
    assert k == 1, f'the planting pattern did not match: {pat[:60]}'
    return u

def swap_rows(t):
    rows = list(re.finditer(r'<div class="row[^"]*" id="p\d+">.*?\n</div>', t, re.S))
    a, b = rows[2], rows[3]
    return t[:a.start()] + b.group(0) + t[a.end():b.start()] + a.group(0) + t[b.end():]

PLANTS = [
    # the letter planted is ක, or ග where the text already has ක there (the Cūḷavagga's page 1, 2026-12-09)
    ('a letter changed in the Pāli', lambda t: sub1(r'(<div class="pane pali"[^>]*>.*?<p>[^<]{20})([^<])', lambda m: m.group(1) + ('ග' if m.group(2) == 'ක' else 'ක'), t)),
    ('a letter changed in the Sinhala', lambda t: sub1(r'(<div class="pane bjt">.*?<p>[^<]{20})([^<])', lambda m: m.group(1) + ('ග' if m.group(2) == 'ක' else 'ක'), t)),
    ('a Sinhala paragraph dropped', lambda t: sub1(r'(<div class="pane bjt">(?:(?!</div>).)*?<p>(?:(?!</p>).)*</p>)<p>(?:(?!</p>).)*</p>', r'\1', t)),
    ('a Pāli paragraph dropped', lambda t: sub1(r'(<div class="pane pali"[^>]*>(?:(?!</div>).)*?<p>(?:(?!</p>).)*</p>)<p>(?:(?!</p>).)*</p>', r'\1', t)),
    ('a row\'s anchor renamed', lambda t: sub1(r'(<div class="row[^"]*" id="p)(\d+)(">(?:(?!<div class="row).)*<div class="row[^"]*" id="p)', r'\g<1>9\2\3', t)),
    ('two rows in the other order', swap_rows),
    ('a footnote dropped', lambda t: sub1(r'<p class="fn">(?:(?!</p>).)*</p>', '', t)),
    ('CST\'s bold dropped from a word', lambda t: sub1(r'(<div class="pane pali"[^>]*>(?:(?!</div>).)*?)<b>((?:(?!</b>).)*)</b>', r'\1\2', t)),
    # the letter planted is ක, or ග where the heading already has ක there (a heading such as “… පඨමඅනියතසික්ඛාපදං”)
    ('a rule heading changed', lambda t: sub1(r'(<h4 class="sih">[^<]{3})([^<])', lambda m: m.group(1) + ('ග' if m.group(2) == 'ක' else 'ක'), t)),
    ('a closing line dropped', lambda t: sub1(r'(<section class="vend".*?<div class="pane bjt">(?:(?!</div>).)*)<p[^>]*>(?:(?!</p>).)*</p>(</div>)', r'\1\2', t)),
    ('a link to a page that is not there', lambda t: sub1(r'<a href="index\.html">All pages</a>', '<a href="indexx.html">All pages</a>', t)),
    ('a sister site named in the lede', lambda t: sub1(r'(<p class="lede">)', r'\1Khuddaka ', t)),
    ('a letter changed in the search index', None),       # planted in the page's book's index file, not the page
]

def run(book, n, bjt):
    """Plant every error in the page (book, n) in turn; returns (caught, total). A plant the page gives no place for
    (a footnote where the Sinhala has none, two rows to swap on a page of one row) is skipped and said so."""
    rel = os.path.join(book, f'{BOOKS[book]["page"]}-{n}.html')
    caught, total = 0, len(PLANTS)
    for name, f in PLANTS:
        tmp = tempfile.mkdtemp()
        site = os.path.join(tmp, 'site'); shutil.copytree(os.path.join(ROOT, 'site'), site)
        p = os.path.join(site, rel)
        t = open(p, encoding='utf-8').read()
        if name == 'a footnote dropped' and '<p class="fn">' not in t:
            print('skipped ' + name + ' (the page has no footnote in its Sinhala)'); total -= 1; shutil.rmtree(tmp); continue
        try:
            u = f(t) if f else t + ' '
        except (AssertionError, IndexError):
            print('skipped ' + name + ' (the page has no place for it)'); total -= 1; shutil.rmtree(tmp); continue
        assert u != t, name
        if f is None:                                  # the index: a Sinhala letter of the book's file changed
            ix = os.path.join(site, 'search', f'{book}.json')
            s = open(ix, encoding='utf-8').read()
            m = re.search(r'[\u0D9A-\u0DC6]', s[len(s) // 2:])
            i = len(s) // 2 + m.start()
            open(ix, 'w', encoding='utf-8').write(s[:i] + ('ග' if s[i] == 'ක' else 'ක') + s[i + 1:])
        else:
            open(p, 'w', encoding='utf-8').write(u)
            gen_search.write(site)    # the index rebuilt from the planted page, as build_site would: the page's own checks must catch it
        bad, _ = check_site.check_all(site, bjt)
        print(('caught ' if bad else 'MISSED ') + name + (': ' + bad[0][:110] if bad else ''))
        caught += bool(bad)
        shutil.rmtree(tmp)
    return caught, total

if __name__ == '__main__':
    bjt = next(a[6:] for a in sys.argv if a.startswith('--bjt='))
    base, _ = check_site.check_all(os.path.join(ROOT, 'site'), bjt)
    if base:
        sys.exit(f'the site itself has BAD {len(base)}: fix that first')
    # --pages=bhi:4,bhi:12 plants in those pages; by default the first built page of the first book that has one
    arg = next((a[8:] for a in sys.argv if a.startswith('--pages=')), None)
    if arg:
        pages = [(x.split(':')[0], int(x.split(':')[1])) for x in arg.split(',')]
    else:
        book = next(b for b in BUILD_ORDER if BOOKS[b]['built'])
        pages = [(book, BOOKS[book]['built'][0])]
    caught = total = 0
    for book, n in pages:
        if len(pages) > 1: print(f'— {book} {n}')
        c, t = run(book, n, bjt); caught += c; total += t
    print(f'{caught} of {total} planted errors caught')
    sys.exit(0 if caught == total else 1)
