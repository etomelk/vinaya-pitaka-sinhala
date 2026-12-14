"""The master map of the Pārājikapāḷi (tools/gen_maps.py calls master), the note of its mind map (mind_note) and what
its mind map's shared headings are (check_shared). Written 2026-12-08 (autopilot) on the pattern of tools/maps_pct.py.

Everything is computed from the page data (data/prj/vagga-<n>.json, CST's text as the pages show it) and the study
guides' part names (data/divisions/prj.json); every count the map's sentences state and every Pāli word a table is
built on is asserted here (EXPECT), so a change in the sources stops the script instead of changing the map silently.

A "rule" here is the text under one CST rule heading: the four pārājikas and thirteen saṅghādisesas (pages 2–18, a
rule a page: the page's own heading; the sections inside a rule, "Sudinnabhāṇavāro" … "Vinītavatthu", are not rules),
the two aniyatas (page 19) and the thirty nissaggiyas (pages 20–22, ten a page): 49 rules. Page 1, the Verañjakaṇḍa,
has no rule; it is a row of its own in the table of the units ("units" = the 49 rules and page 1). A rule may have
several study guides (the long rules are divided at their own turns): 109 guides in all.

The tables:
- the pages: chapter, §, rules, the edition's section subheads, guides, words;
- the recitation formulas: the number each states (NUM, read by hand) beside the rule headings set out; the
  saṅghādisesas' "nava paṭhamāpattikā, cattāro yāvatatiyakā" beside the four rules that fall only after the third
  admonition; the chapters' opening line "Ime kho panāyasmanto …" (in three of the four; the Pārājika has none);
- the summary verses of the chapters and vaggas ("Tassuddānaṃ –"), and the vaggas' closing lines;
- the decided cases (Vinītavatthu) of pages 2–10: their §, words and the summary verse under their subhead;
- the rules one by one: heading, the guides' English names, §, words, the offence classes the text assigns in the
  words "āpatti …ssa" (and "nissaggiyaṃ pācittiyaṃ"), the rule's own closing line, the names (NAMES) its occasion has;
- who the occasions name: NAMES searched by a pattern in a rule's occasion (its text before the first "sikkhāpadaṃ
  uddiseyyātha"); every word form a pattern finds is asserted (FORMS), read 2026-12-08;
- where the occasions are set: the sentence "Tena samayena buddho bhagavā … viharati …";
- the rules handed down more than once (the successive wordings asserted to differ);
- the parts of a rule, each found by its own words and counted over the 49 rules.
"""
import re, os
from translit import translit as T
import cst_vin, bd_vin, build_site
from maps_bhi import NOTE, CSS

OPEN = re.compile(r'Ten[ae] samayena buddho bhagavā (\S+) viharati ([^.]+)\.')   # §459 prints "Tene" (CST-116)
GIVEN = re.compile(r'sikkhāpadaṃ,? uddiseyyātha')
NUM = {'cattāro': 4, 'terasa': 13, 'dve': 2, 'tiṃsa': 30, 'nava': 9}          # read by hand
# offence classes: (name, the words that assign it)
CLASSES = [('pārājika', r'āpatti (?:vācāya, vācāya )?pārājikass(?:a|ā|āti)\b'),
           ('saṅghādisesa', r'āpatti (?:vācāya, vācāya )?saṅghādisesass(?:a|ā|āti)\b'),
           ('thullaccaya', r'āpatti (?:vācāya, vācāya )?thullaccayass(?:a|ā|āti)\b'),
           ('nissaggiya pācittiya', r'nissaggiyaṃ pācittiyaṃ'),
           ('pācittiya', r'āpatti (?:vācāya, vācāya )?pācittiyass(?:a|ā|āti)\b'),
           ('dukkaṭa', r'āpatti (?:vācāya, vācāya )?dukkaṭass(?:a|ā|āti)\b')]
# (pattern searched in the occasion, the form shown: asserted to stand in an occasion, in English)
NAMES = [(r'chabbaggiy', 'chabbaggiyā bhikkhū', 'the bhikkhus of the group of six'),
         (r'udāy', 'udāyī', 'Udāyī'),
         (r'upanand', 'upanando sakyaputto', 'Upananda the Sakyan'),
         (r'ānand', 'ānando', 'Ānanda'),
         (r'channa(?!ṃ upagaccheyya)', 'channo', 'Channa'),
         (r'devadatt', 'devadatto', 'Devadatta'),
         (r'dabb(?!ā evaṃ)', 'dabbo mallaputto', 'Dabba Mallaputta'),
         (r'mettiyabhūmajak', 'mettiyabhūmajakā bhikkhū', 'the Mettiya-Bhūmajaka bhikkhus'),
         (r'bimbisār', 'rājā māgadho seniyo bimbisāro', 'King Seniya Bimbisāra of Magadha'),
         (r'sudinn', 'sudinno kalandaputto', 'Sudinna Kalandaputta'),
         (r'dhaniy', 'dhaniyo kumbhakāraputto', 'Dhaniya the potter’s son'),
         (r'seyyasak', 'seyyasako', 'Seyyasaka'),
         (r'assajipunabbasuk', 'assajipunabbasukā', 'the Assaji-Punabbasuka bhikkhus'),
         (r'pilind[ai]vacch', 'pilindavaccho', 'Pilindavaccha')]
