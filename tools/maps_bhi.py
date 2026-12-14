"""The Bhikkhunīvibhaṅga's master map (tools/gen_maps.py calls master) and the note of its mind map (mind_note).

Everything is computed from the page data (data/bhi/vagga-<n>.json, CST's text as the pages show it) and the study
guides' part names (data/divisions/bhi.json); every count that the map's own sentences state, and every Pāli word a
table is built on, is asserted here (EXPECT), so a change in the sources stops the script instead of changing the map
silently. Extended 2026-12-08 from the one page of 2026-12-07 to all 15 pages.

A "unit" is what a study guide covers: on pages 1–13 the text under one CST rule heading (94 of them in the
Pācittiya's nine vaggas, one over three rules; two in the Pāṭidesanīya, the second over seven rules), on page 14 one
numbered paragraph (under a vagga heading of CST's), on page 15 the page's one paragraph. Pages 1–14 hold 124 units,
each with an occasion, a rule and its analysis; page 15 only names the seven adhikaraṇasamathas.

The tables:
- the pages: chapter, §, units, words, the page's own closing line;
- the recitation formulas: the number each states (NUM: the Pāli numerals, read by hand) beside the headings set out,
  each formula found again in the book's closing summary (page 15); the saṅghādisesas' two kinds;
- the units one by one: heading, the guide's English name, §, words, the offence classes its text assigns in the
  words "āpatti …ssa", the names (NAMES) its occasion has;
- who the occasions name: NAMES are searched by their stems in a unit's occasion (its text before the first
  "sikkhāpadaṃ uddisantu"); every word form a stem finds is asserted (FORMS), read 2026-12-08;
- where the occasions are set: the opening sentence "Tena samayena buddho bhagavā … viharati …";
- the rules given for recitation more than once (the words "sikkhāpadaṃ uddisantu" twice or more; the successive
  wordings asserted to differ);
- the parts of a unit, each found by its own words and counted.
"""
import re, os, json
from translit import translit as T
import cst_vin, bd_vin, build_site

NOTE = re.compile(r'\s*\((?:[^()]|\([^()]*\))*\)')
OPEN = re.compile(r'Tena samayena buddho bhagavā (\S+) viharati ([^.]+)\.')
NUM = {'aṭṭha': 8, 'sattarasa': 17, 'tiṃsa': 30, 'chasaṭṭhisatā': 166, 'satta': 7}     # read by hand
# (stem searched in the occasion, the form shown: asserted to stand in the text, in English)
NAMES = [('thullanand', 'thullanandā', 'Thullanandā'),
         ('chabbaggiyā bhikkhuniyo', 'chabbaggiyā bhikkhuniyo', 'the bhikkhunīs of the group of six'),
         ('caṇḍakāḷ', 'caṇḍakāḷī', 'Caṇḍakāḷī'),
         ('kāpilān', 'bhaddā kāpilānī', 'Bhaddā Kāpilānī'),
         ('sundarīnand', 'sundarīnandā', 'Sundarīnandā'),
         ('pasenad', 'rājā pasenadi kosalo', 'King Pasenadi of Kosala'),
         ('sāḷh', 'sāḷho migāranattā', 'Sāḷha, Migāra’s grandson')]
# every word a stem finds in the occasions (read 2026-12-08: all are forms of the name)
FORMS = {'thullanand': {'thullanandā', 'thullanandaṃ', 'thullanandāya', 'thullanandāti'},
         'chabbaggiyā bhikkhuniyo': {'chabbaggiyā bhikkhuniyo'},
         'caṇḍakāḷ': {'caṇḍakāḷī', 'caṇḍakāḷiṃ'},
         'kāpilān': {'kāpilānī', 'kāpilāniyā', 'kāpilāniṃ'},
         'sundarīnand': {'sundarīnandā', 'sundarīnandaṃ', 'sundarīnandāya'},
         'pasenad': {'pasenadi', 'pasenadiṃ', 'pasenadissa'},
         'sāḷh': {'sāḷho', 'sāḷhopi', 'sāḷhassa', 'sāḷhaṃ', 'sāḷhena'}}
