"""HTML for the generated text of a page (data/<book>/vagga-<n>.json, written by tools/gen_text.py).

The sister sites' tools/render.py, for a book with one Sinhala translation. Every text is shown as its source gives
it: CST's Pāli in Sinhala script (tools/translit.py), each paragraph a paragraph, verse lines as lines (class "g"),
the edition's variant notes in brackets, and CST's own bold (the training rule and the words its word-analysis takes
up) shown bold; the Buddha Jayanthi Sinhala unchanged except that its **…** emphasis is shown bold, its {n} footnote
marks as superscripts and line breaks as line breaks (its empty entries, which hold nothing, are left out).
A rule's heading (CST's subhead, Buddha Jayanthi's Sinhala heading) opens its first paragraph in each pane as
<h4 class="sih">. tools/check_site.py reads the pages back and compares them with the sources.
Class names and anchors are the sister sites' (row #p<N>, panes pali / bjt, joinnote, sinote, vend).
"""
import html, re
from translit import translit
from cst_vin import B0, B1

def esc(s):
    return html.escape(s, quote=False)

def pali_html(text):
    return esc(translit(text)).replace(B0, '<b>').replace(B1, '</b>')

def bjt_html(text):
    s = esc(text.replace('\r\n', '\n').replace('$$', ''))     # "$$…$$": tipitaka.lk's editorial mark, not shown
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s, flags=re.S)
    s = re.sub(r'\{([^}]+)\}', r'<sup>\1</sup>', s)
    return s.replace('\n', '<br>')

def label_range(labs):
    labs = [l for l in labs if l]
    if not labs:
        return ''
    return labs[0] if len(labs) == 1 else f'{labs[0]}–{labs[-1]}'

BJT_LABEL = 'සිංහල · බුද්ධ ජයන්ති'

def pali_pane(row):
    out, multi = [], len(row['labels']) > 1
    for j, u in enumerate(row['cst']):
        first = True
        for t in u.get('over', []):          # a vagga's name CST gives as a heading above the first rule's
            out.append(f'<h4 class="sih">{pali_html(t)}</h4>')
        if u.get('title'):
            out.append(f'<h4 class="sih">{pali_html(u["title"])}</h4>')
        for k, st in enumerate(u['stanzas']):
            for i, (rend, t) in enumerate(st):
                mark = f'<span class="pl">{u["label"]}</span>' if (multi and first and u['label']) else ''
                first = False
                if rend.startswith('gatha'):
                    cls = ' class="g gs"' if (i == 0 and (k > 0 or j > 0)) else ' class="g"'
                else:
                    # 'subhead': a section's heading CST gives inside a paragraph's lines (the Pārājikapāḷi's
                    # "Vinītavatthuuddānagāthā" over its summary verse), shown centred as on the Khuddaka site
                    cls = ' class="ctr"' if rend in ('centre', 'subhead') else ''
                out.append(f'<p{cls}>{mark}{pali_html(t)}</p>')
    return '<div class="pane pali" lang="pi"><span class="lang">Pāli</span>' + ''.join(out) + '</div>'

def bjt_entries(entries):
    out = []
    for e in entries:
        if not e['text'].strip():
            continue
        cls = {'gatha': ' class="g"', 'centered': ' class="ctr"', 'heading': ' class="ctr"'}.get(e['type'], '')
        out.append(f'<p{cls}>{bjt_html(e["text"])}</p>')
    return out

def bjt_pane(row):
    out, notes = [], []
    for u in row['bjt']:
        for t in u.get('si_over', []):       # a heading Buddha Jayanthi gives straight before another (the khandhakas)
            out.append(f'<h4 class="sih">{bjt_html(t)}</h4>')
        if u.get('si_title'):
            out.append(f'<h4 class="sih">{bjt_html(u["si_title"])}</h4>')
        out += bjt_entries(u['si'])
        for f in u.get('si_title_notes', []) + u['si_notes']:
            if f not in notes:
                notes.append(f)
    out += [f'<p class="fn">{bjt_html(f)}</p>' for f in notes]
    if not row['bjt']:
        out.append('<p class="sinote">No text in this translation.</p>')
    return f'<div class="pane bjt"><span class="lang">{BJT_LABEL}</span>' + ''.join(out) + '</div>'

def notes_html(spec, row):
    out = []
    for l in row['labels']:
        for tr, txt in spec.get('notes', {}).get(l, {}).items():
            out.append(f'<p class="joinnote {tr}">{esc(txt)}</p>')
    return ''.join(out)

def row_id(row):
    return f'p{row["labels"][0]}' if row['labels'][0] else 'text'

def row_html(row, spec):
    labs = row['labels']
    if labs == ['']:
        gut, cls = '', 'row nonum'
    else:
        gut = (f'<a class="pn" href="#p{labs[0]}" aria-label="Paragraph {label_range(labs)}">{label_range(labs)}</a>'
               + ''.join(f'<span class="anc" id="p{l}"></span>' for l in labs[1:]))
        cls = 'row'
    if any(u.get('title') for u in row['cst']):
        cls += ' rule'          # the first paragraph of a training rule (a heading stands over it)
    notes = notes_html(spec, row)
    return (f'<div class="{cls}" id="{row_id(row)}">\n  <div class="gut">{gut}</div>\n  '
            + pali_pane(row) + '\n  ' + bjt_pane(row) + (('\n  ' + notes) if notes else '') + '\n</div>')

def text_html(data, spec, guides=None):
    """guides: {row id: html} put before that row (the study guide of the unit that begins there)."""
    guides = guides or {}
    out = []
    for r in data['rows']:
        if row_id(r) in guides:
            out.append(guides[row_id(r)])
        out.append(row_html(r, spec))
    e = data['end']
    out.append('<section class="vend" aria-label="End of the text">\n'
               '  <div class="pane pali" lang="pi"><span class="lang">Pāli</span>'
               + ''.join(f'<p>{pali_html(x)}</p>' for x in e['pali']) + '</div>\n'
               + f'  <div class="pane bjt"><span class="lang">{BJT_LABEL}</span>' + ''.join(bjt_entries(e['bjt']))
               + ''.join(f'<p class="fn">{bjt_html(f)}</p>' for f in e.get('bjt_notes', [])) + '</div>\n'
               + ('' if (e['pali'] or e['bjt']) else '  <p class="sinote">Neither text has a closing line here.</p>\n')
               + '</section>')
    return '\n'.join(out)
