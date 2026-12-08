"""The Bhikkhunīvibhaṅga's master map (tools/gen_maps.py calls master): the rules of the pages built so far, one by
one, as CST gives them. Everything is computed from the page data; what was read by hand is asserted.

Per rule: CST's heading, its § range and words; the name the rule gives the offender (the last word of the rule
before its closing "ti"); who the occasion names (read, asserted to stand in the rule's first paragraph); the simile of its "Pārājikā hotīti" explanation (the words between "seyyathāpi
nāma" and "evameva", copied). Then the parts every rule has, asserted in each: the opening "Tena samayena buddho
bhagavā sāvatthiyaṃ viharati", the handing down "bhikkhuniyo imaṃ sikkhāpadaṃ uddisantu", "Ayampīti purimāyo upādāya
vuccati", the non-offences "Anāpatti" and the closing line "… samattaṃ".
"""
import re
from translit import translit as T
import cst_vin

# (page, rule's first §): the persons the occasion turns on (our choice among those its first paragraph names;
# each asserted to stand there in this form), read 2026-12-07
WHO = {(1, '656'): ['sundarīnandā', 'sāḷho migāranattā'], (1, '664'): ['thullanandā', 'sundarīnandā'],
       (1, '668'): ['thullanandā', 'ariṭṭhaṃ bhikkhuṃ'], (1, '674'): ['chabbaggiyā bhikkhuniyo']}
FRAME = [('The occasion opens at Sāvatthī', 'Tena samayena buddho bhagavā sāvatthiyaṃ viharati'),
         ('The rule is handed down for recitation', 'bhikkhuniyo imaṃ sikkhāpadaṃ uddisantu'),
         ('“This one too” is said with reference to the earlier ones', 'Ayampīti purimāyo upādāya vuccati'),
         ('What is no offence', 'Anāpatti'),
         ('The rule’s own closing line', 'samattaṃ')]
CSS = """
table.kt{border-collapse:collapse;width:100%;background:var(--surface);border:1px solid var(--rule);font-family:var(--f-latin);font-size:16px}
table.kt th,table.kt td{padding:8px 12px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}
table.kt td.n{font-variant-numeric:tabular-nums;white-space:nowrap}
table.kt a{color:var(--accent);text-decoration:none;font-family:var(--f-si);font-size:18px} table.kt a:hover{text-decoration:underline}
table.kt .pa{display:block;font-family:var(--f-si);font-size:14px;color:var(--faint)}
table.kt .rf{font-family:var(--f-si)}
table.kt{min-width:0}
.tw{overflow-x:auto}
@media (max-width:640px){table.kt th,table.kt td{padding:8px 6px;overflow-wrap:anywhere}}
"""
NOTE = re.compile(r'\s*\((?:[^()]|\([^()]*\))*\)')

def rules_of(s):
    """[{first, last, title, text (notes and bold marks dropped), paras: {label: text}}] for a page."""
    out = []
    for r in s['data']['rows']:
        for u in r['cst']:
            t = NOTE.sub('', cst_vin.plain(' '.join(x for st in u['stanzas'] for _, x in st)))
            if u.get('title'):
                out.append({'first': u['label'], 'title': u['title'], 'paras': {}})
            out[-1]['paras'][u['label']] = t; out[-1]['last'] = u['label']
    for x in out:
        x['text'] = ' '.join(x['paras'].values())
    return out

