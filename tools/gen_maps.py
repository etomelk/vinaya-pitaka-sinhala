"""Write the maps of a book: site/<book>/master-map.html and site/<book>/abhidhamma-map.html (the "map of the notes").

  python3 tools/gen_maps.py bhi          needs CST_ROMN

The Khuddaka site's tools/gen_maps.py, for this site's data. Everything on the maps is computed here or copied: from
the page data (data/<book>/vagga-<n>.json), the hand-written parts (src/<book>/), the bands and their quotes
(sources.json). Facts read by hand are asserted, so a change in the sources stops the script instead of changing a map
silently. The maps cover the pages built so far and say so; rerun after every new page, band or guide.
- Master map: the book's own tools/maps_<book>.py (tables computed from CST).
- Map of the notes (file abhidhamma-map.html, as on the sister sites): every link the bands make, counted by
  strength and by source.
- **The mind map is not ported yet** (the sister sites' mind-map.html: a branch per page, a leaf per guide): it is
  made when a book's pages are all built (AUTOPILOT.md, the maps chunk); tools/assets/ is not copied until then.
"""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS
import render, build_site, cst_vin
from translit import translit as T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc = render.esc
def attr(s): return html.escape(s, quote=True)
STYLE = open(os.path.join(ROOT, 'tools', 'style.css'), encoding='utf-8').read()
FONTS = build_site.FONTS
FLAG = '<div class="flag" role="img" aria-label="Buddhist flag colours">' + '<span></span>' * 6 + '</div>'
THIN = '<div class="flag thin" aria-hidden="true">' + '<span></span>' * 6 + '</div>'
MAPS = [('master-map.html', 'master map'), ('abhidhamma-map.html', 'map of the notes')]
QCSS = """
.note{margin:0;max-width:72ch;font-family:var(--f-latin);font-size:18px;line-height:1.6;color:var(--muted)}
header.top{display:flex;flex-direction:column;gap:20px}
h1,.sub{overflow-wrap:anywhere}
"""

def head(title, desc, css):
    return ('<!doctype html>\n<html lang="si">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'<title>{esc(title)}</title>\n<meta name="description" content="{attr(desc)}">\n{FONTS}\n'
            f'<style>\n{STYLE}\n{QCSS}\n{css}</style>\n</head>\n')

def bar(book, here):
    cfg = BOOKS[book]
    ls = f'<a href="index.html">{cfg["si"]}</a>' + ''.join(f'<a href="{f}">{t}</a>' for f, t in MAPS if f != here)
    return (f'<nav class="site-bar" aria-label="Site"><div class="in"><a class="home" href="../index.html">⌂ {build_site.HOME_SI}</a>'
            f'<span style="display:flex;flex-wrap:wrap;gap:4px 16px">{ls}</span></div></nav>\n')

def load(book):
    cfg = BOOKS[book]
    out = []
    for n in cfg['built']:
        stem = f"{cfg['page']}-{n}"
        data = json.load(open(os.path.join(ROOT, 'data', book, f'{stem}.json'), encoding='utf-8'))
        out.append({'mn': n, 'href': f'{stem}.html', 'data': data, 'content': build_site.content(book, n),
                    'band': build_site.band_of(book, n), 'si': build_site.names(book, n)[0]})
    return out

def scope(cfg, SU):
    """A sentence saying how much of the book the map covers."""
    if len(SU) >= cfg['pages']:
        return ''
    return (f' The map covers the {build_site.word(len(SU))} page{"s" if len(SU) != 1 else ""} built so far of the '
            f'book’s {cfg["pages"]}.')

def master(book, SU):
    import importlib
    try:
        spec = importlib.import_module(f'maps_{book}')
    except ImportError:
        raise SystemExit(f'tools/maps_{book}.py is missing: write the book’s master-map spec first')
    return spec.master(book, SU, sys.modules[__name__])

SRCNAME = [('Samantapāsādikā', 'Samantapāsādikā (the commentary)')]

