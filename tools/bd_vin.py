"""Study guides ("bd") for the Vinaya pages (the Khuddaka site's tools/bd_vin.py, unchanged but for CST's bold marks,
which are dropped from the text the guides quote): one guide per page, or one per part where a long page is divided into
our own parts (data/divisions/<book>.json). Ported from the Majjhima site's tools/bd_mn.py: the format, the panel, its
CSS and script, and the checks are the same; a unit here is a page or a part of a page instead of a CST section.

  data/breakdowns/<book>/<n>/<unit id>.json         one guide (format below); only reviewed: true are built
  python3 tools/bd_vin.py units <book> <n>            the page's units: id, § range, words, name
  python3 tools/bd_vin.py show <book> <n> <id>        the unit's CST Pāli (Roman) and de Zoysa's Sinhala, for drafting
  python3 tools/bd_vin.py dpd <book> [<n> …]          write bd_work/<book>/<n>/<id>.dpd.json (DPD entries per unit)
  python3 tools/bd_vin.py check [<book>] [--drafts]   check every guide file (also run by tools/check_site.py)
  python3 tools/bd_vin.py checkfile <path>            check one file (a fresh draft)

Units: a page without a division is one unit, id "g" (its paras: CST's first and last label; [] for a text CST does not
number). A divided page (data/divisions/<book>.json: {"<n>": {"parts": [{"first": "<CST label>", "name": "…"}],
"basis": "…"}}) has units g1, g2, … each from its first label to the next part's; a part begins at the first label of a
page row. The page shows a divided unit's name, § range and "our division" above its guide.

Format (fields marked ? may be left out):
  {"id": "<n>-<unit id>", "book": "<book>", "page": <n>, "section": "<unit id>", "paras": ["<first §>", "<last §>"],
   "title": "<CST's heading of the page, Roman>", "titleEnglish": "…", "reviewed": false,
   "mainIdea": "…", "items"?: [{"text": "…", "pali"?: "…", "paras"?: "<§ or §–§>"}],
   "compare"?: {"columns": ["…", "…"], "rows": [{"label": "…", "cells": [{"text"?: "…", "pali"?: "…", "highlight"?: true}]}]},
   "flow": [{"step": "…", "text": "…", "pali"?: "…"}], "glossary": [{"pali": "<DPD headword>", "meaning": "…"}],
   "inShort": "…", "readings"?: ["…"]}
Checks: every "pali" value is found word for word in the unit's own CST Pāli (case, punctuation and quote marks
ignored; a value may stop before a quoted 'ti'); every glossary word is a DPD headword with a form in the unit's text
(DPD's compound members count); every § number written in a text field is one of the page's CST labels; items' paras
in order and inside the unit (an item on the unnumbered prose before a Suttanipāta sutta's first verse has
paras "prose", shown "Prose", linked to #text; a unit opening with that prose has paras ["", "<last §>"]); flow 2–8 steps; glossary 5–15 words (fewer for a very short unit: SHORT_GLOSSARY).
"""
import sys, os, re, json, unicodedata, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translit import translit
from books import BOOKS, ORDER

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABEL = 'Study guide · English'
NOTE = 'A study aid in English, not part of the text.'
REQ = {'id': str, 'book': str, 'page': int, 'section': str, 'paras': list, 'title': str, 'titleEnglish': str,
       'reviewed': bool, 'mainIdea': str, 'flow': list, 'glossary': list, 'inShort': str}
OPT = {'items': list, 'compare': dict, 'readings': list}
SHORT_GLOSSARY = {}      # (book, page, unit id): lower minimum, for a unit with very few words (each read by the lead)

def data_of(book, n):
    return json.load(open(os.path.join(ROOT, 'data', book, f"{BOOKS[book]['page']}-{n}.json"), encoding='utf-8'))

def divisions(book):
    f = os.path.join(ROOT, 'data', 'divisions', f'{book}.json')
    raw = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    return {int(k): v for k, v in raw.items() if not k.startswith('_')}

