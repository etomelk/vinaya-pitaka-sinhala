"""Build the pages of a book of the Vinaya Piṭaka, its contents page and the home page.

  python3 tools/build_site.py bhi            (or --home for the home page only)      needs CST_ROMN (tools/setup.sh)

For each page in the book's 'built' list (tools/books.py) it reads
  data/<book>/vagga-<n>.json   the generated text (tools/gen_text.py)
  src/<book>/vagga-<n>.json    the hand-written parts, when written: {"title_en", "lede", "summary"}
  src/<book>/band-<n>.html     the notes at the foot of the page, when written
and writes site/<book>/vagga-<n>.html, the book's contents page site/<book>/index.html and the home page.
Until a page's hand-written parts exist its lede is a computed line, which says nothing that is not counted from the
sources. Every page links to the credits (tools/credit_link.py) and gets the reader navigation (tools/ux_nav.py).
The page structure, class names and anchors are the sister sites' (their tools/build_site.py).
"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS, ORDER
from tr_spec import SPEC
import render, credit_link, ux_nav, cst_vin, bd_vin
from translit import translit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = open(os.path.join(ROOT, 'tools', 'style.css'), encoding='utf-8').read()
esc = render.esc
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+Sinhala:wght@400;600;700'
         '&family=Spectral:ital,wght@0,400;0,600;1,400&display=swap">')
FLAG = '<span></span>' * 6
HOME_SI = 'විනය පිටකය'
HOME_PA = translit('Vinayapiṭakaṃ')
WORDS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve',
         'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty']

def word(n):
    return WORDS[n] if n <= 20 else str(n)

def page(title, body, extra_css='', root='../'):
    out = ('<!doctype html>\n<html lang="si">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           f'<title>{esc(title)}</title>\n{FONTS}\n<style>\n{CSS}\n{extra_css}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n')
    return credit_link.apply(out, root)

SCRIPT = """<script>
(function(){
  var btn=document.getElementById("pali-toggle");
  if(btn)btn.addEventListener("click",function(){
    var on=btn.getAttribute("data-on")!=="true";
    btn.setAttribute("data-on",String(on));btn.textContent=on?"Hide Pāli":"Show Pāli";
    document.body.classList.toggle("no-pali",!on);
  });
  /* a link to a paragraph that sits inside a row (#p11 in the row of §10–11): mark the row */
  function hit(){document.querySelectorAll(".row.hit").forEach(function(r){r.classList.remove("hit");});
    var id=location.hash.slice(1);if(!id)return;var el=document.getElementById(id);
    if(el&&el.classList.contains("anc")){var r=el.closest(".row");if(r)r.classList.add("hit");}}
  window.addEventListener("hashchange",hit);hit();
})();
</script>"""

SRC_ONE = ('Sinhala: the Buddha Jayanthi translation, as published on tipitaka.lk, with its own paragraph numbers and '
           'footnotes (it is the only Sinhala translation of the Vinaya Piṭaka among this site’s sources). Each row '
           'holds one numbered paragraph of CST and the Buddha Jayanthi paragraphs that cover the same text, found by '
           'comparing the two editions’ Pāli and read by hand where they divide it differently. All texts are shown as '
           'given. <span class="credsrc">Licences and credits: <a href="../credits.html">Sources &amp; credits</a>.</span>')
ONE_CSS = '.pane.bjt{display:block}.joinnote.bjt{display:block}\nh1,.sub{overflow-wrap:anywhere}\n'

def load(book, n):
    return json.load(open(os.path.join(ROOT, 'data', book, f'{BOOKS[book]["page"]}-{n}.json'), encoding='utf-8'))

def content(book, n):
    p = os.path.join(ROOT, 'src', book, f'{BOOKS[book]["page"]}-{n}.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

def band_of(book, n):
    p = os.path.join(ROOT, 'src', book, f'band-{n}.html')
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''

def plain_name(name):
    return re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)', '', name).strip()

_CH = {}
def names(book, n):
    """(the page's name in Sinhala script, the same in Roman, its kaṇḍa's name for a vagga page or None), from CST."""
    cfg = BOOKS[book]
    if book not in _CH:
        _CH[book] = cst_vin.chapters(book)
    p = cfg['plan'][n - 1]
    head, L = _CH[book][p[1] - 1]
    kn = cst_vin.clean_name(head)
    if p[0] == 'chapter':
        return translit(kn), kn, None
    if p[0] in ('heads', 'titles'):
        # a long khandhaka's part (the Samuccayakkhandhaka's three, 2026-12-09), or the Parivāra's Soḷasamahāvāra's
        # (cut at its own titles, 2026-12-14): its name with the part's number
        i = [q for q in cfg['plan'] if q[0] == p[0] and q[1] == p[1]].index(p) + 1
        return translit(kn) + f' ({i})', f'{kn} ({i})', None
    if p[0] in ('title', 'rule'):
        # a vagga page, or a rule page (the Pārājikapāḷi's pārājikas and saṅghādisesas, 2026-12-08); in the
        # Pārājikapāḷi's Nissaggiyakaṇḍa the rules are titles too, so a vagga page counts only the vagga titles
        t = [x[3] for x in L if x[1] == 'title' and (p[0] == 'rule' or cst_vin.VAGGA_T.match(x[3]))][p[2] - 1]
        vn = cst_vin.clean_name(t)
        return translit(vn), vn, kn
    sys.exit(f'{book} {n}: no name for a page of kind {p[0]}')

def guides_html(data, guides):
    """The study guide(s) of a page, each before the first row of its unit: {row id: html}."""
    anc = bd_vin.anchors(data)
    out = {}
    for u in bd_vin.units(data):
        if u['id'] not in guides:
            continue
        bd = guides[u['id']]
        if u['name']:
            rng = render.label_range(u['labels'])
            head = (f'<p class="bd0"><span class="bd0-h">{esc(u["name"])} · §{rng}</span> <span class="ourdiv" '
                    f'title="Our division of the text, each part with its study guide.">'
                    f'our division</span>{bd_vin.chip(u["id"])}</p>')
        else:
            head = f'<p class="bd0">{bd_vin.chip(u["id"])}</p>'
        out[render.row_id({'labels': u['labels']})] = head + bd_vin.panel(bd, anc, draft=not bd.get('reviewed'))
    return out

def rules(data):
    """[(row id, CST heading)] of the units that open a rule (on a khandhaka page, every heading of CST's: a numbered
    heading given straight before another is listed too)."""
    # a khandhaka's section whose text is unnumbered (the Mahāvagga, 2026-12-13) is a 'subhead' line of the unit
    # before: listed with that unit's row
    return [(render.row_id(r), t) for r in data['rows'] for u in r['cst']
            for t in (((u.get('over', []) if data.get('khandhaka') else []) + [u['title']] if u.get('title') else [])
                      + ([t for st in u['stanzas'] for rd, t in st if rd == 'subhead'] if data.get('khandhaka') else []))]

def computed_lede(cfg, data):
    """Counted from the sources and nothing else. CST's headings are not called rules: a heading may stand over
    several rules ("8-9-10. Aṭṭhama-navama-dasamasikkhāpadaṃ") or be a vagga's name (the Sekhiyakaṇḍa)."""
    labs = data['labels']
    rs = [t for _, t in rules(data)]
    nw = sum(cst_vin.words(t) for r in data['rows'] for u in r['cst'] for st in u['stanzas'] for _, t in st)
    s = f'The {plain_name(data["name"])} of the {cfg["pa"]}'
    if data.get('cst_group'):
        s += f'’s {cst_vin.clean_name(data["cst_group"])}'
    if data.get('part'):
        # a long khandhaka's part, cut at CST's own numbered headings (the Samuccayakkhandhaka, 2026-12-09)
        if 'titles' in data:
            # the Parivāra's Soḷasamahāvāra (2026-12-14), cut at CST's own titles
            s += f', part {word(data["part"][0])} of {word(data["part"][1])}, cut at CST’s own titles'
        else:
            a, b = data['heads']
            s += (f', part {word(data["part"][0])} of {word(data["part"][1])}: CST’s numbered heading'
                  + (f' {a}' if a == b else f's {a}–{b}'))
    if rs:
        s += (f': {word(len(rs))} heading{"s" if len(rs) != 1 else ""} of CST’s '
              f'({cst_vin.clean_name(rs[0])}' + (f' … {cst_vin.clean_name(rs[-1])}' if len(rs) > 1 else '') + ')')
    s += (f'. CST §{render.label_range(labs)}: ' + (f'{len(labs)} numbered paragraphs' if len(labs) != 1 else 'one numbered paragraph')
          + f', about {round(nw, -1):,} words of Pāli. Each row is one numbered paragraph of CST')
    # the Cūḷavagga's file has no bold (2026-12-09): the sentence on CST's bold only where the page has some
    bold = any('⟦' in t for r in data['rows'] for u in r['cst'] for st in u['stanzas'] for _, t in st)
    return s + ('; the bold in the Pāli is CST’s own.' if bold else '.')

