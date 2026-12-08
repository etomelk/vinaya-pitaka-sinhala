"""Reader navigation on every page in site/ (idempotent; owner, 2026-10-25, from a UI/UX review of the sister
Aṅguttara site, whose tools/ux_nav.py this is, as adapted for the Majjhima site, with this site's name and page files):

- the site bar is rebuilt in one form: home, the book's contents ("පටුන"), the maps, previous / next.
  On a phone it is one row: the home and contents links shorten, the maps fold into a menu, and previous / next
  become arrow buttons (their full names stay as aria-label and title);
- the eyebrow line above the title becomes a breadcrumb: "Vinaya Piṭaka" links home, the book links to its contents;
- a "back to top" button appears after the reader has scrolled;
- a sutta page remembers the paragraph being read (localStorage "vp-last-read"); the home page offers to continue there.

  python3 tools/ux_nav.py          every page in site/ (run after a map generator or a hand-made page change)
tools/build_site.py and tools/gen_maps.py call apply() on the pages they write; tools/check_site.py reports a page
without it. Nothing here touches the text of a page.
"""
import os, re, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')

# the search link (site/search.html, written by tools/gen_search.py); the home page's bar carries it too
SEARCH_LINK = ('<a class="srch" href="search.html" title="Search · සෙවීම" aria-label="Search · සෙවීම">'
               '<svg class="ic" aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
               'stroke-width="1.8"><circle cx="6.8" cy="6.8" r="4.8"/><path d="M10.4 10.4 14.5 14.5" stroke-linecap="round"/></svg>'
               '<span class="t">Search</span></a>')

CSS = """
.site-bar .srch{gap:6px}
.site-bar .srch .ic{flex:0 0 auto}
.site-bar{padding-inline:20px}
.site-bar .in{flex-wrap:nowrap;gap:8px 18px}
.site-bar .l{display:flex;align-items:center;gap:4px 16px;min-width:0;flex-wrap:wrap}
.site-bar .toc{font-family:var(--f-si);font-weight:600}
.site-bar .toc .ic,.site-bar .home .ic{font-family:var(--f-latin);margin-right:6px}
.site-bar .toc .pw{margin-left:.35em}
.site-bar .mapsx{display:flex;gap:4px 16px;flex-wrap:wrap}
.site-bar details.maps{position:relative;display:none}
.site-bar details.maps summary{list-style:none;cursor:pointer;color:var(--accent);min-height:44px;display:inline-flex;align-items:center;gap:4px;padding:0 4px}
.site-bar details.maps summary::-webkit-details-marker{display:none}
.site-bar details.maps .menu{position:absolute;left:0;top:100%;z-index:20;display:flex;flex-direction:column;min-width:200px;background:var(--surface);border:1px solid var(--rule);border-radius:6px;box-shadow:0 6px 18px rgba(42,26,18,.12);padding:4px 0}
.site-bar details.maps .menu a{padding:0 16px}
.site-bar .pn{flex-wrap:nowrap;flex:0 0 auto;margin-left:auto}
.site-bar .pn a{white-space:nowrap}
.site-bar .pn .ar{font-family:var(--f-latin)}
.site-bar .pn .prev .ar{margin-right:6px}.site-bar .pn .next .ar{margin-left:6px}
.eyebrow a{color:inherit;text-decoration:none;border-bottom:1px solid var(--rule)}
.eyebrow a:hover{color:var(--accent);border-color:var(--accent)}
@media (max-width:899px){
  .site-bar .mapsx{display:none}
  .site-bar details.maps{display:block}
  .site-bar .pn .t{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
  .site-bar .pn{gap:8px}
  .site-bar .pn a{width:44px;height:44px;justify-content:center;border:1px solid var(--rule);border-radius:50%;padding:0}
  .site-bar .pn .ar{margin:0 !important}
}
@media (max-width:560px){
  .site-bar{padding-inline:12px}
  .site-bar .l{flex-wrap:nowrap;gap:4px 12px}
  .site-bar .toc .pw{margin-left:0}
  .site-bar .home .t,.site-bar .toc .bk,.site-bar .srch .t{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
  .site-bar .home{min-width:32px;justify-content:center;font-size:20px}
  .site-bar .home .ic{margin:0}
  .site-bar details.maps summary{font-size:14px}
}
.totop{position:fixed;left:max(16px,env(safe-area-inset-left));bottom:max(20px,calc(env(safe-area-inset-bottom) + 12px));z-index:15;width:48px;height:48px;border-radius:50%;border:1px solid var(--rule);background:var(--surface);color:var(--accent);font-family:var(--f-latin);font-size:22px;line-height:1;cursor:pointer;box-shadow:0 4px 14px rgba(42,26,18,.14);opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .2s,transform .2s,visibility .2s}
.totop.on{opacity:1;visibility:visible;transform:none}
.totop:hover{border-color:var(--accent)}
@media (prefers-reduced-motion:reduce){.totop{transition:none}}
@media print{.totop{display:none}}
"""