# every word the patterns find in the occasions (read 2026-12-08: all are forms of the name; "channaṃ upagaccheyya"
# (§409, "should go under a roof") and "dabbā evaṃ" (§383, "the wise do not …") are other words, kept out by the
# pattern; "pilindivaccho" (§619) is the edition's misprint, CST-143)
FORMS = {'chabbaggiy': {'chabbaggiyā', 'chabbaggiye', 'chabbaggiyehi', 'chabbaggiyānaṃ'},
         'udāy': {'udāyī', 'udāyiṃ', 'udāyi', 'udāyissa', 'udāyinā'},
         'upanand': {'upanando', 'upananda', 'upanandaṃ', 'upanandassa', 'upanandena'},
         'ānand': {'ānando', 'ānandassa', 'ānandaṃ', 'ānanda'},
         'channa': {'channa', 'channassa', 'channaṃ', 'channo'},
         'devadatt': {'devadatta', 'devadattassa', 'devadattaṃ', 'devadatto'},
         'dabb': {'dabba', 'dabbassa', 'dabbaṃ', 'dabbena', 'dabbo'},
         'mettiyabhūmajak': {'mettiyabhūmajake', 'mettiyabhūmajakā', 'mettiyabhūmajakānaṃ'},
         'bimbisār': {'bimbisārassa', 'bimbisāraṃ', 'bimbisāro'},
         'sudinn': {'sudinna', 'sudinnassa', 'sudinnaṃ', 'sudinnena', 'sudinno', 'sudinnā'},
         'dhaniy': {'dhaniya', 'dhaniyassa', 'dhaniyaṃ', 'dhaniyo'},
         'seyyasak': {'seyyasaka', 'seyyasakassa', 'seyyasakaṃ', 'seyyasako'},
         'assajipunabbasuk': {'assajipunabbasuke', 'assajipunabbasukehi', 'assajipunabbasukā', 'assajipunabbasukānaṃ'},
         'pilind': {'pilindavacchassa', 'pilindavacchaṃ', 'pilindavacchena', 'pilindavaccho', 'pilindivaccho'}}
def stem(pat): return re.match(r'[^\\(\[]+', pat).group(0)
def fkey(pat): return 'pilind' if pat.startswith('pilind') else stem(pat)
# the parts of a rule: (what it is, its words, what is counted)
FRAME = [('The occasion opens with where the Blessed One is staying', 'Tena samayena buddho bhagavā', 'in'),
         ('Complaint: “they complain, grumble and protest”', 'ujjhāyanti khiyyanti vipācenti', 'in'),
         ('Those who complain are “the bhikkhus of few wishes”', 'Ye te bhikkhū appicchā', 'in'),
         ('The Blessed One rebukes', 'Vigarahi buddho bhagavā', 'in'),
         ('The rule is handed down for recitation', 'imaṃ sikkhāpadaṃ uddiseyyātha', 're'),
         ('The word-analysis opens with the rule’s first words', 'Yo panāti', 'in'),
         ('What is no offence', 'Anāpatti', 'in'),
         ('The list of what is no offence ends with the first offender', 'ādikammikassāti', 'in'),
         ('The rule ends with its own closing line', 'rule', 'own')]
CL = re.compile(r'(?<=[.’?!] )([A-ZĀĪŪṬḌṆÑ]\w*(?: \w+)? (?:niṭṭhit\w+|samatt\w+)(?: \w+)?)\.')
ORDS = ['paṭhamaṃ', 'dutiyaṃ', 'tatiyaṃ', 'catutthaṃ', 'pañcamaṃ', 'chaṭṭhaṃ', 'sattamaṃ', 'aṭṭhamaṃ', 'navamaṃ',
        'dasamaṃ', 'ekādasamaṃ', 'dvādasamaṃ', 'terasamaṃ']
# the counts the map's sentences and tables state, read on 2026-12-08; a change in the sources stops the script here
EXPECT = {
    'rules': 49, 'units': 50, 'guides': 109,
    'per_page': [0] + [1] * 17 + [2, 10, 10, 10],
    'guides_per_page': [5, 10, 11, 7, 10, 4, 4, 1, 1, 6, 6, 1, 4, 1, 1, 1, 1, 3, 2, 10, 10, 10],
    'chapters': ['Verañjakaṇḍaṃ', 'Pārājikakaṇḍaṃ', 'Saṅghādisesakaṇḍaṃ', 'Aniyatakaṇḍaṃ', 'Nissaggiyakaṇḍaṃ'],
    'headings': {'Pārājikakaṇḍaṃ': 4, 'Saṅghādisesakaṇḍaṃ': 13, 'Aniyatakaṇḍaṃ': 2, 'Nissaggiyakaṇḍaṃ': 30},
    'formula': [(5, '233', 'cattāro pārājikā', 4), (18, '442', 'terasa saṅghādisesā', 13),
                (19, '458', 'dve aniyatā', 2), (22, '662', 'tiṃsa nissaggiyā pācittiyā', 30)],
    'opening': [(6, '234', 'terasa saṅghādisesā'), (19, '443', 'dve aniyatā'), (20, '459', 'tiṃsa nissaggiyā pācittiyā')],
    'yavatatiya': [15, 16, 17, 18],
    'secs': {2: ['Sudinnabhāṇavāro', 'Makkaṭīvatthu', 'Santhatabhāṇavāro', 'Vinītavatthu']} |
            {n: ['Vinītavatthu'] for n in range(3, 11)},
    'vin': [(2, '67', 5), (3, '132', 10), (4, '180', 6), (5, '223', 8), (6, '263', 3), (7, '281', 2),
            (8, '288', 1), (9, '295', 1), (10, '341', 1)],          # (page, first §, stanzas of its summary verse)
    'uddana': [(5, 'Pārājikakaṇḍaṃ niṭṭhitaṃ.', None, 2), (18, 'Saṅghādisesakaṇḍaṃ niṭṭhitaṃ.', None, 4),
               (19, 'Aniyatakaṇḍaṃ niṭṭhitaṃ.', None, 2), (20, None, 'Kathinavaggo paṭhamo.', 2),
               (21, None, 'Kosiyavaggo dutiyo.', 2), (22, 'Nissaggiyakaṇḍaṃ niṭṭhitaṃ.', 'Pattavaggo tatiyo.', 2)],
    'frame': [47, 41, 41, 41, 49, 26, 47, 46, 49],
    'names': [12, 9, 8, 4, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1], 'no_name': 6,
    'places': [('sāvatthiyaṃ', 'jetavane anāthapiṇḍikassa ārāme', 30), ('rājagahe', 'veḷuvane kalandakanivāpe', 8),
               ('vesāliyaṃ', 'mahāvane kūṭāgārasālāyaṃ', 3), ('kosambiyaṃ', 'ghositārāme', 2),
               ('sakkesu', 'kapilavatthusmiṃ nigrodhārāme', 2), ('rājagahe', 'gijjhakūṭe pabbate', 1),
               ('āḷaviyaṃ', 'aggāḷave cetiye', 1), ('vesāliyaṃ', 'gotamake cetiye', 1)],
    'multi': [(2, '24', 3), (3, '84', 2), (4, '162', 2), (5, '193', 2), (6, '234', 2), (10, '296', 2), (20, '459', 2),
              (20, '471', 2), (20, '508', 2), (20, '515', 2), (21, '557', 2), (22, '598', 2)],
    'classes': {'pārājika': 4, 'saṅghādisesa': 13, 'thullaccaya': 11, 'nissaggiya pācittiya': 30, 'pācittiya': 1,
                'dukkaṭa': 44},
}

