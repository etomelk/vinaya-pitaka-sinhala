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
SK = 'Opening and ending only: Buddha Jayanthi opens the sekhiya with “සාවත්ථිනිදානං –” where CST writes the frame out (“Tena samayena buddho bhagavā sāvatthiyaṃ viharati jetavane anāthapiṇḍikassa ārāme.”), and its closing line has no “niṭṭhitaṃ”. With the frame and that word set aside the row’s opening and ending are 0.9–1.0 and the whole 0.9–1.0 (computed); the story, rule, explanation and non-offence clause read in both. Read 2026-12-08.'
BC = 'Ending only: Buddha Jayanthi closes the section with a centred line of its own (“… niṭṭhitaṃ.” / “… niṭṭhitā.” / “… niṭṭhito.”) where CST has none; the act, its request, motion and announcement the same in both from opening to “… evametaṃ dhārayāmī’’ti”. Read 2026-12-09.'
BW = 'The same request and motion from opening to ending; Buddha Jayanthi writes out more of the bhikkhu’s account of his earlier offences and acts (the request repeated with “-පෙ-” in other places) where CST gives it in short (“…pe…”). Hence the likeness. Read 2026-12-09.'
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
    # The Pācittiyapāḷi's bhikkhus' part. Read 2026-12-08 (autopilot, pct text part 1) with tools/align_view.py and
    # unit by unit, each row in both Pāli texts
    ('pct', 1): {
        # §8: Buddha Jayanthi's entry "Tīhākārehi diṭṭhaṃ sutaṃ meti -pe- …" (its unit 22) is CST §8's first
        # paragraph; the aligner had left it at the end of §7's row. With it §8's four paragraphs stand against four
        # Buddha Jayanthi entries, one to one (likeness 1.0).
        'bjt_shift': {'8': -1},
        # §2–3 and §36–37: the one-line rule (“Sampajānamusāvāde pācittiya”nti, “Bhikkhupesuññe pācittiya”nti) is a
        # centred entry of its own in Buddha Jayanthi, which the aligner does not measure; each paragraph gets its row
        'bjt_split': {'2': [1, 2], '36': [2, 1]},
        'bjt_join': [['67', '68']],
        'notes': {'67': {'bjt': 'Buddha Jayanthi’s paragraph 8 begins with §67’s last sentence (“Atha kho te bhikkhū vaṇṇavā ahesuṃ …”) and goes on into §68 (“Āciṇṇaṃ kho panetaṃ … ekamantaṃ nisīdiṃsu”), so the two paragraphs are shown together.'}},
        'read': {
            '1': 'The same opening line and story, opening and ending alike; CST gives the reproof’s end in short (“appasannānaṃ vā pasādāya…pe…”) where Buddha Jayanthi writes out the rest of the reproof and the ten reasons for laying down a rule (“saṅghasuṭṭhutāya … vinayānuggahāya”). Read 2026-12-08.',
            '2': 'Divided from §3 (bjt_split): the rule alone, Buddha Jayanthi’s centred entry. Read 2026-12-08.',
            '7': 'Two Buddha Jayanthi entries (units 20–21) after the shift of §8. CST gives the four reversed statements in one sentence in short (“diṭṭhaṃ ‘adiṭṭhaṃ me’ti…pe… sutaṃ … mutaṃ … viññātaṃ ‘aviññātaṃ me’ti … āpatti pācittiyassa…pe…”); Buddha Jayanthi writes out the first with its three stages and the four- to sevenfold repetition (“pubbevassa hoti … vinidhāya bhāvaṃ”), then the other three together the same way. The same passage in order; the low likeness (0.24) and ending are the writing-out. Read 2026-12-08.',
            '8': 'After bjt_shift: CST’s four paragraphs (diṭṭhaṃ, sutaṃ, mutaṃ, viññātaṃ, each with six statements) against Buddha Jayanthi’s four entries, one to one. Read 2026-12-08.',
            '9': 'One entry for one paragraph, the same passage (the doubtful, not trusting, not remembering, forgetting). Buddha Jayanthi writes out the first statement’s two endings (“diṭṭhaṃ me sutañcāti … diṭṭhaṃ me sutañca mutañca viññātañcāti …”) where CST has “…pe…”, repeats “tīhākārehi” before “viññāte vematiko”, lacks CST’s fifth statement (“viññātañca me diṭṭhañca mutañcāti”) and ends with the three stages (“pubbevassa hoti musā bhaṇissanti … bhaṇitanti”), which CST does not repeat here (ending 0.45). Read 2026-12-08.',
            '36': 'Divided from §37 (bjt_split): the story in Buddha Jayanthi’s paragraphs 1–2; §37 the rule alone, its centred entry. Read 2026-12-08.',
            '67': 'Joined with §68 (bjt_join): Buddha Jayanthi’s unit 220 (its paragraph 8) holds §67’s last sentence (“Atha kho te bhikkhū vaṇṇavā ahesuṃ pīṇindriyā …”) and §68’s first three (“Āciṇṇaṃ kho panetaṃ vassaṃvuṭṭhānaṃ … ekamantaṃ nisīdiṃsu”). The rest in order: its paragraphs 1–7 are §67, 9–11 are §68 from “Tena kho pana samayena disāsu …”. Read 2026-12-08.',
            '68': 'See §67.',
            '77': 'The same non-offence clause (three terms); Buddha Jayanthi’s closing line is “Bhūtārocanasikkhāpadaṃ aṭṭhamaṃ” without “niṭṭhitaṃ”. A short row, so the two words weigh on the measure. Read 2026-12-08.',
        },
    },
    ('pct', 2): {
        # §98–99 and §104–105: as page 1's §2–3 and §36–37, the one-line rule is Buddha Jayanthi's centred entry
        'bjt_split': {'98': [1, 2], '104': [1, 1]},
        'read': {
            '90': 'The rule alone (“Bhūtagāmapātabyatāya pācittiya”nti), a centred entry in Buddha Jayanthi, which the aligner does not measure (likeness 0.0); the same words (“bhūtagāma pātabyatāya” in two words). The rows before and after end and begin alike in both. Read 2026-12-08.',
            '98': 'Divided from §99 (bjt_split): the rule alone (“Aññavādake vihesake pācittiya”nti), Buddha Jayanthi’s centred entry; §99 its two entries on aññavādako and vihesako. Read 2026-12-08.',
            '104': 'Divided from §105 (bjt_split): the second story, Buddha Jayanthi’s paragraph 2; §105 the rule alone (“Ujjhāpanake khiyyanake pācittiya”nti; Buddha Jayanthi “khīyanake”), its centred entry. Read 2026-12-08.',
            '143': 'The same non-offence clause (five terms; Buddha Jayanthi “asatiyā” for “assatiyā”) and closing line, which in Buddha Jayanthi has no “niṭṭhitaṃ”. A short row. Read 2026-12-08.',
        },
    },
    ('pct', 3): {
        'bjt_join': [['189', '190']],
        'notes': {'189': {'bjt': 'Buddha Jayanthi’s paragraph that begins with §189’s last sentences (“Kukkuṭasampāte gāme …”) goes on into §190 (“Saṃvidahite saṃvidahitasaññī …”, the three cases of a pācittiya), so the two paragraphs are shown together.'}},
        'read': {
            '189': 'Joined with §190 (bjt_join): Buddha Jayanthi’s unit 189 holds §189’s last paragraph (“Kukkuṭasampāte gāme … aḍḍhayojane aḍḍhayojane āpatti pācittiyassa”) and §190’s first (“Saṃvidahite saṃvidahitasaññī … āpatti pācittiyassa”, three cases); its unit 190 is §190’s second paragraph (“Bhikkhu saṃvidahati …”). Before that the word-analysis entry for entry (Buddha Jayanthi gives “saṃvidhāyāti …” and “bhikkhuniyā abhiruḷhe …” as one entry). Read 2026-12-08.',
            '190': 'See §189.',
        },
    },
    ('pct', 4): {
        'bjt_join': [['218', '219']],
        'notes': {'218': {'bjt': 'Buddha Jayanthi’s paragraph that begins with §218’s last sentences (“‘Aññatra samayā bhuñjissāmī’ti paṭiggaṇhāti …”) goes on through the whole of §219 (“Gaṇabhojane gaṇabhojanasaññī …”), so the two paragraphs are shown together.'}},
        'read': {
            '218': 'Joined with §219 (bjt_join; the aligner’s ending of §218 0.25 and opening of §219 0.5): Buddha Jayanthi’s unit 43 holds §218’s last paragraph (“‘Aññatra samayā bhuñjissāmī’ti paṭiggaṇhāti, āpatti dukkaṭassa. Ajjhohāre ajjhohāre āpatti pācittiyassa”) and all of §219 (the six cases of perception). Its units 39–42 are §218’s definitions of gaṇabhojana and the seven occasions, in order. Read 2026-12-08.',
            '219': 'See §218.',
        },
    },
    ('pct', 5): {
        'bjt_join': [['319', '320']],
        'notes': {'319': {'bjt': 'Buddha Jayanthi’s paragraph on “Tato ce uttari vaseyyā”ti (§319’s last line) goes on into §320’s first three sentences (“Atirekatiratte atirekasaññī …”), so the two paragraphs are shown together.'}},
        'read': {
            '319': 'Joined with §320 (bjt_join): Buddha Jayanthi’s unit 133 holds §319’s last line (“Tato ce uttari vaseyyāti … āpatti pācittiyassa”) and §320’s first paragraph (“Atirekatiratte atirekasaññī … ūnakasaññī senāya vasati, āpatti pācittiyassa”); its paragraph 4 (unit 134) is §320’s second (“Ūnakatiratte …”). Read 2026-12-08.',
            '320': 'See §319.',
        },
    },
    # read 2026-12-08 (autopilot, pct text part 2) with tools/align_view.py and unit by unit, each row in both Pāli texts
    ('pct', 6): {
        # §331–332, §335–336, §340–341, §345–346: the one-line rule is Buddha Jayanthi's centred entry (as page 1's
        # §2–3): §331 the rule, §332 its two entries; §335 the story in two entries, §336 the rule; §340 and §345 the
        # story in one entry, §341 and §346 the rule
        'bjt_split': {'331': [1, 2], '335': [2, 1], '340': [1, 1], '345': [1, 1]},
        'bjt_join': [['374', '375']],
        'notes': {
            '333': {'cst': 'CST’s six sentences after the first here (“kāyena kāyapaṭibaddhaṃ āmasati … nissaggiyena nissaggiyaṃ āmasati, āpatti dukkaṭassa”) are not in Buddha Jayanthi’s text: it gives them in its footnote, as found in the Burmese Chaṭṭhasaṅgīti edition.'},
            '374': {'bjt': 'Buddha Jayanthi’s paragraph that begins with §374’s last sentence (“Appaccuddhāraṇaṃ nāma …”) goes on into §375’s first three sentences (“Appaccuddhāraṇe appaccuddhāraṇasaññī …”), so the two paragraphs are shown together.'},
        },
        'read': {
            '327': 'The rule alone (“Surāmerayapāne pācittiya”nti), a centred entry in Buddha Jayanthi, which the aligner does not measure (likeness 0.0); the same words. The rows before and after end and begin alike in both. Read 2026-12-08.',
            '331': 'Divided from §332 (bjt_split): the rule alone (“Aṅgulipatodake pācittiya”nti), Buddha Jayanthi’s centred entry; §332 its two entries (the definition with the cases of a pācittiya; the dukkaṭas of body and things attached), the same text. Read 2026-12-08.',
            '333': 'Buddha Jayanthi’s one entry has CST’s first sentence (“Anupasampannaṃ kāyena kāyaṃ āmasati …”) and the three perceptions; CST’s six sentences between (“kāyena kāyapaṭibaddhaṃ … nissaggiyena nissaggiyaṃ āmasati …”) stand only in Buddha Jayanthi’s footnote {3}, “– මඡසං” (opening 0.9, ending 1.0). Rightly lined up; a note on the row. Read 2026-12-08.',
            '334': 'The same non-offence clause (Buddha Jayanthi “hassādhippāyo” for “hasādhippāyo”) and closing line, which in Buddha Jayanthi has no “niṭṭhitaṃ”. A short row. Read 2026-12-08.',
            '335': 'Divided from §336 (bjt_split): the story in Buddha Jayanthi’s paragraphs 1–2; §336 the rule alone, its centred entry. Read 2026-12-08.',
            '340': 'Divided from §341 (bjt_split): the story, Buddha Jayanthi’s paragraph 1; §341 the rule alone, its centred entry. Read 2026-12-08.',
            '345': 'Divided from §346 (bjt_split): the story, Buddha Jayanthi’s paragraph 1; §346 the rule alone, its centred entry. Read 2026-12-08.',
            '374': 'Joined with §375 (bjt_join; the aligner’s opening of §375 0.23): Buddha Jayanthi’s unit 138 holds §374’s last sentence (“Appaccuddhāraṇaṃ nāma tassa vā adinnaṃ …”, its “apaccuddhārakaṃ nāma”) and §375’s first line, the three perceptions (its third “apaccuddhārake paccuddhārakasaññī”, where CST prints “appaccuddhāraṇasaññī” again: CST-034); its unit 139 is §375’s second line (“Adhiṭṭheti vā vissajjeti vā …”). Read 2026-12-08.',
            '375': 'See §374.',
        },
    },
    ('pct', 7): {
        'notes': {'391': {'cst': 'CST’s first case of non-offence here (“‘sappāṇaka’nti ajānanto”) is not in Buddha Jayanthi’s text: it gives it in its footnote, as found in the Burmese Chaṭṭhasaṅgīti edition.'}},
        'read': {
            '391': 'The same non-offence clause but for CST’s first case, “‘sappāṇaka’nti ajānanto”, which Buddha Jayanthi gives only in its footnote {1} (“– මඡසං”); its closing line has no “niṭṭhitaṃ”. A short row. A note on the row. Read 2026-12-08.',
            '422': 'The same non-offence clause; Buddha Jayanthi adds “ādikammikassāti” with a footnote that the word is not in the Burmese edition, and its closing line has no “niṭṭhitaṃ”. A short row. Read 2026-12-08.',
        },
    },
    ('pct', 8): {
        'bjt_join': [['491', '492']],
        'notes': {'491': {'bjt': 'Buddha Jayanthi’s paragraph on “pariṇataṃ nāma” (§491’s last line) goes on into §492’s first three sentences (“Pariṇate pariṇatasaññī …”), so the two paragraphs are shown together.'}},
        'read': {
            '478': 'The same non-offence clause (Buddha Jayanthi “kata”nti without “kammaṃ”, “khīyati” for “khiyyati”) and closing line, which in Buddha Jayanthi has no “niṭṭhitaṃ”. A short row. Read 2026-12-08.',
            '491': 'Joined with §492 (bjt_join; the aligner’s ending of §491 0.55, opening of §492 0.47): Buddha Jayanthi’s unit 149 holds §491’s last line (“Pariṇataṃ nāma … āpatti pācittiyassa”) and §492’s first three sentences (the three perceptions); its unit 150 is the rest of §492 (to another saṅgha or a shrine …; Buddha Jayanthi adds “gaṇassa vā”, with a footnote). Its units 145–148 are §491’s definitions, in order. Read 2026-12-08.',
            '492': 'See §491.',
        },
    },
    ('pct', 9): {
        'bjt_join': [['495', '496']],
        'notes': {'495': {'bjt': 'Buddha Jayanthi’s paragraph 5 begins in §495 (“Atha kho bhagavā āyasmantaṃ ānandaṃ āmantesi …”) and goes on into §496 (“… mallikāya deviyā saddhiṃ sayanagato … ārocesi”), so the two paragraphs are shown together.'}},
        'read': {
            '495': 'Joined with §496 (bjt_join; the aligner had already made them one row, likeness 0.99): Buddha Jayanthi’s paragraph 4 (unit 4) is §495 to “… padakkhiṇaṃ katvā pakkāmi”, its paragraph 5 (unit 5) runs from §495’s “Atha kho bhagavā āyasmantaṃ ānandaṃ āmantesi” to the end of §496’s story, its paragraph 6 (unit 6) is §496’s rebuke to “… bhikkhū āmantesi”. Read 2026-12-08.',
            '496': 'See §495.',
        },
    },
    # Page 10: nothing flagged (lowest likeness 0.89, every edge 0.6 or more); no row of two CST paragraphs.
    ('pct', 10): {'read': {}},
    ('pct', 11): {
        'read': dict({l: SK for l in '587 588 589 590 591 592 593 595 597 598 599 601 602 603 604 605 607 608 609 610 611 614 615 616 618 619 620 621 622 623 624 629 630 635 636 639 640 641 642 643 644 645 648 649 650 651 652'.split()}, **{
            '594': SK + ' CST’s frame here spells “anāthapiṇḍakassa” (CST-035).',
            '600': SK + ' Buddha Jayanthi “gacchanti” for CST’s “gacchati” in the analysis, and “ādikammikassa” without “ti”.',
            '615': SK + ' Buddha Jayanthi’s Pāli has “agilānassa” in the non-offence clause where CST has “gilānassa” (TLK-006; its Sinhala has “ගිලනහුට”).',
            '612': 'The rule’s first row (its first story and rule; no closing line, ending 1.0). Opening as the other sekhiyas’ (“සාවත්ථිනිදානං –”); the same story, but Buddha Jayanthi’s Pāli passes from the question’s “sūpampi odanampi attano atthāya viññāpetvā” to the same words in the rebuke (“… bhuñjissatha. Netaṃ, moghapurisā …”), without CST’s “bhuñjathāti? Saccaṃ, bhagavāti. Vigarahi buddho bhagavā…pe… kathañhi nāma tumhe, moghapurisā, sūpampi odanampi attano atthāya viññāpetvā” (TLK-005; its Sinhala has the whole passage); likeness without the frame 0.92. Read 2026-12-08.',
            '625': SK + ' CST gives the non-offence clause in short (“asañcicca…pe…”), Buddha Jayanthi writes it out (“asatiyā ajānantassa gilānassa āpadāsu ummattakassa”).',
            '626': SK + ' The non-offence clause in short in CST, written out in Buddha Jayanthi (as §625).',
            '628': SK + ' The non-offence clause in short in CST, written out in Buddha Jayanthi (as §625).',
            '633': 'The rule’s first row (its story and rule; no closing line, ending 1.0). Opening as the other sekhiyas’ (“සාවත්ථිනිදානං –”); then the same story and rule (likeness without the frame 0.99). Read 2026-12-08.',
            '637': SK + ' The non-offence clause in short in CST, written out in Buddha Jayanthi (as §625); Buddha Jayanthi “āyudha-” for CST’s “āvudha-” throughout.',
            '646': 'The rule’s first row (its story and rule; no closing line, ending 1.0). Opening as the other sekhiyas’ (“සාවත්ථිනිදානං –”); then the same story and rule (likeness without the frame 0.99). Read 2026-12-08.',
        }),
    },
    # Page 12 (the Adhikaraṇasamathā): nothing flagged (likeness 1.0). Read whole in both Pāli texts on 2026-12-08
    # (autopilot, pct text part 3) all the same: §655 = Buddha Jayanthi's two entries (the introductory line “Ime kho
    # panāyasmanto satta adhikaraṇasamathā dhammā uddesaṃ āgacchanti.”, which CST prints as two centred lines, and the
    # seven settlements; Buddha Jayanthi spells “tassapāpiyyasikā”, its own note giving CST's “tassapāpiyasikā” as the
    # Burmese reading). The closing blocks: the same four lines in both (the recitation formula, the kaṇḍa's closing
    # line, the summary of the Pātimokkha's rules, the book's closing line), CST “Adhikaraṇasamathā niṭṭhitā.” and
    # “Mahāvibhaṅgo niṭṭhito.”, Buddha Jayanthi “අධිකරණසමථා.” and “භික්ඛුවිභඞ්ගො නිට්ඨිතො.” (its note: “Mahāvibhaṅgo” in
    # the Burmese edition); its Sinhala closing line “භික්ඛුවිභඞ්ය නිමියේ යි.” lacks a letter (TLK-007). No join,
    # shift or note.
    ('pct', 12): {'read': {}},
    # read 2026-12-08 (autopilot, prj text part 1) with tools/align_view.py, each row in both Pāli texts
    # Page 1 (the Verañjakaṇḍa): nothing flagged; every row 0.98 or more.
    ('prj', 1): {'read': {}},
    ('prj', 2): {
        # §66–67: CST's §66 holds the last cases (the sāmaṇera's two), the non-offence clause, the closing line
        # “Santhatabhāṇavāro niṭṭhito.” and, under its subhead, the Vinītavatthu's summary verse; Buddha Jayanthi's
        # paragraphs 75–77 and its closing line of the bhāṇavāra (units 140–143) had been left at the head of §67's
        # row. Its heading “විනීතවත්ථු” stands on its summary verse (unit 144), which keeps its place in §67's row:
        # each edition's verse where it puts it (the reading of the text setup).
        'bjt_shift': {'67': 4},
        'read': {
            '24': 'Opening only: Buddha Jayanthi opens the rule with its bracketed line “[Tatrime cattāro pārājikā dhammā uddesaṃ āgacchanti]”, which CST does not have here; then the same story from “Tena kho pana samayena vesāliyā avidūre …” to “… padakkhiṇaṃ katvā pakkāmi” in both. Read 2026-12-08.',
            '42': 'The same passage (the reproof and the rule’s second laying down), opening alike; CST gives the reproof’s end in short (“appasannānaṃ vā pasādāya…pe…”), Buddha Jayanthi writes it out and adds its bracketed “[Dutiyapaññatti]” before “Makkaṭīvatthu niṭṭhitaṃ.”. Read 2026-12-08.',
            '65': 'The same cases (hostile monks, then kings, thieves, rogues, the uppaḷa-scented) with the same instruction to expand: CST “Yathā bhikkhupaccatthikā vitthāritā, evaṃ vitthāretabbā” before the list and “saṃkhittaṃ” after it; Buddha Jayanthi in brackets after the list, “[bhikkhu paccatthikesu viya vitthāretabbaṃ] (santhataṃ vaṇṇita meva.)”. Hence the ending. Read 2026-12-08.',
            '66': 'After bjt_shift: Buddha Jayanthi’s paragraphs 72–77 and its line “Santhatabhāṇavāro niṭṭhito.” (units 137–143) against CST’s §66, one to one to that line; CST then has the subhead “Vinītavatthuuddānagāthā” and the summary verse, which Buddha Jayanthi gives at the head of §67’s row under its heading “විනීතවත්ථු” (hence the ending). Read 2026-12-08.',
            '67': 'After bjt_shift: Buddha Jayanthi’s summary verse (“Makkaṭī vajjiputtā ca …”, under its heading “විනීතවත්ථු”) then its cases 1–6, against CST’s first six cases of the Vinītavatthu (the makkaṭī to the girl on the chair), one to one; the opening is the verse. Read 2026-12-08.',
            '80': 'The same cases (Licchavi youths make a monk violate a nun, a probationer, a sāmaṇerī): CST in one paragraph with “…”, Buddha Jayanthi in two entries (its 42 the nun; 43 the other two) with “-pe-”. Read 2026-12-08.',
        }},
    ('prj', 3): {
        # §131–132: as page 2's §66–67, Buddha Jayanthi's closing line “Adinnādānamhi paṭhamabhāṇavāro niṭṭhito.”
        # (unit 106) goes to §131's row; its heading “විනීතවත්ථු” stands on its summary verse (unit 107), which stays.
        # §147–148: Buddha Jayanthi's paragraphs 34–35 (units 151–152; the thieves of mangoes and other fruit, the
        # monks taking them as rag-robe goods) are CST's §148's first two cases; the aligner had left them in §147's row.
        'bjt_shift': {'132': 1, '148': -2},
        'read': {
            '131': 'After bjt_shift: the same non-offence clause (CST’s bracketed “khittacittassa vedanāṭṭassa” with its note; Buddha Jayanthi without brackets) and the closing line “Adinnādānamhi paṭhamabhāṇavāro niṭṭhito.” in both; then CST’s subhead and summary verse, which Buddha Jayanthi gives at the head of §132’s row under its heading “විනීතවත්ථු” (hence the ending). Read 2026-12-08.',
            '132': 'After bjt_shift: Buddha Jayanthi’s summary verse (“Rajakehi pañca akkhātā …”) and its cases 1–5 against CST’s first five cases of the Vinītavatthu (the dyers’ goods …), one to one; the opening is the verse. Read 2026-12-08.',
            '147': 'After bjt_shift: CST’s two cases (a monk takes another’s share as his own; one taken in his bowl) against Buddha Jayanthi’s paragraphs 32–33, one to one, the same words but for its “-pe-”. Read 2026-12-08.',
            '148': 'After bjt_shift: CST’s five cases (mango thieves, monks taking the fruit as rag-robe goods; the other fruits; the same taken by theft “pure sāmikā passantī”; the other fruits; the Saṅgha’s fruit) against Buddha Jayanthi’s paragraphs 34–38, one to one; CST writes “…” where Buddha Jayanthi writes “-pe-”. Read 2026-12-08.',
        }},
    ('prj', 4): {
        # §162–163: Buddha Jayanthi's paragraph 5 begins with §162's last sentence (“Atha kho migalaṇḍiko samaṇakuttako
        # pattacīvarehi bhaṭo …”) and goes on into §163, so the two share one row.
        # §179–180: as page 2's §66–67, Buddha Jayanthi's closing line “Manussaviggahapārājikamhi paṭhamabhāṇavāro
        # niṭṭhito.” (unit 81) goes to §179's row; its heading “විනීතවත්ථු” stands on its summary verse (unit 82).
        'bjt_join': [['162', '163']],
        'bjt_shift': {'180': 1},
        'notes': {'162': {'bjt': 'Buddha Jayanthi’s paragraph 5 begins with §162’s last sentence (“Atha kho migalaṇḍiko samaṇakuttako pattacīvarehi bhaṭo … yena vaggamudā nadī tenupasaṅkami”) and goes on into §163 (“Atha kho migalaṇḍikassa samaṇakuttakassa lohitakaṃ asiṃ dhovantassa …”), so the two paragraphs are shown together.'}},
        'read': {
            '162': 'Joined with §163 (bjt_join): Buddha Jayanthi’s unit 5 (its paragraph 5) holds §162’s last sentence and §163’s first; its paragraphs 1–4 are the rest of §162, 6–8 the rest of §163, in order. CST opens §162 with its note “(idaṃ vatthu saṃ. ni. 5.985)”. Read 2026-12-08.',
            '163': 'See §162.',
            '170': 'Opening only: CST “Atha kho te bhikkhū chabbaggiye bhikkhū anekapariyāyena vigarahitvā bhagavato etamatthaṃ ārocesuṃ…pe… ‘Saccaṃ kira tumhe …’”, Buddha Jayanthi “Atha kho te bhikkhū bhagavato etamatthaṃ ārocesuṃ. Atha kho bhagavā etasmiṃ nidāne … paṭipucchi: ‘Saccaṃ kira tumhe …’”; then the same reproof and rule. Read 2026-12-08.',
            '179': 'After bjt_shift: Buddha Jayanthi’s paragraphs 30–34 (ācikkhanā, anusāsanī, saṅketakamma, nimittakamma, the non-offence clause) and its closing line of the bhāṇavāra against CST’s §179, one to one to that line; CST then has the subhead and the summary verse, which Buddha Jayanthi gives at the head of §180’s row under its heading “විනීතවත්ථු” (hence the ending). Read 2026-12-08.',
            '180': 'After bjt_shift: Buddha Jayanthi’s summary verse (“Saṃvaṇṇanā nisīdanto …”) and its cases 1–7 against CST’s first cases of the Vinītavatthu (the sick monk praised for death …), in order; the opening is the verse. Read 2026-12-08.',
        }},
    ('prj', 5): {
        'read': {
            '205': 'The same five statements (three- to sevenfold, on the first jhāna), one to one with Buddha Jayanthi’s paragraphs 26–30; the instruction to expand in CST without brackets (“Yathā idaṃ paṭhamaṃ jhānaṃ vitthāritaṃ taṃ sabbampi vitthāretabbaṃ.”), in Buddha Jayanthi in brackets in other words (“… evaṃ sabbaṃ vitthāretabbaṃ.”). Hence the ending. Read 2026-12-08.',
            '217': 'The same passage (one root, “mohā me cittaṃ vinīvaraṇanti vattukāmo …”): CST “…pe…” and the instruction “Yathā ekamūlakaṃ vitthāritaṃ evameva dumūlakādipi vitthāretabbaṃ.”, Buddha Jayanthi its second statement written out and the instruction in other words (“Dumūlakampi … dasamūlakampi evameva kātabbaṃ.”); both end “Idaṃ sabbamūlakaṃ”. Read 2026-12-08.',
            '220': 'The same passage (“yo te vihāre vasi so bhikkhu paṭhamaṃ jhānaṃ samāpajji …”), Buddha Jayanthi’s paragraphs 1–6; the ending differs in the abbreviation of the last list (CST “…”, Buddha Jayanthi “-pe-” and further terms). Read 2026-12-08.',
            '222': 'The same non-offence clause in both; CST’s row also holds the subhead “Vinītavatthuuddānagāthā” and the summary verse, which Buddha Jayanthi gives at the head of §223’s row under its heading “විනීතවත්ථු” (each edition’s place, as on pages 2–4). Read 2026-12-08.',
            '223': 'Buddha Jayanthi’s summary verse (“Adhimānena ’raññamhi …”) and its cases 1–7 against CST’s first cases of the Vinītavatthu (overestimation …), in order; the opening is the verse. Read 2026-12-08.',
        }},
    ('prj', 6): {
        'read': {
            '262': 'The same eight statements (ceteti upakkamati muccati …) and non-offence clause, Buddha Jayanthi’s paragraphs 59–60; CST’s row also holds the subhead and the summary verse, which Buddha Jayanthi gives at the head of §263’s row under its heading “විනීතවත්ථු” (as on pages 2–5). Read 2026-12-08.',
            '263': 'Buddha Jayanthi’s summary verse (“Supino uccārapassāvo …”) and its cases 1–11 against CST’s first cases of the Vinītavatthu (the dream …), in order; the opening is the verse. Read 2026-12-08.',
        }},
    # read 2026-12-08 (autopilot, prj text part 2) with tools/align_view.py, each row in both Pāli texts
    # Pages 7–9: only the Vinītavatthu's edge, as on page 6 (each edition's summary verse where it puts it; no shift).
    ('prj', 7): {
        'read': {
            '280': 'The same non-offence clause in both (Buddha Jayanthi’s paragraph 23); CST’s row also holds the subhead “Vinītavatthuuddānagāthā” and the summary verse, which Buddha Jayanthi gives at the head of §281’s row under its heading “විනීතවත්ථු” (as on pages 2–6). Read 2026-12-08.',
            '281': 'Buddha Jayanthi’s summary verse (“Mātā dhītā ca bhaginī ca …”) and its cases 1–9 against CST’s first cases of the Vinītavatthu (the mother touched out of love for her …), in order; the opening is the verse. Read 2026-12-08.',
        }},
    ('prj', 8): {
        'read': {
            '287': 'The same non-offence clause in both (Buddha Jayanthi’s paragraph 13); CST’s row also holds the subhead and the summary verse, which Buddha Jayanthi gives at the head of §288’s row under its heading “විනීතවත්ථු” (as on pages 2–7). Read 2026-12-08.',
            '288': 'Buddha Jayanthi’s summary verse (“Lohitaṃ kakkasākiṇṇaṃ …”) and its cases 1–5 against CST’s first cases of the Vinītavatthu (the newly dyed blanket … the long-haired cloak), in order; the opening is the verse. Read 2026-12-08.',
        }},
    ('prj', 9): {
        'read': {
            '294': 'The same non-offence clause in both (Buddha Jayanthi’s paragraph 8); CST’s row also holds the subhead and the summary verse, which Buddha Jayanthi gives at the head of §295’s row under its heading “විනීතවත්ථු” (as on pages 2–8). Read 2026-12-08.',
            '295': 'Buddha Jayanthi’s summary verse (“Kathaṃ vañjhā labhe puttaṃ …”) and its cases 1–7 against CST’s cases of the Vinītavatthu (the barren woman … the way to a good destination) and the rule’s closing line, in order; the opening is the verse. Read 2026-12-08.',
        }},
    ('prj', 10): {
        # The Sañcaritta's wheels (cakka, §305–337): CST and Buddha Jayanthi each abridge with “…pe…” / “-පෙ-” in other
        # places, so the likeness of a row is low and its last 40 letters (the stock “paṭiggaṇhāti vīmaṃsati paccāharati,
        # āpatti saṅghādisesassa”) do not show where it ends. Every row was read by its first and last entries against
        # CST's first and last lines (the marks “Nikkhepapadāni.”, “Khaṇḍacakkaṃ.”, “Baddhacakkaṃ mūlaṃ saṃkhittaṃ.”,
        # “Ekamūlakaṃ niṭṭhitaṃ … Idaṃ dasamūlakaṃ”, “… cakkaṃ niṭṭhitaṃ.”), and where the aligner had put an entry in
        # the wrong row it was moved:
        # §306: Buddha Jayanthi's paragraph 3 (mother- and father-protected, “hotha … dhanakkītā”, unit 52) opens §306
        #   (CST's §305 ends “Nikkhepapadāni.” after the ten single women; Buddha Jayanthi has no such line there).
        # §312: its paragraph 16 (father- and mother-and-father-protected, “… muhuttikā”, unit 73) opens §312.
        # §318–320: its paragraph 28 with “Ekamūlakaṃ niṭṭhitaṃ … dasamūlakaṃ:” (units 94–97) is §318 (the aligner had
        #   left it in §317's row), its paragraphs 29–31 with “Māturakkhitācakkaṃ niṭṭhitaṃ” and “Nikkhepapadāni.”
        #   (units 98–102) are §319, its 32–33 and “Khaṇḍacakkaṃ.” (units 103–105) open §320.
        # §330–331: its paragraphs 53–54 and “Nikkhepapadāni.” (units 151–153) close §330, as CST's §330 does.
        # §333–334: its paragraph 60 and “Nikkhepapadāni.” (units 166–167) close §333; its 61 and “Khaṇḍacakkaṃ.”
        #   (units 168–169) are §334. (Applied in the order written: §335 gives its first two units to §334, then §334
        #   gives its first two to §333.)
        'bjt_shift': {'306': -1, '312': -1, '318': -4, '319': -5, '320': -3, '331': 2, '335': 2, '334': 2},
        'read': {
            '306': 'After bjt_shift: Buddha Jayanthi’s paragraphs 3–4 and “Khaṇḍacakkaṃ.” against CST’s §306: the same two statements (mother and father; mother with each of the others), CST writing out the pairs with “…” where Buddha Jayanthi gives them with “-පෙ-”. Read 2026-12-08.',
            '311': 'After bjt_shift: its paragraphs 14–15 and “Khaṇḍacakkaṃ niṭṭhitaṃ” against CST’s §311 (“… bhariyāyo muhuttikā”, then “…pe…”, then “Khaṇḍacakkaṃ.”); CST abridges the second statement, Buddha Jayanthi writes it out. Read 2026-12-08.',
            '312': 'After bjt_shift: its paragraphs 16–18, “Baddhacakkaṃ.” and “Mūlaṃ saṅkhittaṃ.” against CST’s §312, the same statements (father with mother-and-father, with the others, with mother), Buddha Jayanthi abridging with “-පෙ-”. Read 2026-12-08.',
            '317': 'After bjt_shift: its paragraph 27, “Baddhacakkaṃ” and “Mūlaṃ saṅkhittaṃ.” against CST’s §317 (chandavāsinī with the others), the same. Read 2026-12-08.',
            '318': 'After bjt_shift: its paragraph 28, “Ekamūlakaṃ niṭṭhitaṃ.”, “Evaṃ dumūlakampi yāva navamūlakaṃ kātabbaṃ.” and “Dasamūlakaṃ:” against CST’s §318 (muhuttikā with the others, “Ekamūlakaṃ niṭṭhitaṃ. Dumūlakādīnipi evameva kātabbāni. Idaṃ dasamūlakaṃ”): the same, the instruction in other words. Read 2026-12-08.',
            '319': 'After bjt_shift: its paragraphs 29–31, “Māturakkhitācakkaṃ niṭṭhitaṃ.” and “Nikkhepapadāni.” against CST’s §319 (all ten kinds of wife at once; the ten kinds of protected woman; saparidaṇḍā with each kind of wife), the same. Read 2026-12-08.',
            '320': 'After bjt_shift: its paragraphs 32–35 with “Khaṇḍacakkaṃ.”, “Baddhacakkaṃ”, “Mūlaṃ saṃkhittaṃ.”, “Ekamūlakaṃ niṭṭhitaṃ.” and “… Idaṃ dasamūlakaṃ.” against CST’s §320, the same statements and marks. Read 2026-12-08.',
            '330': 'After bjt_shift: its paragraphs 52–54, “Daṇḍaṭhapitacakkaṃ niṭṭhitaṃ.” and “Nikkhepapadāni.” against CST’s §330 (the one who set the penalty sends with all ten; the mother-protected woman sends herself, “homi …”), the same. Read 2026-12-08.',
            '331': 'After bjt_shift: its paragraph 55 and “Khaṇḍacakkaṃ.” against CST’s §331, the same two statements (Buddha Jayanthi’s 55 holds both, the second abridged). Read 2026-12-08.',
            '333': 'After bjt_shift: its paragraphs 58–60, “Aparaṃ māturakkhitācakkaṃ niṭṭhitaṃ.” and “Nikkhepapadāni.” against CST’s §333, the same. Read 2026-12-08.',
            '334': 'After bjt_shift: its paragraph 61 and “Khaṇḍacakkaṃ.” against CST’s §334, the same. Read 2026-12-08.',
            '335': 'After bjt_shift: its paragraph 62, “Baddhacakkaṃ” and “Mūlaṃ saṅkhittaṃ.” against CST’s §335, the same. Read 2026-12-08.',
            '340': 'The same non-offence clause in both (Buddha Jayanthi’s paragraph 75); CST’s row also holds the subhead and the summary verse, which Buddha Jayanthi gives at the head of §341’s row under its heading “විනීතවත්ථු” (as on pages 2–9). Read 2026-12-08.',
            '341': 'Buddha Jayanthi’s summary verse (“Suttā matā ca nikkhantā …”) and its cases 1–4 against CST’s cases of the Vinītavatthu (the woman asleep … the go-between to a paṇḍaka) and the rule’s closing line, in order; the opening is the verse. Read 2026-12-08.',
        }},
    ('prj', 11): {
        # §346–347: Buddha Jayanthi's paragraph 12 begins with §346's last sentence (“So hi nāma, bhikkhave, raṭṭhapālo
        # kulaputto sakaṃ pitaraṃ evaṃ vakkhati. Kimaṅgaṃ pana jano janaṃ!”) and goes on into §347, so the two share one row.
        'bjt_join': [['346', '347']],
        'notes': {'346': {'bjt': 'Buddha Jayanthi’s paragraph 12 begins with §346’s last sentence (“So hi nāma, bhikkhave, raṭṭhapālo kulaputto sakaṃ pitaraṃ evaṃ vakkhati …”) and goes on into §347 (“Gihīnaṃ, bhikkhave, dussaṃharāni bhogāni …”), so the two paragraphs are shown together.'}},
        'read': {
            '346': 'Joined with §347 (bjt_join): Buddha Jayanthi’s unit 19 (its paragraph 12) holds §346’s last sentence and the whole of §347; its paragraph 11 with the two verses is the rest of §346. Read 2026-12-08.',
            '347': 'See §346.',
        }},
    ('prj', 12): {
        'read': {
            '371': 'Opening only: the same word-analysis (sārambhaṃ, aparikkamanaṃ, anārambhaṃ … saṅghādisesoti), CST writing out the list of creatures’ dwellings where Buddha Jayanthi gives it in short (“-පෙ-”); the ending alike. Read 2026-12-08.',
        }},
    # read 2026-12-08 (autopilot, prj text part 3) with tools/align_view.py and a script printing every row's first and
    # last entries in both Pāli texts: on pages 13–18 every row's first and last Buddha Jayanthi entries are CST's first
    # and last lines (the story, rule, word-analysis, formulas, wheel statements, non-offence clause, closing line); no
    # shift or join needed. Page 13 (§380–390) and page 16 (§417–423) have no flagged row.
    ('prj', 14): {
        'read': {
            '406': 'Opening and ending alike: the same wheel of views (“… saṅghādisesadiṭṭhi … thullaccayadiṭṭhi … dubbhāsitadiṭṭhi hoti”) closed by “Ekekaṃ mūlaṃ kātuna cakkaṃ bandhitabbaṃ”; CST writes out the statement on a thullaccaya with its views where Buddha Jayanthi gives it in short (“-පෙ-”) within its paragraphs 5–8. Read 2026-12-08.',
            '408': 'The same non-offence clause; the closing line “Dutiyaduṭṭhadosasikkhāpadaṃ niṭṭhitaṃ” without CST’s ordinal “navamaṃ”. Read 2026-12-08.',
        }},
    ('prj', 15): {
        'read': {
            '410': 'The same story (Devadatta announces the five points in Rājagaha … the Blessed One rebukes him), opening and ending alike; CST writes out the request with the praise of fewness of wishes and the monks’ rebuke (“anekapariyāyena vigarahitvā”) where Buddha Jayanthi gives them in short (“-පෙ-”). Read 2026-12-08.',
            '416': 'The same non-offence clause, CST’s with two more terms (“khittacittassa, vedanāṭṭassa”); the closing line “Paṭhamasaṅghabhedasikkhāpadaṃ niṭṭhitaṃ” for CST’s “Saṅghabhedasikkhāpadaṃ niṭṭhitaṃ dasamaṃ”. Read 2026-12-08.',
        }},
    ('prj', 17): {
        'read': {
            '430': 'The same non-offence clause; the closing line “Dubbacasikkhāpadaṃ niṭṭhitaṃ” without CST’s ordinal “dvādasamaṃ”. Read 2026-12-08.',
        }},
    ('prj', 18): {
        'read': {
            '441': 'The same non-offence clause; the closing line “Kuladūsakasikkhāpadaṃ niṭṭhitaṃ” without CST’s ordinal “terasamaṃ”. Read 2026-12-08.',
        }},
    # read 2026-12-08 (autopilot, prj text part 4) with tools/align_view.py and a script printing every row's first and
    # last entries in both Pāli texts (the lesson of part 2): on pages 19–22 every row's first and last Buddha Jayanthi
    # entries are CST's first and last lines but at §585–586 (joined below); Buddha Jayanthi's bracketed marks
    # “[Mūlapaññatti.]”, “[Dutiyapaññatti.]” stay where it puts them, as on pages 4–10. Page 20 (§459–541) has no flagged row.
    ('prj', 19): {
        'read': {
            '447': 'The same statements (seen lying down …), opening and ending alike; CST writes out the second and third statements (“Sā ce evaṃ vadeyya – ‘ayyo mayā diṭṭho nipanno … paṭisevanto’ti, so ce evaṃ vadeyya …”) where Buddha Jayanthi gives them in short (“-පෙ-”). Read 2026-12-08.',
        }},
    ('prj', 21): {
        # §585–586: Buddha Jayanthi's paragraph 5 begins with §585's last sentence (“Tena sammatena bhikkhunā animittaṃ
        # katvā pātetabbaṃ …”) and goes on into §586's grades (“Rūpiye rūpiyasaññī …”), so the two share one row.
        'bjt_join': [['585', '586']],
        'notes': {'585': {'bjt': 'Buddha Jayanthi’s paragraph 5 begins with §585’s last sentence (“Tena sammatena bhikkhunā animittaṃ katvā pātetabbaṃ …”) and goes on into §586 (“Rūpiye rūpiyasaññī rūpiyaṃ paṭiggaṇhāti …”), so the two paragraphs are shown together.'}},
        'read': {
            '555': 'The same statements (attanā vippakataṃ … aññassatthāya karoti vā kārāpeti vā, āpatti dukkaṭassa); CST ends with one more, “Aññena kataṃ paṭilabhitvā paribhuñjati, āpatti dukkaṭassa.”, which Buddha Jayanthi’s Pāli lacks and its Sinhala translates (TLK-008). Hence the ending. Read 2026-12-08.',
            '585': 'Joined with §586 (bjt_join): Buddha Jayanthi’s units 107–109 are the motion and announcements of §585, its unit 110 (paragraph 5) holds §585’s last sentence and §586’s grades of perception, unit 111 (paragraph 6) §586’s non-offence clause, unit 112 the closing line “Rūpiyasikkhāpadaṃ niṭṭhitaṃ” (without CST’s ordinal “aṭṭhamaṃ”). Read 2026-12-08.',
            '586': 'See §585.',
            '592': 'A short paragraph: the same non-offence clause (“Anāpatti ummattakassa, ādikammikassāti.”) and closing line, without CST’s ordinal “navamaṃ”. Read 2026-12-08.',
        }},
    ('prj', 22): {
        'read': {
            '635': 'A short paragraph: the same non-offence clause; the closing line “Cīvaraacchindana sikkhāpadaṃ niṭṭhitaṃ” without CST’s ordinal “pañcamaṃ”. Read 2026-12-08.',
            '662': 'The same recitation formula (“Uddiṭṭhā kho āyasmanto tiṃsa nissaggiyā pācittiyā dhammā …”); Buddha Jayanthi then gives a bracketed summary verse of the thirty rules (“[Atirekakarattañca akālaporāṇadhovanaṃ …]”, not in CST; its “රුජිය්ඤචෙව” TLK-009) and the closing line “Tiṃsakaṃ niṭṭhitaṃ” for CST’s “Nissaggiyakaṇḍaṃ niṭṭhitaṃ”. Hence the likeness and the ending. Read 2026-12-08.',
        }},
    # read 2026-12-09 (autopilot, cv text part 1) with tools/align_view.py, each row in both Pāli texts. In the
    # khandhakas most of CST's section headings ("Adhammakammadvādasakaṃ", "Aṭṭhārasavattaṃ" …) are centred entries in
    # Buddha Jayanthi; tools/align_vin.prose_align now moves such an entry from the end of the row before to the row
    # whose CST heading it reads like. Where Buddha Jayanthi gives a heading before a paragraph CST does not head (its
    # "න පටිප්පස්සම්භෙතබ්බ අට්ඨාරසකං" before "Atha kho saṅgho … akāsi", which CST heads at the next paragraph), it stays
    # where Buddha Jayanthi puts it, opening that row.
    ('cv', 1): {
        # §1–2: Buddha Jayanthi's paragraph 1 ends with "Atha kho te bhikkhū bhagavato etamatthaṃ ārocesuṃ.", the
        # sentence that opens CST's §2
        'bjt_join': [['1', '2']],
        'bjt_shift': {
            # §25–27: the aligner put Buddha Jayanthi's whole Pabbājanīya adhamma-dvādasaka (units 167–179) in §26's
            # row and its dhamma-dvādasaka (180–193) in §27's, leaving §25 only its heading (166; the bracketed closing
            # line "[පබ්බාජනියකම්මකරණං නිට්ඨිතං.]", 165, closes §24, the act's announcement). Read: 166–179 are §25
            # (CST's adhamma-dvādasaka, in short), 180–193 §26, 194–209 §27 (the ākaṅkhamāna-cuddasaka). Applied in
            # this order: §27 gives 14 units to §26, then §26 gives 13 to §25.
            '27': 14, '26': 13,
            # §31–32: Buddha Jayanthi's "1. එවඤ්ච පන භික්ඛවෙ පටිප්පස්සම්භෙතබ්බං …", the bhikkhu's request and
            # "ව්යත්තෙන භික්ඛුනා …" (units 227–230) open §32 ("Evañca pana, bhikkhave, paṭippassambhetabbaṃ …"), not §31
            '32': -4,
        },
        'notes': {'1': {'bjt': 'Buddha Jayanthi’s paragraph 1 ends with the sentence that opens CST’s §2 (“Atha kho te bhikkhū bhagavato etamatthaṃ ārocesuṃ.”), so the two paragraphs are shown together.'}},
        'read': {
            '14': 'The Niyassakamma’s dhamma-dvādasaka: the same twelve sets of three; Buddha Jayanthi gives sets 3–12 in short (“අපරෙහි’පි -පෙ-”) where CST writes more of each out, and its closing line is “නියස්සකම්මෙ ධම්මකම්මද්වාදසකං නිට්ඨිතං” for CST’s “Dhammakammadvādasakaṃ niṭṭhitaṃ”. Read 2026-12-09.',
            '23': 'The Blessed One’s questioning, rebuke and instruction to Sāriputta and Moggallāna, and the act’s first steps: the same passage from “Atha kho bhagavā etasmiṃ nidāne …” to “… saṅgho ñāpetabbo”; CST writes out the rebuke’s whole list of misconduct (“mālāvacchaṃ ropessantipi … vividhampi anācāraṃ ācarissanti”), Buddha Jayanthi gives it in short (“-පෙ-”). Hence the likeness. Read 2026-12-09.',
            '24': 'The announcement of the Pabbājanīyakamma, the same; Buddha Jayanthi closes it with its bracketed line “[පබ්බාජනියකම්මකරණං නිට්ඨිතං.]”, which CST does not have. Hence the ending. Read 2026-12-09.',
            '27': 'After bjt_shift: the Pabbājanīyakamma’s ākaṅkhamāna-cuddasaka, the same fourteen sets; Buddha Jayanthi gives sets 3–7 and 10–14 in short (“-පෙ-”) where CST writes them out. Read 2026-12-09.',
            '28': 'The eighteen duties of one under the Pabbājanīyakamma: CST writes them out, Buddha Jayanthi gives them in short (“1-18. … න නිස්සයො දාතබ්බො -පෙ- න භික්ඛූහි සම්පයොජෙතබ්බන්ති”), its opening and its ending the same as CST’s. Read 2026-12-09.',
        }},
    ('cv', 2): {
        'bjt_shift': {
            # §75–76: Buddha Jayanthi's paragraphs 4–7 (the ruling "na … sāditabbaṃ …", the two allowances and "Tena hi
            # … vattaṃ paññāpessāmi …") close CST's §75, which ends with that sentence; §76 opens with its paragraph 8
            '76': 4,
            # §80–81: its paragraph 20 (the third set of "gantabbo …", with "āvāsā vā anāvāsā vā") is the last three
            # sentences of CST's §80
            '81': 1,
            # §86–87: its paragraph 8 ("na upasampādetabbaṃ …") opens §87, as its paragraph 8 opens §76
            '87': -1,
            # §88–89: its paragraphs 4–6 (the ruling, the allowance and "Tena hi … paññāpessāmi …") close §88
            '89': 3,
        },
        # Rows joined (bjt_join): a Buddha Jayanthi entry runs across CST's paragraph break
        'bjt_join': [['75', '76'], ['81', '82'], ['86', '87'], ['88', '89']],
        'notes': {
            '75': {'bjt': 'Buddha Jayanthi’s paragraph 7 ends with the sentences that open CST’s §76 (“Pārivāsikena, bhikkhave, bhikkhunā sammā vattitabbaṃ. Tatrāyaṃ sammāvattanā”), so the two paragraphs are shown together.'},
            '81': {'bjt': 'Buddha Jayanthi’s paragraph 21 holds CST’s §81 and the first part of §82 (a pārivāsika is not to live under one roof, sit or walk with a senior pārivāsika and the others), so the two paragraphs are shown together.'},
            '86': {'bjt': 'Buddha Jayanthi’s paragraph 7 ends with the sentences that open CST’s §87 (“Mūlāyapaṭikassanārahena, bhikkhave, bhikkhunā sammā vattitabbaṃ. Tatrāyaṃ sammāvattanā”), so the two paragraphs are shown together.'},
            '88': {'bjt': 'Buddha Jayanthi’s paragraph 6 ends with the sentences that open CST’s §89 (“Mānattārahena, bhikkhave, bhikkhunā sammā vattitabbaṃ. Tatrāyaṃ sammāvattanā”), so the two paragraphs are shown together.'},
        },
        'read': {
            '81': 'Joined with §82 (bjt_join): Buddha Jayanthi’s paragraph 21 is CST’s §81 and §82’s first part (CST’s “…pe…” the same), its paragraph 22 and closing line §82’s second part (“Pārivāsikacatuttho ce …”) and “Catunnavutipārivāsikavattaṃ niṭṭhitaṃ”. The likeness of each paragraph alone is low because the entry is shared; the row the same text. Read 2026-12-09.',
            '82': 'See §81.',
        }},
    ('cv', 3): {
        'read': {
            '99': BC, '101': BC, '103': BC, '105': BC, '107': BC, '109': BC, '111': BC, '115': BC, '118': BC,
            '124': BC, '126': BC, '129': BC, '130': BC, '131': BC,
            '133': BC[:-len(' Read 2026-12-09.')] + ' Both then give the khandhaka part’s closing line “Sukkavissaṭṭhi samattā.” Read 2026-12-09.',
            '113': BW[:-len(' Read 2026-12-09.')] + ' And ' + BC[0].lower() + BC[1:],
            '117': BW[:-len(' Read 2026-12-09.')] + ' And ' + BC[0].lower() + BC[1:],
            '127': BW[:-len(' Read 2026-12-09.')] + ' And ' + BC[0].lower() + BC[1:],
            '114': BW, '116': BW, '128': BW,
        }},
    ('cv', 4): {
        'read': {
            '135': BC, '137': BC,
            '155': 'Ending only: Buddha Jayanthi closes the section with its bracketed centred line “[ද්වෙමාසපරිවසතබ්බවිධි නිට්ඨිතා.]”, which CST does not have; the case of the two months’ concealment the same from opening to “… māsassa bhikkhu mānattāraho’’ti”. Read 2026-12-09.',
        }},
    ('cv', 5): {
        'bjt_shift': {
            # §183–184: Buddha Jayanthi's "7-9." and the closing line "මූලායපටිකස්සනවිසුද්ධිනවකං නිට්ඨිතං." (units
            # 103–104) end its tenth section, which stands against CST's §183 ("10. Dutiyanavakaṃ"); §184 ("11.
            # Tatiyanavakaṃ") opens with its eleventh section ("11. දුතියමූලායපටිකස්සනවිසුද්ධිනවකං", unit 105)
            '184': 2,
        },
        'notes': {'183': {'cst': 'CST gives these nine cases with the bhikkhu “not pure” (avisuddho) and says in its note on the heading that the Sinhalese and Siamese books give them as “pure” (visuddho), printing that form in the note; Buddha Jayanthi gives the “pure” form, under its own heading “මූලායපටිකස්සන විසුද්ධිනවකං”.'}},
        'read': {
            '160': 'The opening of the Samuccaya’s third part (parivāsa given again from the beginning when he falls into further offences): the same from opening to ending; Buddha Jayanthi gives some of the repeated cases in short (“-පෙ-”) where CST writes them out. Read 2026-12-09.',
            '178': 'The cases of one due for mānatta, undergoing mānatta and due for rehabilitation, all in short in both: CST in one paragraph with its instruction “(mānattāraho ca mānattacārī ca abbhānāraho ca yathā parivāso vitthārito tathā vitthāretabbo)”, Buddha Jayanthi as “[101-200.] … මානත්තාරහො -පෙ-” and “[201-300] … මානත්තං චරන්තො -පෙ-”; its “[301-400.] … අබ්භානාරහො …” opens §179, whose case (one due for rehabilitation who becomes a novice) it holds. Hence the likeness and the ending. Read 2026-12-09.',
            '180': 'The eight cases of the Parimāṇādivāra, in short in both, with the same instruction “(yathā heṭṭhā tathā vitthāretabbaṃ)” and closing line; Buddha Jayanthi writes out the opening of each of its eight paragraphs, CST joins them with “…pe…”. Hence the likeness. Read 2026-12-09.',
            '183': 'After bjt_shift: the same nine cases and the same frame from opening to ending, but CST’s bhikkhu is “avisuddho” where Buddha Jayanthi’s is “visuddho” (see the note); CST closes with “Dutiyanavakaṃ niṭṭhitaṃ.”, Buddha Jayanthi with “මූලායපටිකස්සනවිසුද්ධිනවකං නිට්ඨිතං.”, and CST writes cases 1–9 out where Buddha Jayanthi gives three groups (“1-3.”, “4-6.”, “7-9.”). Hence the likeness. Read 2026-12-09.',
            '184': 'After bjt_shift: CST’s Tatiyanavaka against Buddha Jayanthi’s “දුතියමූලායපටිකස්සනවිසුද්ධිනවකං”: the same nine cases of one who, thinking “I am undergoing parivāsa”, falls into further offences and, standing at that stage, remembers them; the same opening, and the same closing sentence; the closing lines differ (CST “Tatiyanavakaṃ niṭṭhitaṃ.”, Buddha Jayanthi “දුතියමූලායපටිකස්සනවිසුද්ධිනවකං නිට්ඨිතං.”). Read 2026-12-09.',
        }},
    ('cv', 6): {
        # read 2026-12-09 (autopilot, cv text part 2) with tools/align_view.py, in both Pāli texts. The aligner had
        # put the tiṇavatthāraka's motions and the whole analysis of the four adhikaraṇas (CST §213–227) out of step:
        # Buddha Jayanthi's units were read one by one against CST's paragraphs:
        #   §212 = units 110–115 (its 19.–21. and "Athāparesaṃ … sako pakkho ñāpetabbo"); §213 = 116–118 (its 22.,
        #   the first side's motion to the Saṅgha); §214 = 119–123 (its 23., the other side's, and "Evañca pana …
        #   vuṭṭhitā honti"); §215 = 124–129 (its 24.–25., the occasion and the four adhikaraṇas); §216 = 130–134
        #   (roots of a dispute); §217 = 135–141 (of an accusation, with the body and speech); §218 = 142; §219 = 143;
        #   §220 = 144–146; §221 = 147–150; §222 = 151–153; §223 = 154–157 (wholesome, unwholesome, indeterminate);
        #   §224 = 158–162; §225 = 163–167; §226 = 168–172; §227 = 173–177 (dispute and adhikaraṇa …); §228 opens
        #   with its 42. "Vivādādhikaraṇaṃ katihi samathehi sammati?" (unit 178)
        # §240–241: Buddha Jayanthi's unit 264 holds the first side's informing of its own party (§240's end) and the
        # other side's (§241, in short), so the two are one row (bjt_join); units 265–268 (the first side's motion to
        # the Saṅgha, "ekatopakkhikānaṃ … saṅgho ñāpetabbo") open §242, as CST's
        'bjt_shift': {'213': 2, '214': -39, '215': -53, '228': -1, '241': -1, '242': -4},
        'bjt_split': {'215': [6, 5, 7, 1, 1, 3, 4, 3, 4, 5, 5, 5, 5]},
        'bjt_join': [['240', '241']],
        'notes': {'240': {'bjt': 'Buddha Jayanthi’s paragraph that ends §240 (the first side informing its own party) goes on with §241 (the other side, in short, “Athāparesaṃ … -පෙ- …”), so the two paragraphs are shown together.'}},
        'read': {
            '210': 'The same six grounds from opening to ending; Buddha Jayanthi closes with a centred line of its own, “ආකඞ්ඛමාන ඡක්කං නිට්ඨිතං.”, where CST has none. Hence the ending. Read 2026-12-09.',
            '214': 'After bjt_shift: the other side’s motion and announcement and “Evañca pana, bhikkhave, te bhikkhū tāhi āpattīhi vuṭṭhitā honti …”, the same from opening to ending; Buddha Jayanthi gives the motion in short (“-පෙ-”) where CST writes it out. Hence the likeness. Read 2026-12-09.',
            '240': 'Joined with §241 (bjt_join): see the note. Read 2026-12-09.',
            '241': 'See §240.',
        }},
    ('cv', 7): {
        # read 2026-12-09 (autopilot, cv text part 2) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # §267–268: Buddha Jayanthi closes its second bhāṇavāra (the centred "දුතිය භාණවාරං.", Sinhala "දෙවෙනි බණවර
            # නිමියේ ය.", unit 308) after the Vaḍḍha story, before the Bhagga journey; CST closes it at the end of §268
            # ("Dutiyabhāṇavāro niṭṭhito."). Each edition's line stays with the text it closes: unit 308 to §267's row
            '268': 1,
            # §280–281: Buddha Jayanthi gives the ruling on wearing the robe as householders do (gihipārutaṃ, units
            # 433–434) after the one on saṃvelliya; CST gives it before. Both belong to CST's §280
            '281': 2,
        },
        'notes': {
            '268': {'bjt': 'Buddha Jayanthi closes the second bhāṇavāra before this paragraph (its “දුතිය භාණවාරං.” is shown at the end of the row before); CST closes it at the end of this paragraph.'},
            '280': {'bjt': 'Buddha Jayanthi gives the ruling on wearing the upper robe as householders do after the one on saṃvelliya; CST gives it before.'},
        },
        'read': {
            '268': 'After bjt_shift: the Bhagga journey, Prince Bodhi’s cloth, the woman’s cloth and the washed-feet mat, the same from opening to ending; CST closes with “Dutiyabhāṇavāro niṭṭhito.”, which Buddha Jayanthi gives before the paragraph (see the note). Hence the ending. Read 2026-12-09.',
            '280': 'After bjt_shift: the same three rulings (gihinivatthaṃ, gihipārutaṃ, saṃvelliyaṃ) in both, Buddha Jayanthi’s second and third in the other order (see the note). Hence the likeness and the ending. Read 2026-12-09.',
            '278': 'The same rulings on the waist-band from opening to ending; CST gives the list of materials in short (“aṭṭhimayaṃ…pe… saṅkhanābhimayaṃ suttamaya”nti) where Buddha Jayanthi writes it out. Hence the ending. Read 2026-12-09.',
        }},
    ('cv', 8): {
        # read 2026-12-09 (autopilot, cv text part 2) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # §296–298: Buddha Jayanthi's "10." (unit 43, the charnel-ground bed "masārako mañco") opens CST's §297,
            # its "15." (unit 111, the sectarians' white-washed dwellings) CST's §298; the aligner had put both edges
            # eight units late and twenty-four early
            '297': -8, '298': 24,
        },
        # §304–306: Buddha Jayanthi's paragraph that opens with Anāthapiṇḍika lying down mindful of the Buddha (unit
        # 249) holds §304's last sentence and §305's opening, and its unit 262 holds §305's last sentence ("Assosi kho
        # rājagahako seṭṭhī …") and §306's opening (the seṭṭhi's offer): the three paragraphs are one row
        'bjt_join': [['304', '305', '306']],
        'notes': {'304': {'bjt': 'Buddha Jayanthi’s paragraphs run across CST’s breaks here: one holds the end of §304 (Anāthapiṇḍika lies down mindful of the Buddha) and the opening of §305, another the end of §305 and the opening of §306 (the seṭṭhi of Rājagaha’s offer), so the three paragraphs are shown together.'}},
        'read': {
            '304': 'Joined with §305 and §306 (bjt_join): see the note. Read 2026-12-09.',
            '305': 'See §304.',
            '306': 'See §304.',
            '327': 'The same appointments (assigner of lodgings, storekeeper, receiver and distributor of robes, distributor of rice-gruel, fruit and food) from opening to ending; CST gives all but the last in short (“…pe…”), Buddha Jayanthi writes each out with its motion and announcement. Hence the likeness. Read 2026-12-09.',
            '329': 'The same appointments (taker of the cloths, of the bowls, sender of the monastery attendants and of the novices) from opening to ending; CST gives all but the last in short (“…pe…”), Buddha Jayanthi writes them out. Hence the likeness. Read 2026-12-09.',
        }},
    ('cv', 9): {
        # read 2026-12-09 (autopilot, cv text part 2) with tools/align_view.py, in both Pāli texts
        'read': {
            '355': 'Upāli’s questions on the schismatic bound for hell and not, the same from opening (“Siyā nu kho, bhante, saṅghabhedako āpāyiko …”) to ending (the third bhāṇavāra’s closing line in both); Buddha Jayanthi writes out cases CST gives in short (“…pe…”: the doubter’s cases, the eighteen grounds). Hence the likeness. Read 2026-12-09.',
        }},
    ('cv', 10): {
        # read 2026-12-09 (autopilot, cv text part 3) with tools/align_view.py, in both Pāli texts
        # §364–365: Buddha Jayanthi's centred "පඨමං භාණවාරං." (unit 65) closes its first bhāṇavāra after the
        # refectory duties, where CST closes it ("Paṭhamabhāṇavāro niṭṭhito.", end of §364); the aligner had put it
        # at the head of §365's row
        'bjt_shift': {'365': 1},
        'read': {
            '356': 'The visiting bhikkhus’ faults, the same from opening to ending; CST gives the rebuke in short (“netaṃ, bhikkhave, appasannānaṃ vā pasādāya…pe… vigarahitvā…pe…”), Buddha Jayanthi writes it out, and the bhikkhus’ complaint (CST “appicchā…pe…”), while giving the Buddha’s question in short (“-පෙ-”). Hence the likeness. Read 2026-12-09.',
            '365': 'Ending only: CST ends the paragraph with “… bhikkhū āmantesi –”, and its §366 opens with the Buddha’s words; Buddha Jayanthi’s entry goes on with them (“Tena hi, bhikkhave, … paññāpessāmi …”) in the same entry. The same story from opening to ending. Read 2026-12-09.',
            '366': 'Opening only: Buddha Jayanthi’s paragraph that ends §365 goes on with the Buddha’s “Tena hi, bhikkhave, … vattaṃ paññapessāmi …”, the sentence that opens CST’s §366, in one entry, so its §366 opens with the duty itself; the same text in both. Read 2026-12-09.',
            '367': 'Ending only: CST ends the paragraph with “… bhikkhū āmantesi –”, and its §368 opens with the Buddha’s words; Buddha Jayanthi’s entry goes on with them (“Tena hi, bhikkhave, … paññāpessāmi …”) in the same entry. The same story from opening to ending. Read 2026-12-09.',
            '368': 'Opening only: Buddha Jayanthi’s paragraph that ends §367 goes on with the Buddha’s “Tena hi, bhikkhave, … vattaṃ paññapessāmi …”, the sentence that opens CST’s §368, in one entry, so its §368 opens with the duty itself; the same text in both. Read 2026-12-09.',
            '369': 'Ending only: CST ends the story with “‘‘Saccaṃ bhagavā’’ti…pe… vigarahitvā…pe… dhammiṃ kathaṃ katvā bhikkhū āmantesi –”; Buddha Jayanthi’s entry stops at the question “Saccaṃ kira, bhikkhave …?” and its next entry (§370’s first) holds the answer, the rebuke and the Buddha’s “Tena hi …”. The same story. Read 2026-12-09.',
            '370': 'Opening only: see §369; from “Tena hi, bhikkhave, bhikkhūnaṃ senāsanavattaṃ paññapessāmi …” to the closing sentence the same duties in both. Read 2026-12-09.',
            '377': 'Ending only: CST ends the paragraph with “… bhikkhū āmantesi –”, and its §378 opens with the Buddha’s words; Buddha Jayanthi’s entry goes on with them (“Tena hi, bhikkhave, … paññāpessāmi …”) in the same entry. The same story from opening to ending. Read 2026-12-09.',
            '378': 'Opening only: Buddha Jayanthi’s paragraph that ends §377 goes on with the Buddha’s “Tena hi, bhikkhave, … vattaṃ paññapessāmi …”, the sentence that opens CST’s §378, in one entry, so its §378 opens with the duty itself; the same text in both. Read 2026-12-09. Both close with the second bhāṇavāra’s line.',
            '379': 'Ending only: Buddha Jayanthi’s one entry stops at “… bhagavato etamatthaṃ ārocesuṃ.”; the question, answer and rebuke, which CST ends the paragraph with (“… bhikkhū āmantesi –”), open its next entry (§380’s). The same story; CST gives the bhikkhus’ complaint in short (“appicchā…pe…”). Hence the likeness. Read 2026-12-09.',
            '381': 'Ending only: CST ends the paragraph with “… bhikkhū āmantesi –”, and its §382 opens with the Buddha’s words; Buddha Jayanthi’s entry goes on with them (“Tena hi, bhikkhave, … paññāpessāmi …”) in the same entry. The same story from opening to ending. Read 2026-12-09.',
            '382': 'Opening only: Buddha Jayanthi’s paragraph that ends §381 goes on with the Buddha’s “Tena hi, bhikkhave, … vattaṃ paññapessāmi …”, the sentence that opens CST’s §382, in one entry, so its §382 opens with the duty itself; the same text in both. Read 2026-12-09.',
        }},
    ('cv', 11): {
        # read 2026-12-09 (autopilot, cv text part 3) with tools/align_view.py, in both Pāli texts
        # §397–398: Buddha Jayanthi's centred "පඨමං භාණවාරං" (unit 85) closes its first bhāṇavāra after the ten valid
        # suspensions, where CST closes it (end of §397); the aligner had put it at the head of §398's row
        'bjt_shift': {'398': 1},
        'read': {
            '383': 'Ending only: CST ends the paragraph with “Atha kho bhagavā bhikkhū āmantesi –”, which in Buddha Jayanthi opens its next entry (“3. Atha kho bhagavā bhikkhū āmantesi: aṭṭhime …”, §384); Buddha Jayanthi’s page opens with a centred “පඨමභාණවාරං” before the heading. The same story from opening to ending. Read 2026-12-09.',
            '384': 'Opening only: see §383; the same eight wonderful things of the ocean in both. Read 2026-12-09.',
        }},
    ('cv', 12): {
        # read 2026-12-09 (autopilot, cv text part 3) with tools/align_view.py, in both Pāli texts
        # §424–425: Buddha Jayanthi's unit 141 ("Byattāya bhikkhuniyā paṭibalāya saṅgho ñāpetabbo: suṇātu me ayye
        # saṅgho … esā ñatti") is the motion for upasampadā that opens CST's §425 (CST's §424 ends with its
        # introducing clause "… saṅgho ñāpetabbo –"); the aligner had left it in §424's row
        'bjt_shift': {'425': -1},
        'read': {
            '423': 'Ending only: CST ends the paragraph with “Evañca pana, bhikkhave, anusāsitabbā.”, which opens Buddha Jayanthi’s next entry (§424’s first); the same story from opening to ending, with the third bhāṇavāra’s heading over it in CST. Read 2026-12-09.',
            '424': 'After bjt_shift: the instruction, appointment and questions about obstacles, the same in both; its opening is §423’s last sentence (see §423), and its ending is CST’s “Byattāya bhikkhuniyā paṭibalāya saṅgho ñāpetabbo –”, the clause that opens Buddha Jayanthi’s next entry with the motion (§425). Hence the edges. Read 2026-12-09.',
            '425': 'After bjt_shift: the motion and announcement for upasampadā before both Saṅghas, the same from the motion (“Suṇātu me, ayye, saṅgho … esā ñatti”) to the end; Buddha Jayanthi’s entry opens with the introducing clause “Byattāya bhikkhuniyā paṭibalāya saṅgho ñāpetabbo:”, which ends CST’s §424. Hence the opening. Read 2026-12-09.',
        }},
    ('cv', 13): {
        # read 2026-12-09 (autopilot, cv text part 3) with tools/align_view.py, in both Pāli texts
        # §438–439: Buddha Jayanthi's unit 9 (its "5.", the elders going to Rājagaha, the repairs, Ānanda's effort and
        # arahantship) is CST's §438 to its end ("… anupādāya āsavehi cittaṃ vimucci."), with only §439's first
        # sentence ("Atha kho āyasmā ānando arahā samāno sannipātaṃ agamāsi.") after it; the aligner had put it in
        # §439's row
        'bjt_shift': {'439': 1},
        'read': {
            '437': 'Ending only: CST ends the paragraph with “Atha kho āyasmā mahākassapo saṅghaṃ ñāpesi –”, and its §438 opens with the motion; Buddha Jayanthi’s entry goes on with the motion (“… esā ñatti.”). The same story from opening to ending. Read 2026-12-09.',
            '438': 'After bjt_shift: the announcement, the elders going to Rājagaha, the repairs and Ānanda’s arahantship, the same in both; Buddha Jayanthi’s first entry is the announcement without the motion (see §437), and its last (“5.”) ends with “Atha kho āyasmā ānando arahā samāno sannipātaṃ agamāsi.”, §439’s first sentence. Hence the edges. Read 2026-12-09.',
            '439': 'After bjt_shift: Upāli asked about the Vinaya, the same in both from Mahākassapa’s motion to “… āyasmā upāli vissajjesi.”; Ānanda’s coming to the assembly, which opens CST’s paragraph, ends Buddha Jayanthi’s entry before (§438). Hence the opening. Read 2026-12-09.',
        }},
    ('cv', 14): {
        # read 2026-12-09 (autopilot, cv text part 3) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # §449–450: unit 24 (Yasa's report to Sambhūta of the ten points and Sambhūta's assent) is wholly CST's
            # §450; unit 23 holds §449's end (the act of suspension planned, Yasa at Kosambī) and §450's opening
            '450': -1,
            # §456–458: units 63–65 (the motion's announcement, the eight chosen, Ajita, the choice of the
            # Vālikārāma) are CST's §456; units 66–75 (the ten points asked and answered, Buddha Jayanthi's "1."–"10.")
            # are CST's §457, which the aligner had put in §458's row
            '457': 3, '458': 4,
        },
        'read': {
            '449': 'After bjt_shift: Yasa’s account to the lay followers, his acceptance and the Vajjiputtakas’ plan to suspend him, the same in both; Buddha Jayanthi’s last entry goes on past CST’s break with Yasa’s message to the bhikkhus of Pāvā and Avanti and his visit to Sambhūta (§450’s opening). Hence the ending and the likeness. Read 2026-12-09.',
            '450': 'After bjt_shift: the ten points told to Sambhūta, the gathering at Ahogaṅga and the elders’ deliberation, the same in both; the messenger and the visit, which open CST’s paragraph, stand in Buddha Jayanthi’s entry before (§449), and its last entry goes on with Revata at Soreyya (§451’s opening). Hence the edges and the likeness. Read 2026-12-09.',
            '451': 'Opening only: CST opens with “Tena kho pana samayena āyasmā revato soreyye paṭivasati …”, which ends Buddha Jayanthi’s entry before (§450); from “Assosi kho āyasmā revato …” to “… sahajātiyaṃ sambhāvesuṃ” the same in both. Read 2026-12-09.',
            '456': 'After bjt_shift: the Saṅgha’s assembly, the motion and announcement on the committee, the eight chosen, Ajita and the choice of the Vālikārāma, the same in both; Buddha Jayanthi’s last entry goes on with the elders going there and Revata’s and Sabbakāmī’s motions (§457’s opening). Hence the ending. Read 2026-12-09.',
            '457': 'After bjt_shift: the ten points asked and answered, each with its salāka, the same in both (Buddha Jayanthi’s “1.”–“10.”); its opening stands in the entry before (see §456), and the closing announcement “Suṇātu me, bhante, saṅgho. Imāni dasa vatthūni …” opens Buddha Jayanthi’s next entry (§458’s). Hence the edges. Read 2026-12-09.',
            '458': 'Opening and ending: Buddha Jayanthi’s first entry opens with the announcement that ends CST’s §457 (see there); from “Nihatametaṃ, āvuso, adhikaraṇaṃ …” to “… sattasatikāti vuccatīti” the same in both; CST closes with “Dutiyabhāṇavāro niṭṭhito.”, which Buddha Jayanthi does not have. Hence the likeness. Read 2026-12-09.',
        }},
    ('mv', 1): {
        # read 2026-12-13 (autopilot, mv text part 1) with tools/align_view.py, in both Pāli texts
        # Rows joined (bjt_join): a Buddha Jayanthi entry runs across CST's paragraph break
        #   §7–8: its "4." holds "Itiha bhagavato … no dhammadesanāya." (CST's §7's last sentence) and Brahmā's thought
        #         "Atha kho brahmuno sahampatissa … no dhammadesanāyā"ti." (CST's §8's first)
        #   §12–13: its "9." ends with "… aññāya cittaṃ upaṭṭhāpesuṃ. Atha kho bhagavā pañcavaggiye bhikkhū āmantesi:",
        #         the sentence that opens CST's §13; its "8." (the second refusal) is CST's §12 too
        #   §25–26: its "7." holds "Atha kho yaso kulaputto yena isipatanaṃ migadāyo tenupasaṅkami." (CST's §25's last
        #         sentence) and "Tena kho pana samayena bhagavā …" (CST's §26's first); its "6." is §25's too
        #   §57–58: its "8." holds the king's leaving and his announcement of the meal (CST's §57's end) and "Atha kho
        #         bhagavā pubbaṇhasamayaṃ … ime gāthāyo gāyamāno" (CST's §58's opening)
        'bjt_join': [['7', '8'], ['12', '13'], ['25', '26'], ['57', '58']],
        'notes': {
            '7': {'bjt': 'Buddha Jayanthi’s paragraph 4 holds the last sentence of CST’s §7 and the first of §8 (Brahmā Sahampati’s thought), so the two paragraphs are shown together.'},
            '12': {'bjt': 'Buddha Jayanthi’s paragraph 9 ends with the sentence that opens CST’s §13 (“Atha kho bhagavā pañcavaggiye bhikkhū āmantesi”), so the two paragraphs are shown together.'},
            '25': {'bjt': 'Buddha Jayanthi’s paragraph 7 holds the last sentence of CST’s §25 (Yasa going to Isipatana) and the opening of §26, so the two paragraphs are shown together.'},
            '57': {'bjt': 'Buddha Jayanthi’s paragraph 8 holds the end of CST’s §57 (the king announcing the meal) and the opening of §58 (the Blessed One entering Rājagaha), so the two paragraphs are shown together.'},
        },
        'read': {
            '7': 'Joined with §8 (bjt_join): the Blessed One’s reflection on teaching and his verses, the same in both; Buddha Jayanthi’s paragraph 4 runs on into §8. Read 2026-12-13.',
            '8': 'Joined with §7 (bjt_join): Brahmā Sahampati’s thought, his coming and his request in prose and verse, the same in both to “… aññātāro bhavissantī’’ti.”; measured alone the row scores low because its first sentence stands in Buddha Jayanthi’s paragraph 4, with §7. Read 2026-12-13.',
            '12': 'Joined with §13 (bjt_join): the arrival at Isipatana and the five bhikkhus’ three refusals, the same in both to “… aññā cittaṃ upaṭṭhāpesuṃ.”; Buddha Jayanthi’s paragraphs 8–9 (the second and third refusals) were put by the aligner in §13’s row. Read 2026-12-13.',
            '13': 'Joined with §12 (bjt_join): the two extremes and the middle way, the same in both from “Atha kho bhagavā pañcavaggiye bhikkhū āmantesi” to “… nibbānāya saṃvattati.” Read 2026-12-13.',
            '57': 'Joined with §58 (bjt_join): the king’s attainment, his five wishes, his going for refuge and invitation, the same in both; Buddha Jayanthi’s paragraph 8 runs on into §58. Read 2026-12-13.',
            '58': 'Joined with §57 (bjt_join): the entry into Rājagaha and Sakka’s verses, the same in both to “… tassāhaṃ paricārako’’ti.”; measured alone the row’s opening is low because its first sentences stand in Buddha Jayanthi’s paragraph 8, with §57. Read 2026-12-13.',
            '14': 'Ending only: the four noble truths, the same in both; Buddha Jayanthi gives the path factors of the fourth in short (“sammāsaṅkappo -පෙ- sammāsamādhi”) where CST writes them out. Read 2026-12-13.',
            '15': 'The three turnings of the four truths, the same in both from opening to ending; Buddha Jayanthi gives the repeated knowledge formula in short (“-පෙ-”) where CST writes it out. Hence the likeness. Read 2026-12-13.',
            '21': 'The questioning on the five aggregates, the same in both from opening to ending; Buddha Jayanthi gives feeling, perception and formations in short (“vedanā -පෙ- saññā -පෙ- saṅkhārā -පෙ-”) where CST writes them out. Hence the likeness. Read 2026-12-13.',
            '22': 'The aggregates to be seen as “not mine …”, the same in both from opening to ending; Buddha Jayanthi gives feeling, perception and formations in short (“yā kāci vedanā – yā kāci saññā – ye keci saṅkhārā –”) where CST writes them out. Hence the likeness. Read 2026-12-13.',
            '24': 'Ending only: the five bhikkhus’ delight and liberation and the six arahants, the same in both; CST closes with “Pañcavaggiyakathā niṭṭhitā. / Paṭhamabhāṇavāro.”, Buddha Jayanthi with “පඨමකභාණවාරං” alone. Read 2026-12-13.',
            '31': 'Ending only: the fifty friends of Yasa, the same in both to “… ekasaṭṭhi loke arahanto honti.”; CST closes with “Paññāsagihisahāyakapabbajjā niṭṭhitā. / Niṭṭhitā ca pabbajjākathā.”, which Buddha Jayanthi does not have. Read 2026-12-13.',
            '35': 'Ending only: Māra’s second visit, the same in both; CST closes with “Dutiyamārakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '54': 'The Fire Sermon at Gayāsīsa and the thousand bhikkhus’ liberation, the same in both from opening to ending; Buddha Jayanthi gives the sense bases and their sequence in short (“-පෙ-”) where CST writes them out, and its closing lines are “ādittapariyāyaṃ niṭṭhitaṃ. / uruvelapāṭihāriyaṃ. / tatiyabhāṇavāraṃ niṭṭhitaṃ” for CST’s two. Hence the likeness. Read 2026-12-13.',
            '59': 'Ending only: the meal at the king’s house and the gift of the Veḷuvana, the same in both to “… anujānāmi, bhikkhave, ārāma’’nti.”; CST closes with “Bimbisārasamāgamakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('mv', 2): {
        # read 2026-12-13 (autopilot, mv text part 1) with tools/align_view.py, in both Pāli texts; every other row of
        # the page one to one, nothing else flagged
        'read': {
            '81': 'Ending only: the five factors for dismissing a pupil and for not dismissing him, the same in both to “… anatisāro hotī’’ti.”; CST closes with “Paṇāmanā khamāpanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '83': 'Ending only: the five ways dependence on the preceptor lapses and the six on the teacher, the same in both; CST closes with “Nissapaṭippassaddhikathā niṭṭhitā.” (CST-201), which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('mv', 3): {
        # read 2026-12-13 (autopilot, mv text part 1) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # §116–117: units 139–140 (Buddha Jayanthi's "1." and "2.", the rulings on one without a preceptor and on the
            # Saṅgha as preceptor) are CST's §117; the aligner had left them in §116's row
            '117': -2,
            # §125–126: unit 167 ("13. Bālā abyattā anusāsanti …") opens CST's §126's second part; it belongs to §126,
            # not §125 (the rows are joined all the same, see below)
            '126': -1,
            # §126–127: unit 177 ("23. Byattena … ñāpetabbo: Suṇātu me … esā ñatti.") is CST's §127's motion, with
            # only §126's last clause before it
            '127': -1,
        },
        # Rows joined (bjt_join): a Buddha Jayanthi entry runs across CST's paragraph break
        #   §102–103: its "55." holds "Atha kho bhagavā ogaṇena … pakkāmi." (§102's last sentence) and §103's opening
        #   §125–126: its "12." ends with the instruction "Paṭhamaṃ upajjhaṃ gāhāpetabbo … tiṭṭhāhī", §126's first lines
        'bjt_join': [['102', '103'], ['125', '126']],
        'notes': {
            '102': {'bjt': 'Buddha Jayanthi’s paragraph 55 holds the last sentence of CST’s §102 (the Blessed One setting out for Dakkhiṇāgiri) and the opening of §103, so the two paragraphs are shown together.'},
            '125': {'bjt': 'Buddha Jayanthi’s paragraph 12 ends with the instruction that opens CST’s §126 (“Paṭhamaṃ upajjhaṃ gāhāpetabbo …”), so the two paragraphs are shown together.'},
        },
        'read': {
            '89': "Ending only: the man with the five diseases and Jīvaka, the same in both to the ruling “… āpatti dukkaṭassā’’ti.”; CST closes the section with its centred line “Pañcābādhavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '91': "Ending only: Aṅgulimāla and the ruling on the bannered thief, the same in both (Buddha Jayanthi without CST’s “…pe…”); CST closes the section with its centred line “Aṅgulimālacoravatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '92': "Ending only: the jail-breaking thief, the same in both to the ruling; CST closes the section with its centred line “Kārabhedakacoravatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '93': "Ending only: the proclaimed thief, the same in both to the ruling; CST closes the section with its centred line “Likhitakacoravatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '95': "Ending only: the branded man, the same in both to the ruling; CST closes the section with its centred line “Lakkhaṇāhatavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '96': "Ending only: the debtor, the same in both to the ruling; CST closes the section with its centred line “Iṇāyikavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '98': "Ending only: the bald smith, the same in both to the allowance “… bhaṇḍukammāyāti”; CST closes the section with its centred line “Kammārabhaṇḍuvatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '99': "Ending only: the boy Upāli and the ruling on those under twenty, the same in both (each gives parts in short, “…pe…” / “-පෙ-”); CST closes the section with its centred line “Upālidārakavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '100': "Ending only: the family struck by the snake-wind disease and the crow-scarer boy, the same in both; CST closes the section with its centred line “Ahivātakarogavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '106': "Ending only: the novices’ ten training rules, the same in both; CST closes the section with its centred line “Sikkhāpadakathā niṭṭhitā.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '102': "Joined with §103 (bjt_join): the Blessed One’s stay at Rājagaha and the people’s complaint, the same in both; CST closes §102 with “… dakkhiṇāgiriṃ cārikaṃ pakkāmi. / Āhundarikavatthu niṭṭhitaṃ.”, Buddha Jayanthi gives that sentence at the head of its paragraph 55 with §103’s opening. Read 2026-12-13.",
            '103': "Joined with §102 (bjt_join): the return to Rājagaha and the five-, six- and other sets of factors for living without dependence, the same in both; CST closes with “Nissayamuccanakakathā niṭṭhitā. / Pañcakadasavāro niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.",
            '116': "After bjt_shift: the hermaphrodite, the same in both; Buddha Jayanthi adds its closing line “අනුපසම්පන්නෙකාදසවත්ථු නිට්ඨිතං.”, which CST does not have. Read 2026-12-13.",
            '117': "After bjt_shift: those without a preceptor and with an unfit preceptor, the same eleven-and-three rulings in both (Buddha Jayanthi’s “1.”–“5.”, with “-පෙ-” where CST has “…pe…”). Read 2026-12-13.",
            '125': "Joined with §126 (bjt_join): the thirteen obstructing things and the instruction of the candidate, the same in both; Buddha Jayanthi’s paragraph 12 runs on past CST’s break with “Paṭhamaṃ upajjhaṃ gāhāpetabbo … tiṭṭhāhī”, which opens §126. Read 2026-12-13.",
            '126': "Joined with §125 (bjt_join), after bjt_shift: the instructor’s appointment, the questions, the request for upasampadā, the same in both to “… konāmo te upajjhāyoti?”; CST ends with “Byattena bhikkhunā paṭibalena saṅgho ñāpetabbo –”, which opens Buddha Jayanthi’s paragraph 23 with the motion (CST’s §127). Read 2026-12-13.",
            '127': "After bjt_shift: the motion and the three announcements of upasampadā, the same in both; Buddha Jayanthi’s first entry opens with “Byattena bhikkhunā paṭibalena saṅgho ñāpetabbo:”, CST’s last words of §126. Read 2026-12-13.",
        }},
    ('mv', 4): {
        # read 2026-12-13 (autopilot, mv text part 2) with tools/align_view.py, in both Pāli texts; every other row of
        # the page one to one, nothing else flagged
        'read': {
            '178': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sīmokkantikapeyyālaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '179': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Liṅgādidassanaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '180': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Nānāsaṃvāsakādīhi uposathakaraṇaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '181': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Nagantabbavāro niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '183': "Ending only: the persons in whose seated assembly the Pātimokkha is not to be recited, and the two closing rulings (“Na, bhikkhave, pārivāsikapārisuddhidānena …”, “Na ca, bhikkhave, anuposathe …”), the same in both to “… aññatra saṅghasāmaggiyāti”; CST closes with “Vajjanīyapuggalasandassanā niṭṭhitā. / Tatiyabhāṇavāro niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.",
        }},
    ('mv', 5): {
        # read 2026-12-13 (autopilot, mv text part 2) with tools/align_view.py, in both Pāli texts; every other row of
        # the page one to one, nothing else flagged
        # Row joined (bjt_join): Buddha Jayanthi's "37." holds CST's §190's last part ("Idha pana, bhikkhave, upāsikāya
        # sambahule bhikkhū uddissa …pe… ekaṃ sāmaṇeriṃ uddissa …pe…") and all of §191; its "36." is §190's second part
        'bjt_join': [['190', '191']],
        'notes': {
            '190': {'bjt': 'Buddha Jayanthi’s paragraph 37 holds the last part of CST’s §190 (the woman lay follower’s buildings for the bhikkhus, bhikkhunīs and novices) and the whole of §191, so the two paragraphs are shown together.'},
        },
        'read': {
            '184': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Vassūpanāyikānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '186': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Vassāne cārikāpaṭikkhepādi niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '192': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sattāhakaraṇīyānujānatā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '197': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pañcannaṃ appahitepi anujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '198': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sattannaṃ appahitepi anujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '201': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Antarāye anāpattivassacchedavāro niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '202': 'The ten cases of leaving the rains residence because of a schism in the Saṅgha, the same in both, each ending “… pakkamitabbaṃ. Anāpatti vassacchedassa”; the measure is low on a text this repetitive, and in some cases the two editions differ by a word (CST “tesaṃ vacanaṃ”, “tāsaṃ vacanaṃ” and “amukasmiṃ” where Buddha Jayanthi reads “me vacanaṃ” and “asukasmiṃ”); CST closes with its centred line “Saṅghabhede anāpattivassacchedavāro niṭṭhito.”, which Buddha Jayanthi does not have. Read 2026-12-13.',
            '203': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Vajādīsu vassūpagamanaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '204': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Vassaṃ anupagantabbaṭṭhānāni niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '205': "Opening and ending: the agreement at Sāvatthī not to give the going forth during the rains, Visākhā's grandson and her complaint, and the ruling, the same in both; Buddha Jayanthi reads “saṃghena katikā” for CST's “saṅghena evarūpā katikā” in the opening sentence, and CST closes with its centred line “Adhammikakatikā niṭṭhitā.”, which Buddha Jayanthi does not have. Read 2026-12-13.",
            '208': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Paṭissavadukkaṭāpatti niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '190': "Joined with §191 (bjt_join): the woman lay follower's dwelling built for the Saṅgha and her other buildings, the same in both; Buddha Jayanthi's paragraph 36 is CST's second part of §190 (the aligner had put it in §191's row), and its paragraph 37 holds CST's last part of §190 (“sambahule bhikkhū uddissa …pe… ekaṃ sāmaṇeriṃ uddissa”) and the whole of §191 (her buildings for her own use) in one entry. Read 2026-12-13.",
            '191': "Joined with §190 (bjt_join): her buildings for her own use and the call to recite a sutta, the same in both to “… sattāhaṃ sannivatto kātabbo”; measured alone the row's opening is low because Buddha Jayanthi's paragraph 37 opens with §190's last part. Read 2026-12-13.",
        }},
    ('mv', 6): {
        # read 2026-12-13 (autopilot, mv text part 2) with tools/align_view.py, in both Pāli texts; every other row of
        # the page one to one, nothing else flagged
        'read': {
            '211': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Aphāsukavihāro niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '212': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pavāraṇābhedā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '213': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pavāraṇādānānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '214': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Ñātakādiggahaṇakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '218': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Saṅghapavāraṇādippabhedā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '219': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Āpattipaṭikammavidhi niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '220': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Āpatti āvikaraṇavidhi niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '221': 'Ending only: the offence shared by the whole Saṅgha, the same in both to “… pavāraṇāya antarāyo kātabbo”; CST closes with “Sabhāgāpattipaṭikammavidhi niṭṭhitā. / Paṭhamabhāṇavāro niṭṭhito.”, Buddha Jayanthi with its own bhāṇavāra line alone. Read 2026-12-13.',
            '227': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sīmokkantikapeyyālaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '228': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Divasanānattaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '229': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Liṅgādidassanaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '230': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Nānāsaṃvāsakādīhi pavāraṇā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '231': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Na gantabbavāro niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '233': 'Ending only: the persons in whose seated assembly the pavāraṇā is not to be held, and the closing rulings, the same in both to “… aññatra saṅghasāmaggiyā”; CST closes with “Vajjanīyapuggalasandassanā niṭṭhitā. / Dutiyabhāṇavāro niṭṭhito.”, Buddha Jayanthi with its own bhāṇavāra line alone. Read 2026-12-13.',
            '234': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Dvevācikādipavāraṇā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '237': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pavāraṇāṭhapanaṃ niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '238': 'The cases of an offence seen as another class at the pavāraṇā, the same in both from opening to ending; Buddha Jayanthi writes out the cases of a pācittiya, pāṭidesanīya and dukkaṭa (partly in square brackets) where CST gives them in short (“…pe…”). Hence the likeness; CST closes with its centred line “Thullaccayavatthukādi niṭṭhitā.”, which Buddha Jayanthi does not have. Read 2026-12-13.',
            '239': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Vatthuṭhapanādi niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '240': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Bhaṇḍanakārakavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '241': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pavāraṇāsaṅgaho niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('mv', 7): {
        # read 2026-12-13 (autopilot, mv text part 3) with tools/align_view.py, in both Pāli texts; every other row of
        # the page one to one, nothing else flagged
        'read': {
            '244': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Soṇakoḷivisavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '245': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Diguṇādiupāhanapaṭikkhepo niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '246': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sabbanīlikādipaṭikkhepo niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '247': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Omukkaguṇaṅguṇūpāhanānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '249': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Ajjhārāme upāhanapaṭikkhepo niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '252': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Kaṭṭhapādukādipaṭikkhepo niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '253': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Yānādipaṭikkhepo niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '254': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Uccāsayanamahāsayanapaṭikkhepo niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '255': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sabbacammapaṭikkhepo niṭṭhito.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '256': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Gihivikatānuññātādi niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '259': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Mahākaccānassa pañcavaraparidassanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('mv', 8): {
        # read 2026-12-13 (autopilot, mv text part 3) with tools/align_view.py, in both Pāli texts
        # Row joined (bjt_join): Buddha Jayanthi's "46." holds "Atha kho bhagavā keṇiyaṃ jaṭilaṃ … pakkāmi." (CST's
        #   §300's last sentence) and "Atha kho bhagavā āpaṇe yathābhirantaṃ … pakkāmi …" (CST's §301's first); its
        #   "47." and "48." (the Mallas' agreement, Roja) are §301's too
        'bjt_join': [['300', '301']],
        'notes': {
            '300': {'bjt': 'Buddha Jayanthi’s paragraph 46 holds the last sentence of CST’s §300 (the Blessed One leaving Keṇiya) and the first of §301 (setting out from Āpaṇa for Kusinārā), so the two paragraphs are shown together.'},
        },
        'read': {
            '262': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pañcabhesajjakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '269': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Mūlādibhesajjakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '273': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Guḷādianujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '274': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Antovuṭṭhādipaṭikkhepakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '276': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Uggahitapaṭiggahaṇā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '278': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Paṭiggahitādi anujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '279': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Satthakammapaṭikkhepakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '280': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Manussamaṃsapaṭikkhepakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '281': 'Ending only: the meats of elephant, horse, dog, snake, lion, tiger, leopard, bear and hyena refused, the same in both to “… āpatti dukkaṭassāti.”; CST closes with “Hatthimaṃsādipaṭikkhepakathā niṭṭhitā. / Suppiyabhāṇavāro niṭṭhito dutiyo.”, Buddha Jayanthi with its own bhāṇavāra line alone (“සුප්පියභාණවාරො දුතියො.”). Read 2026-12-13.',
            '282': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Yāgumadhugoḷakānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '283': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Taruṇapasannamahāmattavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '284': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Belaṭṭhakaccānavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '285': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pāṭaligāmavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '286': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sunidhavassakāravatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '287': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Koṭigāme saccakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '288': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Ambapālīvatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '289': 'Ending only: the Licchavis, Ambapālī’s meal and the gift of her park, the same in both to “… kūṭāgārasālāyaṃ.”; CST closes with “Licchavīvatthu niṭṭhitaṃ. / Licchavibhāṇavāro niṭṭhito tatiyo.”, Buddha Jayanthi with its own bhāṇavāra line alone (“ලිච්ඡවීභාණවාරො තතියො.”). Read 2026-12-13.',
            '294': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sīhasenāpativatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '295': 'Ending only: the allowable places (kappiyabhūmi), the same in both to “… gahapatiṃ sammutinti.”; CST closes with “Kappiyabhūmianujānanā niṭṭhitā. / Sīhabhāṇavāro niṭṭhito catuttho.”, Buddha Jayanthi with its own bhāṇavāra line alone (“සීහභාණවාරො චතුත්ථො.”). Read 2026-12-13.',
            '298': 'Meṇḍaka the householder at Bhaddiya, the same in both from opening to “… uṭṭhāyāsanā pakkāmi.”; CST gives the gradual talk and the going for refuge in short (“dānakathaṃ…pe… apparappaccayo”, twice), Buddha Jayanthi writes them out, hence the likeness; CST closes with its centred line “Meṇḍakagahapativattha niṭṭhitaṃ.” (CST-202), which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '299': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pañcagorasādianujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '300': 'Joined with §301 (bjt_join): Keṇiya the matted-hair ascetic, his drinks and his meal, the Blessed One’s verses, the same in both; CST closes with “Atha kho bhagavā keṇiyaṃ jaṭilaṃ … pakkāmi. / Keṇiyajaṭilavatthu niṭṭhitaṃ.”, and Buddha Jayanthi’s paragraph 46 gives that sentence with §301’s first (the setting out for Kusinārā), its 47 and 48 the Mallas’ agreement and Roja. Read 2026-12-13.',
            '301': 'Joined with §300 (bjt_join): the setting out from Āpaṇa for Kusinārā, Roja the Malla and Ānanda, the same in both to “… tava ceva paṭiggahissanti aññesañcā’’ti.”; measured alone the row’s opening is low because its first sentences stand in Buddha Jayanthi’s paragraphs 46–48, with §300. Read 2026-12-13.',
            '302': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Rojamallavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '304': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Vuḍḍhapabbajitavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '305': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Catumahāpadesakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('mv', 9): {
        # read 2026-12-13 (autopilot, mv text part 3) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # §315–317: units 67–70 (the samādāya set in short with its instruction, and the vippakata-ādāya set,
            # "16.", "17.", with Buddha Jayanthi's bracketed headings) are CST's §316; units 71–74 (the vippakata-
            # samādāya cases "1."–"3." and "[විප්පකතසමාදායතිකං 1.]") are CST's §317's first three
            '316': -4,
            '317': -4,
            # §318–319: units 105–108 (the āsā cases "1."–"4." with "paccessanti") are CST's §319's first four
            '319': -4,
            # §321–323: the nine apavilāyana cases, three to each CST paragraph: units 134–136 ("4."–"6.") are §322,
            # unit 137 ("7.") §323
            '322': -3,
            '323': -1,
        },
        'read': {
            '310': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Kathinānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '325': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Palibodhāpalibodhakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('mv', 10): {
        # read 2026-12-13 (autopilot, mv text part 3) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # §375–376: unit 213 ("66.", the first case of a schism before the robe-cloth has arisen) is CST's §376's
            # first case
            '376': -1,
        },
        # Rows joined (bjt_join): a Buddha Jayanthi entry runs across CST's paragraph break
        #   §373–374: its "58." opens with "Bhagavato etamatthaṃ ārocesuṃ." (§373's last sentence) and goes on with
        #             the first ruling (§374's first)
        #   §377–378: its "72." opens with "Bhagavato etamatthaṃ ārocesuṃ." (§377's last sentence) and goes on with
        #             the first case of a robe sent by another's hand (§378's first)
        'bjt_join': [['373', '374'], ['377', '378']],
        'notes': {
            '373': {'bjt': 'Buddha Jayanthi’s paragraph 58 holds the last sentence of CST’s §373 (“they reported this matter to the Blessed One”) and the first ruling of §374, so the two paragraphs are shown together.'},
            '377': {'bjt': 'Buddha Jayanthi’s paragraph 72 holds the last sentence of CST’s §377 (“they reported this matter to the Blessed One”) and the first case of §378, so the two paragraphs are shown together.'},
        },
        'read': {
            '330': 'Ending only: the treasurer’s wife and Abhaya’s dwelling for Jīvaka, the same in both; in the last sentence Buddha Jayanthi reads “… abhayassa rājakumārassa paṭissutvā antepure nivesanaṃ māpesi” where CST repeats “abhayassa rājakumārassa” before “antepure”; CST closes with its centred line “Seṭṭhibhariyāvatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '331': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Bimbisārarājavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '332': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Rājagahaseṭṭhivatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '333': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Seṭṭhiputtavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '334': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pajjotarājavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '335': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Siveyyakadussayugakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '336': 'Ending only: the Blessed One’s purge, the same in both to “… alaṃ yūsapiṇḍapātenā’’ti.” (CST with its variant note inside the sentence); CST closes with its centred line “Samattiṃsavirecanakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '337': 'Ending only: Jīvaka’s request and the allowance of householders’ robes, the same in both to “… anujānāmi, bhikkhave, kojavanti.”; CST closes with “Varayācanākathā niṭṭhitā. / Paṭhamabhāṇavāro niṭṭhito.”, Buddha Jayanthi with its own bhāṇavāra line alone (“පඨමභාණවාරො නිට්ඨිතො.”). Read 2026-12-13.',
            '340': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Kambalānujānanādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '341': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Paṃsukūlapariyesanakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '342': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Cīvarapaṭiggāhakasammutikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '343': 'Ending only: the storeroom and its keeper, the distributor of robes and the share by lot, the same in both to “… kusapātaṃ kātunti.” (CST with its variant notes inside the sentences); CST closes with its centred line “Bhaṇḍāgārasammutiādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '344': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Cīvararajanakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '345': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Chinnakacīvarānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '346': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Ticīvarānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '348': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Atirekacīvarakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '352': 'Ending only: Visākhā’s eight boons, the same in both to “… bhikkhunisaṅghassa udakasāṭika’’nti.”; CST closes with “Visākhāvatthu niṭṭhitaṃ. / Visākhābhāṇavāro niṭṭhito.”, Buddha Jayanthi with its own bhāṇavāra line alone (“විසාඛභාණවාරං නිට්ඨිතං.”). Read 2026-12-13.',
            '357': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Nisīdanādianujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '362': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pacchimavikappanupagacīvarādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '363': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Saṅghikacīvaruppādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '364': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Upanandasakyaputtavatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '366': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Gilānavatthukathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '370': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Naggiyapaṭikkhepakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '371': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Kusacīrādipaṭikkhepakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '372': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Sabbanīlakādipaṭikkhepakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '373': 'Joined with §374 (bjt_join): bhikkhus who leave, disrobe or die after the rains before the robe-cloth has arisen, the same in both to “… bhagavato etamatthaṃ ārocesuṃ.”; Buddha Jayanthi’s paragraph 58 gives that sentence with §374’s first ruling. Read 2026-12-13.',
            '375': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Vassaṃ vuṭṭhānaṃ anuppannacīvarakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '376': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Saṅghe bhinne cīvaruppādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '377': 'Joined with §378 (bjt_join): Revata’s robe for Sāriputta, the same in both to “… bhagavato etamatthaṃ ārocesuṃ.”; Buddha Jayanthi’s paragraph 72 gives that sentence with §378’s first case. Read 2026-12-13.',
            '378': 'Joined with §377 (bjt_join): the ten cases of a robe sent by another’s hand, five with “dehī” and five with “dammī”, the same in both, case by case, to “… svādhiṭṭhitaṃ.”; measured alone the row scores low because its first case stands in Buddha Jayanthi’s paragraph 72, with §377; CST closes with its centred line “Duggahitasuggahitādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '379': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Aṭṭhacīvaramātikā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '374': 'Joined with §373 (bjt_join): the four rulings on robe-cloth not yet arisen, the same in both; measured alone the row’s opening is low because its first sentence stands in Buddha Jayanthi’s paragraph 58, with §373. Read 2026-12-13.',
        }},
    ('mv', 11): {
        # read 2026-12-13 (autopilot, mv text part 4) with tools/align_view.py, in both Pāli texts
        # Rows joined (bjt_join): a Buddha Jayanthi entry runs across CST's paragraph break
        #   §382–383: its "27." opens with "Netaṃ, bhikkhave, appasannānaṃ vā pasādāya -pe- vigarahitvā -pe- dhammiṃ
        #             kathaṃ katvā bhikkhū āmantesi" (§382's last sentence) and goes on with the ruling of §383
        #   §385–386: its "36." opens with "Saccaṃ bhagavā -pe- vigarahitvā dhammiṃ kathaṃ katvā bhikkhū āmantesi"
        #             (§385's last sentences) and goes on with the ruling of §386; its "35." (the report to the
        #             Blessed One) is §385's
        'bjt_join': [['382', '383'], ['385', '386']],
        'notes': {
            '382': {'bjt': 'Buddha Jayanthi’s paragraph 27 holds the last sentence of CST’s §382 (the Blessed One’s rebuke, and that he addressed the bhikkhus) and the ruling of §383, so the two paragraphs are shown together.'},
            '385': {'bjt': 'Buddha Jayanthi’s paragraph 36 holds the last sentences of CST’s §385 (the bhikkhus’ “yes, Blessed One”, the rebuke, and that he addressed the bhikkhus) and the ruling of §386, so the two paragraphs are shown together.'},
        },
        'read': {
            '382': 'Joined with §383 (bjt_join): the bhikkhus of Campā’s acts, the complaint and the questioning, the same in both to “… dhammiṃ kathaṃ katvā bhikkhū āmantesi –”; Buddha Jayanthi gives that last sentence in its paragraph 27, with §383’s ruling that such acts are no acts and not to be done, which is the same in both to “… saṅghopi saṅghaṃ ukkhipati akammaṃ na ca karaṇīyaṃ.” Read 2026-12-13.',
            '385': 'Joined with §386 (bjt_join): the group of six’s acts and the complaint (Buddha Jayanthi’s 33–34), the report to the Blessed One (its 35), the same in both; its 36 opens with “Saccaṃ bhagavā -pe- … āmantesi”, §385’s last sentences, and goes on with §386’s ruling, the same in both to “… paṭikuṭṭhakatañce, bhikkhave, kammaṃ adhammikaṃ kuppaṃ aṭṭhānārahaṃ akammaṃ na ca karaṇīyaṃ.”; CST has no closing line here. Read 2026-12-13.',
            '396': 'Ending only: the two kinds of expulsion and of restoration, the same in both from opening to its last sentence; CST closes with “Dvenissāraṇādikathā niṭṭhitā. / Vāsabhagāmabhāṇavāro niṭṭhito paṭhamo.”, Buddha Jayanthi with its own bhāṇavāra line alone (“වාසභගාමභාණවාරං පඨමං.”). Read 2026-12-13.',
            '381': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Kassapagottabhikkhuvatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '384': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Adhammena vaggādikammakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '387': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Ñattivipannakammādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '392': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Catuvaggakaraṇādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '394': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pārivāsikādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '399': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Adhammakammādikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '411': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Tajjanīyakammakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '412': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Niyassakammakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '413': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pabbājanīyakammakatā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '414': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Paṭisāraṇīyakammakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '415': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Adassane ukkhepanīyakammakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '416': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭikamme ukkhepanīyakammakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '417': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭinissagge ukkhepanīyakammakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '422': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Tajjanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '423': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Niyassakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '424': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pabbājanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '425': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Paṭisāraṇīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '426': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Adassane ukkhepanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '427': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭikamme ukkhepanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '428': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭinissagge ukkhepanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '433': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Tajjanīyakammavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '434': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Niyassakammavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '435': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pabbājanīyakammavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '436': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Paṭisāraṇīyakammavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '437': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Adassane ukkhepanīyakammavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '438': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭikamme ukkhepanīyakammavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '439': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭinissagge ukkhepanīyakammavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '444': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Tajjanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '445': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Niyassakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '446': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pabbājanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '447': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Paṭisāraṇīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '448': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Adassane ukkhepanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '449': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭikamme ukkhepanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '450': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Appaṭinissagge ukkhepanīyakammapaṭippassaddhikathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('mv', 12): {
        # read 2026-12-13 (autopilot, mv text part 4) with tools/align_view.py, in both Pāli texts: every row one to
        # one; the flags are CST's centred section closing lines
        'read': {
            '457': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Kosambakavivādakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '464': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Dīghāvuvatthu niṭṭhitaṃ.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '465': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Bālakaloṇakagamanakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '466': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pācinavaṃsadāyagamanakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '467': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Pālileyyakagamanakathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '473': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Aṭṭhārasavatthukathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '474': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Osāraṇānujānanā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '475': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Saṅghasāmaggīkathā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
            '477': 'Ending only: the section the same in both from opening to its last sentence; CST closes it with its centred line “Upālisaṅghasāmaggīpucchā niṭṭhitā.”, which Buddha Jayanthi does not have there. Read 2026-12-13.',
        }},
    ('pv', 1): {
        # read 2026-12-14 (autopilot, pv text part 1) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # §21–22: Buddha Jayanthi gives the first aniyata's questions in short as one entry ("… kattha paññatto -pe-
            #   kenābhatanti.", CST's §21); its next eleven units ("1. … kattha paññattoti : sāvatthiyaṃ paññatto." to
            #   the āpattikkhandha answer) are the answers, CST's §22; the aligner had left them in §21's row
            '22': -11,
            # §150–156, the Sekhiya's seven vaggas: Buddha Jayanthi gives the same 75 rules in the same order, each vagga
            #   closed by its line ("පරිමණ්ඩලවග්ගො පඨමො." … "පාදුකවග්ගො සත්තමො."), as CST does; the aligner had put each
            #   edge some rules early. Read rule by rule: each row now runs from the vagga's first rule ("1. Anādariyaṃ
            #   paṭicca …") to its closing line
            '151': 11, '152': 10, '153': 14, '154': 7, '155': 7, '156': 4,
            # the Nissaggiya's and Pācittiya's vagga closing lines ("කඨිනවග්ගො පඨමො." … "සහධම්මිකවග්ගො අට්ඨමො."), a unit
            #   of their own in Buddha Jayanthi after the vagga's last rule, where CST gives its centred line at the end
            #   of the vagga's last rule's row: the aligner had put each at the head of the next rule's row; read unit by
            #   unit, each goes back to the rule it follows (the Musāvāda-, Bhūtagāma- and Rājavagga's were in place)
            '34': 1, '44': 1, '84': 1, '94': 1, '104': 1, '114': 1, '124': 1, '136': 1,
        },
        'read': {
            '8': 'Ending only: the first saṅghādisesa’s questions and answers, the same in both from “Yaṃ tena bhagavatā … upakkamitvā asuciṃ mocentassa saṅghādiseso kattha paññattoti?” to “Kenābhatanti? Paramparābhataṃ.”; CST then writes out the lineage verses (“Upāli dāsako ceva … piṭakaṃ tambapaṇṇiyāti.”), Buddha Jayanthi gives them in short (“උපාලි දාසකො චෙව -පෙ- තම්බපණ්ණියාති.”). Read 2026-12-14.',
            '21': 'After bjt_shift: the questions on the first aniyata, CST’s list written out (“… kattha paññatto? Kaṃ ārabbha? … kassa vacanaṃ kenābhatanti.”), Buddha Jayanthi’s in short (“… paṭhamo aniyato kattha paññatto -පෙ- කෙනාභතන්ති.”), one entry. Hence the likeness; opening alike. CST-239 (“aniṃyato”). Read 2026-12-14.',
            '22': 'After bjt_shift: the answers on the first aniyata, the same in both from “Yaṃ tena … paṭhamo aniyato kattha paññattoti? Sāvatthiyaṃ paññatto.” to “Kenābhatanti? Paramparābhataṃ”; CST then writes out the lineage verses, Buddha Jayanthi gives them in short (“උපාලි දාසකො -පෙ- තම්බපණ්ණියාති.”). Read 2026-12-14.',
            '53': 'Ending only: the tenth nissaggiya and the summary verse of the thirty, the same in both; Buddha Jayanthi adds the closing line “තිංසනිස්සග්ගියා පාචිත්තියා නිට්ඨිතා.”, which CST does not have here. Read 2026-12-14.',
            '151': 'After bjt_shift: the Sekhiya’s second vagga, from its first rule to its closing line “උජ්ජග්ඝිකවග්ගො දුතියො.”, the same ten rules in both in the same order (Buddha Jayanthi numbers them 1–10); each edition writes out the questions and answers of some rules and gives the others in short (“…pe…” / “-පෙ-”), not always the same ones. Hence the likeness. Read rule by rule 2026-12-14.',
            '152': 'After bjt_shift: the Sekhiya’s third vagga, from its first rule to its closing line “ඛම්භකතවග්ගො තතියො.”, the same ten rules in both in the same order (Buddha Jayanthi numbers them 1–10); each edition writes out the questions and answers of some rules and gives the others in short (“…pe…” / “-පෙ-”), not always the same ones. Hence the likeness. Read rule by rule 2026-12-14.',
            '153': 'After bjt_shift: the Sekhiya’s fourth vagga, from its first rule to its closing line “පිණ්ඩපාතවග්ගො චතුත්ථො.”, the same ten rules in both in the same order (Buddha Jayanthi numbers them 1–10); each edition writes out the questions and answers of some rules and gives the others in short (“…pe…” / “-පෙ-”), not always the same ones. Hence the likeness. Read rule by rule 2026-12-14.',
            '154': 'After bjt_shift: the Sekhiya’s fifth vagga, from its first rule to its closing line “කබළවග්ගො පඤ්චමො.”, the same ten rules in both in the same order (Buddha Jayanthi numbers them 1–10); each edition writes out the questions and answers of some rules and gives the others in short (“…pe…” / “-පෙ-”), not always the same ones; Buddha Jayanthi’s closing line spells it “කබලවග්ගො”. Hence the likeness. Read rule by rule 2026-12-14.',
            '155': 'After bjt_shift: the Sekhiya’s sixth vagga, from its first rule to its closing line “සුරුසුරුවග්ගො ඡට්ඨො.”, the same ten rules in both in the same order (Buddha Jayanthi numbers them 1–10); each edition writes out the questions and answers of some rules and gives the others in short (“…pe…” / “-පෙ-”), not always the same ones. Hence the likeness. Read rule by rule 2026-12-14.',
            '156': 'After bjt_shift: the Sekhiya’s seventh vagga, from its first rule to its closing line “පාදුකවග්ගො සත්තමො.”, the same fifteen rules in both in the same order (Buddha Jayanthi numbers them 1–15); each edition writes out the questions and answers of some rules and gives the others in short (“…pe…” / “-පෙ-”), not always the same ones. Hence the likeness. Read rule by rule 2026-12-14.',
        },
    },
    ('pv', 2): {
        # read 2026-12-14 (autopilot, pv text part 1) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # Buddha Jayanthi gives each vagga's closing line ("කඨිනවග්ගො පඨමො." … "සුරුසුරුවග්ගො ඡට්ඨො.") as a unit of
            #   its own after the vagga's last rule, as CST gives its centred line at the end of the vagga's row; the
            #   aligner had put that unit at the head of the next vagga's row. Each goes back to the vagga it closes
            #   (read unit by unit: the Nissaggiya's Kathina and Kosiya, the Pācittiya's Musāvāda … Sahadhammika, the
            #   Sekhiya's Parimaṇḍala … Surusuru vaggas)
            '163': 1, '164': 1, '166': 1, '167': 1, '168': 1, '169': 1, '170': 1, '171': 1, '172': 1, '173': 1,
            '176': 1, '177': 1, '178': 1, '179': 1, '180': 1, '181': 1,
        },
        'read': {
            '189': 'Opening only: the second pārājika’s questions and answers, the same in both from “… adinnaṃ ādiyanapaccayā pārājikaṃ kattha paññattanti?” to “… samuṭṭhāti…pe….”; Buddha Jayanthi opens in short (“2. යං තෙන භගවතා -පෙ- අදින්නං …”) where CST writes the frame out. Read 2026-12-14.',
            '190': 'Ending only: the third pārājika’s questions and answers, the same in both from “Sañcicca manussaviggahaṃ …” to “… tīhi samuṭṭhānehi samuṭṭhāti”; CST then writes out the three origins (“siyā kāyato ca cittato ca …”) before its “…pe…”, Buddha Jayanthi gives them in short (“-පෙ-”). Read 2026-12-14.',
        },
    },
    ('pv', 3): {
        # read 2026-12-14 (autopilot, pv text part 1) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # the bhikkhunīs' Pācittiya vaggas' closing lines ("ලසුණවග්ගො පඨමො." … "කුමාරීභූතවග්ගො අට්ඨමො."), a unit of
            #   their own in Buddha Jayanthi after the vagga's last rule, where CST gives its centred line at the end of
            #   the vagga's row: the aligner had put each at the head of the next vagga's row, in the Katthapaññattivāra
            #   (§219–226) and the Katāpattivāra (§232–239); read unit by unit, each goes back to the vagga it closes
            '219': 1, '220': 1, '221': 1, '222': 1, '223': 1, '224': 1, '225': 1, '226': 1,
            '232': 1, '233': 1, '234': 1, '235': 1, '236': 1, '237': 1, '238': 1, '239': 1,
        },
        'read': {
            '206': 'Ending only: the questions on the bhikkhunīs’ first saṅghādisesa, given in short in both: CST “… kattha paññatto? Kaṃ ārabbha? Kismiṃ vatthusmiṃ…pe… kenābhatanti?”, Buddha Jayanthi “… kattha paññatto -පෙ- කෙනාභතන්ති.”, one entry. Read 2026-12-14.',
            '207': 'Ending only: the answers on the first saṅghādisesa, the same in both from “Yaṃ tena … ussayavādikāya bhikkhuniyā aḍḍaṃ karontiyā saṅghādiseso kattha paññattoti?” to “Kenābhatanti? Paramparābhataṃ”; CST then writes out the lineage verses, Buddha Jayanthi gives them in short (“උපාලි දාසකො චෙව -පෙ- පිටකං තම්බපණ්ණියාති.”). Read 2026-12-14.',
            '227': 'The eight pāṭidesanīyas, the same eight in the same order in both, with the closing line, summary verse, the note on the rules given in short and the vāra’s closing line; CST writes out each rule’s questions and answers, Buddha Jayanthi writes out the first and gives the other seven in short (“-පෙ-”). Hence the likeness; opening and ending alike. Read 2026-12-14.',
            '248': 'Opening only: the bhikkhunīs’ saṅghādisesas to the pāṭidesanīyas asked “kattha paññatto” in the paccaya form (“… aḍḍaṃ karaṇapaccayā saṅghādiseso …”), the same in both to “Katthapaññattivāro niṭṭhito paṭhamo.”; Buddha Jayanthi opens in short (“1. යං තෙන භගවතා -පෙ- උස්සයවාදිකාය …”) where CST writes the frame out. Read 2026-12-14.',
        },
    },
    ('pv', 4): {
        # read 2026-12-14 (autopilot, pv text part 1): the Samuṭṭhānasīsasaṅkhepa, 14 rows, nothing flagged (lowest
        # likeness 0.86, lowest edge 0.93); every row's first and last Buddha Jayanthi unit read against CST's in both
        # Pāli texts all the same: one to one, no vagga closing line out of place
    },
    ('pv', 5): {
        # read 2026-12-14 (autopilot, pv text part 2): the Antarapeyyāla with its Samathabheda, 49 rows, nothing flagged
        # (lowest likeness 0.87, §319, both edges 1.0: the same text, Buddha Jayanthi numbering the questions); every
        # row's first unit checked by script: none opens with a closing line of the section before
    },
    ('pv', 8): {
        # read 2026-12-14 (autopilot, pv text part 2) with tools/align_view.py, in both Pāli texts
        'read': {
            '332': 'The questions on the beginning, middle and end of each act and agreement, the same list in the same order in both from “Uposathakammassa ko ādi …” to “… daṇḍasikkāsammutiyā ko ādi, kiṃ majjhe, kiṃ pariyosānaṃ?”; CST writes out the frame of many questions, Buddha Jayanthi gives most in short (“-පෙ-”), and closes with “පුච්ඡා නිට්ඨිතා”, which CST has not. Hence the likeness. Read 2026-12-14.',
            '333': 'Ending only (0.78): the answers, the same in both to “… kammavācā pariyosānaṃ.” and “Uposathādipucchāvissajjanā niṭṭhitā.”; Buddha Jayanthi adds “විස්සජ්ජනා නිට්ඨිතා.” before that line. Read 2026-12-14.',
        },
    },
    ('pv', 9): {
        # read 2026-12-14 (autopilot, pv text part 2): nothing flagged; §339's ending (0.68 by the score, not flagged)
        # read: the same verses to “… nibbānaṃ arahato gatīti.”; CST closes the row with “Gāthāsaṅgaṇikaṃ.”, which
        # Buddha Jayanthi gives among its closing entries
    },
    ('pv', 10): {
        # read 2026-12-14 (autopilot, pv text part 2) with tools/align_view.py, in both Pāli texts
        'bjt_shift': {
            # the Adhikaraṇādhippāya (§348) ends with the fourth case, “කිච්චාධිකරණං න හොති විවාදාධිකරණං … එවං
            #   කිච්චාධිකරණපච්චයා හොති … ආපත්තාධිකරණං.” (BJT unit 54), which the aligner had given to the Pucchāvāra
            #   (§349); the Pucchāvāra's questions “1. යත්ථ සතිවිනයො තත්ථ සම්මුඛාවිනයො, … තත්ථ තිණවත්ථාරකො.” (unit 55)
            #   it had given to the Vissajjanāvāra (§350). Buddha Jayanthi has no heading for either vāra here. Applied
            #   in this order: unit 55 to §349, then unit 54 to §348
            '350': 1, '349': 1,
        },
    },
    ('pv', 11): {
        # read 2026-12-14 (autopilot, pv text part 3): the Aparagāthāsaṅgaṇika, one row (§359, 22 Buddha Jayanthi
        # units), nothing flagged (likeness 0.99, edges 0.95 or more); its first and last units read against CST's
        # in both Pāli texts: the same verses
    },
    ('pv', 12): {
        # read 2026-12-14 (autopilot, pv text part 3): the Codanākaṇḍa, 5 rows, nothing flagged; §360's ending (0.78,
        # not flagged) read: the same questions to “… titthiyasāvakānaṃ sutvā parisaṅkasī’’ti?”; Buddha Jayanthi gives
        # the list of offences and persons in short (“-පෙ-”), CST writes them out. Every other row's edges 0.95 or more
    },
    ('pv', 13): {
        # read 2026-12-14 (autopilot, pv text part 3): the Cūḷasaṅgāma, 3 rows, nothing flagged (likeness 0.97 or
        # more, edges 0.95 or more); every row's first and last unit read all the same: one to one
    },
    ('pv', 14): {
        # read 2026-12-14 (autopilot, pv text part 3): the Mahāsaṅgāma, 35 rows, nothing flagged. §389 (0.88, ending
        # 0.65) and §390 (0.81, ending 0.70) read in both Pāli texts: “Kathaṃ pekkhanīye ṭhāne pekkhati? …” and “Kathaṃ
        # pasādanīye ṭhāne pasādeti? …”, the same text to “Evaṃ pekkhanīye ṭhāne pekkhati.” / “Evaṃ pasādanīye ṭhāne
        # pasādeti.”; CST writes the last two cases out, Buddha Jayanthi gives them in short (“-පෙ-”). Right as lined
        # up. No row opens with a closing line of the section before (checked by script)
    },
    ('pv', 15): {
        # read 2026-12-14 (autopilot, pv text part 3): the Kathinabheda, 14 rows, nothing flagged (likeness 0.93 or
        # more, edges 0.90 or more); every row's first and last unit read all the same: one to one
    },
    ('pv', 16): {
        # read 2026-12-14 (autopilot, pv text part 4): the Upālipañcaka, 53 rows, nothing flagged (likeness 0.93 or
        # more, edges 0.90 or more but §469's ending 0.80: the same text, CST's closing line “Kathinatthāravaggo niṭṭhito
        # cuddasamo.”, Buddha Jayanthi's without “niṭṭhito”); every row's first and last Buddha Jayanthi unit printed by script beside CST's
        # opening and ending and read in both Pāli texts: one to one. Every row opens with a numbered Buddha Jayanthi
        # entry (no vagga closing line or summary verse out of place); each vagga's summary verse (“… paṭhamo
        # vaggasaṅgahoti” …) closes its last row in both editions
    },
    ('pv', 17): {
        # read 2026-12-14 (autopilot, pv text part 4) with tools/align_view.py, in both Pāli texts
        'read': {
            '473': "The seven classes of rules (four pārājikas, thirteen saṅghādisesas, two aniyatas, thirty nissaggiyas, ninety-two pācittiyas, four pāṭidesanīyas, seventy-five sekhiyas) with the ways each originates, the same text in the same order in both, from “Cattāro pārājikā katihi samuṭṭhānehi samuṭṭhanti?” to “… kāyato ca vācato ca cittato ca samuṭṭhanti.”; Buddha Jayanthi numbers the classes 1–7, spells “samuṭṭhahanti” in places and divides the saṅghādisesas' six ways into two entries. The likeness is low because the text repeats itself and differs in punctuation and spelling. CST's “siyā kāyato ca vācato na samuṭṭhanti, na cittato” among the saṅghādisesas is Buddha Jayanthi's “… ca samuṭṭhanti …” (CST-240). Right as lined up. Read 2026-12-14.",
        },
    },
    ('pv', 18): {
        # read 2026-12-14 (autopilot, pv text part 4): the Dutiyagāthāsaṅgaṇika, 5 rows of verses, nothing flagged
        # (likeness 0.98 or more, edges 0.95 or more); each row's first and last verse read in both Pāli texts: one to
        # one, Buddha Jayanthi numbering the verses 1–109 through the chapter
    },
    ('pv', 19): {
        # read 2026-12-14 (autopilot, pv text part 4): the Sedamocanagāthā, 3 rows of verses, nothing flagged (likeness
        # 0.99 or more, edges 0.97 or more); each row's first and last verse read in both Pāli texts: one to one
    },
    ('pv', 20): {
        # read 2026-12-14 (autopilot, pv text part 4): the Pañcavagga, 20 rows, nothing flagged; §497–500 (ending 0.82,
        # not flagged) read: each vagga's last paragraph with its closing line, the same text in both, CST's “… vaggo
        # niṭṭhito paṭhamo.” against Buddha Jayanthi's “… වග්ගො පඨමො.” (no niṭṭhito); at §497 CST also writes out the
        # five-member act that Buddha Jayanthi gives in short (“-පෙ-”). Every row's first unit a numbered entry
    },
}
