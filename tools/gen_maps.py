"""Write the maps of a book: site/<book>/master-map.html and site/<book>/abhidhamma-map.html (the "map of the notes").

  python3 tools/gen_maps.py bhi          needs CST_ROMN

The Khuddaka site's tools/gen_maps.py, for this site's data. Everything on the maps is computed here or copied: from
the page data (data/<book>/vagga-<n>.json), the hand-written parts (src/<book>/), the bands and their quotes
(sources.json). Facts read by hand are asserted, so a change in the sources stops the script instead of changing a map
silently. The maps cover the pages built so far and say so; rerun after every new page, band or guide.
- Master map: the book's own tools/maps_<book>.py (tables computed from CST).
- Map of the notes (file abhidhamma-map.html, as on the sister sites): every link the bands make, counted by
  strength and by source.
- Mind map (ported 2026-12-08 from the sister sites' generator, with its layout, CSS and script:
  tools/assets/mindmap_base.html): the book at the centre, a branch per page, a leaf per study guide, named by the CST
  heading its rule stands under (the page's own name where the page has no heading inside), with the English name
  the guide gives it and the paragraphs it covers; a leaf opens the guide. The rules' headings are ordinals
  ("Paṭhamasikkhāpadaṃ" in every chapter), so no lines join leaves of the same heading (asserted: every heading on
  two pages is an ordinal one).
tools/mx_fullscreen.py (a table opened full screen) is copied for the later books' master maps; no map uses it yet.
"""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS
import render, build_site, cst_vin, bd_vin
from translit import translit as T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc = render.esc
def attr(s): return html.escape(s, quote=True)
STYLE = open(os.path.join(ROOT, 'tools', 'style.css'), encoding='utf-8').read()
FONTS = build_site.FONTS
FLAG = '<div class="flag" role="img" aria-label="Buddhist flag colours">' + '<span></span>' * 6 + '</div>'
THIN = '<div class="flag thin" aria-hidden="true">' + '<span></span>' * 6 + '</div>'
MAPS = [('master-map.html', 'master map'), ('mind-map.html', 'mind map'), ('abhidhamma-map.html', 'map of the notes')]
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
    ls = f'<a href="index.html">{cfg["si"]}</a>' + ''.join(f'<a href="{f}">{t}</a>' for f, t in cfg['maps'] if f != here)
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

def frange(a, b):
    return f'{a}' if a == b else f'{a}–{b}'

ORDINAL = re.compile(r'^(?:Paṭhama|Dutiya|Tatiya|Catuttha|Pañcama|Chaṭṭha|Sattama|Aṭṭhama|Navama|Dasama|Ekādasama|'
                     r'Dvādasama|Terasama)(?:saṅghādisesa)?sikkhāpadaṃ$')

