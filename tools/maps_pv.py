"""The master map of the Parivāra (tools/gen_maps.py calls master), the note of its mind map (mind_note) and what its
mind map's shared headings are (check_shared). Written 2026-12-14 (autopilot) on the pattern of tools/maps_mv.py.

Everything is computed from the page data (data/pv/vagga-<n>.json, CST's text as the pages show it) and the study
guides' part names (data/divisions/pv.json); every count the map's sentences state and every Pāli word a table is built
on is asserted here (EXPECT), so a change in the sources stops the script instead of changing the map silently.

The tables:
- the pages: the chapter (the Soḷasamahāvāra's three parts), §, the edition's headings before a numbered paragraph,
  guides, words;
- the Soḷasamahāvāra's sixteen sections, in each vibhaṅga eight vāras and eight paccayavāras, found by their centred
  closing lines "<name>vāro niṭṭhito <ordinal>." (the bhikkhus' first by "Mahāvibhaṅge katthapaññattivāro
  niṭṭhito." in page 1's closing block), each name and ordinal asserted in order;
- where the rules were laid down: the answers "Kattha paññattanti? <place> paññattaṃ." of the two
  Katthapaññattivāras (pages 1 and 3) counted by place, beside the numbers the verses of the Gāthāsaṅgaṇika state
  (page 9 §335, STATED: the lines read by hand, the values of the numerals ours, their sum asserted against the
  verse's own total); the two are not set against each other;
- how each chapter closes: the closing lines of each page's closing block ("… niṭṭhito/niṭṭhitā/niṭṭhitaṃ", as
  printed, variant notes left out), the lines heading a summary verse ("Tassuddānaṃ –", "Tesaṃ vaggānaṃ uddānaṃ")
  among the page's centred lines and in its closing block, and the centred lines closing a section inside it;
- the study guides one by one, with the heading each begins under.
"""
import re, os
from collections import Counter
from translit import translit as T
import cst_vin, bd_vin, build_site
from maps_bhi import NOTE, CSS

ORD = ['paṭhamo', 'dutiyo', 'tatiyo', 'catuttho', 'pañcamo', 'chaṭṭho', 'sattamo', 'aṭṭhamo']
# the eight vāras as the closing lines name them, in order (the bhikkhus' fourth "Saṅgahita-", the bhikkhunīs' "Saṅgaha-")
VARA = ['Katthapaññatti', 'Katāpatti', 'Vipatti', 'Saṅgah', 'Samuṭṭhāna', 'Adhikaraṇa', 'Samatha', 'Samuccaya']
VARA_END = re.compile(r'^(\w+?)vāro niṭṭhito (\w+)\.$')
ANSWER = re.compile(r'[Kk]attha paññatt(?:anti|oti)[?.] (\S+) paññatt(?:aṃ|o)\.')   # pārājikaṃ … paññattaṃ, saṅghādiseso … paññatto
# the two Katthapaññattivāras: page 1 whole, page 3 §201–227 (§247–248, the paccaya one, left out)
KPV = {1: (1, 156), 3: (201, 227)}
# page 9 §335, read by hand: (the place as the answers name it, the verse's words, the value we read)
STATED = [('Vesāliyaṃ', 'Dasa vesāliyaṃ paññattā', 10),
          ('Rājagahe', 'ekavīsa rājagahe katā', 21),
          ('Sāvatthiyaṃ', 'Chaūna tīṇisatāni, sabbe sāvatthiyaṃ katā', 294),
          ('Āḷaviyaṃ', 'Cha āḷaviyaṃ paññattā', 6),
          ('Kosambiyaṃ', 'aṭṭha kosambiyaṃ katā', 8),
          ('Sakkesu', 'Aṭṭha sakkesu vuccanti', 8),
          ('Bhaggesu', 'tayo bhaggesu paññattā', 3)]
STATED_TOTAL = ('Aḍḍhuḍḍhasatāni te honti', 350)
PLACE_EN = {'Vesāliyaṃ': 'at Vesālī', 'Rājagahe': 'at Rājagaha', 'Sāvatthiyaṃ': 'at Sāvatthī', 'Āḷaviyaṃ': 'at Āḷavī',
            'Kosambiyaṃ': 'at Kosambī', 'Sakkesu': 'among the Sakyans', 'Bhaggesu': 'among the Bhaggas'}
