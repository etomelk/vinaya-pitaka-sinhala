"""The site's search: an index of every built page's text and the search page that reads it in the browser.

  python3 tools/gen_search.py          write site/search-index.json, site/search/<book>.json and site/search.html
                                       (build_site.py runs it)
  python3 tools/gen_search.py --check  exit 1 if an index on disk is not what the built pages give (check_site runs it)

Ported 2026-12-14 from the Khuddaka site's gen_search.py, for this site's one translation. The index is read back from
the built HTML, so it holds exactly what a reader sees, nothing retyped: per page its title, Pāli name, English title
and lede (kinds t, e); per row the Pāli as the page shows it, in Sinhala script (p), with CST's Roman Pāli of the same
row beside it from the page's data (a sixth field, so a query in Roman letters finds it too; CST's bold marks ⟦ ⟧
left out), and the Buddha Jayanthi Sinhala (j); the closing block's lines (no anchor); the study guides (g, one record
per guide) and the notes band (a, one record per block). The records are split by book: site/search/<book>.json;
site/search-index.json lists the books and pages. The search page loads the books one after another and shows the
places found as they come.

A record: [kind, page index, anchor, label, text] and, for the Pāli and the title, the Roman Pāli as a sixth field.

Search runs in the browser (no server): the query is normalised (lower case, ZWJ/ZWNJ removed, Latin diacritics
folded, quote marks dropped) as the texts are; every word must occur in a record ("…" for a phrase). Lookups go
straight to a place: "Mahāvagga 5", "mv 5" or "මහාවග්ගපාළි 5" (a book's name or key and its page), "Pārājika 2 §39"
(a row), "Cūḷavagga §120" or "§120" (the rows CST numbers so; CST's numbers restart in each book).
"""
import os, re, sys, json, unicodedata
from lxml import html as LH

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS, ORDER
import ux_nav

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
INDEX = os.path.join(SITE, 'search-index.json')
BOOKDIR = os.path.join(SITE, 'search')
WS = re.compile(r'\s+')
BLOCK = {'p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'dt', 'dd', 'td', 'th', 'tr', 'br', 'section', 'ul', 'ol',
         'dl', 'table', 'blockquote'}
SPANS = {'en', 'bd-t', 'bd-pali', 'bd-n', 'bd-lab', 'bd-cell', 'bd-title', 'r', 'tag', 'strength', 'verse-line'}

def _txt(el, drop=('lang',)):
    """An element's visible text, without the pane label (span.lang), buttons and the guide's close line."""
    el = LH.fromstring(LH.tostring(el, encoding='unicode'))
    for x in el.xpath('.//button|.//script|.//style'):
        x.drop_tree()
    for c in drop:
        for x in el.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {c} ")]'):
            x.drop_tree()
    for x in el.iter():                              # block elements and labelled spans end a word
        if not isinstance(x.tag, str):
            continue
        if x.tag in BLOCK or (x.tag == 'span' and set((x.get('class') or '').split()) & SPANS):
            x.tail = ' ' + (x.tail or '')
            if x.tag == 'br':
                continue
            x.text = ' ' + (x.text or '')
    return WS.sub(' ', el.text_content()).strip()

def _cls(c):
    return f'contains(concat(" ",normalize-space(@class)," ")," {c} ")'

def fold(s):
    """As the page's norm(): lower case, Latin diacritics dropped, ZWJ/ZWNJ removed (used for the books' names)."""
    s = unicodedata.normalize('NFD', s)
    return re.sub('[\u0300-\u036f\u200c\u200d]', '', s).lower()

def roman(units):
    """CST's Roman Pāli of a row's units, from the page's data (stanzas of [rend, text] lines)."""
    out = []
    for u in units:
        for st in u.get('stanzas', []):
            for ln in st:
                out.append(ln[1] if isinstance(ln, (list, tuple)) else str(ln))
    return WS.sub(' ', ' '.join(out).replace('⟦', '').replace('⟧', '')).strip()