def notes_map(book, SU):
    cfg = BOOKS[book]
    SRC = json.load(open(os.path.join(ROOT, 'sources.json'), encoding='utf-8'))
    counts = {'same': 0, 'close': 0, 'reading': 0}
    by_src, blocks = {}, []
    for s in SU:
        band = s['band']
        if not band.strip():
            continue
        title = re.search(r'<h2 id="dg-title">(.*?)</h2>', band, re.S)
        items = []
        for bm in re.finditer(r'<div class="block">(.*?)</div>', band, re.S):
            b = bm.group(1)
            h3 = re.search(r'<h3>(.*?)</h3>', b, re.S).group(1)
            st = re.findall(r'class="strength st-(same|close|reading)"', b)
            for x in st: counts[x] += 1
            for k in [k for m in re.finditer(r'<!--Q:([A-Za-z0-9_,]+)-->', b) for k in m.group(1).split(',')]:
                cite = SRC[k]['cite']
                name = next((lab for n, lab in SRCNAME if cite.startswith(n)), None) or (
                    f'{cfg["pa"]} (the text itself)' if SRC[k].get('file') == cfg['cst'] else cite.split(',')[0])
                by_src.setdefault(name, []).append((s['mn'], k))
            items.append(f'<li><a href="{s["href"]}#abhidhamma">{h3}</a> '
                         + ''.join(f'<span class="strength st-{x}">{"same words" if x == "same" else x}</span>' for x in st) + '</li>')
        blocks.append(f'<div class="ab"><a class="t" href="{s["href"]}#abhidhamma"><span>{s["mn"]}</span>{esc(s["si"])}</a>'
                      + (f'<p class="bt">{title.group(1)}</p>' if title else '') + f'<ul>{"".join(items)}</ul></div>')
    tiles = ''.join(f'<div class="tile t-{k}"><b>{v}</b><span>{"same words" if k == "same" else k}</span></div>' for k, v in counts.items())
    src_rows = ''.join(f'<tr><th scope="row">{esc(n)}</th><td class="n">{len(v)}</td><td>'
                       + ' '.join(f'<a href="{cfg["page"]}-{mn}.html#abhidhamma">{mn}</a>' for mn in sorted({d for d, _ in v}))
                       + '</td></tr>' for n, v in sorted(by_src.items(), key=lambda kv: -len(kv[1])))
    css = """
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}
.tile{background:var(--surface);border:1px solid var(--rule);border-top:5px solid var(--c);border-radius:6px;padding:16px 18px;display:flex;flex-direction:column}
.tile b{font-family:var(--f-latin);font-size:40px;font-weight:400;color:var(--c)} .tile span{font-family:var(--f-latin);font-size:15px;color:var(--muted)}
.t-same{--c:var(--good)} .t-close{--c:#8A5E08} .t-reading{--c:var(--accent)}
.abs{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}
.ab{background:var(--surface);border:1px solid var(--rule);border-radius:6px;padding:16px 18px;display:flex;flex-direction:column;gap:8px}
.ab a.t{font-size:19px;font-weight:600;color:var(--accent);text-decoration:none} .ab a.t span{font-family:var(--f-latin);font-weight:400;color:var(--faint);margin-right:8px}
.ab .bt{margin:0;font-family:var(--f-latin);font-size:16px;color:var(--muted)}
.ab ul{margin:0;padding-left:18px;display:flex;flex-direction:column;gap:6px;font-family:var(--f-latin);font-size:15px}
.ab li a{color:var(--ink)} .ab .strength{margin-left:6px}
table.src{border-collapse:collapse;width:100%;background:var(--surface);border:1px solid var(--rule);font-family:var(--f-latin)}
table.src th,table.src td{padding:8px 12px;border-bottom:1px solid var(--rule);text-align:left}
table.src td.n{font-variant-numeric:tabular-nums} table.src a{color:var(--accent)}
table.src{min-width:0} @media (max-width:640px){table.src th,table.src td{padding:8px 6px;overflow-wrap:anywhere}}
"""
    h = head(f'{cfg["pa"]} · Map of the notes', f'Map of the notes of the {cfg["pa"]} (Vinaya Piṭaka): every link its pages make to the commentary, by strength and source.', css)
    body = f'''<body>
{bar(book, 'abhidhamma-map.html')}<div class="page">
<div class="col">
<header class="top">
  {FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Map of the notes</span></div>
  <h1>සටහන් සිතියම</h1>
  <p class="sub">The {cfg["pa"]} read with its commentary</p>
  <p class="note">Each page ends with a band of notes that reads the text through its commentary, the Samantapāsādikā. Every note there carries the quotations it rests on, copied by script from the Chaṭṭha Saṅgāyana edition, and a label for the strength of the link: same words, close, or reading. This map counts them.{scope(cfg, SU)}</p>
</header>
<div class="tiles">{tiles}</div>
<section aria-labelledby="ab-title"><h2 id="ab-title">Page by page</h2><div class="abs">{"".join(blocks)}</div></section>
<section aria-labelledby="src-title"><h2 id="src-title">Where the quotations come from</h2>
<p class="note">Quotations on the bands of the book, by the work they are copied from, and the pages that cite it.</p>
<table class="src"><thead><tr><th scope="col">Source</th><th scope="col">Quotes</th><th scope="col">Pages</th></tr></thead><tbody>{src_rows}</tbody></table></section>
</div>
{THIN}
<footer>{cfg["si"]} · Map of the notes</footer>
</div>
</body>
</html>
'''
    open(os.path.join(ROOT, 'site', book, 'abhidhamma-map.html'), 'w', encoding='utf-8').write(h + body)
    return counts

if __name__ == '__main__':
    book = sys.argv[1]
    SU = load(book)
    master(book, SU)
    counts = notes_map(book, SU)
    import credit_link, ux_nav
    for f, _ in MAPS:
        p = os.path.join(ROOT, 'site', book, f)
        t = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8').write(ux_nav.apply(credit_link.apply(t, '../'), f))
    print(f'{book}: master map and map of the notes written for {len(SU)} page(s); links {counts}')
