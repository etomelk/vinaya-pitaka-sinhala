"""What was read by hand about how the texts of a page line up (the sister sites' tools/tr_spec.py).

SPEC[(book, page)] may hold
  'bjt_shift'   {CST label: k}: k > 0, the first k Buddha Jayanthi units of that paragraph's row belong to the row
                before it; k < 0, the last -k units of the row before belong to it (tools/align_vin.py page_align)
  'bjt_split'   {first CST label: [k1, k2, …]}: a row in which the aligner put several CST paragraphs although Buddha
                Jayanthi has entries for each is divided: the first k1 units to the first paragraph, and so on
  'bjt_join'    [[CST labels]]: paragraphs a Buddha Jayanthi entry runs across share one row
  'bjt_groups'  the whole line-up of a page given by hand; 'bjt_patch' part of it
  'notes'       {CST label: {'bjt' | 'cst': text}}: a note shown under the row (class "joinnote bjt" / "joinnote cst")
  'read'        {CST label: what was found}: rows the aligner flagged (likeness below 0.8) that were read in both Pāli
                texts and are right as lined up; tools/gen_text.py stops on a flagged row that is not listed here
Every entry says what was read and when.
"""
SN = 'Opening only: Buddha Jayanthi opens the rule with “සාවත්ථිනිදානං –” where CST writes the frame out (“Tena samayena buddho bhagavā sāvatthiyaṃ viharati jetavane anāthapiṇḍikassa ārāme”); the same story from “Tena kho pana samayena …” to “… imaṃ sikkhāpadaṃ uddisantu”; the row before ends with the rule’s closing line in both. Read 2026-12-08.'
SPEC = {
    # read 2026-12-08 (autopilot, text part 1) with tools/align_view.py, each row in both Pāli texts
    ('bhi', 2): {
        'bjt_join': [['701', '702']],
        'notes': {'701': {'bjt': 'Buddha Jayanthi’s paragraph that begins in §701’s last sentence (“ekatoavassute … āpatti dukkaṭassa”) goes on into §702 (“ajjhohāre ajjhohāre āpatti thullaccayassa …”), so the two paragraphs are shown together.'}},
        'read': {
            '701': 'Joined with §702 (bjt_join): BJT unit 102 holds §701’s last sentence and §702’s first two. The rest one to one. Read 2026-12-08.',
            '702': 'See §701.',
            '726': 'The same non-offence clause and closing line; Buddha Jayanthi’s clause has two more terms (“khittacittānaṃ, vedanaṭṭānaṃ”) and its closing line is “Navamasaṅghādiseso” for CST’s “Navamasaṅghādisesasikkhāpadaṃ niṭṭhitaṃ”. Read 2026-12-08.',
            '727': 'The same story, opening and ending alike; CST gives in short (“…pe…”) the nuns’ telling the monks, the monks’ complaint and the assembly, which Buddha Jayanthi writes out. Read 2026-12-08.',
        }},
    ('bhi', 3): {
        'read': {
            '738': SN,
            '743': SN,
            '748': SN,
            '753': SN,
            '758': SN,
            '763': SN,
            '768': SN,
            '773': SN,
            '778': SN,
            '783': SN,
        }},
    ('bhi', 4): {
        # §802–803 and §806–807: the aligner put the one-line rule (“Talaghātake pācittiya”nti, “Jatumaṭṭhake
        # pācittiya”nti) in the row of the story before it; Buddha Jayanthi has the rule as an entry of its own (the
        # third unit of each group), so each paragraph gets its own row
        'bjt_split': {'802': [2, 1], '806': [2, 1]},
        'read': {
            '798': SN,
            '802': SN,
            '806': SN,
            '815': SN,
            '820': SN,
            '824': SN,
            '828': SN,
            '801': 'The same non-offence clause; Buddha Jayanthi has “-pe-” after “ummattikāya” and its closing line is “Dutiyasikkhāpadaṃ” without “niṭṭhitaṃ”. Read 2026-12-08.',
            '809': 'As §801: “-pe-” in Buddha Jayanthi, its closing line “Catutthasikkhāpadaṃ” without “niṭṭhitaṃ”. Read 2026-12-08.',
            '832': 'The same non-offence clause; CST has a further case, “khettamariyāde chaḍḍeti”, and “sāmike āpucchitvā apaloketvā” where Buddha Jayanthi has “sāmike apaloketvā”; CST’s own note in brackets; closing line without “niṭṭhitaṃ” in Buddha Jayanthi. Read 2026-12-08.',
        }},
    ('bhi', 5): {
        'read': {
            '842': SN,
            '846': SN,
            '850': SN,
            '854': SN,
            '859': SN,
            '864': SN,
            '869': SN,
            '874': SN,
            '879': SN,
            '873': 'The same non-offence clause (two terms); Buddha Jayanthi has “-pe-” between them and its closing line has no “niṭṭhitaṃ”. Read 2026-12-08.',
        }},
    ('bhi', 6): {
        'read': {
            '887': SN,
            '892': SN,
            '897': SN,
            '902': SN,
            '907': SN,
            '911': SN,
            '916': SN,
            '920': SN,
            '925': SN,
        }},
    ('bhi', 7): {
        'bjt_join': [['952', '953']],
        'notes': {'952': {'bjt': 'Buddha Jayanthi’s paragraph that begins with §952’s last line (“nikkaḍḍhāpeyyāti …”) goes on into §953 (“upasampannāya upasampannasaññā …”), so the two paragraphs are shown together.'}},
        'read': {
            '936': SN,
            '941': SN,
            '946': SN,
            '950': SN,
            '955': SN,
            '961': SN,
            '965': SN,
            '952': 'Joined with §953 (bjt_join): BJT unit 47 holds §952’s last line (“nikkaḍḍhāpeyyāti …”) and the first three sentences of §953. Read 2026-12-08.',
            '953': 'See §952.',
        }},
}