def build_index(site=SITE):
    """({'books': [...], 'pages': [...]}, {book: [records]})."""
    books, pages, recs = [], [], {}
    for book in ORDER:
        cfg = BOOKS[book]
        if not cfg['built']:
            continue
        books.append({'b': book, 'pa': cfg['pa'], 'si': cfg['si'], 'f': fold(cfg['pa']), 's': fold(cfg['si']).replace(' ', '')})
        R = recs[book] = []
        for n in cfg['built']:
            u = f'{book}/{cfg["page"]}-{n}.html'
            doc = LH.fromstring(open(os.path.join(site, u), encoding='utf-8').read())
            data = json.load(open(os.path.join(ROOT, 'data', book, f'{cfg["page"]}-{n}.json'), encoding='utf-8'))
            h1 = _txt(doc.xpath('//h1')[0])
            sub = doc.xpath(f'//header//p[{_cls("sub")} and not({_cls("en-title")})]')
            sub = _txt(sub[0]) if sub else ''
            en = doc.xpath(f'//p[{_cls("en-title")}]')
            en = _txt(en[0]) if en else ''
            pi = len(pages)
            pages.append({'b': book, 'n': n, 'u': u, 'si': h1, 'ro': data['name'], 'en': en})
            R.append(['t', pi, '', '', ' · '.join(x for x in (h1, sub, en) if x), data['name']])
            lede = doc.xpath(f'//p[{_cls("lede")}]')
            if lede:
                R.append(['e', pi, '', '', _txt(lede[0])])
            rows = doc.xpath(f'//div[{_cls("row")}][@id]')
            if len(rows) != len(data['rows']):
                sys.exit(f'{u}: {len(rows)} rows on the page, {len(data["rows"])} in its data')
            rom = {id(el): roman(r['cst']) for el, r in zip(rows, data['rows'])}
            for el in doc.xpath(f'//div[{_cls("row")}][@id] | //section[{_cls("vend")}]'
                                f' | //section[{_cls("bd")}][@id] | //section[{_cls("band")}]//div[{_cls("block")}]'
                                f' | //section[{_cls("band")}]/div[{_cls("intro")}]'):
                cl = el.get('class').split()
                if 'row' in cl or 'vend' in cl:
                    a, lab = (el.get('id'), '') if 'row' in cl else ('', 'end')
                    labs = [x.text_content() for x in el.xpath(f'./div[{_cls("gut")}]/a[{_cls("pn")}]')]
                    if labs:
                        lab = '§' + labs[0]
                    ro = rom[id(el)] if 'row' in cl else WS.sub(' ', ' '.join((data.get('end') or {}).get('pali') or [])).strip()
                    for k, c in (('p', 'pali'), ('j', 'bjt')):
                        for pane in el.xpath(f'./div[{_cls("pane")} and {_cls(c)}]'):
                            t = _txt(pane)
                            if t:
                                R.append([k, pi, a, lab, t, ro] if k == 'p' and ro else [k, pi, a, lab, t])
                elif 'bd' in cl:
                    R.append(['g', pi, el.get('id'), '', _txt(el, ('lang', 'bd-kicker', 'bd-close'))])
                else:
                    R.append(['a', pi, 'abhidhamma', '', _txt(el)])
    return {'books': books, 'pages': pages}, recs

def dump(ix):
    return json.dumps(ix, ensure_ascii=False, separators=(',', ':'))

def files(site=SITE):
    """{path relative to the site: text} of every index file, as the built pages of `site` give them."""
    ix, recs = build_index(site)
    out = {'search-index.json': dump(ix)}
    for b, R in recs.items():
        out[f'search/{b}.json'] = dump(R)
    return out

def write(site=SITE):
    """Write the index files into `site` (the files of books no longer built removed); returns files(site)."""
    fs = files(site)
    bd = os.path.join(site, 'search')
    os.makedirs(bd, exist_ok=True)
    for f in os.listdir(bd):
        if f'search/{f}' not in fs:
            os.remove(os.path.join(bd, f))
    for p, t in fs.items():
        open(os.path.join(site, p), 'w', encoding='utf-8').write(t)
    return fs