# the parts of a unit: (what it is, its words, what is counted: 'in' the words stand in the unit, 'end' it ends so)
FRAME = [('The occasion opens with where the Blessed One is staying', 'Tena samayena buddho bhagavā', 'in'),
         ('Complaint: “they complain, grumble and protest”', 'ujjhāyanti khiyyanti vipācenti', 'in'),
         ('Those who complain are “the bhikkhunīs of few wishes”', 'Yā tā bhikkhuniyo appicchā', 'in'),
         ('The Blessed One rebukes', 'Vigarahi buddho bhagavā', 'in'),
         ('The rule is handed down for recitation', 'bhikkhuniyo imaṃ sikkhāpadaṃ uddisantu', 'in'),
         ('The rule’s words are taken up one by one, from its first', 'Yā panāti', 'in'),
         ('What is no offence', 'Anāpatti', 'in'),
         ('The list of what is no offence ends with the first offender', 'ādikammikāyāti', 'in'),
         ('The unit’s last word (the four pārājikas)', 'samattaṃ.', 'end'),
         ('The unit’s last word', 'niṭṭhitaṃ.', 'end'),
         ('The unit’s last word (the heading over three rules)', 'niṭṭhitāni.', 'end')]
CLASSES = ['pārājika', 'saṅghādisesa', 'thullaccaya', 'pācittiya', 'pāṭidesanīya', 'dukkaṭa']
# the counts the map's sentences and tables state, read on 2026-12-08; a change in the sources stops the script here
EXPECT = {
    'units': 125, 'with_occasion': 124,
    'per_page': [4, 10, 12, 10, 10, 10, 10, 10, 10, 10, 13, 11, 2, 2, 1],
    'formula': [(1, 'aṭṭha pārājikā', 8), (2, 'sattarasa saṅghādisesā', 17), (3, 'tiṃsa nissaggiyā pācittiyā', 30),
                (12, 'chasaṭṭhisatā pācittiyā', 166), (13, 'aṭṭha pāṭidesanīyā', 8), (14, 'sekhiyā', None),
                (15, 'satta adhikaraṇasamathā', 7)],
    'headings': {'Pārājikakaṇḍaṃ': 4, 'Saṅghādisesakaṇḍaṃ': 10, 'Nissaggiyakaṇḍaṃ': 12, 'Pācittiyakaṇḍaṃ': 94,
                 'Pāṭidesanīyakaṇḍaṃ': 2, 'Sekhiyakaṇḍaṃ': 2, 'Adhikaraṇasamathā': 0},
    'sangh_kinds': (6, 4),                 # units whose rule has paṭhamāpattikaṃ / yāvatatiyakaṃ dhammaṃ āpannā
    'frame': [124, 121, 113, 122, 124, 114, 124, 121, 4, 118, 1],
    'names': [39, 20, 9, 7, 5, 4, 2], 'kapilani_pupil': 5, 'no_name': 52,
    'places': [('sāvatthiyaṃ', 'jetavane anāthapiṇḍikassa ārāme', 117), ('rājagahe', 'veḷuvane kalandakanivāpe', 4),
               ('sakkesu', 'kapilavatthusmiṃ nigrodhārāme', 2), ('vesāliyaṃ', 'mahāvane kūṭāgārasālāyaṃ', 1)],
    'multi': [(2, '687', 4), (9, '1021', 3), (12, '1178', 2), (12, '1184', 2), (13, '1228', 2), (13, '1234', 2),
              (14, '1241', 2)],
    'classes': {'pārājika': 2, 'saṅghādisesa': 10, 'thullaccaya': 6, 'pācittiya': 94, 'pāṭidesanīya': 2, 'dukkaṭa': 90},
    # the pages whose notes say what the commentary makes of the formula's number, and a word of that note's heading
    'count_notes': {1: 'Why eight pārājikas', 2: 'Why seventeen saṅghādisesas', 3: 'Why thirty nissaggiya pācittiyas',
                    12: 'Why one hundred and sixty-six pācittiyas', 13: 'Eight rules, set down in brief'},
}
CSS = """
table.kt{border-collapse:collapse;width:100%;background:var(--surface);border:1px solid var(--rule);font-family:var(--f-latin);font-size:16px}
table.kt th,table.kt td{padding:8px 12px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}
table.kt td.n{font-variant-numeric:tabular-nums;white-space:nowrap}
table.kt a{color:var(--accent);text-decoration:none;font-family:var(--f-si);font-size:18px} table.kt a:hover{text-decoration:underline}
table.kt a.en,table.kt a.num{font-family:var(--f-latin);font-size:16px}
table.kt .pa{display:block;font-family:var(--f-si);font-size:14px;color:var(--faint)}
table.kt .rf{font-family:var(--f-si)}
table.kt .sm{display:block;font-size:14px;color:var(--muted)}
table.kt tr.pg td{border-top:2px solid var(--gold,#C98A12)}
table.kt{min-width:0}
.tw{overflow-x:auto}
section{display:flex;flex-direction:column;gap:14px}
.note a{color:var(--accent)}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.tile{background:var(--surface);border:1px solid var(--rule);border-top:5px solid var(--accent);border-radius:6px;padding:14px 16px;display:flex;flex-direction:column}
.tile b{font-family:var(--f-latin);font-size:34px;font-weight:400;color:var(--accent)} .tile span{font-family:var(--f-latin);font-size:15px;color:var(--muted)}
@media (max-width:640px){table.kt th,table.kt td{padding:8px 6px}table.kt td{overflow-wrap:anywhere}table.kt td.n{white-space:normal}table.kt th{overflow-wrap:normal;word-break:normal;hyphens:none}table.kt.wide{min-width:760px}table.kt.wide td{overflow-wrap:normal}}
"""

