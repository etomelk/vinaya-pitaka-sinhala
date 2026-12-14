"""Write the text data of a page: data/<book>/vagga-<n>.json.

  python3 tools/gen_text.py <book> [n…] --bjt=<tipitaka.lk>/public/static/text      needs CST_ROMN (tools/setup.sh)

A row is one numbered paragraph of CST (tools/cst_vin.py) with the Buddha Jayanthi units that cover the same text
(tools/bjt_vin.py, lined up by tools/align_vin.py; what was read by hand in tools/tr_spec.py). The data has the shape
of the sister sites' (rows with 'labels', 'cst', 'bjt'; 'end'; 'report'), without de Zoysa, who did not translate the
Vinaya. It stops unless every CST paragraph and every Buddha Jayanthi unit is used exactly once, in order, and unless
every row the aligner flags (likeness below 0.8, or an opening or ending below 0.6) is listed in tr_spec 'read'.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import BOOKS
from tr_spec import SPEC
import cst_vin, bjt_vin, align_vin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def edges(ch, bt, us, labs):
    """Likeness of a row's first 40 and last 40 letters in the two Pāli texts."""
    unit = {u['label']: u for u in ch['units']}
    c = ''.join(align_vin.cst_text(unit[l]) for l in labs)
    b = ''.join(align_vin._full(bt['units'][k]) for k in us)
    H = align_vin.H
    if ch.get('khandhaka') and us:
        # a khandhaka page (the Cūḷavagga, 2026-12-09): Buddha Jayanthi's headings, centred entries, open their rows
        # (align_vin.prose_align moves them there) while CST's heading is the unit's title, not part of its text: such
        # leading entries are left out of the opening's comparison
        k = 0
        while k < len(us) - 1 and align_vin.is_head(bt['units'][us[k]]):
            k += 1
        b0 = ''.join(align_vin._full(bt['units'][x]) for x in us[k:])
        return round(align_vin.ratio(b0[:H], c[:H]), 2), round(align_vin.ratio(b[-H:], c[-H:]), 2)
    return round(align_vin.ratio(b[:H], c[:H]), 2), round(align_vin.ratio(b[-H:], c[-H:]), 2)

def generate(book, n, bjt_dir):
    cfg = BOOKS[book]
    ch, bt = cst_vin.page(book, n), bjt_vin.page(bjt_dir, book, n)
    spec = SPEC.get((book, n), {})
    labels = [u['label'] for u in ch['units']]
    groups = align_vin.page_align(ch, bt, spec.get('bjt_groups'), spec.get('bjt_patch'), True, spec.get('bjt_shift'), spec.get('bjt_split'))
    if [l for us, labs, r in groups for l in labs] != labels:
        sys.exit(f'{book} {n}: the BJT groups do not cover CST\'s paragraphs once each')
    if [u for us, labs, r in groups for u in us] != list(range(len(bt['units']))):
        sys.exit(f'{book} {n}: the BJT groups do not use every BJT unit once, in order')
    rows = [{'labels': list(labs), 'bjt': list(us), 'likeness': [r]} for us, labs, r in groups]
    for join in spec.get('bjt_join', []):
        ks = [k for k, r in enumerate(rows) if set(r['labels']) & set(join)]
        if not ks or ks != list(range(ks[0], ks[-1] + 1)):
            sys.exit(f'{book} {n}: bjt_join {join} not in consecutive rows')
        rows[ks[0]:ks[-1] + 1] = [{'labels': [l for k in ks for l in rows[k]['labels']],
                                   'bjt': [u for k in ks for u in rows[k]['bjt']],
                                   'likeness': [x for k in ks for x in rows[k]['likeness']]}]
    unit = {u['label']: u for u in ch['units']}
    out_rows, low = [], []
    for r in rows:
        e = edges(ch, bt, r['bjt'], r['labels'])
        if min(r['likeness']) < 0.8 or min(e) < 0.6:
            low.append([r['labels'], r['likeness'], list(e)])
        out_rows.append({
            'labels': r['labels'], 'likeness': r['likeness'], 'edges': list(e),
            'cst': [dict({'label': l, 'stanzas': cst_vin.stanzas(unit[l]), 'pts': unit[l]['pts']},
                         **({'title': unit[l]['title']} if 'title' in unit[l] else {}),
                         **({'over': unit[l]['over']} if 'over' in unit[l] else {})) for l in r['labels']],
            'apz': [],
            'bjt': [dict({'n': bt['units'][x]['n'],
                          'pali': [{'type': e['type'], 'text': e['text']} for e in bt['units'][x]['pali']],
                          'si': [{'type': e['type'], 'text': e['text']} for e in bt['units'][x]['si']],
                          'si_notes': bt['units'][x]['si_notes']},
                         **({k: bt['units'][x][k] for k in ('pali_title', 'si_title', 'si_title_notes', 'pali_over', 'si_over')
                             if k in bt['units'][x]}
                            if 'si_title' in bt['units'][x] else {})) for x in r['bjt']]})
    unread = [x for x in low if not all(l in spec.get('read', {}) for l in x[0])]
    if unread:
        sys.exit(f'{book} {n}: rows flagged by the aligner and not yet read in both Pāli texts (tr_spec "read"): {unread}')
    data = {'book': book, 'n': n, 'cst': cfg['cst'], 'cst_head': ch['head'], 'name': ch['name'], 'labels': labels,
            'plk_file': None, 'bjt_file': bt['file'], 'bjt_pali_title': bt['pali_title'], 'bjt_si_title': bt['si_title'],
            'bjt_page': bt['page'],
            **({'cst_group': ch['group'], 'bjt_group_si': bt['group_si']} if 'group' in ch else {}),
            **({k: ch[k] for k in ('khandhaka', 'part', 'heads', 'titles') if k in ch}), 'rows': out_rows,
            'end': {'pali': [t for _, t in ch['close']], 'apz': [],
                    'bjt': [{'type': e['type'], 'text': e['text']} for e in bt['end']['si']],
                    'bjt_notes': [f for e in bt['end']['si'] for f in e['notes']]},
            'report': {'joined': [r['labels'] for r in out_rows if len(r['labels']) > 1], 'low': low}}
    os.makedirs(os.path.join(ROOT, 'data', book), exist_ok=True)
    out = os.path.join(ROOT, 'data', book, f'{cfg["page"]}-{n}.json')
    json.dump(data, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{book} {n} {ch["name"]}: {len(labels)} CST paragraphs in {len(out_rows)} rows, {len(bt["units"])} BJT units; '
          f'joined {data["report"]["joined"]}; flagged {low}; lowest likeness {min(x for r in out_rows for x in r["likeness"])}, '
          f'lowest edge {min(x for r in out_rows for x in r["edges"])}')
    return data

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    bjt = next(a[6:] for a in sys.argv if a.startswith('--bjt='))
    for n in ([int(x) for x in args[1:]] or BOOKS[args[0]]['built']):
        generate(args[0], n, bjt)