# ================================================================ MIND MAP
def mind(book, SU):
    """site/<book>/mind-map.html: a branch per page, a leaf per study guide. Only for a book whose pages are all
    built and all have their reviewed guides (asserted)."""
    cfg = BOOKS[book]
    assert len(SU) == cfg['pages'] and not cfg.get('guides_in_progress'), 'the mind map needs every page and guide'
    base = open(os.path.join(ROOT, 'tools', 'assets', 'mindmap_base.html'), encoding='utf-8').read()
    css = base[base.index('<style>') + 7:base.index('</style>')]
    css = css[css.index('/* Map */'):]                       # the shared base is in style.css already
    script = base[base.index('<script>'):base.index('</script>') + 9]
    B, heads = [], {}
    for i, s in enumerate(SU, 1):
        L = []
        units = [u for r in s['data']['rows'] for u in r['cst']]
        labs = [u['label'] for u in units]
        for u in bd_vin.units(s['data']):
            gp = os.path.join(ROOT, 'data', 'breakdowns', book, str(s['mn']), f"{u['id']}.json")
            gd = json.load(open(gp, encoding='utf-8'))
            assert gd['reviewed'] is True and gd['paras'] == [u['labels'][0], u['labels'][-1]], gp
            k = labs.index(u['labels'][0])
            cu = next((x for x in reversed(units[:k + 1]) if x.get('title')), None)
            if cu is None and len(bd_vin.units(s['data'])) == 1:   # one guide, no heading inside: the page's name
                nm = build_site.names(book, s['mn'])[1]
            elif cu is None:                                  # prj: a rule page's parts before its first section
                assert gd['title'] == s['data']['cst_head'], gp  # subhead stand under the page's own rule heading
                nm = re.sub(r'^\s*[\d-]+\s*\.\s*', '', s['data']['cst_head']).strip()
                heads.setdefault(nm, set()).add(s['mn'])
            else:
                assert cu['title'] == gd['title'], gp          # the guide is titled by the same CST heading
                nm = re.sub(r'^\s*[\d-]+\s*\.\s*', '', cu['title']).strip()
                heads.setdefault(nm, set()).add(s['mn'])
            en = u['name'] or s['content'].get('title_en', '')
            assert en, gp
            L.append([T(nm), en, '§' + frange(u['labels'][0], u['labels'][-1]), f"{s['href']}#bd-{u['id']}"])
        B.append({'n': i, 'mn': s['mn'], 'href': s['href'], 'si': s['si'], 'L': L})
    # the headings that stand on two pages or more: each book's spec says what they are (check_shared); none is
    # joined by a line (bhi: all ordinals, "Paṭhamasikkhāpadaṃ"; pct: four names over different rules)
    import importlib
    shared = sorted(h for h, pp in heads.items() if len(pp) > 1)
    importlib.import_module(f'maps_{book}').check_shared(heads, shared, sys.modules[__name__])
    X = []
    COL = ["#0052A5", "#C98A12", "#DA291C", "#E07A10", "#9A3412", "#1F6F5C", "#B8860B", "#7A3E9D", "#4F7A1C",
           "#2B5D8A", "#8C4A2F", "#5C6B1F", "#A87708", "#6B3FA0"]
    start = script.index('var COL='); stop = script.index('var NS=')
    script = (script[:start] + 'var COL=' + json.dumps(COL) + ';\n  var B=' + json.dumps(B, ensure_ascii=False) +
              ';\n  /* cross-links: none in this book */\n  var X=' + json.dumps(X, ensure_ascii=False) + ';\n  ' + script[stop:])
    LEAF_OLD = script[script.index('    var k=b.L.length'):script.index('    var a=s("a",{href:b.href')]
    LEAF_NEW = """    var k=b.L.length,spread=Math.min(360/SLOTS-4,(k-1)*3.2);
    b.L.forEach(function(l,j){
      var la=ang-spread/2+(k>1?j*spread/(k-1):0);
      var tw=s("path",{"class":"twig",stroke:col},g);
      var lg=s("a",{"class":"leaf",href:l[3]},g);
      s("title",null,lg).textContent=[l[0],l[1],l[2]].filter(Boolean).join(" · ");
      var right=Math.cos(la*Math.PI/180)>=-0.05,dx=right?13:-13,anchor=right?"start":"end";
      var c=s("circle",{r:7,fill:col},lg);
      var t=s("text",{"class":"lbl","text-anchor":anchor},lg);t.textContent=l[0];
      var st=s("text",{"class":"sub","text-anchor":anchor},lg);st.textContent=[l[1],l[2]].filter(Boolean).join(" · ");
      LV.push({key:b.n+"-"+j,j:j,la:la,ang:ang,bp:bp,dx:dx,tw:tw,c:c,t:t,st:st,lg:lg});
    });
"""
    X_OLD = script[script.index('  /* cross-links */'):script.index('  /* centre */')]
    X_NEW = """  /* cross-links */
  var XP=X.map(function(x){
    var p=s("path",{"class":"xlink","data-a":x[0][0],"data-b":x[1][0]},gLinks);
    s("title",null,p).textContent=x[2]+" ("+x[3]+")";return p;});
  /* leaves: each starts on one of three rings and moves outward along its line until its label is clear of every
     label and branch already placed; rerun when the web fonts arrive */
  var VB0={x:0,y:0,w:2*C,h:2*C};
  function setLeaf(L,r){var lp=pol(r,L.la),mid=pol((RB+r)/2,(L.ang+L.la)/2);
    L.c.setAttribute("cx",lp[0]);L.c.setAttribute("cy",lp[1]);
    L.t.setAttribute("x",lp[0]+L.dx);L.t.setAttribute("y",lp[1]+2);
    L.st.setAttribute("x",lp[0]+L.dx);L.st.setAttribute("y",lp[1]+20);
    L.tw.setAttribute("d","M"+L.bp[0]+" "+L.bp[1]+" Q"+mid[0]+" "+mid[1]+" "+lp[0]+" "+lp[1]);
    leafPos[L.key]=lp;}
  function clash(q,o){return q.x<o.x+o.width+6&&o.x<q.x+q.width+6&&q.y<o.y+o.height+3&&o.y<q.y+q.height+3;}
  function layout(){
    var boxes=[].map.call(gBranches.querySelectorAll(".bnode"),function(a){return a.getBBox();});
    boxes.push({x:C-130,y:C-130,width:260,height:260});
    LV.forEach(function(L){var r=RL+(L.j%3)*STEP,q;
      for(var i=0;i<160;i++){setLeaf(L,r);q=L.lg.getBBox();if(!boxes.some(function(o){return clash(q,o);}))break;r+=16;}
      boxes.push(q);});
    X.forEach(function(x,i){
      var p1=leafPos[x[0][0]+"-"+x[0][1]],p2=leafPos[x[1][0]+"-"+x[1][1]];
      var mx=(p1[0]+p2[0])/2,my=(p1[1]+p2[1])/2,cx=C+(mx-C)*0.35,cy=C+(my-C)*0.35;
      XP[i].setAttribute("d","M"+p1[0]+" "+p1[1]+" Q"+cx+" "+cy+" "+p2[0]+" "+p2[1]);});
    var bb=gBranches.getBBox();
    VB0={x:bb.x-30,y:bb.y-30,w:bb.width+60,h:bb.height+60};
    if(!document.body.classList.contains("fs-open"))svg.setAttribute("viewBox",VB0.x+" "+VB0.y+" "+VB0.w+" "+VB0.h);}
  layout();
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);
"""
    RB = max(360, round(len(B) * 70 / (2 * 3.14159) / 10) * 10)   # room on the ring for every branch's node (r 30)
    reps = [(LEAF_OLD, LEAF_NEW), (X_OLD, X_NEW),
            ('C=1000,SLOTS=20,RB=330,RL=620', f'C=1600,SLOTS={len(B)},RB={RB},RL={RB + 200},STEP=80,LV=[]'),
            ('col=COL[i],', 'col=COL[i%COL.length],'),
            ('var nm=s("text",{"class":"lbl bname",x:bp[0],y:bp[1]+54,"text-anchor":"middle"},a);nm.textContent=b.si;',
             's("title",null,a).textContent=b.mn+". "+b.si;if(SLOTS<=24){var nm=s("text",{"class":"lbl bname",x:bp[0],y:bp[1]+54,"text-anchor":"middle"},a);nm.textContent=b.si;}'),
            ('var box=document.getElementById("mapbox"),W=2000,vb={x:0,y:0,w:W,h:W},isFs=false;',
             'var box=document.getElementById("mapbox"),W=VB0.w,vb={x:VB0.x,y:VB0.y,w:VB0.w,h:VB0.h},isFs=false;'),
            ('function fit(){var r=box.getBoundingClientRect(),ar=r.width/r.height;',
             'function fit(){var r=box.getBoundingClientRect(),ar=r.width/r.height,a0=VB0.w/VB0.h;W=VB0.w;'),
            ('if(ar>=1){vb.h=W;vb.w=W*ar;vb.x=-(vb.w-W)/2;vb.y=0;}else{vb.w=W;vb.h=W/ar;vb.y=-(vb.h-W)/2;vb.x=0;}',
             'if(ar>=a0){vb.h=VB0.h;vb.w=VB0.h*ar;vb.x=VB0.x-(vb.w-VB0.w)/2;vb.y=VB0.y;}else{vb.w=VB0.w;vb.h=VB0.w/ar;vb.y=VB0.y-(vb.h-VB0.h)/2;vb.x=VB0.x;}'),
            ('vb={x:0,y:0,w:W,h:W};apply();', 'W=VB0.w;vb={x:VB0.x,y:VB0.y,w:VB0.w,h:VB0.h};apply();'),
            ('c1.textContent="චිත්තං";', f'c1.textContent="{cfg["pa_si"]}";'),
            ('c2.textContent="එකධම්ම · the one thing";', f'c2.textContent="{cfg["pa"]} · {len(B)} pages";'),
            ('"font-size":"34"', '"font-size":"22"'), ('if(B.length<20)', 'if(B.length<SLOTS)'),
            ('"aria-label":"Vagga "+b.n+", "+b.si', '"aria-label":"Page "+b.mn+", "+b.si'),
            ('nt.textContent=String(b.n);', 'nt.textContent=String(b.mn);'),
            ('a.appendChild(el("span",null,String(b.n)))', 'a.appendChild(el("span",null,String(b.mn)))'),
            ('li.appendChild(document.createTextNode(l[0]+" "));li.appendChild(el("i",null,l[1]+" · "+l[2]));',
             'var la=el("a",null,l[0]+" ");la.href=l[3];li.appendChild(la);li.appendChild(el("i",null,[l[1],l[2]].filter(Boolean).join(" · ")));'),
            ('d.appendChild(el("span",null,x[2]+" · Vagga "+x[0][0]+" ↔ "+x[1][0]+" · suttas "+x[3]));',
             'd.appendChild(el("span",null,x[3]));')]
    for a, b in reps:
        assert script.count(a) == 1, a[:60]
        script = script.replace(a, b)
    css += '\n.lbl{font-size:18px}.sub{font-size:13px}.bname{font-size:19px}\n[hidden]{display:none!important}\nsvg a.leaf{cursor:pointer}\nsvg a.leaf:hover .lbl{fill:var(--accent)}\n.ob li a{color:var(--ink);text-decoration:none}.ob li a:hover{color:var(--accent)}\n'
    n_leaves = sum(len(b['L']) for b in B)
    import importlib
    PNOTE = importlib.import_module(f'maps_{book}').mind_note(B, n_leaves, shared, sys.modules[__name__])
    h = head(f'{cfg["pa"]} · mind map', f'Mind map of the {cfg["pa"]} (Vinaya Piṭaka): each page and its training rules, linked to their study guides.', css)
    body = f"""<body>
{bar(book, 'mind-map.html')}<div class="page">
<div class="col">
<header class="top">
  {FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Mind map</span></div>
  <h1>{cfg["si"]} · සිතියම</h1>
  <p class="note">{PNOTE}</p>
</header>

<div class="controls">
  <button type="button" id="tg-links" aria-pressed="true" hidden>Cross-links shown</button>
  <button type="button" id="tg-reset">Show all branches</button>
  <button type="button" id="fs-open" class="fsopen">⛶ Full screen</button>
  <span class="hint">Point at or tab to a page to bring its branch forward; select its number to open the page, a leaf to open its study guide. Click the map or “Full screen” to explore it with zoom.</span>
</div>
<div class="mapbox" id="mapbox"><div class="fsbar" role="toolbar" aria-label="Full-screen map controls"><button type="button" id="fs-in" aria-label="Zoom in">+</button><button type="button" id="fs-out" aria-label="Zoom out">−</button><button type="button" id="fs-fit">Fit</button><button type="button" id="fs-links" aria-pressed="true" hidden>Cross-links</button><span class="tip">Scroll or pinch to zoom · drag to move · Esc to close</span><button type="button" id="fs-close" class="close">✕ Close</button></div><svg id="map" viewBox="0 0 3200 3200" role="img" aria-labelledby="map-title map-desc">
  <title id="map-title">Mind map of the {cfg["pa"]}</title>
  <desc id="map-desc">The book at the centre with a branch for each page and a leaf for each study guide. The same content appears as an outline below the map.</desc>
</svg></div>
</div>

<section class="col" aria-labelledby="ol-title">
  <h2 id="ol-title">The map as an outline</h2>
  <div class="outline" id="outline"></div>
</section>

<section class="col" aria-labelledby="lk-title" hidden>
  <h2 id="lk-title">The cross-links</h2>
  <div class="links" id="links"></div>
</section>

{THIN}
<footer>{cfg["si"]} · mind map</footer>
</div>
{script}
</body>
</html>
"""
    open(os.path.join(ROOT, 'site', book, 'mind-map.html'), 'w', encoding='utf-8').write(h + body)
    return B

# ================================================================ MASTER MAP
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
    made = [f for f, _ in MAPS if f != 'mind-map.html']
    whole = len(SU) == BOOKS[book]['pages'] and not BOOKS[book].get('guides_in_progress')
    if whole:                                   # the mind map: only when every page has its guides
        B = mind(book, SU); made.append('mind-map.html')
    import credit_link, ux_nav
    for f in made:
        p = os.path.join(ROOT, 'site', book, f)
        t = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8').write(ux_nav.apply(credit_link.apply(t, '../'), f))
    print(f'{book}: ' + ', '.join(made) + f' written for {len(SU)} page(s); links {counts}'
          + (f'; mind map {len(B)} branches, {sum(len(b["L"]) for b in B)} leaves' if whole else ''))