def rules_of(s):
    """The units of a page: [{first, last, title (None on a page without headings), text (variant notes and bold
    marks dropped), paras: {label: text}}]."""
    out = []
    for r in s['data']['rows']:
        for u in r['cst']:
            t = NOTE.sub('', cst_vin.plain(' '.join(x for st in u['stanzas'] for _, x in st)))
            if u.get('title') or not out:
                out.append({'first': u['label'], 'title': u.get('title'), 'paras': {}})
            out[-1]['paras'][u['label']] = t; out[-1]['last'] = u['label']
    for x in out:
        x['text'] = ' '.join(x['paras'].values())
    return out

def closing(s):
    """The page's own closing line: the first of its closing lines that is a short one (not a recitation formula)."""
    c = [x for x in s['data']['end']['pali'] if len(x) < 80]
    assert c and len(c[0]) < 80 and re.search(r'(niṭṭhit\w+|samatt\w+|\w+o)\.$', c[0]), (s['mn'], c)
    return c[0]

def given(x):
    """The successive wordings of the rule: what follows each "sikkhāpadaṃ uddisantu –" up to its closing "ti."."""
    return [m.group(1).strip() for m in re.finditer(r'sikkhāpadaṃ uddisantu –\s*(.*?’’)n?ti\.', x['text'])]

