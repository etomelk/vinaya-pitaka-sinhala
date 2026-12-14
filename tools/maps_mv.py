"""The master map of the Mahāvagga (tools/gen_maps.py calls master), the note of its mind map (mind_note) and what its
mind map's shared headings are (check_shared). Written 2026-12-14 (autopilot) on the pattern of tools/maps_cv.py, the
other book of khandhakas.

Everything is computed from the page data (data/mv/vagga-<n>.json, CST's text as the pages show it) and the study
guides' part names (data/divisions/mv.json); every count the map's sentences state and every Pāli word a table is built
on is asserted here (EXPECT), so a change in the sources stops the script instead of changing the map silently.

The tables:
- the pages: the khandhaka, §, the edition's section headings (CST's subheads before a numbered paragraph), guides,
  words; the edition's numbered headings run 1–280 through the book (asserted, with the four it gives inside a
  paragraph's lines and the nine before the summary verses in the closing lines; two headings have no number);
- the close of each khandhaka: its line "<name>kkhandhako <ordinal>." (the Kathina's "… niṭṭhito sattamo."; the
  Mahākhandhaka's inside its last paragraph before the verse §131), its numbered heading "N. Tassuddānaṃ" and the
  summary verse under it, the number of topics (vatthu) it states, "Imamhi khandhake vatthūni …" (VATTHU, the exact
  lines, read by hand; the Kosambaka states none), and its closing line "<name>kkhandhako niṭṭhito."; the stated
  numbers are not set beside anything in the text;
- the lines the edition centres inside the khandhakas: "… niṭṭhitaṃ/niṭṭhito/niṭṭhitā" lines closing a section (variant
  notes left out), and every centred line naming a recitation section (bhāṇavāra), as printed (BHANA, asserted);
- where the Blessed One stays: the sentences "Tena samayena buddho bhagavā … viharati …" and "Tatra sudaṃ bhagavā …
  viharati …" (two of them with the place before "viharati" only), in order;
- allowances, prohibitions and offences: the words "anujānāmi, bhikkhave", "na, bhikkhave," and "āpatti …ssa" (with
  its forms before "ti", "…ssā", "…ssāti", which tools/maps_cv.py first left out), counted page by page;
- who the khandhakas name: NAMES searched by a pattern in the whole text; every word form a pattern finds is asserted
  (FORMS, read 2026-12-14); patterns that would find other words are narrowed (Upaka: not upakaṭṭha-, upakaṇṇa-; Soṇa:
  not soṇḍā, a trunk; Belaṭṭha: not Belaṭṭhasīsa, another bhikkhu), and the place "jetavane anāthapiṇḍikassa ārāme" is
  taken out before Anāthapiṇḍika's name is searched;
- the study guides one by one, with the section heading each begins under.
"""
import re, os
from translit import translit as T
import cst_vin, bd_vin, build_site
from maps_bhi import NOTE, CSS

ORD = ['paṭhamo', 'dutiyo', 'tatiyo', 'catuttho', 'pañcamo', 'chaṭṭho', 'sattamo', 'aṭṭhamo', 'navamo', 'dasamo']
# the lines stating the topics, read by hand: page -> (the line, the words of the number, the number)
VATTHU = {3: ('Imamhi khandhake vatthūni ekasatañca dvāsattati.', 'ekasatañca dvāsattati', 172),
          4: ('Imasmiṃ khandhake vatthūni chaasīti.', 'chaasīti', 86),
          5: ('Imamhi khandhake vatthūni dvepaṇṇāsa.', 'dvepaṇṇāsa', 52),
          6: ('Imamhi khandhake vatthūni chacattārīsāti.', 'chacattārīsa', 46),
          7: ('Imamhi khandhake vatthūni tesaṭṭhi.', 'tesaṭṭhi', 63),
          8: ('Imamhi khandhake vatthū ekasataṃ chavatthu.', 'ekasataṃ chavatthu', 106),
          9: ('Imamhi khandhake vatthū doḷasakapeyyālamukhāni ekasataṃ aṭṭhārasa.', 'ekasataṃ aṭṭhārasa', 118),
          10: ('Imamhi khandhake vatthū channavuti.', 'channavuti', 96),
          11: ('Imamhi khandhake vatthūni chattiṃsāti.', 'chattiṃsa', 36)}
