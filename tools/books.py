"""The books of the Vinaya Piṭaka as this site divides them, and their pages (owner's decisions, CLAUDE.md).

A "book" here is a part with its own folder in site/: the Pārājikapāḷi (prj), the bhikkhus' part of the Pācittiyapāḷi
(pct), the Bhikkhunīvibhaṅga (bhi; in CST and in Buddha Jayanthi the second half of the Pācittiyapāḷi), the Mahāvagga
(mv), the Cūḷavagga (cv) and the Parivāra (pv). Names in Sinhala script are CST's own, turned by tools/translit.py
(none is typed here).

BOOKS[key]:
  n          the book's place in the canon's order (the contents and home pages keep that order)
  set        the order of building (CLAUDE.md: smallest first, the Parivāra last)
  pa         the name in Roman, without the ending; cst_book: CST's own book heading
  cst        the CST file (confirmed from its own headings, 2026-12-07)
  bjt        the Buddha Jayanthi files that hold it, in order (tipitaka.lk public/static/text)
  page       the stem of a page file (vagga-N.html, as on the sister sites, whatever the page holds)
  plan       one entry per page: ('chapter', k) the k-th CST chapter heading of the book (a kaṇḍa, a khandhaka, a
             Parivāra chapter); ('title', k, j) the j-th title (vagga) inside chapter k; ('heads', k, a, b) CST's
             numbered headings a–b inside chapter k (a long khandhaka divided at CST's own headings; the Cūḷavagga's
             Samuccayakkhandhaka, 2026-12-09). A book with khandhaka=True is read by tools/cst_vin.py's _kh_units. Only what has
             been read from the sources is listed; the rest is added at each book's text setup.
  bjt_plan   for each page, where it stands in Buddha Jayanthi: (k, j): the k-th heading of level 3 after the book's
             own heading (bjt_start: that heading's level and its number among the files' headings of that level),
             and j the vagga (heading of level 2) inside it, or None; a third member where the page is not the whole
             of what (k, j) names (the bhikkhus' Sekhiyakaṇḍa and Adhikaraṇasamathā, which Buddha Jayanthi gives under
             one heading of level 3): {'upto': t} the entries up to and with the one centred entry whose Pāli is t,
             {'after': t} those after it; 'inner': the page has vagga headings (level 2) inside it, shown as the
             headings of the units they stand before, and its headings of level 1 stand after each rule and are
             its closing line ("පඨමසික්ඛාපදං."), shown centred as the other closing lines are
  bjt_chapter the level of Buddha Jayanthi's chapter headings (3; the Mahāvagga's khandhakas 2)
  built      the pages built so far; maps: the book's maps, when made
"""
from translit import translit

def _b(n, st, pa, cst_book, cst, bjt, pages, **kw):
    d = {'n': n, 'set': st, 'pa': pa, 'cst_book': cst_book, 'pa_si': translit(cst_book), 'si': translit(cst_book),
         'cst': cst, 'bjt': bjt, 'page': 'vagga', 'pages': pages, 'plan': [], 'bjt_plan': [], 'built': [], 'maps': [],
         'unit': 'page', 'cst_a': None}
    d.update(kw)
    return d