def units(data):
    """[{'id', 'name', 'labels', 'text', 'apz'}] for the page: one unit 'g', or the parts of its division."""
    labels = data['labels']
    # CST's bold marks (tools/cst_vin.py) are dropped: the guides quote the plain text
    cst = {u['label']: ' '.join(t for st in u['stanzas'] for _, t in st).replace('⟦', '').replace('⟧', '')
           for r in data['rows'] for u in r['cst']}
    apz = {}
    for r in data['rows']:
        for p in r.get('apz', []):      # the Milindapañha has no de Zoysa rows (2026-11-30)
            apz.setdefault(r['labels'][0], []).extend(p['items'])
    div = divisions(data['book']).get(data['n'])
    if not div:
        return [{'id': 'g', 'name': '', 'labels': labels, 'text': '\n'.join(cst[l] for l in labels)}]
    starts = {r['labels'][0] for r in data['rows']}
    firsts = [p['first'] for p in div['parts']]
    assert firsts[0] == labels[0], f"{data['book']} {data['n']}: the first part must begin at §{labels[0]}"
    idx = []
    for f in firsts:
        assert f in starts, f"{data['book']} {data['n']}: §{f} does not begin a row of the page"
        idx.append(labels.index(f))
    assert idx == sorted(set(idx)), f"{data['book']} {data['n']}: parts out of order"
    out = []
    for k, p in enumerate(div['parts']):
        labs = labels[idx[k]:idx[k + 1] if k + 1 < len(idx) else None]
        out.append({'id': f'g{k + 1}', 'name': p['name'], 'labels': labs, 'text': '\n'.join(cst[l] for l in labs)})
    return out

def load(book, n, drafts=False):
    d = os.path.join(ROOT, 'data', 'breakdowns', book, str(n))
    out = {}
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith('.json'):
                bd = json.load(open(os.path.join(d, f), encoding='utf-8'))
                if bd.get('reviewed') is True or drafts:
                    out[f[:-5]] = bd
    return out

# ---------- rendering ----------
def e(s):
    return H.escape(str(s), quote=False)

def clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'[‘’“”]+', '', s)).strip()

def pali(s):
    return f' <span class="bd-pali" lang="pi">{e(translit(clean(s)))}</span>' if s else ''

def para_link(lab, anchors):
    """'12' or '12–14': the first number linked to the row that holds it (anchors: label -> row id); 'prose': the
    unnumbered prose CST gives before a sutta's first verse (label '', row #text; Suttanipāta)."""
    if str(lab) == 'prose':
        return f'<a href="#{anchors.get("", "text")}">Prose</a>'
    # '274b': CST's second 274 (Suttanipāta, CST-010); '4.12': a verse inside §4 (the Nettippakaraṇa's Niddesa)
    m = re.match(r'(\d+(?:\.\d+)?[a-z]?)(.*)$', str(lab))
    first, rest = (m.group(1), m.group(2)) if m else (re.findall(r'\d+', str(lab))[0], '')
    a = anchors.get(first, 'p' + first)
    return f'<a href="#{a}">§{first}</a>{e(rest)}'

def chip(hid):
    return (f'<button type="button" class="bd-chip" aria-expanded="true" aria-controls="bd-{hid}">'
            f'Study guide<span class="bd-en"> · English</span> <span class="bd-arr" aria-hidden="true"></span></button>')