def rules_of(s):
    """The rules of a page: [{first, last, title (CST's rule heading), paras: {label: text}, secs: [(label, subhead)],
    stanzas: [units' stanzas]}]. On a rule page the heading is the page's; a section subhead is not a rule."""
    d = s['data']
    out = []
    for r in d['rows']:
        for u in r['cst']:
            t = NOTE.sub('', cst_vin.plain(' '.join(x for st in u['stanzas'] for _, x in st)))
            ti = u.get('title')
            rule_t = bool(ti and re.match(r'\d+\. ', ti))
            if not out or rule_t:
                out.append({'first': u['label'], 'title': ti if rule_t else d['cst_head'], 'paras': {}, 'secs': [],
                            'units': []})
            if ti and not rule_t:
                out[-1]['secs'].append((u['label'], ti))
            out[-1]['paras'][u['label']] = t; out[-1]['last'] = u['label']; out[-1]['units'].append(u)
    for x in out:
        x['text'] = ' '.join(x['paras'].values())
    return out

def guides_of(s, R):
    G = bd_vin.units(s['data'])
    for x in R:
        x['guides'] = [g for g in G if g['labels'][0] in x['paras']]
    assert sum(len(x['guides']) for x in R) == len(G)
    assert all(x['guides'] and x['guides'][0]['labels'][0] == x['first'] for x in R), s['mn']
    return G

def given(x):
    """The successive wordings of the rule: what follows each "sikkhāpadaṃ uddiseyyātha" up to its "ti."."""
    return [m.group(1).strip() for m in re.finditer(r'sikkhāpadaṃ,? uddiseyyātha\s*[–.]?\s*(.*?)’’n?ti\.', x['text'])]