def survey(SU):
    """Everything the map shows, computed; the hand-read facts asserted."""
    U = []                                                   # the units, in order
    for s in SU:
        R, G = rules_of(s), bd_vin.units(s['data'])
        assert [x['first'] for x in R] == [g['labels'][0] for g in G], s['mn']
        si, pa, kanda = build_site.names(s['data']['book'], s['mn'])
        for x, g in zip(R, G):
            t = x['text']
            x.update(page=s['mn'], href=s['href'], gid=g['id'], en=g['name'] or s['content']['title_en'],
                     kanda=kanda or pa, words=sum(cst_vin.words(v) for v in x['paras'].values()))
            x['n_given'] = t.count('sikkhāpadaṃ uddisantu')
            x['occ'] = t[:t.index('sikkhāpadaṃ uddisantu')].lower() if x['n_given'] else ''   # lower case: a name may open a sentence
            m = OPEN.search(x['paras'][x['first']])
            x['place'] = (m.group(1), m.group(2)) if m else None
            assert bool(m) == bool(x['n_given']), (s['mn'], x['first'])
            x['classes'] = [c for c in CLASSES if re.search(rf'āpatti {c}ss(?:a|ā|āti)\b', t)]
            x['names'] = []
            for stem, _, _ in NAMES:
                found = set(re.findall(rf'\b{stem}\w*', x['occ']))
                assert found <= FORMS[stem], (s['mn'], x['first'], found - FORMS[stem])
                if found:
                    x['names'].append(stem)
            x['end'] = t.rstrip().rsplit(' ', 1)[-1]
            U.append(x)
    E = EXPECT
    assert len(U) == E['units'] and sum(1 for x in U if x['n_given']) == E['with_occasion']
    assert [sum(1 for x in U if x['page'] == s['mn']) for s in SU] == E['per_page']
    for _, shown, _ in NAMES:
        assert any(shown in x['occ'] for x in U), shown
    frame = []
    for _, pat, how in FRAME:
        frame.append([x for x in U if (pat in x['text'] if how == 'in' else x['text'].rstrip().endswith(pat))])
    assert [len(f) for f in frame] == E['frame'], [len(f) for f in frame]
    names = [[x for x in U if stem in x['names']] for stem, _, _ in NAMES]
    assert [len(v) for v in names] == E['names'], [len(v) for v in names]
    for x in names[3]:                                       # every "kāpilān…" follows "bhadd…"
        assert len(re.findall(r'kāpilān', x['occ'])) == len(re.findall(r'bhadd\w+ kāpilān', x['occ'])), x['first']
    # three hits read 2026-12-08, said in the table's note: a name in a list of sisters, in a story of the past, of a sikkhamānā
    by = {(x['page'], x['first']): x for x in U}
    assert 'catasso bhaginiyo bhikkhunīsu pabbajitā honti – nandā, nandavatī, sundarīnandā, thullanandāti' in by[(1, '656')]['occ']
    assert 'tisso ca dhītaro – nandā, nandavatī, sundarīnandā' in by[(4, '793')]['occ'] and by[(4, '793')] in names[4]
    assert 'caṇḍakāḷiṃ sikkhamānaṃ' in by[(11, '1158')]['occ'] and by[(11, '1158')] in names[2]
    pupil = [x for x in names[3] if 'kāpilāniyā antevāsin' in x['occ']]
    assert len(pupil) == E['kapilani_pupil'], len(pupil)
    assert sum(1 for x in U if x['n_given'] and not x['names']) == E['no_name']
    places = [(a, b, [x for x in U if x['place'] == (a, b)]) for a, b, _ in E['places']]
    assert [len(v) for _, _, v in places] == [k for _, _, k in E['places']] and sum(k for _, _, k in E['places']) == E['with_occasion']
    after = [x for x in U if x['n_given'] and x['paras'][x['first']].startswith('Ime kho panāyyāyo')]
    assert [x['first'] for x in after] == ['678', '733', '793', '1228', '1240'], [x['first'] for x in after]
    assert all(len(OPEN.findall(x['text'])) == 1 for x in U if x['n_given'])
    assert all(x['paras'][x['first']].startswith('Tena samayena buddho bhagavā') for x in U if x['n_given'] and x not in after)
    assert 'Uddiṭṭhaṃ kho, ayyāyo, nidānaṃ. Uddiṭṭhā aṭṭha pārājikā dhammā.' in ' '.join(SU[-1]['data']['end']['pali'])
    assert sum(1 for x in U if re.search(r'\bnandā, nandavatī', x['occ'])) == 2
    assert not any('āpatti pācittiyassa' in x['text'] for x in U if x['page'] == 3) and all('nissaggiyaṃ pācittiyaṃ' in x['text'] for x in U if x['page'] == 3)
    multi = [x for x in U if x['n_given'] > 1]
    assert [(x['page'], x['first'], x['n_given']) for x in multi] == E['multi'], [(x['page'], x['first'], x['n_given']) for x in multi]
    for x in multi:                                          # given again in other words each time
        g = given(x)
        assert len(g) == x['n_given'] and len(set(g)) == len(g), (x['first'], g)
        assert all(re.match(r'‘‘(Yā pana bhikkhunī|Na) ', w) for w in g), (x['first'], g)
    classes = {c: sum(1 for x in U if c in x['classes']) for c in CLASSES}
    assert classes == E['classes'], classes
    # the chapters: headings set out
    heads = {}
    for x in U:
        heads[x['kanda']] = heads.get(x['kanda'], 0) + (1 if x['title'] else 0)
    assert heads == E['headings'], heads
    # the recitation formulas, each found again in the book's closing summary
    summary = ' '.join(SU[-1]['data']['end']['pali'])
    formulas = []
    for page, phrase, num in E['formula']:
        s = SU[page - 1]
        end = ' '.join(s['data']['end']['pali'])
        full = f'Uddiṭṭhā kho, ayyāyo, {phrase} dhammā'
        assert full in end and f'Uddiṭṭhā {phrase} dhammā.' in summary, phrase
        assert (NUM[phrase.split()[0]] if phrase.split()[0] in NUM else None) == num, phrase
        formulas.append((s, full, num))
    for page, h3 in E['count_notes'].items():
        assert f'<h3>{h3}</h3>' in SU[page - 1]['band'], (page, h3)
    # the saṅghādisesas' two kinds, as the formula and the ten units name them
    assert 'nava paṭhamāpattikā, aṭṭha yāvatatiyakā' in ' '.join(SU[1]['data']['end']['pali'])
    S = [x for x in U if x['page'] == 2]
    kinds = (sum(1 for x in S if 'paṭhamāpattikaṃ dhammaṃ āpannā' in x['text']),
             sum(1 for x in S if 'yāvatatiyakaṃ dhammaṃ āpannā' in x['text']))
    assert kinds == E['sangh_kinds'] and sum(kinds) == 10, kinds
    assert not any('paṭhamāpattika' in x['text'] and 'yāvatatiyaka' in x['text'] for x in S)
    return dict(U=U, frame=frame, names=names, pupil=pupil, places=places, multi=multi, classes=classes, heads=heads,
                formulas=formulas, kinds=kinds)