def panel(bd, anchors, draft=False):
    hid = bd['section']
    p = [f'<section class="bd" id="bd-{hid}" aria-label="Study guide in English">']
    p.append('<div class="bd-head"><span class="bd-kicker">' + LABEL + '</span>'
             + (f'<strong class="bd-title">{e(bd["titleEnglish"])}</strong>' if bd.get('titleEnglish') else '')
             + ('<span class="bd-draft">Draft — not yet reviewed</span>' if draft else '') + '</div>')
    p.append(f'<h4>The main idea</h4><p class="bd-p">{e(bd["mainIdea"])}</p>')
    if bd.get('items'):
        numbered = any(it.get('paras') for it in bd['items'])
        p.append(('<h4>Paragraph by paragraph</h4>' if numbered else '<h4>The list</h4>') + '<ul class="bd-items">')
        for i, it in enumerate(bd['items'], 1):
            num = para_link(it['paras'], anchors) if it.get('paras') else str(i)
            p.append(f'<li><span class="bd-n">{num}</span><span class="bd-body"><span class="bd-t">{e(it["text"])}</span>{pali(it.get("pali"))}</span></li>')
        p.append('</ul>')
    c = bd.get('compare')
    if c:
        p.append(f'<h4>Side by side</h4><div class="bd-cmp" style="--n:{len(c["columns"])}">')
        for ci, col in enumerate(c['columns']):
            p.append(f'<div class="bd-col" style="--r:{len(c["rows"]) + 1}"><h5>{e(col)}</h5>')
            for row in c['rows']:
                cell = row['cells'][ci]
                hl = ' bd-hl' if cell.get('highlight') else ''
                t = f'<span class="bd-t">{e(cell["text"])}</span>' if cell.get('text') else ''
                p.append(f'<div class="bd-cell{hl}"><span class="bd-lab">{e(row["label"])}</span>{t}{pali(cell.get("pali"))}</div>')
            p.append('</div>')
        p.append('</div>')
    p.append('<h4>How the text runs</h4><ol class="bd-flow">')
    for st in bd['flow']:
        p.append(f'<li><b>{e(st["step"])}</b><span class="bd-t">{e(st["text"])}</span>{pali(st.get("pali"))}</li>')
    p.append('</ol>')
    p.append('<h4>Key words</h4><dl class="bd-gloss">')
    for g in bd['glossary']:
        p.append(f'<div><dt><span class="bd-pali" lang="pi">{e(translit(g["pali"]))}</span></dt><dd>{e(g["meaning"])}</dd></div>')
    p.append('</dl>')
    p.append(f'<h4>In short</h4><div class="bd-short"><p>{e(bd["inShort"])}</p></div>')
    if bd.get('readings'):
        p.append('<h4>Reading</h4><ul class="bd-readings">')
        for r in bd['readings']:
            p.append(f'<li><span class="xb-type xb-reading" title="our interpretation">reading</span><span class="bd-t">{e(r)}</span></li>')
        p.append('</ul>')
    p.append(f'<p class="bd-foot"><span>{NOTE}</span>'
             f'<button type="button" class="bd-close" aria-controls="bd-{hid}">Close <span aria-hidden="true">▴</span></button></p>')
    p.append('</section>')
    return '\n'.join(p)