def uddana_verse(units):
    """The Vinītavatthu's summary verse: the stanzas after the subhead "Vinītavatthuuddānagāthā" (variant notes dropped)."""
    for u in units:
        sts = u['stanzas']
        for i, st in enumerate(sts):
            if st and tuple(st[0]) == ('subhead', 'Vinītavatthuuddānagāthā'):
                v = []
                for st2 in sts[i + 1:]:
                    if not st2[0][0].startswith('gatha'):
                        break
                    v.append([NOTE.sub('', l).strip() for _, l in st2])
                return u['label'], v
    return None, []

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
            x['rule'] = s['mn'] > 1
            x['n_given'] = len(GIVEN.findall(t))
            m = GIVEN.search(t)
            x['occ'] = t[:m.start()].lower() if m else ''
            m = OPEN.search(t[:m.start()] if x['rule'] else t)
            x['place'] = (m.group(1), m.group(2)) if m else None
            x['classes'] = [c for c, p in CLASSES if re.search(p, t)]
            cls = CL.findall(t)
            x['closing'] = next((c for c in reversed(cls) if not re.match(r'(Pārājikaṃ|Terasakaṃ|\w+kaṇḍaṃ) ', c)), None)
            x['names'] = []
            for pat, _, _ in NAMES:
                st, k = stem(pat), fkey(pat)
                found = {mm.group(0) for mm in re.finditer(rf'\b{pat}\w*', x['occ'])}
                if found:
                    assert found <= FORMS[k], (s['mn'], x['first'], found - FORMS[k])
                    x['names'].append(pat)
            U.append(x)
    E = EXPECT
    R = [x for x in U if x['rule']]
    assert len(U) == E['units'] and len(R) == E['rules'] and ng == E['guides'], (len(U), len(R), ng)
    assert [sum(1 for x in R if x['page'] == s['mn']) for s in SU] == E['per_page']
    assert [sum(len(x['guides']) for x in U if x['page'] == s['mn']) for s in SU] == E['guides_per_page']
    assert all(x['n_given'] >= 1 for x in R) and U[0]['n_given'] == 0
    for _, shown, _ in NAMES:
        assert any(shown in x['occ'] for x in R), shown
    # chapters and their headings
    kandas = []
    for x in U:
        if x['kanda'] not in kandas: kandas.append(x['kanda'])
    assert kandas == E['chapters'], kandas
    heads = {k: sum(1 for x in R if x['kanda'] == k) for k in kandas[1:]}
    assert heads == E['headings'], heads
    assert all(re.match(r'\d+\. ', x['title']) for x in R)
    nums = {k: [int(x['title'].split('.')[0]) for x in R if x['kanda'] == k] for k in kandas[1:]}
    assert nums['Nissaggiyakaṇḍaṃ'] == list(range(1, 11)) * 3 and all(v == list(range(1, len(v) + 1)) for k, v in nums.items() if k != 'Nissaggiyakaṇḍaṃ')
    # sections
    secs = {x['page']: [t for _, t in x['secs']] for x in R if x['secs']}
    assert secs == E['secs'], secs
    # the parts of a rule
    frame = []
    for _, pat, how in FRAME:
        if how == 'in':
            frame.append([x for x in R if pat in x['text']])
        elif how == 're':
            frame.append([x for x in R if GIVEN.search(x['text'])])
        else:
            frame.append([x for x in R if x['closing']])
    assert [len(f) for f in frame] == E['frame'], [len(f) for f in frame]
    by = {(x['page'], x['first']): x for x in U}
    # the two rules without "Tena samayena buddho bhagavā": the first pārājika (Sudinna's story; the setting is
    # given at the close of the Verañjakaṇḍa) and §459 ("Tene samayena", CST-116)
    assert [(x['page'], x['first']) for x in R if x not in frame[0]] == [(2, '24'), (20, '459')]
    assert by[(2, '24')]['text'].startswith('Tena kho pana samayena vesāliyā avidūre kalandagāmo nāma atthi.')
    assert U[0]['text'].endswith('Tatra sudaṃ bhagavā vesāliyaṃ viharati mahāvane kūṭāgārasālāyanti. Verañjabhāṇavāro niṭṭhito.')
    assert 'Tene samayena buddho bhagavā vesāliyaṃ viharati gotamake cetiye.' in by[(20, '459')]['paras']['459']
    # no "Anāpatti" in the aniyatas; "ādikammikānanti" (plural) in the eleventh saṅghādisesa
    assert [(x['page'], x['first']) for x in R if x not in frame[6]] == [(19, '443'), (19, '452')]
    assert [(x['page'], x['first']) for x in R if x not in frame[7]] == [(16, '417'), (19, '443'), (19, '452')]
    assert by[(16, '417')]['text'].endswith('vedanāṭṭānaṃ, ādikammikānanti. Bhedānuvattakasikkhāpadaṃ niṭṭhitaṃ ekādasamaṃ.')
    # the rules' own closing lines: the name, and in the Saṅghādisesa and Nissaggiya the ordinal in its chapter or
    # vagga (but §502); the pārājikas "… samattaṃ", the aniyatas "Paṭhamo/Dutiyo aniyato niṭṭhito"
    for x in R:
        c = x['closing']; nm = re.sub(r'^\d+\. ', '', x['title'])
        if x['kanda'] == 'Pārājikakaṇḍaṃ':
            assert c == f'{nm} samattaṃ', c
        elif x['kanda'] == 'Aniyatakaṇḍaṃ':
            assert c == ['Paṭhamo aniyato niṭṭhito', 'Dutiyo aniyato niṭṭhito'][int(x['title'][0]) - 1], c
        else:
            k = int(x['title'].split('.')[0])
            want = f'{nm} niṭṭhitaṃ {ORDS[k - 1]}'
            if (x['page'], x['first']) == (20, '459'):
                assert c == 'Kathinasikkhāpadaṃ niṭṭhitaṃ paṭhamaṃ'        # the heading "Paṭhamakathina…"
            elif (x['page'], x['first']) == (20, '497'):
                assert c == 'Tatiyakathinasikkhāpadaṃ niṭṭhitaṃ'          # no ordinal
            else:
                assert c == want, (c, want)
    # names
    names = [[x for x in R if p in x['names']] for p, _, _ in NAMES]
    assert [len(v) for v in names] == E['names'], [len(v) for v in names]
    assert sum(1 for x in R if not x['names']) == E['no_name'], sum(1 for x in R if not x['names'])
    assert 'yo channaṃ upagaccheyya, vajjaṃ naṃ phuseyya' in by[(15, '409')]['occ']
    assert 'na kho, dabba, dabbā evaṃ nibbeṭhenti' in by[(13, '380')]['occ']
    # where: the opening sentence of every rule's occasion but the first pārājika's
    places = []
    for a, b, k in E['places']:
        v = [x for x in R if x['place'] == (a, b)]
        assert len(v) == k, (a, b, len(v))
        places.append((a, b, v))
    assert sum(len(v) for *_, v in places) == E['rules'] - 1 and by[(2, '24')]['place'] is None
    assert U[0]['place'] == ('verañjāyaṃ', 'naḷerupucimandamūle mahatā bhikkhusaṅghena saddhiṃ pañcamattehi bhikkhusatehi')
    # rules handed down more than once: each time in other words
    multi = [x for x in R if x['n_given'] > 1]
    assert [(x['page'], x['first'], x['n_given']) for x in multi] == E['multi'], [(x['page'], x['first'], x['n_given']) for x in multi]
    for x in multi:
        g = given(x)
        assert len(g) == x['n_given'] and len(set(g)) == len(g), (x['first'], g)
    classes = {c: sum(1 for x in U if c in x['classes']) for c, _ in CLASSES}
    assert classes == E['classes'], classes
    assert [(x['page'], x['first']) for x in U if 'pācittiya' in x['classes']] == [(4, '162')]
    assert all('nissaggiya pācittiya' in x['classes'] for x in R if x['page'] >= 20)
    assert all(x['kanda'] == 'Pārājikakaṇḍaṃ' for x in R if 'pārājika' in x['classes'])
    assert all(x['kanda'] == 'Saṅghādisesakaṇḍaṃ' for x in R if 'saṅghādisesa' in x['classes'])
    assert not U[0]['classes'] and not any(by[(19, f)]['classes'] for f in ('443', '452'))
    # the recitation formulas, the chapters' opening lines
    formulas = []
    for page, lab, phrase, num in E['formula']:
        x = next(x for x in R if lab in x['paras'])
        assert x['page'] == page and x['paras'][lab].startswith(f'Uddiṭṭhā kho') and f'{phrase} dhammā' in x['paras'][lab], lab
        full = re.match(r'(Uddiṭṭhā kho,? āyasmanto,? ' + phrase + ' dhammā)', x['paras'][lab]).group(1)
        assert NUM[phrase.split()[0]] == num == heads[x['kanda']], phrase
        formulas.append((x, lab, full, num))
    assert len(formulas) == len(heads)
    sd = by[(18, '431')]['paras']['442']
    assert sd.startswith('Uddiṭṭhā kho, āyasmanto, terasa saṅghādisesā dhammā, nava paṭhamāpattikā, cattāro yāvatatiyakā.')
    yt = [x['page'] for x in R if x['kanda'] == 'Saṅghādisesakaṇḍaṃ' and re.search(r'yāvatatiyaṃ samanubhāsitabb[oā] tassa paṭinissaggāya', x['text'])]
    assert yt == E['yavatatiya'] and NUM['nava'] + len(yt) == 13
    opening = []
    for page, lab, phrase in E['opening']:
        p = by[(page, lab)]['paras'][lab]
        m = re.match(r'Ime kho panāyasmanto ' + phrase + r' [Dd]hammā [Uu]ddesaṃ āgacchanti\.', p)
        assert m, (page, lab)
        opening.append((by[(page, lab)], m.group(0)))
    assert [(x['page'], x['first']) for x in R if 'Ime kho panāyasmanto' in x['text']] == [(p, l) for p, l, _ in E['opening']]
    # the summary verses of the chapters and vaggas, and the vaggas' closing lines
    uddana = []
    for page, kend, vend, nst in E['uddana']:
        s = SU[page - 1]
        L = list(s['data']['end']['pali'])
        if page == 22:                                    # the vagga's closing lines stand in §661–662's row
            x = by[(22, '657')]
            L = [l for st in (st for u in x['units'] for st in u['stanzas']) for k, l in st
                 if k in ('centre',) or k.startswith('gatha')]
        i = L.index('Tassuddānaṃ –')
        v = [NOTE.sub('', l).strip() for l in L[i + 1:] if not re.search(r'(niṭṭhit\w*|samatt\w*)\.$', l)]
        assert len(v) == nst, (page, v)                  # nst: the verse's lines
        if kend: assert kend in L, (page, kend)
        if vend: assert vend in L and L.index(vend) < i, (page, vend)
        uddana.append((s, kend, vend, v))
    assert SU[19]['data']['name'] == 'Cīvaravaggo'
    # the decided cases
    vin = []
    for page, lab, nst in E['vin']:
        x = next(x for x in R if x['page'] == page)
        assert (lab, 'Vinītavatthu') in x['secs'], (page, lab)
        vl, v = uddana_verse(x['units'])
        assert len(v) == nst and int(vl) < int(lab), (page, vl, len(v))
        labs = list(x['paras'])
        part = [l for l in labs[labs.index(lab):] if l not in {f[1] for f in E['formula']}]   # not §233's formula
        words = sum(cst_vin.words(x['paras'][l]) for l in part)
        vin.append((x, lab, part[-1], words, v))
    return dict(U=U, R=R, frame=frame, names=names, places=places, multi=multi, classes=classes, heads=heads,
                formulas=formulas, opening=opening, uddana=uddana, vin=vin, kandas=kandas, by=by)

