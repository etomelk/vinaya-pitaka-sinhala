"""Fill quotation markers in page sources from sources.json, so no quote on a page is ever typed by hand.

In a page source write  <!--Q:KEY-->  (optionally <!--Q:KEY1,KEY2-->). This script replaces the marker
and anything up to its closing <!--/Q--> with the quotes (Sinhala-script Pāli 'disp' + 'cite'):
  <!--Q:DKA7--><blockquote class="q">…</blockquote><!--/Q-->
Running it again refreshes the quotes. Unknown keys stop the script.
  python3 tools/fill_quotes.py src/duka/*.html
"""
import json, re, sys, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = json.load(open(os.path.join(ROOT, 'sources.json'), encoding='utf-8'))
# the filled part may not run into the next marker, so a new bare marker never swallows its neighbour
PAT = re.compile(r'<!--Q:([A-Za-z0-9_,]+)-->(?:(?:(?!<!--Q:).)*?<!--/Q-->)?', re.S)

def render(keys):
    out = []
    for k in keys.split(','):
        if k not in SRC:
            sys.exit(f'unknown source key {k}')
        q = SRC[k]
        out.append(f'<blockquote class="q" data-src="{k}"><p>{html.escape(q["disp"], quote=False)}</p>'
                   f'<cite>{html.escape(q["cite"], quote=False)}</cite></blockquote>')
    return f'<!--Q:{keys}-->' + ''.join(out) + '<!--/Q-->'

for path in sys.argv[1:]:
    t = open(path, encoding='utf-8').read()
    n = len(PAT.findall(t))
    t2 = PAT.sub(lambda m: render(m.group(1)), t)
    open(path, 'w', encoding='utf-8').write(t2)
    print(path, n, 'quote blocks')