def master(book, SU, G):
    from books import BOOKS
    cfg = BOOKS[book]
    esc = G.esc
    rows, frows, nrules = [], [], 0
    frame_ok = {k: 0 for k, _ in FRAME}
    for s in SU:
        for x in rules_of(s):
            nrules += 1
            who = WHO[(s['mn'], x['first'])]
            for w in who:
                assert w in x['paras'][x['first']], (s['mn'], x['first'], w)
            m = re.search(r'ayampi pārājikā hoti asaṃvāsā (\S+?)’’ti', x['text'])
            assert m, (s['mn'], x['first'])
            sim = re.search(r'Pārājikā hotīti seyyathāpi nāma (.*?),? evameva', x['text'])
            assert sim, (s['mn'], x['first'])
            for k, pat in FRAME:
                assert pat in x['text'], (s['mn'], x['first'], pat)
                frame_ok[k] += 1
            words = sum(cst_vin.words(t) for t in x['paras'].values())
            rows.append(f'<tr><td class="n">{s["mn"]}</td><td><a href="{s["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a>'
                        f'<span class="pa">{esc(x["title"])}</span></td><td class="n">§{x["first"]}–{x["last"]}</td>'
                        f'<td class="n">{words:,}</td><td><span class="rf" lang="pi">{esc(T(m.group(1)))}</span></td>'
                        f'<td><span class="rf" lang="pi">{esc(T(", ".join(who)))}</span></td>'
                        f'<td><span class="rf" lang="pi">{esc(T(sim.group(1)))}</span></td></tr>')
    for k, pat in FRAME:
        frows.append(f'<tr><td>{esc(k)}</td><td><span class="rf" lang="pi">{esc(T(pat))}</span></td>'
                     f'<td class="n">{frame_ok[k]} of {nrules}</td></tr>')
    # the closing formula's own count against the rules on the page
    closing = []
    for s in SU:
        end = ' '.join(s['data']['end']['pali'])
        m = re.search(r'Uddiṭṭhā kho, ayyāyo, (\S+(?: \S+){1,3}?) dhammā', end)
        if m:
            closing.append(f'<tr><td class="n">{s["mn"]}</td><td><a href="{s["href"]}">{esc(s["si"])}</a></td>'
                           f'<td><span class="rf" lang="pi">{esc(T(m.group(0)))}</span></td>'
                           f'<td class="n">{len(rules_of(s))}</td></tr>')
    h = G.head(f'{cfg["pa"]} · master map', f'Master map of the {cfg["pa"]} (Vinaya Piṭaka): its training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them.', CSS)
    body = f'''<body>
{G.bar(book, 'master-map.html')}<div class="page">
<div class="col">
<header class="top">
  {G.FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Master map</span></div>
  <h1>{cfg["si"]}</h1>
  <p class="note">The book at a glance: its training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them. Every number is counted from the edition and every Pāli word is checked against it by script.{G.scope(cfg, SU)}</p>
</header>

<section aria-labelledby="t-title"><h2 id="t-title">The rules</h2>
<p class="note">Words are counted from the edition’s text. “Named” is the name the rule itself gives the offender, its last word. “Occasion” gives the persons the occasion turns on, in the forms the rule’s first paragraph has them; it may name others too (our choice). The simile is the one in the rule’s explanation of “pārājikā hoti”.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Rule</th><th scope="col">CST</th><th scope="col">Words</th><th scope="col">Named</th><th scope="col">Occasion</th><th scope="col">Simile</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div></section>

<section aria-labelledby="f-title"><h2 id="f-title">What every rule has</h2>
<p class="note">Five parts, each found by its own words in the text of every rule.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Part</th><th scope="col">Its words</th><th scope="col">Rules</th></tr></thead>
<tbody>{"".join(frows)}</tbody></table></div></section>
{f"""
<section aria-labelledby="c-title"><h2 id="c-title">The closing formula’s count</h2>
<p class="note">Where a chapter closes with a recitation formula that states a number of rules, the formula stands here beside the number of rules the chapter itself sets out under its own headings. Where the two differ, the page’s notes say what the commentary makes of it.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Chapter</th><th scope="col">The formula</th><th scope="col">Rules set out</th></tr></thead>
<tbody>{"".join(closing)}</tbody></table></div></section>""" if closing else ""}
</div>
{G.THIN}
<footer>{cfg["si"]} · master map</footer>
</div>
</body>
</html>
'''
    import os
    open(os.path.join(G.ROOT, 'site', book, 'master-map.html'), 'w', encoding='utf-8').write(h + body)