UDDANA = re.compile(r'(?:[Tt]assuddānaṃ|vaggānaṃ uddānaṃ|vaggānamuddānaṃ)\s*–?$')
CLOSE = re.compile(r'\b(?:niṭṭhit|samatt)\w*\b|vaggo \w+\.$')

# the counts the map's sentences and tables state, read on 2026-12-14; a change in the sources stops the script here
EXPECT = {
    'guides': 103,
    'guides_per_page': [15, 11, 17, 1, 13, 1, 8, 1, 2, 4, 1, 1, 1, 4, 3, 12, 2, 2, 1, 3],
    'heads_per_page': [23, 38, 42, 14, 22, 0, 11, 3, 5, 10, 1, 2, 1, 7, 6, 14, 3, 5, 3, 5],
    'answers': {1: {'Sāvatthiyaṃ': 111, 'Rājagahe': 17, 'Vesāliyaṃ': 9, 'Sakkesu': 6, 'Kosambiyaṃ': 8,
                    'Āḷaviyaṃ': 6, 'Bhaggesu': 3},
                3: {'Sāvatthiyaṃ': 122, 'Rājagahe': 4, 'Sakkesu': 2, 'Vesāliyaṃ': 1}},
    'unanswered': {1: 3, 3: 2},      # the opening question of each kaṇḍa written in full, with no answer
    'chapters': 18,
    'vara_at': {'bhikkhu': ['end', '181', '182', '183', '184', '185', '186', '187'],
                'bhikkhu_paccaya': ['192', '194', '195', '196', '197', '198', '199', '200'],
                'bhikkhuni': ['227', '240', '241', '242', '243', '244', '245', '246'],
                'bhikkhuni_paccaya': ['248', '250', '251', '252', '253', '254', '255', '256']},
    'uddana': [9, 1, 6, 0, 3, 1, 12, 1, 1, 1, 0, 1, 1, 1, 1, 15, 1, 0, 1, 1],
    'secend': [26, 41, 46, 13, 23, 0, 11, 2, 0, 0, 0, 0, 0, 0, 0, 14, 3, 0, 0, 4],
}

def plain_head(t):
    return re.sub(r'^\s*[\d-]+\s*\.\s*', '', NOTE.sub('', t)).strip()