def check_shared(heads, shared, G):
    """The mind map's headings on two pages: only the section subhead "Vinītavatthu" (a guide begins after it on pages
    2–6; on pages 7–10 the decided cases share a guide with what precedes them); no lines drawn."""
    assert shared == ['Vinītavatthu'], shared
    assert sorted(heads['Vinītavatthu']) == list(range(2, 7))
    assert all(len(pp) == 1 for h, pp in heads.items() if h != 'Vinītavatthu')

def mind_note(B, n_leaves, shared, G):
    """The mind map's opening note; its numbers are the map's own."""
    assert len(B) == 22 and n_leaves == EXPECT['guides']
    assert [len(b['L']) for b in B] == EXPECT['guides_per_page']
    return (f'The twenty-two pages of the Pārājikapāḷi branch out from the centre: the Verañjakaṇḍa; the four '
            f'pārājikas and thirteen saṅghādisesas, a page for each rule; the Aniyatakaṇḍa; the Nissaggiya chapter in '
            f'three pages, one for each of its vaggas. A leaf stands for each of the book’s {n_leaves} study guides: '
            f'the long rules have several, divided at their own turns, and the Nissaggiya one for each rule. A leaf '
            f'gives the heading the guide stands under, as the edition gives it but without its number: the rule’s '
            f'heading (on page 1 the chapter’s), or the section subhead inside the rule where the guide begins at or '
            f'after one (“Sudinnabhāṇavāro”, '
            f'“Vinītavatthu” …), so leaves of one page may share it; then the English name its study guide gives it '
            f'and the paragraphs it covers (§), and it opens the guide. The subhead “{T("Vinītavatthu")}” (the decided '
            f'cases) names leaves on {G.build_site.word(5)} pages, over a different rule each time, so the map draws no '
            f'lines between leaves; '
            f'the master map lists every rule in its table of the rules one by one.')

