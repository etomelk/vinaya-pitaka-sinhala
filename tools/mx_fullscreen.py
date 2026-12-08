"""Full-screen view of a master map's threads table (shared by every book's master map).

The page needs: the CSS below in its <style>; controls() just before <div class="mx-wrap" id="mx-wrap">,
which holds <table class="mx" id="mx">; overlay() after the table; JS before </body>, after any script that
builds the table. Clicking the table or the button opens a copy of the whole table fitted to the screen,
with zoom (+/−/Fit, wheel, pinch) and drag; Esc closes and focus returns to the button.
  python3 tools/mx_fullscreen.py site/ekaka/master-map.html   adds it to a hand-made master map (once)
"""
import re, sys

CSS = """/* threads: open the whole table full screen, fitted, with zoom and drag */
.mx-wrap{cursor:zoom-in}
.mx-wrap a{cursor:pointer}
.mxctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-family:var(--f-latin);font-size:15px;color:var(--faint)}
.mxctl button,.mxfs .fsbar button{font-family:var(--f-latin);font-size:15px;min-width:44px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--rule);background:var(--surface);color:var(--ink);cursor:pointer}
.mxctl button{border-color:var(--accent);color:var(--accent)}
.mxfs .fsbar button:hover{border-color:var(--accent);color:var(--accent)}
.mxfs[hidden]{display:none}
.mxfs:not([hidden]){position:fixed;inset:0;z-index:1000;background:var(--bg);display:flex;flex-direction:column}
.mxfs .fsbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:10px 12px;background:var(--surface);border-bottom:1px solid var(--rule)}
.mxfs .fsbar b{font-family:var(--f-latin);font-weight:600;font-size:16px;color:var(--accent);margin-right:6px}
.mxfs .fsbar .tip{font-family:var(--f-latin);font-size:14px;color:var(--muted)}
.mxfs .fsbar .close{margin-left:auto;border-color:var(--accent);color:var(--accent)}
@media (max-width:640px){.mxfs .fsbar .tip,.mxfs .fsbar b{display:none}}
#mxstage{position:relative;flex:1;overflow:hidden;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none}
#mxstage.drag{cursor:grabbing}
#mxstage table.fsmx{position:absolute;left:0;top:0;transform-origin:0 0;background:var(--surface);border:1px solid var(--rule);border-radius:6px;box-shadow:0 2px 12px rgba(42,26,18,.10)}
#mxstage table.fsmx th{position:static}
#mxstage table.fsmx td.on span{white-space:nowrap}
#mxstage table.fsmx td{padding:6px 4px}
body.fs-open{overflow:hidden}
"""

def controls(n_themes, n_vaggas):
    return (f'<div class="mxctl"><button type="button" id="mx-fs">⛶ Full screen</button><span>Click the table or “Full screen” '
            f'to see all {n_themes} threads across the {n_vaggas} vaggas at once, then zoom in to read the numbers.</span></div>')

def overlay(n_themes, n_vaggas):
    return (f'<div class="mxfs" id="mxfs" hidden role="dialog" aria-modal="true" aria-label="The threads, full screen">\n'
            f'    <div class="fsbar" role="toolbar" aria-label="Full-screen table controls"><b>The threads · {n_themes} themes × {n_vaggas} vaggas</b>'
            '<button type="button" id="mx-in" aria-label="Zoom in">+</button><button type="button" id="mx-out" aria-label="Zoom out">−</button>'
            '<button type="button" id="mx-fit">Fit</button><span class="tip">Scroll or pinch to zoom · drag to move · Esc to close</span>'
            '<button type="button" id="mx-close" class="close">✕ Close</button></div>\n'
            '    <div id="mxstage"></div>\n  </div>')