def bar(book, prev, nxt):
    cfg = BOOKS[book]
    maps = ''.join(f'<a href="{f}">{t}</a>' for f, t in cfg.get('maps', []))
    return (f'<nav class="site-bar" aria-label="Site"><div class="in">'
            f'<span style="display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center">'
            f'<a class="home" href="../index.html">⌂ {HOME_SI}</a><a href="index.html">{cfg["si"]}</a>{maps}</span>'
            f'<div class="pn">{prev}{nxt}</div></div></nav>')

def ready(done, total):
    return f'{total} pages' if done >= total else f'{done} of {total} pages ready'

def text_page(book, n):
    cfg = BOOKS[book]
    data = load(book, n)
    c = content(book, n)
    built, stem = cfg['built'], cfg['page']
    i = built.index(n)
    def link(d, left):
        t = f'{d}. ' + names(book, d)[0]
        return f'<a href="{stem}-{d}.html">← {esc(t)}</a>' if left else f'<a href="{stem}-{d}.html">{esc(t)} →</a>'
    prev = link(built[i - 1], True) if i > 0 else '<span class="off">← —</span>'
    nxt = link(built[i + 1], False) if i + 1 < len(built) else '<span class="off">— →</span>'
    rng = render.label_range(data['labels'])
    title, pa, group = names(book, n)
    lede = c.get('lede') or computed_lede(cfg, data)
    guides = bd_vin.load(book, n, DRAFTS)
    text = render.text_html(data, SPEC.get((book, n), {}), guides_html(data, guides))
    band = band_of(book, n)
    rl = rules(data)
    # the list shows CST's headings without their variant notes (the Samuccayakkhandhaka's "10. Dutiyanavakaṃ" carries
    # a note of some 2,000 letters, 2026-12-09); the headings stand whole, notes and all, in the text
    what = 'Sections' if cfg['plan'][n - 1][0] == 'rule' or data.get('khandhaka') else 'Rules'   # a rule page, a khandhaka
    rules_nav = (f'<nav aria-label="{what} on this page"><ol class="rules">' + ''.join(
        f'<li><a href="#{rid}"><i>§{rid[1:]}</i><span lang="pi">{render.pali_html(plain_name(t))}</span></a></li>' for rid, t in rl)
        + '</ol></nav>') if len(rl) > 1 else ''
    body = f'''{bar(book, prev, nxt)}
<div class="page">
<div class="col">

<header class="top">
  <div class="flag" role="img" aria-label="Buddhist flag colours">{FLAG}</div>
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span>{f'<span>{esc(group)}</span><span class="dot">·</span>' if group else ''}<span>Page {n} of {cfg["pages"]}</span><span class="dot">·</span><span>CST §{rng}</span></div>
  <div class="titlerow">
    <div style="display:flex;flex-direction:column;gap:8px">
      <h1>{esc(title)}</h1>
      <p class="sub"><span lang="pi">{render.pali_html(plain_name(data["cst_head"]))}</span> · {cfg["si"]}</p>
      {f'<p class="sub en-title">{esc(c["title_en"])}</p>' if c.get("title_en") else ''}
    </div>
    <p class="lede">{esc(lede)}</p>
  </div>
  <nav class="tools" aria-label="Page">
    <button type="button" id="pali-toggle" data-on="true">Hide Pāli</button>{bd_vin.TOGGLE if guides else ''}
  </nav>
  {rules_nav}
</header>

<div class="textlist" id="text">
<!-- BEGIN TEXT -->
{text}
<!-- END TEXT -->
</div>

<p class="srcnote">Pāli: Chaṭṭha Saṅgāyana (VRI), {cfg["cst_book"]}, {esc(data["cst_head"])}, §{rng}, in Sinhala script; notes in brackets are its variant readings, and the bold is the edition’s. {SRC_ONE}</p>

</div>
{'<section class="band" id="abhidhamma" aria-labelledby="dg-title">' + chr(10) + band.strip() + chr(10) + '</section>' if band.strip() else ''}

<nav class="pager" aria-label="Pages">{prev.replace("off", "")}<a href="index.html">All pages</a>{nxt.replace("off", "")}</nav>
<div class="flag thin" aria-hidden="true">{FLAG}</div>
<footer>{esc(translit(plain_name(cst_vin.plain(data["end"]["pali"][-1])))) if data["end"]["pali"] else esc(title)}</footer>
</div>
{SCRIPT}'''
    out = page(f'{title} · {cfg["si"]} {n}', body + ('\n' + bd_vin.JS if guides else ''), ONE_CSS + (bd_vin.CSS if guides else ''))
    os.makedirs(os.path.join(ROOT, 'site', book), exist_ok=True)
    fn = f'{stem}-{n}.html'
    open(os.path.join(ROOT, 'site', book, fn), 'w', encoding='utf-8').write(ux_nav.apply(out, fn))
    print('wrote', f'site/{book}/{fn}')