TOGGLE = '<button type="button" id="bd-toggle" data-on="true">Hide English guides</button>'
CSS = """
h2.sec .bd-chip{font-size:11px;padding:4px 10px;min-height:26px;font-weight:400}
.bd-chip{margin-left:auto;align-self:center;font-family:var(--f-latin);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);background:var(--surface);border:1px solid var(--accent);border-radius:999px;padding:5px 12px;min-height:30px;cursor:pointer;display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.bd-chip:hover{background:var(--accent-soft)}
.bd-chip span{font:inherit;color:inherit;letter-spacing:inherit}
.bd-chip .bd-arr::before{content:"▾"}
.bd-chip[aria-expanded="true"] .bd-arr::before{content:"▴"}
.bd{width:100%;box-sizing:border-box;margin:16px 0 4px;padding:22px 26px 14px;background:var(--surface);border:1px solid var(--rule);border-left:4px solid var(--accent);border-radius:0 4px 4px 0;font-family:var(--f-latin);color:var(--ink);font-size:16px;line-height:1.6}
.bd[hidden]{display:none}
.bd-head{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 16px;margin-bottom:6px}
.bd-kicker{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.bd-title{font-size:20px;font-weight:600}
.bd-draft{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#8A5E08;background:var(--gold-soft);border:1px solid var(--gold);border-radius:999px;padding:0 9px}
.bd h4{margin:18px 0 6px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--faint);font-weight:500}
.bd h5{margin:0 0 6px;font-size:15px;font-weight:600;color:var(--accent)}
.bd .bd-p,.bd-short p{margin:0}
.bd-pali{font-family:var(--f-si);color:var(--muted);overflow-wrap:anywhere;display:inline-block;max-width:100%}
.bd-items,.bd-readings{list-style:none;margin:0;padding:0}
.bd-items li{display:grid;grid-template-columns:5.2em minmax(0,1fr);gap:0 10px;align-items:baseline;padding:4px 0;border-bottom:1px dotted var(--rule)}
.bd-items li:last-child{border-bottom:0}
.bd-n{font-variant-numeric:tabular-nums;white-space:nowrap}
.bd-n a{color:var(--accent);text-decoration:none;font-weight:600}
.bd-n a:hover{text-decoration:underline}
.bd-body{min-width:0}
.bd-items .bd-t{margin-right:4px}
.bd-flow{margin:0;padding-left:1.4em}
.bd-flow li{padding:3px 0}
.bd-flow li b{font-weight:600;margin-right:8px}
.bd-flow .bd-t{margin-right:6px}
.bd-gloss{margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 32px}
/* a meaning always starts in the meanings column: beside its key word when the word fits the word column, otherwise
   on the next line (hanging indent). The script marks a row "wrap" when its word is wider than the column, measured on
   the reader's screen (owner, 2026-10-25); a word breaks only if wider than the panel */
.bd-gloss div{display:flex;flex-wrap:wrap;gap:2px 10px;align-items:baseline;padding:3px 0 3px calc(7em + 10px);border-bottom:1px dotted var(--rule)}
.bd-gloss dt{flex:0 0 auto;min-width:7em;max-width:calc(100% + 7em + 10px);margin-left:calc(-7em - 10px);overflow-wrap:anywhere;font-weight:600}
.bd-gloss dd{flex:1 1 9em;margin:0;color:var(--muted)}
.bd-gloss div.wrap dd{flex-basis:100%}
.bd-short{background:var(--bg);border:1px solid var(--rule);border-radius:4px;padding:12px 16px}
.bd-readings li{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;padding:3px 0}
.bd .xb-type{font-family:var(--f-latin);font-size:12px;letter-spacing:.1em;text-transform:uppercase;border:1px solid currentColor;border-radius:999px;padding:0 8px}
.bd .xb-reading{color:var(--accent)}
.bd-cmp{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:0 20px}
.bd-col{display:grid;grid-template-rows:subgrid;grid-row:span var(--r)}
.bd-cell{padding:6px 0;border-top:1px dotted var(--rule)}
.bd-cell .bd-lab{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--faint)}
.bd-cell.bd-hl{color:var(--good)}
.bd-cell.bd-hl .bd-t{font-weight:600}
.bd-foot{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 16px;margin:18px 0 0;padding-top:10px;border-top:1px solid var(--rule);font-size:13px;font-style:italic;color:var(--faint)}
.bd-close{font-family:var(--f-latin);font-style:normal;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);background:none;border:1px solid var(--rule);border-radius:999px;padding:4px 12px;min-height:30px;cursor:pointer}
.bd-close:hover{border-color:var(--accent)}
.row .bdwrap{grid-column:1 / -1}
body.bd-off .bd-chip,body.bd-off .bd{display:none}
@media (max-width:480px){.bd-en{display:none}.bd{padding:16px 14px 10px}.bd-items li{grid-template-columns:4.4em minmax(0,1fr)}.bd-gloss{grid-template-columns:1fr}.bd-cmp{display:block}.bd-col{display:block;margin-top:14px;padding:10px 14px;background:var(--bg);border:1px solid var(--rule);border-radius:4px}}
"""
JS = """<script>
(function(){
  var K="kn-bd-shown",chips=document.querySelectorAll(".bd-chip"),tog=document.getElementById("bd-toggle");
  function panel(b){return document.getElementById(b.getAttribute("aria-controls"));}
  function open(b,on){var s=panel(b);if(!s)return;b.setAttribute("aria-expanded",String(on));s.hidden=!on;}
  chips.forEach(function(b){open(b,false);b.addEventListener("click",function(){open(b,b.getAttribute("aria-expanded")!=="true");});});
  document.querySelectorAll(".bd-close").forEach(function(c){c.addEventListener("click",function(){
    var id=c.getAttribute("aria-controls");chips.forEach(function(b){if(b.getAttribute("aria-controls")===id){open(b,false);b.focus();}});});});
  if(tog){
    function set(on){document.body.classList.toggle("bd-off",!on);tog.setAttribute("data-on",String(on));
      tog.textContent=on?"Hide English guides":"Show English guides";if(!on)chips.forEach(function(b){open(b,false);});}
    var v=true;try{v=localStorage.getItem(K)!=="0";}catch(e){}
    set(v);
    tog.addEventListener("click",function(){var on=tog.getAttribute("data-on")!=="true";set(on);try{localStorage.setItem(K,on?"1":"0");}catch(e){}});
  }
  /* key words wider than the word column put their meaning on the next line, in the meanings column; measured when a
     panel opens, when the fonts arrive and when the window changes size */
  var gl=document.querySelectorAll(".bd-gloss dt");
  function fit(dt){var m=parseFloat(getComputedStyle(dt).minWidth)||0,w=dt.getBoundingClientRect().width;
    if(w>0)dt.parentNode.classList.toggle("wrap",w>m+1);}
  if(window.ResizeObserver){var ro=new ResizeObserver(function(es){es.forEach(function(e){fit(e.target);});});
    gl.forEach(function(d){ro.observe(d);});}else gl.forEach(fit);
})();
</script>"""