def survey(SU):
    E = EXPECT
    P = []
    for s in SU:
        d = s['data']
        units = [u for r in d['rows'] for u in r['cst']]
        paras = {u['label']: NOTE.sub('', cst_vin.plain(' '.join(x for st in u['stanzas'] for _, x in st))) for u in units}
        heads = [(u['label'], u['title']) for u in units if u.get('title')]
        centre = [(u['label'], NOTE.sub('', l).strip()) for u in units for st in u['stanzas'] for k, l in st if k == 'centre']
        si, pa, kanda = build_site.names(d['book'], s['mn'])
        G = bd_vin.units(d)
        for g in G:                                    # the heading a guide begins under (None: the page's own name)
            k = [u['label'] for u in units].index(g['labels'][0])
            cu = next((x for x in reversed(units[:k + 1]) if x.get('title')), None)
            g['head'] = cu['title'] if cu else None
            g['words'] = sum(cst_vin.words(paras[l]) for l in g['labels'])
        end = [NOTE.sub('', l).strip() for l in d['end']['pali']]
        P.append(dict(s=s, mn=s['mn'], href=s['href'], si=si, pa=pa, d=d, units=units, paras=paras, heads=heads,
                      centre=centre, G=G, words=sum(cst_vin.words(v) for v in paras.values()),
                      text=' '.join(paras.values()), end=end))
    assert len(P) == 20
    assert [len(p['G']) for p in P] == E['guides_per_page'], [len(p['G']) for p in P]
    assert sum(len(p['G']) for p in P) == E['guides']
    assert [len(p['heads']) for p in P] == E['heads_per_page'], [len(p['heads']) for p in P]
    assert all(g['head'] is not None for p in P for g in p['G'] if p['mn'] != 6) and P[5]['heads'] == []
    # ---- the sixteen sections of each vibhaṅga
    V = {}
    seq = [(p['mn'], lab, l) for p in P[:3] for lab, l in p['centre'] if VARA_END.match(l)]
    assert all(VARA_END.match(l).group(1).lower().startswith(tuple(v.lower() for v in VARA)) for _, _, l in seq)
    first = 'Mahāvibhaṅge katthapaññattivāro niṭṭhito.'
    assert first in P[0]['end'] and not any(VARA_END.match(l) for _, l in P[0]['centre'])
    b = [(1, 'end', first)] + [x for x in seq if x[0] == 2]
    n = [x for x in seq if x[0] == 3]
    assert len(b) == 16 and len(n) == 16, (len(b), len(n))
    for key, xs in [('bhikkhu', b[:8]), ('bhikkhu_paccaya', b[8:]), ('bhikkhuni', n[:8]), ('bhikkhuni_paccaya', n[8:])]:
        assert [lab for _, lab, _ in xs] == E['vara_at'][key], (key, [lab for _, lab, _ in xs])
        for i, (pg, lab, l) in enumerate(xs):
            if lab == 'end':
                continue
            m = VARA_END.match(l)
            assert m.group(1).startswith(VARA[i]) and m.group(2) == ORD[i], (key, l)
        V[key] = xs
    assert 'Ime aṭṭha vārā sajjhāyamaggena likhitā.' in [l for lab, l in P[1]['centre'] if lab == '187']
    assert P[1]['end'] == ['Aṭṭhapaccayavārā niṭṭhitā.', 'Mahāvibhaṅge soḷasamahāvārā niṭṭhitā.',
                           'Bhikkhuvibhaṅgamahāvāro niṭṭhito.']
    assert P[2]['end'] == ['Aṭṭha paccayavārā niṭṭhitā.', 'Bhikkhunīvibhaṅge soḷasa mahāvārā niṭṭhitā.']
    # ---- where the rules were laid down
    A = {}
    for p in (P[0], P[2]):
        lo, hi = KPV[p['mn']]
        t = ' '.join(v for k, v in p['paras'].items() if lo <= int(k) <= hi)
        c = Counter(ANSWER.findall(t))
        assert dict(c) == E['answers'][p['mn']], (p['mn'], dict(c))
        # every "kattha paññatt…" is answered but the questions that open a kaṇḍa, written out in full
        assert len(re.findall(r'[Kk]attha paññatt', t)) - sum(c.values()) == E['unanswered'][p['mn']], p['mn']
        A[p['mn']] = c
    assert '248' in P[2]['paras'] and 'kattha paññatt' in P[2]['paras']['248']      # the paccaya vāra, not counted
    t335 = ' '.join(NOTE.sub('', l) for st in next(u for u in P[8]['units'] if u['label'] == '335')['stanzas'] for _, l in st)
    for place, words, _ in STATED + [(None, STATED_TOTAL[0], None)]:
        assert words in t335, words
    # the two stanzas that give the numbers, each once (the Sāvatthī line stands three times in §335)
    assert t335.count('Dasa vesāliyaṃ paññattā, ekavīsa rājagahe katā; Chaūna tīṇisatāni, sabbe sāvatthiyaṃ katā.') == 1
    assert t335.count('Cha āḷaviyaṃ paññattā, aṭṭha kosambiyaṃ katā; Aṭṭha sakkesu vuccanti, tayo bhaggesu paññattā.') == 1
    assert sum(v for _, _, v in STATED) == STATED_TOTAL[1]
    assert 'Dvīsu vinayesu ye paññattā; Uddesaṃ āgacchanti uposathesu;' in t335
    # the verse's own tally of the rules not laid down at Sāvatthī: fifty-six in six cities
    assert 'Dve gārayhā tayo sekkhā, chappaññāsa sikkhāpadā; Chasu nagaresu paññattā' in t335
    assert sum(v for x, _, v in STATED if x != 'Sāvatthiyaṃ') == 56 and 56 + 294 == STATED_TOTAL[1]
    assert set(PLACE_EN) == {x for x, _, _ in STATED} and set().union(*A.values()) <= set(PLACE_EN)
    # ---- how each chapter closes
    for p in P:
        p['closing'] = [l for l in p['end'] if CLOSE.search(l)]
        p['uddana'] = sum(1 for l in [l for _, l in p['centre']] + p['end'] if UDDANA.search(l))
        p['secend'] = [(lab, l) for lab, l in p['centre'] if CLOSE.search(l)]
    assert [p['uddana'] for p in P] == E['uddana'], [p['uddana'] for p in P]
    assert [len(p['secend']) for p in P] == E['secend'], [len(p['secend']) for p in P]
    assert all(p['closing'] for p in P)
    assert P[19]['closing'][-2:] == ['Parivāro niṭṭhito.', 'Parivārapāḷi niṭṭhitā.']
    assert P[7]['closing'][0] == 'Mahāvaggo niṭṭhito.' and P[7]['end'][2].startswith('Paṭhamaṃ aṭṭhapucchāyaṃ')
    return dict(P=P, V=V, A=A)