INDEX_CSS = """.cards2{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.card{background:var(--surface);border:1px solid var(--rule);border-radius:6px;padding:18px 20px;display:flex;flex-direction:column;gap:4px;text-decoration:none;color:var(--ink)}
a.card:hover{border-color:var(--accent)}
.card b{font-size:21px;color:var(--accent)} .card .pa{font-size:15px;color:var(--faint)}
.card .r{font-family:var(--f-latin);font-size:13px;color:var(--faint)} .card .en{font-family:var(--f-latin);font-size:16px;color:var(--muted)}
.card p{margin:6px 0 0;font-family:var(--f-latin);font-size:15px;line-height:1.55;color:var(--muted)}
.card.off{opacity:.65} .card .soon{font-family:var(--f-latin);font-size:13px;color:var(--faint)}
section.grp{display:flex;flex-direction:column;gap:14px} section.grp h2.sec{margin-top:0}
h1,.sub{overflow-wrap:anywhere}
"""

def book_index(book):
    cfg = BOOKS[book]
    groups = []     # (kaṇḍa name or None, [cards]): a heading over the pages that are vaggas of one kaṇḍa
    for n in range(1, len(cfg['plan']) + 1):
        t, pa, group = names(book, n); c = content(book, n)
        name = f'<b>{esc(t)}</b><span class="pa">{esc(pa)}</span>'
        en = f'<span class="en">{esc(c["title_en"])}</span>' if c.get('title_en') else ''
        summ = f'<p>{esc(c["summary"])}</p>' if c.get('summary') else ''
        if n in cfg['built']:
            rng = render.label_range(load(book, n)['labels'])
            card = f'<a class="card" href="{cfg["page"]}-{n}.html"><span class="r">{n} · §{rng}</span>{name}{en}{summ}</a>'
        else:
            card = f'<div class="card off"><span class="r">{n}</span>{name}<span class="soon">coming</span></div>'
        if not groups or groups[-1][0] != group:
            groups.append((group, []))
        groups[-1][1].append(card)
    grid = '\n'.join(
        (f'<section class="grp"><h2 class="sec"><span lang="pi">{esc(translit(g))}</span> <span class="r">{len(cs)} pages</span></h2>\n'
         if g else '<section class="grp">\n') + '<div class="cards2">\n' + '\n'.join(cs) + '\n</div></section>'
        for g, cs in groups)
    maps = ''.join(f'<a href="{f}">{t}</a>' for f, t in cfg.get('maps', []))
    body = f'''<nav class="site-bar" aria-label="Site"><div class="in"><span style="display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center"><a class="home" href="../index.html">⌂ {HOME_SI}</a>{maps}</span></div></nav>
<div class="page"><div class="col">
<header class="top">
  <div class="flag" role="img" aria-label="Buddhist flag colours">{FLAG}</div>
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span></div>
  <div class="titlerow"><div style="display:flex;flex-direction:column;gap:8px"><h1>{cfg["si"]}</h1>
  <p class="sub">{HOME_SI} · {ready(len(cfg["built"]), cfg["pages"])}</p></div></div>
</header>
{grid}
<p class="srcnote">Each page gives the Pāli of the Chaṭṭha Saṅgāyana edition with the Buddha Jayanthi Sinhala translation (tipitaka.lk), lined up paragraph by paragraph. Names and paragraph numbers are CST’s.</p>
</div>
<div class="flag thin" aria-hidden="true">{FLAG}</div>
<footer style="display:flex;flex-direction:column;gap:6px"><span>සබ්බදානං ධම්මදානං ජිනාති</span><span style="font-style:italic">The gift of the Dhamma excels all gifts.</span></footer>
</div>'''
    os.makedirs(os.path.join(ROOT, 'site', book), exist_ok=True)
    open(os.path.join(ROOT, 'site', book, 'index.html'), 'w', encoding='utf-8').write(
        ux_nav.apply(page(f'{cfg["si"]} · Vinaya Piṭaka', body, INDEX_CSS), 'index.html'))
    print('wrote', f'site/{book}/index.html')