SETTING = re.compile(r'(Tena samayena buddho bhagavā|Tatra sudaṃ bhagavā) (\S+?),? viharati(?:,? ([^.]+))?\.')
CENTRE_END = re.compile(r'(niṭṭhit|samatt)\w*\.$|^Niṭṭhit\w* ')
# offence classes assigned in the words "āpatti …ssa" (also "…ssā" and "…ssāti" before the closing quotation)
CLASSES = [('dukkaṭa', r'\b[Āā]patti dukkaṭass(?:a|ā|āti)\b'), ('thullaccaya', r'\b[Āā]patti thullaccayass(?:a|ā|āti)\b')]
OTHER_CLASSES = r'\b[Āā]patti (?:pārājika|saṅghādisesa|pācittiya|pāṭidesanīya|dubbhāsita)ss'
PLACE_WORDS = 'jetavane anāthapiṇḍikassa ārāme'          # the place, not the man: taken out before the search
# (key, pattern, the form shown, in English)
NAMES = [('upak', r'upak(?!aṭṭh|aṇṇ)', 'upako ājīvako', 'Upaka the Ājīvaka'),
         ('sahampat', r'sahampat', 'brahmā sahampati', 'Brahmā Sahampati'),
         ('koṇḍaññ', r'(?:aññāsi)?koṇḍaññ', 'koṇḍañño, aññāsikoṇḍañño', 'Koṇḍañña, Aññāsi-Koṇḍañña'),
         ('assaj', r'assaj', 'assaji', 'Assaji'),
         ('yas', r'yas(?:o|assa|aṃ|a|ena)\b', 'yaso kulaputto', 'Yasa, the son of good family'),
         ('uruvelakassap', r'uruvelakassap', 'uruvelakassapo', 'Uruvela-Kassapa'),
         ('bimbisār', r'bimbisār', 'rājā māgadho seniyo bimbisāro', 'King Seniya Bimbisāra of Magadha'),
         ('sāriputt', r'sāriputt', 'sāriputto', 'Sāriputta'),
         ('moggallān', r'(?:mahā|sāriputta)?moggallān', 'moggallāno, mahāmoggallāno', 'Moggallāna, Mahāmoggallāna'),
         ('rāhul', r'rāhul', 'rāhulo', 'Rāhula'),
         ('upāl', r'upāl', 'upāli', 'Upāli'),
         ('upanand', r'upanand', 'upanando sakyaputto', 'Upananda the Sakyan'),
         ('chabbaggiy', r'chabbaggiy', 'chabbaggiyā bhikkhū', 'the bhikkhus of the group of six'),
         ('devadatt', r'devadatt', 'devadatto', 'Devadatta'),
         ('pasenad', r'pasenad', 'rājā pasenadi kosalo', 'King Pasenadi of Kosala'),
         ('soṇ', r'soṇ(?!ḍ)', 'soṇo', 'Soṇa'),
         ('mahākaccān', r'mahākaccān', 'mahākaccāno', 'Mahākaccāna'),
         ('sāgat', r'sāgat', 'sāgato', 'Sāgata'),
         ('pilindavacch', r'pilindavacch', 'pilindavaccho', 'Pilindavaccha'),
         ('belaṭṭh', r'belaṭṭh(?!asīs)', 'belaṭṭho kaccāno', 'Belaṭṭha Kaccāna'),
         ('suppiy', r'suppiy', 'suppiyo, suppiyā', 'Suppiya and Suppiyā'),
         ('ambapāl', r'ambapāl', 'ambapālī gaṇikā', 'Ambapālī the courtesan'),
         ('meṇḍak', r'meṇḍak', 'meṇḍako gahapati', 'Meṇḍaka the householder'),
         ('jīvak', r'jīvak', 'jīvako komārabhacco', 'Jīvaka Komārabhacca'),
         ('visākh', r'visākh', 'visākhā migāramātā', 'Visākhā, Migāra’s mother'),
         ('anāthapiṇḍik', r'anāthapiṇḍik', 'anāthapiṇḍiko gahapati', 'Anāthapiṇḍika the householder'),
         ('ānand', r'ānand', 'ānando', 'Ānanda'),
         ('mahākassap', r'mahākassap', 'mahākassapo', 'Mahākassapa'),
         ('anuruddh', r'anuruddh', 'anuruddho', 'Anuruddha'),
         ('mahāpajāpat', r'mahāpajāpat', 'mahāpajāpati gotamī', 'Mahāpajāpatī Gotamī'),
         ('dīghīt', r'dīghīt', 'dīghīti', 'Dīghīti'),
         ('dīghāv', r'dīghāv', 'dīghāvu', 'Dīghāvu'),
         ('brahmadatt', r'brahmadatt', 'brahmadatto', 'Brahmadatta')]
