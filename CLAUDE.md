# Vinaya Piṭaka site — instructions for Claude

A static website (to be hosted on Netlify from this repository, folder `site/`) presenting the Vinaya Piṭaka: the Pāli
of the Chaṭṭha Saṅgāyana edition and the Buddha Jayanthi Sinhala translation, verbatim, lined up paragraph by
paragraph. It is the sixth of the owner's sites, after the Dīgha, Majjhima, Saṃyutta, Aṅguttara and Khuddaka Nikāya
sites, and is built the same way. **The closest precedent is etomelk/khuddaka-nikaya-sinhala** (finished 2026-11-30):
its `CLAUDE.md`, `AUTOPILOT.md` and `tools/` hold the history of every rule, and its rules all apply here unless the
owner decides otherwise. Where it is silent, the other Sinhala sites' `CLAUDE.md` files (etomelk/digha-, majjhima-,
samyutta-, anguttara-nikaya-sinhala) are the precedent. The owner reads Sinhala and English; reply in plain English,
keep Pāli and Sinhala in Sinhala script on the pages.

**Accuracy matters more than anything else.** Never invent a quotation, rule number, count or doctrine. If something
cannot be checked against the sources below, say so on the page (as a reading) or leave it out.

## Status

**2026-12-07, the repository was started** (in conversation with the owner). Push access works (the Claude GitHub App
is on the repository). The first branches were `setup` (the source setup and the counting scripts) and `bhikkhunivibhanga` (everything
below).