def anchors(data):
    """CST label -> the id of the row that holds it ('p<first label>', or 'text' for a row that opens with the
    unnumbered unit '', as render.py names it)."""
    out = {}
    for r in data['rows']:
        rid = 'p' + r['labels'][0] if r['labels'][0] else 'text'
        for l in r['labels']:
            out[l] = rid
    return out

# ---------- checking ----------
QUOTES = re.compile(r'[‘’“”"\'`]+')
PUNCT = re.compile(r'[.,;:!?()\[\]–—\-…]+')

def words(s):
    s = unicodedata.normalize('NFC', s).lower()
    return PUNCT.sub(' ', QUOTES.sub('', s)).split()

def text_words(s):
    s = unicodedata.normalize('NFC', s).lower()
    s = re.sub(r'[‘’“”"\'`]+(n?ti)\b', '\u0001\\1', s)
    toks = PUNCT.sub(' ', QUOTES.sub('', s)).split()
    qti = {i for i, x in enumerate(toks) if '\u0001' in x}
    return [x.replace('\u0001', '') for x in toks], qti

def refs(text):
    """Every paragraph reference written '§12', '§12–14', '§§12, 14': [(lo, hi)]."""
    out = []
    for m in re.finditer(r'§§?\s*((?:\d+(?:\s*[–-]\s*\d+)?)(?:\s*(?:,|and|&)\s*\d+(?:\s*[–-]\s*\d+)?)*)', text):
        for part in re.split(r'\s*(?:,|and|&)\s*', m.group(1)):
            a, _, b = part.replace('–', '-').partition('-')
            out.append((int(a), int(b or a)))
    return out

_dpd = None
def dpd():
    global _dpd
    if _dpd is None:
        import bd_dpd
        _dpd = bd_dpd.DPD() if bd_dpd.available() else False
    return _dpd or None