JS = r"""<script>
(function(){
  /* the threads table, full screen: a copy of the table, fitted to the screen, with zoom and drag */
  var wrap=document.getElementById("mx-wrap"),src=document.getElementById("mx"),ov=document.getElementById("mxfs"),
      stage=document.getElementById("mxstage"),btn=document.getElementById("mx-fs"),tb=null,s=1,x=0,y=0,open=false;
  function apply(){tb.style.transform="translate("+x+"px,"+y+"px) scale("+s+")";}
  function fit(){if(!tb)return;var r=stage.getBoundingClientRect(),w=tb.offsetWidth,h=tb.offsetHeight;
    s=Math.min((r.width-24)/w,(r.height-24)/h);x=(r.width-w*s)/2;y=Math.max(12,(r.height-h*s)/2);apply();}
  function zoom(f,cx,cy){var r=stage.getBoundingClientRect();if(cx==null){cx=r.left+r.width/2;cy=r.top+r.height/2;}
    var ns=Math.max(0.1,Math.min(4,s*f));f=ns/s;var px=cx-r.left,py=cy-r.top;x=px-(px-x)*f;y=py-(py-y)*f;s=ns;apply();}
  function show(){if(open)return;open=true;tb=src.cloneNode(true);tb.removeAttribute("id");tb.classList.add("fsmx");
    stage.innerHTML="";stage.appendChild(tb);ov.hidden=false;document.body.classList.add("fs-open");
    try{if(ov.requestFullscreen)ov.requestFullscreen().catch(function(){});}catch(e){}
    requestAnimationFrame(fit);setTimeout(fit,120);document.getElementById("mx-close").focus();}
  function hide(){if(!open)return;open=false;ov.hidden=true;document.body.classList.remove("fs-open");
    try{if(document.fullscreenElement)document.exitFullscreen();}catch(e){}stage.innerHTML="";tb=null;setTimeout(function(){btn.focus();},0);}
  btn.addEventListener("click",show);
  wrap.addEventListener("click",function(e){if(!e.target.closest("a"))show();});
  document.getElementById("mx-close").addEventListener("click",hide);
  document.getElementById("mx-in").addEventListener("click",function(){zoom(1.25);});
  document.getElementById("mx-out").addEventListener("click",function(){zoom(0.8);});
  document.getElementById("mx-fit").addEventListener("click",fit);
  document.addEventListener("keydown",function(e){if(!open)return;if(e.key==="Escape")hide();else if(e.key==="+"||e.key==="=")zoom(1.25);else if(e.key==="-")zoom(0.8);});
  document.addEventListener("fullscreenchange",function(){if(!document.fullscreenElement&&open)hide();else if(open)setTimeout(fit,80);});
  window.addEventListener("resize",function(){if(open)fit();});
  stage.addEventListener("wheel",function(e){e.preventDefault();zoom(e.deltaY>0?1/1.12:1.12,e.clientX,e.clientY);},{passive:false});
  var ptrs={},start=null,moved=false,pinch=null;
  stage.addEventListener("pointerdown",function(e){ptrs[e.pointerId]={x:e.clientX,y:e.clientY};var ids=Object.keys(ptrs);
    if(ids.length===1){start={x:e.clientX,y:e.clientY,ox:x,oy:y};moved=false;}
    else if(ids.length===2){var a=ptrs[ids[0]],b=ptrs[ids[1]];pinch={d:Math.hypot(a.x-b.x,a.y-b.y)};start=null;}});
  stage.addEventListener("pointermove",function(e){if(!ptrs[e.pointerId])return;ptrs[e.pointerId]={x:e.clientX,y:e.clientY};var ids=Object.keys(ptrs);
    if(ids.length===2&&pinch){var a=ptrs[ids[0]],b=ptrs[ids[1]],d=Math.hypot(a.x-b.x,a.y-b.y);if(d>0&&pinch.d>0){zoom(d/pinch.d,(a.x+b.x)/2,(a.y+b.y)/2);pinch.d=d;}moved=true;return;}
    if(!start)return;var dx=e.clientX-start.x,dy=e.clientY-start.y;if(!moved&&Math.hypot(dx,dy)<6)return;
    if(!moved){moved=true;stage.classList.add("drag");try{stage.setPointerCapture(e.pointerId);}catch(err){}}
    x=start.ox+dx;y=start.oy+dy;apply();});
  function up(e){delete ptrs[e.pointerId];if(Object.keys(ptrs).length<2)pinch=null;if(!Object.keys(ptrs).length){start=null;stage.classList.remove("drag");}}
  stage.addEventListener("pointerup",up);stage.addEventListener("pointercancel",up);
  /* a drag should not also follow a vagga link */
  stage.addEventListener("click",function(e){if(moved){e.preventDefault();e.stopPropagation();moved=false;}},true);
})();
</script>
"""

def add_to_page(path):
    """Add the view to a hand-made master map whose table is built by its own script (the Ones)."""
    t = open(path, encoding='utf-8').read()
    if 'id="mxfs"' in t:
        print(path, 'already has the full-screen view'); return
    # the numbers for the labels, from the page's own data: themes in T, vaggas in V
    T = t[t.index('var T=['):t.index('];', t.index('var T=['))]
    V = t[t.index('var V=['):t.index('];', t.index('var V=['))]
    nt, nv = len(re.findall(r'\{si:"', T)), len(re.findall(r'\{n:\d+', V))
    a = '<div class="mx-wrap"><table class="mx" id="mx">'
    assert t.count(a) == 1 and t.count('</style>') == 1 and t.count('</body>') == 1
    t = t.replace('</style>', CSS + '</style>')
    t = t.replace(a, controls(nt, nv) + '\n  <div class="mx-wrap" id="mx-wrap"><table class="mx" id="mx">')
    leg = re.search(r'(<div class="mx-wrap" id="mx-wrap">.*?</div>\n(?:  <p class="legend">.*?</p>\n)?)', t, re.S)
    t = t[:leg.end()] + '  ' + overlay(nt, nv) + '\n' + t[leg.end():]
    t = t.replace('</body>', JS + '</body>')
    open(path, 'w', encoding='utf-8').write(t)
    print(path, f'full-screen view added ({nt} themes × {nv} vaggas)')

if __name__ == '__main__':
    for p in sys.argv[1:]:
        add_to_page(p)