def check_shared(heads, shared, G):
    """The mind map's headings on two pages or more: names of the Vibhaṅgas' kaṇḍas and vaggas and one vāra's name,
    under which the Soḷasamahāvāra asks its questions again in its sections (pages 1–3); each stands over its own
    section's text, so no lines are drawn between them."""
    want = {'Acelakavaggo': [1, 2], 'Kathinavaggo': [1, 2], 'Musāvādavaggo': [1, 2], 'Pārājikakaṇḍaṃ': [1, 2, 3],
            'Pāṭidesanīyakaṇḍaṃ': [1, 2, 3], 'Saṅghādisesakaṇḍaṃ': [1, 3], 'Vipattivāro': [2, 3]}
    got = {h: sorted(heads[h]) for h in shared}
    assert got == want, got

def mind_note(B, n_leaves, shared, G):
    G_word = build_site.word
    """The mind map's opening note; its numbers are the map's own."""
    assert len(B) == 20 and n_leaves == EXPECT['guides']
    assert [len(b['L']) for b in B] == EXPECT['guides_per_page']
    return (f'The twenty pages of the Parivāra branch out from the centre: its chapters, a page each, but the '
            f'Soḷasamahāvāra, which is divided at its own titles into three pages (1–3). A leaf stands for each of '
            f'the book’s {n_leaves} study guides, parts divided mostly at the edition’s own headings (a few long passages '
            f'under one heading in two). A leaf gives the '
            f'heading the guide begins under, as the edition gives it but without its number and its variant notes '
            f'(the page’s own name where the page has no heading), then the English name its guide gives it and the '
            f'paragraphs it covers (§), and it opens the guide. {G_word(len(shared)).capitalize()} of the headings the leaves give stand '
            f'on two pages or more, all within pages 1–3: names of the Vibhaṅgas’ kaṇḍas and vaggas, which the '
            f'Soḷasamahāvāra goes through again in its sections, and one section’s name, Vipattivāro, used for both '
            f'Vibhaṅgas (pages 2 and 3); each stands over its own section’s text, so '
            f'the map draws no lines between leaves. The master map '
            f'lists every guide in its table of the guides one by one.')