HOME_CSS = """.books{display:flex;flex-direction:column;gap:28px}
.bk{background:var(--surface);border:1px solid var(--rule);border-top:4px solid var(--gold);border-radius:6px;padding:24px 26px;display:flex;flex-direction:column;gap:12px}
.bk h2 a{color:var(--accent);text-decoration:none} .bk h2 a:hover{text-decoration:underline}
.bk .st{font-family:var(--f-latin);font-size:15px;color:var(--faint)}
.bk ol{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px}
.bk li a,.bk li span{display:inline-flex;gap:6px;align-items:baseline;min-height:40px;padding:6px 14px;border:1px solid var(--rule);border-radius:999px;font-size:16px;text-decoration:none;color:var(--ink)}
.bk li a:hover{border-color:var(--accent);color:var(--accent)} .bk li span{color:var(--faint)}
.bk li i{font-style:normal;font-family:var(--f-latin);font-size:13px;color:var(--faint)}
.continue{display:flex;flex-wrap:wrap;align-items:center;gap:2px 14px;padding:10px 20px;min-height:44px;border-radius:6px;background:var(--accent);color:#FFFFFF;text-decoration:none;font-family:var(--f-latin);font-size:16px}
.continue[hidden]{display:none}
.continue b{font-family:var(--f-si);font-size:18px;font-weight:600}
.continue:hover{background:#7C2A0E}
.hsearch{display:flex;gap:10px;flex-wrap:wrap}
.hsearch input{flex:1 1 260px;min-width:0;font:inherit;font-size:18px;padding:11px 14px;border:1px solid var(--rule);border-radius:6px;background:var(--surface);color:var(--ink)}
.hsearch input:focus{outline:2px solid var(--accent);outline-offset:1px}
.hsearch button{font:inherit;font-family:var(--f-latin);font-size:17px;padding:10px 18px;border-radius:6px;border:1px solid var(--accent);background:var(--accent);color:#fff;cursor:pointer;min-height:44px}
"""