- **Sources read and counted** (see Sources; the counts can be run again with `tools/survey/`).
- **Tools ported** (see "How a page is made").
- **The first page is built for the owner to settle the layout**: `site/bhi/vagga-1.html`, the Bhikkhunīvibhaṅga's
  Pārājikakaṇḍa (CST `vin02m1` §656–677, four rules, 22 numbered paragraphs, about 2,410 words of Pāli; Buddha Jayanthi
  `vp-pct-2.json`, 91 entry pairs and 2 closing entries). Every CST paragraph has its Buddha Jayanthi entries beside
  it: likeness 0.87–1.0, every row's opening and ending 0.88 or more, nothing flagged; the rows below 0.95 were read:
  §663, 673 and 677 differ in the rule's closing line (CST “… samattaṃ”, BJT “… නිට්ඨිතං”), §664 in a passage CST
  writes out and BJT gives in short (“-පෙ-”). Contents page, home page, credits page. `check_site` BAD 0; `plant_test` 11 of 11 planted errors
  caught (the footnote plant skipped: this page's Sinhala has no footnote mark, so that path is not yet exercised).
  Screenshots at 1280 and 390 px: no horizontal overflow. CST-001 logged.
- **The layout is approved** (owner, 2026-12-07: "I'm good with the layout").
- **Page 1 is finished** (2026-12-07): English title, lede (149 words) and summary (`src/bhi/vagga-1.json`); the
  notes band (`src/bhi/band-1.html`: four blocks, all **close**, nine quotes copied by `tools/add_sources_vin.py`
  from `tools/q/bhi1.py`, six from the Samantapāsādikā `vin02a1`, three from the text itself); four study guides, one
  per rule (`data/divisions/bhi.json`, `data/breakdowns/bhi/1/g1`–`g4.json`, `reviewed: true`); the master map and
  the map of the notes (`tools/gen_maps.py`, `tools/maps_bhi.py`; they cover the one page built). Three independent
  reviews by fresh agents (lede and band: 6 changes; guides: 9 changes; maps: 2 errors and 4 wordings changed), every
  changed or flagged point read by the lead (`AUTOPILOT_LOG.md`). CST-002, CST-003 logged (misprints in the commentary).
- **The rest is built by the autopilot** (`AUTOPILOT.md`, `data/autopilot.json`, `AUTOPILOT_LOG.md`; branch
  `autopilot`, created 2026-12-07 from `main`; it never pushes to `main`, the owner merges). Two scheduled tasks run it (owner, 2026-12-07: "do auto
  pilot the rest of the build"): “Vinaya Piṭaka: autopilot” (hourly at :41) and “… (second, :11)”, sharing one lock.
- **Bhikkhunīvibhaṅga: text setup done 2026-12-08** (autopilot): the book heading "Bhikkhunīvibhaṅgo" confirmed in
  `vin02m1` (seven kaṇḍas, §656–1242). The readers now take all 15 pages: a vagga page (`plan` ('title', 4, j): from
  the vagga's title to the next, its kaṇḍa as `group`, shown in the eyebrow; the vagga's closing line "Lasuṇavaggo
  paṭhamo." in the closing block, page 12 with the kaṇḍa's recitation formula and closing lines); the Nissaggiya's
  "1. Pattavaggo", a subhead before the first rule's, kept as the unit's `over` (a second `h4.sih` above the rule's);
  the Sekhiyakaṇḍa (page 14: two units, §1240 and §1241, the vagga titles "1. Parimaṇḍalavaggo" and "7. Pādukavaggo"
  their headings; they are not rule headings, and the computed lede says "headings of CST’s", never "rules"); the
  Adhikaraṇasamathā (page 15: one unit, no heading; its closing block opens with the recitation formula "Uddiṭṭhā
  kho, ayyāyo, …", since no rule's closing line stands there, and holds the book's own summary and closing lines).
  CST's markup at §691 breaks one bold passage into three runs with the space inside a run: one space of the text
  (`cst_vin._text`). Buddha Jayanthi: vaggas are headings of level 2 (`bjt_plan` (4, j)); each vagga ends with its
  closing line and a summary verse ("තස්සුද්දානං"), which CST does not have (shown in the closing block as given); pages
  14 and 15 have no rule heading in Buddha Jayanthi (the closing entries are cut from the end: `bjt_vin.page`, `bare`).
  **Its rule headings are one to one with CST's on every page** (10, 12, 10 × 7, 13, 11, 2), so every rule is anchored.
  The whole book's Sinhala has no footnote (the files' `sinh` footnote lists are empty; the 254 footnotes are the
  Pāli's), so `plant_test`'s footnote plant cannot be exercised in this book. `check_site` (`cst_chapter`: a vagga
  page cut at the vagga titles in cstall and in the XML; `bjt_expected`: level-2 headings). `vin_text.comm_part`
  reads every page's commentary: vagga pages cut at the commentary's own vagga names (it spells "Gabbhinivaggo",
  "Kumāribhūtavaggo"); labels such as '883-6', and one heading over several rules ("1-2-3. …", "7-8-9. …"); the
  kaṇḍa's opening verses 'intro' where they stand after the first rule's heading; **the commentary has no part on the
  Sekhiyas and the Adhikaraṇasamathā**: six verse lines after the Pāṭidesanīya say they are explained as in the
  Mahāvibhaṅga (the 'intro' of pages 14 and 15). New: `tools/align_view.py` (both Pāli texts of the flagged rows, for
  reading), `plant_test.py --pages=bhi:4,…`, `BOOKS['bhi']['guides_in_progress']` (until every page has its guides).
  A trial build of all 15 pages (not committed) gave `check_site` BAD 0, 50 of 50 planted errors caught on pages 3,
  4, 12, 14 and 15, no horizontal overflow at 1280 and 390 px; page 1's data and page unchanged. Words of Pāli per
  page and the aligner's flags are in `AUTOPILOT_LOG.md` (2026-12-08): on pages 2–12 the first paragraph of nearly
  every rule after a page's first is flagged at its opening only, because Buddha Jayanthi opens with
  "සාවත්ථිනිදානං –" where CST writes the frame out; 12 other rows are flagged. All are to be read in the text runs.
- **Bhikkhunīvibhaṅga: text, pages 2–7 done 2026-12-08** (autopilot): the Saṅghādisesa- and Nissaggiyakaṇḍa and the
  Pācittiya's first four vaggas (§678–976), every flagged row read in both Pāli texts (`tools/tr_spec.py`). The first
  row of 52 rules is flagged at its opening only (Buddha Jayanthi's "සාවත්ථිනිදානං –" for CST's written-out frame:
  `tr_spec.SN`). §701–702 (page 2) and §952–953 (page 7) one row each (`bjt_join`, notes: a Buddha Jayanthi entry
  runs across CST's paragraph break). **`bjt_split`** (new, `align_vin.page_align`): a one-line rule that Buddha
  Jayanthi gives as a centred entry is left by the aligner in the row before it (centred entries are not measured);
  read, it gets its own row (page 4 §802–803, §806–807). `check_site` BAD 0 (12 pages), `plant_test` 44 of 44 on
  pages 2, 3, 4, 7; no overflow at 1280 and 390 px. No new source errors. Next: the text of pages 8–13.
- **Bhikkhunīvibhaṅga: text, pages 8–13 done 2026-12-08** (autopilot): the Pācittiya's last five vaggas and the
  Pāṭidesanīyakaṇḍa (§977–1239), every paragraph a row of its own, every flagged row read (`tools/tr_spec.py`): 44
  rule openings (`SN`); §1040 (page 9): CST's three sentences on perception are only in Buddha Jayanthi's footnote, as
  of the Burmese edition (a note under the row); §1090, 1177, 1197, 1211, 1213, 1237 the same text. Buddha Jayanthi's
  id "4. 9. 8-10." (one id over three rules) is now read as an id (`bjt_vin.ID`, `check_site.ID`). `check_site` BAD 0
  (18 pages), `plant_test` 44 of 44 on pages 8, 9, 12, 13; no overflow at 1280 and 390 px. TLK-001–003 logged (all in
  Buddha Jayanthi's Pāli, which the pages do not show). Next: the text of pages 14–15.
- **Bhikkhunīvibhaṅga: text done 2026-12-08** (autopilot): pages 14–15, the Sekhiyakaṇḍa (§1240–1241, two rows) and
  the Adhikaraṇasamathā (§1242, one row, with the book's closing lines), so all 15 pages are built. Nothing flagged;
  both read whole in both Pāli texts all the same (a comment in `tools/tr_spec.py`). `check_site` BAD 0 (20 pages),
  `plant_test` 17 of 17 on pages 14, 15; no overflow at 1280 and 390 px. No new source errors. Next: the hand-written
  parts, pages 2–7.
- **Bhikkhunīvibhaṅga: hand-written parts, pages 2–7 done 2026-12-08** (autopilot): titles, ledes, summaries and
  bands (`src/bhi/`, quotes `tools/q/bhi2.py` … `bhi7.py`, 55 quotes; four blocks a page, all **close**), drafted by
  four agents and reviewed by three fresh ones (41 changes; the lead 4 more). Vagga pages are titled “The Chapter on
  Garlic (Lasuṇavagga)” …; a vagga page's own text is cited “Bhikkhunīvibhaṅga, Lasuṇavagga §795”
  (`add_sources_vin.py`). CST-004–016 logged (misprints in `vin02m1`). `gen_maps.py bhi` stops since page 2 was built
  (`maps_bhi.WHO` is page 1's): the maps stay page 1's until the book's maps run. Next: pages 8–13.
- **Bhikkhunīvibhaṅga: hand-written parts, pages 8–13 done 2026-12-08** (autopilot): titles, ledes, summaries and
  bands (quotes `tools/q/bhi8.py` … `bhi13.py`, 59 quotes, 123 in all; four blocks a page, all **close**, page 13
  two, one a **reading**), drafted by three agents and reviewed by three fresh ones (13 changes; the lead 6 more).
  Page 12 is titled by CST's own heading, “The Chapter on Sunshade and Sandals (Chattupāhanavagga)”; its band quotes
  page 4's §793 (`BHI4_793_BHI12`) for the kaṇḍa's count of 166. The commentary's “khuddaka” (its name for the
  Pācittiyas) is “the minor rules (khuddaka)” in the bands: `check_site` refuses the capitalised word. CST-017–019
  logged.
- **Bhikkhunīvibhaṅga: hand-written parts done 2026-12-08** (autopilot): pages 14–15 (“The Chapter on the Sekhiyas
  (Sekhiyakaṇḍa)”, “The Seven Adhikaraṇasamathas (Adhikaraṇasamathā)”; quotes `tools/q/bhi14.py`, `bhi15.py`, 13
  quotes, 136 in all; four and two blocks, all **close**; drafted by the lead, reviewed by a fresh agent, 6 changes),
  so all 15 pages have their title, lede, summary and band. The Bhikkhunīvibhaṅgavaṇṇanā has no part on these two
  pages, so their bands quote the comment its verses point to, the Bhikkhuvibhaṅgavaṇṇanā's Sekhiyakaṇḍa and
  Sattādhikaraṇasamathā in `vin02a1`: `vin_text.comm_part` gives it as the labels `mintro`, `m576` … `m653`, `mend`
  (page 14) and `m655` (page 15), **under the bhikkhus' paragraph numbers**, cited “Samantapāsādikā,
  Bhikkhuvibhaṅgavaṇṇanā, Sekhiyakaṇḍa, Parimaṇḍalavaggavaṇṇanā §576”; the notes say whose rule the comment is on.
  A second or third quote from one paragraph of a page is keyed `BHI14_1240b_BHI14`. Next: the guides.
- **Bhikkhunīvibhaṅga: guides, pages 2–3 done 2026-12-08** (autopilot): `data/divisions/bhi.json` drawn for pages
  2–14 (one part per CST rule heading; page 14 one per numbered paragraph; page 15 one guide `g`; no rule above 816
  words, none divided further; 125 guides in the book). 22 guides (page 2's ten saṅghādisesas, page 3's twelve
  nissaggiya pācittiyas), drafted by four agents and reviewed by four fresh ones (about 85 changes, all narrowings;
  the lead three part names and three harmonised wordings). In the guides the forfeiture formula keeps “ayye”,
  upaneti is “puts to use”, āpadāsu “in emergencies (āpadāsu)”, and a saṅghādisesa after admonition falls “at the
  end of the announcement (kammavācāpariyosāne)”. A `pali` value cannot end on a word fused with “ti/nti”
  (“pācittiya’’nti”): rule quotations stop at the verb. Next: pages 4–6.
- **Bhikkhunīvibhaṅga: guides, pages 4–6 done 2026-12-08** (autopilot): 30 guides, one per rule (the Lasuṇa-,
  Andhakāra- and Naggavagga, §793–931; 56 of the book's 125), drafted by four agents and reviewed by four fresh ones
  (about 60 changes, all narrowings). Three part names changed where the rule's own words differ: page 4 g2 “… in
  the sambādha” (§800 defines it as both armpits and the muttakaraṇa), g8 “over a wall (kuṭṭa) or an enclosing wall
  (pākāra)”, page 5 g7 “Sitting or lying on bedding spread …” (the pācittiya falls on sitting or lying down, §866).
  In the guides a sentence without a subject stays so (“Ordered once, even much is thrown: a pācittiya”, §826, 830),
  and an occasion opens “The Blessed One is staying at Sāvatthī, in the Jeta Grove.” (the story itself is not
  placed there). CST-020–024 logged (misprints in `vin02m1`). Next: pages 7–9.
- **Bhikkhunīvibhaṅga: guides, pages 7–9 done 2026-12-08** (autopilot): 30 guides, one per rule (the Tuvaṭṭa-,
  Cittāgāra- and Ārāmavagga, §932–1066; 86 of the book's 125), drafted by four agents and reviewed by four fresh ones
  (about 50 changes, all narrowings or harmonisations). One part name changed: page 8 g8 “… without handing over the
  dwelling” (the rule has only āvasathaṃ). In the guides “Dhuttā dūsenti” is “Rogues molest” (no object, as the
  Pāli), paṭṭā is “able (paṭṭā)”, atthapurekkhārāya “who puts the meaning (attha) first”, a masculine “ayyā” is
  “the ayyas” with the Pāli beside it (§1054), and §952 follows CST's printed text. Drafting agents must use a
  private scratch directory (two collided in the shared one; no file was lost). CST-025–027 logged. Next: pages 10–11.
- **Bhikkhunīvibhaṅga: guides, pages 10–11 done 2026-12-08** (autopilot): 23 guides, one per rule (the Gabbhinī-
  and Kumāribhūtavagga, §1067–1177; 109 of the book's 125), drafted by four agents (parallel rules to one agent
  each, private scratch directories) and reviewed by four fresh ones (about 70 changes, all narrowings or
  alignments); the lead applied one wording to the sentences the rules share, following page 2 g2: “she looks for a
  gaṇa, or a woman teacher (ācarinī), or a bowl, or a robe, or settles a boundary (sīmā)”, “At the ñatti”, “the
  preceptress (upajjhāyā)”, “valid act (dhammakamme)”, “should give upasampadā (upasampādeyya)”, “of fully twelve
  years”, “the laying down of the responsibility (dhura)”. Three part names changed to the rules' own words (page
  10 g9; page 11 g8, g9). One `readings` entry (10 g9, “vuṭṭhāpitaṃ pavattiniṃ”). No new source errors;
  `cst.json` holds eight misprints twice (listed in the log), to be merged before reporting. Next: pages 12–15.
- **Bhikkhunīvibhaṅga: guides done 2026-12-08** (autopilot): pages 12–15, 16 guides (the Chattupāhanavagga's
  eleven, one per CST heading; the Pāṭidesanīya's two; the Sekhiya's two, one per numbered paragraph, titled by CST's
  vagga headings; the Adhikaraṇasamathā's one, `g`, titled by the page's CST heading), drafted by three agents and
  reviewed by four fresh ones (about 47 changes, all narrowings or alignments); **125 guides in all**,
  `guides_in_progress` removed. Two part names changed to the rules' own words (page 12 g7, g8: “Having rubbing or
  massaging done by …”; the causatives name no object). In the guides assatiyā is “through not remembering
  (assatiyā)”; the edition's own abridgement of a rule in round brackets without sigla (§1211, §1236) is “in short”;
  a guide makes no remark on the wording or grammar of the Pāli; page 15's guide only names the seven. No new source
  errors. Next: the maps.
- **Bhikkhunīvibhaṅga: finished 2026-12-08** (autopilot): the maps. Master map for all 15 pages
  (`tools/maps_bhi.py`, rewritten: the pages; the seven recitation formulas' numbers beside the rule headings set
  out, each found again in the book's closing summary; the 125 units one by one with the offence classes assigned in
  the words “āpatti …ssa” and the names in the occasion; seven names searched by stem, every form asserted
  (`NAMES`, `FORMS`; a hit says only that the name stands in the occasion: §656, §793, §1158 are said in the note);
  where the occasions are set; the seven rules handed down more than once; the parts of a unit; every stated count
  in `EXPECT`). **The mind map is ported** (`gen_maps.mind`, `tools/assets/mindmap_base.html`): a branch per page, a
  leaf per guide named by its CST heading without the number; no cross-links in this book (the headings are
  ordinals), their controls hidden; it is written only when every page has its guides; `mind-map.html` is in
  `gen_maps.MAPS` and the book's `maps`. `tools/mx_fullscreen.py` is copied but unused. Independent review: no
  number wrong, nine wordings narrowed. `check_site` BAD 0 (21 pages), `plant_test` 22 of 22. Next: the
  Pācittiyapāḷi's bhikkhus' part (`pct`), text setup.
- **Pācittiyapāḷi, the bhikkhus' part (`pct`): text setup done 2026-12-08** (autopilot): the book heading
  "Pācittiyapāḷi" confirmed in `vin02m1` (four chapters, §1–655; Buddha Jayanthi's own heading "භික්ඛුවිභඞ්ගො",
  level 4, `bjt_start` (4, 0)). **12 pages**: the Pācittiya's nine vaggas (`plan` ('title', 1, j); 8,719, 3,518,
  4,211, 4,505, 3,816, 3,113, 3,946, 3,226, 3,675 words of Pāli; **page 1 counts as two in the text runs**), the
  Pāṭidesanīyakaṇḍa (2,007; its four rules are titles in CST), the Sekhiyakaṇḍa (4,808; 79 numbered paragraphs
  under seven vagga titles, which are the units' headings; a rule has only its closing line) and the
  Adhikaraṇasamathā (23). New in the readers: a vagga page may end with CST's "Tassuddānaṃ –" and summary verse
  (`cst_vin`); the Namo line before the next book's heading is left out; a bold run holding only a space (§420) is
  a space. Buddha Jayanthi: vagga headings without numbers, taken by place (vaggas 3 and 9 named otherwise than
  CST's: the titles are CST's); the kaṇḍa's opening line "ඉමෙ ඛො පනායස්මන්තො …" stands before the first heading
  and opens the first row's Sinhala pane (`bjt_vin.OPENING`, `align_vin.prose_align`); **in the Sekhiya the
  headings of level 1 stand after each rule and are its closing line**, shown centred, and the vagga headings
  (level 2) are the units' headings (`bjt_plan`'s third member `{'inner': True}`); **the Adhikaraṇasamathā has no
  heading** and follows the centred "සෙඛියා." (`{'upto': …}` / `{'after': …}`, `bjt_vin.cut`,
  `check_site.bjt_expected`). Rule headings one to one with CST's on every page; no footnote in the book's Sinhala.
  `check_site.cst_chapter` ends a book's last chapter before the next book's heading in the file.
  `vin_text.comm_head`/`comm_part` read all 12 pages' commentary (the Sekhiya and Adhikaraṇasamathā through
  `maha_part`, plain labels; page 3's first label "141-144"; the commentary calls vaggas 2, 3 and 9 Senāsana-,
  Bhikkhuni- and Rājavagga); `add_sources_vin.COMM_BOOK['pct']` "Bhikkhuvibhaṅgavaṇṇanā". A trial build of all 12
  pages (not committed) gave `check_site` BAD 0, 62 of 62 planted errors caught on pages 1, 8, 9, 10, 11, 12, no
  overflow at 1280 and 390 px; the Bhikkhunīvibhaṅga's data and pages unchanged. The aligner's flags and its nine
  rows of two CST paragraphs are listed in `AUTOPILOT_LOG.md` (2026-12-08), to be read in the text runs.
  CST-028–031 logged. Next: the text of pages 1–5.
- **Pācittiyapāḷi (`pct`): text, pages 1–5 done 2026-12-08** (autopilot): the Musāvāda-, Bhūtagāma-, Ovāda-,
  Bhojana- and Acelakavagga (§1–325), every flagged row and every row of two CST paragraphs read in both Pāli texts
  (`tools/tr_spec.py`). A one-line rule that Buddha Jayanthi gives as a centred entry gets its own row (`bjt_split`:
  page 1 §2–3, §36–37; page 2 §98–99, §104–105); page 1 §8 takes the entry the aligner had left in §7's row
  (`bjt_shift`); **four rows hold two CST paragraphs**, a Buddha Jayanthi entry running across CST's paragraph break
  (`bjt_join`, a note on each: page 1 §67–68, page 3 §189–190, page 4 §218–219, page 5 §319–320). `check_site` BAD 0
  (27 pages), `plant_test` 33 of 33 on pages 1, 3, 5; no overflow at 1280 and 390 px. CST-032, CST-033, TLK-004
  logged. Next: the text of pages 6–11.
- **Pācittiyapāḷi (`pct`): text, pages 6–11 done 2026-12-08** (autopilot): the Surāpāna-, Sappāṇaka-, Sahadhammika-
  and Ratanavagga, the Pāṭidesanīya- and Sekhiyakaṇḍa (§326–654), every flagged row and every row of two CST
  paragraphs read (`tools/tr_spec.py`): `bjt_split` page 6 §331, 335, 340, 345; **three rows of two CST paragraphs**
  (`bjt_join`, notes: page 6 §374–375, page 8 §491–492, page 9 §495–496); a `cst` note where CST's sentences stand only
  in Buddha Jayanthi's footnote (page 6 §333, page 7 §391); page 11's 56 Sekhiya rows flagged at the frame and the
  closing line, checked by script and word by word (`tr_spec.SK`). `check_site` BAD 0 (33 pages), `plant_test` 33 of
  33 on pages 6, 10, 11; no overflow. CST-034, CST-035, TLK-005, TLK-006 logged. Next: the text of page 12.
- **Pācittiyapāḷi (`pct`): text done 2026-12-08** (autopilot): page 12, the Adhikaraṇasamathā (§655, one row; nothing
  flagged, read whole in both Pāli texts all the same, a comment in `tools/tr_spec.py`), so all 12 pages are built.
  `check_site` BAD 0 (34 pages), `plant_test` 7 of 7 on page 12; no overflow. TLK-007 logged (Buddha Jayanthi's
  Sinhala closing line “භික්ඛුවිභඞ්ය”, shown as given). Next: the hand-written parts, pages 1–6.
- **Pācittiyapāḷi (`pct`): hand-written parts, pages 1–6 done 2026-12-08** (autopilot): titles (“The Chapter on Lying
  (Musāvādavagga)” … “… on Drinking Alcohol (Surāpānavagga)”, CST's vagga names), ledes, summaries and bands (`src/pct/`,
  quotes `tools/q/pct1.py` … `pct6.py`, 58 quotes; four blocks a page, all **close**), drafted by four agents and
  reviewed by four fresh ones (6 changes). **This book's keys:** the commentary `SPC<page>_<k>` (not `SP…`, which are
  the Bhikkhunīvibhaṅga's), the text `PCT<page>_<§>_PCT<page>`. CST-036–053 logged. Next: pages 7–12.
- **Pācittiyapāḷi (`pct`): hand-written parts done 2026-12-08** (autopilot): pages 7–12 (“The Chapter on Water with
  Living Beings (Sappāṇakavagga)”, “… on Being Corrected by a Rule (Sahadhammikavagga)”, “… on Treasure (Ratanavagga)”,
  “The Chapter on the Pāṭidesanīyas (Pāṭidesanīyakaṇḍa)”, “The Chapter on the Sekhiyas (Sekhiyakaṇḍa)”, “The Seven
  Adhikaraṇasamathas (Adhikaraṇasamathā)”; quotes `tools/q/pct7.py` … `pct12.py`, 59 quotes, 117 in the book), so all
  12 pages have their title, lede, summary and band; drafted by four agents, reviewed by four fresh ones (20 changes).
  A quote from another Vinaya book carries its own citation (`PRJ_658_PCT8`: `vin01m` §658, “Pārājikapāḷi,
  Nissaggiyakaṇḍa, Pattavagga §658”). Page 12's second block is a **reading** (the sekhiyas the closing summary leaves
  unnumbered: 75 by the commentary's sorting and by the rules' closing ordinals). CST-054 logged. Next: the guides.
- **Pācittiyapāḷi (`pct`): guides, pages 1–2 done 2026-12-08** (autopilot): `data/divisions/pct.json` drawn for all
  12 pages (one part per CST rule heading on pages 1–10; the Omasavāda and Bhūtārocana, above 2,000 words each, in
  three parts at their own turns; page 11 one part per CST vagga heading, the Pādukavagga in two at §646; page 12 one
  guide `g`; 107 guides in the book), `BOOKS['pct']['guides_in_progress']` until all are done. 24 guides (the
  Musāvāda- and Bhūtagāmavagga), drafted by four agents, reviewed by four fresh ones (about 38 changes). `bd_vin`
  gives a later part of a divided rule the rule's own CST heading. CST-055–058 logged. Next: pages 3–5.
- **Pācittiyapāḷi (`pct`): guides, pages 3–5 done 2026-12-08** (autopilot): 30 guides, one per rule (the Ovāda-,
  Bhojana- and Acelakavagga, §144–325; 54 of the book's 107), drafted by five agents and reviewed by five fresh ones
  (about 40 changes; the lead undid two and made two). Two part names changed to the rules' own words (page 5 g3 “… in
  a family with a couple present (sabhojana)”, §281; g10 “Going to a battlefield (uyyodhika) …”, §324). In the guides
  pāṭipadika is “the first day of the fortnight”, paṭikkamana “dining hall”, divā “by day”; nothing is brought in from
  another rule (a drafted reading naming the mahāvikatas was removed). CST-059–062 logged. Next: pages 6–7.
- **Pācittiyapāḷi (`pct`): guides, pages 6–7 done 2026-12-08** (autopilot): 20 guides, one per rule (the Surāpāna- and
  Sappāṇakavagga, §326–432; 74 of the book's 107), drafted by five agents and reviewed by five fresh ones (about 45
  changes). Page 7 g10's part name now “Knowingly winning over, …” (upalāpeti, DPD “wins over”); the formula's vaggena
  is “by an incomplete group” in every guide (page 2 g2 changed to match). Gradings that differ from the usual pattern
  (§410, §426, §431: in doubt a dukkaṭa) are given as printed. CST-063, CST-064 logged. Next: pages 8–9.
- **Pācittiyapāḷi (`pct`): guides, pages 8–9 done 2026-12-08** (autopilot): 22 guides, one per rule (the Sahadhammika-
  and Ratanavagga, §433–551; 96 of the book's 107), drafted by five agents and reviewed by five fresh ones (about 36
  changes). In the guides dhammakamme is “valid act” throughout, antevāsī (§504) “assistant”, paṭikkamana “dining
  hall”; §472 and §487 (a pācittiya for all three perceptions) are given as printed. Page 9's measure rules keep each
  rule's own penalty (bhedanaka, uddālanaka, chedanaka). No new source errors. Next: pages 10–12.
- **Pācittiyapāḷi (`pct`): guides done 2026-12-08** (autopilot): pages 10–12, 13 guides (the Pāṭidesanīya's four; the
  Sekhiya's eight, one per CST vagga, the Pādukavagga in two at §646; the Adhikaraṇasamathā's one, `g`), drafted by four
  agents (page 12 by the lead from the Bhikkhunīvibhaṅga's parallel) and reviewed by four fresh ones (about 27
  changes); **107 guides in all**, `guides_in_progress` removed. Two part names changed to the rules' own words (page
  11 g1 “… not lifted up (ukkhittakāya)”, the text names no robe; g3 “clasping the knees”, §601's own analysis). In
  the guides paṭibhāseyya with the dative is “should occur to”, “kimaṅga pana … na … bhavissati” “how much more”.
  CST-065 logged. Next: the maps.
- **Pācittiyapāḷi (`pct`): finished 2026-12-08** (autopilot): the maps. Master map (`tools/maps_pct.py`, on
  `maps_bhi.py`'s pattern: the 12 pages; the four recitation formulas (92, 4, none, 7) beside the headings set out, and
  page 12's closing summary of the whole Mahāvibhaṅga; the nine vaggas' summary verses; the Sekhiya's 75 rules counted
  by their closing lines and by their opening sentences, vagga by vagga (10 × 6, 15); the 104 units one by one (96
  rules, 7 Sekhiya vaggas, page 12), with their guides, the offence classes assigned in “āpatti …ssa” (on page 1 §12–43
  also “āpatti vācāya, vācāya …ssa”) and seven names (`NAMES`, `FORMS`; “upanandhi” a verb, the group-of-six
  bhikkhunīs at §158, §557 kept out); the places, with the edition's two spellings each of Anāthapiṇḍika's park and
  Susumāragira; the 24 rules handed down more than once; the parts of a rule, every count in `EXPECT`). The mind map's
  check of headings on two pages is now the book's own (`maps_<book>.check_shared`; pct: four named headings over
  different rules, no lines); bhi's maps unchanged. **The book has 109 guides**, not 107 as the guides entries above
  say (counted 2026-12-08). Independent review: 10 points applied (§326 “cetiyesu” = among the Cetis; the Omasavāda
  and Pesuñña's offences “for each utterance” counted). `check_site` BAD 0 (37 pages), `plant_test` 29 of 29. Next:
  the Pārājikapāḷi (`prj`), text setup.
- **Pārājikapāḷi (`prj`): text setup, part 1 done 2026-12-08** (autopilot): the book heading "Pārājikapāḷi" confirmed
  in `vin01m` (five chapters, §1–662). **22 pages** (`books.py` `plan`): the Verañjakaṇḍa; the four pārājikas and
  thirteen saṅghādisesas **a rule a page** (`('rule', k, j)`, new: from the rule's title to the next, the kaṇḍa its
  `group`; its sections' subheads, "Sudinnabhāṇavāro" … "Vinītavatthu", the titles of their units, listed as
  "Sections on this page"); the Aniyatakaṇḍa; the Nissaggiya's three vaggas (`('title', 5, j)`, counting only vagga
  titles, `cst_vin.VAGGA_T`). 69,126 words of Pāli, none of the pages above 8,000. A section's summary verse under its
  own subhead ("Vinītavatthuuddānagāthā") is lines of the paragraph before (the subhead shown centred); CST numbers the
  recitation formulas (§233, 442, 458, 662), so they are rows. Buddha Jayanthi: rules level 2 and sections level 1 in
  the Pārājika and Saṅghādisesa (`bjt_plan` `{'rule': True}`), where its closing entries begin given by `end_from` /
  `end_after` so they are cut where CST's are; tipitaka.lk's "$$…$$" mark not shown. A trial build of all 22 pages (not
  committed) gave `check_site` BAD 0 and 52 of 52 planted errors caught on pages 1, 2, 5, 19, 22 (the footnote plant
  exercised: pages 2–4 and 6 have Sinhala footnotes); no overflow at 1280 and 390 px; bhi and pct unchanged. The
  aligner's flags are listed in `AUTOPILOT_LOG.md`, to be read in the text runs. CST-066 logged. Next: text setup part
  2, the commentary (`vin_text`).
- **Pārājikapāḷi (`prj`): text setup done 2026-12-08** (autopilot, part 2): the commentary, the
  Pārājikakaṇḍa-aṭṭhakathā (`vin01a`, one file in two parts, the second from the third pārājika), read by
  `vin_text.prj_part` for all 22 pages: its headings are not the mūla's ("Verañjakaṇḍavaṇṇanā", "1.
  Paṭhamapārājikaṃ", "8. Paṭhamaduṭṭhadosasikkhāpadavaṇṇanā" …; rules taken by number), its numbers are; labels the
  numbers (each checked within its page's range), 'intro', 'end'; page 1 also 'gantha' (Ganthārambhakathā) and
  'nidana' (Bāhiranidānakathā); every line of the file but its headings and the second part's front matter in exactly
  one page's part. Every label carries its citation (“Samantapāsādikā, Pārājikakaṇḍa-aṭṭhakathā,
  Paṭhamapārājikavaṇṇanā §24”). **This book's keys:** the commentary `SPR<page>_<k>`, the text
  `PRJ<page>_<§>_PRJ<page>`. Next: the text of pages 1–6.
- **Pārājikapāḷi (`prj`): text, pages 1–6 done 2026-12-08** (autopilot): the Verañjakaṇḍa, the four pārājikas and
  the Sukkavissaṭṭhi (§1–268), every flagged row read in both Pāli texts (`tools/tr_spec.py`). At each Vinītavatthu
  CST's paragraph before the subhead holds the bhāṇavāra's closing line and the summary verse, Buddha Jayanthi puts
  its heading “විනීතවත්ථු” on its verse: its last cases and closing line go back to CST's row (`bjt_shift` page 2
  §67, page 3 §132, page 4 §180), each edition's verse stays where it stands; page 3 §148 takes two entries from
  §147 (`bjt_shift` −2); **page 4 §162–163 one row** (`bjt_join`, a note). `check_site` BAD 0 (44 pages),
  `plant_test` 30 of 30 on pages 1, 2, 4; no overflow at 1280 and 390 px. No new source errors. Next: the text of
  pages 7–12.
- **Pārājikapāḷi (`prj`): text, pages 7–12 done 2026-12-08** (autopilot): the Kāyasaṃsagga … Vihārakāra (§269–379),
  every flagged row read in both Pāli texts (`tools/tr_spec.py`). Pages 7–10: the Vinītavatthu's edge as on page 6
  (each edition's summary verse where it puts it). **Page 10, the Sañcaritta's wheels (§305–337)**: both editions
  abridge in other places, so a row's last 40 letters (the stock "paṭiggaṇhāti … saṅghādisesassa") do not show where
  it ends; every row was read by its first and last entries against CST's marks ("Nikkhepapadāni.", "Khaṇḍacakkaṃ." …)
  and eight entries the aligner had misplaced were moved (`bjt_shift` §306, 312, 318–320, 331, 333–335). **Page 11
  §346–347 one row** (`bjt_join`, a note). `check_site` BAD 0 (50 pages), `plant_test` 29 of 29 on pages 7, 10, 11; no
  overflow at 1280 and 390 px. CST-067 logged (§306 “mātāpituraakhatañca”). Next: the text of pages 13–18.
- **Pārājikapāḷi (`prj`): text, pages 13–18 done 2026-12-08** (autopilot): the Duṭṭhadosa … Kuladūsaka (§380–442,
  with the Saṅghādisesakaṇḍa's recitation formula and closing line), every row's first and last entries read against
  CST's in both Pāli texts (all the same passage: no shift, no join) and every flagged row recorded in
  `tools/tr_spec.py` (§406, 410: CST writes out what Buddha Jayanthi gives in short; §408, 416, 430, 441: the non-offence
  clause or the closing line). `check_site` BAD 0 (56 pages), `plant_test` 28 of 28 on pages 13, 15, 18; no overflow
  at 1280 and 390 px. No new source errors. Next: the text of pages 19–22.
- **Pārājikapāḷi (`prj`): text done 2026-12-08** (autopilot, part 4): pages 19–22, the Aniyatakaṇḍa and the
  Nissaggiya's Cīvara-, Kosiya- and Pattavagga (§443–662, with the kaṇḍa's recitation formula and closing line), so all
  22 pages are built. Every row's ends and every flagged row read in both Pāli texts (`tools/tr_spec.py`): **page 21
  §585–586 one row** (`bjt_join`, a note); §555 Buddha Jayanthi's Pāli lacks CST's last sentence (its Sinhala has it);
  §662 Buddha Jayanthi adds a bracketed summary verse. `plant_test`'s rule-heading plant now plants “ග” where the
  heading already has “ක”. `check_site` BAD 0 (60 pages), `plant_test` 33 of 33 on pages 19, 21, 22; no overflow.
  TLK-008, TLK-009 logged. Next: the hand-written parts, pages 1–6.
- **Pārājikapāḷi (`prj`): hand-written parts, pages 1–6 done 2026-12-08** (autopilot): titles (“The Chapter at Verañjā
  (Verañjakaṇḍa)”, “The First Pārājika: Sexual Intercourse (Paṭhamapārājika)” … “The First Saṅghādisesa: Emission of
  Semen (Sukkavissaṭṭhisikkhāpada)”), ledes, summaries and bands (`src/prj/`, quotes `tools/q/prj1.py` … `prj6.py`, 57
  quotes; four blocks a page, all **close**), drafted by four agents and reviewed by four fresh ones (20 changes; the
  lead 2 more). CST-068–082 logged. Next: pages 7–12.
- **Pārājikapāḷi (`prj`): hand-written parts, pages 7–12 done 2026-12-08** (autopilot): titles (“The Second
  Saṅghādisesa: Bodily Contact (Kāyasaṃsaggasikkhāpada)” … “The Seventh Saṅghādisesa: Building a Dwelling
  (Vihārakārasikkhāpada)”), ledes, summaries and bands (quotes `tools/q/prj7.py` … `prj12.py`, 50 quotes, 107 in the
  book; four blocks a page, all **close**, page 12's last with one sentence said to be our reading), drafted by four
  agents and reviewed by four fresh ones (14 changes; the lead 3 more). CST-083–099 logged. Next: pages 13–18.
- **Pārājikapāḷi (`prj`): hand-written parts, pages 13–18 done 2026-12-08** (autopilot): titles (“The Eighth
  Saṅghādisesa: A Groundless Charge from Hatred (Duṭṭhadosasikkhāpada)” … “The Thirteenth Saṅghādisesa: Corrupting
  Families (Kuladūsakasikkhāpada)”), ledes, summaries and bands (quotes `tools/q/prj13.py` … `prj18.py`, 52 quotes, 159
  in the book; four blocks a page but page 17's three, all **close** but page 16's last, a **reading**), drafted by four
  agents and reviewed by four fresh ones (about 25 changes; the lead 1 more). `vin_text.prj_part` cites the commentary
  on a recitation formula (§233, §442, under “Nigamanavaṇṇanā”) by the rule before it: page 18's §442 quotes carry
  their own citations. CST-100–115 logged. Next: pages 19–22.
- **Pārājikapāḷi (`prj`): hand-written parts done 2026-12-08** (autopilot): pages 19–22 (“The Chapter on the Aniyatas
  (Aniyatakaṇḍa)”, “The Chapter on Robes (Cīvaravagga)”, “… on Silk (Kosiyavagga)”, “… on Bowls (Pattavagga)”; quotes
  `tools/q/prj19.py` … `prj22.py`, 38 quotes, 197 in the book; four blocks a page, all **close**), so all 22 pages have
  their title, lede, summary and band; drafted by four agents and reviewed by four fresh ones (16 changes; the lead 1
  more: page 22's lede keeps the word-analysis's sense of cetāpeyya, “ask for”, §613). CST-116–130 logged. Next: the
  guides.
- **Pārājikapāḷi (`prj`): guides, pages 1–3 done 2026-12-08** (autopilot): `data/divisions/prj.json` drawn for all
  22 pages (the Verañjakaṇḍa and the rule pages above about 1,200 words of Pāli divided at their own turns and at CST's
  section subheads, parts of about 250–1,050 words; pages 8, 9, 12, 14–17 one guide `g`; pages 19–22 one part per
  rule heading; **109 guides in the book**), `BOOKS['prj']['guides_in_progress']` until all are done. 26 guides (the
  Verañjakaṇḍa's five, the first pārājika's ten, the second's eleven), drafted by five agents and reviewed by five
  fresh ones (about 60 changes, all narrowings or corrections; the lead checked the flagged points in the Pāli). A
  unit's `title` is CST's section subhead where it falls under one (“Sudinnabhāṇavāro”, “Vinītavatthu”), as
  `checkfile` requires. In the guides tapassī is “an ascetic” (tapanīya states abandoned, §9), apagabbha “free of the
  womb”, §36's “ubho” “the two of them (ubho)”, §54's ravāya “as a cry”; §58's stages of consent are given as the
  text sets them out. CST-131, CST-132 logged. Next: pages 4–9.
- **Pārājikapāḷi (`prj`): guides, pages 4–9 done 2026-12-08** (autopilot): 27 guides (the third pārājika's seven
  parts, the fourth's ten, the first and second saṅghādisesa's four each, pages 8 and 9 one `g` each; 53 of the book's
  109), drafted by six agents and reviewed by six fresh ones (about 60 changes). Five part names changed to what the
  units hold (page 4 g3, page 5 g4–g5, page 7 g1, g3). In the guides vinidhāya bhāvaṃ is “concealing state”, sāratto
  (masculine) the bhikkhu's lust, an abridged run (…pe…) gives only the ruling printed after it, “in short”. Next:
  pages 10–18.
- **Pārājikapāḷi (`prj`): guides, pages 10–18 done 2026-12-08** (autopilot): 24 guides (the fifth to thirteenth
  saṅghādisesas; 77 of the book's 109), drafted by four agents and reviewed by four fresh ones (about 48 changes, all
  narrowings or corrections). Four part names changed to what the units hold (page 10 g2–g3, page 11 g4–g5). The four
  admonition rules (pages 15–18) share the Bhikkhunīvibhaṅga's wording without yāvatatiyaka/nissāraṇīya; abridged
  message runs (§359, 360, 375) only as printed. CST-133–140 logged. Next: pages 19–21, then 22.
- **Pārājikapāḷi (`prj`): guides, pages 19–21 done 2026-12-08** (autopilot): 22 guides, one per rule (the two
  Aniyatas, the Cīvara- and Kosiyavagga; 99 of the book's 109), drafted by five agents and reviewed by five fresh ones
  (about 50 changes, all narrowings or corrections). The Aniyata cases say only whether he is dealt with “for the
  offence”, “for the sitting” or “for the lying down”: the guides name no offence on a case. In the guides a bare
  “jānāhi, āvuso” is “Know, āvuso”, gerundives are rules (“is to stand”), not permissions. CST-141, CST-142 logged.
  Next: page 22, then the maps.
- **Pārājikapāḷi (`prj`): guides done 2026-12-08** (autopilot): page 22, the Pattavagga's ten guides, one per rule
  (§598–662), drafted by five agents and reviewed by five fresh ones (about 20 changes; the lead 4 more); **109 guides
  in the book**, `guides_in_progress` removed. In the guides vikappa (§641–644) is “an improvement (vikappa)” sought in
  the cloth, dhārayitvā “having brought”, and a no-offence list after “antosamaye” is given flat, as the Pāli runs.
  CST-143–145 logged. Next: the maps.
- **Pārājikapāḷi (`prj`): finished 2026-12-09** (autopilot): the maps. Master map (`tools/maps_prj.py`, on
  `maps_pct.py`'s pattern: the 22 pages with rules, section subheads, guides and words; the four recitation formulas
  (cattāro 4, terasa 13, dve 2, tiṃsa 30) beside the rule headings set out, the chapters' opening lines (none in the
  Pārājika, whose setting closes the Verañjakaṇḍa, §23), the saṅghādisesas' “nava paṭhamāpattikā, cattāro
  yāvatatiyakā” beside the four rules with “yāvatatiyaṃ samanubhāsitabbo/-bā” (pages 15–18); the summary verses of the
  chapters and the Nissaggiya's vaggas (the first headed “Cīvaravaggo”, closing “Kathinavaggo paṭhamo.”); the decided
  cases (Vinītavatthu) of pages 2–10 with their summary verses' stanzas; the 49 rules and page 1 one by one, with their
  guides, offence classes (“āpatti …ssa”, “nissaggiyaṃ pācittiyaṃ”), own closing lines and fourteen names (`NAMES`,
  `FORMS`; “channaṃ upagaccheyya” §409 and “dabbā” §384, §391 kept out); the places; 12 rules given more than once; the
  parts of a rule; every count in `EXPECT`). Mind map: 22 branches, 109 leaves; `gen_maps.mind` names a leaf of a rule
  page's parts before its first section subhead by the page's rule heading (bhi and pct maps unchanged); only
  “Vinītavatthu” names leaves on more than one page (2–6), no lines. Independent review: 12 points applied (among
  them “the first nine rules” have decided cases, “vācāya, vācāya saṅghādisesassa” on pages 13 and 14, the words
  counted in the rows); the guides' “Mettiya-Bhummajaka” is now “Mettiya-Bhūmajaka”, as CST spells it.
  `check_site` BAD 0 (63 pages), `plant_test` 20 of 20. Next: the Cūḷavagga (`cv`), text setup.
- **Cūḷavagga (`cv`): text setup, part 1 done 2026-12-09** (autopilot): the book heading "Cūḷavaggapāḷi" confirmed in
  `vin02m3` (twelve khandhakas, §1–458; **no bold in this file**). **14 pages** (`books.py` `plan`, `khandhaka=True`): a
  khandhaka a page, the Samuccayakkhandhaka in three at CST's numbered headings 1, 2, 3–11 (`('heads', 3, a, b)`, data
  `part`/`heads`, titled "සමුච්චයක්ඛන්ධකං (1)" …); pages 1, 6 and 7 above 8,000 words. `cst_vin._kh_units`: every
  heading is a subhead straight before a numbered paragraph, its unit's `title` (two in a row: the first `over`); the
  closing lines from the khandhaka's own closing line (the first centred line or trailer with "kkhandhak"). Buddha
  Jayanthi (`bjt_start` (5, 0)): `bjt_vin.kh_page` (`bjt_plan` `{'kh': True}`, `'heads'`): headings of level 1 and 2 are
  titles (two in a row: `si_over`), ids, the Namo line and the second volume's title page between khandhakas 4 and 5
  not shown, the closing entries from the first centred entry with "ක්ඛන්ධක". **The headings of the two editions are
  not one to one** (most of CST's are centred entries in Buddha Jayanthi): `align_vin.match_heads` anchors a page only at
  headings matched in order by likeness (0.7 or more). `check_site`: `cst_chapter` for 'heads' pages,
  `bjt_expected_kh`; "Khuddakavatth…" is the text's own name. A khandhaka page lists all its headings as "Sections",
  without their variant notes. A trial build of all 14 pages (not committed) gave `check_site` BAD 0, `plant_test` 51 of 51 on pages 1, 3, 5, 6, 14, no
  overflow at 1280 and 390 px; bhi, pct and prj unchanged. The aligner's flags (one row of thirteen CST paragraphs on
  page 6, §215–227) are listed in `AUTOPILOT_LOG.md`, to be read in the text runs. Next: text setup part 2, the
  commentary (`vin_text` for `vin02a3`).
- **Cūḷavagga (`cv`): text setup done 2026-12-09** (autopilot, part 2): the commentary, the Cūḷavagga-aṭṭhakathā
  (`vin02a3`), read by `vin_text.cv_part` for all 14 pages: chapter headings the mūla's; its own section headings
  ("Tajjanīyakammakathā" …, each closed "… niṭṭhitā.") kept in the text, a label's `rule` the section open at its
  number; the Samuccayakkhandhaka's pages cut at the first number of each page's range; **102 stands twice** (the
  second is the label '102#2'); every label carries its citation (“Samantapāsādikā, Cūḷavagga-aṭṭhakathā,
  Kammakkhandhakavaṇṇanā, Tajjanīyakammakathā §1”); every line of the file but its front matter and chapter headings in
  exactly one page's part. CST-146 logged. Next: the text of pages 1–5.
- **Cūḷavagga (`cv`): text, pages 1–5 done 2026-12-09** (autopilot): the Kamma- and Pārivāsikakkhandhaka and the
  Samuccayakkhandhaka's three parts (§1–184), every flagged row read in both Pāli texts (`tools/tr_spec.py`). On a
  khandhaka page (`align_vin.prose_align`, `unequal`) Buddha Jayanthi's centred headings that end a row go to the next
  row, which they open, and a centred closing line ("… නිට්ඨිතං") that opens a row goes back to the row before;
  `gen_text.edges` leaves leading headings out of the opening's comparison. **Five rows of two CST paragraphs**
  (`bjt_join`, notes: page 1 §1–2, page 2 §75–76, 81–82, 86–87, 88–89); `bjt_shift` on pages 1, 2, 5; a `cst` note on
  page 5 §183 (CST's "avisuddho" against the Sinhalese books' "visuddho", which Buddha Jayanthi prints). The computed
  lede names CST's bold only on a page that has some. `check_site` BAD 0 (69 pages), `plant_test` 31 of 31 on pages
  1, 2, 5; no overflow. No new source errors. Next: the text of pages 6–9.
- **Cūḷavagga (`cv`): text, pages 6–9 done 2026-12-09** (autopilot): the Samatha-, Khuddakavatthu-, Senāsana- and
  Saṅghabhedakakkhandhaka (§185–355), every flagged row read in both Pāli texts (`tools/tr_spec.py`). Page 6's
  analysis of the four adhikaraṇas (§213–228) placed unit by unit (`bjt_shift`, `bjt_split`; `align_vin` now applies
  the shifts before the splits, every earlier page's data unchanged); **two joined rows** (`bjt_join`, notes: page 6
  §240–241, page 8 §304–306); notes where Buddha Jayanthi closes a bhāṇavāra elsewhere (page 7 §268) or gives two
  rulings in the other order (page 7 §280). `check_site` BAD 0 (73 pages), `plant_test` 32 of 32 on pages 6, 7, 8;
  no overflow. No new source errors. Next: the text of pages 10–14.
- **Cūḷavagga (`cv`): text done 2026-12-09** (autopilot, part 3): pages 10–14, the Vatta-, Pātimokkhaṭṭhapana-,
  Bhikkhuni-, Pañcasatika- and Sattasatikakkhandhaka (§356–458, with the book's closing lines), so all 14 pages are
  built; every CST paragraph a row of its own. Every flagged row read in both Pāli texts (`tools/tr_spec.py`):
  `bjt_shift` page 10 §365 and page 11 §398 (Buddha Jayanthi's bhāṇavāra lines back to the row they close), page 12
  §425 (the motion for upasampadā), page 13 §439 (Ānanda's arahantship, CST's §438), page 14 §450, §457, §458 (the
  committee and the ten points, which the aligner had put a row late). `check_site` BAD 0 (78 pages), `plant_test` 31
  of 31 on pages 10, 12, 14; no overflow. No new source errors. Next: the hand-written parts, pages 1–6.
- **Cūḷavagga (`cv`): hand-written parts, pages 1–6 done 2026-12-09** (autopilot): titles (“The Chapter on Acts
  (Kammakkhandhaka)”, “… on Those on Probation (Pārivāsikakkhandhaka)”, “The Chapter on the Collection
  (Samuccayakkhandhaka) (1): Emission of Semen (Sukkavissaṭṭhi)” … “(3)”, “The Chapter on Settling (Samathakkhandhaka)”),
  ledes, summaries and bands (`src/cv/`, quotes `tools/q/cv1.py` … `cv6.py`, 65 quotes; all **close**), drafted by four
  agents and reviewed by four fresh ones (about 25 changes). **This book's keys:** the commentary `SCV<page>_<k>`, the
  text `CV<page>_<§>_CV<page>`; a text quote from a part page cites the khandhaka without “(k)”. The commentary's labels
  on pages 3–4 run ahead of what they speak of (108 = §108–124, 134 = §134–146): notes give the text's §. Page 4 quotes
  page 3's label '102' (the Parivāsakathā). `check_site` refuses “නිකාය” only as a word of its own. CST-147–153 logged.
  Next: pages 7–12.
- **Cūḷavagga (`cv`): hand-written parts, pages 7–12 done 2026-12-09** (autopilot): titles (“The Chapter on Minor
  Matters (Khuddakavatthukkhandhaka)”, “… on Lodgings (Senāsanakkhandhaka)”, “… on Schism in the Saṅgha
  (Saṅghabhedakakkhandhaka)”, “… on Duties (Vattakkhandhaka)”, “… on Suspending the Pātimokkha
  (Pātimokkhaṭṭhapanakkhandhaka)”, “… on Bhikkhunīs (Bhikkhunikkhandhaka)”), ledes, summaries and bands (quotes
  `tools/q/cv7.py` … `cv12.py`, 57 quotes, 122 in the book; four blocks a page, all **close**), drafted by five agents
  and reviewed by four fresh ones (about 25 changes). The commentary comments on §352 under its label 351 (page 9: the
  notes say “under its §351”). CST-154–167 logged. Next: pages 13–14.
- **Cūḷavagga (`cv`): hand-written parts done 2026-12-09** (autopilot): pages 13–14 (“The Chapter on the Five Hundred
  (Pañcasatikakkhandhaka)”, “The Chapter on the Seven Hundred (Sattasatikakkhandhaka)”; quotes `tools/q/cv13.py`,
  `cv14.py`, 20 quotes, 142 in the book; four blocks a page, all **close**), so all 14 pages have their title, lede,
  summary and band; drafted by two agents, reviewed by two fresh ones (5 changes; the lead 1 more). The commentary on
  the Pañcasatika sends the reader to its nidānavaṇṇanā: page 13 quotes the Pārājika commentary's Bāhiranidānakathā
  (`('vin01a', ('prj', 1, 'nidana'), …)`, keys `SPR1_nidana_<k>_CV13`); page 14 sets §457 beside the Pācittiyapāḷi
  §254–255 and §533–534 (keys `PCT_<§>_CV14`, own citations). No new source errors. Next: the guides.
- **Cūḷavagga (`cv`): guides, pages 1–2 done 2026-12-09** (autopilot): `data/divisions/cv.json` drawn for all 14 pages
  (150 parts of about 250–950 words at CST's section headings, and at the khandhakas' own turns where CST has few: pages
  7, 12, 14), `BOOKS['cv']['guides_in_progress']` until all are done. 28 guides (the Kammakkhandhaka's seven acts, the
  Pārivāsikakkhandhaka), drafted by five agents and reviewed by four fresh ones (about 110 changes). In the guides na
  bhikkhūhi sampayojetabbaṃ is “not to quarrel with bhikkhus”, savacanīya “a summons”, okāsa “leave”, adhammena “not
  in accordance with the Dhamma”, lomaṃ pāteti “is subdued”, and the marks of respect one list throughout. CST-168–172
  logged. Next: pages 3–5.
- **Cūḷavagga (`cv`): guides, pages 3–5 done 2026-12-09** (autopilot): 22 guides (the Samuccayakkhandhaka's three
  pages; 50 of 150), drafted by three agents and reviewed by three fresh ones; five part names fitted to what their units
  hold. chārattaṃ mānattaṃ is “six nights' mānatta”, parivasitabbā “he is to live on probation”. Next: pages 6–7.
- **Cūḷavagga (`cv`): guides, page 6 and page 7 g1–g13 done 2026-12-09** (autopilot): 30 guides (the Samathakkhandhaka's
  seventeen, the Khuddakavatthukkhandhaka's first thirteen, titled “Khuddakavatthūni”; 80 of 150), drafted by six agents
  and reviewed by five fresh ones; five part names fitted to what their units hold (page 6 g2–g4, g10; page 7 g13).
  thullavajja is “grave fault”; words whose sense is unclear (viggayha, maṇḍalika, candanikā, kavaṭa, vidha) stay in
  Pāli. CST-173–181 logged. Next: page 7 g14–g15, pages 8–9.
- **Cūḷavagga (`cv`): guides, page 7 g14–g15, page 8 and page 9 g1–g14 done 2026-12-09** (autopilot): 30 guides (the
  Khuddakavatthu's end, the Senāsanakkhandhaka's fourteen, the Saṅghabhedakakkhandhaka's first fourteen; 110 of 150),
  drafted by six agents and reviewed by five fresh ones; ten part names fitted to what their units hold. caya is
  “facing”, sammannati “honours (with requisites)”, “not to be kept back from the order of seniority”; building and
  furniture words of unclear sense stay in Pāli. CST-182–184 logged. Next: page 9 g15, pages 10–12.
- **Cūḷavagga (`cv`): guides, page 9 g15 and pages 10–12 done 2026-12-09** (autopilot): 30 guides (Upāli's last
  questions, the Vatta-, Pātimokkhaṭṭhapana- and Bhikkhunikkhandhaka; 140 of 150), drafted by seven agents and reviewed
  by five fresh ones; two part names fitted to their units (page 12 g5, g6). The formal posture ukkuṭikaṃ nisīditvā is
  “squats” (the Sekhiyas' ukkuṭikā “on tiptoe”); sammannati of an appointed person “appoints”. CST-185–192 logged.
  Next: pages 13–14.
- **Cūḷavagga (`cv`): guides done 2026-12-09** (autopilot): pages 13–14, 10 guides (the Pañcasatika- and
  Sattasatikakkhandhaka); **150 guides in the book**, `guides_in_progress` removed. Drafted by three agents, reviewed by
  two fresh ones (28 changes). Part names fitted to their units (page 13 g3; page 14 g2 “Maṇicūḷaka and the Blessed One
  on gold and silver, and the Vajjiputtakas move to suspend Yasa”, g5). The ten points are worded alike in every guide;
  “Pure adhammo dippati …” is “before what is not Dhamma shines …”. CST-193–198 logged. Next: the maps.
- **Cūḷavagga (`cv`): finished 2026-12-09** (autopilot): the maps. Master map (`tools/maps_cv.py`, new for a book of
  khandhakas: the 14 pages; how each khandhaka closes, its ordinal line, the topics it states (“Imamhi khandhake vatthū
  …”, `VATTHU`, read by hand) and its summary verse, the Kamma's seven acts and the Vatta's fourteen headings set beside
  their stated numbers; the centred closing lines and recitation sections; the 25 sentences saying where the Blessed One
  stays, nine places; “anujānāmi, bhikkhave”, “na, bhikkhave,” and the offences “āpatti dukkaṭassa/thullaccayassa”
  counted page by page; 25 names, every form asserted, non-names taken out (`NOT_NAMES`); the 150 guides one by one).
  Mind map: 14 branches, 150 leaves, no lines (only the recitation headings name leaves on two pages). Independent
  review: no count wrong, seven wordings narrowed. `check_site` BAD 0 (81 pages), `plant_test` 22 of 22. Next: the
  Mahāvagga (`mv`), text setup.
- **Mahāvagga (`mv`): text setup, part 1 done 2026-12-13** (autopilot): the book heading "Mahāvaggapāḷi" confirmed in
  `vin02m2` (ten khandhakas, §1–477; CST's numbered headings 1–280 through the book, each khandhaka's last
  "N. Tassuddānaṃ"; bold only on page 4). **12 pages** (`books.py` `plan`): the Mahākhandhaka in three at CST's headings
  1–14, 15–24, 25–67, the other khandhakas a page each; pages 1, 2, 4, 6, 8, 10, 11 above 8,000 words. `cst_vin`: a
  `hangnum` number opens its verse's unit (§39, §131); `indent` lines are text; a heading whose section has no number
  of its own is a `subhead` line of the unit before, listed among the "Sections" (`build_site.rules`; §108, 144, 257);
  the Mahākhandhaka's summary verse is the numbered unit §131, its closing lines begin after it. Buddha Jayanthi: book
  heading level 4, khandhakas level 2 (`bjt_chapter`), **no headings inside**: the Mahākhandhaka cut after / up to
  centred closing lines (`bjt_plan` `kh_after`, `kh_upto`; `end_from` for page 3's closing entries). `check_site`
  reads cstall's "131 ." as the next line's number. A trial build of all 12 pages (not committed) gave `check_site` BAD
  0, `plant_test` 43 of 43 on pages 1, 3, 4, 12, no overflow; the built books' data unchanged. The aligner's flags are
  listed in `AUTOPILOT_LOG.md`, to be read in the text runs. Next: text setup part 2, the commentary (`vin_text` for
  `vin02a2`).
- **Mahāvagga (`mv`): text setup done 2026-12-13** (autopilot, part 2): the commentary, the Mahāvagga-aṭṭhakathā
  (`vin02a2`), read for all 12 pages by `vin_text.kh_part` (the Cūḷavagga's `cv_part` made general: `KH` holds each
  book's constants; the Cūḷavagga's, Pārājikapāḷi's, Pācittiyapāḷi's and Bhikkhunīvibhaṅga's parts compared before and
  after, unchanged): chapter headings the mūla's ("1. Mahākhandhakaṃ" for "1. Mahākhandhako", `comm_head`); its 129
  section headings (the XML's subheads, "Bodhikathā" …) kept in the text, **85 of them with no closing line**, so a
  section is open until the next heading or its own closing line (`open_ok`); a label's `rule` the section open at its
  number; the Mahākhandhaka's three pages cut at the first number of each (§1, §64, §86); labels the numbers ('44-9',
  '98-9' …), each checked to be a number of its page; every line of the file but its three lines of front matter and
  ten chapter headings in exactly one page's part; every label carries its citation (“Samantapāsādikā,
  Mahāvagga-aṭṭhakathā, Mahākhandhakavaṇṇanā, Bodhikathā §1”); `add_sources_vin.COMM_BOOK['mv']`. CST-199, CST-200
  logged (two closing lines that spell their headings otherwise, `MV_SEC_SAME`). Next: the text of pages 1–3.
- **Mahāvagga (`mv`): text, pages 1–3 done 2026-12-13** (autopilot): the Mahākhandhaka's three parts (§1–131), every
  flagged row read in both Pāli texts (`tools/tr_spec.py`). **Six rows of two CST paragraphs** (`bjt_join`, notes: a
  Buddha Jayanthi entry runs across CST's paragraph break: page 1 §7–8, 12–13, 25–26, 57–58; page 3 §102–103,
  125–126); `bjt_shift` page 3 §117 (−2), §126 (−1), §127 (−1); most other flags are CST's centred section closing lines
  ("… niṭṭhitaṃ."), which Buddha Jayanthi does not have there. `check_site` BAD 0 (85 pages), `plant_test` 21 of 21 on
  pages 1 and 3; no overflow at 1280 and 390 px. CST-201 logged (“Nissapaṭippassaddhikathā”). Next: the text of pages
  4–6.
- **Mahāvagga (`mv`): text, pages 4–6 done 2026-12-13** (autopilot): the Uposatha-, Vassūpanāyika- and
  Pavāraṇākkhandhaka (§132–241), every flagged row read in both Pāli texts (`tools/tr_spec.py`): **page 5 §190–191 one
  row** (`bjt_join`, a note: Buddha Jayanthi's paragraph 37 runs across CST's break); the other flags CST's centred
  section closing lines, or one edition writing out what the other gives in short (§238). `check_site` BAD 0 (88
  pages), `plant_test` 22 of 22 on pages 4 and 5; no overflow. No new source errors. Next: the text of pages 7–10.
- **Mahāvagga (`mv`): text, pages 7–10 done 2026-12-13** (autopilot): the Camma-, Bhesajja-, Kathina- and
  Cīvarakkhandhaka (§242–379), every flagged row read in both Pāli texts (`tools/tr_spec.py`): **three rows of two CST
  paragraphs** (`bjt_join`, notes: page 8 §300–301, page 10 §373–374, §377–378); `bjt_shift` on page 9 (the Kathina's
  sets of cases, §316, 317, 319, 322, 323) and page 10 §376; the other flags CST's centred section closing lines.
  `check_site` BAD 0 (92 pages), `plant_test` 33 of 33 on pages 8–10; no overflow. CST-202, CST-203 logged. Next: the
  text of pages 11–12.
- **Mahāvagga (`mv`): text done 2026-12-13** (autopilot, part 4): pages 11–12, the Campeyya- and Kosambakakkhandhaka
  (§380–477, with the book's closing lines), so all 12 pages are built. Every flagged row read in both Pāli texts
  (`tools/tr_spec.py`): **two rows of two CST paragraphs** (`bjt_join`, notes: page 11 §382–383, §385–386, a Buddha
  Jayanthi entry opening with the rebuke that closes CST's paragraph and going on with the next paragraph's ruling);
  the other flags CST's centred section closing lines. `check_site` BAD 0 (94 pages), `plant_test` 21 of 21 on pages
  11–12; no overflow. CST-204–207 logged. Next: the hand-written parts, pages 1–6.
- **Mahāvagga (`mv`): hand-written parts, pages 1–6 done 2026-12-13** (autopilot): titles (“The Great Chapter
  (Mahākhandhaka) (1): From the Awakening to the Going Forth of Sāriputta and Moggallāna (Bodhikathā …
  Sāriputtamoggallānapabbajjākathā)”, “… (2)”, “… (3)”, “The Chapter on the Uposatha (Uposathakkhandhaka)”, “… on
  Entering the Rains (Vassūpanāyikakkhandhaka)”, “… on the Pavāraṇā (Pavāraṇākkhandhaka)”), ledes, summaries and bands
  (`src/mv/`, quotes `tools/q/mv1.py` … `mv6.py`, 63 quotes; four blocks a page, all **close**), drafted by six agents
  and reviewed by three fresh ones (18 changes). **This book's keys:** the commentary `SMV<page>_<k>`, the text
  `MV<page>_<§>_MV<page>`; a text quote cites “Mahāvagga, Mahākhandhaka §N” (`add_sources_vin`: “-khandhako” →
  “-khandhaka”). CST-208–213 logged. Next: pages 7–12.
- **Mahāvagga (`mv`): hand-written parts done 2026-12-14** (autopilot): pages 7–12 (“The Chapter on Hides
  (Cammakkhandhaka)”, “… on Medicines (Bhesajjakkhandhaka)”, “… on the Kathina (Kathinakkhandhaka)”, “… on Robes
  (Cīvarakkhandhaka)”, “… on Campā (Campeyyakkhandhaka)”, “… on the Kosambī Bhikkhus (Kosambakakkhandhaka)”; quotes
  `tools/q/mv7.py` … `mv12.py`, 51 quotes, 114 in the book; four blocks a page, all **close**), so all 12 pages have
  their title, lede, summary and band; drafted by six agents, reviewed by three fresh ones (21 changes). CST-214–221
  logged. Next: the guides.
- **Mahāvagga (`mv`): guides, pages 1–2 done 2026-12-14** (autopilot): `data/divisions/mv.json` drawn for all 12 pages
  (144 parts of about 250–1,050 words at CST's own numbered section headings, and at a story's own turns where one
  heading covers a long run; the duty lists §66, 67, 78, 79 and the sets of fifteen a part each),
  `BOOKS['mv']['guides_in_progress']` until all are done. 25 guides (the Mahākhandhaka's first two pages), drafted by
  five agents and reviewed by four fresh ones (about 60 changes); five part names fitted to their units. In the guides
  “the dust-free, stainless Dhamma-eye”, āsavas, “the great ascetic”, tevācika “by the three-word formula”; adhimatta
  pema, pasāda, hirī, gārava, bhāvanā “affection, confidence, shame, respect and esteem (bhāvanā)”; §66 uddisitabbo and
  §78 uddisāpetabbo rendered apart; “if he is ill” opens only the morning duties (§67, §79). CST-222–224 logged. Next:
  pages 3–4.
- **Mahāvagga (`mv`): guides, pages 3–4 done 2026-12-14** (autopilot): 24 guides (the Mahākhandhaka's third part and
  the Uposathakkhandhaka, the three sets of fifteen a guide each; 49 of 144), drafted by five agents and reviewed by four
  fresh ones (about 55 changes); two part names fitted to their units (page 3 g3 “… a kammārabhaṇḍu boy”, g7 “… and
  others not to be given upasampadā”). In the guides māṇavaka is “a young man”, the double negative of §155 “must not
  fail to go”, uddiṭṭhamatte “just recited” (a reading), gantabbo “one may go”. CST-225–230 logged. Next: pages 5–7.
- **Mahāvagga (`mv`): guides, pages 5–7 done 2026-12-14** (autopilot): 30 guides (the Vassūpanāyika- and
  Pavāraṇākkhandhaka, the sets of fifteen a guide each, and the Cammakkhandhaka; 79 of 144), drafted by six agents and
  reviewed by four fresh ones (about 55 changes). In the guides the four items of the teaching are named (“suffering,
  its arising, its cessation and the path”, the text does not say “truths”), purimikā “the earlier (period)”, lomaṃ
  pāteyya “be subdued”, unclear words (nibbakosa, eragū …, mahāsālā, footwear and hides) in Pāli; the cows of §252 carry
  only the offences printed. CST-231–235 logged. Next: pages 8–9.
- **Mahāvagga (`mv`): guides, pages 8–9 done 2026-12-14** (autopilot): 25 guides (the Bhesajja- and Kathinakkhandhaka;
  104 of 144), drafted by six agents and reviewed by four fresh ones (about 75 changes); two part names fitted to their
  units (page 8 g4 “… the king's monastery attendants”, g8 “… the minister new to faith”). In the guides ārāmika is
  “monastery attendant”, the eight grounds of lifting the kathina have one English name each (“ending with departure”
  … “lifting together”), sambhuṇāti kathinuddhāraṃ “reaches the lifting of the kathina”. CST-236, CST-237 logged.
  Next: pages 10–11, then 12.
- **Mahāvagga (`mv`): guides, pages 10–11 done 2026-12-14** (autopilot): 30 guides (the Cīvara- and Campeyyakkhandhaka;
  134 of 144), drafted by six agents and reviewed by four fresh ones (about 60 changes); part names fitted to their
  units (page 10 g7 now holds the cut-up robes, §345; page 11 g10, g11, g14, g15 “Revoking …”). In the guides
  paṭippassambheti is “revokes”, samaggā “by a complete group”, dhammapatirūpakena “with a semblance of the Dhamma”,
  paṭikuṭṭhakata “rejected”, and the disputes of §429–450 are given without a verdict where the text gives none (§432
  as printed). No new source errors. Next: page 12, then the maps.
- **Mahāvagga (`mv`): guides done 2026-12-14** (autopilot): page 12, the Kosambakakkhandhaka's 10 guides; **144 guides
  in the book**, `guides_in_progress` removed. Drafted by five agents, reviewed by four fresh ones (about 50 changes).
  Three part names fitted to their units (g3 names the quarrel in the Saṅgha, §457; g6 “Dīghāvu explains his father's
  words; the Blessed One leaves Kosambī for Bālakaloṇaka”, the visit standing in §465; g7 “The eastern bamboo grove and
  Pālileyyaka”). In the guides sāmaggiṃ labhitvā is “having reached concord”, vera “enmity”, adhammika “not in
  accordance with the Dhamma” (not “invalid”), and unclear verse words (yamāmase, paggahāraha) stay in Pāli. CST-238
  logged. Next: the maps.
- **Mahāvagga (`mv`): finished 2026-12-14** (autopilot): the maps. Master map (`tools/maps_mv.py`, on `maps_cv.py`'s
  pattern: the 12 pages; the edition's numbered headings 1–280 through the book (four among a paragraph's lines, nine
  over the summary verses in the closing blocks, two unnumbered); how each khandhaka closes (its ordinal line, the
  Kathina's “… niṭṭhito sattamo.”; the Mahākhandhaka's inside §130, its summary verse the unit §131; the numbered
  “N. Tassuddānaṃ” and its lines; the stated topics, `VATTHU`, read by hand, not counted against the text; the
  Kosambaka states none); the centred section-closing lines and every line naming a recitation section, as printed;
  the 35 sentences saying where the Blessed One stays; “anujānāmi, bhikkhave”, “na, bhikkhave,” and the offences;
  33 names, every form asserted; the 144 guides one by one). Mind map: 12 branches, 144 leaves, no lines (four
  headings on pages 4 and 6). **The offence counts now take the forms before a closing “ti”** (“āpatti dukkaṭassā”,
  “…ssāti”), which the earlier maps' patterns left out: the Cūḷavagga's master map recounted (dukkaṭa 75 → 180, thullaccaya 12 →
  15), the Pārājikapāḷi's one more row with dukkaṭa (44), the Bhikkhunīvibhaṅga's and
  Pācittiyapāḷi's unchanged. Independent review: one count wrong (Moggallāna inside “sāriputtamoggallānā”), wordings
  narrowed. Next: the Parivāra (`pv`), text setup.
- **Parivāra (`pv`): text setup, part 1 done 2026-12-14** (autopilot): the book heading "Parivārapāḷi" confirmed in
  `vin02m4` (eighteen chapters, §1–501). **20 pages** (`books.py` `plan`, `parivara=True`): the Soḷasamahāvāra in three
  at its own titles (`('titles', 1, a, b)`, counting "1. Bhikkhuvibhaṅgo", which stands before the chapter heading, as
  the first): titles 1–2 (the bhikkhus' Katthapaññattivāra, §1–156, 9,128 words), 3–17 (their other seven vāras and
  eight paccayavāras, §157–200, 5,947), 18–20 (the Bhikkhunīvibhaṅga's, §201–256, 9,750); the other seventeen chapters a
  page each (the Antarapeyyāla with its title "Samathabhedo"); pages 1, 3, 16 above 8,000 words. Read as khandhaka
  pages (`cst_vin._kh_units`: titles are headings, up to three in a row; a trailer inside the page a centred line; the
  closing lines by `pv_close`: after the last numbered paragraph, from its first trailer or the line after its first
  centred line, the last section's own closing line staying in its unit). Buddha Jayanthi (`bjt_vin.pv_page`): book
  heading level 5, the vibhaṅgas and two chapters level 4, vāras and chapters level 3; a page from the heading
  `bjt_plan` names to the next page's ('title' where it is the page's own); the Soḷasamahāvāra's vagga closing lines are
  headings of level 1, read as centred lines (`pv_closer`); the second volume's title page not shown; closing entries
  from `end_from` / `end_after`; **no footnote in the book's Sinhala**. `check_site` (`cst_chapter` 'titles',
  `bjt_expected_pv`). A trial build of all 20 pages (not committed) gave `check_site` BAD 0, `plant_test` 50 of 50 on
  pages 1, 3, 5, 8, 20, no overflow; the built books' data unchanged. The aligner's flags (pages 1, 2, 3, 8, 10, 17) are
  listed in `AUTOPILOT_LOG.md`, to be read in the text runs. Next: text setup part 2, the commentary (`vin02a4`).
- **Parivāra (`pv`): text setup done 2026-12-14** (autopilot, part 2): the commentary, the Parivāra-aṭṭhakathā
  (`vin02a4`), read by `vin_text.pv_part` for all 20 pages: eighteen chapter headings, the mūla's in order, seven named
  otherwise (`PV_CH`; its "Dutiyagāthāsaṅgaṇikaṃ" is the mūla's Aparagāthāsaṅgaṇikaṃ, its "Aparadutiyagāthāsaṅgaṇikaṃ"
  the mūla's Dutiyagāthāsaṅgaṇikaṃ); its section headings and closing lines kept in the text, a label's `rule` the
  section open at its number; its numbers the mūla's (1 … 501, ranges '406-7' …), each on one page; the Soḷasamahāvāra's
  three pages cut at the first number of each; **page 3 has no part** (the commentary comments on §1–3, 157, 188 only;
  §188 says the bhikkhunīs' sixteen vāras follow the same method: page 3's band will quote it); page 20 also
  'nigamana' (the Nigamanakathā); every label carries its citation (“Samantapāsādikā, Parivāra-aṭṭhakathā,
  Soḷasamahāvāro, Paññattivāravaṇṇanā §1”); `pv_cover()` every line in one page's part;
  `add_sources_vin.COMM_BOOK['pv']`. No new source errors. Next: the text of pages 1–4.
- **Parivāra (`pv`): text, pages 1–4 done 2026-12-14** (autopilot): the Soḷasamahāvāra's three parts and the
  Samuṭṭhānasīsasaṅkhepa (§1–270), every CST paragraph a row of its own, every flagged row read in both Pāli texts
  (`tools/tr_spec.py`). Buddha Jayanthi gives each Soḷasamahāvāra vagga's closing line as a unit of its own after the
  vagga, which the aligner often put at the head of the next row: found by script (every row opening with one), each
  moved back (`bjt_shift` +1, 40 rows on pages 1–3); page 1 §22 (−11, the first aniyata's answers) and the Sekhiya's
  seven vaggas §151–156, read rule by rule. `check_site` BAD 0 (102 pages), `plant_test` 30 of 30 on pages 1, 3, 4;
  no overflow. CST-239 logged. Next: the text of pages 5–10.
- **Parivāra (`pv`): text, pages 5–10 done 2026-12-14** (autopilot): the Antarapeyyāla, Khandhakapucchāvāra,
  Ekuttarikanaya, Uposathādipucchāvissajjanā, Gāthāsaṅgaṇika and Adhikaraṇabheda (§271–358), every CST paragraph a row
  of its own, every flagged row read in both Pāli texts. Page 10 §349–350: Buddha Jayanthi has no heading for the
  Pucchā- and Vissajjanāvāra, and the aligner had put each one unit late (`bjt_shift` '350' +1, then '349' +1). Page 8
  §332–333 read and right (Buddha Jayanthi gives the questions in short). `check_site` BAD 0 (108 pages), `plant_test`
  39 of 39 on pages 5, 7, 8, 10; no overflow. No new source errors. Next: the text of pages 11–15.
- **Parivāra (`pv`): text, pages 11–15 done 2026-12-14** (autopilot): the Aparagāthāsaṅgaṇika, Codanākaṇḍa,
  Cūḷasaṅgāma, Mahāsaṅgāma and Kathinabheda (§359–416), every CST paragraph a row of its own; nothing flagged, the three
  rows below 0.9 or with an edge below 0.8 (page 12 §360, page 14 §389–390: one edition gives in short what the other
  writes out) read in both Pāli texts and right (comments in `tools/tr_spec.py`). `check_site` BAD 0 (113 pages),
  `plant_test` 39 of 39 on pages 11, 12, 14, 15; no overflow. No new source errors. Next: the text of pages 16–20.
- **Parivāra (`pv`): text done 2026-12-14** (autopilot, part 4): pages 16–20, the Upālipañcaka, Atthāpattisamuṭṭhāna,
  Dutiyagāthāsaṅgaṇika, Sedamocanagāthā and Pañcavagga (§417–501, with the book's closing lines), so all 20 pages are
  built; every CST paragraph a row of its own. Every row's first and last units read against CST's in both Pāli texts;
  the one flagged row, page 17 §473 (the same text, repetitive), recorded in `tools/tr_spec.py`. `check_site` BAD 0
  (118 pages), `plant_test` 40 of 40 on pages 16, 17, 18, 20; no overflow. CST-240 logged. Next: the hand-written parts, pages 1–6.
- **Parivāra (`pv`): hand-written parts, pages 1–6 done 2026-12-14** (autopilot): titles (“The Sixteen Great Sections
  (Soḷasamahāvāra) (1): Where Each Rule Was Laid Down (Bhikkhuvibhaṅga, Katthapaññattivāra)”, “… (2)”, “… (3)”, “The
  Summary of the Heads of Origination (Samuṭṭhānasīsasaṅkhepa)”, “The Intermediate Repetition (Antarapeyyāla)”, “The
  Questions on the Khandhakas (Khandhakapucchāvāra)”), ledes, summaries and bands (`src/pv/`, quotes `tools/q/pv1.py` …
  `pv6.py`, 64 quotes; all **close** but two **readings**), drafted by four agents and reviewed by three fresh ones (11
  changes). **This book's keys:** the commentary `SPV<page>_<k>`, the text `PV<page>_<§>_PV<page>`, other books
  `PRJ_/PCT_/BHI_/MV_/CV_<§>_PV<page>` (own citations); a text quote cites “Parivāra, Soḷasamahāvāra §N”
  (`add_sources_vin`: “-o” → “-a”, pv only). The commentary is thin, so the bands also set the Parivāra beside the
  books it summarises; page 3 quotes page 2's §188. CST-241, CST-242 logged. Next: pages 7–12.
- **Parivāra (`pv`): hand-written parts, pages 7–12 done 2026-12-14** (autopilot): titles (“The Numerical Method
  (Ekuttarikanaya)”, “Beginning, Middle and End, and the Ten Reasons (Uposathādipucchāvissajjanā)”, “The Collection of
  Verses (Gāthāsaṅgaṇika)”, “The Analysis of Legal Issues (Adhikaraṇabheda)”, “The Further Collection of Verses
  (Aparagāthāsaṅgaṇika)”, “The Section on Accusation (Codanākaṇḍa)”), ledes, summaries and bands (quotes `tools/q/pv7.py`
  … `pv12.py`, 59 quotes, 123 in the book; four blocks a page, mostly **close**, page 8's list of ten reasons **same
  words** with Pārājikapāḷi §39, two **readings**), drafted by four agents and reviewed by three fresh ones (about 25
  changes). In the bands ukkoṭeti is “reopens”, anihata “disposed of”. CST-243–247 logged. Next: pages 13–18.
- **Parivāra (`pv`): hand-written parts, pages 13–18 done 2026-12-14** (autopilot): titles (“The Lesser Battle
  (Cūḷasaṅgāma)”, “The Great Battle (Mahāsaṅgāma)”, “The Analysis of the Kathina (Kathinabheda)”, “The Fives of Upāli
  (Upālipañcaka)”, “There Is an Offence: How Offences Originate (Atthāpattisamuṭṭhāna)”, “The Second Collection of Verses
  (Dutiyagāthāsaṅgaṇika)”), ledes, summaries and bands (quotes `tools/q/pv13.py` … `pv18.py`, 54 quotes, 177 in the book;
  four blocks a page, all **close**, page 17's with one sentence a **reading**), drafted by four agents and reviewed by
  three fresh ones (14 changes). Page 15 sets the twenty-four and seventeen ways beside Mahāvagga §308–309 (same items,
  same order). The bands do not name the Nikāyas (`check_site`). CST-248 logged. Next: pages 19–20.
- **Parivāra (`pv`): hand-written parts done 2026-12-14** (autopilot): pages 19–20 (“The Sweat-Raising Verses
  (Sedamocanagāthā)”, “The Five Chapters (Pañcavagga)”; quotes `tools/q/pv19.py`, `pv20.py`, 17 quotes, 194 in the book;
  four blocks a page, all **close**), so all 20 pages have their title, lede, summary and band; drafted by the lead,
  reviewed by a fresh agent (7 changes). Page 20 sets §486's river, sea and lake beside Mahāvagga §147 (`MV_147_PV20`,
  its own citation), to which the commentary refers. No new source errors. Next: the guides.
- **Parivāra (`pv`): guides, pages 1–2 done 2026-12-14** (autopilot): `data/divisions/pv.json` drawn for all 20 pages
  (103 guides: parts of about 250–1,050 words at CST's own kaṇḍa, vagga and vāra headings; pages 4, 6, 8, 11, 12, 13,
  19 one guide `g`), `BOOKS['pv']['guides_in_progress']` until all are done. 26 guides (the bhikkhus' Katthapaññattivāra,
  the Katāpattivāra and the paccayavāras), drafted by six agents and reviewed by four fresh ones (about 35 changes; every
  count recounted). A guide gives only what the catechism prints: a rule given in short (…pe…) is not filled in, a short
  origin reference is “as in the kathinaka / eḷakalomaka / padasodhamma”. CST-249–259 logged (most a word cut short at a
  page-break mark in `vin02m4`). Next: pages 3–4.
- **Parivāra (`pv`): guides, pages 3–4 done 2026-12-14** (autopilot): 18 guides (the bhikkhunīs' sixteen vāras, page 3
  g1–g17; the Samuṭṭhānasīsasaṅkhepa, page 4 `g`, titled “Samuṭṭhānassuddānaṃ”, CST's first heading there; 44 of 103),
  drafted by six agents and reviewed by four fresh ones (about 25 changes). In the guides kāyapaṭibaddhaṃ gahaṇaṃ
  sādiyati is “consents to a hold on something connected to the body”, pavāritā stays in Pāli, a short origin reference
  is “as in the …” with a `readings` entry only where page 1 writes that rule's origins out; page 4 gives each verse's
  count and origins as stated. CST-260–262 logged. Next: pages 5–6.
- **Parivāra (`pv`): guides, pages 5–10 done 2026-12-14** (autopilot): 29 guides (the Antarapeyyāla's thirteen, the
  Khandhakapucchāvāra, the Ekuttarikanaya's eight, the Uposathādipucchāvissajjanā, the Gāthāsaṅgaṇika's two, the
  Adhikaraṇabheda's four; 73 of 103), drafted by seven agents and reviewed by four fresh ones (about 130 changes, most
  of them counts the text does not state taken out). A guide gives a count only where the text states it; the
  Ekuttarikanaya's guides give a selection of each number's items. Two part names fitted to their units (page 5 g7,
  g8). CST-263–269 logged. Next: pages 11–20, then the maps.
- **Parivāra (`pv`): guides done 2026-12-14** (autopilot): pages 11–20, 30 guides (the Aparagāthāsaṅgaṇika,
  Codanākaṇḍa and Cūḷasaṅgāma one `g` each; the Mahāsaṅgāma's four, the Kathinabheda's three, the Upālipañcaka's twelve,
  the Atthāpattisamuṭṭhāna's and Dutiyagāthāsaṅgaṇika's two each, the Sedamocanagāthā one, the Pañcavagga's three);
  **103 guides in the book**, `guides_in_progress` removed. Drafted by seven agents, reviewed by five fresh ones (about
  95 changes, most of them counts the text does not state taken out). Page 14's g2 and g3 renamed “How one goes by a
  wrong course” and “How one does not go by a wrong course, and what can be made clear” (§379–382, §383–386). The
  Sedamocanagāthā's riddles are given without answers (the text has none); the Upālipañcaka's guides say “Upāli asks”
  and name no answerer. CST-270–275 logged. Next: the maps.
- **Parivāra (`pv`): finished 2026-12-14** (autopilot): the maps. Master map (`tools/maps_pv.py`, on `maps_mv.py`'s
  pattern: the 20 pages; the Soḷasamahāvāra's sixteen sections in each Vibhaṅga, by their 32 centred closing lines,
  names and ordinals asserted; the Katthapaññattivāras' printed answers "kattha paññattanti/paññattoti? <place>
  paññattaṃ/paññatto." counted by place (page 1: 160; page 3 §201–227: 129) beside the Gāthāsaṅgaṇika's stated
  numbers (9 §335, 350 in seven cities; not counted against each other); how each chapter closes (closing lines,
  summary-verse headings, centred section closings); the 103 guides one by one). Mind map: 20 branches, 103 leaves, no
  lines (seven kaṇḍa, vagga and vāra names on two or three of pages 1–3). Independent review: one count wrong (the
  masculine answers), wordings narrowed. **All six books are built.** Next: the Extras (`AUTOPILOT.md`).
- **Extras, part 1 done 2026-12-14** (autopilot): `tools/source_errors.py` (`list`, `report tipitaka.lk|cst`, `mark`,
  `check`, `add`; the Khuddaka site's, for this site's two logs: a bare CST file name is read under `tipitaka-xml/romn`
  as UTF-16 XML, a tipitaka.lk path from the clone's root) and `tools/sync_sources.py --bjt=…` (the Khuddaka site's,
  without de Zoysa: regenerates every built page's text data, rebuilds the pages, contents and home page, maps,
  `ux_nav`, `credit_link`; diffs the data page by page and row by row; runs `check_site` and `source_errors.py check`;
  exit 0 nothing changed (no file written), 10 changed (SYNC_REPORT.md), 1 failed; about 4½ minutes). Tested: from the
  sources of this run (tipitaka-xml 3c1f432, tipitaka.lk aa811db) exit 0 and `git status` clean; a planted change of one
  word in `vp-pct-2.json` was reported as one Buddha Jayanthi change in Bhikkhunīvibhaṅga page 1 §659, exit 10, BAD 0.
  All 284 logged errors' check texts found again (CST-013's check text corrected to the XML as it stands). The prompt
  for a monthly sync task is in `AUTOPILOT_LOG.md` (2026-12-14, extras part 1): the owner creates the task if he wants
  it. Next: extras part 2, search.
- **Extras, part 2 done 2026-12-14: search** (autopilot): `tools/gen_search.py` (the Khuddaka site's, for this site's one
  translation): records read back from the built pages, split by book (`site/search/<book>.json`, 30 MB in all, the
  largest the Mahāvagga's 7.2 MB; `site/search-index.json` the books and pages): per page its titles and lede, per row
  the Pāli as shown with CST's Roman Pāli from the page's data as a sixth field (bold marks left out), the Buddha
  Jayanthi Sinhala, the closing lines, the guides (740) and the band blocks (465). `site/search.html` searches all books
  or one and goes straight to “Mahāvagga 5”, “mv 5”, “මහාවග්ගපාළි 5”, “Pārājika 2 §39” or “§656” (every book where CST
  numbers a row so). `build_site` runs it (so the monthly sync rebuilds it); the home page has a search box and every
  bar the search button (`ux_nav`); `check_site` runs `gen_search.check(site)` (each index file what the pages give,
  every built page listed once, every record's page and anchor there); `plant_test` rebuilds the index after each
  plant (so a page's own checks must catch it) and plants a changed letter in an index file (caught). **The whole
  plan is done** (`data/autopilot.json` status `done`): the two scheduled tasks can be switched off.
- **`main` exists** (2026-12-07, created from `bhikkhunivibhanga` at the owner's word, "create main"), and Netlify
  (vinaya-pitaka.netlify.app, production branch `main`, publish directory `site`) publishes it. After this, `main`
  changes only when the owner merges or says so.

## Owner's decisions

2026-12-07 (the owner: "do the best judgement", on the proposals made that day; each can be changed by him):

- **Sinhala: Buddha Jayanthi alone**, one pane, no switch (as the Khuddaka site's Cariyāpiṭaka). A. P. de Zoysa did
  not translate the Vinaya (see Sources). tipitaka.lk's `text-apz` Vinaya is a model's translation and is not used
  (the owner's decision of 2026-11-11 for all the sites).
- **Pages (about 96).** One text or one vagga per page, as on the other sites:
  - in the two Vibhaṅgas a **vagga per page** where a kaṇḍa has vaggas (the bhikkhus' Nissaggiya 3, Pācittiya 9; the
    bhikkhunīs' Pācittiya 9), each rule a titled section of the page with its own study guide;
  - a **rule per page** for the bhikkhus' four Pārājikas and thirteen Saṅghādisesas (575–7,146 words of Pāli each);
    the Verañjakaṇḍa a page;
  - the **short kaṇḍas one page each**: the bhikkhus' Aniyata, Pāṭidesanīya, Sekhiya, Adhikaraṇasamathā; the
    bhikkhunīs' Pārājika, Saṅghādisesa (5,158 words, ten rules), Nissaggiya, Pāṭidesanīya, Sekhiya, Adhikaraṇasamathā;
  - a **khandhaka per page**; a khandhaka above about 14,000 words of Pāli is divided **only at CST's own numbered
    headings**: the Mahākhandhaka (25,462 words) in three, headings 1–14 (9,984), 15–24 (8,035), 25–67 (7,443); the
    Samuccayakkhandhaka (15,003) in three, heading 1 (5,473), 2 (3,893), 3–11 (5,637). The Kammakkhandhaka (13,988)
    stays whole;
  - the **Parivāra** a CST chapter per page, the Soḷasamahāvāra (about 24,900 words) divided at its own titles; the
    exact cut is settled at its text setup (its CST markup is irregular: a title before the first chapter heading,
    "Samathabhedo" a title inside the Antarapeyyāla).
- **Sets, smallest first, the Parivāra last** (it summarises the other five and its pages will link to theirs). The
  contents and home pages keep the canon's order.

  | Set | Book (folder) | Words of Pāli | Pages |
  |---|---|---|---|
  | 1 | Bhikkhunīvibhaṅga (`bhi`) | 31,492 | 15 |
  | 2 | Pācittiyapāḷi, the bhikkhus' part (`pct`) | 45,855 | 12 |
  | 3 | Pārājikapāḷi (`prj`) | 69,192 | 22 |
  | 4 | Cūḷavagga (`cv`) | 92,312 | 14 |
  | 5 | Mahāvagga (`mv`) | 97,839 | 12 |
  | 6 | Parivāra (`pv`) | 61,944 | about 21 |

- **How it is built:** the first page (the Bhikkhunī Pārājikakaṇḍa) in conversation with the owner, to settle how a
  Vinaya page looks, as the Khuddakapāṭha was; once he approves the layout, its hand-written English parts, guide and
  maps, each reviewed by an independent agent; then the rest by a scheduled autopilot, as on the other sites
  (`AUTOPILOT.md`, `data/autopilot.json`, `AUTOPILOT_LOG.md`; not written yet).

## Sources (use exactly these)

1. **Pāli: Chaṭṭha Saṅgāyana (CST), VRI digital edition.** github.com/VipassanaTech/tipitaka-xml, folder `romn`
   (Roman, UTF-16). **Every file below was confirmed from its own heading on 2026-12-07** (commit 6e7f625):
   - mūla: `vin01m` Pārājikapāḷi (Verañjakaṇḍa; Pārājika 4, Saṅghādisesa 13, Aniyata 2; Nissaggiya 3 vaggas, 30
     rules; §1–662); `vin02m1` Pācittiyapāḷi (Pācittiya 9 vaggas, 92 rules; Pāṭidesanīya 4; Sekhiya 7 vaggas;
     Adhikaraṇasamathā; §1–655) **and, under a second book heading, the Bhikkhunīvibhaṅgo** (seven kaṇḍas, §656–1242:
     it is not a file of its own); `vin02m2` Mahāvaggapāḷi (10 khandhakas, §1–477, CST's inner headings numbered
     1–280 through the book); `vin02m3` Cūḷavaggapāḷi (12 khandhakas, §1–458); `vin02m4` Parivārapāḷi (18 chapter
     headings, §1–501). There is no `vin03`.
   - commentary (the Samantapāsādikā; the files' headings say "Pārājikakaṇḍa-aṭṭhakathā" …, each names the
     Samantapāsādikā in its text): `vin01a` (on `vin01m`, two parts), `vin02a1` (Pācittiya, with the
     Bhikkhunīvibhaṅgavaṇṇanā), `vin02a2` (Mahāvagga), `vin02a3` (Cūḷavagga), `vin02a4` (Parivāra).
   - ṭīkās: Sāratthadīpanī `vin01t1`, `vin01t2`, `vin02t` (its third part runs from the Pācittiya into the Mahāvagga
     and Cūḷavagga; whether it reaches the Parivāra was not confirmed); Vajirabuddhi `vin06t`; Vimativinodanī `vin07t`.
   - other Vinaya works: `vin04t` Dvemātikāpāḷi (both Pātimokkhas) with the Kaṅkhāvitaraṇī; `vin05t` Vinayasaṅgaha;
     `vin08t` Vinayālaṅkāra; `vin09t` the Kaṅkhāvitaraṇī's two ṭīkās; `vin10t` Vinayavinicchaya and Uttaravinicchaya;
     `vin11t` their ṭīkā; `vin12t` Pācityādiyojanā; `vin13t` Khuddasikkhā and Mūlasikkhā with their ṭīkās.
   In the Bhikkhunī Pācittiyas CST has 94 rule headings for 96 rules (one heading is "8-9-10.
   Aṭṭhama-navama-dasamasikkhāpadaṃ"). Shown in Sinhala script with `tools/translit.py`.
2. **Sinhala: Buddha Jayanthi** (BJT), github.com/pathnirvana/tipitaka.lk, folder `public/static/text`, 24 files
   (commit 8961e64, 2026-12-07): `vp-prj*` (5 files; 2,616 entries, 2,612 with Sinhala text), `vp-pct*` (5; the
   Pācittiyapāḷi with the Bhikkhunīvibhaṅga from `vp-pct-2.json`; 4,249, all with text), `vp-mv*` (6; 2,799 / 2,789),
   `vp-cv*` (4; 3,845 / 3,843), `vp-pv*` (4; 4,026 / 4,019): 17,535 entries, 17,512 with Sinhala text; the Pāli and
   the Sinhala stand entry for entry on every printed page. Six entries carry tipitaka.lk's own "missing" mark (five in
   the Cūḷavagga, one in the Parivāra). BJT has a heading for every rule in the two Vibhaṅgas (level 1) but none
   inside the Mahāvagga's khandhakas, and numbers its paragraphs its own way (afresh in each rule).
   **No A. P. de Zoysa:** pitaka.lk-archive `main/text/sinh-aps` (commit 59271ad) has 517 files, 15xx–54xx, and every
   nikāya heading in them is of the four Nikāyas or the Khuddaka; its table of contents lists the Vinaya only as CST
   Pāli. **Not** tipitaka.lk's `public/static/text-apz/vp-*.json`: all its 17,535 entries are flagged `ai` in the
   files themselves. Not read: tipitaka.lk's `atta-vp-*` (the Samantapāsādikā), the archive's
   `books/ubhaya-prathimokshaya` and `books/vinaya-karma`.
   Terms: CC BY-ND 4.0; the maintainer (Path Nirvana, path.nirvana@gmail.com) agreed to the use for the whole Piṭaka
   on condition that the texts are kept in sync by regular pulls and that errors are reported, not fixed (the
   Khuddaka site's `CLAUDE.md`). The owner decides whether to tell him about this site.
3. **English, for the later English edition only:** SuttaCentral bilara-data (branch `published`, commit 7a22a3a) has
   Bhikkhu Brahmali's Vinaya for every part: 422 translation files for 422 Pāli files; 67,925 of 71,585 Pāli segments
   have English (the two Vibhaṅgas, the 22 khandhakas, the Parivāra, both Pātimokkhas). Its Pāli is the Mahāsaṅgīti
   edition, not CST. `bash tools/setup.sh --en` fetches it.
4. **Digital Pāḷi Dictionary** (study guides only): `bash tools/setup.sh --dpd` (`tools/dpd_build.py`, the Khuddaka
   site's, unchanged).

## Rules (as on the other sites)

- Pāli and Sinhala are shown **verbatim, copied by script**; errors in a source are **logged, never fixed**
  (`data/source_errors/cst.json` CST-…, `tipitaka.lk.json` TLK-…: the file, the text as given, what it should be, a
  check text copied from the file with its count). The owner reports them.
- One translation: a Buddha Jayanthi pane and no switch; notes about it carry the class `joinnote bjt`.
- Every commentary claim carries a quotation copied **by script** from the CST files, labelled **same words**,
  **close** or **reading**. The known pitfalls in the Aṅguttara site's `CLAUDE.md` apply.
- Nothing about the translation or CST's variant notes in the bands or guides.
- The site is standalone (nothing on the pages names the sister sites; `check_site` refuses their names outside the
  texts) and keeps their CSS, page structure, class names and anchors, so that the sites can be merged later.
- An independent review by a fresh agent of every English part before it is published.
- `check_site` must report **BAD 0** before every push; work on a branch, never straight to `main`.
- Commit messages: plain English, what changed and what was checked.

## How a page is made (tools/)

`bash tools/setup.sh [--dpd] [--en]` fetches CST, tipitaka.lk and pitaka.lk-archive sparsely into `../sources`,
converts every `vin…` file (and the Abhidhamma and Visuddhimagga files the bands may quote) into `cstall/`, and prints
`BJT=…` and `export CST_ROMN=…`; export `CST_ROMN` before running the tools.

Copied unchanged from the Khuddaka site: `translit.py`, `cst_to_text.py`, `dpd_build.py`, `credit_link.py`,
`style.css` (seven rules added at its end: `.row.rule`, `.rules`, `.pane.pali b`); `ux_nav.py` with this site's name
and the key `vp-last-read`. Written for this site on the Khuddaka's pattern (its prose books, the Nettippakaraṇa
above all):

- `books.py`: the six books (`BOOKS[key]`: CST file and book heading, BJT files, `plan`, `bjt_plan`, `built`,
  `maps`). Names in Sinhala script are CST's own, turned by `translit` (none is typed); the site's name is
  “විනය පිටකය”. The Bhikkhunīvibhaṅga's and the bhikkhus' Pācittiya's (`pct`) plans are written; each other book's is added at
  its text setup.
- `cst_vin.py <book> [page]`: reads the XML itself. A unit is one CST paragraph number with every unnumbered
  paragraph up to the next; a rule's subhead is the `title` of its first unit; a rule's own closing line stays in its
  last unit; the lines after the last rule's closing line (the kaṇḍa's recitation formula and closing line) are the
  page's `close`. Variant notes stand in round brackets; **CST's bold** (the rule, and the words the word-analysis
  takes up) is kept between ⟦ ⟧ and shown bold. It stops on anything it has not been taught (two headings in a row
  other than a vagga's name before the first rule's, a number on a verse line): **extend it at each text setup** and
  check that the built pages' data come out unchanged. Read so far: the whole Bhikkhunīvibhaṅga (2026-12-08; see
  Status).
- `bjt_vin.py <book> <page> --bjt=…`: a kaṇḍa is a heading of level 3 after the book's own heading; a unit is one
  pair of entries (Pāli, Sinhala); a rule's heading (level 1) is the title of its first unit; the centred ids
  ("1. 1."), the Namo line and the Piṭaka's and book's names are not shown (as on the sister sites); the entries
  after the last rule's closing line are the page's closing entries.
- `align_vin.py <book> [page] --bjt=…`: the Khuddaka site's prose line-up (`prose_align`): the rule headings anchor
  the page, the rest is lined up by the likeness of the two Pāli texts.
- `tr_spec.py`: what is read by hand (`bjt_shift`, `bjt_split`, `bjt_join`, `bjt_groups`, `bjt_patch`, `notes`,
  `read`).
- `gen_text.py <book> [n…] --bjt=…` writes `data/<book>/vagga-<n>.json`; it stops unless every CST paragraph and
  every BJT unit is used once, in order, and unless every flagged row (likeness below 0.8, or an opening or ending
  below 0.6) is listed in `tr_spec` `read`.
- `render.py`, `build_site.py <book>` (text pages, contents page, home page; `--home`); `site/credits.html` is
  hand-made (adapted from the Khuddaka site's; it has no dictionary section until the guides exist).
- `check_site.py --bjt=…` (**BAD 0** before every push) and `plant_test.py --bjt=…` (run after any change to the
  checker, the renderer or the readers): see their docstrings.
- `tools/survey/`: the counting scripts of the sources report.
- Screenshots: Playwright (`PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`), 1280 and 390 px, no horizontal overflow.

**Page layout (approved by the owner 2026-12-07):** the title is CST's name of the kaṇḍa in Sinhala
script; under the tools row a list of the page's rules (CST's headings, each linked to its first paragraph); a row
per CST numbered paragraph: the gutter number (CST's), the Pāli pane (every paragraph of that number, CST's bold
kept), the Buddha Jayanthi pane (its entries for the same text, its own paragraph numbers as it prints them, its bold,
its footnotes under the row). A rule's first row carries CST's heading and Buddha Jayanthi's Sinhala heading
(`h4.sih`) and a gold line above it (`.row.rule`). The closing block has each source's closing lines. Pages are
`site/<book>/vagga-N.html` whatever the page holds, as on the Khuddaka site.

## The hand-written parts, guides and maps (ported 2026-12-07 from the Khuddaka site)

- `vin_text.py text|comm <book> <n> [§ or label]`: a page's Pāli, and its commentary cut by the mūla's paragraph
  numbers, which the Samantapāsādikā carries (`comm_part`; page 1's labels: intro, 656, 657-8, 659, 660, 662–666,
  669, 675, 676, end). `comm_head` knows only the Bhikkhunī Pārājikakaṇḍa's heading so far.
- `add_sources_vin.py` (`--dry`, `--only`, `--check`; run by `check_site`) copies each quote of `tools/q/<book><n>.py`
  out of CST into `sources.json`; keys `SP<page>_<k>` (Samantapāsādikā), `<BOOK><page>_<§>_<BOOK><page>` (the text
  itself). Then `fill_quotes.py src/<book>/band-*.html`.
- `bd_vin.py` (`units`, `show`, `dpd`, `check`, `checkfile`) and `bd_dpd.py`: the guides, one per rule; a guide's title
  is its rule's CST heading. `build_site.py --drafts` only for a preview.
- `gen_maps.py <book>` with `maps_<book>.py`: the master map (written by the book's own spec: `master`, and
  `mind_note` for the mind map's opening note; every stated count asserted), the mind map (`mind-map.html`, since
  2026-12-08; only for a book whose pages all have their guides) and the map of the notes (`abhidhamma-map.html`).
  After a change to guides, bands or part names rerun it; it applies `credit_link` and `ux_nav` itself.
- Briefs: `docs/BRIEF.md`, `docs/GUIDE_BRIEF.md`, `docs/REVIEW_BRIEF.md`.
- `source_errors.py` (the logs of source errors) and `sync_sources.py` (the monthly source sync), ported 2026-12-14:
  see their docstrings. `gen_search.py` (the search index and `site/search.html`, 2026-12-14; rerun by `build_site`).

## Next

1. The owner merges `autopilot` into `main` when he wants its pages published (the whole Bhikkhunīvibhaṅga is
   ready: 15 pages, 125 guides, three maps; so are the Pācittiyapāḷi's bhikkhus' part: 12 pages, 109 guides, three maps,
   the Pārājikapāḷi: 22 pages, 109 guides, three maps, the Cūḷavagga: 14 pages, 150 guides, three maps, and the
   Mahāvagga: 12 pages, 144 guides, three maps, and the Parivāra: 20 pages, 103 guides, three maps).
2. The autopilot: the Bhikkhunīvibhaṅga is finished (2026-12-08); the Pācittiyapāḷi's bhikkhus' part (`pct`) has
   all 12 pages with guides and maps (finished 2026-12-08); the Pārājikapāḷi (`prj`) is finished (2026-12-09); the Cūḷavagga (`cv`) is finished (2026-12-09); the
   Mahāvagga (`mv`) is finished (2026-12-14); the Parivāra (`pv`): text of all 20 pages done (2026-12-14), hand-written parts of all 20 pages done (2026-12-14), guides of all 20 pages done (2026-12-14, 103 guides), maps done: the Parivāra is finished (2026-12-14), so all six books are built; the Extras: source-error and sync tools and search done (2026-12-14): **the autopilot's plan is done**; its two scheduled tasks (“Vinaya Piṭaka: autopilot”, “… (second, :11)”) can be switched off.
3. Source errors waiting: CST-001–275, TLK-001–009.