def master(book, SU, G):
    from books import BOOKS
    cfg = BOOKS[book]
    esc = G.esc
    assert len(SU) == cfg['pages'], 'the master map is written for the whole book'
    D = survey(SU)
    P = D['P']
    def rf(pa): return f'<span class="rf" lang="pi">{esc(T(pa))}</span>'
    def ulink(p, lab): return f'<a class="num" href="{p["href"]}#p{lab}">{p["mn"]} §{lab}</a>'
    nwords = sum(p['words'] for p in P)
    ng = sum(len(p['G']) for p in P)
    nh = sum(len(p['heads']) for p in P)
    # ---- the pages
    prow = []
    for p in P:
        labs = list(p['paras'])
        part = p['d'].get('part')
        prow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a><span class="pa">{esc(p["pa"])}</span>'
                    f'<span class="sm">{esc(p["s"]["content"]["title_en"])}</span></td>'
                    f'<td class="n">{f"{part[0]} of {part[1]}" if part else "—"}</td>'
                    f'<td class="n">§{G.frange(labs[0], labs[-1])}</td>'
                    f'<td class="n">{len(p["heads"])}</td>'
                    f'<td class="n">{len(p["G"])}</td><td class="n">{p["words"]:,}</td></tr>')
    # ---- the sixteen sections
    def vcell(x):
        pg, lab, l = x
        p = P[pg - 1]
        if lab == 'end':
            return f'{rf(l)}<span class="sm">the closing block after {ulink(p, list(p["paras"])[-1])}</span>'
        return f'{rf(l)}<span class="sm">{ulink(p, lab)}</span>'
    vrow = []
    for i in range(8):
        vrow.append(f'<tr><td class="n">{i + 1}</td>' + ''.join(f'<td>{vcell(D["V"][k][i])}</td>' for k in
                    ('bhikkhu', 'bhikkhu_paccaya', 'bhikkhuni', 'bhikkhuni_paccaya')) + '</tr>')
    # ---- where the rules were laid down
    arow = []
    for place, words, val in STATED:
        cells = ''.join(f'<td class="n">{D["A"][mn].get(place, 0) or "—"}</td>' for mn in (1, 3))
        arow.append(f'<tr><td>{rf(place)}<span class="sm">{esc(PLACE_EN[place])}</span></td>{cells}'
                    f'<td>{rf(words)}<span class="sm">{val}</span></td></tr>')
    arow.append(f'<tr class="pg"><td>All</td>' + ''.join(f'<td class="n">{sum(D["A"][mn].values())}</td>' for mn in (1, 3))
                + f'<td>{rf(STATED_TOTAL[0])}<span class="sm">{STATED_TOTAL[1]}</span></td></tr>')
    # ---- how each chapter closes
    krow = []
    for p in P:
        cl = '<br>'.join(rf(l) for l in p['closing']) or '—'
        krow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a></td>'
                    f'<td>{cl}</td><td class="n">{p["uddana"] or "—"}</td><td class="n">{len(p["secend"]) or "—"}</td></tr>')
    # ---- the guides one by one
    grow, last = [], None
    for p in P:
        for g in p['G']:
            hd = plain_head(g['head']) if g['head'] else re.sub(r'^\d+\. ', '', p['d']['cst_head'])
            grow.append(f'<tr{" class=pg" if p["mn"] != last else ""}><td class="n">{p["mn"]}</td>'
                        f'<td><a href="{p["href"]}#p{g["labels"][0]}">{esc(T(hd))}</a><span class="pa">{esc(hd)}</span></td>'
                        f'<td><a class="en" href="{p["href"]}#bd-{g["id"]}">{esc(g["name"] or p["s"]["content"]["title_en"])}</a></td>'
                        f'<td class="n">§{G.frange(g["labels"][0], g["labels"][-1])}</td><td class="n">{g["words"]:,}</td></tr>')
            last = p['mn']
    tiles = ''.join(f'<div class="tile"><b>{v}</b><span>{esc(k)}</span></div>' for v, k in
                    [(EXPECT['chapters'], 'chapters'), (len(P), 'pages'), (nh, 'headings'), (ng, 'study guides'),
                     (f'{nwords:,}', 'words of Pāli in the numbered rows')])
    P1, P2, P3, P8, P9, P20 = P[0], P[1], P[2], P[7], P[8], P[19]
    assert len(P) - 2 == EXPECT['chapters'] and sum(1 for p in P if p['d'].get('part')) == 3
    none = [p['mn'] for p in P if not p['secend']]
    only = [p['mn'] for p in P if p['end'] == p['closing'] and len(p['end']) == 1]
    assert none == [6, 9, 10, 11, 12, 13, 14, 15, 18, 19] and only == [11, 18], (none, only)
    assert P[3]['end'][-1] == P[3]['closing'][0] and len(P[3]['end']) == 4
    assert 'Bhikkhūnaṃ soḷasa ete, bhikkhunīnañca soḷasa.' in P8['end'] and 'mahāvaggassa saṅgahoti.' in P8['end'][5]
    a1, a3 = sum(D['A'][1].values()), sum(D['A'][3].values())
    h = G.head(f'{cfg["pa"]} · master map', f'Master map of the {cfg["pa"]} (Vinaya Piṭaka): its chapters, the sixteen sections, where the rules were laid down, and its study guides, as the Chaṭṭha Saṅgāyana edition gives them.', CSS)
    body = f'''<body>
{G.bar(book, 'master-map.html')}<div class="page">
<div class="col">
<header class="top">
  {G.FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Master map</span></div>
  <h1>{cfg["si"]}</h1>
  <p class="note">The Parivāra at a glance: its pages, the sixteen sections in which it goes through each of the two Vibhaṅgas, where it says the rules were laid down, how each chapter closes, and the study guides one by one, as the Chaṭṭha Saṅgāyana edition gives them. Every number is counted from the edition’s text as the pages show it, and every Pāli word is checked against it by script. The values of the Pāli numerals and the English are ours.</p>
</header>
<div class="tiles">{tiles}</div>

<section aria-labelledby="p-title"><h2 id="p-title">The twenty pages</h2>
<p class="note">A chapter a page, but the Soḷasamahāvāra (the first chapter), which is divided at its own titles into three pages (1–3): the bhikkhus’ Katthapaññattivāra, the bhikkhus’ other seven vāras with the eight paccayavāras, and the bhikkhunīs’ sixteen. “Headings” counts the headings the edition sets before a numbered paragraph on the page; “Guides” the study guides. Words are counted in everything the page sets in its numbered rows, without the headings, the edition’s bracketed notes and the page’s closing block.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Part</th><th scope="col">CST</th><th scope="col">Headings</th><th scope="col">Guides</th><th scope="col">Words</th></tr></thead>
<tbody>{"".join(prow)}</tbody></table></div></section>

<section aria-labelledby="v-title"><h2 id="v-title">The sixteen sections</h2>
<p class="note">The Soḷasamahāvāra goes through each Vibhaṅga in sixteen sections: eight vāras, which ask of the rules where, about whom and on what matter each was laid down (with further questions on its kind, its recitation, its reasons and who handed it down), what offences one falls into, to which failures, classes, origins, legal issues and settlements the offences belong, and lastly all of these together; and eight paccayavāras, which ask the same questions with the deed named as a cause, “… {esc(T("paccayā"))}” (because of …). The edition closes each section with a centred line giving its name and its place, “… {esc(T("vāro niṭṭhito"))} {esc(T("paṭhamo"))}” to “… {esc(T("aṭṭhamo"))}”; only the bhikkhus’ first closes in other words, “{esc(T("Mahāvibhaṅge katthapaññattivāro niṭṭhito."))}”, at the end of page 1. After the bhikkhus’ eighth vāra the edition notes: “{esc(T("Ime aṭṭha vārā sajjhāyamaggena likhitā."))}” (<a class="num" href="{P2["href"]}#p187">2 §187</a>). Page 2 closes “{esc(T("Mahāvibhaṅge soḷasamahāvārā niṭṭhitā."))}”, page 3 “{esc(T("Bhikkhunīvibhaṅge soḷasa mahāvārā niṭṭhitā."))}”. The fourth vāra’s name is printed “{esc(T("Saṅgahita-"))}” in the bhikkhus’ sections and “{esc(T("Saṅgaha-"))}” in the bhikkhunīs’.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col"></th><th scope="col">Bhikkhus: vāras</th><th scope="col">Bhikkhus: paccayavāras</th><th scope="col">Bhikkhunīs: vāras</th><th scope="col">Bhikkhunīs: paccayavāras</th></tr></thead>
<tbody>{"".join(vrow)}</tbody></table></div></section>

<section aria-labelledby="a-title"><h2 id="a-title">Where the rules were laid down</h2>
<p class="note">The Katthapaññattivāra asks of each rule, first among its questions, “{esc(T("kattha paññattaṃ"))}” (“{esc(T("kattha paññatto"))}” of a saṅghādisesa or an aniyata), where it was laid down, and answers with a place: the answers are counted here as the text prints them, in the bhikkhus’ Katthapaññattivāra (page 1, {a1} answers) and in the bhikkhunīs’ (<a class="num" href="{P3["href"]}#p201">3 §201–227</a>, {a3} answers); the paccayavāras’ answers (2 §188–192, 3 §247–248) are not counted. Where the edition gives rules in short (“…pe…”), no answer is printed for them, and none is counted. Beside them, the numbers the Gāthāsaṅgaṇika states in verse (<a class="num" href="{P9["href"]}#p335">9 §335</a>) for the rules “laid down in the two Vinayas that come up for recitation at the uposathas” (“{esc(T("dvīsu vinayesu ye paññattā, uddesaṃ āgacchanti uposathesu"))}”): “{esc(T("aḍḍhuḍḍhasatāni"))}”, laid down in seven cities (“{esc(T("sattasu nagaresu"))}”, the Sakyans and the Bhaggas counted among them). The verse also tallies the rules laid down outside Sāvatthī: “{esc(T("chappaññāsa sikkhāpadā, chasu nagaresu paññattā"))}”, fifty-six in six cities, which with Sāvatthī’s 294 make 350. The two are not counted against each other: the verse counts rules, the columns count printed answers.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Place</th><th scope="col">Page 1</th><th scope="col">Page 3</th><th scope="col">The verse of 9 §335</th></tr></thead>
<tbody>{"".join(arow)}</tbody></table></div></section>

<section aria-labelledby="k-title"><h2 id="k-title">How each chapter closes</h2>
<p class="note">The lines of each page’s closing block that close a section, a chapter or the book (“… {esc(T("niṭṭhito"))}”, “… {esc(T("niṭṭhitā"))}”, “… {esc(T("niṭṭhitaṃ"))}”), as printed without the edition’s variant notes; the lines heading a summary verse (“{esc(T("Tassuddānaṃ –"))}”, and “{esc(T("Tesaṃ vaggānaṃ uddānaṃ"))}” or “{esc(T("Tesaṃ vaggānamuddānaṃ –"))}” over a verse of the vaggas), counted among the page’s centred lines and in its closing block; and the centred lines inside the page that close a section. Pages {G.frange(none[0], none[0]) if len(none) == 1 else ", ".join(map(str, none[:-1])) + " and " + str(none[-1])} close no section inside; {" and ".join(f"page {mn}’s" for mn in only)} closing blocks hold only the closing line; page 4’s holds a verse and its closing line. Page 8’s closing block opens “{esc(T("Mahāvaggo niṭṭhito."))}”, and its summary verse calls itself “{esc(T("mahāvaggassa saṅgaho"))}”, the summary of a “great chapter”, whose items are found on pages 1–8: the sixteen sections of the bhikkhus and the sixteen of the bhikkhunīs (“{esc(T("Bhikkhūnaṃ soḷasa ete, bhikkhunīnañca soḷasa."))}”), the intermediate repetition and its analysis (“{esc(T("Peyyālaantarā bhedā"))}”), the numerical method (“{esc(T("ekuttarikameva"))}”) and page 8’s own (“{esc(T("Pavāraṇatthavasikā"))}”); the block closes “{esc(T("Atthavasapakaraṇaṃ niṭṭhitaṃ."))}”. The book closes on page 20: “{esc(T("Parivāro niṭṭhito."))}” and “{esc(T("Parivārapāḷi niṭṭhitā."))}”.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Closing lines</th><th scope="col">Summary verses</th><th scope="col">Sections closed inside</th></tr></thead>
<tbody>{"".join(krow)}</tbody></table></div></section>

<section aria-labelledby="g-title"><h2 id="g-title">The study guides one by one</h2>
<p class="note">The book’s {ng} study guides in order: the heading of the edition each begins under (without its number and its variant notes; the page’s own name on page 6, which has no heading), the English name the guide gives its part, which opens the guide, the paragraphs it covers and the words of Pāli in them.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Heading</th><th scope="col">In English</th><th scope="col">CST</th><th scope="col">Words</th></tr></thead>
<tbody>{"".join(grow)}</tbody></table></div></section>
</div>
{G.THIN}
<footer>{cfg["si"]} · master map</footer>
</div>
</body>
</html>
'''
    open(os.path.join(G.ROOT, 'site', book, 'master-map.html'), 'w', encoding='utf-8').write(h + body)