def check(site=SITE):
    """The problems of the index in `site`: a file that is not what the pages give, a file of no built book, a page
    not listed once, a record whose page or anchor is not there, the search page missing."""
    out = []
    ix, recs = build_index(site)
    for p, t in files(site).items():
        f = os.path.join(site, p)
        if not os.path.exists(f) or open(f, encoding='utf-8').read() != t:
            out.append(f'{p}: not what the pages give (run python3 tools/gen_search.py)')
    bd = os.path.join(site, 'search')
    if os.path.isdir(bd):
        for f in sorted(set(os.listdir(bd)) - {f'{b}.json' for b in recs}):
            out.append(f'search/{f}: not a built book (run python3 tools/gen_search.py)')
    built = [(b, n) for b in ORDER for n in BOOKS[b]['built']]
    if sorted((p['b'], p['n']) for p in ix['pages']) != sorted(built):
        out.append('search-index.json: does not list every built page once')
    ids = {}
    for b, R in recs.items():
        for r in R:
            u = ix['pages'][r[1]]['u']
            if u not in ids:
                f = os.path.join(site, u)
                ids[u] = set(re.findall(r'\bid="([^"]+)"', open(f, encoding='utf-8').read())) if os.path.exists(f) else None
            if ix['pages'][r[1]]['b'] != b or ids[u] is None or (r[2] and r[2] not in ids[u]):
                out.append(f'search/{b}.json: broken link {u}#{r[2]}')
    if not os.path.exists(os.path.join(site, 'search.html')):
        out.append('search.html: missing')
    return out

PAGE_CSS = """
.sbox{display:flex;gap:10px;flex-wrap:wrap}
.sbox input{flex:1 1 280px;min-width:0;font:inherit;font-size:19px;padding:12px 14px;border:1px solid var(--rule);border-radius:6px;background:var(--surface);color:var(--ink)}
.sbox input:focus{outline:2px solid var(--accent);outline-offset:1px}
.sbox select{font:inherit;font-family:var(--f-latin);font-size:16px;padding:8px 10px;border:1px solid var(--rule);border-radius:6px;background:var(--surface);color:var(--ink);min-height:44px;max-width:100%}
.sbox button{font:inherit;font-family:var(--f-latin);font-size:17px;padding:10px 18px;border-radius:6px;border:1px solid var(--accent);background:var(--accent);color:#fff;cursor:pointer;min-height:44px}
.shelp{margin:0;font-family:var(--f-latin);font-size:15px;line-height:1.6;color:var(--muted)}
.shelp code{font-family:var(--f-si);background:var(--gold-soft);padding:0 4px;border-radius:3px}
.kinds{display:flex;flex-wrap:wrap;gap:8px}
.kinds button{font:inherit;font-size:15px;padding:6px 12px;border-radius:999px;border:1px solid var(--rule);background:var(--surface);color:var(--muted);cursor:pointer;min-height:36px}
.kinds button[aria-pressed="true"]{border-color:var(--accent);color:var(--accent);background:var(--accent-soft);font-weight:600}
.kinds button span{font-family:var(--f-latin);font-size:13px;margin-left:6px;color:var(--faint)}
.sstat{margin:0;font-family:var(--f-latin);font-size:15px;color:var(--faint)}
.hits{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px}
.hits li a{display:block;background:var(--surface);border:1px solid var(--rule);border-radius:6px;padding:12px 16px;text-decoration:none;color:var(--ink)}
.hits li a:hover{border-color:var(--accent)}
.hits .w{display:flex;flex-wrap:wrap;gap:2px 10px;align-items:baseline;font-family:var(--f-latin);font-size:14px;color:var(--faint)}
.hits .w b{font-family:var(--f-si);font-size:17px;color:var(--accent);font-weight:600;overflow-wrap:anywhere}
.hits .w .k{text-transform:uppercase;letter-spacing:.08em;font-size:12px}
.hits .s{margin:6px 0 0;font-size:16px;line-height:1.7;overflow-wrap:anywhere}
.hits .s.lat{font-family:var(--f-latin);font-size:17px}
.hits mark{background:#FCE3A8;color:inherit;border-radius:2px;padding:0 1px}
.go{display:flex;flex-direction:column;gap:8px}
.go a{font-size:18px;overflow-wrap:anywhere}
.go p{margin:0;font-family:var(--f-latin);font-size:15px;color:var(--faint)}
.more{align-self:flex-start;font:inherit;font-family:var(--f-latin);font-size:16px;padding:8px 16px;border-radius:6px;border:1px solid var(--accent);background:var(--surface);color:var(--accent);cursor:pointer}
"""