def check_file(path):
    err = []
    try:
        bd = json.load(open(path, encoding='utf-8'))
    except Exception as x:
        return None, [f'not valid JSON: {x}']
    for k, t in REQ.items():
        if k not in bd: err.append(f'missing field {k}')
        elif not isinstance(bd[k], t): err.append(f'field {k} should be {t.__name__}')
    for k, t in OPT.items():
        if k in bd and not isinstance(bd[k], t): err.append(f'field {k} should be {t.__name__}')
    extra = set(bd) - set(REQ) - set(OPT)
    if extra: err.append(f'unknown fields: {", ".join(sorted(extra))}')
    if err: return bd, err
    hid = os.path.splitext(os.path.basename(path))[0]
    book, n = bd['book'], bd['page']
    if bd['id'] != f'{n}-{hid}' or bd['section'] != hid: err.append(f'id/section should be {n}-{hid} / {hid}')
    data = data_of(book, n)
    U = {u['id']: u for u in units(data)}
    if hid not in U: return bd, err + [f'no unit {hid} on {book} page {n}']
    u = U[hid]
    want = [u['labels'][0], u['labels'][-1]] if u['labels'] != [''] else []
    if bd['paras'] != want: err.append(f'paras {bd["paras"]} should be {want}')
    # the Vinaya: a unit takes the CST heading of the rule it stands in (a unit that begins at a rule, that rule's;
    # a later part of a divided rule, the same rule's: pct page 1, 2026-12-08); a unit before any rule heading the
    # page's heading
    head = data['cst_head']
    for x in (x for r in data['rows'] for x in r['cst']):
        if x.get('title'): head = x['title']
        if x['label'] == u['labels'][0]: break
    else:
        head = data['cst_head']
    if bd['title'] != head: err.append(f'title should be CST’s heading “{head}”')
    page_labels = [l for l in data['labels'] if l]
    nums = [int(re.match(r'\d+', x).group()) for x in page_labels]
    numl = [l for l in u['labels'] if l]          # a unit may open with the unnumbered prose '' (Suttanipāta)
    ulo, uhi = (int(re.match(r'\d+', numl[0]).group()), int(re.match(r'\d+', numl[-1]).group())) if numl else (None, None)
    tw, qti = text_words(u['text']); tset = set(tw)
    def found(w):
        k = len(w)
        for i in range(len(tw) - k + 1):
            last = tw[i + k - 1]
            if tw[i:i + k - 1] == w[:-1] and (last == w[-1] or (i + k - 1 in qti and
                    (last == w[-1] + 'ti' or (w[-1].endswith('ṃ') and last == w[-1][:-1] + 'nti')))):
                return True
        return False
    def pali_ok(f, v):
        if not isinstance(v, str) or not v.strip():
            err.append(f'{f}: pali must be a non-empty string'); return
        w = words(v)
        if not found(w):
            miss = [x for x in w if x not in tset]
            err.append(f'{f}: pali "{v}" not in the unit’s CST text' + (f' (not found: {", ".join(miss)})' if miss else ' (words not in this order)'))
    def nums_ok(f, s):
        for a, b in refs(s):
            if not nums or not (a in nums and b in nums and a <= b):
                err.append(f'{f}: §{a}–{b} is not on this page (CST labels {page_labels[:1] + page_labels[-1:]})')
    for f in ('mainIdea', 'inShort'):
        nums_ok(f, bd[f])
    prev = 0; prev_i = 0
    for i, it in enumerate(bd.get('items', [])):
        f = f'items[{i}]'
        if not isinstance(it, dict) or 'text' not in it: err.append(f'{f}: needs text'); continue
        nums_ok(f, it['text'])
        if it.get('pali'): pali_ok(f + '.pali', it['pali'])
        if it.get('paras') == 'prose':
            if '' not in u['labels'] or prev: err.append(f'{f}: paras "prose" only for the unit’s opening prose, first')
        elif it.get('paras') and '.' in str(it['paras']):
            # the Nettippakaraṇa's Niddesa (2026-11-24): verses labelled '4.1' … inside §4, ordered as the unit's labels
            ls = re.split(r'\s*[–-]\s*', str(it['paras']))
            if not all(l in u['labels'] for l in ls) or u['labels'].index(ls[0]) > u['labels'].index(ls[-1]):
                err.append(f'{f}: paras {it["paras"]} outside the unit'); continue
            i0, i1 = u['labels'].index(ls[0]), u['labels'].index(ls[-1])
            if i0 < prev_i: err.append(f'{f}: paras {it["paras"]} before the previous item')
            prev_i = i1
        elif it.get('paras'):
            ns = [int(x) for x in re.findall(r'\d+', str(it['paras']))]
            if ulo is None or not (ulo <= ns[0] <= ns[-1] <= uhi): err.append(f'{f}: paras {it["paras"]} outside the unit')
            if ns[0] < prev: err.append(f'{f}: paras {it["paras"]} before the previous item')
            prev = ns[-1]
    c = bd.get('compare')
    if c:
        cols = c.get('columns')
        if not isinstance(cols, list) or len(cols) < 2: err.append('compare.columns needs at least two columns')
        for r, row in enumerate(c.get('rows', [])):
            f = f'compare.rows[{r}]'
            if 'label' not in row or not isinstance(row.get('cells'), list): err.append(f'{f}: needs label and cells'); continue
            if isinstance(cols, list) and len(row['cells']) != len(cols): err.append(f'{f}: {len(row["cells"])} cells for {len(cols)} columns')
            for k, cell in enumerate(row['cells']):
                if not (cell.get('text') or cell.get('pali')): err.append(f'{f}.cells[{k}]: needs text or pali')
                if cell.get('text'): nums_ok(f'{f}.cells[{k}]', cell['text'])
                if cell.get('pali'): pali_ok(f'{f}.cells[{k}].pali', cell['pali'])
    if not 2 <= len(bd['flow']) <= 8: err.append(f'flow has {len(bd["flow"])} steps (2–8)')
    for i, st in enumerate(bd['flow']):
        f = f'flow[{i}]'
        if not isinstance(st, dict) or 'step' not in st or 'text' not in st: err.append(f'{f}: needs step and text'); continue
        nums_ok(f, st['text'])
        if st.get('pali'): pali_ok(f + '.pali', st['pali'])
    if not SHORT_GLOSSARY.get((book, n, hid), 5) <= len(bd['glossary']) <= 15:
        err.append(f'glossary has {len(bd["glossary"])} words (5–15)')
    D = dpd()
    heads = D.headwords_in(u['text']) if D else None
    for i, g in enumerate(bd['glossary']):
        f = f'glossary[{i}]'
        if not isinstance(g, dict) or not g.get('pali') or not g.get('meaning'): err.append(f'{f}: needs pali and meaning'); continue
        hw = unicodedata.normalize('NFC', g['pali']).strip().lower()
        if heads is None:
            err.append('the DPD database (dpd/dpd.db) is missing: build it with tools/dpd_build.py'); break
        if hw not in heads:
            err.append(f'{f}: "{g["pali"]}" is not a DPD headword with a form in the unit’s text')
    for i, r in enumerate(bd.get('readings', [])):
        if not isinstance(r, str) or not r.strip(): err.append(f'readings[{i}]: must be a sentence')
        else: nums_ok(f'readings[{i}]', r)
    return bd, err

