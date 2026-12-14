"""The master map of the Pācittiyapāḷi's bhikkhus' part (tools/gen_maps.py calls master), the note of its mind map
(mind_note) and what its mind map's shared headings are (check_shared). Written 2026-12-08 (autopilot) on the
pattern of tools/maps_bhi.py.

Everything is computed from the page data (data/pct/vagga-<n>.json, CST's text as the pages show it) and the study
guides' part names (data/divisions/pct.json); every count the map's sentences state and every Pāli word a table is
built on is asserted here (EXPECT), so a change in the sources stops the script instead of changing the map silently.

A "rule" here is the text under one CST heading: the 92 of the Pācittiya's nine vaggas (pages 1–9) and the four
Pāṭidesanīyas (page 10), each with an occasion, the rule and its analysis; on page 11 a "unit" is a CST vagga heading
of the Sekhiya (seven, 75 training rules), on page 12 the page's one paragraph. A rule may have more than one study
guide (the Omasavāda and Bhūtārocana, page 1, three each; the Pādukavagga, page 11, two): 109 guides in all.

The tables:
- the pages: chapter, §, headings, guides, words, the page's own closing line;
- the recitation formulas: the number each states (NUM, read by hand) beside the headings set out, each formula found
  again in the closing summary on page 12, which also names the four chapters of the Pārājikapāḷi;
- the vaggas' summary verses, as the edition gives them (pages 1–9);
- the Sekhiya's seven vaggas: its training rules counted by their closing lines ("…sikkhāpadaṃ niṭṭhitaṃ") and by
  their opening sentences;
- the rules one by one: heading, the guides' English names, §, words, the offence classes the text assigns in the
  words "āpatti …ssa", the names (NAMES) the occasion has;
- who the occasions name: NAMES searched by a pattern in a rule's occasion (its text before the first "sikkhāpadaṃ
  uddiseyyātha"); every word form a pattern finds is asserted (FORMS), read 2026-12-08;
- where the occasions are set: the sentence "Tena samayena buddho bhagavā … viharati …", once in each rule of pages
  1–10 but §326, and once at each of the 75 sekhiyas of page 11;
- the rules handed down more than once (the words "sikkhāpadaṃ uddiseyyātha" twice or more; the successive wordings
  asserted to differ);
- the parts of a rule, each found by its own words and counted over the 96 rules.
"""
import re, os
from translit import translit as T
import cst_vin, bd_vin, build_site
from maps_bhi import NOTE, OPEN, CSS, rules_of, closing
CLASSES = ['pārājika', 'saṅghādisesa', 'thullaccaya', 'pācittiya', 'pāṭidesanīya', 'dukkaṭa', 'dubbhāsita']

GIVEN = re.compile(r'sikkhāpadaṃ,? uddiseyyātha')        # §412 prints a comma after "sikkhāpadaṃ"
NUM = {'dvenavuti': 92, 'cattāro': 4, 'satta': 7}         # read by hand
# (pattern searched in the occasion, the form shown: asserted to stand in the text, in English)
NAMES = [(r'chabbaggiy\w* bhikkh(?!un)', 'chabbaggiyā bhikkhū', 'the bhikkhus of the group of six'),
         (r'sattarasavaggiy', 'sattarasavaggiyā bhikkhū', 'the bhikkhus of the group of seventeen'),
         (r'upanand(?!h)', 'upanando sakyaputto', 'Upananda the Sakyan'),
         (r'udāy', 'udāyī', 'Udāyī'),
         (r'channa', 'channa', 'Channa'),
         (r'ānand', 'ānando', 'Ānanda'),
         (r'pasenad', 'rājā pasenadi kosalo', 'King Pasenadi of Kosala')]
# every word the patterns find in the occasions (read 2026-12-08: all are forms of the name; "upanandhi",
# "upanandhiṃsu" (§242, §303) are a verb, kept out by the pattern; "chabbaggiyā bhikkhuniyo" (§158, §557) likewise)
FORMS = {'chabbaggiy': {'chabbaggiyā', 'chabbaggiye', 'chabbaggiyehi', 'chabbaggiyānaṃ', 'chabbaggiyo'},
         'sattarasavaggiy': {'sattarasavaggiyā', 'sattarasavaggiye', 'sattarasavaggiyaṃ', 'sattarasavaggiyānaṃ'},
         'upanand': {'upanando', 'upananda', 'upanandaṃ', 'upanandassa'},
         'udāy': {'udāyī', 'udāyiṃ', 'udāyi', 'udāyissā', 'udāyissa'},
         'channa': {'channa', 'channassa', 'channaṃ'},
         'ānand': {'ānando', 'ānandassa', 'ānandaṃ', 'ānanda'},
         'pasenad': {'pasenadi', 'pasenadissa', 'pasenadiṃ'}}