PAGE_JS = r"""<script>
(function(){
var KIND={t:"Title",e:"Introduction",p:"Pāli",j:"බුද්ධ ජයන්ති",g:"Study guide",a:"Notes"};
var GROUPS=[["all","All"],["p","Pāli"],["j","බුද්ධ ජයන්ති"],["en","English"]];
var EN={t:1,e:1,g:1,a:1};
var IX=null,BK={},RECS={},NORM={},ROM={},kind="all",book="",shown=0,STEP=50,hits=[],gen=0,GOMAX=60;
var inp=document.getElementById("q"),sel=document.getElementById("book"),out=document.getElementById("hits"),stat=document.getElementById("sstat"),
    kinds=document.getElementById("kinds"),go=document.getElementById("go"),more=document.getElementById("more");
function norm(s){return s.normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase()
  .replace(/[‌‍‘’“”'"`´]/g,"").replace(/\s+/g," ");}
function esc(s){return s.replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function terms(q){var t=[],m,re=/"([^"]+)"|(\S+)/g;while((m=re.exec(q))){var x=norm(m[1]||m[2]).trim();if(x)t.push(x);}return t;}
function loadIx(cb){if(IX)return cb();stat.textContent="Loading the index…";
  fetch("search-index.json").then(function(r){return r.json();}).then(function(j){IX=j;
    j.books.forEach(function(b){BK[b.b]=b;var o=document.createElement("option");o.value=b.b;o.textContent=b.si+" · "+b.pa;sel.appendChild(o);});
    if(P.get("b")&&BK[P.get("b")])sel.value=book=P.get("b");cb();})
  .catch(function(){stat.textContent="The search index could not be loaded.";});}
function loadBook(b,cb){if(RECS[b])return cb();
  fetch("search/"+b+".json").then(function(r){return r.json();}).then(function(j){RECS[b]=j;
    NORM[b]=j.map(function(r){return norm(r[4]);});ROM[b]=j.map(function(r){return r[5]?norm(r[5]):"";});cb();})
  .catch(function(){RECS[b]=[];NORM[b]=[];ROM[b]=[];cb();});}
/* lookups: a book and page, a row (§) */
function findBook(w){w=norm(w).replace(/\s+/g,"");if(w.length<2)return null;var hit=null;
  IX.books.forEach(function(b){if(!hit&&(b.b===w||(w.length>=3&&(b.f.indexOf(w)===0||b.s.indexOf(w)===0))))hit=b.b;});return hit;}
function covers(lab,x){/* "§135–136", "§274b", "§4.1" */lab=lab.replace(/^§/,"");if(lab===x)return true;
  var r=lab.split(/[–-]/);if(r.length!==2)return false;if(x===r[0]||x===r[1])return true;
  if(!/^\d+$/.test(x)||!/^\d+/.test(r[0])||!/^\d+/.test(r[1]))return false;return +x>=parseInt(r[0],10)&&+x<=parseInt(r[1],10);}
function pageLink(p){var b=BK[p.b];return [p.u,b.si+" "+p.n+" · "+p.si+(p.en?" · "+p.en:"")];}
function lookup(q,cb){/* calls cb(list of [href,label]) or cb(null) when the query is no lookup */
  var s=q.trim(),L=[];
  var mp=s.match(/^(.*?)\s*§\s*([0-9]+[a-z]?(?:\.[0-9]+)?)$/i);       /* … §N */
  if(mp){var head=mp[1].trim(),x=mp[2].toLowerCase(),pb=null,pn=null;
    if(head){var mh=head.match(/^(.*?)\s*(\d+)$/);
      if(mh&&findBook(mh[1])){pb=findBook(mh[1]);pn=+mh[2];}else if(findBook(head))pb=findBook(head);else return cb(null);}
    var bs=pb?[pb]:IX.books.map(function(b){return b.b;});
    var n=0;(function next(){if(n>=bs.length){if(!L.length)L.push(["","No row numbered §"+x+(pb?" in the "+BK[pb].pa:"")+"."]);return cb(L);}
      var b=bs[n++];loadBook(b,function(){var seen={};RECS[b].forEach(function(r){if(r[0]!=="p"||!r[3]||seen[r[1]])return;
          var p=IX.pages[r[1]];if(pn!==null&&p.n!==pn)return;if(covers(r[3],x)){seen[r[1]]=1;
            if(L.length<GOMAX)L.push([p.u+"#"+r[2],BK[b].si+" "+p.n+" · "+r[3]+" · "+p.si]);}});next();});})();
    return;}
  var mb=s.match(/^([^\d§]+?)\s*(\d+)$/);                               /* a book and page */
  if(mb){var bb=findBook(mb[1]),pg=+mb[2];if(bb)IX.pages.forEach(function(p){if(p.b===bb&&p.n===pg)L.push(pageLink(p));});}
  cb(mb&&L.length?L:null);}
function snippet(text,ts){/* map normalised positions back to the original text, cut around the first hit */
  var nm="",map=[];for(var i=0;i<text.length;i++){var c=norm(text[i]);for(var k=0;k<c.length;k++){nm+=c[k];map.push(i);}}
  map.push(text.length);var rs=[];ts.forEach(function(t){var p=0,j;while((j=nm.indexOf(t,p))>=0){rs.push([map[j],map[j+t.length-1]+1]);p=j+t.length;}});
  rs.sort(function(a,b){return a[0]-b[0];});var f=rs.length?rs[0][0]:0,st=Math.max(0,f-90),en=Math.min(text.length,f+230);
  if(st>0){var sp=text.lastIndexOf(" ",st+15);if(sp>st-20&&sp>0)st=sp+1;}
  var o=st>0?"… ":"",pos=st;rs.forEach(function(r){if(r[1]<=pos||r[0]>=en)return;var a=Math.max(r[0],pos);
    o+=esc(text.slice(pos,a))+"<mark>"+esc(text.slice(a,Math.min(r[1],en)))+"</mark>";pos=Math.min(r[1],en);});
  o+=esc(text.slice(pos,en))+(en<text.length?" …":"");return o;}
function inKind(r,k){return k==="all"||(k==="en"?EN[r[0]]:r[0]===k);}
var cnt,ts;
function setUrl(q){var u=[];if(q)u.push("q="+encodeURIComponent(q));if(kind!=="all")u.push("k="+kind);if(book)u.push("b="+book);
  history.replaceState(null,"",u.length?"?"+u.join("&"):location.pathname);}
function run(){var q=inp.value,my=++gen;setUrl(q);
  out.innerHTML="";go.innerHTML="";more.hidden=true;kinds.hidden=true;hits=[];shown=0;if(!q.trim()){stat.textContent="";return;}
  loadIx(function(){lookup(q,function(L){if(my!==gen)return;
    if(L){go.innerHTML=L.map(function(x){return x[0]?"<a href='"+esc(x[0])+"'>"+esc(x[1])+" →</a>":"<p>"+esc(x[1])+"</p>";}).join("")+
        (L.length>=GOMAX?"<p>The first "+GOMAX+" places are shown.</p>":"");stat.textContent="";return;}
    ts=terms(q);if(!ts.length)return;cnt={all:0,p:0,j:0,en:0};
    var bs=book?[book]:IX.books.map(function(b){return b.b;}),n=0;
    (function next(){if(my!==gen)return;
      if(n>=bs.length){stat.textContent=cnt.all?(cnt.all+(cnt.all===1?" place":" places")+" found"):"Nothing found. Try fewer words, or Pāli in Sinhala script.";
        draw();return;}
      var b=bs[n++];stat.textContent="Searching: "+BK[b].si+"… ("+n+" of "+bs.length+" books"+(cnt.all?", "+cnt.all+" places so far":"")+")";
      loadBook(b,function(){if(my!==gen)return;var N=NORM[b],RO=ROM[b],R=RECS[b];
        for(var i=0;i<N.length;i++){var nn=N[i],ro=RO[i],how=ts.every(function(t){return nn.indexOf(t)>=0;})?1:
            (ro&&ts.every(function(t){return ro.indexOf(t)>=0;})?2:0);if(!how)continue;
          var r=R[i];cnt.all++;if(EN[r[0]])cnt.en++;else cnt[r[0]]++;if(inKind(r,kind))hits.push([r,how]);}
        draw();setTimeout(next,0);});})();});});}
function draw(){kinds.innerHTML=GROUPS.map(function(g){return '<button type="button" data-k="'+g[0]+'" aria-pressed="'+(g[0]===kind)+'">'+g[1]+"<span>"+cnt[g[0]]+"</span></button>";}).join("");
  kinds.hidden=!cnt.all;if(shown<STEP&&hits.length>shown)show();more.hidden=shown>=hits.length;}
function show(){var html="";hits.slice(shown,shown+STEP).forEach(function(h){var r=h[0],p=IX.pages[r[1]],b=BK[p.b];
    var tx=h[1]===2?r[5]:r[4],lat=h[1]===2||(EN[r[0]]&&!/[඀-෿]/.test(tx.slice(0,40)));
    var u=p.u+(r[2]?"#"+r[2]:"");
    html+="<li><a href='"+esc(u)+"'"+'><span class="w"><b>'+esc(p.si)+"</b><span>"+esc(b.si)+" "+p.n+(r[3]?" · "+esc(r[3]==="end"?"closing lines":r[3]):"")+"</span>"+
      '<span class="k">'+KIND[r[0]]+'</span></span><p class="s'+(lat?" lat":"")+'"'+(lat?' lang="en"':"")+">"+snippet(tx,ts)+"</p></a></li>";});
  out.insertAdjacentHTML("beforeend",html);shown=Math.min(hits.length,shown+STEP);more.hidden=shown>=hits.length;}
kinds.addEventListener("click",function(e){var b=e.target.closest("button[data-k]");if(!b)return;kind=b.getAttribute("data-k");run();});
sel.addEventListener("change",function(){book=sel.value;run();});
more.addEventListener("click",function(){show();});
document.getElementById("sform").addEventListener("submit",function(e){e.preventDefault();run();});
var t=null;inp.addEventListener("input",function(){clearTimeout(t);t=setTimeout(run,450);});
var P=new URLSearchParams(location.search);if(P.get("k"))kind=P.get("k");
if(P.get("q")){inp.value=P.get("q");run();}else loadIx(function(){stat.textContent="";});
})();
</script>"""