def check_shared(heads, shared, G):
    """The mind map's headings on two pages or more: all ordinals ("Paṭhamasikkhāpadaṃ"), not joined by lines."""
    assert shared and all(G.ORDINAL.match(h) for h in shared), shared
    assert all(sorted(pp) == list(range(3, 13)) or len(pp) < 10 for pp in heads.values()) and sorted(heads['Paṭhamasikkhāpadaṃ']) == list(range(3, 13))

def mind_note(B, n_leaves, shared, G):
    """The mind map's opening note; its numbers are the map's own."""
    assert len(B) == 15 and n_leaves == EXPECT['units']
    assert [len(b['L']) for b in B] == EXPECT['per_page']
    return (f'The fifteen pages of the Bhikkhunīvibhaṅga branch out from the centre: its seven chapters, the Pācittiya in '
            f'nine pages, one for each of its vaggas. A leaf stands for each of the book’s {n_leaves} study guides: one '
            f'for each rule heading of the Chaṭṭha Saṅgāyana edition on pages 1–13, one for each of the two numbered '
            f'paragraphs of the Sekhiya chapter (page 14), and one for the Adhikaraṇasamathā (page 15). A leaf gives the '
            f'heading the guide stands under, as the edition gives it but without its number (on page 15 the page’s own name), the English name '
            f'its study guide gives it, and the paragraphs it covers (§), and opens the guide. On pages 3–12 the '
            f'headings are bare ordinals, “{T("Paṭhamasikkhāpadaṃ")}” (the first training rule) and so on, beginning again on each page, '
            f'so the map draws no lines between leaves of the same heading; the master map sets the rules side by side.')

