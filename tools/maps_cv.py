"""The master map of the Cūḷavagga (tools/gen_maps.py calls master), the note of its mind map (mind_note) and what its
mind map's shared headings are (check_shared). Written 2026-12-09 (autopilot) on the pattern of tools/maps_prj.py, for
a book of khandhakas: it has no training rules, so its tables are of the khandhakas, their sections and guides.

Everything is computed from the page data (data/cv/vagga-<n>.json, CST's text as the pages show it) and the study
guides' part names (data/divisions/cv.json); every count the map's sentences state and every Pāli word a table is built
on is asserted here (EXPECT), so a change in the sources stops the script instead of changing the map silently.

The tables:
- the pages: the khandhaka, §, the edition's section headings (CST's subheads before a numbered paragraph), guides,
  words;
- the close of each khandhaka: its line "<name>kkhandhako <ordinal>." (the Samatha's "… niṭṭhitaṃ catutthaṃ."), the
  number of topics (vatthu) it states, "Imamhi khandhake vatthū …" (VATTHU, read by hand), its summary verse
  ("Tassuddānaṃ –") and its closing line; the two stated numbers that can be set beside the text's own marks (the
  Kamma's seven acts, each closed "… niṭṭhitaṃ <ordinal>."; the Vatta's fourteen duties, its fourteen numbered
  headings "…vattakathā") are asserted, the others are not counted;
- the lines the edition centres inside the khandhakas: "… niṭṭhitaṃ/niṭṭhito/niṭṭhitā" lines closing a section, and
  the recitation sections (bhāṇavāra), their headings and closing lines;
- where the Blessed One stays: the sentences "Tena samayena buddho bhagavā … viharati …" and "Tatra sudaṃ bhagavā …
  viharati …", in order (a sentence inside reported speech, page 14's "Ekamidaṃ, āvuso, samayaṃ bhagavā …", is not one);
- allowances, prohibitions and offences: the words "anujānāmi, bhikkhave", "na, bhikkhave," and "āpatti …ssa",
  counted page by page (counts of the words, not of rulings);
- who the khandhakas name: NAMES searched by a pattern in the whole text; every word form a pattern finds is asserted
  (FORMS, read 2026-12-09), and the words that are not the name are taken out first (NOT_NAMES, each asserted);
- the study guides one by one, with the section heading each begins under.
"""
import re, os
from translit import translit as T
import cst_vin, bd_vin, build_site
from maps_bhi import NOTE, CSS

ORD = ['paṭhamo', 'dutiyo', 'tatiyo', 'catuttho', 'pañcamo', 'chaṭṭho', 'sattamo', 'aṭṭhamo', 'navamo', 'dasamo',
       'ekādasamo', 'dvādasamo']
ORDN = ['paṭhamaṃ', 'dutiyaṃ', 'tatiyaṃ', 'catutthaṃ', 'pañcamaṃ', 'chaṭṭhaṃ', 'sattamaṃ']
# the numbers the khandhakas state, read by hand: (page, the words, the number)
VATTHU = {1: ('satta', 7), 2: ('pañca', 5), 10: ('ekūnavīsati, vattā cuddasa', 19), 11: ('tiṃsa', 30),
          12: ('ekasataṃ', 100), 13: ('tevīsati', 23), 14: ('pañcavīsati', 25)}
SETTING = re.compile(r'(Tena samayena buddho bhagavā|Tatra sudaṃ bhagavā) (\S+?),? viharati,? ([^.]+)\.')
CENTRE_END = re.compile(r'(niṭṭhit|samatt)\w*\.$')
# offence classes assigned in the words "āpatti …ssa" (the book has no other class in these words: asserted)
CLASSES = [('dukkaṭa', r'\b[Āā]patti dukkaṭass(?:a|ā|āti)\b'), ('thullaccaya', r'\b[Āā]patti thullaccayass(?:a|ā|āti)\b')]
OTHER_CLASSES = r'āpatti (?:pārājikassa|saṅghādisesassa|pācittiyassa|pāṭidesanīyassa|dubbhāsitassa)\b'
# words that a name's pattern finds but that are not the name (read 2026-12-09): (page, §, the words)
NOT_NAMES = [(9, '343', 'yo channaṃ upagaccheyya'), (11, '385', 'Channamativassati'),
             (11, '385', 'Tasmā channaṃ vivaretha'), (6, '193', 'dabbā evaṃ nibbeṭhenti'),
             (7, '265', 'dabbā evaṃ nibbeṭhenti'), (7, '263', 'udakaṃ purāṇaṃ hoti'),
             (12, '420', 'purāṇamallī'), (5, '181', 'uṭṭhite aruṇe channā hoti')]