def page():
    import build_site as B
    body = f'''<nav class="site-bar" aria-label="Site"><div class="in"><span style="display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center"><a class="home" href="index.html">⌂ {B.HOME_SI}</a><a href="credits.html">Sources &amp; credits</a></span></div></nav>
<div class="page"><div class="col">
<header class="top">
  <div class="flag" role="img" aria-label="Buddhist flag colours">{B.FLAG}</div>
  <div class="eyebrow"><a href="index.html">Vinaya Piṭaka</a><span class="dot">·</span><span>Search</span></div>
  <div class="titlerow"><div style="display:flex;flex-direction:column;gap:8px"><h1>සෙවීම</h1>
  <p class="sub">Search the Vinaya Piṭaka</p></div></div>
</header>
<form class="sbox" id="sform" role="search" action="search.html">
  <input id="q" name="q" type="search" autocomplete="off" spellcheck="false" aria-label="Search" placeholder="පාරාජික · pārājika · parajika · Mahāvagga 5">
  <select id="book" aria-label="Book"><option value="">All books</option></select>
  <button type="submit">Search</button>
</form>
<p class="shelp">Searches the Pāli, the Buddha Jayanthi Sinhala translation and the English introductions, study guides and notes of every page on the site. Type Sinhala, or Pāli in Roman letters (with or without diacritics: <code>parajika</code>); every word must occur, and <code>"…"</code> keeps words together. A book and page (<code>Mahāvagga 5</code>, <code>mv 5</code>, <code>මහාවග්ගපාළි 5</code>) or a row (<code>Pārājika 2 §39</code>, <code>Cūḷavagga §120</code>, or <code>§120</code> in every book, as CST’s numbers restart in each book) goes straight there.</p>
<div class="go" id="go"></div>
<div class="kinds" id="kinds" role="group" aria-label="Show results from" hidden></div>
<p class="sstat" id="sstat" aria-live="polite"></p>
<ol class="hits" id="hits"></ol>
<button type="button" class="more" id="more" hidden>Show more</button>
</div>
<div class="flag thin" aria-hidden="true">{B.FLAG}</div>
<footer style="display:flex;flex-direction:column;gap:6px"><span>සබ්බදානං ධම්මදානං ජිනාති</span><span style="font-style:italic">The gift of the Dhamma excels all gifts.</span></footer>
</div>
{PAGE_JS}'''
    return ux_nav.apply(B.page('සෙවීම · Search · Vinaya Piṭaka', body, PAGE_CSS, root=''), '')

def main():
    if '--check' in sys.argv:
        bad = check()
        for b in bad: print(b)
        print('search index', 'up to date' if not bad else 'STALE: run python3 tools/gen_search.py')
        sys.exit(0 if not bad else 1)
    fs = write()
    open(os.path.join(SITE, 'search.html'), 'w', encoding='utf-8').write(page())
    ix = json.loads(fs['search-index.json'])
    size = sum(len(t.encode()) for t in fs.values())
    nrec = sum(len(json.loads(t)) for p, t in fs.items() if p != 'search-index.json')
    print(f'wrote site/search-index.json and site/search/*.json ({len(ix["books"])} books, {len(ix["pages"])} pages, '
          f'{nrec} records, {size // 1024} KB) and site/search.html')

if __name__ == '__main__':
    main()