def stem(pat): return re.match(r'[^\\(]+', pat).group(0)
# the parts of a rule: (what it is, its words, what is counted: 'in' the words stand in the rule, 'end' it ends so)
FRAME = [('The occasion opens with the Blessed One', 'Tena samayena buddho bhagavā', 'in'),
         ('Complaint: “they complain, grumble and protest”', 'ujjhāyanti khiyyanti vipācenti', 'in'),
         ('Those who complain are “the bhikkhus of few wishes”', 'Ye te bhikkhū appicchā', 'in'),
         ('The Blessed One rebukes', 'Vigarahi buddho bhagavā', 'in'),
         ('The rule is handed down for recitation', 'imaṃ sikkhāpadaṃ uddiseyyātha', 're'),
         ('The rule’s words are taken up one by one, from its first', 'Yo panāti', 'in'),
         ('What is no offence', 'Anāpatti', 'in'),
         ('The list of what is no offence ends with the first offender', 'ādikammikassāti', 'in'),
         ('The rule ends with its own closing line', '…sikkhāpadaṃ niṭṭhitaṃ …', 'ord')]
ORD = re.compile(r'\w+sikkhāpadaṃ niṭṭhitaṃ(?: (?:paṭhamaṃ|dutiyaṃ|tatiyaṃ|catutthaṃ|pañcamaṃ|chaṭṭhaṃ|sattamaṃ|'
                 r'aṭṭhamaṃ|navamaṃ|dasamaṃ|ekādasamaṃ|dvādasamaṃ))?\.$')
# the counts the map's sentences and tables state, read on 2026-12-08; a change in the sources stops the script here
EXPECT = {
    'units': 104, 'rules': 96, 'guides': 109,
    'per_page': [10, 10, 10, 10, 10, 10, 10, 12, 10, 4, 7, 1],
    'guides_per_page': [14, 10, 10, 10, 10, 10, 10, 12, 10, 4, 8, 1],
    'formula': [(9, 'dvenavuti pācittiyā', 92), (10, 'cattāro pāṭidesanīyā', 4), (11, 'sekhiyā', None),
                (12, 'satta adhikaraṇasamathā', 7)],
    'summary': ['nidānaṃ', 'cattāro pārājikā', 'terasa saṅghādisesā', 'dve aniyatā', 'tiṃsa nissaggiyā pācittiyā',
                'dvenavuti pācittiyā', 'cattāro pāṭidesanīyā', 'sekhiyā', 'satta adhikaraṇasamathā'],
    'headings': {'Pācittiyakaṇḍaṃ': 92, 'Pāṭidesanīyakaṇḍaṃ': 4, 'Sekhiyakaṇḍaṃ': 7, 'Adhikaraṇasamathā': 0},
    'last_no': [10, 10, 10, 10, 10, 10, 10, 12, 10],
    'sekhiya': [10, 10, 10, 10, 10, 10, 15],
    'frame': [96, 87, 82, 84, 96, 71, 96, 94, 96],
    'names': [43, 11, 9, 4, 4, 5, 3], 'no_name': 30,
    'places': [('sāvatthiyaṃ', 'jetavane anāthapiṇḍikassa ārāme', 69, 71),
               ('sāvatthiyaṃ', 'jetavane anāthapiṇḍakassa ārāme', 0, 1),
               ('rājagahe', 'veḷuvane kalandakanivāpe', 9, 0), ('kosambiyaṃ', 'ghositārāme', 4, 1),
               ('āḷaviyaṃ', 'aggāḷave cetiye', 4, 0), ('vesāliyaṃ', 'mahāvane kūṭāgārasālāyaṃ', 4, 0),
               ('sakkesu', 'kapilavatthusmiṃ nigrodhārāme', 4, 0),
               ('bhaggesu', 'susumāragire bhesakaḷāvane migadāye', 0, 2),
               ('bhaggesu', 'suṃsumāragire bhesakaḷāvane migadāye', 1, 0)],
    'multi': [(1, '49', 2), (1, '60', 3), (2, '94', 2), (2, '103', 2), (3, '158', 2), (3, '169', 2), (3, '180', 2),
              (3, '186', 2), (3, '192', 2), (4, '203', 2), (4, '209', 8), (4, '221', 4), (4, '236', 2), (4, '257', 2),
              (4, '263', 2), (5, '294', 5), (5, '311', 2), (6, '350', 3), (6, '357', 6), (9, '502', 3),
              (9, '508', 4), (9, '531', 2), (10, '562', 3), (10, '570', 2)],
    'classes': {'pārājika': 0, 'saṅghādisesa': 0, 'thullaccaya': 0, 'pācittiya': 92, 'pāṭidesanīya': 4,
                'dukkaṭa': 101, 'dubbhāsita': 1},
}