def master(book, SU, G):
    from books import BOOKS
    cfg = BOOKS[book]
    esc = G.esc
    assert len(SU) == cfg['pages'], 'the master map is written for the whole book'
    D = survey(SU)
    U = D['U']
    def rf(pa): return f'<span class="rf" lang="pi">{esc(T(pa))}</span>'
    def ulink(x): return f'<a class="num" href="{x["href"]}#p{x["first"]}">{x["page"]} §{x["first"]}</a>'
    nwords = sum(x['words'] for x in U)
    # ---- the pages
    prow = []
    for s in SU:
        ux = [x for x in U if x['page'] == s['mn']]
        si, pa, kanda = build_site.names(book, s['mn'])
        prow.append(f'<tr><td class="n">{s["mn"]}</td><td><a href="{s["href"]}">{esc(si)}</a><span class="pa">{esc(pa)}</span>'
                    f'<span class="sm">{esc(s["content"]["title_en"])}</span></td>'
                    f'<td>{rf(kanda) if kanda else "—"}</td>'
                    f'<td class="n">§{G.frange(ux[0]["first"], ux[-1]["last"])}</td><td class="n">{len(ux)}</td>'
                    f'<td class="n">{sum(x["words"] for x in ux):,}</td><td>{rf(closing(s))}</td></tr>')
    # ---- the formulas
    frow = []
    for (s, full, num), (kn, hn) in zip(D['formulas'], D['heads'].items()):
        note = EXPECT['count_notes'].get(s['mn'])
        frow.append(f'<tr><td>{rf(kn)}<span class="pa">{esc(kn)}</span></td><td>{rf(full)}</td>'
                    f'<td class="n">{num if num else "none stated"}</td><td class="n">{"none (two vagga headings)" if kn == "Sekhiyakaṇḍaṃ" else hn if hn else "none"}</td>'
                    f'<td>{f"""<a class="en" href="{s["href"]}#abhidhamma">{esc(note)}</a>""" if note else "—"}</td></tr>')
    assert [k for k in D['heads']] == [build_site.names(book, s.get('mn'))[2] or build_site.names(book, s['mn'])[1] for s, _, _ in D['formulas']]
    three = [x for x in U if x['title'] and len(re.findall(r'\d+', x['title'].split('.')[0])) > 1]
    assert len(three) == 1 and three[0]['title'].startswith('8-9-10.') and three[0]['page'] == 12
    second = [x for x in U if x['page'] == 13][1]
    assert second['title'] == '2. Dutiyādipāṭidesanīyasikkhāpadāni'
    sekh = [x for x in U if x['page'] == 14]
    assert [x['title'] for x in sekh] == ['1. Parimaṇḍalavaggo', '7. Pādukavaggo']
    last_no = {}                                             # the last rule number each Pācittiya vagga's headings reach
    for x in U:
        if 4 <= x['page'] <= 12:
            last_no[x['page']] = int(re.findall(r'\d+', x['title'].split('.')[0])[-1])
    assert list(last_no.values()) == [10] * 7 + [13, 13] and sum(last_no.values()) == 96
    k1, k2 = D['kinds']
    # ---- the units one by one
    rows, last = [], None
    for x in U:
        nm = ', '.join(T(next(sh for st, sh, _ in NAMES if st == n)) for n in x['names'])
        head = (f'<a href="{x["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a><span class="pa">{esc(x["title"])}</span>'
                if x['title'] else f'<a href="{x["href"]}#p{x["first"]}">{esc(T(build_site.names(book, x["page"])[1]))}</a>'
                                   f'<span class="pa">{esc(build_site.names(book, x["page"])[1])}</span>')
        rows.append(f'<tr{" class=pg" if x["page"] != last else ""}><td class="n">{x["page"]}</td><td>{head}</td>'
                    f'<td><a class="en" href="{x["href"]}#bd-{x["gid"]}">{esc(x["en"])}</a></td>'
                    f'<td class="n">§{G.frange(x["first"], x["last"])}</td><td class="n">{x["words"]:,}</td>'
                    f'<td>{esc(", ".join(x["classes"])) or "—"}</td><td><span class="rf" lang="pi">{esc(nm)}</span></td></tr>')
        last = x['page']
    # ---- who the occasions name
    nrow = []
    for (stem, shown, en), v in zip(NAMES, D['names']):
        extra = (f'<span class="sm">in {len(D["pupil"])} of them as the teacher of a pupil, “{esc(T("bhaddāya kāpilāniyā antevāsinī"))}” (in the forms the text has)</span>'
                 if stem == 'kāpilān' else '')
        nrow.append(f'<tr><td>{rf(shown)}<span class="sm">{esc(en)}</span>{extra}</td><td class="n">{len(v)}</td>'
                    f'<td>{" · ".join(ulink(x) for x in v)}</td></tr>')
    # ---- where
    wrow = []
    for a, b, v in D['places']:
        wrow.append(f'<tr><td>{rf(a + " … " + b)}</td><td class="n">{len(v)}</td>'
                    f'<td>{" · ".join(ulink(x) for x in v) if len(v) < 10 else "all the others"}</td></tr>')
    # ---- given more than once
    mrow = [f'<tr><td class="n">{x["page"]}</td><td><a href="{x["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a></td>'
            f'<td><a class="en" href="{x["href"]}#bd-{x["gid"]}">{esc(x["en"])}</a></td><td class="n">{x["n_given"]}</td></tr>'
            for x in D['multi']]
    # ---- the parts of a unit
    nocc = EXPECT['with_occasion']
    trow = [f'<tr><td>{esc(k)}</td><td>{rf(pat)}</td><td class="n">{len(v)} of {nocc}</td></tr>'
            for (k, pat, _), v in zip(FRAME, D['frame'])]
    ends = D['frame'][8:]
    assert sum(len(v) for v in ends) == 123                   # all but §1240, which ends in the edition's "…pe…"
    rest = [x for x in U if x['n_given'] and not any(x in v for v in ends)]
    assert [(x['page'], x['first']) for x in rest] == [(14, '1240')] and rest[0]['text'].rstrip().endswith('…pe….')
    assert [x['page'] for x in D['frame'][8]] == [1, 1, 1, 1] and [x['first'] for x in D['frame'][10]] == ['1210']
    cl = D['classes']
    tiles = ''.join(f'<div class="tile"><b>{v}</b><span>{esc(k)}</span></div>' for v, k in
                    [(7, 'chapters'), (len(SU), 'pages'), (len(U), 'study guides'), (f'{nwords:,}', 'words of Pāli in the numbered paragraphs')])
    assert len(D['heads']) == 7
    h = G.head(f'{cfg["pa"]} · master map', f'Master map of the {cfg["pa"]} (Vinaya Piṭaka): its chapters and training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them.', CSS)
    body = f'''<body>
{G.bar(book, 'master-map.html')}<div class="page">
<div class="col">
<header class="top">
  {G.FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Master map</span></div>
  <h1>{cfg["si"]}</h1>
  <p class="note">The book at a glance: its chapters, its recitation formulas and its training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them. Every number is counted from the edition’s text as the pages show it, and every Pāli word is checked against it by script. The values of the Pāli numerals, the choice of names and the English are ours.</p>
</header>
<div class="tiles">{tiles}</div>

<section aria-labelledby="p-title"><h2 id="p-title">The fifteen pages</h2>
<p class="note">A page is a chapter (kaṇḍa) of the book, or, in the Pācittiya chapter, one of its nine vaggas. “Units” counts what a study guide covers: the text under one rule heading of the edition on pages 1–13, a numbered paragraph on page 14, the one paragraph of page 15. Words are counted in the numbered paragraphs, without headings and closing lines. The last column gives the first closing line after the page’s last unit (not the recitation formula).</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Chapter</th><th scope="col">CST</th><th scope="col">Units</th><th scope="col">Words</th><th scope="col">Closing line</th></tr></thead>
<tbody>{"".join(prow)}</tbody></table></div></section>

<section aria-labelledby="c-title"><h2 id="c-title">What the recitation formulas count</h2>
<p class="note">Each chapter closes with a recitation formula, “{esc(T("Uddiṭṭhā kho, ayyāyo, … dhammā"))}”, and six of the seven state a number of rules. The number stands here beside the rule headings the chapter itself sets out. The book’s closing summary on <a href="{SU[-1]["href"]}">page 15</a> names all seven again in short (“{esc(T("Uddiṭṭhā aṭṭha pārājikā dhammā"))}” and so on), after the nidāna, with the same numbers. For the first four chapters the note named in the last column says how the commentary reaches the formula’s number; for the Pāṭidesanīya it says what the commentary says of these eight rules.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Chapter</th><th scope="col">The formula</th><th scope="col">Its number</th><th scope="col">Rule headings set out</th><th scope="col">The page’s note</th></tr></thead>
<tbody>{"".join(frow)}</tbody></table></div>
<p class="note">In the Pācittiya chapter one heading stands over three rules, “{esc(T(three[0]["title"]))}” (<a href="{three[0]["href"]}#p{three[0]["first"]}">page 12 §{three[0]["first"]}</a>), so its 94 headings cover ninety-six rules: the headings’ numbers run to 10 in seven vaggas and to 13 in two. In the Pāṭidesanīya chapter the second heading, “{esc(T(second["title"]))}”, stands over the second rule and those after it. The Sekhiya chapter has no rule headings: its two numbered paragraphs stand under two vagga headings of the edition, “{esc(T(sekh[0]["title"]))}” and “{esc(T(sekh[1]["title"]))}”, and its formula states no number. The Adhikaraṇasamathā names its seven in one sentence.</p>
<p class="note">The Saṅghādisesa formula divides its seventeen: “{esc(T("nava paṭhamāpattikā, aṭṭha yāvatatiyakā"))}”, nine that are offences at once, on the first act, and eight on the third admonition. Of the ten units set out on <a href="{SU[1]["href"]}">page 2</a>, {G.build_site.word(k1)} have the words “{esc(T("paṭhamāpattikaṃ dhammaṃ āpannā"))}” and {G.build_site.word(k2)} have “{esc(T("yāvatatiyakaṃ dhammaṃ āpannā"))}”; none has both.</p>
</section>

<section aria-labelledby="t-title"><h2 id="t-title">The rules one by one</h2>
<p class="note">The {len(U)} units in the book’s order. The heading is the edition’s; the English name is the one the unit’s study guide gives it, and opens the guide. “Offences” lists the classes of offence the unit’s text assigns in the words “{esc(T("āpatti …ssa"))}” (an offence of …): an offence told in other words is not listed, so the first chapter’s rules, which say “{esc(T("pārājikā hoti"))}”, show “pārājika” only where those words stand as well, and the Nissaggiya chapter’s rules, which say “{esc(T("nissaggiyaṃ pācittiyaṃ"))}”, show no pācittiya. “Names” gives which of the seven names of the next table the unit’s occasion has.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Heading</th><th scope="col">In English</th><th scope="col">CST</th><th scope="col">Words</th><th scope="col">Offences</th><th scope="col">Names</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>
<p class="note">Counted over the {len(U)} units: “{esc(T("āpatti dukkaṭassa"))}” stands in {cl["dukkaṭa"]}, “{esc(T("āpatti pācittiyassa"))}” in {cl["pācittiya"]}, “{esc(T("āpatti saṅghādisesassa"))}” in {cl["saṅghādisesa"]}, “{esc(T("āpatti thullaccayassa"))}” in {cl["thullaccaya"]}, “{esc(T("āpatti pārājikassa"))}” in {cl["pārājika"]} and “{esc(T("āpatti pāṭidesanīyassa"))}” in {cl["pāṭidesanīya"]}.</p>
</section>

<section aria-labelledby="n-title"><h2 id="n-title">Who the occasions name</h2>
<p class="note">Seven names, each searched by its stem in the occasion of every unit (its text up to the first handing down of the rule), and the units where it is found. The seven are our choice among the names searched for. An occasion may name others (Nandā and Nandavatī, for one, named only in the lists of sisters and of daughters on page 1 §656 and page 4 §793, are left out), and {EXPECT["no_name"]} of the {nocc} occasions have none of the seven. The table says only that the name stands in the occasion, not what part its bearer has there: on <a href="{SU[0]["href"]}#p656">page 1 §656</a> Thullanandā is named only in a list of four sisters, on <a href="{SU[3]["href"]}#p793">page 4 §793</a> Sundarīnandā is the name of a daughter in a story of the past that the Blessed One tells, and on <a href="{SU[10]["href"]}#p1158">page 11 §1158</a> Caṇḍakāḷī is a sikkhamānā.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Name</th><th scope="col">Units</th><th scope="col">Page and paragraph</th></tr></thead>
<tbody>{"".join(nrow)}</tbody></table></div></section>

<section aria-labelledby="w-title"><h2 id="w-title">Where the occasions are set</h2>
<p class="note">Every one of the {nocc} units of pages 1–14 has the sentence “{esc(T("Tena samayena buddho bhagavā … viharati …"))}” once, at the head of its occasion (in five units after the chapter’s opening line, “{esc(T("Ime kho panāyyāyo …"))}”). The places it names:</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">The place, in the opening sentence’s words</th><th scope="col">Units</th><th scope="col">Page and paragraph</th></tr></thead>
<tbody>{"".join(wrow)}</tbody></table></div></section>

<section aria-labelledby="m-title"><h2 id="m-title">Rules handed down more than once</h2>
<p class="note">The words “{esc(T("bhikkhuniyo imaṃ sikkhāpadaṃ uddisantu"))}” (let the bhikkhunīs recite this training rule) stand once in {nocc - len(D["multi"])} units and more than once in {G.build_site.word(len(D["multi"]))}: there the rule is given again, each time with words added or changed.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Heading</th><th scope="col">In English</th><th scope="col">Times given</th></tr></thead>
<tbody>{"".join(mrow)}</tbody></table></div></section>

<section aria-labelledby="f-title"><h2 id="f-title">The parts of a unit</h2>
<p class="note">Each part is found by its own words, counted over the {nocc} units of pages 1–14; a part told in other words, or left out where the edition abridges, is not counted. The last three rows count how a unit ends; the one unit not among them, <a href="{rest[0]["href"]}#p{rest[0]["first"]}">page 14 §{rest[0]["first"]}</a>, ends in the edition’s mark of abridgement.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Part</th><th scope="col">Its words</th><th scope="col">Units</th></tr></thead>
<tbody>{"".join(trow)}</tbody></table></div></section>
</div>
{G.THIN}
<footer>{cfg["si"]} · master map</footer>
</div>
</body>
</html>
'''
    open(os.path.join(G.ROOT, 'site', book, 'master-map.html'), 'w', encoding='utf-8').write(h + body)