JS = """
(function(){
  /* back to top: shown once the reader is more than a screen and a half down */
  var b=document.createElement("button");b.type="button";b.className="totop";b.textContent="\\u2191";
  b.setAttribute("aria-label","Back to top \\u00b7 \\u0d89\\u0dc4\\u0dc5\\u0da7");b.title="Back to top";
  document.body.appendChild(b);
  var rm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
  b.addEventListener("click",function(){window.scrollTo({top:0,behavior:rm?"auto":"smooth"});
    var h=document.querySelector(".site-bar a, h1");if(h&&h.focus)h.focus({preventScroll:true});});
  var tick=false;
  function upd(){tick=false;b.classList.toggle("on",window.scrollY>window.innerHeight*1.5);}
  window.addEventListener("scroll",function(){if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});upd();
  /* the maps menu closes on a click elsewhere or Esc */
  var d=document.querySelector(".site-bar details.maps");
  if(d){document.addEventListener("click",function(e){if(d.open&&!d.contains(e.target))d.open=false;});
    document.addEventListener("keydown",function(e){if(e.key==="Escape"&&d.open){d.open=false;d.querySelector("summary").focus();}});}
  /* a sutta page remembers where the reader is (the paragraph row at the top of the screen) */
  var m=/([a-z]+)\\/((?:text|vagga|sutta)-\\d+\\.html)$/.exec(location.pathname);
  if(m){
    var K="vp-last-read",arts=document.querySelectorAll(".row[id^='p']"),h1=document.querySelector("h1"),
        bk=document.querySelector(".site-bar .toc .bk"),t=null;
    function save(){t=null;var id="",y=document.querySelector(".site-bar");y=y?y.getBoundingClientRect().bottom+8:60;
      for(var i=0;i<arts.length;i++){var r=arts[i].getBoundingClientRect();if(r.bottom>y){id=arts[i].id;break;}}
      var rec={href:m[1]+"/"+m[2]+(id&&window.scrollY>200?"#"+id:""),book:bk?bk.textContent.trim():"",
               vagga:h1?h1.textContent.trim():"",sutta:id?id.replace(/^p/,""):"",at:Date.now()};
      try{localStorage.setItem(K,JSON.stringify(rec));}catch(e){}}
    window.addEventListener("scroll",function(){if(!t)t=setTimeout(save,800);},{passive:true});
    window.addEventListener("pagehide",save);save();
  }
})();
"""

STYLE_RE = re.compile(r'<style id="ux-nav">.*?</style>\n?', re.S)
SCRIPT_RE = re.compile(r'<script id="ux-nav-js">.*?</script>\n?', re.S)
BAR_RE = re.compile(r'<nav class="site-bar"[^>]*>.*?</nav>', re.S)
A_RE = re.compile(r'<a\b([^>]*)>(.*?)</a>', re.S)

def _attr(attrs, name):
    m = re.search(name + r'="([^"]*)"', attrs)
    return m.group(1) if m else None

def _text(s):
    return H.unescape(re.sub(r'<[^>]+>', '', s)).strip()

def _links(fragment):
    return [(_attr(a, 'href'), _attr(a, 'class') or '', _attr(a, 'aria-label'), inner) for a, inner in A_RE.findall(fragment)]