def by0(U, page, first):
    return next(x for x in U if (x['page'], x['first']) == (page, first))

def guides_of(s, R):
    """Attach each study guide of a page to the unit (CST heading) its first paragraph stands under."""
    G = bd_vin.units(s['data'])
    for x in R:
        x['guides'] = []
    for g in G:
        x = next(x for x in R if g['labels'][0] in x['paras'])
        x['guides'].append(g)
    assert all(x['guides'] and x['guides'][0]['labels'][0] == x['first'] for x in R), s['mn']
    return G

def given(x):
    """The successive wordings of the rule: what follows each "sikkhāpadaṃ uddiseyyātha" up to its "ti."."""
    return [m.group(1).strip() for m in re.finditer(r'sikkhāpadaṃ,? uddiseyyātha\s*[–.]?\s*(.*?)’’n?ti\.', x['text'])]

def survey(SU):
    U, ng = [], 0
    for s in SU:
        R = rules_of(s)
        ng += len(guides_of(s, R))
        si, pa, kanda = build_site.names(s['data']['book'], s['mn'])
        for x in R:
            t = x['text']
            x.update(page=s['mn'], href=s['href'], kanda=kanda or pa,
                     words=sum(cst_vin.words(v) for v in x['paras'].values()))
            x['n_given'] = len(GIVEN.findall(t))
            m = GIVEN.search(t)
            x['occ'] = t[:m.start()].lower() if (m and s['mn'] <= 10) else ''
            m = OPEN.search(x['paras'][x['first']])
            x['place'] = (m.group(1), m.group(2)) if (m and s['mn'] <= 10) else None
            x['classes'] = [c for c in CLASSES if re.search(rf'āpatti (?:vācāya, vācāya )?{c}ss(?:a|ā|āti)\b', t)]
            x['names'] = []
            for pat, _, _ in NAMES:
                st = stem(pat)
                if re.search(rf'\b{pat}', x['occ']):
                    found = set(re.findall(rf'\b{st}\w*', x['occ']))
                    if st == 'upanand':
                        found -= {'upanandhi', 'upanandhiṃsu'}
                    assert found <= FORMS[st], (s['mn'], x['first'], found - FORMS[st])
                    x['names'].append(pat)
            U.append(x)
    E = EXPECT
    R = [x for x in U if x['page'] <= 10]
    assert len(U) == E['units'] and len(R) == E['rules'] and ng == E['guides']
    assert [sum(1 for x in U if x['page'] == s['mn']) for s in SU] == E['per_page']
    assert [sum(len(x['guides']) for x in U if x['page'] == s['mn']) for s in SU] == E['guides_per_page']
    assert all(x['n_given'] >= 1 for x in R)
    for _, shown, _ in NAMES:
        assert any(shown in x['occ'] for x in R), shown
    # the parts of a rule
    frame = []
    for _, pat, how in FRAME:
        if how == 'in':
            frame.append([x for x in R if pat in x['text']])
        elif how == 're':
            frame.append([x for x in R if GIVEN.search(x['text'])])
        else:
            frame.append([x for x in R if ORD.search(x['text'].rstrip())])
    assert [len(f) for f in frame] == E['frame'], [len(f) for f in frame]
    # the two rules without "ādikammikassāti": §186 prints "ādikammissāti" (CST-…, logged), §417's list has no
    # first offender
    assert [(x['page'], x['first']) for x in R if x not in frame[7]] == [(3, '186'), (7, '417')]
    assert 'ummattakassa, ādikammissāti.' in by0(U, 3, '186')['text'] and 'paṭinissajjantassa, ummattakassāti.' in by0(U, 7, '417')['text']
    names = [[x for x in R if p in x['names']] for p, _, _ in NAMES]
    assert [len(v) for v in names] == E['names'], [len(v) for v in names]
    assert sum(1 for x in R if not x['names']) == E['no_name'], sum(1 for x in R if not x['names'])
    by = {(x['page'], x['first']): x for x in U}
    # hits read 2026-12-08, said in the table's note: Ānanda in a list of elders (§192); the bhikkhunīs of the group
    # of six (§158, §557, not counted); §326 opens otherwise
    assert 'ayyo upāli ayyo ānando ayyo rāhulo' in by[(3, '192')]['occ']
    assert all('chabbaggiyā bhikkhuniyo' in by[k]['occ'] for k in [(3, '158'), (10, '557')])
    assert sum(1 for x in R if 'chabbaggiyā bhikkhuniyo' in x['occ']) == 2
    s326 = by[(6, '326')]
    assert s326['place'] is None and s326['text'].startswith('Tena samayena buddho bhagavā cetiyesu cārikaṃ caramāno yena bhaddavatikā tena pāyāsi.')
    assert all(len(OPEN.findall(x['text'])) == 1 for x in R if x is not s326) and not OPEN.findall(s326['text'])
    first_rule = by[(1, '1')]
    assert first_rule['paras']['1'].startswith('Ime kho panāyasmanto dvenavuti pācittiyā Dhammā uddesaṃ āgacchanti. Tena samayena buddho bhagavā sāvatthiyaṃ viharati')
    assert [(x['page'], x['first']) for x in R if x['paras'][x['first']].startswith('Ime kho')] == [(1, '1'), (10, '552')]
    pd = by[(10, '552')]
    assert pd['paras']['552'].startswith('Ime kho panāyasmanto cattāro pāṭidesanīyā Dhammā uddesaṃ āgacchanti. Tena samayena buddho bhagavā')
    # the Sekhiya: rules counted by their closing lines and by their opening sentences, vagga by vagga
    SK = [x for x in U if x['page'] == 11]
    sek = [(x, len(re.findall(r'\w+sikkhāpadaṃ niṭṭhitaṃ\.', x['text'])), OPEN.findall(x['text'])) for x in SK]
    assert [n for _, n, _ in sek] == E['sekhiya'] and [len(o) for _, _, o in sek] == E['sekhiya'], [(n, len(o)) for _, n, o in sek]
    assert SK[0]['text'].startswith('Ime kho panāyasmanto sekhiyā Dhammā uddesaṃ āgacchanti. Tena samayena buddho bhagavā')
    assert all(x['classes'] == ['dukkaṭa'] for x in SK)
    # where: every opening sentence of pages 1–11 (one per rule of pages 1–10 but §326, one per sekhiya)
    places = []
    for a, b, k1, k2 in E['places']:
        v = [x for x in R if x['place'] == (a, b)]
        k = sum(o.count((a, b)) for _, _, o in sek)
        assert (len(v), k) == (k1, k2), (a, b, len(v), k)
        places.append((a, b, v, k))
    assert sum(len(v) for _, _, v, _ in places) == E['rules'] - 1 and sum(k for *_, k in places) == sum(E['sekhiya'])
    assert sum(len(o) for _, _, o in sek) == sum(k for *_, k in places)
    # rules handed down more than once: each time in other words
    multi = [x for x in R if x['n_given'] > 1]
    assert [(x['page'], x['first'], x['n_given']) for x in multi] == E['multi'], [(x['page'], x['first'], x['n_given']) for x in multi]
    for x in multi:
        g = given(x)
        assert len(g) == x['n_given'] and len(set(g)) == len(g), (x['first'], g)
    classes = {c: sum(1 for x in U if c in x['classes']) for c in CLASSES}
    assert classes == E['classes'], classes
    assert all('pācittiya' in x['classes'] for x in R if x['page'] <= 9) and all(x['classes'][0] == 'pāṭidesanīya' for x in R if x['page'] == 10)
    assert [(x['page'], x['first']) for x in U if re.search(r'āpatti vācāya, vācāya \w+ssa', x['text'])] == [(1, '12'), (1, '36')]
    heads = {}
    for x in U:
        heads[x['kanda']] = heads.get(x['kanda'], 0) + (1 if x['title'] else 0)
    assert heads == E['headings'], heads
    last_no = {}
    for x in R:
        if x['page'] <= 9:
            last_no[x['page']] = int(re.findall(r'\d+', x['title'].split('.')[0])[-1])
    assert list(last_no.values()) == E['last_no'] and sum(last_no.values()) == 92
    # the recitation formulas, and the closing summary on page 12
    summary = ' '.join(SU[-1]['data']['end']['pali'])
    sm = re.search(r'Uddiṭṭhaṃ kho, āyasmanto, nidānaṃ; (.*?)\. Ettakaṃ', summary)
    items = ['nidānaṃ'] + [re.sub(r'^uddiṭṭhā (.*) dhammā$', r'\1', p) for p in sm.group(1).split('; ')]
    assert items == E['summary'], items
    assert summary.rstrip().endswith('Mahāvibhaṅgo niṭṭhito.')
    formulas = []
    for page, phrase, num in E['formula']:
        s = SU[page - 1]
        full = f'Uddiṭṭhā kho, āyasmanto, {phrase} dhammā'
        assert full in ' '.join(s['data']['end']['pali']) and phrase in items, phrase
        assert (NUM.get(phrase.split()[0])) == num, phrase
        formulas.append((s, full, num))
    # the vaggas' summary verses (pages 1–9): the lines after "Tassuddānaṃ –" up to the next closing line
    verses = []
    for s in SU[:9]:
        L = s['data']['end']['pali']
        i = L.index('Tassuddānaṃ –')
        v = [NOTE.sub('', l).strip() for l in L[i + 1:] if not l.startswith('Uddiṭṭhā') and not re.search(r'(niṭṭhitaṃ|samattaṃ)\.$', l)]
        assert 2 <= len(v) <= 3, (s['mn'], v)
        verses.append((s, v))
    assert verses[6][1][-1] == 'Ukkhittaṃ kaṇṭakañceva, dasa sikkhāpadā imeti.'
    return dict(U=U, R=R, frame=frame, names=names, places=places, multi=multi, classes=classes, heads=heads,
                formulas=formulas, items=items, sek=sek, verses=verses)