FORMS = {'upak': {'upako', 'upakaṃ'},
         'sahampat': {'sahampatissa', 'sahampati', 'sahampatiṃ'},
         'koṇḍaññ': {'koṇḍaññassa', 'koṇḍañño', 'aññāsikoṇḍañño'},
         'assaj': {'assajissa', 'assaji', 'assajiṃ', 'assajinā'},
         'yas': {'yaso', 'yasassa', 'yasaṃ', 'yasa', 'yasena'},
         'uruvelakassap': {'uruvelakassapo', 'uruvelakassapassa', 'uruvelakassapaṃ', 'uruvelakassape'},
         'bimbisār': {'bimbisāro', 'bimbisārappamukhānaṃ', 'bimbisārassa', 'bimbisāraṃ', 'bimbisārasamāgamakathā',
                      'bimbisārena', 'bimbisārarājavatthu', 'bimbisārenā'},
         'sāriputt': {'sāriputtamoggallānā', 'sāriputto', 'sāriputtassa', 'sāriputtopi', 'sāriputtaṃ',
                      'sāriputtamoggallāne', 'sāriputtamoggallānapabbajjākathā', 'sāriputta', 'sāriputtena'},
         'moggallān': {'moggallāno', 'moggallānassa', 'mahāmoggallāno', 'mahāmoggallānaṃ', 'mahāmoggallānassa',
                       'sāriputtamoggallānā', 'sāriputtamoggallāne', 'sāriputtamoggallānapabbajjākathā'},
         'rāhul': {'rāhulamātā', 'rāhulaṃ', 'rāhula', 'rāhulo', 'rāhule', 'rāhulavatthu'},
         'upāl': {'upālidārako', 'upālissa', 'upāli', 'upālidārakavatthu', 'upāliṃ', 'upālinā', 'upālipucchākathā',
                  'upālipucchābhāṇavāro', 'upālisaṅghasāmaggīpucchā'},
         'upanand': {'upanandassa', 'upanandena', 'upanando', 'upanandaṃ', 'upananda', 'upanandasakyaputtavatthu'},
         'chabbaggiy': {'chabbaggiyā', 'chabbaggiyehi', 'chabbaggiye'},
         'devadatt': {'devadatto'},
         'pasenad': {'pasenadissa', 'pasenadi'},
         'soṇ': {'soṇo', 'soṇassa', 'soṇaṃ', 'soṇa', 'soṇakoḷivisavatthu', 'soṇakuṭikaṇṇavatthu', 'soṇena'},
         'mahākaccān': {'mahākaccāno', 'mahākaccānassa', 'mahākaccānaṃ', 'mahākaccānena'},
         'sāgat': {'sāgato', 'sāgataṃ', 'sāgata'},
         'pilindavacch': {'pilindavacchassa', 'pilindavaccho', 'pilindavacchaṃ', 'pilindavacchena',
                          'pilindavacchavatthu'},
         'belaṭṭh': {'belaṭṭho', 'belaṭṭhaṃ', 'belaṭṭhassa', 'belaṭṭhakaccānavatthu'},
         'suppiy': {'suppiyo', 'suppiyā', 'suppiyaṃ', 'suppiyāya', 'suppiyassa', 'suppiyañca', 'suppiyabhāṇavāro'},
         'ambapāl': {'ambapālī', 'ambapāliṃ', 'ambapālīvatthu', 'ambapāli', 'ambapāliyā', 'ambapāliñca'},
         'meṇḍak': {'meṇḍako', 'meṇḍakaṃ', 'meṇḍakassa', 'meṇḍakagahapativattha'},
         'jīvak': {'jīvakaṃ', 'jīvako', 'jīvakopi', 'jīvakassa', 'jīvaka', 'jīvakavatthu', 'jīvakena', 'jīvakā'},
         'visākh': {'visākhāya', 'visākhā', 'visākhaṃ', 'visākhe', 'visākhāvatthu', 'visākhābhāṇavāro'},
         'anāthapiṇḍik': {'anāthapiṇḍikassa', 'anāthapiṇḍiko'},
         'ānand': {'ānandaṃ', 'ānanda', 'ānando', 'ānandassa', 'ānandena'},
         'mahākassap': {'mahākassapassa', 'mahākassapo', 'mahākassapaṃ'},
         'anuruddh': {'anuruddho', 'anuruddhaṃ', 'anuruddhā'},
         'mahāpajāpat': {'mahāpajāpati'},
         'dīghīt': {'dīghīti', 'dīghītiṃ', 'dīghītissa'},
         'dīghāv': {'dīghāvūti', 'dīghāvu', 'dīghāvuṃ', 'dīghāvussa', 'dīghāvubhāṇavāro', 'dīghāvuvatthu'},
         'brahmadatt': {'brahmadatto', 'brahmadattena', 'brahmadattassa', 'brahmadattaṃ', 'brahmadatte'}}