def master(book, SU, G):
    from books import BOOKS
    cfg = BOOKS[book]
    esc = G.esc
    assert len(SU) == cfg['pages'], 'the master map is written for the whole book'
    D = survey(SU)
    U, R, by = D['U'], D['R'], D['by']
    def rf(pa): return f'<span class="rf" lang="pi">{esc(T(pa))}</span>'
    def ulink(x): return f'<a class="num" href="{x["href"]}#p{x["first"]}">{x["page"]} §{x["first"]}</a>'
    nwords = sum(x['words'] for x in U)
    # ---- the pages
    prow = []
    for s in SU:
        ux = [x for x in U if x['page'] == s['mn']]
        si, pa, kanda = build_site.names(book, s['mn'])
        nsec = sum(len(x['secs']) for x in ux)
        prow.append(f'<tr><td class="n">{s["mn"]}</td><td><a href="{s["href"]}">{esc(si)}</a><span class="pa">{esc(pa)}</span>'
                    f'<span class="sm">{esc(s["content"]["title_en"])}</span></td>'
                    f'<td>{rf(kanda) if kanda else "—"}</td>'
                    f'<td class="n">§{G.frange(ux[0]["first"], ux[-1]["last"])}</td>'
                    f'<td class="n">{sum(1 for x in ux if x["rule"])}</td><td class="n">{nsec or "—"}</td>'
                    f'<td class="n">{sum(len(x["guides"]) for x in ux)}</td>'
                    f'<td class="n">{sum(x["words"] for x in ux):,}</td></tr>')
    # ---- the formulas
    frow = []
    for x, lab, full, num in D['formulas']:
        kn = x['kanda']
        op = next((m for y, m in D['opening'] if y['kanda'] == kn), None)
        frow.append(f'<tr><td>{rf(kn)}<span class="pa">{esc(kn)}</span></td>'
                    f'<td>{rf(op) if op else "—"}</td>'
                    f'<td><a class="num" href="{x["href"]}#p{lab}">§{lab}</a> {rf(full)}</td>'
                    f'<td class="n">{num}</td><td class="n">{D["heads"][kn]}</td></tr>')
    # ---- the summary verses
    vrow = []
    for s, kend, vend, v in D['uddana']:
        lines = '<br>'.join(rf(l) for l in v)
        vrow.append(f'<tr><td class="n">{s["mn"]}</td><td><a href="{s["href"]}">{esc(s["si"])}</a></td>'
                    f'<td>{rf(vend) if vend else "—"}</td><td>{lines}</td><td>{rf(kend) if kend else "—"}</td></tr>')
    # ---- the decided cases
    crow = []
    for x, lab, last, words, v in D['vin']:
        crow.append(f'<tr><td class="n">{x["page"]}</td><td><a href="{x["href"]}#p{lab}">{esc(T(re.sub(r"^[0-9]+[.] ", "", x["title"])))}</a>'
                    f'<span class="pa">{esc(x["title"])}</span></td><td class="n">§{G.frange(lab, last)}</td>'
                    f'<td class="n">{words:,}</td><td class="n">{len(v)}</td><td>{rf(v[0][0])} …</td></tr>')
    # ---- the rules one by one
    rows, last = [], None
    for x in U:
        nm = ', '.join(T(next(sh for p, sh, _ in NAMES if p == n)) for n in x['names'])
        head = (f'<a href="{x["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a><span class="pa">{esc(x["title"])}</span>')
        en = '<br>'.join(f'<a class="en" href="{x["href"]}#bd-{g["id"]}">{esc(g["name"] or build_site.content(book, x["page"])["title_en"])}</a>'
                         for g in x['guides'])
        rows.append(f'<tr{" class=pg" if x["page"] != last else ""}><td class="n">{x["page"]}</td><td>{head}</td>'
                    f'<td>{en}</td><td class="n">§{G.frange(x["first"], x["last"])}</td><td class="n">{x["words"]:,}</td>'
                    f'<td>{esc(", ".join(x["classes"])) or "—"}</td>'
                    f'<td>{rf(x["closing"] + ".") if x["closing"] else "—"}</td>'
                    f'<td><span class="rf" lang="pi">{esc(nm)}</span></td></tr>')
        last = x['page']
    # ---- who
    nrow = [f'<tr><td>{rf(shown)}<span class="sm">{esc(en)}</span></td><td class="n">{len(v)}</td>'
            f'<td>{" · ".join(ulink(x) for x in v)}</td></tr>' for (_, shown, en), v in zip(NAMES, D['names'])]
    # ---- where
    wrow = [f'<tr><td>{rf(a + " … " + b)}</td><td class="n">{len(v)}</td>'
            f'<td>{(" · ".join(ulink(x) for x in v) if len(v) < 10 else "every rule not listed below but the first pārājika") if v else "—"}</td></tr>'
            for a, b, v in D['places']]
    # ---- given more than once
    mrow = [f'<tr><td class="n">{x["page"]}</td><td><a href="{x["href"]}#p{x["first"]}">{esc(T(x["title"]))}</a></td>'
            f'<td><a class="en" href="{x["href"]}#bd-{x["guides"][0]["id"]}">{esc(x["guides"][0]["name"] or build_site.content(book, x["page"])["title_en"])}</a></td><td class="n">{x["n_given"]}</td></tr>'
            for x in D['multi']]
    nr = EXPECT['rules']
    trow = [f'<tr><td>{esc(k)}</td><td>{rf(pat) if how != "own" else rf("Paṭhamapārājikaṃ samattaṃ.") + " · " + rf("Sukkavissaṭṭhisikkhāpadaṃ niṭṭhitaṃ paṭhamaṃ.") + " …"}</td><td class="n">{len(v)} of {nr}</td></tr>'
            for (k, pat, how), v in zip(FRAME, D['frame'])]
    cl = D['classes']
    tiles = ''.join(f'<div class="tile"><b>{v}</b><span>{esc(k)}</span></div>' for v, k in
                    [(len(D['kandas']), 'chapters'), (len(SU), 'pages'), (nr, 'training rules'),
                     (sum(len(x['guides']) for x in U), 'study guides'),
                     (f'{nwords:,}', 'words of Pāli in the numbered rows')])
    s1, s459 = SU[0], by[(20, '459')]
    h = G.head(f'{cfg["pa"]} · master map', f'Master map of the {cfg["pa"]} (Vinaya Piṭaka): its chapters and training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them.', CSS)
    body = f'''<body>
{G.bar(book, 'master-map.html')}<div class="page">
<div class="col">
<header class="top">
  {G.FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Master map</span></div>
  <h1>{cfg["si"]}</h1>
  <p class="note">The Pārājikapāḷi at a glance: its chapters, its recitation formulas and summary verses, and its training rules one by one, as the Chaṭṭha Saṅgāyana edition gives them. Every number is counted from the edition’s text as the pages show it, and every Pāli word is checked against it by script. The values of the Pāli numerals, the choice of names and the English are ours.</p>
</header>
<div class="tiles">{tiles}</div>

<section aria-labelledby="p-title"><h2 id="p-title">The twenty-two pages</h2>
<p class="note">Page 1 is the Verañjakaṇḍa, which has no training rule. Each of the four pārājikas and thirteen saṅghādisesas has a page of its own (pages 2–18); the Aniyatakaṇḍa is one page, and the Nissaggiya chapter three, one for each of its vaggas. “Rules” counts the edition’s rule headings on the page; “Sections” the subheads the edition sets inside a rule (on page 2 “{esc(T("Sudinnabhāṇavāro"))}”, “{esc(T("Makkaṭīvatthu"))}”, “{esc(T("Santhatabhāṇavāro"))}”, and on pages 2–10 “{esc(T("Vinītavatthu"))}”, the decided cases); “Guides” the study guides, the long rules divided at their own turns. Words are counted in everything the page sets in its numbered rows (the rules’ own closing lines, the section lines and the decided cases’ summary verses among them), without the headings and the page’s closing block.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Chapter</th><th scope="col">CST</th><th scope="col">Rules</th><th scope="col">Sections</th><th scope="col">Guides</th><th scope="col">Words</th></tr></thead>
<tbody>{"".join(prow)}</tbody></table></div></section>

<section aria-labelledby="c-title"><h2 id="c-title">What the recitation formulas count</h2>
<p class="note">Each of the four chapters of rules closes with a recitation formula, “{esc(T("Uddiṭṭhā kho, āyasmanto, … dhammā"))}”, which the edition numbers as a paragraph of its own, and each states a number. The number stands here beside the rule headings the chapter itself sets out; they agree in all four. Three of the chapters also open with the line “{esc(T("Ime kho panāyasmanto … uddesaṃ āgacchanti"))}”; the Pārājika has none: its first rule opens with Sudinna’s story, and where the Blessed One is staying was said at the close of the Verañjakaṇḍa, “{esc(T("Tatra sudaṃ bhagavā vesāliyaṃ viharati mahāvane kūṭāgārasālāyanti."))}” (<a href="{s1["href"]}#p23">page 1 §23</a>).</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Chapter</th><th scope="col">Its opening line</th><th scope="col">The formula</th><th scope="col">Its number</th><th scope="col">Rule headings set out</th></tr></thead>
<tbody>{"".join(frow)}</tbody></table></div>
<p class="note">The saṅghādisesas’ formula goes on: “{esc(T("nava paṭhamāpattikā, cattāro yāvatatiyakā"))}”, nine that are offences at once and four after the third time. The four whose rule says the bhikkhu (in the eleventh, the bhikkhus) is to be admonished up to the third time (“{esc(T("yāvatatiyaṃ samanubhāsitabbo"))}”, “{esc(T("samanubhāsitabbā"))}”) are the last four, pages 15–18; the nine before them have no such words.</p>
</section>

<section aria-labelledby="v-title"><h2 id="v-title">The summary verses of the chapters and vaggas</h2>
<p class="note">The Pārājika, Saṅghādisesa and Aniyata chapters have, after their formula, a summary verse (“{esc(T("Tassuddānaṃ –"))}”), which recalls their rules in a few words, and their closing line (the first two with a short line between formula and verse, “{esc(T("Pārājikaṃ niṭṭhitaṃ."))}” and “{esc(T("Terasakaṃ niṭṭhitaṃ."))}”). The Nissaggiya has a verse for each of its three vaggas, after the vagga’s own closing line, the third before the chapter’s formula (§662); its chapter’s closing line follows the formula on page 22. The verses are given in the edition’s words. The Nissaggiya’s first vagga is headed “{esc(T("1. Cīvaravaggo"))}” and closes “{esc(T("Kathinavaggo paṭhamo."))}”.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">The vagga’s closing line</th><th scope="col">Summary verse</th><th scope="col">The chapter’s closing line</th></tr></thead>
<tbody>{"".join(vrow)}</tbody></table></div></section>

<section aria-labelledby="d-title"><h2 id="d-title">The decided cases</h2>
<p class="note">The first nine rules (pages 2–10: the four pārājikas and the first five saṅghādisesas) close with a section of decided cases, under the subhead “{esc(T("Vinītavatthu"))}”: cases brought to the Blessed One and the ruling on each. Before each stands a summary verse under its own subhead, “{esc(T("Vinītavatthuuddānagāthā"))}”, which recalls the cases in a few words; the table gives the number of its stanzas and its first line. The saṅghādisesas from the sixth on, the aniyatas and the nissaggiyas have no such section.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Rule</th><th scope="col">CST</th><th scope="col">Words</th><th scope="col">Stanzas</th><th scope="col">The summary verse opens</th></tr></thead>
<tbody>{"".join(crow)}</tbody></table></div></section>

<section aria-labelledby="t-title"><h2 id="t-title">The rules one by one</h2>
<p class="note">The {nr} rule headings and page 1 ({len(U)} rows), in the book’s order. The heading is the edition’s; the English name is the one the study guide gives it, and opens the guide (a rule in several guides has a name for each). “Offences” lists the classes of offence the text assigns in the words “{esc(T("āpatti …ssa"))}” (an offence of …; on pages 13 and 14 also “{esc(T("āpatti vācāya, vācāya saṅghādisesassa"))}”, for each utterance), and the nissaggiya pācittiya in the words “{esc(T("nissaggiyaṃ pācittiyaṃ"))}”: an offence told in other words, as in a ruling of the decided cases, is not listed. “Closing line” is the rule’s own last line. “Names” gives which of the names of the next table the rule’s occasion has.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Heading</th><th scope="col">In English</th><th scope="col">CST</th><th scope="col">Words</th><th scope="col">Offences</th><th scope="col">Closing line</th><th scope="col">Names</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>
<p class="note">Counted over the {len(U)} rows (the words also where they run into a closing “{esc(T("ti"))}”, as in “{esc(T("āpatti dukkaṭassāti"))}”): “{esc(T("āpatti pārājikassa"))}” stands in {cl["pārājika"]} (the four pārājikas), “{esc(T("āpatti saṅghādisesassa"))}” in {cl["saṅghādisesa"]} (the thirteen saṅghādisesas), “{esc(T("āpatti thullaccayassa"))}” in {cl["thullaccaya"]}, “{esc(T("nissaggiyaṃ pācittiyaṃ"))}” in {cl["nissaggiya pācittiya"]} (the thirty nissaggiyas), “{esc(T("āpatti pācittiyassa"))}” in {cl["pācittiya"]} (the third pārājika: an animal falls into a pit dug for whoever may fall, and dies) and “{esc(T("āpatti dukkaṭassa"))}” in {cl["dukkaṭa"]}. The two aniyatas assign none in these words: they say how the bhikkhu is to be dealt with. The closing lines name the rule; in the Saṅghādisesa and the Nissaggiya they add its number in the chapter or vagga, but for “{esc(T("Tatiyakathinasikkhāpadaṃ niṭṭhitaṃ."))}”; the first nissaggiya, headed “{esc(T("1. Paṭhamakathinasikkhāpadaṃ"))}”, closes “{esc(T("Kathinasikkhāpadaṃ niṭṭhitaṃ paṭhamaṃ."))}”.</p>
</section>

<section aria-labelledby="n-title"><h2 id="n-title">Who the occasions name</h2>
<p class="note">Fourteen names, each searched for in the occasion of every rule (its text up to the first handing down of the rule), and the rules where it is found. The fourteen are our choice among the names the occasions hold; an occasion may name others, and {EXPECT["no_name"]} of the {nr} occasions have none of the fourteen. The table says only that the name stands in the occasion, not what part its bearer has there. Two words are not counted: “{esc(T("channaṃ"))}” in Devadatta’s demands on <a href="{SU[14]["href"]}#p409">page 15 §409</a> (“should go under a roof”) and “{esc(T("dabbā"))}” in the Blessed One’s words to Dabba, “{esc(T("Na kho, dabba, dabbā evaṃ nibbeṭhenti"))}”, on <a href="{SU[12]["href"]}#p384">page 13 §384</a> and <a href="{SU[13]["href"]}#p391">page 14 §391</a> (the wise).</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Name</th><th scope="col">Rules</th><th scope="col">Page and paragraph</th></tr></thead>
<tbody>{"".join(nrow)}</tbody></table></div></section>

<section aria-labelledby="w-title"><h2 id="w-title">Where the occasions are set</h2>
<p class="note">The sentence “{esc(T("Tena samayena buddho bhagavā … viharati …"))}” stands at the head of the occasion of every rule but the first pārājika, whose setting was given at the close of the Verañjakaṇḍa (above); on pages 6, 19 and 20 it follows the chapter’s opening line. On <a href="{s459["href"]}#p459">page 20 §459</a> the edition prints “{esc(T("Tene samayena"))}”. The places it names, in its own words (page 1 opens the same way at Verañjā, at the foot of the Naḷeru neem tree, “{esc(T("naḷerupucimandamūle"))}”):</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">The place, in the opening sentence’s words</th><th scope="col">Rules</th><th scope="col">Page and paragraph</th></tr></thead>
<tbody>{"".join(wrow)}</tbody></table></div></section>

<section aria-labelledby="m-title"><h2 id="m-title">Rules handed down more than once</h2>
<p class="note">The words “{esc(T("imaṃ sikkhāpadaṃ uddiseyyātha"))}” (you should recite this training rule) stand once in {nr - len(D["multi"])} of the rules and more than once in {len(D["multi"])}: there the rule is given again, each time with words added or changed.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Heading</th><th scope="col">In English</th><th scope="col">Times given</th></tr></thead>
<tbody>{"".join(mrow)}</tbody></table></div></section>

<section aria-labelledby="f-title"><h2 id="f-title">The parts of a rule</h2>
<p class="note">Each part is found by its own words, counted over the {nr} rules; a part told in other words, or left out where the edition abridges, is not counted. The two rules without the opening sentence are the first pārājika and <a href="{s459["href"]}#p459">page 20 §459</a> (“{esc(T("Tene samayena"))}”); the two aniyatas have no list of what is no offence; the eleventh saṅghādisesa (<a href="{SU[15]["href"]}#p423">page 16 §423</a>) ends its list in the plural, “{esc(T("ādikammikānanti"))}”. The last row counts the rules that end with a closing line naming the rule (the table of the rules one by one gives each): the pārājikas’ “… {esc(T("samattaṃ"))}”, the others’ “… {esc(T("niṭṭhitaṃ"))}” or “… {esc(T("niṭṭhito"))}”.</p>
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