PLACE_WORDS = 'jetavane anāthapiṇḍikassa ārāme'          # the place, not the man: taken out before the search
# (pattern, the form shown, in English)
NAMES = [(r'chabbaggiy', 'chabbaggiyā bhikkhū', 'the bhikkhus of the group of six'),
         (r'paṇḍukalohitak', 'paṇḍukalohitakā bhikkhū', 'the Paṇḍuka-Lohitaka bhikkhus'),
         (r'assajipunabbasuk', 'assajipunabbasukā', 'the Assaji-Punabbasuka bhikkhus'),
         (r'mettiyabhūmajak', 'mettiyabhūmajakā bhikkhū', 'the Mettiya-Bhūmajaka bhikkhus'),
         (r'devadatt', 'devadatto', 'Devadatta'),
         (r'ānand', 'ānando', 'Ānanda'),
         (r'upāl', 'upāli', 'Upāli'),
         (r'sāriputt', 'sāriputto', 'Sāriputta'),
         (r'mahākassap', 'mahākassapo', 'Mahākassapa'),
         (r'anuruddh', 'anuruddho', 'Anuruddha'),
         (r'udāy', 'udāyī', 'Udāyī'),
         (r'upanand(?!hi)', 'upanando sakyaputto', 'Upananda the Sakyan'),
         (r'chann', 'channo', 'Channa'),
         (r'dabb', 'dabbo mallaputto', 'Dabba Mallaputta'),
         (r'sudhamm', 'sudhammo', 'Sudhamma'),
         (r'ariṭṭh', 'ariṭṭho', 'Ariṭṭha'),
         (r'mahāpajāpat', 'mahāpajāpati gotamī', 'Mahāpajāpatī Gotamī'),
         (r'anāthapiṇḍik', 'anāthapiṇḍiko gahapati', 'Anāthapiṇḍika the householder'),
         (r'visākh', 'visākhā migāramātā', 'Visākhā, Migāra’s mother'),
         (r'bimbisār', 'rājā māgadho seniyo bimbisāro', 'King Seniya Bimbisāra of Magadha'),
         (r'ajātasatt', 'ajātasattu', 'Ajātasattu'),
         (r'purāṇ', 'purāṇo', 'Purāṇa'),
         (r'revat', 'revato', 'Revata'),
         (r'sabbakām', 'sabbakāmī', 'Sabbakāmī'),
         (r'vajjiputtak', 'vajjiputtakā bhikkhū', 'the Vajjiputtaka bhikkhus')]
FORMS = {'chabbaggiy': {'chabbaggiyā', 'chabbaggiye', 'chabbaggiyānaṃ'},
         'paṇḍukalohitak': {'paṇḍukalohitakā', 'paṇḍukalohitakānaṃ', 'paṇḍukalohitakehi'},
         'assajipunabbasuk': {'assajipunabbasukā', 'assajipunabbasukānaṃ', 'assajipunabbasukehi', 'assajipunabbasuke'},
         'mettiyabhūmajak': {'mettiyabhūmajakā', 'mettiyabhūmajakānaṃ', 'mettiyabhūmajake'},
         'devadatt': {'devadatto', 'devadattassa', 'devadatta', 'devadattova', 'devadattaṃ', 'devadattoti',
                      'devadattenā', 'devadattena'},
         'ānand': {'ānando', 'ānandaṃ', 'ānanda', 'ānandassa', 'ānandena'},
         'upāl': {'upāli', 'upālissa', 'upālikappakena', 'upāliṃ'},
         'sāriputt': {'sāriputtamoggallāne', 'sāriputtā', 'sāriputtamoggallānā', 'sāriputtamoggallānappamukho',
                      'sāriputto', 'sāriputtena', 'sāriputtassa', 'sāriputtaṃ', 'sāriputta', 'sāriputtamoggallānehi',
                      'sāriputtamoggallānānañcā', 'sāriputtamoggallānānampi', 'sāriputtamoggallāneva'},
         'mahākassap': {'mahākassapo', 'mahākassapaṃ', 'mahākassapena'},
         'anuruddh': {'anuruddho', 'anuruddhaṃ', 'anuruddha', 'anuruddhassa'},
         'udāy': {'udāyī', 'udāyissa', 'udāyinā', 'udāyiṃ'},
         'upanand': {'upanando', 'upananda', 'upanandaṃ'},
         'chann': {'channassa', 'channaṃ', 'channa', 'channo', 'channopi', 'channena'},
         'dabb': {'dabbena', 'dabbassa', 'dabbo', 'dabba', 'dabbaṃ'},
         'sudhamm': {'sudhammo', 'sudhammaṃ', 'sudhammena', 'sudhammassa', 'sudhamma'},
         'ariṭṭh': {'ariṭṭhassa', 'ariṭṭho', 'ariṭṭhaṃ', 'ariṭṭha'},
         'mahāpajāpat': {'mahāpajāpati', 'mahāpajāpatiṃ', 'mahāpajāpatī', 'mahāpajāpatiyā'},
         'anāthapiṇḍik': {'anāthapiṇḍikassa', 'anāthapiṇḍiko', 'anāthapiṇḍikena', 'anāthapiṇḍikaṃ'},
         'visākh': {'visākhā', 'visākhaṃ'},
         'bimbisār': {'bimbisārassa', 'bimbisārena', 'bimbisāro'},
         'ajātasatt': {'ajātasattu', 'ajātasattuṃ', 'ajātasattussa', 'ajātasattunā'},
         'purāṇ': {'purāṇaṃ', 'purāṇo', 'purāṇa'},
         'revat': {'revato', 'revataṃ', 'revatassa', 'revatena'},
         'sabbakām': {'sabbakāmī', 'sabbakāmiṃ', 'sabbakāmissa'},
         'vajjiputtak': {'vajjiputtakā', 'vajjiputtake', 'vajjiputtakānaṃ'}}