def check_all(books=None, drafts=False, verbose=False):
    """[problem] for every guide of the books that have a breakdowns folder: a built page without a guide for each of
    its units (unless BOOKS[book]['guides_in_progress']), any file that fails check_file, a draft unless drafts."""
    out = []
    base = os.path.join(ROOT, 'data', 'breakdowns')
    for book in books or [b for b in ORDER if os.path.isdir(os.path.join(base, b))]:
        for n in BOOKS[book]['built']:
            d = os.path.join(base, book, str(n))
            have = sorted(f for f in os.listdir(d) if f.endswith('.json')) if os.path.isdir(d) else []
            want = [u['id'] for u in units(data_of(book, n))]
            miss = [h for h in want if h + '.json' not in have]
            extra = [f for f in have if f[:-5] not in want]
            if miss and BOOKS[book].get('guides_in_progress'):
                print(f'guides pending (in progress): {book} {n}: {len(miss)} units', file=sys.stderr)
            elif miss: out.append(f'{book} {n}: no study guide for {", ".join(miss)}')
            if extra: out.append(f'{book} {n}: guide files for no unit: {", ".join(extra)}')
            for f in have:
                if f in extra: continue
                bd, err = check_file(os.path.join(d, f))
                out += [f'{book} {n} {f}: {x}' for x in err]
                if bd and not err and not bd.get('reviewed') and not drafts:
                    out.append(f'{book} {n} {f}: draft (reviewed: false)')
    if verbose:
        for x in out: print(x)
    return out

def write_dpd(book, ns=None):
    D = dpd()
    if not D: sys.exit('dpd/dpd.db missing: python3 tools/dpd_build.py <dpd-db clone>')
    for n in ns or BOOKS[book]['built']:
        outdir = os.path.join(ROOT, 'bd_work', book, str(n)); os.makedirs(outdir, exist_ok=True)
        U = units(data_of(book, n))
        for u in U:
            json.dump(D.entries(u['text']), open(os.path.join(outdir, f'{u["id"]}.dpd.json'), 'w', encoding='utf-8'),
                      ensure_ascii=False, indent=0)
        print(f'{book} {n}: DPD lists for {len(U)} units in bd_work/{book}/{n}/')

if __name__ == '__main__':
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == 'dpd':
        write_dpd(rest[0], [int(x) for x in rest[1:]] or None)
    elif cmd == 'units':
        for u in units(data_of(rest[0], int(rest[1]))):
            print(f"{u['id']}\t§{u['labels'][0] or '–'}–{u['labels'][-1] or '–'}\t{len(u['text'].split())} words\t{u['name']}")
    elif cmd == 'show':
        data = data_of(rest[0], int(rest[1])); U = {u['id']: u for u in units(data)}; labs = set(U[rest[2]]['labels'])
        print(f"{data['cst_head']} {rest[2]} §{U[rest[2]]['labels'][0]}–{U[rest[2]]['labels'][-1]}\n")
        for r in data['rows']:
            if not set(r['labels']) & labs: continue
            for u in r['cst']:
                print(f"§{u['label']} PĀLI: " + ' / '.join(t for st in u['stanzas'] for _, t in st).replace('⟦', '').replace('⟧', ''))
            if r.get('apz'):        # the Milindapañha has no de Zoysa rows: its Pāli only
                print('    DE ZOYSA: ' + ' '.join(x for p in r['apz'] for x in p['items']) + '\n')
    elif cmd == 'checkfile':
        bd, err = check_file(rest[0])
        print('\n'.join(err) or 'ok'); sys.exit(1 if err else 0)
    elif cmd == 'check':
        bad = check_all([x for x in rest if not x.startswith('--')] or None, drafts='--drafts' in rest, verbose=True)
        print(len(bad), 'problems'); sys.exit(1 if bad else 0)