# the counts the map's sentences and tables state, read on 2026-12-14; a change in the sources stops the script here
EXPECT = {
    'guides': 144,
    'guides_per_page': [14, 11, 10, 14, 8, 15, 7, 18, 7, 15, 15, 10],
    'heads_per_page': [15, 10, 41, 37, 12, 26, 12, 26, 14, 31, 36, 9],
    'subheads': [(3, '108', '45. Apalāḷanavatthu'), (3, '108', '46. Kaṇṭakasāmaṇeravatthu'),
                 (4, '144', '75. Sīmāsamūhanana'), (7, '257', '158. Mahākaccānassa pañcavaraparidassanā')],
    'unnumbered': [(1, '63', 'Abhiññātānaṃ pabbajjā'), (7, '243', 'Soṇassa pabbajjā')],
    'uddana_heads': [67, 106, 119, 146, 159, 186, 201, 233, 270, 280],
    'uddana_lines': {3: 54, 4: 26, 5: 18, 6: 13, 7: 19, 8: 28, 9: 56, 10: 44, 11: 88, 12: 10},
    'bhana': {1: ['Paṭhamabhāṇavāro.', 'Dutiyabhāṇavāro.', 'Uruvelapāṭihāriyaṃ tatiyabhāṇavāro niṭṭhito.',
                  'Catutthabhāṇavāro niṭṭhito.'],
              2: ['Upajjhāyavattabhāṇavāro niṭṭhito pañcamo.', 'Pañcamabhāṇavāro', 'Chaṭṭhabhāṇavāro.'],
              3: ['Sattamabhāṇavāro.', 'Abhayūvarabhāṇavāro niṭṭhito aṭṭhamo.', 'Aṭṭhamabhāṇavāro.',
                  'Dāyajjabhāṇavāro niṭṭhito navamo.'],
              4: ['Aññatitthiyabhāṇavāro niṭṭhito paṭhamo.', 'Codanāvatthubhāṇavāro niṭṭhito dutiyo.',
                  'Tatiyabhāṇavāro niṭṭhito.'],
              5: ['Vassāvāsabhāṇavāro niṭṭhito.'],
              6: ['Paṭhamabhāṇavāro niṭṭhito.', 'Dutiyabhāṇavāro niṭṭhito.'],
              8: ['Bhesajjānuññātabhāṇavāro niṭṭhito paṭhamo.', 'Suppiyabhāṇavāro niṭṭhito dutiyo.',
                  'Licchavibhāṇavāro niṭṭhito tatiyo.', 'Sīhabhāṇavāro niṭṭhito catuttho.'],
              9: ['Ādāyabhāṇavāro.'],
              10: ['Paṭhamabhāṇavāro niṭṭhito.', 'Visākhābhāṇavāro niṭṭhito.'],
              11: ['Vāsabhagāmabhāṇavāro niṭṭhito paṭhamo.', 'Upālipucchābhāṇavāro niṭṭhito dutiyo.'],
              12: ['Dīghāvubhāṇavāro niṭṭhito paṭhamo.']},
    'secend': [17, 10, 27, 12, 12, 27, 12, 26, 14, 31, 36, 9],
    'settings': [(1, '1', 'uruvelāyaṃ'), (1, '7', 'ajapālanigrodhamūle'), (1, '54', 'gayāyaṃ'), (1, '55', 'rājagahe'),
                 (3, '105', 'sakkesu'), (3, '105', 'sāvatthiyaṃ'), (4, '132', 'rājagahe'), (5, '184', 'rājagahe'),
                 (5, '187', 'sāvatthiyaṃ'), (6, '209', 'sāvatthiyaṃ'), (7, '242', 'rājagahe'),
                 (7, '250', 'bārāṇasiyaṃ'), (7, '251', 'bhaddiye'), (7, '252', 'sāvatthiyaṃ'),
                 (8, '260', 'sāvatthiyaṃ'), (8, '274', 'rājagahe'), (8, '278', 'sāvatthiyaṃ'), (8, '279', 'rājagahe'),
                 (8, '280', 'bārāṇasiyaṃ'), (8, '284', 'rājagahe'), (8, '287', 'koṭigāme'), (8, '289', 'nātike'),
                 (8, '289', 'vesāliyaṃ'), (8, '298', 'bhaddiye'), (8, '303', 'ātumāyaṃ'), (8, '303', 'sāvatthiyaṃ'),
                 (9, '306', 'sāvatthiyaṃ'), (10, '326', 'rājagahe'), (10, '346', 'vesāliyaṃ'),
                 (10, '348', 'bārāṇasiyaṃ'), (10, '349', 'sāvatthiyaṃ'), (11, '380', 'campāyaṃ'),
                 (12, '451', 'kosambiyaṃ'), (12, '467', 'pālileyyake'), (12, '467', 'sāvatthiyaṃ')],
    'opens': [1, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    'places': {('sāvatthiyaṃ', 'jetavane anāthapiṇḍikassa ārāme'): 10, ('rājagahe', 'veḷuvane kalandakanivāpe'): 5,
               ('bārāṇasiyaṃ', 'isipatane migadāye'): 3, ('rājagahe', 'gijjhakūṭe pabbate'): 2,
               ('bhaddiye', 'jātiyā vane'): 2},
    'anujanami': [3, 17, 29, 55, 17, 16, 18, 107, 1, 68, 0, 0],
    'na_bhikkhave': [2, 14, 74, 54, 11, 30, 18, 20, 0, 9, 4, 0],
    'classes': {'dukkaṭa': [0, 16, 31, 73, 26, 44, 20, 24, 0, 9, 1, 1],
                'thullaccaya': [0, 0, 0, 19, 0, 19, 1, 3, 0, 2, 0, 0]},
    'names_paras': [2, 4, 4, 4, 8, 19, 24, 11, 6, 2, 13, 5, 31, 1, 1, 6, 4, 1, 4, 1, 2, 3, 4, 13, 7, 4, 24, 5, 3, 1,
                    5, 6, 6],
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
        heads = [(u['label'], u['title'], 'title') for u in units if u.get('title')]
        subs = [(u['label'], l) for u in units for st in u['stanzas'] for k, l in st if k == 'subhead']
        centre = [(u['label'], NOTE.sub('', l).strip()) for u in units for st in u['stanzas'] for k, l in st if k == 'centre']
        G = bd_vin.units(d)
        for g in G:                                    # the heading a guide begins under
            k = [u['label'] for u in units].index(g['labels'][0])
            cu = next(x for x in reversed(units[:k + 1]) if x.get('title'))
            g['head'] = cu['title']
            g['words'] = sum(cst_vin.words(paras[l]) for l in g['labels'])
        si, pa, kanda = build_site.names(d['book'], s['mn'])
        P.append(dict(s=s, mn=s['mn'], href=s['href'], si=si, pa=pa, d=d, units=units, paras=paras, heads=heads,
                      subs=subs, centre=centre, G=G, words=sum(cst_vin.words(v) for v in paras.values()),
                      text=' '.join(paras.values()), end=list(d['end']['pali'])))
    assert [len(p['G']) for p in P] == E['guides_per_page'] and sum(len(p['G']) for p in P) == E['guides']
    assert [len(p['heads']) for p in P] == E['heads_per_page'], [len(p['heads']) for p in P]
    # ---- the numbered headings run 1–280 through the book: titles, subhead lines and the closing lines' headings
    nums, unnum = [], []
    for p in P:
        for lab, t, _ in p['heads']:
            m = re.match(r'(\d+)\. ', t)
            if m: nums.append(int(m.group(1)))
            else: unnum.append((p['mn'], lab, t))
        for lab, t in p['subs']:
            nums.append(int(re.match(r'(\d+)\. ', t).group(1)))
        nums += [int(m.group(1)) for l in p['end'] for m in [re.match(r'(\d+)\. Tassuddānaṃ$', l)] if m]
    assert sorted(nums) == list(range(1, 281)), nums
    assert unnum == E['unnumbered'], unnum
    assert [(p['mn'], lab, t) for p in P for lab, t in p['subs']] == E['subheads']
    # ---- the close of each khandhaka (pages 1 and 2 are the Mahākhandhaka's first two parts: no close)
    K = []
    for p in P:
        L = p['end']
        if p['mn'] in (1, 2):
            assert L == [], p['mn']; continue
        k = len(K)
        nm = re.sub(r'^\d+\. ', '', p['d']['cst_head'])               # "Uposathakkhandhako"
        if p['mn'] == 3:                                # the ordinal line closes §130, the verse is the unit §131
            ordline = p['centre'][-1][1]
            assert p['centre'][-1][0] == '130' and ordline == f'{nm} {ORD[0]}.', ordline
            u131 = p['units'][-1]
            assert u131['label'] == '131' and u131['title'] == '67. Tassuddānaṃ'
            verse = [NOTE.sub('', l).strip() for st in u131['stanzas'] for _, l in st]
            assert len(verse) > 14 and verse[11].startswith('Pavakkhāmi') and verse[14].startswith('Bodhi rājāyatanañca'), verse[12:15]
            uhead, rest = 67, L
        else:
            ordline = L[0]
            want = f'{nm} niṭṭhito {ORD[k]}.' if p['mn'] == 9 else f'{nm} {ORD[k]}.'
            assert ordline == want, (ordline, want)
            m = re.fullmatch(r'(\d+)\. Tassuddānaṃ', L[1]); assert m, L[1]
            uhead = int(m.group(1))
            j = next(i for i, l in enumerate(L) if i > 1 and (l.startswith('Imamhi khandhake') or
                     l.startswith('Imasmiṃ khandhake') or l == f'{nm} niṭṭhito.'))
            verse = [NOTE.sub('', l).strip() for l in L[2:j]]
            rest = L[j:]
        vat = rest[0] if rest and rest[0].startswith('Ima') else None
        if p['mn'] in VATTHU:
            assert vat == VATTHU[p['mn']][0], (p['mn'], vat)
        else:
            assert vat is None, p['mn']
        rest = rest[1:] if vat else rest
        close = rest[0]
        assert close == f'{nm} niṭṭhito.', close
        assert len(verse) == E['uddana_lines'][p['mn']], (p['mn'], len(verse))
        K.append(dict(p=p, nm=nm, ordline=ordline, uhead=uhead, vat=vat, verse=verse, close=close, after=rest[1:]))
    assert len(K) == 10 and [k['p']['mn'] for k in K] == list(range(3, 13))
    assert [k['uhead'] for k in K] == E['uddana_heads']
    assert K[-1]['after'] == ['Mahāvaggapāḷi niṭṭhitā.'] and all(not k['after'] for k in K[:-1])
    # ---- the centred lines inside the khandhakas
    for p in P:
        p['bhana'] = [(lab, l) for lab, l in p['centre'] if 'bhāṇavār' in l]
        p['secend'] = [(lab, l) for lab, l in p['centre'] if 'bhāṇavār' not in l and CENTRE_END.search(l)]
    got = {p['mn']: [l for _, l in p['bhana']] for p in P if p['bhana']}
    assert got == E['bhana'], got
    assert [len(p['secend']) for p in P] == E['secend'], [len(p['secend']) for p in P]
    assert not any('bhāṇavār' in h for p in P for _, h, _ in p['heads'])
    # ---- where the Blessed One stays
    S = []
    for p in P:
        for lab, t in p['paras'].items():
            for m in SETTING.finditer(t):
                S.append(dict(p=p, lab=lab, how=m.group(1), a=m.group(2), b=m.group(3) or ''))
    assert [(x['p']['mn'], x['lab'], x['a']) for x in S] == E['settings']
    # every "bhagavā … viharati" sentence of these two kinds is found (none with other words between)
    assert sum(len(re.findall(r'Tena samayena buddho bhagavā|Tatra sudaṃ bhagavā', p['text'])) for p in P) == len(S)
    opens = [x['p']['mn'] for x in S if x['how'].startswith('Tena')]
    assert opens == E['opens'] and all(p['paras'][p['units'][0]['label']].lstrip().startswith('Tena samayena buddho bhagavā')
                                       for p in P if p['mn'] in opens)
    pl = {}
    for x in S:
        pl.setdefault((x['a'], x['b']), []).append(x)
    assert {k: len(v) for k, v in pl.items() if len(v) > 1} == E['places'], {k: len(v) for k, v in pl.items()}
    places = sorted(pl.items(), key=lambda kv: (-len(kv[1]), S.index(kv[1][0])))
    # ---- allowances, prohibitions, offences
    for p in P:
        p['anuj'] = len(re.findall(r'[Aa]nujānāmi,? bhikkhave', p['text']))
        p['na'] = len(re.findall(r'\b[Nn]a,? bhikkhave,', p['text']))
        p['cl'] = {c: len(re.findall(pat, p['text'])) for c, pat in CLASSES}
        assert not re.search(OTHER_CLASSES, p['text']), p['mn']
    assert [p['anuj'] for p in P] == E['anujanami'], [p['anuj'] for p in P]
    assert [p['na'] for p in P] == E['na_bhikkhave'], [p['na'] for p in P]
    assert {c: [p['cl'][c] for p in P] for c, _ in CLASSES} == E['classes'], {c: [p['cl'][c] for p in P] for c, _ in CLASSES}
    # ---- names
    N = []
    for key, pat, shown, en in NAMES:
        hits, found = [], set()
        for p in P:
            for lab, t in p['paras'].items():
                if key == 'anāthapiṇḍik':
                    t = t.replace(PLACE_WORDS, '')
                f = {m.group(0) for m in re.finditer(rf'\b(?:{pat})\w*', t.lower())}
                if f:
                    found |= f; hits.append((p, lab))
        assert found == FORMS[key], (key, found ^ FORMS[key])
        N.append((shown, en, hits))
    np_ = [len(h) for _, _, h in N]
    assert np_ == E['names_paras'], np_
    return dict(P=P, K=K, S=S, places=places, N=N)

def check_shared(heads, shared, G):
    """The mind map's headings on two pages or more: four section headings of the Uposatha- and the
    Pavāraṇākkhandhaka (pages 4 and 6), each over that khandhaka's own text (the uposatha's cases and the pavāraṇā's),
    so no lines are drawn between them."""
    want = ['Anāpattipannarasakaṃ', 'Bhedapurekkhārapannarasakaṃ', 'Vaggāvaggasaññīpannarasakaṃ', 'Āpattipaṭikammavidhi']
    assert sorted(shared) == sorted(want), shared
    assert all(sorted(heads[h]) == [4, 6] for h in want), heads
    assert all(len(pp) == 1 for h, pp in heads.items() if h not in shared)

def mind_note(B, n_leaves, shared, G):
    """The mind map's opening note; its numbers are the map's own."""
    assert len(B) == 12 and n_leaves == EXPECT['guides']
    assert [len(b['L']) for b in B] == EXPECT['guides_per_page']
    return (f'The twelve pages of the Mahāvagga branch out from the centre: its ten khandhakas, a page each, but the '
            f'Mahākhandhaka in three parts at the edition’s numbered headings (pages 1–3). A leaf stands for each of '
            f'the book’s {n_leaves} study guides, parts divided at the edition’s section headings and, where one '
            f'heading covers a long run, at the text’s own turns. A leaf gives the heading the guide begins under, as '
            f'the edition gives it but without its number and its variant notes, then the English name its guide '
            f'gives it and the paragraphs it covers (§), and it opens the guide. Four of the headings the leaves give stand on two pages, '
            f'in the Uposatha- and the Pavāraṇākkhandhaka (pages 4 and 6), each over its own khandhaka’s text, so the '
            f'map draws no lines between leaves; the master map lists every guide in its table of the guides one by '
            f'one.')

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
                    f'<td class="n">{p["d"]["cst_head"].split(".")[0]}{f" ({part[0]} of {part[1]})" if part else ""}</td>'
                    f'<td class="n">§{G.frange(labs[0], labs[-1])}</td>'
                    f'<td class="n">{len(p["heads"])}</td>'
                    f'<td class="n">{len(p["G"])}</td><td class="n">{p["words"]:,}</td></tr>')
    # ---- the close of each khandhaka
    krow = []
    for k in D['K']:
        p = k['p']
        vat = '—'
        if k['vat']:
            line, w, num = VATTHU[p['mn']]
            extra = ', with the words “doḷasakapeyyālamukhāni”' if p['mn'] == 9 else ''
            vat = f'{rf(k["vat"])}<span class="sm">{num} topics{esc(extra)}</span>'
        verse = (f'{rf(str(k["uhead"]) + ". Tassuddānaṃ")}<span class="sm">{len(k["verse"])} lines: {esc(T(k["verse"][0]))} …</span>')
        if p['mn'] == 3:
            verse += f'<span class="sm">the numbered paragraph <a class="num" href="{p["href"]}#p131">§131</a></span>'
        krow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a></td>'
                    f'<td>{rf(k["ordline"])}</td><td>{verse}</td><td>{vat}</td><td>{rf(k["close"])}</td></tr>')
    # ---- centred lines
    crow = []
    for p in P:
        bh = ' · '.join(f'{ulink(p, lab)} {rf(l)}' for lab, l in p['bhana']) or '—'
        crow.append(f'<tr><td class="n">{p["mn"]}</td><td><a href="{p["href"]}">{esc(p["si"])}</a></td>'
                    f'<td class="n">{len(p["secend"]) or "—"}</td><td>{bh}</td></tr>')
    # ---- where
    srow = []
    for x in D['S']:
        p = x['p']
        place = x['a'] + (' … ' + x['b'] if x['b'] else '')
        srow.append(f'<tr><td>{ulink(p, x["lab"])}</td><td>{rf(x["how"])}</td><td>{rf(place)}</td></tr>')
    wrow = [f'<tr><td>{rf(a + (" … " + b if b else ""))}</td><td class="n">{len(v)}</td>'
            f'<td>{" · ".join(ulink(x["p"], x["lab"]) for x in v)}</td></tr>' for (a, b), v in D['places']]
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
    P1, P3, P4, P6, P7, P8 = P[0], P[2], P[3], P[5], P[6], P[7]
    ns = len(D['S'])
    h = G.head(f'{cfg["pa"]} · master map', f'Master map of the {cfg["pa"]} (Vinaya Piṭaka): its ten khandhakas, their sections and study guides, as the Chaṭṭha Saṅgāyana edition gives them.', CSS)
    body = f'''<body>
{G.bar(book, 'master-map.html')}<div class="page">
<div class="col">
<header class="top">
  {G.FLAG}
  <div class="eyebrow"><span>Vinaya Piṭaka</span><span class="dot">·</span><span>{cfg["pa"]}</span><span class="dot">·</span><span>Master map</span></div>
  <h1>{cfg["si"]}</h1>
  <p class="note">The Mahāvagga at a glance: its ten khandhakas, how each closes, the lines the edition sets inside them, where the Blessed One is said to stay, the allowances and prohibitions they hand down, the names they hold, and the study guides one by one, as the Chaṭṭha Saṅgāyana edition gives them. Every number is counted from the edition’s text as the pages show it, and every Pāli word is checked against it by script. The values of the Pāli numerals, the choice of names and the English are ours.</p>
</header>
<div class="tiles">{tiles}</div>

<section aria-labelledby="p-title"><h2 id="p-title">The twelve pages</h2>
<p class="note">A khandhaka a page, but the Mahākhandhaka (the first), which is divided at the edition’s own numbered headings into three pages (1–3). “Headings” counts the section headings the edition sets before a numbered paragraph on the page; “Guides” the study guides. Words are counted in everything the page sets in its numbered rows, without the headings before the paragraphs, the edition’s bracketed notes and the page’s closing block. The edition numbers its section headings once through the book, from “{esc(T("1. Bodhikathā"))}” to “{esc(T("280. Tassuddānaṃ"))}”: besides those before a paragraph, four stand among a paragraph’s lines (<a class="num" href="{P3["href"]}#p108">3 §108</a>, two; <a class="num" href="{P4["href"]}#p144">4 §144</a>; <a class="num" href="{P7["href"]}#p257">7 §257</a>) and nine head the summary verses in the closing blocks; two headings have no number, “{esc(T("Abhiññātānaṃ pabbajjā"))}” (<a class="num" href="{P1["href"]}#p63">1 §63</a>) and “{esc(T("Soṇassa pabbajjā"))}” (<a class="num" href="{P7["href"]}#p243">7 §243</a>).</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Khandhaka</th><th scope="col">CST</th><th scope="col">Headings</th><th scope="col">Guides</th><th scope="col">Words</th></tr></thead>
<tbody>{"".join(prow)}</tbody></table></div></section>

<section aria-labelledby="k-title"><h2 id="k-title">How each khandhaka closes</h2>
<p class="note">Each khandhaka closes with a line giving its name and its place in the book (“{esc(T("Mahākhandhako paṭhamo."))}” … “{esc(T("Kosambakakkhandhako dasamo."))}”, the first to the tenth, in order; the Kathina’s reads “{esc(T("Kathinakkhandhako niṭṭhito sattamo."))}”), a summary verse under a numbered heading “{esc(T("Tassuddānaṃ"))}” that recalls its contents in a few words, a line stating how many topics (“{esc(T("vatthūni"))}”, “{esc(T("vatthū"))}”) it holds, and its closing line “… {esc(T("niṭṭhito."))}”. In the Mahākhandhaka the line of its place closes the last numbered paragraph but one (<a class="num" href="{P3["href"]}#p130">3 §130</a>) and the summary verse is the numbered paragraph <a class="num" href="{P3["href"]}#p131">§131</a>, whose first fourteen lines speak of the discipline and of the verse itself before it names the topics. The Kosambakakkhandhaka states no number of topics; after its closing line the book closes: “{esc(T("Mahāvaggapāḷi niṭṭhitā."))}”.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Its place in the book</th><th scope="col">Summary verse</th><th scope="col">The topics it states</th><th scope="col">Closing line</th></tr></thead>
<tbody>{"".join(krow)}</tbody></table></div>
<p class="note">The stated numbers are not counted against the text here: what the edition counts as a topic cannot be read from the text alone.</p>
</section>

<section aria-labelledby="c-title"><h2 id="c-title">The lines set inside the khandhakas</h2>
<p class="note">Among the lines the edition centres inside the khandhakas are short lines that close a section (ending “… {esc(T("niṭṭhitaṃ"))}”, “… {esc(T("niṭṭhito"))}”, “… {esc(T("niṭṭhitā"))}” and the like; variant notes left out), and lines naming a recitation section (“{esc(T("bhāṇavāro"))}”). The recitation lines are given here as printed, in order: some close a section with a name or a number (“{esc(T("Upajjhāyavattabhāṇavāro niṭṭhito pañcamo."))}”), some give only a number or a name (“{esc(T("Pañcamabhāṇavāro"))}”, “{esc(T("Ādāyabhāṇavāro."))}”); the fifth and the eighth are each named twice (<a class="num" href="{P[1]["href"]}#p73">2 §73</a>, <a class="num" href="{P3["href"]}#p104">3 §104</a>). In the Mahākhandhaka their numbers run on through its three pages, to the ninth; in the other khandhakas, where a line has a number, they start from the first again. The map does not count the recitation sections themselves.</p>
<div class="tw"><table class="kt wide"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">Sections closed</th><th scope="col">Lines naming a recitation section</th></tr></thead>
<tbody>{"".join(crow)}</tbody></table></div></section>

<section aria-labelledby="w-title"><h2 id="w-title">Where the Blessed One stays</h2>
<p class="note">Each khandhaka opens with the sentence “{esc(T("Tena samayena buddho bhagavā … viharati …"))}”; after the Blessed One has travelled, the text often says where he now stays: “{esc(T("Tatra sudaṃ bhagavā … viharati …"))}” (not at every arrival: after “… {esc(T("tadavasari"))}” at <a class="num" href="{P1["href"]}#p37">1 §37</a>, <a class="num" href="{P4["href"]}#p155">4 §155</a> and <a class="num" href="{P8["href"]}#p282">8 §282</a>, 285, 300 and 301 it does not). The {ns} sentences in order, in their own words (twice the place stands only before “{esc(T("viharati"))}”, <a class="num" href="{P1["href"]}#p7">1 §7</a> and <a class="num" href="{P8["href"]}#p287">8 §287</a>); pages 2 and 3 have none at their opening, since they go on from the Mahākhandhaka’s first part.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page and paragraph</th><th scope="col">The sentence opens</th><th scope="col">The place, and what follows to the full stop</th></tr></thead>
<tbody>{"".join(srow)}</tbody></table></div>
<p class="note">The places, counted (the words after “{esc(T("viharati"))}” as well as before it):</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">The place, in the sentence’s words</th><th scope="col">Times</th><th scope="col">Page and paragraph</th></tr></thead>
<tbody>{"".join(wrow)}</tbody></table></div></section>

<section aria-labelledby="a-title"><h2 id="a-title">Allowances, prohibitions and offences</h2>
<p class="note">The words of the Blessed One’s rulings, counted page by page: “{esc(T("anujānāmi, bhikkhave"))}” (I allow, bhikkhus), “{esc(T("na, bhikkhave,"))}” (not, bhikkhus, …), and the offences assigned in the words “{esc(T("āpatti dukkaṭassa"))}” and “{esc(T("āpatti thullaccayassa"))}” (also where the words run into a closing “{esc(T("ti"))}”, “{esc(T("āpatti dukkaṭassāti"))}”); no other class is assigned in these words in the book. These count the words where they stand, not the rulings: one ruling may hold the words twice, and a ruling told in other words, or left out where the edition abridges (“…pe…”), is not counted.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Page</th><th scope="col">Name</th><th scope="col">“I allow”</th><th scope="col">“Not, bhikkhus”</th><th scope="col">Dukkaṭa</th><th scope="col">Thullaccaya</th></tr></thead>
<tbody>{"".join(arow)}</tbody></table></div></section>

<section aria-labelledby="n-title"><h2 id="n-title">Who the khandhakas name</h2>
<p class="note">{len(NAMES)} names, each searched for in the text of the numbered rows (with the centred lines among them and the Mahākhandhaka’s summary verse, §131, but not the other summary verses, which stand in the closing blocks), and the paragraphs where it stands (the number of paragraphs on each page in brackets; the page number opens the first). The {len(NAMES)} are our choice among the names the book holds. The table says only that the name stands there, not who bears it or what part he has: one name may be borne by more than one person (the boy Upāli of 3 §99 and the venerable Upāli of 3 §110–113 and pages 11–12; Soṇa Koḷivisa and Soṇa Kuṭikaṇṇa on page 7). A name is found also inside a compound (Moggallāna’s in “{esc(T("sāriputtamoggallānā"))}”). Words that only look like a name are not counted (“{esc(T("upakaṭṭhāya"))}”, “{esc(T("soṇḍāya"))}”, a trunk), nor is Belaṭṭhasīsa counted under Belaṭṭha, nor Anāthapiṇḍika’s name where it is only part of the place, “{esc(T(PLACE_WORDS))}”.</p>
<div class="tw"><table class="kt"><thead><tr><th scope="col">Name</th><th scope="col">Paragraphs</th><th scope="col">Pages</th></tr></thead>
<tbody>{"".join(nrow)}</tbody></table></div></section>

<section aria-labelledby="g-title"><h2 id="g-title">The study guides one by one</h2>
<p class="note">The book’s {ng} study guides in order: the heading of the edition each begins under (without its number and its variant notes), the English name the guide gives its part, which opens the guide, the paragraphs it covers and the words of Pāli in them.</p>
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