def stem(pat): return re.match(r'[^\\(\[]+', pat).group(0)

# the counts the map's sentences and tables state, read on 2026-12-09; a change in the sources stops the script here
EXPECT = {
    'guides': 150,
    'guides_per_page': [22, 6, 8, 6, 8, 17, 15, 14, 15, 11, 7, 11, 4, 6],
    'heads_per_page': [49, 5, 21, 5, 9, 23, 1, 27, 11, 14, 10, 5, 3, 2],
    'khandhakas': 12,
    'uddana_lines': {1: 68, 2: 19, 5: 10, 7: 101, 8: 80, 9: 9, 10: 167, 11: 38, 12: 81, 13: 16, 14: 6},
    'kamma_acts': 7,
    'bhanavara': {7: ['Dutiya'], 8: ['Paṭhama', 'Dutiya', 'Tatiya'], 9: ['Paṭhama', 'Dutiya', 'Tatiya'],
                  10: ['Paṭhama', 'Dutiya'], 11: ['Paṭhama', 'Dutiya'], 12: ['Paṭhama', 'Dutiya', 'Tatiya'],
                  14: ['Paṭhama', 'Dutiya']},
    'settings': 25,
    'places': [('sāvatthiyaṃ', 'jetavane anāthapiṇḍikassa ārāme', 9), ('rājagahe', 'veḷuvane kalandakanivāpe', 5),
               ('kosambiyaṃ', 'ghositārāme', 3), ('vesāliyaṃ', 'mahāvane kūṭāgārasālāyaṃ', 3),
               ('sāvatthiyaṃ', 'pubbārāme migāramātu pāsāde', 1), ('sakkesu', 'kapilavatthusmiṃ nigrodhārāme', 1),
               ('bhaggesu', 'susumāragire bhesakaḷāvane migadāye', 1), ('āḷaviyaṃ', 'aggāḷave cetiye', 1),
               ('anupiyāyaṃ', 'anupiyaṃ nāma mallānaṃ nigamo', 1)],
    'no_setting': [4, 5, 13, 14],
    'anujanami': [0, 14, 0, 0, 0, 7, 221, 153, 0, 5, 1, 77, 0, 0],
    'na_bhikkhave': [0, 69, 0, 0, 0, 2, 84, 25, 0, 4, 1, 54, 0, 0],
    'classes': {'dukkaṭa': [0, 5, 0, 0, 0, 2, 85, 26, 0, 4, 2, 56, 0, 0],
                'thullaccaya': [0, 0, 0, 0, 0, 0, 1, 14, 0, 0, 0, 0, 0, 0]},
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
        heads = []                                     # (label, heading, kind): 'over' first where there are two
        for u in units:
            if u.get('over'):
                heads += [(u['label'], h, 'over') for h in u['over']]
            if u.get('title'):
                heads.append((u['label'], u['title'], 'title'))
        centre = [(u['label'], l) for u in units for st in u['stanzas'] for k, l in st if k == 'centre']
        G = bd_vin.units(d)
        for g in G:                                    # the heading a guide begins under
            k = [u['label'] for u in units].index(g['labels'][0])
            cu = next(x for x in reversed(units[:k + 1]) if x.get('title'))
            g['head'] = cu['title']
            g['words'] = sum(cst_vin.words(paras[l]) for l in g['labels'])
        si, pa, kanda = build_site.names(d['book'], s['mn'])
        P.append(dict(s=s, mn=s['mn'], href=s['href'], si=si, pa=pa, d=d, units=units, paras=paras, heads=heads,
                      centre=centre, G=G, words=sum(cst_vin.words(v) for v in paras.values()),
                      text=' '.join(paras.values()), end=list(d['end']['pali'])))
    assert [len(p['G']) for p in P] == E['guides_per_page'] and sum(len(p['G']) for p in P) == E['guides']
    assert [sum(1 for h in p['heads'] if h[2] == 'title') for p in P] == E['heads_per_page'], [len(p['heads']) for p in P]
    # ---- the close of each khandhaka (pages 3 and 4 are the Samuccaya's first two parts: no close)
    K = []
    for p in P:
        L = p['end']
        if p['mn'] in (3, 4):
            assert L == [], p['mn']; continue
        k = len(K)
        nm = re.sub(r'ṃ$', '', re.sub(r'^\d+\. ', '', p['d']['cst_head']))   # "Kammakkhandhaka"
        if p['mn'] == 6:
            assert L == [f'{nm}ṃ niṭṭhitaṃ catutthaṃ.'], L
            K.append(dict(p=p, ordline=L[0], vat=None, verse=[], close=L[0])); continue
        assert L[0] == f'{nm[:-1]}o {ORD[k]}.', (L[0], nm)
        i = L.index('Tassuddānaṃ –')
        vat = L[1] if i == 2 else None
        if p['mn'] in VATTHU:
            w, num = VATTHU[p['mn']]
            assert vat in (f'Imamhi khandhake vatthū {w}.', f'Imasmiṃ khandhake vatthū {w}.'), vat
        else:
            assert vat is None and i == 1, p['mn']
        ends = [l for l in L[i + 1:] if re.search(r'niṭṭhit[oaā]ṃ?\.$', l)]
        close = ends[0]
        assert close in (f'{nm}ṃ niṭṭhitaṃ.', f'{nm[:-1]}o niṭṭhito.'), close
        verse = [NOTE.sub('', l).strip() for l in L[i + 1:L.index(close)]]
        assert len(verse) == E['uddana_lines'][p['mn']], (p['mn'], len(verse))
        K.append(dict(p=p, ordline=L[0], vat=vat, verse=verse, close=close, after=L[L.index(close) + 1:]))
    assert len(K) == E['khandhakas'] and [k['p']['mn'] for k in K] == [1, 2, 5] + list(range(6, 15))
    assert K[-1]['after'] == ['Cūḷavaggo (cullavaggo (sī.)) niṭṭhito.', 'Cūḷavaggapāḷi niṭṭhitā.']
    assert all(not k.get('after') for k in K[:-1])
    # restatements inside two verses
    vv = next(k for k in K if k['p']['mn'] == 10)['verse']
    assert 'Ekūnavīsati vatthū, vattā cuddasa khandhake.' in vv
    kv = next(k for k in K if k['p']['mn'] == 7)['verse']
    assert kv[-4] == 'Evaṃ dasasatā vatthū, vinaye khuddakavatthuke;'
    # the stated numbers set beside the text's own marks: the Kamma's seven acts, the Vatta's fourteen duties
    acts = [l for _, l in P[0]['centre'] if re.search(r'kammaṃ niṭṭhitaṃ (' + '|'.join(ORDN) + r')\.$', l)]
    assert len(acts) == E['kamma_acts'] == VATTHU[1][1] and [l.split()[-1][:-1] for l in acts] == ORDN, acts
    vh = [h for _, h, kd in P[9]['heads'] if kd == 'title']
    assert len(vh) == 14 and all(re.match(rf'{i}\. \w+vattakathā$', h) for i, h in enumerate(vh, 1)), vh
    # ---- the centred lines inside the khandhakas
    for p in P:
        bh = [l for _, l in p['centre'] if 'bhāṇavāro' in l]
        assert all(re.fullmatch(r'(Paṭhama|Dutiya|Tatiya)bhāṇavāro niṭṭhito\.', l) for l in bh), bh
        p['bhana'] = [(lab, l) for lab, l in p['centre'] if 'bhāṇavāro' in l]
        p['secend'] = [(lab, l) for lab, l in p['centre'] if 'bhāṇavāro' not in l and CENTRE_END.search(l)]
        p['bhana_heads'] = [h for _, h, _ in p['heads'] if 'bhāṇavāro' in h]
    got = {p['mn']: [l.split('bhāṇavāro')[0] for _, l in p['bhana']] for p in P if p['bhana']}
    assert got == E['bhanavara'], got
    # ---- where the Blessed One stays
    S = []
    for p in P:
        for lab, t in p['paras'].items():
            for m in SETTING.finditer(t):
                S.append(dict(p=p, lab=lab, how=m.group(1), a=m.group(2), b=m.group(3)))
    assert len(S) == E['settings'], len(S)
    assert [p['mn'] for p in P if not any(x['p'] is p for x in S)] == E['no_setting']
    assert all(next(x for x in S if x['p'] is p)['how'].startswith('Tena') and
               p['paras'][next(x for x in S if x['p'] is p)['lab']].lstrip().startswith('Tena samayena buddho bhagavā')
               for p in P if p['mn'] not in E['no_setting'] and p['mn'] not in (3,))
    places = []
    for a, b, k in E['places']:
        v = [x for x in S if (x['a'], x['b']) == (a, b)]
        assert len(v) == k, (a, b, len(v))
        places.append((a, b, v))
    assert sum(len(v) for *_, v in places) == len(S)
    # the reported settings on page 14 are inside speech
    assert sum(1 for t in P[13]['paras'].values() for _ in re.finditer(r'‘Ekamidaṃ, āvuso, samayaṃ bhagavā \S+ viharati', t)) == 2
    assert [l for l, t in P[13]['paras'].items() if '‘Ekamidaṃ, āvuso, samayaṃ bhagavā' in t] == ['447', '448', '449']
    assert 'vassasataparinibbute bhagavati' in P[13]['paras']['446'] and 'sattāhaparinibbuto' in P[12]['paras']['437']
    assert [x['lab'] for x in S if x['p']['mn'] in (1, 6) and x['lab'] not in ('1', '185')] == ['46', '56', '65', '189']
    # ---- allowances, prohibitions, offences
    for p in P:
        p['anuj'] = len(re.findall(r'[Aa]nujānāmi,? bhikkhave', p['text']))
        p['na'] = len(re.findall(r'\b[Nn]a,? bhikkhave,', p['text']))
        p['cl'] = {c: len(re.findall(pat, p['text'])) for c, pat in CLASSES}
        assert not re.search(OTHER_CLASSES, p['text']), p['mn']
    assert [p['anuj'] for p in P] == E['anujanami'] and [p['na'] for p in P] == E['na_bhikkhave']
    assert {c: [p['cl'][c] for p in P] for c, _ in CLASSES} == E['classes'], {c: [p['cl'][c] for p in P] for c, _ in CLASSES}
    # ---- names
    for pg, lab, w in NOT_NAMES:
        assert w in P[pg - 1]['paras'][lab], (pg, lab, w)
    N = []
    for pat, shown, en in NAMES:
        k = stem(pat)
        hits, found = [], set()
        for p in P:
            for lab, t in p['paras'].items():
                t = t.replace(PLACE_WORDS, '')
                for pg, l2, w in NOT_NAMES:
                    if (pg, l2) == (p['mn'], lab):
                        t = t.replace(w, '')
                f = {m.group(0) for m in re.finditer(rf'\b{pat}\w*', t.lower())}
                if f:
                    found |= f; hits.append((p, lab))
        assert found == FORMS[k], (k, found ^ FORMS[k])
        N.append((shown, en, hits))
    return dict(P=P, K=K, S=S, places=places, N=N)

def check_shared(heads, shared, G):
    """The mind map's headings on two pages or more: only the recitation sections' headings "Dutiyabhāṇavāro" (pages
    12, 14) and "Tatiyabhāṇavāro" (pages 8, 12; on pages 8 and 9 the others stand over a section heading), general labels over different texts; no lines drawn. The
    stock sections of the acts (pages 1 and 6) do not name leaves on two pages: no guide of page 6 begins under one."""
    assert shared == ['Dutiyabhāṇavāro', 'Tatiyabhāṇavāro'], shared
    assert sorted(heads['Dutiyabhāṇavāro']) == [12, 14] and sorted(heads['Tatiyabhāṇavāro']) == [8, 12], heads
    assert all(len(pp) == 1 for h, pp in heads.items() if h not in shared)

def mind_note(B, n_leaves, shared, G):
    """The mind map's opening note; its numbers are the map's own."""
    assert len(B) == 14 and n_leaves == EXPECT['guides']
    assert [len(b['L']) for b in B] == EXPECT['guides_per_page']
    return (f'The fourteen pages of the Cūḷavagga branch out from the centre: its twelve khandhakas, a page each, but '
            f'the Samuccayakkhandhaka in three parts at the edition’s numbered headings (pages 3–5). A leaf stands for '
            f'each of the book’s {n_leaves} study guides, parts divided at the edition’s '
            f'section headings and, where it has few, at the khandhaka’s own turns. A leaf gives the heading the guide '
            f'begins under, as the edition gives it but without its number and its variant notes, then the English '
            f'name its guide gives it and the paragraphs it covers (§), and it opens the guide. '
            f'Only the headings of the recitation sections, “{T("Dutiyabhāṇavāro")}” and “{T("Tatiyabhāṇavāro")}”, '
            f'name leaves on more than one page, each time over a different text, so the map draws no lines between '
            f'leaves; the master map lists every guide in its table of the guides one by one.')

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
    nh = sum(1 for p in P for h in p['heads'] if h[2] == 'title')
    # ---- the pages
    prow = []
    for p in P:
        labs = list(p['paras'])
        part = p['d'].get('part')
        kh = re.sub(r'^\d+\. ', '', p['d']['cst_head'])
        prow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a><span class="pa">{esc(p["pa"])}</span>'
                    f'<span class="sm">{esc(p["s"]["content"]["title_en"])}</span></td>'
                    f'<td class="n">{p["d"]["cst_head"].split(".")[0]}{f" ({part[0]} of {part[1]})" if part else ""}</td>'
                    f'<td class="n">§{G.frange(labs[0], labs[-1])}</td>'
                    f'<td class="n">{sum(1 for h in p["heads"] if h[2] == "title")}</td>'
                    f'<td class="n">{len(p["G"])}</td><td class="n">{p["words"]:,}</td></tr>')
    # ---- the close of each khandhaka
    krow = []
    for k in D['K']:
        p = k['p']
        vat = ''
        if k['vat']:
            w, num = VATTHU[p['mn']]
            vat = f'{rf(k["vat"])}<span class="sm">{num}{" topics; 14 duties" if p["mn"] == 10 else " topics"}</span>'
        verse = (f'{len(k["verse"])} lines<span class="sm">{rf(k["verse"][0])} …</span>' if k['verse'] else '—')
        krow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a></td>'
                    f'<td>{rf(k["ordline"])}</td><td>{vat or "—"}</td><td>{verse}</td>'
                    f'<td>{rf(k["close"]) if k["close"] != k["ordline"] else "—"}</td></tr>')
    # ---- centred lines
    crow = []
    for p in P:
        if not (p['bhana'] or p['secend']):
            continue
        bh = ' · '.join(f'{ulink(p, lab)} {rf(l)}' for lab, l in p['bhana']) or '—'
        bhh = ', '.join(rf(h) for h in p['bhana_heads']) or '—'
        crow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a></td>'
                    f'<td class="n">{len(p["secend"]) or "—"}</td><td>{bhh}</td><td>{bh}</td></tr>')
    # ---- where
    srow = []
    for x in D['S']:
        p = x['p']
        srow.append(f'<tr><td>{ulink(p, x["lab"])}</td><td>{rf(x["how"])}</td><td>{rf(x["a"] + " … " + x["b"])}</td></tr>')
    wrow = [f'<tr><td>{rf(a + " … " + b)}</td><td class="n">{len(v)}</td>'
            f'<td>{" · ".join(ulink(x["p"], x["lab"]) for x in v)}</td></tr>' for a, b, v in D['places']]
    # ---- allowances
    arow = []
    for p in P:
        arow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a></td>'
                    f'<td class="n">{p["anuj"] or "—"}</td><td class="n">{p["na"] or "—"}</td>'
                    + ''.join(f'<td class="n">{p["cl"][c] or "—"}</td>' for c, _ in CLASSES) + '</tr>')
    tot = lambda f: sum(f(p) for p in P)
    arow.append(f'<tr class="pg"><td></td><td>All pages</td><td class="n">{tot(lambda p: p["anuj"])}</td>'
                f'<td class="n">{tot(lambda p: p["na"])}</td>'
                + ''.join(f'<td class="n">{tot(lambda p, c=c: p["cl"][c])}</td>' for c, _ in CLASSES) + '</tr>')
    # ---- names
    nrow = []
    for shown, en, hits in D['N']:
        pages = []
        for p in P:
            ls = [lab for q, lab in hits if q is p]
            if ls:
                pages.append(f'<a class="num" href="{p["href"]}#p{ls[0]}">{p["mn"]}</a> ({len(ls)})')
        nrow.append(f'<tr><td>{rf(shown)}<span class="sm">{esc(en)}</span></td><td class="n">{len(hits)}</td>'
                    f'<td>{" · ".join(pages)}</td></tr>')
    # ---- the guides one by one
    grow, last = [], None
    for p in P:
        for g in p['G']:
            hd = plain_head(g['head'])
            grow.append(f'<tr{" class=pg" if p["mn"] != last else ""}><td class="n">{p["mn"]}</td>'
                        f'<td><a href="{p["href"]}#p{g["labels"][0]}">{esc(T(hd))}</a><span class="pa">{esc(hd)}</span></td>'
                        f'<td><a class="en" href="{p["href"]}#bd-{g["id"]}">{esc(g["name"] or p["s"]["content"]["title_en"])}</a></td>'
                        f'<td class="n">§{G.frange(g["labels"][0], g["labels"][-1])}</td><td class="n">{g["words"]:,}</td></tr>')
            last = p['mn']
    tiles = ''.join(f'<div class="tile"><b>{v}</b><span>{esc(k)}</span></div>' for v, k in
                    [(len(D['K']), 'khandhakas'), (len(P), 'pages'), (nh, 'section headings'), (ng, 'study guides'),
                     (f'{nwords:,}', 'words of Pāli in the numbered rows')])
    no_set = ', '.join(str(n) for n in EXPECT['no_setting'])
    p1, p10, p7 = P[0], P[9], P[6]
    h = G.head(f'{cfg["pa"]} · master map', f'Master map of the {cfg["pa"]} (Vinaya Piṭaka): its twelve khandhakas, their sections and study guides, as the Chaṭṭha Saṅgāyana edition gives them.', CSS)
    body = f'''<body>
{G.bar(book, 'master-map.html')}<div class="page">
<div class="col">
<header class="top">
  {G.FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Master map</span></div>
  <h1>{cfg["si"]}</h1>
  <p class="note">The Cūḷavagga at a glance: its twelve khandhakas, how each closes, the lines the edition sets inside them, where the Blessed One is said to stay, the allowances and prohibitions they hand down, the names they hold, and the study guides one by one, as the Chaṭṭha Saṅgāyana edition gives them. Every number is counted from the edition’s text as the pages show it, and every Pāli word is checked against it by script. The values of the Pāli numerals, the choice of names and the English are ours.</p>
</header>
<div class="tiles">{tiles}</div>

<section aria-labelledby="p-title"><h2 id="p-title">The fourteen pages</h2>
<p class="note">A khandhaka a page, but the Samuccayakkhandhaka (the third), which is divided at the edition’s own numbered headings into three pages (3–5). “Headings” counts the section headings the edition sets before a numbered paragraph on the page (a recitation section’s heading is counted only where no other heading follows it); “Guides” the study guides. Words are counted in everything the page sets in its numbered rows, without the headings and the page’s closing block.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Khandhaka</th><th scope="col">CST</th><th scope="col">Headings</th><th scope="col">Guides</th><th scope="col">Words</th></tr></thead>
<tbody>{"".join(prow)}</tbody></table></div></section>

<section aria-labelledby="k-title"><h2 id="k-title">How each khandhaka closes</h2>
<p class="note">Each khandhaka but the Samatha closes with a line giving its name and its place in the book (“{esc(T("Kammakkhandhako paṭhamo."))}” … “{esc(T("Sattasatikakkhandhako dvādasamo."))}”, the first to the twelfth, in order), a summary verse (“{esc(T("Tassuddānaṃ –"))}”) that recalls its contents in a few words, and its closing line. Seven also state how many topics (“{esc(T("vatthū"))}”) the khandhaka holds; the Vatta adds its fourteen duties (“{esc(T("vattā cuddasa"))}”) and says both numbers again in its verse, and the Khuddakavatthu’s verse, which states none before it, says near its end “{esc(T("Evaṃ dasasatā vatthū, vinaye khuddakavatthuke"))}”, a thousand topics. The Samatha has only “{esc(T("Samathakkhandhakaṃ niṭṭhitaṃ catutthaṃ."))}”, without a summary verse. After the twelfth the book closes: “{esc(T("Cūḷavaggo niṭṭhito."))}”, “{esc(T("Cūḷavaggapāḷi niṭṭhitā."))}”.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Its place in the book</th><th scope="col">The topics it states</th><th scope="col">Summary verse</th><th scope="col">Closing line</th></tr></thead>
<tbody>{"".join(krow)}</tbody></table></div>
<p class="note">Two of the stated numbers can be set beside marks of the text itself. The Kammakkhandhaka states seven, and it has seven acts, each closed by a centred line with its number, from “{esc(T("Tajjanīyakammaṃ niṭṭhitaṃ paṭhamaṃ."))}” to “{esc(T("Pāpikāya diṭṭhiyā appaṭinissagge ukkhepanīyakammaṃ niṭṭhitaṃ sattamaṃ."))}” (<a href="{p1["href"]}#p10">page 1</a>); the Vattakkhandhaka’s “{esc(T("vattā cuddasa"))}” match its fourteen numbered headings, from “{esc(T("1. Āgantukavattakathā"))}” to “{esc(T("14. Antevāsikavattakathā"))}” (<a href="{p10["href"]}">page 10</a>). The other stated numbers are not counted here: what the edition counts as a topic cannot be read from the text alone.</p>
</section>

<section aria-labelledby="c-title"><h2 id="c-title">The lines set inside the khandhakas</h2>
<p class="note">Among the lines the edition centres inside the khandhakas are short lines that close a section (ending “… {esc(T("niṭṭhitaṃ"))}”, “… {esc(T("niṭṭhito"))}”, “… {esc(T("samattaṃ"))}” and the like), among them the closing lines of the recitation sections (“{esc(T("Paṭhamabhāṇavāro niṭṭhito."))}” …). Some recitation sections also have a numbered heading of their own (“{esc(T("1. Paṭhamabhāṇavāro"))}”). The table gives, for each page that has such lines, how many close a section and which close a recitation section. On page 7 the edition closes only a second recitation section (<a href="{p7["href"]}#p268">§268</a>), with no first before it.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Sections closed</th><th scope="col">Recitation sections headed</th><th scope="col">Recitation sections closed</th></tr></thead>
<tbody>{"".join(crow)}</tbody></table></div></section>

<section aria-labelledby="w-title"><h2 id="w-title">Where the Blessed One stays</h2>
<p class="note">The first ten khandhakas open with the sentence “{esc(T("Tena samayena buddho bhagavā … viharati …"))}”, as do four sections inside them (the Kammakkhandhaka’s fifth to seventh acts, §46, 56, 65; the Samatha’s settlement by memory, §189); after the Blessed One has travelled, the text says where he now stays: “{esc(T("Tatra sudaṃ bhagavā … viharati …"))}”. The {len(D["S"])} sentences in order, in their own words; pages {no_set} have none (pages 4 and 5 go on from the Samuccaya’s first part; the Pañcasatika opens with the news of the Blessed One’s final passing, in Mahākassapa’s words, and the Sattasatika is set a hundred years after it, “{esc(T("vassasataparinibbute bhagavati"))}”; on page 14 Yasa recalls the Blessed One’s stays only in his own words, “{esc(T("Ekamidaṃ, āvuso, samayaṃ bhagavā …"))}”, §447–449).</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page and paragraph</th><th scope="col">The sentence opens</th><th scope="col">The place</th></tr></thead>
<tbody>{"".join(srow)}</tbody></table></div>
<p class="note">The places, counted:</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">The place, in the sentence’s words</th><th scope="col">Times</th><th scope="col">Page and paragraph</th></tr></thead>
<tbody>{"".join(wrow)}</tbody></table></div></section>

<section aria-labelledby="a-title"><h2 id="a-title">Allowances, prohibitions and offences</h2>
<p class="note">The words of the Blessed One’s rulings, counted page by page: “{esc(T("anujānāmi, bhikkhave"))}” (I allow, bhikkhus), “{esc(T("na, bhikkhave,"))}” (not, bhikkhus, …), and the offences assigned in the words “{esc(T("āpatti dukkaṭassa"))}” and “{esc(T("āpatti thullaccayassa"))}” (also where the words run into a closing “{esc(T("ti"))}”, “{esc(T("āpatti dukkaṭassāti"))}”); no other class is assigned in these words in the book. These count the words where they stand, not the rulings: one ruling may hold the words twice, and a ruling told in other words, or left out where the edition abridges (“…pe…”), is not counted.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">“I allow”</th><th scope="col">“Not, bhikkhus”</th><th scope="col">Dukkaṭa</th><th scope="col">Thullaccaya</th></tr></thead>
<tbody>{"".join(arow)}</tbody></table></div></section>

<section aria-labelledby="n-title"><h2 id="n-title">Who the khandhakas name</h2>
<p class="note">{len(NAMES)} names, each searched for in the whole text, and the paragraphs where it stands (the number of paragraphs on each page in brackets; the page number opens the first). The {len(NAMES)} are our choice among the names the book holds. The table says only that the name stands there, not what part its bearer has. Words that only look like a name are not counted: “{esc(T("channaṃ"))}” (a roof, covered) on pages 9 and 11, “{esc(T("channā"))}” (concealed) on page 5, “{esc(T("dabbā"))}” (the wise) in the Blessed One’s words to Dabba on pages 6 and 7, “{esc(T("purāṇaṃ"))}” (old water) on page 7 and “{esc(T("purāṇamallī"))}” (a former wrestler) on page 12; nor is Anāthapiṇḍika’s name where it is only part of the place, “{esc(T(PLACE_WORDS))}”.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Name</th><th scope="col">Paragraphs</th><th scope="col">Pages</th></tr></thead>
<tbody>{"".join(nrow)}</tbody></table></div></section>

<section aria-labelledby="g-title"><h2 id="g-title">The study guides one by one</h2>
<p class="note">The book’s {ng} study guides in order: the heading of the edition each begins under (without its number and its variant notes), the English name the guide gives its part, which opens the guide, the paragraphs it covers and the words of Pāli in them. On page 7 the edition has one heading, “{esc(T("Khuddakavatthūni"))}”, over the whole khandhaka.</p>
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