def check_shared(heads, shared, G):
    """The mind map's headings on two pages: four names of rules, each over two different rules; no lines drawn."""
    assert shared == ['Rahonisajjasikkhāpadaṃ', 'Sappāṇakasikkhāpadaṃ', 'Sañciccasikkhāpadaṃ', 'Saṃvidhānasikkhāpadaṃ'], shared
    assert {h: sorted(heads[h]) for h in shared} == {'Rahonisajjasikkhāpadaṃ': [3, 5], 'Sappāṇakasikkhāpadaṃ': [2, 7],
                                                      'Saṃvidhānasikkhāpadaṃ': [3, 7], 'Sañciccasikkhāpadaṃ': [7, 8]}
    assert all(len(pp) <= 2 for pp in heads.values())

def mind_note(B, n_leaves, shared, G):
    """The mind map's opening note; its numbers are the map's own."""
    assert len(B) == 12 and n_leaves == EXPECT['guides']
    assert [len(b['L']) for b in B] == EXPECT['guides_per_page']
    return (f'The twelve pages of the Pācittiyapāḷi’s first part, the bhikkhus’ rules, branch out from the centre: the '
            f'Pācittiya chapter in nine pages, one for each of its vaggas, then the Pāṭidesanīya, the Sekhiya and the '
            f'Adhikaraṇasamathā. A leaf stands for each of the book’s {n_leaves} study guides: one for each rule heading '
            f'of the Chaṭṭha Saṅgāyana edition on pages 1–10 (two rules of page 1 in three guides each), one for each '
            f'vagga heading of the Sekhiya chapter on page 11 (its last in two), and one for page 12. A leaf gives the '
            f'heading the guide stands under, as the edition gives it but without its number (on page 12 the page’s '
            f'own name), the English name its study guide gives it, and the paragraphs it covers (§), and opens the '
            f'guide. {G.build_site.word(len(shared)).capitalize()} headings stand on two pages each '
            f'({", ".join("“" + T(h) + "”" for h in shared)}), each time over a different rule, so the map draws no '
            f'lines between leaves; the master map lists every rule in its table of the rules one by one.')