def parse_bar(bar):
    """Home, contents (book name), maps, previous, next from either the old bar or the one written here."""
    book, maps, prev, nxt = None, [], None, None
    if 'data-ux="1"' in bar:
        for href, cls, label, inner in _links(bar):
            if 'toc' in cls:
                book = _text(re.search(r'<span class="bk">(.*?)</span>', inner, re.S).group(1))
            elif 'prev' in cls:
                prev = (href, label.split(': ', 1)[1])
            elif 'next' in cls:
                nxt = (href, label.split(': ', 1)[1])
        mx = re.search(r'<span class="mapsx">(.*?)</span>', bar, re.S)
        maps = [(h, _text(i)) for h, _, _, i in _links(mx.group(1))] if mx else []
        return book, maps, prev, nxt
    pn = re.search(r'<div class="pn">(.*?)</div>', bar, re.S)
    rest = bar[:pn.start()] + bar[pn.end():] if pn else bar
    for href, cls, _, inner in _links(rest):
        t = _text(inner)
        if 'home' in cls:
            continue
        if href == 'index.html':
            book = t
        elif href.endswith('-map.html'):
            maps.append((href, t[:1].upper() + t[1:]))
        elif re.match(r'(?:text|vagga|sutta)-\d+\.html', href):          # the master map's link to the first vagga
            nxt = (href, t.rstrip(' →').strip())
    if pn:
        items = re.findall(r'<a\b[^>]*>.*?</a>|<span class="off">.*?</span>', pn.group(1), re.S)
        if len(items) == 2:
            p, n = items
            if p.startswith('<a'):
                h, _, _, i = _links(p)[0]; prev = (h, _text(i).lstrip('← ').strip())
            if n.startswith('<a'):
                h, _, _, i = _links(n)[0]; nxt = (h, _text(i).rstrip(' →').strip())
    return book, maps, prev, nxt

def build_bar(book, maps, prev, nxt, on_index):
    e = lambda s: H.escape(s, quote=False)
    q = lambda s: H.escape(s, quote=True)
    left = ['<a class="home" href="../index.html" aria-label="Home · විනය පිටකය">'
            '<span class="ic" aria-hidden="true">⌂</span><span class="t">විනය පිටකය</span></a>',
            SEARCH_LINK.replace('href="search.html"', 'href="../search.html"')]
    if not os.path.exists(os.path.join(SITE, 'search.html')):
        left.pop()                          # no search page yet: no search button
    if book and not on_index:
        left.append(f'<a class="toc" href="index.html" title="Contents of {q(book)}">'
                    f'<span class="ic" aria-hidden="true">☰</span><span class="bk">{e(book)}</span><span class="pw">පටුන</span></a>')
    if maps:
        ml = ''.join(f'<a href="{q(h)}">{e(t)}</a>' for h, t in maps)
        left.append(f'<span class="mapsx">{ml}</span>')
        left.append(f'<details class="maps"><summary>Maps <span aria-hidden="true">▾</span></summary><div class="menu">{ml}</div></details>')
    pn = ''
    if prev or nxt:
        pn = '<div class="pn">'
        if prev:
            pn += (f'<a class="prev" href="{q(prev[0])}" aria-label="Previous: {q(prev[1])}" title="{q(prev[1])}">'
                   f'<span class="ar" aria-hidden="true">←</span><span class="t">{e(prev[1])}</span></a>')
        if nxt:
            pn += (f'<a class="next" href="{q(nxt[0])}" aria-label="Next: {q(nxt[1])}" title="{q(nxt[1])}">'
                   f'<span class="t">{e(nxt[1])}</span><span class="ar" aria-hidden="true">→</span></a>')
        pn += '</div>'
    return (f'<nav class="site-bar" aria-label="Site" data-ux="1"><div class="in"><div class="l">{"".join(left)}</div>'
            f'{pn}</div></nav>')

def breadcrumb(html, on_index):
    html = html.replace('<div class="eyebrow"><span>Vinaya Piṭaka</span>',
                        '<div class="eyebrow"><a href="../index.html">Vinaya Piṭaka</a>', 1)
    if not on_index:
        html = re.sub(r'(<div class="eyebrow"><a href="\.\./index\.html">Vinaya Piṭaka</a><span class="dot">·</span>)'
                      r'<span>([^<]*)</span>', r'\1<a href="index.html">\2</a>', html, count=1)
    return html

def apply(html, page=''):
    """page: the file name (index.html for a contents page; '' when the page has no site bar, e.g. the home page)."""
    html = STYLE_RE.sub('', html)
    html = SCRIPT_RE.sub('', html)
    on_index = page == 'index.html'
    m = BAR_RE.search(html) if page else None      # the home page keeps its own bar
    if m:
        html = html[:m.start()] + build_bar(*parse_bar(m.group(0)), on_index) + html[m.end():]
        html = breadcrumb(html, on_index)
    i = html.index('</head>')
    html = html[:i] + f'<style id="ux-nav">{CSS}</style>\n' + html[i:]
    i = html.rindex('</body>')
    html = html[:i] + f'<script id="ux-nav-js">{JS}</script>\n' + html[i:]
    return html

def main():
    n = 0
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(dirpath, f)
            t = open(p, encoding='utf-8').read()
            u = apply(t, f if dirpath != SITE else '')
            if u != t:
                open(p, 'w', encoding='utf-8').write(u); n += 1
    print(n, 'pages updated')

if __name__ == '__main__':
    main()
