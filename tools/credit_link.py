"""Add the "Sources & credits" link after the footer of every page in site/ (idempotent; the only credits line on a page
besides the site bar: source notes do not repeat it).

  python3 tools/credit_link.py            every page in site/ (run after a map generator or any hand-made page change)
tools/build_site.py calls apply() on each vagga page it writes; tools/check_site.py reports a page without the link.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
MARK = '<!--credline-->'

def line(rel):
    return (f'{MARK}<p class="credline" style="margin:10px 0 0;text-align:center;font-family:var(--f-latin);font-size:14px;'
            f'color:var(--faint)"><a href="{rel}credits.html" style="color:var(--accent)">Sources &amp; credits · '
            f'මූලාශ්‍ර</a></p>')

def apply(html, rel):
    """rel: the path from the page to site/, '' or '../'."""
    html = re.sub(re.escape(MARK) + r'<p class="credline".*?</p>', '', html, flags=re.S)
    if '</footer>' not in html:
        raise SystemExit('no </footer> in the page')
    i = html.rindex('</footer>') + len('</footer>')
    html = html[:i] + line(rel) + html[i:]
    # the footer line and the site bar carry the link; the source notes no longer repeat it (owner, 2026-10-25)
    html = re.sub(r' ?<span class="credsrc">.*?</span>', '', html, flags=re.S)
    html = re.sub(r'\n?<p class="srcnote">\s*</p>', '', html)
    return html

def main():
    n = 0
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith('.html') or (dirpath == SITE and f == 'credits.html'):
                continue
            p = os.path.join(dirpath, f)
            rel = '../' * os.path.relpath(dirpath, SITE).count(os.sep) + ('../' if dirpath != SITE else '')
            t = open(p, encoding='utf-8').read()
            u = apply(t, rel)
            if u != t:
                open(p, 'w', encoding='utf-8').write(u); n += 1
    print(n, 'pages updated')

if __name__ == '__main__':
    main()