BOOKS = {
    # 22 pages: the Verañjakaṇḍa, four pārājikas and thirteen saṅghādisesas a page each, the Aniyatakaṇḍa one page,
    # the Nissaggiya's three vaggas
    'prj': _b(1, 3, 'Pārājika', 'Pārājikapāḷi', 'vin01m',
              ['vp-prj.json', 'vp-prj-2-3.json', 'vp-prj-3.json', 'vp-prj-3-4.json', 'vp-prj-4.json'], 22,
              cst_a='vin01a', bjt_start=(4, 0),
              plan=[('chapter', 1)] + [('rule', 2, j) for j in range(1, 5)] + [('rule', 3, j) for j in range(1, 14)]
                   + [('chapter', 4)] + [('title', 5, j) for j in range(1, 4)],
              bjt_plan=[(1, None)] + [(2, j, {'rule': True}) for j in range(1, 4)]
                       + [(2, 4, {'rule': True, 'end_from': 'තස්සුද්දානං'})]
                       + [(3, j, {'rule': True}) for j in range(1, 13)]
                       + [(3, 13, {'rule': True, 'end_from': 'තස්සුද්දානං'}), (4, None, {'end_from': 'තස්සුද්දානං'})]
                       + [(5, 1), (5, 2), (5, 3, {'end_after': 'තිංසකං නිට්ඨිතං.'})],
              built=list(range(1, 23)),
              maps=[('master-map.html', 'master map'), ('mind-map.html', 'mind map'),
                    ('abhidhamma-map.html', 'map of the notes')]),
    # 12 pages: the Pācittiya's nine vaggas, the Pāṭidesanīya-, Sekhiyakaṇḍa and the Adhikaraṇasamathā a page each
    'pct': _b(2, 2, 'Pācittiya', 'Pācittiyapāḷi', 'vin02m1',
              ['vp-pct.json', 'vp-pct-1-1-5.json', 'vp-pct-1-2.json'], 12, cst_a='vin02a1', bjt_start=(4, 0),
              plan=[('title', 1, j) for j in range(1, 10)] + [('chapter', 2), ('chapter', 3), ('chapter', 4)],
              built=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
              bjt_plan=[(1, j) for j in range(1, 10)] + [(2, None), (3, None, {'upto': 'සෙඛියා.', 'inner': True}),
                                                         (3, None, {'after': 'සෙඛියා.'})],
              maps=[('master-map.html', 'master map'), ('mind-map.html', 'mind map'),
                    ('abhidhamma-map.html', 'map of the notes')]),
    # 15 pages: kaṇḍas 1–3, the Pācittiya's nine vaggas (pages 4–12), kaṇḍas 5–7
    'bhi': _b(3, 1, 'Bhikkhunīvibhaṅga', 'Bhikkhunīvibhaṅgo', 'vin02m1', ['vp-pct-2.json', 'vp-pct-2-4.json'], 15,
              cst_a='vin02a1', bjt_start=(4, 0),
              plan=[('chapter', 1), ('chapter', 2), ('chapter', 3)] + [('title', 4, j) for j in range(1, 10)]
                   + [('chapter', 5), ('chapter', 6), ('chapter', 7)],
              bjt_plan=[(1, None), (2, None), (3, None)] + [(4, j) for j in range(1, 10)]
                       + [(5, None), (6, None), (7, None)],
              built=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
              maps=[('master-map.html', 'master map'), ('mind-map.html', 'mind map'),
                    ('abhidhamma-map.html', 'map of the notes')]),
    # 12 pages: a khandhaka each, the Mahākhandhaka in three at CST's headings 1–14, 15–24, 25–67
    'mv': _b(4, 5, 'Mahāvagga', 'Mahāvaggapāḷi', 'vin02m2',
             ['vp-mv.json', 'vp-mv-2.json', 'vp-mv-4.json', 'vp-mv-6.json', 'vp-mv-7.json', 'vp-mv-9.json'], 12,
             cst_a='vin02a2', khandhaka=True, bjt_start=(4, 0), bjt_chapter=2, built=list(range(1, 13)),
             maps=[('master-map.html', 'master map'), ('mind-map.html', 'mind map'),
                   ('abhidhamma-map.html', 'map of the notes')],
             plan=[('heads', 1, 1, 14), ('heads', 1, 15, 24), ('heads', 1, 25, 67)]
                  + [('chapter', k) for k in range(2, 11)],
             # Buddha Jayanthi (read 2026-12-13): the book's heading "මහාවග්ගපාළියා" of level 4, the khandhakas of level 2
             # (bjt_chapter), no heading inside them; the Mahākhandhaka's three parts are cut where CST's are, after
             # the centred closing lines that end CST's parts ('kh_upto' / 'kh_after': the one centred entry with that
             # Pāli), and its closing entries begin at "ඉමම්හි ඛන්ධකෙ …" ('end_from'), as CST's summary verse is a
             # numbered paragraph (§131) of the page
             bjt_plan=[(1, None, {'kh': True, 'kh_upto': 'චතුත්ථකභාණවාරං නිට්ඨිතං.'}),
                       (1, None, {'kh': True, 'kh_after': 'චතුත්ථකභාණවාරං නිට්ඨිතං.',
                                  'kh_upto': 'උපසම්පාදෙතබ්බඡක්කචුද්දසවාරං නිට්ඨිතං.'}),
                       (1, None, {'kh': True, 'kh_after': 'උපසම්පාදෙතබ්බඡක්කචුද්දසවාරං නිට්ඨිතං.',
                                  'end_from': 'ඉමම්හි ඛන්ධකෙ'})]
                      + [(k, None, {'kh': True}) for k in range(2, 11)]),
    # 14 pages: a khandhaka each, the Samuccayakkhandhaka in three at CST's headings 1, 2, 3–11
    'cv': _b(5, 4, 'Cūḷavagga', 'Cūḷavaggapāḷi', 'vin02m3',
             ['vp-cv.json', 'vp-cv-3.json', 'vp-cv-5.json', 'vp-cv-8.json'], 14, cst_a='vin02a3',
             khandhaka=True, bjt_start=(5, 0), built=list(range(1, 15)),
             maps=[('master-map.html', 'master map'), ('mind-map.html', 'mind map'),
                   ('abhidhamma-map.html', 'map of the notes')],
             plan=[('chapter', 1), ('chapter', 2), ('heads', 3, 1, 1), ('heads', 3, 2, 2), ('heads', 3, 3, 11)]
                  + [('chapter', k) for k in range(4, 13)],
             bjt_plan=[(1, None, {'kh': True}), (2, None, {'kh': True}), (3, None, {'kh': True, 'heads': (1, 1)}),
                       (3, None, {'kh': True, 'heads': (2, 2)}), (3, None, {'kh': True, 'heads': (3, 11)})]
                      + [(k, None, {'kh': True}) for k in range(4, 13)]),
    # 20 pages (text setup, 2026-12-14): the Soḷasamahāvāra in three at its own titles (1–2: "1. Bhikkhuvibhaṅgo" and
    # the Katthapaññattivāra, §1–156, 9,252 words; 3–18: the bhikkhus' other seven vāras and the eight paccayavāras,
    # §157–200, 6,083; 18–20: the Bhikkhunīvibhaṅga's, §201–256, 9,803), the other seventeen chapters a page each
    # (the Antarapeyyāla with the Samathabheda, a title inside it)
    'pv': _b(6, 6, 'Parivāra', 'Parivārapāḷi', 'vin02m4',
             ['vp-pv.json', 'vp-pv-2.json', 'vp-pv-5.json', 'vp-pv-14.json'], 20, cst_a='vin02a4', parivara=True, built=list(range(1, 21)),
             maps=[('master-map.html', 'master map'), ('mind-map.html', 'mind map'),
                   ('abhidhamma-map.html', 'map of the notes')],
             plan=[('titles', 1, 1, 2), ('titles', 1, 3, 17), ('titles', 1, 18, 20)]
                  + [('chapter', k) for k in range(2, 19)],
             # Buddha Jayanthi (read 2026-12-14): the book's heading "පරිවාරපාළි" of level 5; the two vibhaṅgas'
             # sixteen vāras, the Samuṭṭhānasīsasaṅkhepa and the Antarapeyyāla under headings of level 4, the vāras
             # and the other chapters of level 3 (the Atthavasappakaraṇa one of its own); a page is cut from the
             # heading 'from' to the next page's (tools/bjt_vin.pv_page); 'title': that heading is the page's own
             # (the chapter's), else it heads the first unit (the Soḷasamahāvāra's parts, as CST's titles do);
             # 'end_from' / 'end_after': where the closing entries begin, as CST's do (tools/cst_vin.pv_close)
             bjt_start=(5, 0),
             bjt_plan=[(None, None, {'pv': True, 'from': 'මහාවිභඞ්ගො', 'level': 4, 'end_from': 'පඤ්චසත්තති සෙඛියා නිට්ඨිතා.'}),
                       (None, None, {'pv': True, 'from': '2. කතාපත්තිවාරො', 'level': 3, 'nth': 1, 'of': 2, 'end_from': 'අට්ඨපච්චයවාරා නිට්ඨිතා.'}),
                       (None, None, {'pv': True, 'from': 'භික්ඛුනීවිභඞ්ගො', 'level': 4, 'end_from': 'අට්ඨ පච්චයවාරා නිට්ඨිතා.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'සමුට්ඨානසීසසඞ්ඛෙපො', 'level': 4,
                                     'end_after': 'අනනුඤ්ඤාතසමුට්ඨානං නිට්ඨිතං.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'අන්තරපෙය්යාලෙ', 'level': 4, 'end_from': 'සමථභෙදො නිට්ඨිතො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'ඛන්ධකපුච්ඡා', 'level': 3,
                                     'end_from': 'ඛන්ධකපුච්ඡා නිට්ඨිතා පඨමා.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'එකුත්තරිකං', 'level': 3, 'end_after': 'එකාදසකං නිට්ඨිතං.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'උපොසථාදි පුච්ඡා විස්සජ්ජනා', 'level': 3,
                                     'end_from': 'මහාවග්ගො නිට්ඨිතො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'ගාථාසඞ්ගණිකං', 'level': 3,
                                     'end_from': 'ගාථාසඞ්ගණිකං නිට්ඨිතං.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'අධිකරණභෙදො', 'level': 3, 'end_from': 'අධිකරණභෙදො නිට්ඨිතො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'අපරගාථාසඞ්ගණිකං', 'level': 3,
                                     'end_from': 'අපරගාථාසඞ්ගණිකං නිට්ඨිතං.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'චොදනාකණ්ඩො', 'level': 3, 'end_from': 'චොදනාකණ්ඩො නිට්ඨිතො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'චූළසඞ්ගාමො', 'level': 3, 'end_from': 'චූළසඞ්ගාමො නිට්ඨිතො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'මහාසඞ්ගාමො', 'level': 3, 'end_from': 'මහාසඞ්ගාමො නිට්ඨිතො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'කඨිනභෙදො', 'level': 3, 'end_from': 'කඨිනභෙදො නිට්ඨිතො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'උපාලි පඤ්චකං', 'level': 3,
                                     'end_after': 'කඨිනත්ථාරවග්ගො චුද්දසමො.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'සමුට්ඨානං', 'level': 3, 'end_from': 'සමුට්ඨානං නිට්ඨිතං.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'දුතියගාථාසඞ්ගණිකං', 'level': 3,
                                     'end_from': 'දුතියගාථාසඞ්ගණිකං නිට්ඨිතං.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'සෙදමොචනගාථා', 'level': 3, 'end_from': 'සෙදමොචනගාථා නිට්ඨිතා.'}),
                       (None, None, {'pv': True, 'title': True, 'from': 'පඤ්චවග්ගො', 'level': 3, 'end_from': 'නවසඞ්ගහවග්ගො පඤ්චමො.'})]),
}
ORDER = ['prj', 'pct', 'bhi', 'mv', 'cv', 'pv']                 # the canon's order, for the contents and home pages
BUILD_ORDER = sorted(BOOKS, key=lambda k: BOOKS[k]['set'])      # bhi, pct, prj, cv, mv, pv