def home():
    blocks = []
    for book in ORDER:
        cfg = BOOKS[book]
        items = []
        for n in range(1, len(cfg['plan']) + 1):
            t = esc(names(book, n)[0])
            items.append(f'<li><a href="{book}/{cfg["page"]}-{n}.html"><i>{n}</i>{t}</a></li>' if n in cfg['built']
                         else f'<li><span><i>{n}</i>{t}</span></li>')
        head = f'<a href="{book}/index.html">{cfg["si"]}</a>' if cfg['built'] else cfg['si']
        st = ready(len(cfg['built']), cfg['pages']) if cfg['built'] else 'to come'
        blocks.append(f'<section class="bk"><h2>{head}</h2><p class="st">{cfg["pa"]} · {st}</p>'
                      + (f'<ol>{"".join(items)}</ol>' if items else '') + '</section>')
    body = f'''<nav class="site-bar" aria-label="Site"><div class="in"><span style="display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center"><span class="home">⌂ {HOME_SI}</span><a href="credits.html">Sources &amp; credits</a></span></div></nav>
<div class="page"><div class="col">
<a class="continue" id="continue" hidden></a>
<header class="top">
  <div class="flag" role="img" aria-label="Buddhist flag colours">{FLAG}</div>
  <div class="eyebrow"><span>Tipiṭaka</span><span class="dot">·</span><span>Vinaya Piṭaka</span></div>
  <div class="titlerow"><div style="display:flex;flex-direction:column;gap:8px"><h1>{HOME_SI}</h1>
  <p class="sub"><span lang="pi">{HOME_PA}</span> · the Basket of Discipline</p></div>
  <p class="lede">The books of the Vinaya Piṭaka: the Pāli of the Chaṭṭha Saṅgāyana edition with the Buddha Jayanthi Sinhala translation, lined up paragraph by paragraph.</p></div>
</header>
<form class="hsearch" role="search" action="search.html"><input name="q" type="search" autocomplete="off" spellcheck="false" aria-label="Search the Vinaya Piṭaka · සෙවීම" placeholder="සෙවීම · Search: පාරාජික · pārājika · Mahāvagga 5"><button type="submit">Search</button></form>
<div class="books">
{chr(10).join(blocks)}
</div>
</div>
<div class="flag thin" aria-hidden="true">{FLAG}</div>
<footer style="display:flex;flex-direction:column;gap:6px"><span>සබ්බදානං ධම්මදානං ජිනාති</span><span style="font-style:italic">The gift of the Dhamma excels all gifts.</span></footer>
</div>
<script>
(function(){{var r=null;try{{r=JSON.parse(localStorage.getItem("vp-last-read")||"null");}}catch(e){{}}
  if(!r||!/^[a-z]+\\/(?:text|vagga|sutta)-\\d+\\.html(#p\\d+)?$/.test(r.href||""))return;
  var c=document.getElementById("continue");c.href=r.href;c.textContent="";
  var s=document.createElement("span");s.textContent="Continue reading →";c.appendChild(s);
  var b=document.createElement("b");b.textContent=[r.book,r.vagga].filter(Boolean).join(" · ")+(r.sutta?" · §"+r.sutta:"");c.appendChild(b);
  c.hidden=false;}})();
</script>'''
    open(os.path.join(ROOT, 'site', 'index.html'), 'w', encoding='utf-8').write(
        ux_nav.apply(page(f'{HOME_SI} · Vinaya Piṭaka', body, HOME_CSS, root=''), ''))
    print('wrote site/index.html')

DRAFTS = '--drafts' in sys.argv

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--home' not in sys.argv:
        for book in args:
            for n in BOOKS[book]['built']:
                text_page(book, n)
            book_index(book)
    home()
    import gen_search                       # the search index is read back from the pages just written (2026-12-14)
    gen_search.main()
