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
    # read 2026-12-08 (autopilot, text part 2) with tools/align_view.py, each row in both Pāli texts
    ('bhi', 8): {
        'read': {
            '982': SN,
            '986': SN,
            '990': SN,
            '994': SN,
            '999': SN,
            '1003': SN,
            '1008': SN,
            '1013': SN,
            '1017': SN,
        }},
    ('bhi', 9): {
        'notes': {'1040': {'cst': 'CST’s first three sentences here (“Nimantite nimantitasaññā … nimantite animantitasaññā … āpatti pācittiyassa”) are not in Buddha Jayanthi’s text: it gives them in its footnote to the paragraph before (§1039), as found in the Burmese Chaṭṭhasaṅgīti edition.'}},
        'read': {
            '1033': SN,
            '1037': SN,
            '1042': SN,
            '1046': SN,
            '1050': SN,
            '1058': SN,
            '1062': SN,
            '1040': 'CST’s paragraph has two parts: the three sentences on perception (“nimantite nimantitasaññā … vematikā … animantitasaññā … āpatti pācittiyassa”) and “Yāmakālikaṃ sattāhakālikaṃ yāvajīvikaṃ … āpatti dukkaṭassa…pe…”. Buddha Jayanthi’s entry is the second part only (ending 1.0); it gives the three sentences in its footnote {*} to the entry before (§1039’s last), “– මඡසං”, as of the Burmese edition. Rightly lined up; a note on the row. Read 2026-12-08.',
        }},
    ('bhi', 10): {
        'read': {
            '1072': SN,
            '1077': SN,
            '1084': SN,
            '1095': SN,
            '1101': SN,
            '1107': SN,
            '1111': SN,
            '1115': SN,
            '1090': 'The rule’s first row, read whole in both texts: opening as the other rules’ (Buddha Jayanthi “සාවත්ථිනිදානං –” for CST’s frame), then the same story sentence by sentence to “… imaṃ sikkhāpadaṃ uddisantu” (spellings differ: gihigataṃ/gihīgataṃ, sarīsapa/siriṃsapa, anadhivāsaka-/anadhivāsika-; CST’s two variant notes). The low likeness (0.53) is the measure’s, on a text that repeats the list of hardships three times. Read 2026-12-08.',
        }},
    ('bhi', 11): {
        'read': {
            '1124': SN,
            '1130': SN,
            '1136': SN,
            '1140': SN,
            '1146': SN,
            '1150': SN,
            '1154': SN,
            '1158': SN,
            '1162': SN,
            '1170': SN,
            '1174': SN,
            '1177': 'The same non-offence clause and closing line. CST “ekantarikaṃ ekaṃ vuṭṭhāpeti, ummattikāya, ādikammikāyāti”; Buddha Jayanthi “ekaṃ vuṭṭhāpeti, ummattikāya ekaṃ vassaṃ -pe- ādikammikāyāti” (the words “ekaṃ vassaṃ” after “ummattikāya”: TLK-002), closing line without “niṭṭhitaṃ”. Read 2026-12-08.',
        }},
    ('bhi', 12): {
        'read': {
            '1184': SN,
            '1190': SN,
            '1194': SN,
            '1198': SN,
            '1202': SN,
            '1206': SN,
            '1210': SN,
            '1214': SN,
            '1219': SN,
            '1197': 'The same non-offence clause; Buddha Jayanthi has “-pe-” after “ummattikāya” and its closing line has no “niṭṭhitaṃ”. Read 2026-12-08.',
            '1211': 'The rule itself, the same in both: CST puts “(sikkhamānāya…pe… sāmaṇeriyā…pe…)” in round brackets of its own, which the likeness measure leaves out as it does variant notes; Buddha Jayanthi has the words without brackets (“sikkhamānāya -pe- sāmaṇerāya -pe- gihīniyā”). Read 2026-12-08.',
            '1213': 'The same non-offence clause (CST with a variant note in brackets); Buddha Jayanthi has “-pe-” after “ummattikāya”; closing line “Aṭṭhama navama dasama sikkhāpadāni” without “niṭṭhitāni”. Read 2026-12-08.',
        }},
    ('bhi', 13): {
        'read': {
            '1237': 'Ending only (0.5): Buddha Jayanthi’s last Pāli entry of the row ends with a sentence more, “Agilānā agilānasaññā dadhiṃ viññāpetvā bhuñjati āpatti pāṭidesanīyassa”, which is §1238’s first sentence and stands again at the head of its next entry; its Sinhala gives the sentence once, in the next entry (TLK-001). The entry cannot be divided, and the rest is one to one. No note on the row: the page shows Buddha Jayanthi’s Sinhala, which is one to one. Read 2026-12-08.',
        }},
    # Pages 14 and 15: nothing flagged (likeness 0.97, 0.96; 0.99). Both read whole in both Pāli texts on 2026-12-08
    # all the same: §1240 = Buddha Jayanthi's six entries (the introductory line, the first sekhiya's story, rule,
    # explanation and non-offence clause; CST ends "…pe… (saṃkhittaṃ)", Buddha Jayanthi has "-pe-" inside the clause
    # and no such word); §1241 = its eleven entries (the last sekhiya; ending 0.75: CST "Pannarasamasikkhāpadaṃ
    # niṭṭhitaṃ.", Buddha Jayanthi "Paṇṇarasamasikkhāpadaṃ."; CST abbreviates "Atha kho bhagavā…pe…" where Buddha
    # Jayanthi writes the clause out); §1242 = its two entries (the introductory line and the seven settlements).
    # The closing blocks: page 14 CST has the vagga's closing line "Pādukavaggo sattamo.", Buddha Jayanthi none;
    # page 15 the same five lines in both. No join, shift or note.
    ('bhi', 14): {'read': {}},
    ('bhi', 15): {'read': {}},
}