def master(book, SU, G):
    from books import BOOKS
    cfg = BOOKS[book]
    esc = G.esc
    assert len(SU) == cfg['pages'], 'the master map is written for the whole book'
    D = survey(SU)
    U, R = D['U'], D['R']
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
                    f'<td class="n">§{G.frange(ux[0]["first"], ux[-1]["last"])}</td>'
                    f'<td class="n">{sum(1 for x in ux if x["title"])}</td><td class="n">{sum(len(x["guides"]) for x in ux)}</td>'
                    f'<td class="n">{sum(x["words"] for x in ux):,}</td><td>{rf(NOTE.sub("", closing(s)))}</td></tr>')
    # ---- the formulas
    frow = []
    for s, full, num in D['formulas']:
        kn = build_site.names(book, s['mn'])[2] or build_site.names(book, s['mn'])[1]
        hn = D['heads'][kn]
        frow.append(f'<tr><td>{rf(kn)}<span class="pa">{esc(kn)}</span></td><td>{rf(full)}</td>'
                    f'<td class="n">{num if num else "none stated"}</td>'
                    f'<td class="n">{"none (seven vagga headings)" if kn == "Sekhiyakaṇḍaṃ" else hn if hn else "none"}</td></tr>')
    assert [build_site.names(book, s['mn'])[2] or build_site.names(book, s['mn'])[1] for s, _, _ in D['formulas']] == list(D['heads'])
    # ---- the summary verses
    vrow = [f'<tr><td class="n">{s["mn"]}</td><td><a href="{s["href"]}">{esc(s["si"])}</a></td>'
            f'<td>{"<br>".join(rf(l) for l in v)}</td><td class="n">{sum(1 for x in R if x["page"] == s["mn"])}</td></tr>'
            for s, v in D['verses']]
    # ---- the Sekhiya
    srow = [f'<tr><td><a href="{x["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a><span class="pa">{esc(x["title"])}</span></td>'
            f'<td class="n">§{G.frange(x["first"], x["last"])}</td><td class="n">{n}</td><td class="n">{len(o)}</td></tr>'
            for x, n, o in D['sek']]
    nsek = sum(n for _, n, _ in D['sek'])
    # ---- the rules one by one
    rows, last = [], None
    for x in U:
        nm = ', '.join(T(next(sh for p, sh, _ in NAMES if p == n)) for n in x['names'])
        head = (f'<a href="{x["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a><span class="pa">{esc(x["title"])}</span>'
                if x['title'] else f'<a href="{x["href"]}#p{x["first"]}">{esc(T(build_site.names(book, x["page"])[1]))}</a>'
                                   f'<span class="pa">{esc(build_site.names(book, x["page"])[1])}</span>')
        en = '<br>'.join(f'<a class="en" href="{x["href"]}#bd-{g["id"]}">{esc(g["name"] or build_site.content(book, x["page"])["title_en"])}</a>'
                         for g in x['guides'])
        rows.append(f'<tr{" class=pg" if x["page"] != last else ""}><td class="n">{x["page"]}</td><td>{head}</td>'
                    f'<td>{en}</td><td class="n">§{G.frange(x["first"], x["last"])}</td><td class="n">{x["words"]:,}</td>'
                    f'<td>{esc(", ".join(x["classes"])) or "—"}</td><td><span class="rf" lang="pi">{esc(nm)}</span></td></tr>')
        last = x['page']
    # ---- who
    nrow = [f'<tr><td>{rf(shown)}<span class="sm">{esc(en)}</span></td><td class="n">{len(v)}</td>'
            f'<td>{" · ".join(ulink(x) for x in v)}</td></tr>' for (_, shown, en), v in zip(NAMES, D['names'])]
    # ---- where
    wrow = [f'<tr><td>{rf(a + " … " + b)}</td><td class="n">{len(v)}</td>'
            f'<td>{(" · ".join(ulink(x) for x in v) if len(v) < 10 else "all the others") if v else "—"}</td><td class="n">{k}</td></tr>'
            for a, b, v, k in D['places']]
    # ---- given more than once
    mrow = [f'<tr><td class="n">{x["page"]}</td><td><a href="{x["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a></td>'
            f'<td><a class="en" href="{x["href"]}#bd-{x["guides"][0]["id"]}">{esc(x["guides"][0]["name"])}</a></td><td class="n">{x["n_given"]}</td></tr>'
            for x in D['multi']]
    nr = EXPECT['rules']
    trow = [f'<tr><td>{esc(k)}</td><td>{rf(pat) if how != "ord" else rf("Musāvādasikkhāpadaṃ niṭṭhitaṃ paṭhamaṃ") + " …"}</td><td class="n">{len(v)} of {nr}</td></tr>'
            for (k, pat, how), v in zip(FRAME, D['frame'])]
    cl = D['classes']
    by = {(x['page'], x['first']): x for x in U}
    s326 = by[(6, '326')]
    tiles = ''.join(f'<div class="tile"><b>{v}</b><span>{esc(k)}</span></div>' for v, k in
                    [(4, 'chapters'), (len(SU), 'pages'), (sum(len(x['guides']) for x in U), 'study guides'),
                     (f'{nwords:,}', 'words of Pāli in the numbered paragraphs')])
    assert len(D['heads']) == 4
    summ = '; '.join(esc(T(i)) for i in D['items'])
    h = G.head(f'{cfg["pa"]} · master map', f'Master map of the {cfg["pa"]} (Vinaya Piṭaka): its chapters and training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them.', CSS)
    body = f'''<body>
{G.bar(book, 'master-map.html')}<div class="page">
<div class="col">
<header class="top">
  {G.FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Master map</span></div>
  <h1>{cfg["si"]}</h1>
  <p class="note">The bhikkhus’ part of the Pācittiyapāḷi at a glance: its chapters, its recitation formulas and its training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them. Every number is counted from the edition’s text as the pages show it, and every Pāli word is checked against it by script. The values of the Pāli numerals, the choice of names and the English are ours.</p>
</header>
<div class="tiles">{tiles}</div>

<section aria-labelledby="p-title"><h2 id="p-title">The twelve pages</h2>
<p class="note">A page is one of the Pācittiya chapter’s nine vaggas, or one of the three chapters after it. “Headings” counts the edition’s headings on the page: a rule’s on pages 1–10, a vagga’s on page 11, none on page 12. “Guides” counts the study guides: two rules of page 1 have three each, and the Sekhiya’s last vagga two. Words are counted in the numbered paragraphs, without headings and closing lines. The last column gives the first closing line after the page’s last paragraph (not the recitation formula).</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Chapter</th><th scope="col">CST</th><th scope="col">Headings</th><th scope="col">Guides</th><th scope="col">Words</th><th scope="col">Closing line</th></tr></thead>
<tbody>{"".join(prow)}</tbody></table></div></section>

<section aria-labelledby="c-title"><h2 id="c-title">What the recitation formulas count</h2>
<p class="note">Each chapter closes with a recitation formula, “{esc(T("Uddiṭṭhā kho, āyasmanto, … dhammā"))}”, and three of the four state a number. The number stands here beside the headings the chapter itself sets out.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Chapter</th><th scope="col">The formula</th><th scope="col">Its number</th><th scope="col">Rule headings set out</th></tr></thead>
<tbody>{"".join(frow)}</tbody></table></div>
<p class="note">The Pācittiya’s headings are numbered afresh in each vagga: to 10 in eight of them, to 12 in the Sahadhammikavagga (page 8), ninety-two in all. The Sekhiya chapter has no rule headings: its rules stand under seven vagga headings of the edition, and its formula states no number (the next table counts them). The Adhikaraṇasamathā names its seven in one paragraph.</p>
<p class="note">After the Adhikaraṇasamathā, <a href="{SU[-1]["href"]}">page 12</a> closes with a summary of the whole recitation, naming the nidāna and then each chapter: {summ}. The first four of these chapters are the Pārājikapāḷi’s; the last four are this book’s, with the numbers of their formulas. The page, and the bhikkhus’ part, ends “{esc(T("Mahāvibhaṅgo niṭṭhito."))}”.</p>
</section>

<section aria-labelledby="v-title"><h2 id="v-title">The vaggas’ summary verses</h2>
<p class="note">Each of the Pācittiya’s nine vaggas ends with its closing line and a summary verse (“{esc(T("Tassuddānaṃ –"))}”), which recalls its rules in a few words. The verses are given here in the edition’s words; the last column counts the rule headings of the vagga. The Sappāṇakavagga’s verse ends with its own count, “{esc(T("dasa sikkhāpadā imeti"))}”.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Vagga</th><th scope="col">Summary verse</th><th scope="col">Rules</th></tr></thead>
<tbody>{"".join(vrow)}</tbody></table></div></section>

<section aria-labelledby="s-title"><h2 id="s-title">The Sekhiya’s training rules</h2>
<p class="note">On <a href="{SU[10]["href"]}">page 11</a> each training rule has its own occasion and closes with its own line, “{esc(T("Paṭhamasikkhāpadaṃ niṭṭhitaṃ"))}” and so on, its number counted afresh in each vagga. Counted by those closing lines, and again by the occasions’ opening sentence, “{esc(T("Tena samayena buddho bhagavā …"))}”, the seven vaggas hold {nsek} rules; the two counts agree in every vagga. Many of the rules are given in short, with the edition’s “…pe…”. The page’s notes say what its formula, which states no number, leaves to be counted.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Vagga</th><th scope="col">CST</th><th scope="col">Closing lines</th><th scope="col">Opening sentences</th></tr></thead>
<tbody>{"".join(srow)}</tbody></table></div></section>

<section aria-labelledby="t-title"><h2 id="t-title">The rules one by one</h2>
<p class="note">The {sum(1 for x in U if x['title'])} headings of pages 1–11 and page 12’s paragraph ({len(U)} rows), in the book’s order. The heading is the edition’s; the English name is the one the study guide gives it, and opens the guide (a rule in several guides has a name for each). “Offences” lists the classes of offence the text assigns in the words “{esc(T("āpatti …ssa"))}” (an offence of …), on page 1 §12–43 also “{esc(T("āpatti vācāya, vācāya …ssa"))}” (an offence of … for each utterance): an offence told in other words is not listed. “Names” gives which of the seven names of the next table the rule’s occasion has (pages 1–10).</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Heading</th><th scope="col">In English</th><th scope="col">CST</th><th scope="col">Words</th><th scope="col">Offences</th><th scope="col">Names</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>
<p class="note">Counted over the {len(U)} units: “{esc(T("āpatti dukkaṭassa"))}” stands in {cl["dukkaṭa"]}, “{esc(T("āpatti pācittiyassa"))}” in {cl["pācittiya"]} “{esc(T("āpatti pāṭidesanīyassa"))}” in {cl["pāṭidesanīya"]} and “{esc(T("āpatti dubbhāsitassa"))}” in {cl["dubbhāsita"]}; “{esc(T("āpatti pārājikassa"))}”, “{esc(T("āpatti saṅghādisesassa"))}” and “{esc(T("āpatti thullaccayassa"))}” in none.</p>
</section>

<section aria-labelledby="n-title"><h2 id="n-title">Who the occasions name</h2>
<p class="note">Seven names, each searched for in the occasion of every rule of pages 1–10 (its text up to the first handing down of the rule), and the rules where it is found. The seven are our choice among the names searched for. An occasion may name others, and {EXPECT["no_name"]} of the {nr} occasions have none of the seven. The table says only that the name stands in the occasion, not what part its bearer has there: on <a href="{SU[2]["href"]}#p192">page 3 §192</a> Ānanda is named only in a list of elders. The bhikkhunīs of the group of six, named on <a href="{SU[2]["href"]}#p158">page 3 §158</a> and <a href="{SU[9]["href"]}#p557">page 10 §557</a>, are not counted with the bhikkhus.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Name</th><th scope="col">Rules</th><th scope="col">Page and paragraph</th></tr></thead>
<tbody>{"".join(nrow)}</tbody></table></div></section>

<section aria-labelledby="w-title"><h2 id="w-title">Where the occasions are set</h2>
<p class="note">The sentence “{esc(T("Tena samayena buddho bhagavā … viharati …"))}” stands once at the head of the occasion of every rule of pages 1–10 but one, and once at the head of each of the Sekhiya’s {nsek} rules (on pages 1, 10 and 11 the first stands after the chapter’s opening line, “{esc(T("Ime kho panāyasmanto …"))}”). The one rule without it, <a href="{s326["href"]}#p{s326["first"]}">page 6 §{s326["first"]}</a>, opens with the Blessed One wandering among the Cetis (cetiyesu), on his way to Bhaddavatikā: “{esc(T("Tena samayena buddho bhagavā cetiyesu cārikaṃ caramāno yena bhaddavatikā tena pāyāsi."))}” The places the sentence names, with two spellings of two of them as the edition prints them:</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">The place, in the opening sentence’s words</th><th scope="col">Rules, pages 1–10</th><th scope="col">Page and paragraph</th><th scope="col">Sekhiyas, page 11</th></tr></thead>
<tbody>{"".join(wrow)}</tbody></table></div></section>

<section aria-labelledby="m-title"><h2 id="m-title">Rules handed down more than once</h2>
<p class="note">The words “{esc(T("imaṃ sikkhāpadaṃ uddiseyyātha"))}” (you should recite this training rule) stand once in {nr - len(D["multi"])} of the rules of pages 1–10 and more than once in {len(D["multi"])}: there the rule is given again, each time with words added or changed.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Heading</th><th scope="col">In English</th><th scope="col">Times given</th></tr></thead>
<tbody>{"".join(mrow)}</tbody></table></div></section>

<section aria-labelledby="f-title"><h2 id="f-title">The parts of a rule</h2>
<p class="note">Each part is found by its own words, counted over the {nr} rules of pages 1–10; a part told in other words, or left out where the edition abridges, is not counted. Of the two rules whose list of what is no offence does not end “{esc(T("ādikammikassāti"))}”, <a href="{SU[2]["href"]}#p186">page 3 §186</a> prints “{esc(T("ādikammissāti"))}” and <a href="{SU[6]["href"]}#p417">page 7 §417</a> ends its list with the madman. The last row counts the rules that end with their own closing line: in the Pācittiya the rule’s name and its number in the vagga, “{esc(T("Musāvādasikkhāpadaṃ niṭṭhitaṃ paṭhamaṃ."))}”, in the Pāṭidesanīya its ordinal, “{esc(T("Paṭhamapāṭidesanīyasikkhāpadaṃ niṭṭhitaṃ."))}”.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Part</th><th scope="col">Its words</th><th scope="col">Rules</th></tr></thead>
<tbody>{"".join(trow)}</tbody></table></div></section>
</div>
{G.THIN}
<footer>{cfg["si"]} · master map</footer>
</div>
</body>
</html>
'''
    open(os.path.join(G.ROOT, 'site', book, 'master-map.html'), 'w', encoding='utf-8').write(h + body)
