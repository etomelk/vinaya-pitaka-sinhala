# Autopilot log

Newest entry last. Each run appends one entry: what was built, what was checked and how, every line-up read by hand,
new source errors, the reviewer's changes, and anything the owner should look at.

## 2026-12-07 — set up in conversation with the owner; the Bhikkhunīvibhaṅga's page 1 finished

**Built.** The repository; `tools/setup.sh`; the sources read and counted (`CLAUDE.md`, Sources); the tools
(`CLAUDE.md`, "How a page is made"); `site/bhi/vagga-1.html` (the Bhikkhunī Pārājikakaṇḍa, CST `vin02m1` §656–677,
four rules) with its text, English title, lede, summary, notes band (9 quotes), four study guides, the master map and
the map of the notes; contents, home and credits pages. The owner approved the layout ("I'm good with the layout").

**Line-up.** 22 CST paragraphs against 91 Buddha Jayanthi entry pairs: likeness 0.87–1.0, nothing flagged; the rows
below 0.95 read in both Pāli texts (§663, 673, 677: the rule's closing line, CST “… samattaṃ”, Buddha Jayanthi
“… නිට්ඨිතං”; §664: a passage CST writes out and Buddha Jayanthi gives in short).

**Checked.** `check_site` BAD 0; `plant_test` 11 of 11 planted errors caught (the footnote plant is skipped while no
built page's Sinhala has a footnote mark: **the first text run whose page has one must see that plant caught**);
`add_sources_vin.py --check` exact; `bd_vin.py check` 4 guides passing; Playwright at 1280 and 390 px, no horizontal
overflow, a guide open.

**Independent reviews** (three fresh agents, `docs/REVIEW_BRIEF.md`; every point read by the lead afterwards):
- Lede and band, 6 changes: the lede's wording of rule 1's acts (then corrected by the lead to the rule's five
  verbs: touching, stroking, grasping, contacting or pressing); a count in the lede; three band notes narrowed to
  what their quotes show; one label kept "close" with its difference said.
- Guides, 9 changes: offences regraded case by case in g1; a neutral subject where the Pāli names none; g3
  "is not restored" for appaṭikāro, as §670 defines it (lead); non-offences given in full; five glossary senses.
- Maps, 2 errors and 4 wordings: a note named the edition's variant notes (removed); "Occasion" said it gave the
  persons the first paragraph names, but rules 1 and 2 name others too (now: the persons the occasion turns on, our
  choice); "copied by script" → "checked by script" (the names are typed and asserted); the closing-formula note no
  longer speaks for every chapter, and its pattern now takes a class name of more than one word ("nissaggiyā
  pācittiyā"); "said with reference to the earlier ones". The offence-count column had been removed before the
  review (it misled).

**Source errors.** CST-001 (a stray "§" in a note, `vin02m1`), CST-002 and CST-003 (misprints in the commentary
`vin02a1`: "nāmamatthāmeva", "gahessitapemaṃ"). None reported.

**For the owner.**
- The maps cover the one page built; the mind map is not ported yet (it comes with the Bhikkhunīvibhaṅga's maps run).
- Netlify's production branch is `main`, which does not exist: see `CLAUDE.md`, Status.
- `data/autopilot.json` is at `bhi`, step `text-setup`, status `running`: the first scheduled run starts there.

### The prompt for the scheduled tasks

Create one scheduled task, hourly (for example "Vinaya Piṭaka: autopilot", at :41 each hour); a second with the same
prompt half an hour later ("… (second, :11)") doubles the pace, as on the Khuddaka site: the lock keeps them from
overlapping. Automatic approval should be on, since no one is there to approve. To pause, set `"status": "paused"`
in `data/autopilot.json` on the branch `autopilot`, or switch the tasks off.

```
You are the autopilot of the Vinaya Piṭaka site (GitHub repository etomelk/vinaya-pitaka-sinhala). No one is
watching this run and you have no memory of earlier runs: everything you need is in the repository.

1. Attach the repository etomelk/vinaya-pitaka-sinhala with push access and clone it. Check out the branch
   `autopilot` (if it does not exist yet, create it from `bhikkhunivibhanga`, or from `main` if `main` exists and
   contains it, and push it).
2. Read `AUTOPILOT.md` and `CLAUDE.md` in full, then `data/autopilot.json` and the last three entries of
   `AUTOPILOT_LOG.md`. `AUTOPILOT.md` is your standing instruction: follow it exactly, including the lock (stop at
   once, changing nothing, if the status is `paused` or `done`, or if another run holds a lock less than 3 hours old).
3. Do exactly one chunk of the step `data/autopilot.json` names, as `AUTOPILOT.md` defines chunks. Accuracy matters
   more than anything else: Pāli and Sinhala are copied by script and never typed or corrected; source errors are
   logged, never fixed; every commentary claim carries a quotation copied by script and a label (same words, close,
   reading); every English part is reviewed by a fresh, independent agent before it is published.
4. Before the final push: `check_site` must report BAD 0 and `plant_test` must catch every planted error. Then
   append your entry to `AUTOPILOT_LOG.md`, update `CLAUDE.md` (Status) and `data/autopilot.json` (next position,
   lock cleared), commit with a plain-English message saying what changed and what was checked, and push to
   `autopilot`. Never push to `main`.
5. If something cannot be done honestly (a tool fails, a source is missing, a check will not pass), do not force it:
   log what happened, set the status to `blocked` with a note, clear the lock, commit, push and stop. If the push
   itself is refused, say so plainly in your final message.
```

## 2026-12-08 — Bhikkhunīvibhaṅga: text setup (pages 2–15 read by the tools; nothing published)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (as on 2026-12-07). Page 1's data regenerated: no change.
The book heading "Bhikkhunīvibhaṅgo" stands in `vin02m1`, seven chapter headings after it, §656–1242.

**What the sources give, and how the tools now read it** (`CLAUDE.md`, Status, has the summary):
- CST: the Pācittiyakaṇḍa's nine vaggas are titles (pages 4–12, `plan` ('title', 4, j)); the Nissaggiyakaṇḍa gives
  its one vagga's name, "1. Pattavaggo", as a subhead before the first rule's (kept as a second heading over the
  first row); the Sekhiyakaṇḍa has two numbered paragraphs under the vagga titles "1. Parimaṇḍalavaggo" and
  "7. Pādukavaggo" (the first and the last sekhiya written out, the rest "saṃkhittaṃ"); the Adhikaraṇasamathā is one
  numbered paragraph with no heading, then the recitation formula, its closing line, the summary of the whole
  recitation and the closing lines of the Bhikkhunīvibhaṅga and of the Pācittiyapāḷi.
- Buddha Jayanthi: vaggas are headings of level 2; every vagga closes with its closing line and a summary verse
  (CST has none); no rule headings in the Sekhiya and the Adhikaraṇasamathā; rule headings one to one with CST's on
  pages 2–13. The Sinhala has no footnotes anywhere in the book (all 254 footnotes are the Pāli's).
- Reading taken (logged, as `AUTOPILOT.md` asks): on page 15 the closing block begins with the recitation formula
  ("Uddiṭṭhā kho, ayyāyo, satta adhikaraṇasamathā dhammā …"), as on the other pages, although no rule's closing line
  stands before it; both sources are cut at the same place. On page 14 the two vagga titles are shown as the
  headings of §1240 and §1241 and listed in the page's list of headings; the computed lede no longer says "training
  rules" of CST's headings on any page (a heading may cover several rules, or be a vagga's name).

**Words of Pāli per page** (CST, the rows only, variant notes left out): 1 Pārājikakaṇḍa 2,411 · 2 Saṅghādisesakaṇḍa
5,085 · 3 Nissaggiyakaṇḍa 3,337 · 4 Lasuṇavagga 1,981 · 5 Andhakāravagga 2,189 · 6 Naggavagga 2,047 · 7 Tuvaṭṭavagga
2,049 · 8 Cittāgāravagga 1,683 · 9 Ārāmavagga 2,199 · 10 Gabbhinīvagga 2,609 · 11 Kumārībhūtavagga 2,933 ·
12 Chattupāhanavagga 1,639 · 13 Pāṭidesanīyakaṇḍa 641 · 14 Sekhiyakaṇḍa 339 · 15 Adhikaraṇasamathā 23. No page is above
8,000 words, so the text runs take six pages each: 2–7, 8–13, 14–15.

**Trial build of all 15 pages (not committed; the flagged rows passed unread only for the trial).** `check_site`
BAD 0 (20 pages). `plant_test` on trial pages 3, 4, 12, 14 and 15: 50 of 50 planted errors caught (the footnote plant
skipped on all: no footnote in the Sinhala; plants with no place on a page of one or two rows skipped). Playwright,
pages 3, 4, 12, 14, 15 at 1280 and 390 px: no horizontal overflow. Afterwards the trial files were removed and the
committed site rebuilt: `git status` shows only the tools; `check_site` BAD 0 (6 pages), `plant_test` 11 of 11,
`add_sources_vin.py --check` exact, `bd_vin.py check` 0 problems. Page 1's commentary labels (`vin_text.py comm bhi 1`)
unchanged.

**The aligner's flags, to be read in both Pāli texts in the text runs** (`python3 tools/align_view.py bhi <n> --bjt=…`):
- Opening only (likeness 0.84 or more, ending 0.97 or more, opening 0.2–0.3): the first paragraph of a rule, where
  Buddha Jayanthi opens "සාවත්ථිනිදානං –" and CST writes "Tena samayena buddho bhagavā sāvatthiyaṃ viharati …" out
  (seen in §738; each still has to be read): page 3 §738, 743, 748, 753, 758, 763, 768, 773, 778, 783; page 4 §798,
  802–803, 806–807, 815, 820, 824, 828; page 5 §842, 846, 850, 854, 859, 864, 869, 874, 879; page 6 §887, 892, 897,
  902, 907, 911, 916, 920, 925; page 7 §936, 941, 946, 950, 953, 955, 961, 965; page 8 §982, 986, 990, 994, 999, 1003,
  1008, 1013, 1017; page 9 §1033, 1037, 1042, 1046, 1050, 1058, 1062; page 10 §1072, 1077, 1084, 1095, 1101, 1107,
  1111, 1115; page 11 §1124, 1130, 1136, 1140, 1146, 1150, 1154, 1158, 1162, 1170, 1174; page 12 §1184, 1190, 1194,
  1198, 1202, 1206, 1210, 1211, 1214, 1219.
- Others: page 2 §702 (opening 0.12: the row before seems to end one Buddha Jayanthi entry early; a `bjt_shift` is
  likely), §726 (0.71; Buddha Jayanthi's non-offence clause has two more terms and its closing line is shorter),
  §727 (0.79); page 4 §801, 809 (0.79), §832 (0.74), and two rows of two CST paragraphs each (§802–803, §806–807);
  page 5 §873 (0.75); page 9 §1040 (0.46, opening 0.07); page 10 §1090 (0.53); page 11 §1177 (0.69); page 12 §1197
  (0.79), §1213 (0.74); page 13 §1237 (ending 0.5). Pages 14 and 15: nothing flagged (lowest likeness 0.96, 0.99).

**Commentary** (`vin_text.py comm bhi <n>` now works for every page): parts and labels read for pages 2–13; pages 14
and 15 have only the six verse lines that send the reader to the Mahāvibhaṅga's commentary, so their notes will have
to rest on that commentary's Sekhiya and Adhikaraṇasamatha parts (in `vin02a1`, before the Bhikkhunīvibhaṅgavaṇṇanā)
when the hand-written parts are done; `comm_part` does not read those parts yet.

**New source errors.** None. (CST's markup at §691 breaks one bold passage into three runs; the text is whole, so it
is not logged as an error.)

**For the owner.** Nothing to decide. Nothing new is on the site yet: the pages come with the next runs.

**Next.** `bhi`, step `text`, part 1: pages 2–7.

## 2026-12-08 — Bhikkhunīvibhaṅga: text, part 1 (pages 2–7 built)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). Page 1's data regenerated: no change.

**Built.** `site/bhi/vagga-2.html` … `vagga-7.html`: the Saṅghādisesakaṇḍa (§678–732, 55 paragraphs in 54 rows), the
Nissaggiyakaṇḍa (§733–792, 60 rows), and the Pācittiya's Lasuṇa-, Andhakāra-, Nagga- and Tuvaṭṭavagga (§793–837, 45
rows; §838–882, 45; §883–931, 49; §932–976, 45 paragraphs in 44 rows), with the computed ledes; contents and home page.

**Every flagged row read in both Pāli texts** (`tools/align_view.py`; recorded in `tools/tr_spec.py`):
- 52 first rows of a rule flagged at the opening only (pages 3–7): Buddha Jayanthi opens "සාවත්ථිනිදානං –" where CST
  writes the frame out; the story is the same from "Tena kho pana samayena …"; the row before ends with the rule's
  closing line in both (`tr_spec.SN`).
- Page 2: §701–702 one row (`bjt_join`, note): a Buddha Jayanthi entry holds §701's last sentence and §702's first
  two. §726: Buddha Jayanthi's non-offence clause has two more terms, its closing line is shorter. §727: CST gives in
  short what Buddha Jayanthi writes out. (The setup's guess of a `bjt_shift` at §702 was wrong: the entry cannot be
  moved whole.)
- Page 4: §801, 809, 832 (the non-offence clauses: "-pe-" in Buddha Jayanthi, closing lines without "niṭṭhitaṃ";
  §832 CST has a further case). §802–803 and §806–807: the aligner had put the one-line rule ("Talaghātake
  pācittiya"nti, "Jatumaṭṭhake pācittiya"nti) in the row of the story before it, because Buddha Jayanthi gives the
  rule as a centred entry, which the likeness measure leaves out; each paragraph now has its own row (**new:**
  `tr_spec` `bjt_split`, `align_vin.page_align`).
- Page 5: §873 (as §801). Page 7: §952–953 one row (`bjt_join`, note): a Buddha Jayanthi entry holds §952's last line
  ("nikkaḍḍhāpeyyāti …") and the opening of §953.
- Also looked at, though not flagged: page 2's rows whose ending is 0.62–0.7 (the rules' closing lines,
  "…saṅghādiseso" for CST's "…sikkhāpadaṃ niṭṭhitaṃ"; §684 Buddha Jayanthi writes the definition of saṅghādisesa out).

**Checks.** `check_site` BAD 0 (12 pages). `plant_test --pages=bhi:2,bhi:3,bhi:4,bhi:7`: 44 of 44 planted errors
caught. Playwright, pages 2, 3, 4, 7 at 1280 and 390 px: no horizontal overflow; the joined row of page 2 and the
divided rows of page 4 looked at. Page 1's data unchanged by the tool change.

**New source errors.** None.

**For the owner.** Nothing to decide. Pages 2–7 are on `autopilot` with their texts only (no English introductions,
notes or guides yet); merging can wait until the book is finished.

**Next.** `bhi`, step `text`, part 2: pages 8–13.

## 2026-12-08 — Bhikkhunīvibhaṅga: text, part 2 (pages 8–13 built)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of pages 1–7 regenerated: no change
(also after the tool change below).

**Built.** `site/bhi/vagga-8.html` … `vagga-13.html`: the Pācittiya's Cittāgāra-, Ārāma-, Gabbhinī-, Kumārībhūta- and
Chattupāhanavagga (§977–1020, 44 rows; §1021–1066, 46; §1067–1118, 52; §1119–1177, 59; §1178–1227, 50, with the
kaṇḍa's closing lines) and the Pāṭidesanīyakaṇḍa (§1228–1239, 12 rows), every paragraph a row of its own, with the
computed ledes; contents and home page.

**Tool change.** Buddha Jayanthi gives the Chattupāhanavagga's rules 8–10 one centred id, "4. 9. 8-10.", which the
id pattern did not know, so it stood as a line at the end of §1209's row; `bjt_vin.ID` and `check_site.ID` now take a
range in an id's last place (not shown, as the other ids).

**Every flagged row read in both Pāli texts** (`tools/align_view.py`; recorded in `tools/tr_spec.py`):
- 44 first rows of a rule flagged at the opening only (pages 8–12): each opening read; Buddha Jayanthi's
  "සාවත්ථිනිදානං –" for CST's written-out frame, the same story from "Tena kho pana samayena …", the row before
  ending with the rule's closing line in both (`tr_spec.SN`).
- Page 9 §1040 (0.46): CST's paragraph opens with three sentences on perception ("nimantite nimantitasaññā …") that
  Buddha Jayanthi has only in its footnote to the entry before, as of the Burmese edition ("– මඡසං"); its entry is
  the paragraph's second part. Rightly lined up; a note under the row.
- Page 10 §1090 (0.53): read whole; the same story sentence by sentence. The low figure is the measure's, on a text
  that repeats a long list three times.
- Page 11 §1177 (0.69): the same non-offence clause; in Buddha Jayanthi's Pāli the words "ekaṃ vassaṃ" stand after
  "ummattikāya" (TLK-002).
- Page 12 §1197, §1213: the non-offence clauses ("-pe-" in Buddha Jayanthi, closing lines without "niṭṭhitaṃ").
  §1211 (opening 0.55): the rule itself; CST has "(sikkhamānāya…pe… sāmaṇeriyā…pe…)" in round brackets of its own,
  which the measure leaves out as it does variant notes.
- Page 13 §1237 (ending 0.5): Buddha Jayanthi's last Pāli entry of the row ends with §1238's first sentence, which
  stands again at the head of its next entry; its Sinhala has the sentence once (TLK-001). No note: the page shows
  the Sinhala, which is one to one.
- Also looked at, though not flagged (likeness below 0.86 or an edge below 0.8, 15 rows): 13 non-offence clauses
  with the rule's closing line (as above; §1157 Buddha Jayanthi without "āpadāsu"); §1028 (Buddha Jayanthi's frame
  "mahāvane viharati kūṭāgārasālāyaṃ" without "vesāliyaṃ": shown as given, not logged, since its Pāli is not on the
  page and the printed edition was not seen); §1223 (TLK-003).

**Checks.** `check_site` BAD 0 (18 pages). `plant_test --pages=bhi:8,bhi:9,bhi:12,bhi:13`: 44 of 44 planted errors
caught. Playwright, pages 8, 9, 12, 13 at 1280 and 390 px: no horizontal overflow; the note under §1040 looked at.

**New source errors.** TLK-001 (§1237: a sentence twice in Buddha Jayanthi's Pāli), TLK-002 (§1177: "ekaṃ vassaṃ"
out of place in its Pāli), TLK-003 (§1223: its Pāli closing line "දසමසික්ඛාපදං." for the twelfth rule; its Sinhala
says twelfth). All three are in the Pāli of `vp-pct-2-4.json`, which the pages do not show; `data/source_errors/
tipitaka.lk.json` is new.

**For the owner.** Nothing to decide. Pages 2–13 are on `autopilot` with their texts only.

**Next.** `bhi`, step `text`, part 3: pages 14–15; then the hand-written parts.

## 2026-12-08 — Bhikkhunīvibhaṅga: text, part 3 (pages 14–15 built; the book's text is complete)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of pages 1–13 regenerated: no change.

**Built.** `site/bhi/vagga-14.html`, the Sekhiyakaṇḍa (§1240–1241, two rows, 339 words of Pāli: the first and the
last sekhiya under CST's vagga titles "1. Parimaṇḍalavaggo" and "7. Pādukavaggo", the rest in short in both sources),
and `site/bhi/vagga-15.html`, the Adhikaraṇasamathā (§1242, one row, with the recitation's closing formula, the
summary of the whole recitation and the closing lines of the Bhikkhunīvibhaṅga and the Pācittiyapāḷi), with the
computed ledes; contents and home page. All 15 pages of the book now have their text.

**Line-up.** Nothing flagged (likeness 0.97 and 0.96; 0.99). Both pages were still read whole in both Pāli texts
(`tools/align_view.py --full`; recorded as a comment in `tools/tr_spec.py`): §1240 = Buddha Jayanthi's six entries,
§1241 = its eleven (ending 0.75: CST "Pannarasamasikkhāpadaṃ niṭṭhitaṃ.", Buddha Jayanthi "Paṇṇarasamasikkhāpadaṃ.";
CST gives "Atha kho bhagavā…pe…" in short where Buddha Jayanthi writes the clause out), §1242 = its two. Closing
blocks: on page 14 CST has the vagga's closing line "Pādukavaggo sattamo." and Buddha Jayanthi none (each shown as
given); on page 15 the same five lines in both. No join, shift or note.

**Checks.** `check_site` BAD 0 (20 pages). `plant_test --pages=bhi:14,bhi:15`: 17 of 17 planted errors caught (on
these pages of two rows and one row the plants with no place are skipped: two rows swapped on both; on page 15 also
the anchor, bold and rule-heading plants; the footnote plant on both, the book's Sinhala having no footnote).
Playwright, pages 14 and 15 at 1280 and 390 px: no horizontal overflow; both looked at.

**New source errors.** None.

**For the owner.** Nothing to decide. Pages 2–15 are on `autopilot` with their texts only (no English introductions,
notes or guides yet); merging can wait until the book is finished.

**Next.** `bhi`, step `parts`, part 1: the hand-written parts of pages 2–7.

## 2026-12-08 — Bhikkhunīvibhaṅga: hand-written parts, part 1 (pages 2–7)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Built.** For pages 2–7 the English title, lede and summary (`src/bhi/vagga-2.json` … `vagga-7.json`) and the notes
band (`src/bhi/band-2.html` … `band-7.html`: four blocks each, all labelled **close**), with 55 quotes copied by
`tools/add_sources_vin.py` from `tools/q/bhi2.py` … `bhi7.py` (64 in `sources.json`). Titles: “The Chapter on the
Saṅghādisesas (Saṅghādisesakaṇḍa)”, “The Chapter on the Nissaggiya Pācittiyas (Nissaggiyakaṇḍa)”, “The Chapter on
Garlic (Lasuṇavagga)”, “… on Darkness (Andhakāravagga)”, “… on Nakedness (Naggavagga)”, “… on Lying Down
(Tuvaṭṭavagga)”. Ledes 149–150 words, summaries 29–30. Drafted by four agents from `docs/BRIEF.md`, each reading the
whole page's Pāli and commentary. The bands' points: page 2 the lawsuit and its conclusion, asking for protection
without naming anyone, going on foot, why seventeen saṅghādisesas (9 + 8 against the chapter's 6 + 4); page 3 not
even one day for a bowl, the fourth rule's non-offences, the worth of a kaṃsa, why thirty; page 4 which garlic, the
offence for standing by, raw grain, what dancing, singing and music are; page 5 not looking for privacy, the second
step, sitting and lying counted, cursing; page 6 whose robe was stolen, the task laid aside, five robes, which
removal of the kathina; page 7 one spread and cover, counting discomfort, many doors, five or six yojanas.

**Tool change.** `add_sources_vin.py` cites a vagga page's own text as “Bhikkhunīvibhaṅga, Lasuṇavagga §795” (it had
kept CST's “-vaggo”); page 1's citations unchanged.

**Independent reviews** (three fresh agents, `docs/REVIEW_BRIEF.md`, each reading the whole Pāli of its two pages;
every changed or doubtful point read by the lead against the Pāli or the quote):
- Pages 2–3, 16 changes: “the Buddha being at Sāvatthī” (rule 2's story opens at Vesālī); “knowingly” added to rule
  2; rule 7 is what she declares when angry, not a renunciation; page 3's persons said of both rules they belong to;
  the three rules that add “what she herself asked for” said; rules 11–12 “procures, by asking”; the summary of page
  3 rewritten; band 2 names the Mahāvibhaṅga's rules by the commentary's own words (sañcaritta, duṭṭhadosa); band 3
  glosses aññadatthika from §760; the rest shortenings.
- Pages 4–5, 16 changes: rule 3 “consenting to the contact” (§804); rule 4 “use …, explained as inserting even a
  lotus leaf” (§808); rule 5 “two joints of two fingers” and Mahāpajāpati no longer named where the other rules name
  the offender; “or” for “and” in the raw-grain rule; page 5's persons said of every rule they belong to; rule 7
  “after sunset, unasked”; the summary's “three on families’ seats”; band 4 block 4 keeps sādhukīḷita in Pāli and
  adds the pot-drum; band 5 blocks 3–4 say under which word the commentary speaks, and block 4's oath words follow
  the quote's verb forms.
- Pages 6–7, 9 changes: “not given or without asking” (§904); “the group’s” (§909); band 6 block 3 no longer says
  “all” and “here”; band 7: “those who lie down”, “lines (pada)”, the pācittiya of one ordered once left without a
  subject, “after inviting (pavāretvā)”.
- The lead, 4 wordings: page 3 rule 3 “takes her own back” (§744 “sakaṃ paccāhara”); page 5 rule 7 “on bedding she
  spreads” (§865); page 2's summary “to food from a desirous man” (it had passed over rule 6); page 3's last sentence
  shortened. Checked by script against the pages' data: where each rule's occasion is set, and every person a lede
  names (page 6: six occasions name Thullanandā).
- Left as readings, for the owner if he wishes: “make another complain over something wrongly grasped” (§870: the
  text does not settle who complains); “asks about a relative” (§841 ñātiṃ pucchati); “courtesans” (§883 vesiyā);
  “held risky and dangerous” (§962); page 2's lede leaves out rule 2's exception “aññatra kappā” for want of room.
- Page 7 §952 carries the edition's own note on the offence for ordering another to throw a bhikkhunī out; neither
  the lede nor the band states that offence, and the quote passes over the clause.

**Checks.** `check_site` BAD 0 (20 pages); `plant_test --pages=bhi:2,bhi:4` 22 of 22 planted errors caught;
`add_sources_vin.py --check` exact (64 quotes); Playwright, pages 2–7 at 1280 and 390 px: no horizontal overflow,
the band present on each; page 4 looked at (top and band).

**New source errors.** CST-004–016, all in `vin02m1`, each counted once in the file and none inside a quote: §719
“saṅghādisessa”, §729 “Viciccathāyye”, §743 “ārācesuṃ”, §704 “Iṅghaṃ, ayye”, §788 “bhagavāti’’”, §848
“tiracchāgatamanussaviggahena”, §869 “sakkacaṃ”, §875 “pācittiyya” (in the rule), §966 “pācattiya” (in the rule),
§913 “Dhammikonāma”, §931 “anisaṃsaṃ”, §957 “vivekaññevabhaginiyā”, §730 “sahavatthujjhācārā”. Noticed and not
logged (quotation marks without a partner at §688, 706, 740, 810 and in the commentary on §679 and §815; the
commentary's “aṭṭakārikā” beside “aḍḍakārikā”, which may be a spelling; a missing comma at §866; §795
“paṭiggaṇhā’’ti”; §707; the commentary's “akusalakammaṃ” on §879).

**For the owner.**
- `python3 tools/gen_maps.py bhi` stops with a KeyError since page 2 was built: `maps_bhi.py`'s hand-read table of
  the occasions' persons (`WHO`) covers page 1 only. The two maps on the site are therefore still page 1's, as
  `CLAUDE.md` says; they are extended at the book's maps run. Nothing else to decide.

**Next.** `bhi`, step `parts`, part 2: pages 8–13; then pages 14–15 (first teach `vin_text.comm_part` the
Mahāvibhaṅga commentary's Sekhiya and Adhikaraṇasamatha parts).

## 2026-12-08 — Bhikkhunīvibhaṅga: hand-written parts, part 2 (pages 8–13)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Built.** For pages 8–13 the English title, lede and summary (`src/bhi/vagga-8.json` … `vagga-13.json`) and the notes
band (`src/bhi/band-8.html` … `band-13.html`), with 59 quotes copied by `tools/add_sources_vin.py` from
`tools/q/bhi8.py` … `bhi13.py` (123 in `sources.json`). Titles: “The Chapter on the Picture Gallery (Cittāgāravagga)”,
“… on the Monastery (Ārāmavagga)”, “… on the Pregnant Woman (Gabbhinīvagga)”, “… on the Maiden (Kumārībhūtavagga)”,
“… on Sunshade and Sandals (Chattupāhanavagga)” (CST's own heading and closing line; only the commentary says
“Chattavagga”), “The Chapter on the Pāṭidesanīyas (Pāṭidesanīyakaṇḍa)”. Ledes 148–150 words, summaries 25–30.
Drafted by three agents from `docs/BRIEF.md`, each reading the whole page's Pāli and commentary. Pages 8–12 have
four blocks each, all **close**; page 13, whose commentary is three sentences and an opening verse, has two (one
**close**, one **reading**). The bands' points: page 8 seeing five places from one spot, one offence of spinning,
how household work is counted, what tiracchānavijjā is and which protection is allowed; page 9 the first and second
foot, dispraise of a family and of bhikkhunīs, exhortation and communion, six orders and twelve offences; page 10
why the six rules and for whom, the agreement to ordain given late, under twelve years (no offence, no ordination),
attending on the preceptor and taking the co-resident away; page 11 the Saṅgha examines her, two derivations of
sokāvāsā, leave asked twice, the pārivāsika giving of consent; page 12 sunshade and sandals counted by efforts,
leave for a question, entering the village, why 166 pācittiyas (the commentary's 96 + 92 − 22; the text's sentence
is quoted from page 4 §793, key `BHI4_793_BHI12`, since the copier takes numbered paragraphs and the closing formula
has no number); page 13 only what the text names, eight rules in brief.

**Independent reviews** (three fresh agents, `docs/REVIEW_BRIEF.md`, each reading the whole Pāli of its two pages and
every quoted commentary part with the sentence after it; every changed or doubtful point read by the lead):
- Pages 8–9, 6 changes: band 8 block 4, the commentary's long compound on tiracchānavijjā is given as “kinds such
  as …”, manta kept in Pāli, and its division said to be ours; band 9 block 1 says the commentary speaks of both the
  crossing and the entering; lede 9 rule 10 “between navel and knees” with the text's six verbs (“lower body” was the
  commentary's word, “treated” hid the verbs); rule 4 “after a brahmin’s meal”; two shortenings to stay at 150 words.
- Pages 10–11, 4 changes: band 10 block 1 “one gone forth who is of sixty years (saṭṭhivassā)” (the Pāli does not
  say years of what); block 3 “the full twelve years” for “full age”; summary 10 now covers the fifth rule; summary
  11 “the ordainer’s years and authorisation” for “standing”.
- Pages 12–13, 3 changes: lede 13's formula opens “Lady, …” (the text's “ayye”), with one shortening for room; band
  12 block 2 “I ask, ayya” (the quote's long ā is before “ti”).
- The lead, 6 wordings: band 10 block 2 “at the place of ordination (upasampadamāḷaka)” for “ordination hall”;
  summary 11 rewritten to take in the sixth rule (30 words); band 13 block 2 no longer speaks of “marks of
  abbreviation”; and “the Khuddaka” (the commentary's name for the Pācittiyas), which `check_site` refuses as a
  sister site's name, is “the minor rules (khuddaka)” in bands 12 and 13 (three places). Spot-read against the Pāli:
  §977, 1008, 1037–1038, 1115, 1146, 1158, 1220, 1230.
- Left as readings, for the owner if he wishes: the division of the compound in the commentary on §1015 (labelled
  close, said to be ours); lede 9 rule 4 gives only the rule's bare words “eat when invited or pavāritā” (§1038) and
  rule 3 “the group” (§1035 defines it as the bhikkhunī-Saṅgha); “fierce” for caṇḍī (§1158; the word-analysis says
  kodhanā); “taken into the collection” for “saṅgahaṃ āruḷhā” (page 13's verse); band 11 block 4 names the four kinds
  of pārivāsiya without the commentary's account of which of them still allow an act; the commentary on §1119 (three
  kinds of sikkhamānā and their ages) is not used: its series of ages was not construed with confidence.

**Checks.** `check_site` BAD 0 (20 pages); `plant_test --pages=bhi:8,bhi:13` 22 of 22 planted errors caught;
`add_sources_vin.py --check` exact (123 quotes); Playwright, pages 8–13 at 1280 and 390 px: no horizontal overflow,
the band and its quotes present on each.

**New source errors.** CST-017–019, all in `vin02m1`, each counted once in the file and none inside a quote: §980
“pacittiyassa”, §1087 “dinnāhoti”, §1101 “asammattaṃ”. Noticed and not logged (quotation marks without a partner
or out of place at §994, 1022, 1052, 1077, 1146, 1190, 1210 and in the agreement formulas of §1077–1140; a stray
full stop in “…pe. …” at §1184 and §1190; a space before a comma at §1236 and a comma after “chabbaggiyā” at §1228;
the vagga names' spellings: the heading “Gabbhinīvaggo” against its closing line “Gabbhinivaggo sattamo.”, and the
commentary's “Kumāribhūtavaggo”; the commentary's lemma “chasaṭṭhisataṃ” for the text's “chasaṭṭhisatā”, which may
be a form; §1022, where the bhikkhunīs are said to speak the bhikkhus' question, which may be the edition's reading).

**For the owner.** Nothing to decide. The maps are still page 1's (as the last entry says).

**Next.** `bhi`, step `parts`, part 3: pages 14–15 (first teach `vin_text.comm_part` the Mahāvibhaṅga commentary's
Sekhiya and Adhikaraṇasamatha parts in `vin02a1`); then the guides.

## 2026-12-08 — Bhikkhunīvibhaṅga: hand-written parts, part 3 (pages 14–15; every page now has its parts)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Tool change.** `vin_text.comm_part` now gives, for the bhikkhunīs' pages 14 and 15, besides the six verse lines
(`intro`) the comment those verses point to, the Bhikkhuvibhaṅgavaṇṇanā's “7. Sekhiyakaṇḍaṃ” and “8.
Sattādhikaraṇasamathā” in `vin02a1` (`maha_part`): labels `mintro` (its opening verse), `m576` … `m653` (57
paragraphs under the bhikkhus' numbers, some numbers without a comment, “596-8” over three; the seven vagga headings
and closing lines asserted in order), `mend` (the miscellany after “Sattamo vaggo.”) and, on page 15, `m655`.
`add_sources_vin.py` cites them “Samantapāsādikā, Bhikkhuvibhaṅgavaṇṇanā, Sekhiyakaṇḍa, Parimaṇḍalavaggavaṇṇanā
§576” (the name “Bhikkhuvibhaṅgavaṇṇanā” is the commentary's own closing line) and the verses “…,
Bhikkhunīvibhaṅgavaṇṇanā, after the Pāṭidesanīyakaṇḍa”. The other pages' labels and all 123 earlier quotes unchanged
(`--check` exact before the new ones were added).

**Built.** Pages 14 and 15: title, lede, summary (`src/bhi/vagga-14.json`, `vagga-15.json`) and the notes band
(`band-14.html`, four blocks; `band-15.html`, two; all **close**), 13 quotes from `tools/q/bhi14.py` and `bhi15.py`
(136 in `sources.json`). Titles “The Chapter on the Sekhiyas (Sekhiyakaṇḍa)” and “The Seven Adhikaraṇasamathas
(Adhikaraṇasamathā)”; ledes 149 and 145 words, summaries 30 and 26. Drafted by the lead (two short pages), from the
whole Pāli of both pages and the whole of the labels quoted. Page 14's band says in its introduction and in every
note that the comment quoted is the one on the bhikkhus' rules, under the bhikkhus' paragraph numbers and in words
said of a bhikkhu: the verses (seventy-five sekhiyas, explained as in the Mahāvibhaṅga; the text itself gives no
number); how far below the knees (§576: eight finger-breadths, the Mahāpaccarī's four when seated, more for lean
shins or fleshy calves); “not knowing” (no release for one who has not learnt the duty of dressing; the Kurundī's
words); which water (§653: water for use only; the flood). Page 15's band: the name and where the detail is told
(§655), and the verses. The lede of page 15 gives literal English for four of the seven names with the Pāli beside
each and leaves yebhuyyasikā, tassapāpiyasikā and tiṇavatthāraka in Pāli (the text explains none).

**Independent review** (one fresh agent, `docs/REVIEW_BRIEF.md`; it read both pages' Pāli with the closing lines,
the verses, the labels m576, m653, mend, m655 and every quote; each change read by the lead):
- Summary 14: “two given in full” → “two of them given” (the first rule is itself in short, “…pe…”).
- Bands 14 and 15, the verses: “is to be known as” → “is known to be” (“taṃ vidū”).
- Band 14 block 2: the same comment later allows more than eight finger-breadths for one with lean shins or fleshy
  calves, which qualifies the dukkaṭa just quoted: a sentence and the quote `SP14_02b` added.
- Band 15: “three sentences” → “a few sentences that explain the number and the name” (the part has four; the
  fourth, “Sesaṃ sabbattha uttānamevāti”, is not quoted); “those rules” → “those things (dhammā)”.
- Left as they are, for the owner if he wishes: “the circles of the knees” for the singular jāṇumaṇḍalaṃ; “chapter”
  for both the kaṇḍa (title) and the vagga (lede), the Pāli name beside each; `SP14_02` ends at “mahāpaccariyaṃ
  vuttaṃ”, before “; evaṃ nivāsentassa pana nivāsanaṃ pamāṇikaṃ vaṭṭati”, which does not touch the claim.

**Checks.** `check_site` BAD 0 (20 pages); `plant_test --pages=bhi:14,bhi:15` 17 of 17 planted errors caught;
`add_sources_vin.py --check` exact (136 quotes; run by `check_site`); Playwright, pages 14 and 15 at 1280 and 390 px:
no horizontal overflow, 4 and 2 blocks, 9 and 4 quotes; page 14's band looked at on a phone.

**New source errors.** None. Noticed and not logged: at §1240 and §1242 CST gives the opening sentence as two lines,
the second beginning with a capital (“Ime kho panāyyāyo sekhiyā / Dhammā uddesaṃ āgacchanti.”), where §1228 has one
line; it may be the edition's layout.

**For the owner.** Nothing to decide. Every page of the Bhikkhunīvibhaṅga now has its text, title, lede, summary and
notes; the guides and the maps are still to come (the maps on the site are page 1's).

**Next.** `bhi`, step `guides`, part 1: `data/divisions/bhi.json` for the rest of the book (page 1 has its four),
then up to 30 guides from page 2 on; the dictionary credit on `site/credits.html` if it is still missing.

## 2026-12-08 — Bhikkhunīvibhaṅga: guides, part 1 (divisions for pages 2–14; 22 guides, pages 2–3)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Divisions.** `data/divisions/bhi.json` drawn for pages 2–14: one part per CST rule heading on pages 2–13 (10, 12,
10 × 6, 10, 13, 11, 2), page 14 one part per numbered paragraph (2), page 15 no division (one guide `g`): 121 guides
to come, 125 in the book with page 1's four. No rule is above 816 words of Pāli, so none is divided further (the
limit is about 1,200). Page 12's eighth part is CST's one heading over three rules, page 13's second its one heading
over seven. Every name was read against the rule's own sentence in the page data (a script printed each rule's bold
sentence); the names of pages 4–14 may still be sharpened by the runs that draft their guides (as three of pages 2–3
were here, below).

**Built.** 22 study guides, one per rule: page 2 (`data/breakdowns/bhi/2/g1`–`g10.json`, the ten saṅghādisesas,
§678–732) and page 3 (`3/g1`–`g12.json`, the twelve nissaggiya pācittiyas, §733–792), all `reviewed: true`. Drafted
by four agents from `docs/GUIDE_BRIEF.md` against page 1's guides, each reading its rules' whole Pāli and the
dictionary lists (`bd_vin.py dpd bhi`); each file passed `bd_vin.py checkfile`. 9–10 items, 5–6 flow steps and about
12 glossary words a guide; no compare tables; one `readings` entry (page 2 g10). The dictionary credit is already on
`site/credits.html`.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, each reading the whole Pāli of its rules; they
found no offence assigned to the wrong act, and narrowed wording; every change read by the lead):
- Page 2 g1–g5, about 20 changes: g1 Thullanandā only reports the man, the judges act (§678); the judges' exchange
  given as the text has it; “accāvadatha” kept in Pāli; the rule “lives as an ussayavādikā”; g2 “she tells (sā vā
  āroceti)” left open, vajjhā kept in Pāli; g3 the two violations of §688 with the text's own subjects, the
  non-offence for a companion gone away, left the order, died or gone over; g4 all five terms of §694, paṭivattā
  kept in Pāli; g5 “food from the hand of a yakkha, a peta, a paṇḍaka or an animal in human form” for “not a human
  man”, the offences named in the inShort.
- Page 2 g6–g10, 13 changes: g6 the condition “when one side is filled with desire (ekatoavassute)” added to §707
  and the four stages of §706 named in the inShort without a person; g7–g10 the saṅghādisesa falls “at the end of
  the announcement (kammavācāpariyosāne)”, not “when the third announcement ends”; g9 §723–724 two glosses made
  literal; g10 the Saṅgha's five grounds (§727), the definition's “for that reason too” (§730), and a `readings`
  entry saying that “saṅghena samanubhaṭṭhā” is taken with the bhikkhunīs she speaks to.
- Page 3 g1–g6, about 22 changes: g1 the forfeited bowl “is to be given” (dātabbo), not “given back”; a bracketed
  remark on what the text leaves out replaced by the single-bhikkhunī procedure as the text has it; the non-offences
  of §737 as one list, so that “before dawn” is not limited to three of them; “rebukes” without an object where the
  text has none (g2–g5); g3 “telling her to take back her own, takes it away”; g5 the lay follower says he will
  deposit a kahāpaṇa; g6 aññadatthika/aññuddisika worded one way, by the word-analysis (“for another purpose”).
- Page 3 g7–g12, about 30 changes: “to be put to use as it was given (yathādāne)” without a subject; “also asking
  themselves” (sayampi yācitvā has no object); the inShorts give the rule's own qualifiers; “a certain pūga’s
  pariveṇa-dwelling bhikkhunīs” (§768, 773: the genitive left open); g10 “for … Thullanandā’s pariveṇa”, “breaking
  up (undriyati)”; g11–g12 kambala and khoma kept in Pāli (“wrapped in a costly woollen / linen cloth”), “procured
  beyond the limit of four / two and a half kaṃsas”, “where one wishes to have a costly one procured” (subject not
  stated).
- The lead, after reading §704–708, §727, §743–744, §758–763 and the reviewers' doubts: three part names changed
  (and the guides' `titleEnglish` with them): page 2 g6 “Urging a bhikkhunī to take food from a man’s hand and eat
  it, since she herself is not filled with desire” (the rule's words are “avassuto vā anavassuto vā”; the old name
  said “such a man”), and its inShort to match; page 3 g7 and g9 made self-standing (they began “The same, …”). Page
  3 harmonised: the forfeiture formula keeps “ayye” in all twelve guides, upaneti is “puts to use” and āpadāsu “in
  emergencies (āpadāsu)” throughout.
- Left as readings, for the owner if he wishes: §678 “daṇḍāpesuṃ” as “had him punished” (it may mean fined) and the
  mahāmattas as “judges”; §680 “looks for a second”, “informs one / a second” (the text does not say of whom);
  §684, 686 kappa left in Pāli; §701 the definition of khādanīya read in the usual way; §735 “three sizes” of bowl
  (the text defines them by capacity); §745 “six kinds of robe-cloth”; §752, 757 “having shown the benefit”
  (ānisaṃsaṃ dassetvā); §787, 792 “from relatives; from those who have invited” (bare genitives); saññācika (the
  text does not settle whether the requisite itself was asked for or more was asked for besides); page 3's part
  names say “for one purpose” where the guides' items follow the word-analysis (“for another purpose”); a few
  glossary meanings are the dictionary's general sense (gāmantara, pakkhasaṅkanta, kaya, kathina, mahāmatta, aḍḍa).

**Checks.** `bd_vin.py check bhi` 0 problems (26 guides; 99 units pending under `guides_in_progress`); `check_site`
BAD 0 (20 pages); `plant_test --pages=bhi:2,bhi:3` 22 of 22 planted errors caught; Playwright, pages 2 and 3 at 1280
and 390 px with every guide opened (10 and 12 panels): no horizontal overflow; page 3's first guide looked at on a
phone.

**New source errors.** None logged. Noticed and not logged: §727 CST prints “thullanandā bhikkhunīsaṅghena
samanubhaṭṭhā” as one word (it may be “thullanandā bhikkhunī saṅghena”, as the rule's analysis in §730 has
“saṅghena samanubhaṭṭhā”; or the compound may be meant); §719 “saṅghādisessa” is already CST-004.

**For the owner.** Nothing to decide. The maps are still page 1's.

**Next.** `bhi`, step `guides`, part 2: pages 4–6 (30 guides); then pages 7–9, 10–11 (23), 12–15 (16); then the maps.

## 2026-12-08 — Bhikkhunīvibhaṅga: guides, part 2 (30 guides, pages 4–6)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Built.** 30 study guides, one per rule: page 4 (the Lasuṇavagga, §793–837), page 5 (the Andhakāravagga, §838–882)
and page 6 (the Naggavagga, §883–931), `data/breakdowns/bhi/4`–`6/g1`–`g10.json`, all `reviewed: true`; 56 of the
book's 125 guides are done. Drafted by four agents from `docs/GUIDE_BRIEF.md` against the reviewed guides of pages
2–3, each reading its rules' whole Pāli and the dictionary lists; each file passed `bd_vin.py checkfile`. 6–10
items, 5–6 flow steps and 8–14 glossary words a guide; no compare tables, no `readings`.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, each reading the whole Pāli of its rules; none
found an offence assigned to the wrong act; every change read by the lead):
- Page 4 g1–g7, 7 changes: g3 “The matter is told to the bhikkhunīs” (§802 names no subject), the glossary's
  sampadussati dropped (the dictionary's only sense, “corrupts”, misleads here); g5 glossary dhovana “washing” for
  dhovanā “(an instrument) for washing”; g6 “throws the drinking-water cup down on his head and gives him a blow
  with the fan” for “empties the water cup over his head and strikes him” (§815, three places), bhattavissagga
  dropped from the glossary.
- Page 4 g8–g10 and page 5 g1–g4, about 25 changes: g8 and g9 give §826/§830's third sentence alike and without a
  subject (“Ordered once, even much is thrown: a pācittiya”; g9 had supplied one in square brackets, g8's flow and
  inShort had left the sentence out); g9's inShort keeps §830's grading apart from §831's (“throws or has thrown”: a
  pācittiya under all three perceptions); g9 “after asking the owners and giving them notice (āpucchitvā
  apaloketvā)” for “getting their leave”; g10 “paṭipathaṃ gacchantī” by the dictionary's sense with the Pāli beside
  it, and an inShort rewritten to §836's own steps; pages 4–5, five occasions: “The Blessed One is staying at
  Sāvatthī, in the Jeta Grove.” as a sentence of its own (the drafts had placed the story in the Jeta Grove); 5 g2
  “only” removed (§842 does not say it); 5 g4 the dukkaṭa “for her who is leaving the range of sight or of hearing”
  (§852) was missing from the inShort, and its non-offences added.
- Page 5 g5–g10 and page 6 g1–g2, 15 changes: 5 g6 a supplied word in brackets removed (§861); 5 g7 inShort
  “bedding she has spread or had spread”; 5 g8 a sentence of comment removed and the inShort brought to §871's own
  word (aññathā, “otherwise”); 5 g9 Caṇḍakāḷī's oath in the indicative, as the Pāli has it for herself (§874),
  “the meaning (attha)”; 6 g1 “not clothed (anivatthā) or not covered (apārutā)” (the text names no lower or upper
  garment), “both aims will be gained”; 6 g2 appamāṇikāyo “not made to a measure”; pallaṅka's glossary meaning
  trimmed of “meditation posture”.
- Page 6 g3–g10, 13 changes: g6 and g9 “having shown a benefit, she prevents (nivāreti)” (no object in the text);
  g6 “at that time the family's house burns” (no sequence in §907); g7 and g10 “perceiving it as legitimate” for
  “knowing it to be”; g8 “able (paṭṭā) to give a Dhamma talk”; g9's inShort in §923's own terms with its no-offence
  case; g10 the act's wording of §926 given in full (“should be silent”, not “is silent”).
- The lead, after reading §799–800, §825–826, §831–832, §837, §852, §865–866, §916, §923 and the reviewers' doubts:
  three part names changed in `data/divisions/bhi.json` (and the guides' `titleEnglish` with them): page 4 g2
  “Having hair removed in the sambādha” (was “in the private parts”: §800 defines sambādha as both armpits and the
  muttakaraṇa); page 4 g8 “… over a wall (kuṭṭa) or an enclosing wall (pākāra)” (was “wall or fence”: §826 gives
  three kinds of each, of brick, stone and wood), and its rule item to match; page 5 g7 “Sitting or lying on bedding
  spread in a family's house at the wrong time without asking the owners” (was “Spreading bedding …”: the pācittiya
  falls on sitting or lying down, §866).
- Left as readings, for the owner if he wishes: §793 “one feather at a time” (or “a feather to each”); §804
  talaghātaka and §899 saṅghāṭicāra, whose glossary meanings are the dictionary's while the items give the rule's
  own definitions; §806 the present-tense question told in the past; §832 three non-offences (CST's punctuation
  would also allow two) and §853 two (could be one); §856, 861 pallaṅka left in Pāli (“cross-legged sitting
  position” or “couch”); §878 attha as “meaning” (or “benefit”); §916 “able (paṭṭā)” is our rendering (the
  dictionary list has no fitting sense), and the five kinds of “performers” are named by the dictionary's uncertain
  meanings; §922 “vācā bhinnā hoti” as “the words have been spoken”; §909 “pacchimaṃ” as “at the least”; the
  summary of page 4 (`src/bhi/vagga-4.json`) still says “three on the private parts”.

**Checks.** `bd_vin.py check bhi` 0 problems (56 guides; 69 units pending under `guides_in_progress`); `check_site`
BAD 0 (20 pages); `plant_test --pages=bhi:4,bhi:5,bhi:6` 33 of 33 planted errors caught; Playwright, pages 4, 5 and
6 at 1280 and 390 px with every guide opened (10 panels each): no horizontal overflow; page 5's first guide looked
at on a phone.

**New source errors** (all in `vin02m1`, each counted once in the file; shown on the pages as given):
CST-020 §848 “tiracchāgatamanussaviggahena” (§840, 844, 852 “tiracchānagata-”); CST-021 §875, the rule,
“pācittiyya”; CST-022 §869 “sakkacaṃ upaṭṭheti” (“sakkaccaṃ” twice in the same paragraph); CST-023 §913
“Dhammikonāma” as one word (§929 “Dhammiko nāma”); CST-024 §931 “anisaṃsaṃ” (§910, 915, 924 “ānisaṃsaṃ”).
Noticed and not logged: §795 “‘‘Khādissāmīti paṭiggaṇhā’’ti”, the closing quotation mark inside the verb (the same
form stands four times in the file); §810 two quotation marks missing or unpaired; §866 “vessakulaṃ suddakulaṃ” and
§832 “… chaḍḍeti sāmike …” without a comma; §828 “bhikkhunūpassayaṃ” beside §824 “bhikkhunupassayaṃ”.

**For the owner.** Nothing to decide. The maps are still page 1's.

**Next.** `bhi`, step `guides`, part 3: pages 7–9 (30 guides); then pages 10–11 (23), 12–15 (16); then the maps.

## 2026-12-08 — Bhikkhunīvibhaṅga: guides, part 3 (30 guides, pages 7–9)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Built.** 30 study guides, one per rule: page 7 (the Tuvaṭṭavagga, §932–976), page 8 (the Cittāgāravagga,
§977–1020) and page 9 (the Ārāmavagga, §1021–1066), `data/breakdowns/bhi/7`–`9/g1`–`g10.json`, all `reviewed: true`;
86 of the book's 125 guides are done. Drafted by four agents from `docs/GUIDE_BRIEF.md` against the reviewed guides
of pages 4–6, each reading its rules' whole Pāli and the dictionary lists; each file passed `bd_vin.py checkfile`.
Two drafting agents used the same file names in the shared scratch directory and one ran the other's script once;
the files' times show pages 9 g4–g10 were written last by their own agent's final script, and every file was then
read whole by a reviewer. Later runs should tell each agent to work in a private directory.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, each reading the whole Pāli of its rules; none
found an offence assigned to the wrong act; every change read by the lead):
- Page 7 g1–g7, 14 changes: g3 and g5 “able (paṭṭā) to give a Dhamma talk”; g3's mainIdea no longer says “because”
  (§941 only tells the order in which people attend); g4 and g7 “in emergencies (āpadāsu)”; g5 the quarrel-maker of
  §954 given with all five words (“quarrels, strife, disputes, talk and legal questions in the Saṅgha”), and the
  inShort's dukkaṭas “throwing out, or having thrown out” (§953); g6 the words to be said “with a householder and a
  householder’s son” (-pi … -pi, §956), the word-analysis's “That bhikkhunī” added, “for one who is not admonished,
  for one who gives it up”, “the bhikkhunīs who see and who hear”, “the offences (§958)”.
- Page 7 g8–g10 and page 8 g1–g5, 11 changes: 7 g10 and 8 g5 “the duty (dhura) is laid down”; 7 g10 glossary gimha
  dropped (“heat; warmth”); 8 g1 “go to see the picture gallery”; 8 g2 “A pallaṅka is one made with āharima vāḷa”
  (both words left in Pāli, neither in the glossary), āsandi and abhinisīdati dropped from the glossary; 8 g4's
  mainIdea neutral on whether the washing is for a householder (§992 does not repeat agārikassa); 8 g5's flow in
  §994's own terms and its inShort with §997's first line, which has no perception word.
- Page 8 g6–g10 and page 9 g1–g3, about 20 changes: 8 g6 “telling them to speak her praise” (an imperative); 8 g7
  “other menstruating bhikkhunīs”, pariyāya “turn”, and the inShort's triad completed (§1006); 8 g8 “the goods”,
  “the dwelling”, triad completed (§1011); 9 g1 “or they (te) tell”; 9 g2 “A senior (mahattarā) bhikkhunī”, “gave
  away our counsel (manta)”, “shows a fear (bhaya)”, paribhāsati dropped from the glossary (§1030 defines it as
  showing a fear; the dictionary has only “abuses”); 9 g2–g3 “who puts the meaning (attha) first”; 9 g3 “an act
  (kamma) is being done to her”, pādakaṭhalikā left in Pāli, “to speak up (pativattā)”, the mainIdea's dukkaṭas
  named as §1035 has them.
- Page 9 g4–g10, 7 changes: g4 the brahmin's words without a supplied “with what” and kept under “kathañhi nāma”
  (§1037); g5 the people's “let other bhikkhunīs come too” as said, and her thought added to the items (§1042); g6
  vibbhantā “gone back to lay life”; g8 “then” removed; g10 “there is both the man and the bhikkhunī”.
- The lead, after reading §952, §961, §965, §1008–1009, §1054 and the reviewers' doubts: “Rogues molest (dūsenti)” in
  7 g7 as in 7 g8 (both reviewers judged it the fairer; no object, as the Pāli); page 8 g8's part name changed in
  `data/divisions/bhi.json` to “Setting out wandering without handing over the dwelling” (was “her dwelling”: the
  rule has only āvasathaṃ), and the guide's wording with it; 9 g8 “the ayyas of the group of six (ayyā chabbaggiyā)
  come right here” (masculine: §1054 opens with the chabbaggiyā bhikkhū coming to exhort; “the ayyā” read as nuns).
- Left as readings, for the owner if he wishes: §941, 950, 999 paṭṭā “able” and “saññattibahulā viññattibahulā” as
  “persuading a lot and informing a lot” (or “asking a lot”); §963, 967 hatā “struck (down)” (or “killed”) and
  “kukkuṭasampāte gāme” as “where the villages are a cock’s flight apart”; §969 “haritāni tiṇāni ca” as “the green
  grass”; §973 āhundarikā; §977 “uyyāne cittāgāre” as “the picture gallery in the king’s garden”; §981 ārāma left in
  Pāli; §984 āharima vāḷa left in Pāli; §1001 nissaggiyena “with something let go”; §1015, 1019 bāhiraka's glossary
  meaning (“outsider; non-Buddhist”) beside the items' “outside”; §1028 bhaya “fear” (or “danger”); §1033 pativattā
  (not in the dictionary list); §1049 pakkhasaṅkanta's glossary meaning (“joined another religion”) beside the
  items' “gone over to another side”; §1050 pavāreti's glossary meaning (“celebrates the Pavāraṇa”) beside “invite”;
  §957 gahapatiputta's glossary meaning beside the rule's own definition; §952: the guide follows CST's printed
  main text (a pācittiya for “aññaṃ āṇāpeti”) and, as the rules require, says nothing of the edition's bracketed
  note there, which says the reading was corrected; the page shows the note as CST gives it.

**Checks.** `bd_vin.py check bhi` 0 problems (86 guides; 39 units pending under `guides_in_progress`); `check_site`
BAD 0 (20 pages); `plant_test --pages=bhi:7,bhi:8,bhi:9` 33 of 33 planted errors caught; Playwright, pages 7, 8 and
9 at 1280 and 390 px with every guide opened (10 panels each): no horizontal overflow; page 8's first guide looked
at on a phone.

**New source errors** (all in `vin02m1`, each counted once in the file; shown on the pages as given, not quoted in
the guides): CST-025 §966, the rule, “pācattiya”; CST-026 §980 “āpatti pacittiyassa”; CST-027 §957
“vivekaññevabhaginiyā” as one word (§956 and earlier in §957 two words). Noticed and not logged (quotation marks and
spacing only): §994 “‘ehāyye’, imaṃ adhikaraṇaṃ …” a stray closing mark; §1022 the question without a closing mark
and the answer without an opening one; §1033 an inner quotation in double marks, “bhagavā …pe…kathañhi”; §1052 a
closing mark without an opening one; §952 “idisesu” inside the edition's own bracketed note; §1022 a variant note
that repeats the text's reading.

**For the owner.** Nothing to decide. The maps are still page 1's.

**Next.** `bhi`, step `guides`, part 4: pages 10–11 (23 guides); then pages 12–15 (16); then the maps.

## 2026-12-08 — Bhikkhunīvibhaṅga: guides, part 4 (23 guides, pages 10–11)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Built.** 23 study guides, one per rule: page 10 (the Gabbhinīvagga, §1067–1118, `data/breakdowns/bhi/10/g1`–`g10.json`)
and page 11 (the Kumāribhūtavagga, §1119–1177, `11/g1`–`g13.json`), all `reviewed: true`; 109 of the book's 125
guides are done. Drafted by four agents from `docs/GUIDE_BRIEF.md` against the reviewed guides of pages 6 and 9,
each in a private scratch directory, each reading its rules' whole Pāli and the dictionary lists; the parallel rules
went to one agent each (the three on one who has not trained two years in the six rules: 10 g3, 10 g6, 11 g2; the
four on the Saṅgha's agreement: 10 g4, 10 g7, 11 g3, 11 g5). Each file passed `bd_vin.py checkfile`. 7–12 items, 6–8
flow steps and 13–15 glossary words a guide; no compare tables; one `readings` entry (page 10 g9).

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, grouped by page order so that each read the work
of two or three drafters, each reading the whole Pāli of its rules; none found an offence assigned to the wrong act;
every change read by the lead):
- Page 10 g1–g6, about 20 changes: “one who is āpannasattā / purisantaragatā is so called” (the direction of “nāma …
  vuccati”); g3, g4, g6 the ordination steps in one wording; g4 the kammavācā's full phrase restored (§1085), “Two
  years (dve vassāni): two years (saṃvaccharāni)”, a supplied subject (“the newly ordained”) removed from the flow
  (§1084 has only “Tā”); g6 the abstinences “the first and the last written out” (§1096); g5 glossary “… twelve
  years” without “old” (the text does not say what the twelve years count).
- Page 10 g7–g10 and page 11 g1–g2, about 25 changes: 10 g7 “one who is purisantaragatā is so called” for “one who
  has gone to a man”, the same supplied subject removed (§1101); 10 g8 and g10 the inShort no longer puts the
  word-analysis inside the quoted thought (§1109, 1117); 10 g10 “the husband seized” (aggahesi), a distance in
  kilometres dropped from the glossary; 10 g9 a `readings` entry: “vuṭṭhāpitaṃ pavattiniṃ” is word for word “the
  ordained pavattinī”, explained only as upasampāditaṃ, and the guide takes it as the pavattinī by whom the
  bhikkhunī was ordained; 11 g1 a supplied subject for “Tā” removed (§1119); kumāribhūtā's glossary meaning “young
  girl” (not “teenage”, in rules about twenty years).
- Page 11 g3–g8, 18 changes: the place sentence in the house form; g3 the supplied subject removed (§1130); g5
  byatta “experienced” throughout (it stood for two words); g7–g8 “then I will give you upasampadā
  (upasampādessāmi)”, “you will attend (upaṭṭhahissasi)”.
- Page 11 g9–g13, 8 changes: glossary meanings trimmed to the analysis (caṇḍī, kumārakasaṃsaṭṭha, janaka,
  anuvassaṃ); g10 “the one by whom she has been taken possession of (pariggahitā)”; a sentence moved to the item
  whose Pāli it is (g10, g12, g13).
- The lead, after the four reports and after reading §1084, §1111–1114 and §1159–1160: the reviewers had aligned the
  shared sentences in two directions, so one wording was applied to all 23 guides by script (98 strings), following
  the reviewed guide of page 2 g2: “she looks for a gaṇa, or a woman teacher (ācarinī), or a bowl, or a robe, or
  settles a boundary (sīmā)”, “At the ñatti”, “the preceptress (upajjhāyā)”, “the gaṇa and the woman teacher”,
  “valid act (dhammakamme)” / “an act that is not valid (adhammakamme)”, “whatever the perception”, “of fully
  twelve / twenty years”, “trained for two years in the six rules”, “should give upasampadā (upasampādeyya)”,
  “perceiving the years as complete (paripuṇṇasaññā)”, pāṇahara “life-taking”, “the laying down of the
  responsibility (dhura)”, “for one who is sick”, and the place as “… at Sāvatthī, in the Jeta Grove.” Three part
  names changed in `data/divisions/bhi.json` (and the guides' `titleEnglish`), to the rules' own words: page 10 g9
  “Not following the pavattinī for two years after being ordained” (was “Not attending on the preceptor …”: the
  rule has nānubandheyya; attending is the word-analysis's gloss); page 11 g8 “Promising ordination if a sikkhamānā
  follows her for two years and then not ordaining” (was “for two years’ attendance”); page 11 g9 “Ordaining a
  sikkhamānā who keeps company with men and youths, caṇḍī and sokāvāsā” (the rule names all four).
- Left as readings, for the owner if he wishes: the request “itthannāmā itthannāmāya ayyāya …” is “I, so-and-so,
  am the sikkhamānā of the ayyā so-and-so” in 10 g3, 10 g6, 11 g2 (§1077: two sentences) and “I, so-and-so, of the
  ayyā so-and-so, a sikkhamānā …” in 10 g4, 10 g7, 11 g3 (one sentence); “evamassa vacanīyo” is “and say” in the
  first three and “it is to be said” in the others; §1067 garubhārā “carrying a heavy burden”; §1072 sadutiyikā
  “has a companion”; §1081, 1098, 1127 kupitā “broken”; §1090–1104, 1136–1145 the twelve years (the text does not
  say of what); §1092, 1098, 1104 purisantaragatā left in Pāli; §1087 etc. “at the two kammavācā, dukkaṭas” given
  as the text has it though the act told has one announcement; §1124–1126 the allowance speaks of a maiden of
  eighteen years, the rule of twenty (said in 11 g2 without explanation); §1140 lajjinī “conscientious”; §1146
  “Enough for now, ayye, of your ordaining”; §1149 “pakatiyā … karontaṃ” “one who habitually acts from desire …”
  (no person named); §1159 whether one of the four qualities alone suffices; §1160 “enters upon grief”; §1166 the
  list of names kept as the Pāli has it (whether Khaṇḍadevī's son is Samuddadatta is not decided); §1167–1168
  pārivāsikachandadāna kept in Pāli with the analysis's “when the assembly has risen” (the glossary has the
  dictionary's “giving consent which has expired”); §1170, 1174 “upassayo na sammati” “the upassaya is not
  enough”; §1173, 1177 ekantarikaṃ “with one between”; the summary of page 11 (`src/bhi/vagga-11.json`) still
  says “two years’ attendance”.

**Checks.** `bd_vin.py check bhi` 0 problems (109 guides; 16 units pending under `guides_in_progress`); `check_site`
BAD 0 (20 pages); `plant_test --pages=bhi:10,bhi:11` 22 of 22 planted errors caught; Playwright, pages 10 and 11 at
1280 and 390 px with every guide opened (10 and 13 panels): no horizontal overflow; page 10's first guide looked at
on a phone.

**New source errors.** None. The two misprints the agents found in these pages are already logged (§1087
“dinnāhoti”, CST-018; §1101 “asammattaṃ”, CST-019). Noticed and not logged (punctuation and quotation marks only):
§1109 no full stop after “na aññaṃ āṇāpeyya” (§1117 has it); §1113 the thought without quotation marks; §1077,
1095, 1101, 1130, 1140 the request with a closing mark and no opening one; §1096, 1125 “evaṃ vadehīti” without
marks; §1124 “Evañca pana bhikkhave” without commas; §1146 the opening mark before the name; §1154 an inner
quotation without marks; “kumāribhūtaṃ” with a short i in the text beside the heading “Kumārībhūtavaggo”.

**For the owner.** Nothing to decide. One thing to know: `data/source_errors/cst.json` holds some misprints twice
(CST-009 = 020, 010 = 022, 011 = 021, 012 = 025, 013 = 023, 014 = 024, 015 = 027, 017 = 026: found once by the
hand-written parts' runs and again by the guides' runs); they should be merged before the list is reported. This
run did not change them. The maps are still page 1's.

**Next.** `bhi`, step `guides`, part 5: pages 12–15 (16 guides); then the maps.

## 2026-12-08 — Bhikkhunīvibhaṅga: guides, part 5 (16 guides, pages 12–15; every page now has its guides)

**Sources.** tipitaka-xml 6e7f625, tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change.

**Built.** 16 study guides: page 12 (the Chattupāhanavagga, §1178–1227, `data/breakdowns/bhi/12/g1`–`g11.json`, one
per CST rule heading; g8 under the one heading of the eighth, ninth and tenth rules), page 13 (the Pāṭidesanīyakaṇḍa,
§1228–1239, `13/g1`, `g2`; g2 under CST's one heading over the other seven rules), page 14 (the Sekhiyakaṇḍa,
§1240–1241, `14/g1`, `g2`, one per numbered paragraph, titled by CST's vagga headings) and page 15 (the
Adhikaraṇasamathā, §1242, `15/g.json`, titled by the page's CST heading), all `reviewed: true`. **All 125 guides of
the book are done**; `BOOKS['bhi']['guides_in_progress']` removed, so `bd_vin.py check` now fails a unit without a
guide. Drafted by three agents from `docs/GUIDE_BRIEF.md` against the reviewed guides of pages 8, 9 and 11, each in a
private scratch directory, each reading its units' whole Pāli and the dictionary lists (parallel rules to one agent:
12 g5–g6, g7–g8, g9–g10; 13 g1–g2). Each file passed `bd_vin.py checkfile`. No compare tables, no `readings`.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, grouped across the drafters, each reading the
whole Pāli of its units; none found an offence assigned to the wrong act; every change read by the lead):
- Page 12 g1–g4, 5 changes: g1 §1181 “circle-bound (maṇḍalabaddha), rib-bound (salākabaddha)” (was “bound to the
  circular rim, bound to the ribs”); §1183 “in the ārāma, in the vicinity of the ārāma” (no “or” in the Pāli) and the
  inShort's exceptions kept apart; g3 one `pali` value was the Blessed One's rebuke beside the bhikkhunīs' complaint
  (now the complaint's own words, §1190); glossary chinna trimmed.
- Page 12 g5–g8, 13 changes: g6 the glossary's gandhavāsitaka replaced by vāsita “scented; perfumed”, and the
  inShort gives §1204's definition as a definition; g7–g8 “have rubbing / massaging done by” for the causatives,
  which name no object (was “have themselves / herself rubbed”), the rule's word parimaddāpeti given with its gloss
  sambāhāpeti; g8 §1210 “After the first and after the second the text marks an abridgement” (the clause is written
  out for all three).
- Page 12 g9–g11 and page 13 g1, 9 changes: 12 g9 “without having asked leave (anapaloketvā)”; g10 anodissa's
  meaning trimmed; g11 the saṅkaccika's definition in the text's two clauses, the mainIdea says the text assigns the
  pācittiya at the enclosure or the upacāra (it does not define “entered”), “on a road”; 13 g1 “from those who have
  invited … with her own means” (as page 3 g11–g12).
- Page 13 g2, pages 14–15, about 20 changes: 13 g2's shared sentences aligned to g1, tela “oil”, the milk sentence
  as §1237's one sentence; 14 g1 “letting it hang down” (the Pāli names no object), three remarks on the wording
  deleted (“The sentence gives no number”, “The Pāli does not name the garment”, an inference from “saṃkhittaṃ”),
  the glossary's parimaṇḍalaṃ (the indeclinable); 14 g2's inShort no longer lists two of the four stock persons; 15 g
  four grammatical remarks deleted and four glossary meanings trimmed.
- The lead, after the four reports and after reading §1210–1213, §1236 and §1242: the round brackets in §1211 and
  §1236 (“(sikkhamānāya…pe… sāmaṇeriyā…pe…)”, “(telaṃ…pe… … khīraṃ…pe…)”) carry no sigla and are the edition's own
  abridgement of the rule, so the guides say “in short” there and nothing of brackets; 13 g2 took g1's “from those
  who have invited … with her own means”; assatiyā is “through not remembering (assatiyā)” on pages 12 and 14 alike
  (14 g1, g2 had “when not mindful”); 15 g “it is to be dealt with by admission”, as the page's lede; 12 g6 the
  glossary's vāsitaka removed (the dictionary has only the noun “perfumed powder”, the rule's analysis uses it of the
  ground sesame); **two part names changed** in `data/divisions/bhi.json` (and the guides' `titleEnglish`): page 12
  g7 “Having rubbing or massaging done by a bhikkhunī”, g8 “Having rubbing or massaging done by a sikkhamānā, a
  sāmaṇerī or a householder woman” (were “Having herself rubbed or massaged by …”: the rules name no object).
- Left as readings, for the owner if he wishes: §1178 dhāreti “use” (of sunshade and sandals); §1181 whether
  maṇḍalabaddhaṃ, salākabaddhaṃ describe the leaf sunshade alone; §1187 the six vehicles left in Pāli; §1190
  “vissaro me bhavissati” “there will be an outcry for me”, “Tassā rathikāya suttake chinne vippakiriyiṃsu” without
  “her” or a named subject; §1192, 1196 kaṭūpaga and the five “-ūpago” words “what goes on the hip …”; §1200 vaṇṇaka
  “colouring” (the glossary has the dictionary's “make-up …”); §1205 pakatipiññāka “ordinary ground sesame”; §1208,
  1212 “rubbing” for ummaddāpeti and “massaging” for parimaddāpeti; §1212 gihinī “householder woman”; §1221
  suttanta, vinaya, abhidhamma left in Pāli (abhidhamma not in the glossary); §1223 “yattha katthaci” “on anything
  whatever”; §1224 “sundarā ayyāya thanudarā”; §1229 “whether it is bearable” for the two questions; §1237 “Maccho
  nāma odako vuccati” “what is of the water is so called”, madhukatela “madhuka oil”; §1240 “the circle of the navel
  and the circle of the knees”; §1241 “thale kato udakaṃ ottharati” “it is done on dry land and spreads over into
  the water”; §1242 the glossary keeps the dictionary's meanings of the seven names (amūḷhavinaya “verdict of past
  insanity”, yebhuyyasikā “majority vote”, tassapāpiyasikā “verdict of aggravated misconduct”), which say more than
  the text, which only names them, and differ in wording from the page's lede; the items number the seven “First …
  Seventh” in the text's order; the page-12 summary (`src/bhi/vagga-12.json`) still says “being massaged”.

**Checks.** `bd_vin.py check bhi` 0 problems (125 guides, none pending); `check_site` BAD 0 (20 pages);
`plant_test --pages=bhi:12,bhi:13,bhi:14,bhi:15` 39 of 39 planted errors caught; Playwright, pages 12–15 at 1280 and
390 px with every guide opened (11, 2, 2 and 1 panels): no horizontal overflow; page 15's guide looked at on a phone.
The credits page already has its dictionary section.

**New source errors.** None. Noticed and not logged (punctuation, spacing and quotation marks only): §1184, 1190
“appicchā…pe. … tā” (a full stop inside the mark); §1190 “dhāretī’’ti” a closing mark without an opening one; §1194 a
space before “…pe…”; §1210 the bhikkhunīs' complaint without marks; §1228 “chabbaggiyā, bhikkhuniyo” a comma; §1229,
1235 double marks inside double marks; §1230 no comma before “taṃ paṭidesemī”; §1234 “evañca pana bhikkhave” without
a comma; §1236 “bhuñjeyya , paṭidesetabbaṃ” a space before the comma; §1238 “Gilānā gilānasaññā anāpatti” without a
comma. Spellings left unjudged: §1197 “ābādhapaccayā” beside §1193's “ābādhappaccayā” (both are dictionary forms);
§1240 the singular participle “olambentī” with the plural “bhikkhuniyo … nivāsenti”.

**For the owner.** Nothing to decide. The maps are still page 1's; the next run builds the book's maps, after which
the Bhikkhunīvibhaṅga is finished and can be merged into `main`.

**Next.** `bhi`, step `maps` (extend `tools/maps_bhi.py` to all 15 pages; port the mind map).

## 2026-12-08 — Bhikkhunīvibhaṅga: the maps (master map for all 15 pages, the mind map ported); the book is finished

**Sources.** tipitaka-xml a397b37 (it has moved on from 6e7f625; the newest commit is in an Abhidhamma file),
tipitaka.lk 8961e64 (unchanged). The data of all 15 pages regenerated: no change (`git status` clean), and
`check_site` re-copied every quote: none changed.

**Built.**
- **Master map** (`site/bhi/master-map.html`, `tools/maps_bhi.py`, rewritten for the whole book). Seven tables, all
  computed from the page data, every stated count asserted (`EXPECT`): the fifteen pages (chapter, §, units, words,
  the first closing line); what the seven recitation formulas count (8, 17, 30, 166, 8, none stated, 7) beside the
  rule headings set out (4, 10, 12, 94, 2, none, none), each formula found again in the book's closing summary on
  page 15, with links to the five page notes on those numbers; the 94 Pācittiya headings cover 96 rules (the
  headings' numbers run to 10 in seven vaggas and 13 in two); of page 2's ten units six have “paṭhamāpattikaṃ
  dhammaṃ āpannā” and four “yāvatatiyakaṃ dhammaṃ āpannā”; the 125 units one by one (CST heading, the guide's
  English name linked to the guide, §, words, the offence classes assigned in the words “āpatti …ssa”, the names in
  the occasion); who the occasions name (seven names searched by stem in each unit's text before its first
  “sikkhāpadaṃ uddisantu”: Thullanandā 39 units, the chabbaggiyā bhikkhuniyo 20, Caṇḍakāḷī 9, Bhaddā Kāpilānī 7,
  Sundarīnandā 5, Pasenadi 4, Sāḷha 2; 52 of the 124 occasions have none; every word form a stem finds is asserted,
  `FORMS`); where the occasions are set (Sāvatthī 117, Rājagaha 4, Kapilavatthu 2, Vesālī 1); the seven units whose
  rule is handed down more than once (§687 four times, §1021 three, §1178, 1184, 1228, 1234, 1241 twice; the
  wordings asserted to differ); the parts of a unit, each counted by its own words. The page-1 map's hand-chosen
  “Occasion” and “Simile” columns are gone (they could not be carried through 125 units without reading by hand).
- **Mind map** (`site/bhi/mind-map.html`), ported from the Khuddaka site (`tools/gen_maps.py` `mind`,
  `tools/assets/mindmap_base.html`): a branch per page (15), a leaf per study guide (125) named by its CST heading
  without the number, with the guide's English name and § range, opening the guide; full-screen view with zoom; the
  same content as an outline. **No cross-links**: on pages 3–12 the headings are bare ordinals that begin again on
  each page (asserted), so lines between leaves of the same heading would say nothing; the cross-link controls are
  hidden. `mind-map.html` added to `gen_maps.MAPS` and to the book's `maps` (so every page's site bar now has it;
  all 15 pages and the contents page rebuilt for that). The mind map is written only when every page has its guides.
- `tools/mx_fullscreen.py` copied as AUTOPILOT.md names it; no map uses it yet (the Khuddaka site's master maps do
  not use it either): the master map's wide tables scroll sideways on a phone instead.
- **Map of the notes** regenerated for all 15 pages (55 close, 1 reading; its text is unchanged).

**Hand-read, and asserted in `tools/maps_bhi.py`.** The numerals' values (`NUM`); the seven names and their forms
(a first version labelled them “the bhikkhunī …”: reading the hits showed §656 names Thullanandā only in a list of
four sisters, §793 has Sundarīnandā as a daughter in the story of the past, §1158 Caṇḍakāḷī as a sikkhamānā, so the
labels are the bare names and the note says these three); names are searched in lower case, since a name may open a
sentence (“Bhaddā”, “Sāḷhopi”); a first count of the saṅghādisesas' two kinds, taken from CST's bold runs, was
wrong (the bold is broken into runs) and was redone on the plain text (6 and 4).

**Independent review** (a fresh agent; it recounted everything from `data/bhi/` with its own scripts and read the
name hits and the seven re-given rules; no number, §, heading, name list or leaf was wrong). Its points, all read
and applied by the lead:
- “Every unit opens with the sentence ‘Tena samayena …’” was false as worded: five units (§678, 733, 793, 1228,
  1240) open with the chapter's “Ime kho panāyyāyo …” first → “has the sentence once, at the head of its occasion
  (in five units after the chapter's opening line)”, asserted.
- “Where the two columns differ, the page's notes say what the commentary makes of it” → narrowed: the first four
  chapters' notes say how the commentary reaches the number; page 13's says what the commentary says of the eight.
- “repeats all seven formulas” → “names all seven again in short … after the nidāna, with the same numbers”.
- “the names found in two units or more among those searched for” → “our choice among the names searched for”,
  naming Nandā and Nandavatī (two lists, §656 and §793) as left out.
- “given again, each time in other words” → “each time with words added or changed”.
- “what was read by hand is said to be so” → “The values of the Pāli numerals, the choice of names and the English
  are ours.”
- Mind-map note: bare ordinal headings only on pages 3–12; “as the edition gives it but without its number”.
- A clause added that the Nissaggiya rules, which say “nissaggiyaṃ pācittiyaṃ”, show no pācittiya in the offences
  column; “94 headings cover ninety-six rules”; three row labels of the parts table made plainer; the gloss of the
  saṅghādisesas' two kinds (“at once, on the first act” / “on the third admonition”).
- The empty cross-links section and buttons: hidden (`[hidden]{display:none!important}`).

**Checks.** `gen_maps.py bhi` runs with every assertion; `check_site` BAD 0 (21 pages); `plant_test
--pages=bhi:1,bhi:12` 22 of 22 planted errors caught; Playwright at 1280 and 390 px: the three maps and the contents
page without horizontal overflow, no script errors (only the web fonts, which the sandbox cannot fetch), the mind
map with 15 branches, 125 leaves and 125 outline entries, its full-screen view opened, zoomed and closed at both
widths; the master map's tables looked at on a phone.

**New source errors.** None. Noticed and not logged: page 10's closing line “Gabbhinivaggo sattamo.” with a short
i under the heading “Gabbhinīvaggo” (the commentary spells it short as well).

**For the owner.** **The Bhikkhunīvibhaṅga is finished** (15 pages, 125 study guides, three maps): `autopilot` can
be merged into `main` when you want it published. Still open from earlier runs: `data/source_errors/cst.json`
holds eight misprints twice (log of guides part 4), to be merged before reporting; CST-001–027 and TLK-001–003 are
waiting. The master map no longer has page 1's “Occasion” and “Simile” columns; say if you want them back for the
four pārājikas.

**Next.** `pct` (the bhikkhus' part of the Pācittiyapāḷi, 12 pages), step `text-setup`.

## 2026-12-08 — Pācittiyapāḷi, the bhikkhus' part (`pct`): text setup (all 12 pages read by the tools; nothing published)

**Sources.** tipitaka-xml a397b37, tipitaka.lk 8961e64 (unchanged since the last run). The data of the
Bhikkhunīvibhaṅga's 15 pages regenerated before and after every change to the readers: no change (`git status` shows
no data file). The book heading "Pācittiyapāḷi" stands in `vin02m1` (`<head rend="book">`), four chapter headings
after it, "5. Pācittiyakaṇḍaṃ", "6. Pāṭidesanīyakaṇḍaṃ", "7. Sekhiyakaṇḍaṃ", "8. Adhikaraṇasamathā", §1–655, then
the Namo line and the second book heading "Bhikkhunīvibhaṅgo". In Buddha Jayanthi the book's own heading is
"භික්ඛුවිභඞ්ගො" (level 4, the first of that level in `vp-pct.json`; `bjt_start` (4, 0)).

**What the sources give, and how the tools now read it.**
- CST. The Pācittiyakaṇḍa's nine vaggas are titles with the rules as subheads (pages 1–9, `plan` ('title', 1, j)),
  as in the Bhikkhunīvibhaṅga; **new**: each vagga closes with its closing line, the centred line "Tassuddānaṃ –" and
  a summary verse (verse lines), so a vagga page may end with a verse line (`cst_vin._units`, `UDDANA`); page 9's
  closing block also has the recitation formula, "Khuddakaṃ samattaṃ." and "Pācittiyakaṇḍaṃ niṭṭhitaṃ.". The
  Pāṭidesanīyakaṇḍa (page 10) gives its four rules as titles, not subheads (read as rule headings without a change).
  The Sekhiyakaṇḍa (page 11) is 79 numbered paragraphs, §576–654, under seven vagga titles, which are the headings
  of the units they stand before (as on the bhikkhunīs' page 14); a rule has no heading of its own, only its closing
  line "Paṭhamasikkhāpadaṃ niṭṭhitaṃ." (75 such closing lines, counted; four rules are two paragraphs each,
  §612–613, 633–634, 646–647, 653–654: 79 paragraphs); the vaggas' own closing lines stay in the text. The Adhikaraṇasamathā (page 12) is
  one paragraph, §655; its closing block has the recitation formula, "Adhikaraṇasamathā niṭṭhitā.", the summary of
  the whole recitation and "Mahāvibhaṅgo niṭṭhito.". `book_lines` now leaves out the Namo line that opens the next
  book of the file. A bold run that holds only a space (§420, "yathā<hi rend="bold"> </hi>yeme") is a space of the
  text (the checker's count of bold runs found it; not logged as an error, as §691's broken run was not).
- Buddha Jayanthi (`vp-pct.json`, `vp-pct-1-1-5.json`, `vp-pct-1-2.json`; 2,436 entry pairs). Three headings of
  level 3 only: the Pācittiya-, Pāṭidesanīya- and Sekhiyakaṇḍa. **The Adhikaraṇasamathā has no heading**: it follows
  the Sekhiya's closing line "සෙඛියා." under the same heading, so `bjt_plan` takes a third member (`{'upto':
  'සෙඛියා.', 'inner': True}` for page 11, `{'after': 'සෙඛියා.'}` for page 12; `bjt_vin.cut`, and the same cut made
  afresh in `check_site.bjt_expected`). The Pācittiya's vagga headings carry no number ("මුසාවාදවග්ගො") and are
  taken by their place; two are named otherwise than CST's (vagga 3 "භික්ඛුනොවාද වග්ගො" for Ovādavaggo, vagga 9
  "රාජවග්ගො" for Ratanavaggo, which CST gives as a variant in its closing line): the page titles are CST's. The
  kaṇḍa's opening line ("ඉමෙ ඛො පනායස්මන්තො ද්වෙනවුති පාචිත්තියා ධම්මා උද්දෙසං ආගච්ඡන්ති.") stands **before** the
  first vagga's and rule's heading in the Pācittiya, Pāṭidesanīya and Sekhiya, where CST has it after the first
  rule's heading: it opens the first row's Sinhala pane, above the rule's heading, as Buddha Jayanthi has it
  (`bjt_vin` `OPENING`; `align_vin.prose_align` lets such units open the first group). In the Sekhiyakaṇḍa the
  vagga headings (level 2) are the headings of the units they stand before, and **the headings of level 1 stand
  after each rule's text and are its closing line** ("පඨමසික්ඛාපදං." / "ප්‍රථම ශික්ෂාපද යි."): they are shown as
  centred lines of the text, as CST's closing lines are (`inner`). Each vagga of the Pācittiya ends with its closing
  line and summary verse, as CST's does; page 9 has a "වග්ගුද්දානං" as well, page 10 a summary verse, page 11 two
  (CST has none on pages 10 and 11): shown in the closing blocks as given. **The rule headings are one to one with
  CST's on every page** (10 × 7, 12, 10; 4; the Sekhiya's 7 vagga headings), and on page 11 every row's Buddha
  Jayanthi units end with the closing heading of the rule CST closes there (79 of 79 rows, checked by script).
  The Sinhala of the whole book has no footnote.
- `check_site`: `cst_chapter` ends a book's last chapter before the next book's heading in the same file;
  `bjt_expected` reads the opening line before the first vagga heading as the first vagga's, the Sekhiya's inner
  headings and the cut. `vin_text.comm_head` and `comm_part` read the commentary of all 12 pages (below).
  `add_sources_vin.COMM_BOOK`: "Bhikkhuvibhaṅgavaṇṇanā" (the commentary's own closing line).
- `books.py`: `plan`, `bjt_plan`, `bjt_start` of `pct` (nothing in `built`). The home page now lists the book's
  twelve page names, unlinked, under "to come" (CST's names, by script).

**Words of Pāli per page** (CST, the rows only, variant notes left out; 45,567 in all, against the survey's 45,855,
which counted headings and closing lines too): 1 Musāvādavagga 8,719 (§1–88) · 2 Bhūtagāmavagga 3,518 (§89–143) ·
3 Ovādavagga 4,211 (§144–202) · 4 Bhojanavagga 4,505 (§203–268) · 5 Acelakavagga 3,816 (§269–325) · 6 Surāpānavagga
3,113 (§326–381) · 7 Sappāṇakavagga 3,946 (§382–432) · 8 Sahadhammikavagga 3,226 (§433–493) · 9 Ratanavagga 3,675
(§494–551) · 10 Pāṭidesanīyakaṇḍa 2,007 (§552–575) · 11 Sekhiyakaṇḍa 4,808 (§576–654) · 12 Adhikaraṇasamathā 23
(§655). **Page 1 is above 8,000 words and counts as two**, so the text runs take pages 1–5, 6–11, 12.

**Trial build of all 12 pages (not committed; the flagged rows passed unread only for the trial).** `check_site`
BAD 0 (34 pages; a first run gave BAD 1, the space-only bold run of §420, see above). `plant_test` on trial pages 1,
8, 9, 10, 11 and 12: 62 of 62 planted errors caught (the footnote plant skipped on all; four more with no place on
page 12's one row). Playwright, pages 1, 8, 9, 10, 11, 12 and the contents page at 1280 and 390 px: no horizontal
overflow; pages 1 and 11 looked at. Afterwards the trial files were removed and the committed site rebuilt:
`git status` shows the tools, the source-error log and the home page only; `check_site` BAD 0 (21 pages),
`plant_test --pages=bhi:1,bhi:4,bhi:14,bhi:15` 39 of 39, `add_sources_vin.py --check` exact, `bd_vin.py check` 0
problems, `gen_maps.py bhi` with every assertion, the Bhikkhunīvibhaṅga's commentary labels unchanged (compared
before and after for six pages).

**The aligner's flags, to be read in both Pāli texts in the text runs** (`python3 tools/align_view.py pct <n> --bjt=…`).
Far fewer than in the Bhikkhunīvibhaṅga: Buddha Jayanthi writes the frame out here in the Pācittiyas.
- Rows the aligner made of two CST paragraphs (not flagged by likeness, but each must be read; a `bjt_split` or a
  `bjt_join` is likely): page 1 §2–3, §36–37; page 2 §98–99, §104–105; page 6 §331–332, §335–336, §340–341,
  §345–346; page 9 §495–496.
- Flagged: page 1 §1 (0.79), §7 (0.19), §9 (ending 0.45), §67 (ending 0.2), §68 (opening), §77 (0.74); page 2 §90
  (0.0: a one-line rule, likely a centred entry as on the bhikkhunīs' page 4), §143 (0.79); page 3 §189 (0.74,
  ending 0.55), §190 (0.5); page 4 §218 (ending 0.25), §219 (opening 0.5); page 5 §319 (0.73), §320 (0.55); page 6
  §327 (0.0), §333 (0.56), §334 (0.76), §375 (0.61, opening 0.23); page 7 §391 (0.78), §422 (0.71); page 8 §478
  (0.79), §491 (ending 0.55), §492 (0.79, opening 0.47). Pages 9, 10 and 12: nothing flagged (lowest likeness 0.84,
  0.89, 1.0).
- Page 11 (Sekhiya): 52 rows flagged at the opening only (§587–595, 597–605, 607–612, 614–616, 618–624, 629, 630,
  633, 635, 636, 639–646, 648–652) and §625, 626, 628, 637 (0.77–0.79, opening 0.2). Buddha Jayanthi has
  "සාවත්ථිනිදානං" 56 times on the page (counted), where CST writes the frame out (seen at 8. 7. 11.–14.); each
  row still has to be read.

**Commentary** (`python3 tools/vin_text.py comm pct <n>`): the Pācittiya-aṭṭhakathā's chapter headings are the
mūla's, but "8. Sattādhikaraṇasamathā". Pages 1–10 are read as the Bhikkhunīvibhaṅga's (labels the mūla's paragraph
numbers; 36, 37, 28, 37, 23, 21, 20, 22, 21, 12 labels with 'intro' and 'end'); page 3's first label is "141-144"
(the commentary's own range; the page begins at §144); page 5 has comment under 8 rule headings for 10 rules; the
commentary calls vagga 2 "Senāsanavagga", vagga 3 "Bhikkhunivagga" and vagga 9 "Rājavagga" in its first sentences.
Pages 11 and 12 take the parts `maha_part` already read for the bhikkhunīs' pages 14 and 15, here under their plain
labels ('intro', '576' … '653', 'end'; '655'), cited "Samantapāsādikā, Bhikkhuvibhaṅgavaṇṇanā, Sekhiyakaṇḍa,
Parimaṇḍalavaggavaṇṇanā §576".

**New source errors** (logged, not fixed, not reported): CST-028 (the Bhojanavagga's summary verse: both lines
marked gatha1), CST-029 (the Sappāṇakavagga's: gatha1, gatha1, gathalast), CST-030 ("sikkhākaraṇīyā" as one word in
§618 and §639, against 78 "sikkhā karaṇīyā"), CST-031 (eleven non-offence clauses of the Sekhiyas marked as centred
lines, eight of them broken in two paragraphs, "… ummattakassa," / "Ādikammikassāti."). All are shown as given.

**Readings taken (logged, as `AUTOPILOT.md` asks).** The Sekhiya's level-1 headings in Buddha Jayanthi are shown as
closing lines, not as rule headings, since they stand after each rule and say "is the first training rule" in the
Sinhala. The kaṇḍa's opening line keeps Buddha Jayanthi's place (before the rule's heading) in the Sinhala pane and
CST's (after it) in the Pāli pane. The book's folder name and short name stay `pct` / "Pācittiya", its title CST's
"Pācittiyapāḷi", as `books.py` had them.

**For the owner.** Nothing to decide and nothing new on the site but the home page's list of the twelve page names.
The Bhikkhunīvibhaṅga is still waiting on `autopilot` for your merge into `main`.

**Next.** `pct`, step `text`, part 1: pages 1–5 (page 1 counts as two).

## 2026-12-08 — Pācittiyapāḷi (`pct`): text, part 1 (pages 1–5, the Musāvāda- to Acelakavagga, §1–325)

**Sources.** tipitaka-xml and tipitaka.lk 8961e64, unchanged; the Bhikkhunīvibhaṅga's data regenerated at the start:
no change.

**Built.** `site/pct/vagga-1.html` … `vagga-5.html` (Musāvāda-, Bhūtagāma-, Ovāda-, Bhojana-, Acelakavagga; 88, 55,
59, 66, 57 CST paragraphs in 87, 55, 58, 65, 56 rows; 306, 143, 231, 181, 148 Buddha Jayanthi units), the book's
contents page, the home page's links. The ledes are the computed ones until the hand-written parts.

**Read by hand in both Pāli texts** (every row the aligner flagged and every row it made of two CST paragraphs,
unit by unit; all recorded in `tools/tr_spec.py`):
- Page 1. §1 (0.79): CST gives the reproof's end in short, Buddha Jayanthi writes out the ten reasons. §2–3 and
  §36–37: the one-line rule is Buddha Jayanthi's centred entry, each paragraph now a row of its own (`bjt_split`).
  §7–8: the aligner had left Buddha Jayanthi's entry "Tīhākārehi diṭṭhaṃ sutaṃ meti -pe- …" at the end of §7's row;
  it is §8's first paragraph (`bjt_shift` {'8': -1}); §8 is then four entries for four paragraphs (1.0), and §7
  (0.24) is CST's one abbreviated sentence against two entries that write it out. §9 (ending 0.45): Buddha Jayanthi
  writes out more, lacks one of CST's six statements and ends with the three stages again. **§67–68 one row**
  (`bjt_join`, a note on the row): Buddha Jayanthi's paragraph 8 holds §67's last sentence and §68's first three.
  §77 (0.74): a short non-offence clause; the closing line without "niṭṭhitaṃ".
- Page 2. §90 (0.0): the rule alone, a centred entry (not measured), the same words. §98–99, §104–105: the rule a
  centred entry, each paragraph its own row (`bjt_split`). §143 (0.79): a short non-offence clause and closing line.
- Page 3. **§189–190 one row** (`bjt_join`, note): a Buddha Jayanthi entry holds §189's last paragraph and §190's
  first.
- Page 4. **§218–219 one row** (`bjt_join`, note): a Buddha Jayanthi entry holds §218's last paragraph and all of
  §219.
- Page 5. **§319–320 one row** (`bjt_join`, note): a Buddha Jayanthi entry holds §319's last line and §320's first
  paragraph.
The words quoted in the four notes were searched in `cstall/vin02m1.txt` by script (each found).

**Checked.** `check_site` BAD 0 (27 pages). `plant_test --pages=pct:1,pct:3,pct:5`: 33 of 33 planted errors caught
(the footnote plant has no place: the book's Sinhala has no footnote). Playwright at 1280 and 390 px, pages 1–5,
the book's contents page and the home page: no horizontal overflow; page 1's joined row §67–68 looked at in both
widths.

**New source errors** (logged, not fixed, not reported): CST-032 (§191 "ādikammissāti" for "ādikammikassāti"),
CST-033 (§5: "‘‘musā mayā bhaṇitanti" without its closing quotation mark), TLK-004 (Buddha Jayanthi's Pāli has
"ආදිකම්මිස්සාති" at the same place as CST-032; not shown on the page).

**For the owner.** Nothing to decide. The Bhikkhunīvibhaṅga is still waiting on `autopilot` for your merge into
`main`; these five pages have only computed ledes so far.

**Next.** `pct`, step `text`, part 2: pages 6–11 (the flags and the rows of two paragraphs are listed in the setup
entry above: page 6 §327, 331–336, 340–341, 345–346, 375; page 7 §391, 422; page 8 §478, 491, 492; page 9 §495–496;
page 11's 56 rows), then page 12.

## 2026-12-08 — Pācittiyapāḷi (`pct`): text, part 2 (pages 6–11, the Surāpāna- to Ratanavagga, the Pāṭidesanīya- and Sekhiyakaṇḍa, §326–654)

**Sources.** tipitaka-xml, tipitaka.lk 8961e64 and pitaka.lk-archive 59271ad, unchanged; the built pages' data
(bhi 1–15, pct 1–5) regenerated at the start: no change.

**Built.** `site/pct/vagga-6.html` … `vagga-11.html` (56, 51, 61, 58, 24, 79 CST paragraphs in 55, 51, 60, 57, 24, 79
rows; 159, 126, 152, 148, 83, 412 Buddha Jayanthi units), the contents page and the home page's links. Computed ledes
until the hand-written parts. Page 12 (the Adhikaraṇasamathā, 23 words) is left for the next run: this run took six
pages, the most a text run takes.

**Read by hand in both Pāli texts** (every row the aligner flagged and every row of two CST paragraphs; recorded in
`tools/tr_spec.py`):
- Page 6. §327 (0.0): the rule alone, a centred entry, the same words. §331–332, §335–336, §340–341, §345–346: the
  one-line rule is Buddha Jayanthi's centred entry, so each paragraph has its own row (`bjt_split`). §333 (0.56): CST's
  six sentences “kāyena kāyapaṭibaddhaṃ … nissaggiyena nissaggiyaṃ …” stand only in Buddha Jayanthi's footnote (as of
  the Burmese edition): **a note on the row** (`cst`), as the bhikkhunīs' §1040. §334: non-offence clause, closing
  line without “niṭṭhitaṃ”. **§374–375 one row** (`bjt_join`, note): Buddha Jayanthi's unit 138 holds §374's last
  sentence and §375's three perceptions.
- Page 7. §391: CST's first non-offence case “‘sappāṇaka’nti ajānanto” only in Buddha Jayanthi's footnote: **a note on
  the row**. §422: Buddha Jayanthi adds “ādikammikassāti” (its footnote says the word is not in the Burmese edition);
  no note (as the bhikkhunīs' §726).
- Page 8. §478: a short non-offence clause. **§491–492 one row** (`bjt_join`, note): Buddha Jayanthi's unit 149 holds
  §491's last line and §492's three perceptions.
- Page 9. **§495–496 one row** (`bjt_join`, note; the aligner had already put them together): Buddha Jayanthi's
  paragraph 5 runs from §495's “Atha kho bhagavā āyasmantaṃ ānandaṃ āmantesi” into §496's story.
- Page 10: nothing flagged.
- Page 11 (Sekhiya): the 56 flagged rows are flagged at the opening (Buddha Jayanthi's “සාවත්ථිනිදානං –” for CST's
  frame) and most at the ending (its closing line without “niṭṭhitaṃ”). Checked by script with the frame and that word
  set aside (opening and ending 0.9–1.0, the whole 0.9–1.0), and every row's word-by-word difference listed and read:
  besides the frame and “niṭṭhitaṃ” only spellings (assatiyā/asatiyā 25, desessāmīti/desissāmīti 12, āvudha/āyudha,
  thūpakato/thūpato …), CST's “asañcicca…pe…” written out by Buddha Jayanthi (§625, 626, 628, 637), §612 (see
  TLK-005) and §615 (TLK-006). `tr_spec.SK` for the plain rows, a reading of its own for the others.

**Checked.** `check_site` BAD 0 (33 pages). `plant_test --pages=pct:6,pct:10,pct:11`: 33 of 33 planted errors caught
(no footnote plant: the book's Sinhala has none). Playwright at 1280 and 390 px, pages 6–11: no horizontal overflow;
page 6's joined row §374–375 looked at on a phone.

**New source errors** (logged, not fixed, not reported): CST-034 (§375: the first perception printed twice, for
“appaccuddhāraṇe paccuddhāraṇasaññī”), CST-035 (§594 “anāthapiṇḍakassa”, against 258 “anāthapiṇḍikassa”), TLK-005
(§612: Buddha Jayanthi's Pāli skips from the question's “sūpampi odanampi … viññāpetvā” to the rebuke's; its Sinhala
has the whole), TLK-006 (§615: Buddha Jayanthi's Pāli “agilānassa” for “gilānassa”; its Sinhala “ගිලනහුට”). The two
TLK entries are in Buddha Jayanthi's Pāli, which the pages do not show.

**For the owner.** Nothing to decide. The two notes on pages 6 and 7 say where CST's Pāli has sentences that Buddha
Jayanthi gives only in a footnote.

**Next.** `pct`, step `text`, part 3: page 12 (the Adhikaraṇasamathā; nothing flagged in the setup's trial), then the
hand-written parts.

## 2026-12-08 — Pācittiyapāḷi (`pct`): text, part 3 (page 12, the Adhikaraṇasamathā, §655); all 12 pages have their text

**Sources.** tipitaka-xml a397b37, tipitaka.lk 8961e64 and pitaka.lk-archive 59271ad, unchanged; the built pages' data
(bhi 1–15, pct 1–11) regenerated at the start: no change.

**Built.** `site/pct/vagga-12.html` (one CST paragraph, §655, in one row; two Buddha Jayanthi units, likeness 1.0,
both edges 0.97 or more), page 11's next link, the contents page and the home page (“Pācittiya · 12 pages”). The lede
is the computed one until the hand-written parts.

**Read by hand in both Pāli texts** (nothing was flagged; read whole all the same, as the Bhikkhunīvibhaṅga's pages 14
and 15; recorded as a comment in `tools/tr_spec.py`, `('pct', 12)`): §655 = Buddha Jayanthi's introductory line (CST
prints it as two centred lines) and the seven settlements, the same words (Buddha Jayanthi spells “tassapāpiyyasikā”,
its note giving CST's spelling as the Burmese reading). The closing blocks hold the same four lines in both (recitation
formula, the kaṇḍa's closing line, the summary of the Pātimokkha's rules, the book's closing line; Buddha Jayanthi
“භික්ඛුවිභඞ්ගො නිට්ඨිතො.” where CST has “Mahāvibhaṅgo niṭṭhito.”, its note giving CST's as the Burmese reading). No
join, shift or note.

**Checked.** `check_site` BAD 0 (34 pages). `plant_test --pages=pct:12`: 7 of 7 planted errors caught (the bold and
rule-heading plants have no place on this page: it has no bold and no rule heading). Playwright at 1280 and 390 px:
no horizontal overflow.

**New source errors** (logged, not fixed, not reported): TLK-007 (Buddha Jayanthi's Sinhala closing line of the book,
“භික්ඛුවිභඞ්ය නිමියේ යි.”, lacks the “ග” of “භික්ඛුවිභඞ්ගය”; shown on the page as given).

**For the owner.** Nothing to decide. The Pācittiyapāḷi's text is complete on `autopilot` (computed ledes only); the
Bhikkhunīvibhaṅga is still waiting for your merge into `main`.

**Next.** `pct`, step `parts`, part 1: titles, ledes, summaries and bands of pages 1–6.

## 2026-12-08 — Pācittiyapāḷi (`pct`): hand-written parts, part 1 (pages 1–6, the Musāvāda- to Surāpānavagga)

**Sources.** tipitaka-xml a397b37, tipitaka.lk 8961e64 and pitaka.lk-archive 59271ad, unchanged; the built pages' data
(bhi 1–15, pct 1–12) regenerated at the start: no change.

**Built.** For pages 1–6 the English title, lede and summary (`src/pct/vagga-1.json` … `vagga-6.json`) and the notes
band (`src/pct/band-1.html` … `band-6.html`: four blocks each, all **close**), with 58 quotes copied by
`tools/add_sources_vin.py` from `tools/q/pct1.py` … `pct6.py` (194 in `sources.json`). **Keys for this book:** the
commentary `SPC<page>_<k>` (the Bhikkhunīvibhaṅga's `SP<page>_<k>` would clash), the text `PCT<page>_<§>_PCT<page>`.
Titles: “The Chapter on Lying (Musāvādavagga)”, “… on Plant Life (Bhūtagāmavagga)”, “… on Exhortation (Ovādavagga)”,
“… on Food (Bhojanavagga)”, “… on the Naked Ascetic (Acelakavagga)”, “… on Drinking Alcohol (Surāpānavagga)” (CST's
vagga names, though the commentary calls vagga 2 the Senāsanavagga). Ledes 149–150 words, summaries 27–30. Drafted by
four agents from `docs/BRIEF.md` (page 1 alone, being two pages' worth), each reading the whole page's Pāli and the
commentary it used. The bands' points: page 1 insult true or false, what a pada is, the madman left out of the
non-offences of rule 8, digging counted by stroke and by order; page 2 which seed, the space around a bed, which loft,
pouring water with living beings; page 3 ordained on one side, the three exhortation rules together (the
Mahāpaccarī's count, said as its), sewing stitch by stitch, the boat rule on a river and at sea; page 4 the group meal
decided by accepting, cakes and provisions, the wrong time, stored food; page 5 giving by hand, sending away, “present”,
the smallest army; page 6 drinking “even with a kusa-tip”, playing in water, kindling a fire, the mark of discolouring.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, each reading the whole Pāli of its pages and every
quoted commentary label with the sentence after it; every change read by the lead against the Pāli or the quote):
- Page 1, 1 change: rule 6 “or with a woman at all” (§56–57: no limit of nights, unlike rule 5).
- Pages 2–3, 3 changes: band 2 “whose floor above is unbroken” (upari acchinnatalā); band 3 block 1 no longer says
  the third rule's comment is “the same” (it gives a pācittiya for one ordained in the bhikkhu-Saṅgha, the first “as
  the case is”); summary 3 now names the fourth rule (Āmisa, §164–168).
- Pages 4–5, 2 changes: lede 4, the fine-foods rule “ask for … and eat them” (§257–262: asking alone is a dukkaṭa,
  §260); band 5 block 1, the sectarian's “this is mine” (§273): narrowed by the reviewer and again by the lead, who could
  not construe “idha na ākirathā’ti ākiritabbaṃ” with confidence, to “where a sectarian says the thing is his own, it
  adds that since it is his it is not a giving by hand”.
- Page 6: no change.
- Left as they are, for the owner if he wishes: commentary quotes cited under the commentary's own label beside the
  paragraph the note names (SPC1_02 “§45” for §46's words; SPC2_05 §140, SPC3_04 §176, SPC6_02 §336); “pada by pada”
  kept in Pāli; page 5's “battle, roll-call, array or review” (§323) and “guards at the linchpins” (āṇirakkhaka), page
  4's “mended bowl” (gaṇṭhikapatta), page 6's untranslated patta, gaṇṭhi, maṅkula, ayomala, lohamala; page 3's lede
  sentence on exhorting at the dwelling, correct but a little awkward at 150 words; the commentary's dukkaṭa for
  ordering another to throw a bhikkhu out (on §126) not used, as it touches the edition's variant note.

**Checks.** `check_site` BAD 0 (34 pages; it re-copies every quote); `plant_test --pages=pct:1,pct:5` 22 of 22
planted errors caught; Playwright, pages 1–6 at 1280 and 390 px: no horizontal overflow, four blocks and 9–12 quotes
on each.

**New source errors** (logged, not fixed, not reported; each counted once in the XML): CST-036–048 in `vin02m1`: §13
“nā, manāpaṃ” and “tena ca, ttamano”, §17 “ukkaṭṭhena ukaṭṭhaṃ”, §60 “ki nu kho”, §61 the rule's “bhikkhū”, §71
“citta”, §75 “bojhaṅge”, §97 “Yassāyasmāto”, §111 “coḷabhiti”, §121 and §137 page references “2.0251”, “2.0262” left in
the text, §165 “ovandatī’ti” (in the rule), §196 “Aparipācitte”, §379 a repeated sentence with “ayyaṃ” for “aññaṃ”
(CST-049); CST-050–053 in `vin02a1` (not quoted): on §15 “kimetenātiti”, §26 “anupampannepi”, §53
“parikkhepasaṅkhaya”, §269 a stray “9” after the page-break marks. Already logged and not repeated: §5 (CST-033), §191
(CST-032), §375 (CST-034). Noticed and not logged: quotation marks out of place at §41, §348; spellings that may be
variants (§122 “abhinippajjati”, §150 “bhikkhunīsaṅghaṃ”, §183 “addhayojane”, the commentary's “kathalāya” on §338).

**For the owner.** Nothing to decide. The Bhikkhunīvibhaṅga is still waiting for your merge into `main`.

**Next.** `pct`, step `parts`, part 2: pages 7–12 (the Sappāṇaka-, Sahadhammika- and Ratanavagga, the Pāṭidesanīya-
and Sekhiyakaṇḍa, the Adhikaraṇasamathā).

## 2026-12-08 — Pācittiyapāḷi (`pct`): hand-written parts, part 2 (pages 7–12, the Sappāṇaka- to Ratanavagga, the Pāṭidesanīya- and Sekhiyakaṇḍa, the Adhikaraṇasamathā); all 12 pages have their parts

**Sources.** tipitaka-xml a397b37, tipitaka.lk 8961e64 and pitaka.lk-archive 59271ad, unchanged; the built pages' data
(bhi 1–15, pct 1–12) regenerated at the start: no change.

**Built.** For pages 7–12 the English title, lede and summary (`src/pct/vagga-7.json` … `vagga-12.json`) and the notes
band (`src/pct/band-7.html` … `band-12.html`), with 59 quotes copied by `tools/add_sources_vin.py` from `tools/q/pct7.py`
… `pct12.py` (253 in `sources.json`). Titles: “The Chapter on Water with Living Beings (Sappāṇakavagga)”, “… on Being
Corrected by a Rule (Sahadhammikavagga)”, “… on Treasure (Ratanavagga)” (CST's names; the commentary calls vagga 9 the
Rājavagga), “The Chapter on the Pāṭidesanīyas (Pāṭidesanīyakaṇḍa)”, “The Chapter on the Sekhiyas (Sekhiyakaṇḍa)”, “The
Seven Adhikaraṇasamathas (Adhikaraṇasamathā)”. Ledes 146–150 words, summaries 25–30. Drafted by four agents from
`docs/BRIEF.md` (pages 7, 8, 9, and 10–12). Bands: page 7 a living being small or large, which grave offence is meant
and when it is concealed, twenty years counted from conception, Kaṇṭaka's expulsion one of three kinds; page 8 the
Vilekhana (when the Pātimokkha is “being recited”, yāvadeva), no release through ignorance, the blow and the raised
palm, the Pariṇāmana beside its nissaggiya pair (quoting the Pārājikapāḷi's Pattavagga §658, `PRJ_658_PCT8`, its own
citation, read in `cstall/vin01m.txt`); page 9 the jewel that has not gone out is the queen, which treasure and which
offence, asking leave at the wrong time and what an emergency is, the sitting cloth's fringe; page 10 where she stands
decides, her own meal and others', food brought out of the house, what counts as announced; page 11 how quiet is quiet,
level not heaped, three rules where illness is no excuse (§605, 611, 614, checked by script: the only written-out
non-offence clauses without “gilānassa”), the umbrella in hand; page 12 the name and where the detail is told
(close), and a **reading**: the closing summary numbers every class but the sekhiyas; the commentary's sorting of
them (10 + 1 + 11 + 53) comes to 75, the count of the rules' own ordinal closing lines. Points other than the
Bhikkhunīvibhaṅga's pages 13–15 were chosen.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`; every change read by the lead against the Pāli or
the quote):
- Page 7, 6 changes: rules 9–10 “share” for sambhuñjeyya (§425, §430 define it as material things and the Dhamma) and
  “a suspended bhikkhu” (§425); “knowingly” no longer carried over to the woman rule (§413 has no jānaṃ); “things the
  Blessed One called obstructive”; rule 5's tag “Upāli and his companions”; band 3's Pavāraṇā sentence given as the
  commentary's own, not our deduction. The lead: rule 4's tag “Upananda’s offence” (the concealer is another bhikkhu),
  and “rule,” dropped from the opening list to stay at 150 words.
- Page 8, 4 changes: Mohana “delusion may be imposed” (§444's condition); summary “pleading ignorance”; band 3 “does not
  look well” (na virocati) and the raised-palm case rendered without “missing his aim” (viraddho).
- Page 9, 8 changes: the robe rule “of the Sugata's robe measure or more” (§547–548); “to keep for its owner”; “new”
  only for the bed legs; summary “measures for three cloths and robes”; band 4 marks Udāyī's story as cited, not quoted;
  band 2 “taken for oneself”; band 3 closer to §515, “rain cloud” (megho).
- Pages 10–12, 2 changes: page 10 “a seṭṭhi householder’s chariot” (§552); page 12 block 2, the count of 75 credited to
  the rules' closing ordinals, not to the vagga closing lines.
- Left as they are: block 1 of page 9 types the rule's two words with §498 while its quote is §499's word-analysis; page
  8's reading of “ācariyaṃ yācitvā antevāsikena uddisāpente” (label 439-40); “maṅgulabījaka” (page 7) left in Pāli,
  the commentary does not explain it.

**Checks.** `check_site` BAD 0 (34 pages; it re-copies every quote); `plant_test --pages=pct:7,pct:11` 22 of 22 planted
errors caught; Playwright, pages 7–12 at 1280 and 390 px: no horizontal overflow, 4, 4, 4, 4, 4 and 2 blocks with 8,
15, 11, 9, 12 and 4 quotes.

**New source errors** (logged, not fixed, not reported): CST-054 (`vin02m1` §385 “Appāṇe vemitako” for “vematiko”).
Noticed and not logged: §618 and §639 print “sikkhākaraṇīyā” as one word (perhaps only spacing).

**For the owner.** Nothing to decide. All 12 pages of the Pācittiyapāḷi's bhikkhus' part now have their English parts;
the Bhikkhunīvibhaṅga is still waiting for your merge into `main`.

**Next.** `pct`, step `guides`, part 1: draw `data/divisions/pct.json` for all 12 pages and the first guides (pages 1–3,
up to 30 guides).

## 2026-12-08 — Pācittiyapāḷi (`pct`): guides, part 1 (divisions for all 12 pages; 24 guides, pages 1–2)

**Sources.** tipitaka-xml a397b37, tipitaka.lk 8961e64, pitaka.lk-archive 59271ad (unchanged); the data of bhi 1–15
and pct 1–12 regenerated at the start: no change.

**Divisions.** `data/divisions/pct.json` drawn for all 12 pages (107 guides to come): one part per CST rule heading on
pages 1–10 (10, 10, 10, 10, 10, 10, 10, 12, 10, 4), every name read against the rule's own sentence (a script printed
each rule's bold sentence). Two rules of page 1 are above 1,200 words of Pāli and are divided at their own turns: the
Omasavāda (§12–35, 2,418 words) at §16 (insulting a bhikkhu outright, ground by ground) and §26 (in other words, to
one not ordained, in jest); the Bhūtārocana (§67–77, 2,198) at §71 (announcing the attainments) and §74 (saying one
for another, and “the bhikkhu who …”). Page 11 (the Sekhiyakaṇḍa) one part per CST vagga heading, its Pādukavagga
(§638–654, 1,252 words) in two at §646, where its ninth rule with its story begins (a reading of “about 1,200”; the
other vaggas 439–874 words). Page 12 one guide `g`. `BOOKS['pct']['guides_in_progress']` set.
**Checker change:** `bd_vin.check_file` now gives a unit the CST heading of the rule it stands in, so the later parts
of a divided rule carry the rule's heading (“2. Omasavādasikkhāpadaṃ”), not the page's (before, only a unit that
began at a rule took its heading); the Bhikkhunīvibhaṅga's 125 guides check unchanged (0 problems).

**Built.** 24 study guides, `reviewed: true`: page 1 (`data/breakdowns/pct/1/g1`–`g14.json`, the Musāvādavagga,
§1–88) and page 2 (`2/g1`–`g10.json`, the Bhūtagāmavagga, §89–143). Drafted by four agents from `docs/GUIDE_BRIEF.md`
(private scratch directories), each reading the whole Pāli of its units and the dictionary lists; each file passed
`bd_vin.py checkfile`. 8–12 items, 5–7 flow steps, 12–15 glossary words; no compare tables; readings only in page 2
g2 (āropite “not yet laid”, §100) and page 1 g12 (below).

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, each given the drafter's doubtful points; none
found an offence assigned to the wrong act; every change read by the lead):
- Page 1 g1–g6, 4 changes: g1 davā's glossary keeps only “rashly” (§11 defines it as sahasā bhaṇati); g2 the bull's
  verse without a supplied subject, “called good one (bhadra)” for “spoken to kindly” (§13); g6 anvakkhara “recites
  ‘ru’ along with it (opāteti)” (§46).
- Page 1 g7–g12, 11 changes: g8 “does not want to accept her and all her property” (§55); g9 “have an unknowing man
  sit nearby”, “a question is asked” (no subject, §66), inShort “except with a knowing man”; g10 both halves of
  “knowing the time they ask, knowing the time they do not ask” (§68); g11, g12 “mūlaṃ saṃkhittaṃ” “the root is given
  in short”; g12 §77's non-offences as printed. The lead then wrote g12's item as “to one ordained (upasampannassa),
  he announces what is true (bhūtaṃ āroceti)” with one `readings` entry (we read the two together: announcing what is
  true to one ordained is no offence, since the rule's offence is telling one not ordained, §69), and an inShort to
  match (the reviewer's inShort had listed “announcing what is true” alone as a non-offence).
- Page 1 g13–g14, page 2 g1–g4, about 8 changes: g14 “unburnt ground … also called natural ground” (§86, a further
  case, not a condition); page 2 g2 “because one thinks there will be strife …” (no “fear”, §102); g3 “making others
  find fault with, or complaining about” (§107); g4 “carry the lodgings in early”, “put down” (§110), “sunning
  (otāpento)” without an object, personal property graded as §112 does. §82's “Anupasampannassa … ajjhācāraṃ” kept
  as the genitive (the misconduct of one not ordained; the telling of a bhikkhu's grave offence to one not ordained
  is the pācittiya in the same paragraph).
- Page 2 g5–g10, about 15 changes: inShorts of g5–g7 narrowed to the text's places and conditions (the crossing of
  enclosure or precinct belongs only to going without asking leave, §116; “what is personal but not one's own” for
  “another's personal property”); g7 mahallaka “large” (“Mahallako, āvuso, vihāro. Tumhepi vasatha …”, §124), the
  speakers of the exchange no longer named (the text does not mark them), “when the repair is done” dropped; g8
  “‘stands having pierced into the body’ (aṅge vijjhitvā ṭhito)” (§131), §133's “avehāsakuṭiyā sīsaghaṭṭāya” one
  item; g9 kārayamāna “making it or having it made” (§136); g10 “he sprinkles it himself” (§141).
- Left as readings, for the owner if he wishes: §13 kūṭa/bhadra and the verse; §29, §31, §33–34 “ye nūna” as
  “surely those who are …”; §36 “imassa bhedāya” “for this one's division”; words kept in Pāli (koṭṭhaka,
  pupphachaḍḍaka, vena, nesāda, rathakāra, pukkusa, kuṭṭha, kilāsa, kāṭakoṭacikā, ullitta, avalitta, makaradantaka,
  pañcapaṭika); §49 vikūjamānā “making noises”; §65 tiracchānagatamanussaviggahitthī “a female animal in human form”;
  §67 the famine terms left out; §74 paṭivijānantassa left neutral; §80 the “neither” authorisation without the
  repeated formula; §111 “tassa palibodho” “his own”; §121 the precinct “of one entering or going out”; §133
  sīsaghaṭṭāya taken with avehāsakuṭiyā; the doubt cases given only in short (§112, §132) left without an offence.

**Checks.** `bd_vin.py check` 0 problems (pct: 24 guides, 83 units pending under `guides_in_progress`); `check_site`
BAD 0 (34 pages); `plant_test --pages=pct:1,pct:2` 22 of 22 planted errors caught; Playwright, pages 1 and 2 at 1280
and 390 px with every guide opened: no horizontal overflow.

**New source errors** (logged, not fixed, not reported): CST-055 (§122 “abhinippajjati”), CST-056 (§129 “viharanti?.”),
CST-057 (§89 “yaṃnnūnāhaṃ”), CST-058 (§25 “medhāvi bahussutaṃ”). The agents' other finds were already logged
(“2.0251”, “2.0262”, §17, §61, §71, §75, §97, §111, §13). Noticed and not logged (quotation marks and punctuation only):
§4, §5, §41, §96 marks that do not pair; §93 “assatiyā” beside §88's “asatiyā”; §80 the “neither” definition repeating
the formula of the specified kinds.

**For the owner.** Nothing to decide. The Bhikkhunīvibhaṅga still waits for your merge into `main`.

**Next.** `pct`, step `guides`, part 2: pages 3–5 (30 guides); then 6–8 (32: one run may take 30, so pages 6–7 and
8 with 9), 9–12; then the maps.

## 2026-12-08 — Pācittiyapāḷi (`pct`): guides, part 2 (30 guides, pages 3–5)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c (a newer head than 8961e64; the shallow clone has no history
between them), pitaka.lk-archive 59271ad; the data of bhi 1–15 and pct 1–12 regenerated at the start: no change.

**Built.** 30 study guides, `reviewed: true`: page 3 (`data/breakdowns/pct/3/g1`–`g10.json`, the Ovādavagga,
§144–202), page 4 (`4/g1`–`g10`, the Bhojanavagga, §203–268), page 5 (`5/g1`–`g10`, the Acelakavagga, §269–325).
Drafted by five agents from `docs/GUIDE_BRIEF.md` (private scratch directories; parallel rules to one agent: page 3
g10 with page 5 g4–g5, page 4 g2–g3, g7–g8, page 5 g8–g10), each reading the whole Pāli of its units; each file passed
`bd_vin.py checkfile`. (A first agent was started with an empty prompt by the lead's mistake; it read the lock, changed
nothing and stopped.) The lead removed the one `readings` entry drafted (page 4 g10: the four mahāvikatas named from
another part of the Vinaya; the guides bring nothing in from other rules).

**Independent reviews** (five fresh agents, given the drafters' doubtful points; every change read by the lead):
- Page 3 g1–g5, 9 changes: g1 §149 “the garudhammas are to be recited” (osāretabbā), the first garudhamma as a duty
  (“is to bow to …”, kātabbaṃ), “from the third to the seventh” given in short, §147 “a woman who went forth”
  (pabbajitāya); g2 §153 “rises into the air speaking the udāna …” for “shows wonders”; g3 §158 smoothed; g5 §169
  “what is or is not”, the Blessed One asks “whether it is true, and whether she is a relative”.
- Page 3 g6–g10, page 5 g4–g5, 7 changes: g6 inShort the per-stitch pācittiya only for sewing oneself (§177); g7, g8
  the arranging exchanges paired as the text pairs them (§183, §189); g9 an item's paras 193–194; the three privacy
  guides' non-offences completed (“standing and not sitting, not seeking privacy, or sitting while occupied with
  something else”) and worded alike; 5 g5 viññū “of understanding”. §287 two items, §292 the compound: each as its
  own text.
- Page 4 g1–g5, 6 changes: g2 “seven further occasions” (§210–216); g2, g3 pāṭipadika “the first day of the
  fortnight”; g4 inShort the non-offences of §235 completed; g5 “night-time, seven-day and lifelong things … for the
  sake of food” for “tonics”, its non-offences as §241.
- Page 4 g6–g10, page 5 g1–g3, 13 changes: g6 the food brought from the relatives' family (§242), “that one tells him”;
  g8 inShort the lifelong things (§256); g9 the non-offences as §262; g10 maññe “it seems”, §266 ṭhito with the
  receiver; 5 g2 kalisāsana with no object, the four wishes of §276, the leaving of the range neutral, the dukkaṭas as
  given twice in §277; 5 g3 anikkhantā added. Two changes undone by the lead: §260 “Fish: what is called aquatic
  (udaka)” back to the drafter's “Fish is defined too” (the word is doubtful, a variant note
  stands beside it; not logged), and §263 “sturdy” (thera read as an adjective) dropped: “This bhikkhu is stout (vaṭhara) …”.
- Page 5 g6–g10, 4 changes: g6 paṭikkamana “dining hall”; g8 the three acts done “each one singly” all dukkaṭa
  (§315); g10 uyyodhika “battlefield” for “sham fight” (§324 defines it “where fighting is seen”), anīka “unit”.
  The lead changed g6's divā “late in the day” to “by day (divā)” (DPD has only “by day”).
- **Two part names changed** (`data/divisions/pct.json` and the guides' `titleEnglish`): page 5 g3 “Sitting down,
  intruding, in a family with a couple present (sabhojana)” (§281 defines sabhojana by the woman and the man, not by
  a meal), g10 “Going to a battlefield (uyyodhika), a muster, an array or a review while staying with an army”.
- Left as readings, for the owner if he wishes: §147 “garudhamma” kept in Pāli (a heavy offence here); §158 “Yampi
  mayaṃ … ” rendered freely; §164 “na bahukatā” “do not set much store by”; §168 pakatiyā “by habit”; §169 santaṃ vā
  asantaṃ vā; §222 cittarūpaṃ; §230 the cakes for Kāṇā to take back to her husband (from “kismiṃ viya rittahatthaṃ
  gantuṃ”); §244 anuccāritakata “not lifted up”; §256 yāvakālika “until midday” (DPD); §274, §302 paṭikkamana “dining
  hall”; §295 ussāriyittha “taken back”; §310 “ñātakānaṃ pavāritānaṃ” as two cases; page 5 g7's part name (“beyond four
  months”; the rule's “tato ce uttari” is defined by the invitation's own limits too).

**Checks.** `bd_vin.py check` 0 problems (pct: 54 guides, 53 units pending under `guides_in_progress`); `check_site`
BAD 0 (34 pages); `plant_test --pages=pct:3,pct:4,pct:5` 33 of 33 planted errors caught; Playwright, pages 3–5 at
1280 and 390 px with every guide opened: no horizontal overflow.

**New source errors** (logged, not fixed, not reported): CST-059 (§215 a stray “0” after a page-break tag, “Tena 0
kho”), CST-060 (§230 “rittahattaṃ”), CST-061 (§233 “paṭigaṇheyyā”), CST-062 (§289 “pāsādāya”). Already logged: §165
(CST-047), §191 (CST-032), §196 (CST-048). Not logged: §260 “Maccho nāma udako” (a variant note beside it; doubtful
rather than certainly wrong); quotation marks that do not pair (§239, §248, §258, §275); spellings that vary (§150
bhikkhunīsaṅghaṃ, §183/§189 addha-/aḍḍhayojane, §203/§205/§207 uttari/uttariṃ); §182 a space before a full stop;
§293 a missing comma.

**For the owner.** Nothing to decide. The Bhikkhunīvibhaṅga still waits for your merge into `main`.

**Next.** `pct`, step `guides`, part 3: pages 6–7 (20 guides); then 8–9 (22), 10–12 (13); then the maps.

## 2026-12-08 — Pācittiyapāḷi (`pct`): guides, part 3 (20 guides, pages 6–7)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15 and pct 1–12
regenerated at the start: no change.

**Built.** 20 study guides, `reviewed: true`: page 6 (`data/breakdowns/pct/6/g1`–`g10.json`, the Surāpānavagga,
§326–381) and page 7 (`7/g1`–`g10`, the Sappāṇakavagga, §382–432). Drafted by five agents from `docs/GUIDE_BRIEF.md`
(private scratch directories; parallel rules to one agent: page 7 g6–g7, g8–g10), each reading the whole Pāli of its
units; each file passed `bd_vin.py checkfile`. No compare tables, no readings.

**Independent reviews** (five fresh agents, given the drafters' doubtful points; every change read by the lead):
- Page 6 g1–g5, 7 changes: g1 §326 “with fire” (no “his own”), “fight with a nāga” (no “even”), the five answers as
  printed (yes; no; yes; no; no), §328 “drinking even with the tip of a blade of kusa grass” (no “drop”); g2 §334 and
  g3 §339 “not intending fun” and “when there is something to be done” as two cases; g4 inShort §342 neutral.
- Page 6 g6–g10, 3 changes: g8 §369 “watery (odaka)”; g9 inShort “he uses it without trusting that one”; g9 §375
  “determines it” (no “for use”). §375 (CST-034) and §379 (CST-049) checked: the guides neither supply nor remark.
- Page 7 g1–g4, 4 changes: g4 §397 the parivāsa bhikkhu's whole statement (read by the lead against §397), §401 “he
  will become known by his own deed” (item, flow, inShort).
- Page 7 g5–g7, about 20 changes: “or that one tells him” (§404, §409); §409 “who defraud the king (rājānaṃ theyyaṃ
  gacchanti)”; “lays down the rule”; §407 item pali replaced by one matching the item; §411, §416 “he goes” (singular);
  g6, g7 flow and inShort case by case (§410: in doubt a dukkaṭa, perceived as not of thieves no offence; §415: a
  pācittiya whatever he perceives); g5 “the two proclamations”, inShort with §405's dukkaṭas; g7 “You may come,
  sister”, “passes through a village gate”.
- Page 7 g8–g10, 11 changes: §418 “Let the venerable one not say so”; §419/§430 “is explained by the view's own
  words”; “dig at yourself”; g9, g10 flow and inShort case by case (§426, §431); g10 upalāpeyya “wins him over”,
  pire “outsider; stranger; not one of us” (DPD's “(comm)” tag dropped).
- **Lead's changes:** following the g10 reviewer, upalāpeti is “win over” throughout g10 and in its **part name**
  (`data/divisions/pct.json`): “Knowingly winning over, being attended by, sharing or lying down with a novice expelled
  for that view” (DPD: favours; wins over; coaxes; §430 shows offers of bowl, robe, recitation). For one wording in
  the book, page 2 g2's “or by a faction” (§104's vaggena) is now “or by an incomplete group”, as page 7 g3 (§396).
- Left as readings, for the owner if he wishes: §409, §414 “ajja vā hiyyo vā pare vā” “today, or tomorrow, or the day
  after” (hiyyo is usually “yesterday”; the arrangement looks forward); §402 rūpa left in Pāli; §381 “I will give it
  back”; §326 “among the Cetis”; §342 the construal of “kathāyaṃ nasseyya …”; §423 akaṭānudhamma “not dealt with
  according to the rule”; §428 “Cara pire vinassa” “Go, outsider, be gone!”.

**Checks.** `bd_vin.py check` 0 problems (pct: 74 guides, 33 units pending under `guides_in_progress`); `check_site`
BAD 0 (34 pages); `plant_test --pages=pct:6,pct:7` 22 of 22 planted errors caught; Playwright, pages 6–7 at 1280 and
390 px with the guides shown: no horizontal overflow.

**New source errors** (logged, not fixed, not reported): CST-063 (§354 “Aññatra tathā rūpappaccayā”), CST-064 (§371
“Anāpattiādiyitvā”). Already logged: §375 (CST-034), §379 (CST-049), §385 “vemitako”. Not logged (punctuation or the
edition's chosen reading): §348 a stray opening quotation mark; §343 a missing comma; §421 a missing full stop after
“pācittiyassa”; §407 “kammiyā” then “kammikā”; §428 “ye’me”.

**For the owner.** Nothing to decide. The Bhikkhunīvibhaṅga still waits for your merge into `main`.

**Next.** `pct`, step `guides`, part 4: pages 8–9 (22 guides); then 10–12 (13); then the maps.

## 2026-12-08 — Pācittiyapāḷi (`pct`): guides, part 4 (22 guides, pages 8–9)

**Sources.** tipitaka-xml, tipitaka.lk and pitaka.lk-archive as fetched by `setup.sh`; the data of bhi 1–15 and pct
1–12 regenerated at the start: no change.

**Built.** 22 study guides, `reviewed: true`: page 8 (`data/breakdowns/pct/8/g1`–`g12.json`, the Sahadhammikavagga,
§433–493) and page 9 (`9/g1`–`g10`, the Ratanavagga, §494–551). Drafted by five agents from `docs/GUIDE_BRIEF.md`
(private scratch directories; the parallel rules 8 g4–g5 to one agent, 9 g4–g10 to one), each reading the whole Pāli
of its units; each file passed `bd_vin.py checkfile`. No compare tables, no readings. Page 9 g4 is a bhedanaka, g6 an
uddālanaka and g5, g7–g10 chedanaka pācittiyas, as the text says (the lead's prompt had called them all chedanaka; the
drafter followed the Pāli).

**Independent reviews** (five fresh agents, given the drafters' doubtful points; every change read by the lead):
- Page 8 g1–g3, 6 changes: g1 §435 no added “or” between the two sayings; g2 §438 ādissa ādissa “pointing him out”
  (DPD; not “again and again”), uddiṭṭhehi “recited”, §440 one continuous speech, §441 “another teaching”; g3 inShort
  as §448.
- Page 8 g4–g7, 4 changes: g5 §456 “the one against whom the palm is raised” (not “threatened”); g6 flow and inShort
  “perceiving it so (tathāsaññī)” and the three perceptions spelled out.
- Page 8 g8–g12, about 15 changes: g8 subjectless “one is to cough and make the one who is talking aware”, plural
  maṅkū; g9–g11 “valid act / invalid act” for dhammakamme/adhammakamme (house wording); g10 “thinking there will be
  strife …” (not “to avoid”), the dukkaṭa for going to spoil the act added to inShort; g12 the dukkaṭa cases of §492
  set out as printed (the old inShort implied Saṅgha → person a dukkaṭa), “the ayyas (ayyā)”, no “only” in the
  occasion, no named donor.
- Page 9 g1–g3, 9 changes: “owing to the noble ones (ayyānaṃ vāhasā)”; “detains him (palibundhetvā)”; “avoids giving
  him a reward”; antevāsī “assistant”; “water-jar places (kumbhaṭṭhāna)”; “accounts of the world and of the sea”;
  §510 the bhikkhu's own thought; g3 mainIdea “going to fetch fire … does not enter”; paṭikkamana “dining hall”
  (as pages 4–5).
- Page 9 g4–g10, 2 changes: g6 inShort without an added “cotton”; g7 “stretches” (not “has to stretch”).
- **Lead's change:** g12 §493 “where the askers’ mind is confident” (tumhākaṃ), in the flow and inShort.
- **Read and kept as printed:** §472 and §487 give a pācittiya for all three perceptions (fully ordained; a valid
  act), unlike the neighbouring rules: given without remark, not logged (the precedent of §410, 426, 431). g10's
  “the bhikkhu to whom the group-of-six gave their consent” (§479 “so bhikkhu” right after “ekassa chandaṃ adaṃsu”).
- Left as readings, for the owner if he wishes: §497 pattheti “plots against” (DPD pattheti 2); §520 vidha left in
  Pāli (DPD “awl”), gaṇṭhikā “a block”; §521 āsaya left in Pāli; §526 tūlonaddha “stuffed with cotton”; §532
  purāṇāsikoṭṭha (DPD's gloss); §489 oṇojetha “present (the robes)”, bahū saṅghassa bhattā “many devoted to it”; §486
  khajjabhājaka “distributor of food”; §471 paṭisāressāmi “counter-remind”; the glossary's “(young monks)” for
  sattarasavaggiya (DPD's wording, as in four earlier guides).

**Checks.** `bd_vin.py check` 0 problems (pct: 96 guides, 13 units pending under `guides_in_progress`); `check_site`
BAD 0 (34 pages); `plant_test --pages=pct:8,pct:9` 22 of 22 planted errors caught; Playwright, pages 8–9 at 1280 and
390 px with the guides shown: no horizontal overflow.

**New source errors.** None (the drafters and reviewers found no certain misprint in §433–551).

**For the owner.** Nothing to decide. The Bhikkhunīvibhaṅga still waits for your merge into `main`.

**Next.** `pct`, step `guides`, part 5: pages 10–12 (13 guides); then the maps.

## 2026-12-08 — Pācittiyapāḷi (`pct`): guides, part 5 (13 guides, pages 10–12; the book's guides done)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15 and pct 1–12
regenerated at the start: no change.

**Built.** 13 study guides, `reviewed: true`: page 10 (`data/breakdowns/pct/10/g1`–`g4.json`, the Pāṭidesanīyakaṇḍa,
§552–575), page 11 (`11/g1`–`g8`, the Sekhiyakaṇḍa, one per CST vagga, the Pādukavagga in two at §646) and page 12
(`12/g.json`, the Adhikaraṇasamathā, §655). Pages 10–11 drafted by four agents from `docs/GUIDE_BRIEF.md` (private
scratch directories), each reading the whole Pāli of its units; page 12 adapted by the lead from the Bhikkhunīvibhaṅga's
page 15 guide to §655's own words (āyasmanto). Each file passed `bd_vin.py checkfile`. No compare tables, no readings.
**107 guides in the book**; `BOOKS['pct']['guides_in_progress']` removed.

**Independent reviews** (four fresh agents, given the drafters' doubtful points; every change read by the lead):
- Page 10, about 10 changes: g2 §558 “If it should not occur (na paṭibhāseyya) to even one bhikkhu to dismiss her”
  (paṭibhāti with the dative); apasādetabba/anapasādita glossed “here: should be sent away” (the rule's “apasakka
  tāva”); g2 inShort as §561; g4 §573 “what is announced of five (pañcannaṃ; the text does not say five of what)”,
  “it is to be said that it is risky” (impersonal ācikkhitabbaṃ), parivāro singular; g1 §555 “the three kinds of
  medicine for the sake of food” (āhāratthāya).
- Page 11 g1–g3, 2 changes: §584–585 ukkhittakāya kept in Pāli, “the text does not say what is lifted”; §603
  “they are not aware of it even when it is being poured in, even when it has gone past”.
- Page 11 g4–g6, 7 changes: a remark on what §611's non-offences lack removed; g4's flow step “Pressing down and
  covering” (greed is named only in §611); g6 “makes fun of the Saṅgha” (saṅghaṃ ārabbha), §631 “rebukes them”, §632
  “after lifting out, after breaking up, into a receptacle, after carrying out” (no object named).
- Page 11 g7–g8, page 12, 8 changes (page 12 none): §638–639 the genitives describe the one taught (“whether that one
  has stepped onto the footwear, has it fastened on or has it loosened”); §646 the group of six questioned; §647 the
  outcast's thought (not speech) ends “Sabbamidaṃ carimaṃ kataṃ”, kept in Pāli; the second verse in the first person
  as printed (“therefore I do not keep to the Dhamma”, no speaker named); “kimaṅga pana … na amanāpā bhavissati”
  “how much more … displeasing” (the draft read it backwards); §652 spitting added to the flow.
- **Lead's changes:** two **part names** (`data/divisions/pct.json`) to the rules' own words, as the reviewers
  advised: page 11 g1 “… eyes down, not lifted up (ukkhittakāya)” (the text names no robe), g3 “… crouching, clasping
  the knees; …” (§601's own analysis: hatthapallatthikā, dussapallatthikā), not “lolling”.
- Left as readings, for the owner if he wishes: §600 ukkuṭikāya kept in Pāli (“crouching” in the part name); §636
  sattha “knife”; §637 cāpa “bow”, kodaṇḍa “crossbow” (DPD); §609 rasarase “with soups”, sapadānaṃ “in order”;
  §573 “pañcadhanusatikaṃ pacchimaṃ” “of five hundred bow-lengths at the least”; §647 “pacantaññepi pāṇino” “other
  beings too cook”; §611, §614 the clauses after a comma given as separate non-offences.

**Checks.** `bd_vin.py check` 0 problems (pct: 107 guides, none pending); `check_site` BAD 0 (34 pages);
`plant_test --pages=pct:10,pct:11,pct:12` 29 of 29 planted errors caught; Playwright, pages 10–12 at 1280 and 390 px
with every guide shown: no horizontal overflow.

**New source errors** (logged, not fixed, not reported): CST-065 (§568 “bhojanīyaṃva”). Already logged: §618, §639
“sikkhākaraṇīyā” (CST-030), §594 “anāthapiṇḍakassa”. Not logged (punctuation only): §554 a full stop after “mātito
vā”, §566 two closing quotation marks for three, §621 “khajjake phalāphale” without a comma.

**For the owner.** Nothing to decide. The Bhikkhunīvibhaṅga still waits for your merge into `main`.

**Next.** `pct`, step `maps` (master map, mind map and map of the notes; `tools/maps_pct.py`).

## 2026-12-08 — Pācittiyapāḷi (`pct`): maps (the book finished)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15 and pct 1–12
regenerated at the start: no change.

**Built.** `tools/maps_pct.py` (new, on `maps_bhi.py`'s pattern) and the three maps of `site/pct/`: master map, mind
map (12 branches, 109 leaves) and map of the notes (45 close, 1 reading). The master map: the pages; the recitation
formulas (dvenavuti 92, cattāro 4, sekhiyā none, satta 7; read by hand in `NUM`) beside the headings set out (92, 4,
seven vagga headings, none) and page 12's closing summary (nidāna, then the eight chapters of the Mahāvibhaṅga,
asserted item by item); the nine summary verses; the Sekhiya's 75 rules (closing lines and opening sentences agree in
every vagga: 10 × 6, 15); the 104 units with their guides, offence classes and names; the places of the occasions
(95 rules and 75 sekhiyas; §326 opens “cetiyesu cārikaṃ caramāno”); the 24 rules given more than once (wordings
asserted distinct); the parts of a rule over the 96 rules (§186 “ādikammissāti”, already CST-logged; §417's list ends
with the madman). Names read form by form 2026-12-08 (`FORMS`): “upanandhi”, “upanandhiṃsu” (§242, §303) are a verb;
the group-of-six bhikkhunīs (§158, §557) not counted; Ānanda at §192 only in a list of elders. `gen_maps.mind` now
calls the book's `check_shared` (bhi's assertion moved to `maps_bhi.check_shared`; bhi's maps regenerated unchanged).
`BOOKS['pct']['maps']` set; the pct pages rebuilt (site bar with the maps).

**Correction.** The book has **109 guides** (14, 10 × 6, 12, 10, 4, 8, 1), not 107 as the earlier guides entries
said; the maps state 109.

**Independent review** (a fresh agent, every number checked by its own scripts; all ten points applied by the lead):
§326 “cetiyesu” is the Cetis, not shrines; the rule table counts 103 headings plus page 12 (104 rows); the Omasavāda
and Pesuñña assign their offences as “āpatti vācāya, vācāya …ssa”, now counted (pācittiya 92, dukkaṭa 101, dubbhāsita
1); the summary verses “recall the rules in a few words” and are “in the edition’s words”; the page, not the summary,
ends “Mahāvibhaṅgo niṭṭhito.”; the summary names “the nidāna and then each chapter”; “three of the four state a
number”; page 11's first sekhiya also follows the chapter's opening line; the mind-map note's last clause made plain.

**Checks.** `check_site` BAD 0 (37 pages); `plant_test --pages=pct:1,pct:11,pct:12` 29 of 29 caught; Playwright, the
three maps at 1280 and 390 px: no horizontal overflow; the mind map's full-screen view opens.

**New source errors.** None.

**For the owner.** The Pācittiyapāḷi's bhikkhus' part is finished: `autopilot` can be merged into `main` (it also holds
the whole Bhikkhunīvibhaṅga).

**Next.** `prj` (the Pārājikapāḷi), step `text-setup`.

## 2026-12-08 — Pārājikapāḷi (`prj`): text setup, part 1 (the readers, the plan, a trial build of all 22 pages; nothing published)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15 and pct 1–12
regenerated at the start and after every change to the readers: no change.

**The book.** `vin01m` opens with the Namo line, "Vinayapiṭake" and the book heading "Pārājikapāḷi"; five chapter
headings: "Verañjakaṇḍaṃ" (§1–23, no rule), "1. Pārājikakaṇḍaṃ" (four rules, titles, §24–233), "2.
Saṅghādisesakaṇḍaṃ" (thirteen, §234–442), "3. Aniyatakaṇḍaṃ" (two, §443–458), "4. Nissaggiyakaṇḍaṃ" (three vagga
titles, "1. Cīvaravaggo" …, each over ten rule titles, §459–662), then "Pārājikapāḷi niṭṭhitā.". In Buddha Jayanthi
(`vp-prj*.json`, five files, 2,616 entry pairs) the book's heading "පාරාජිකපාළි" is level 4 (`bjt_start` (4, 0)), the
five kaṇḍas level 3; **in the Pārājika- and Saṅghādisesakaṇḍa a rule is a heading of level 2 and its sections level
1** ("$$සුදින්නභාණවාරො$$", "මක්කටීවත්ථු", "සන්ථතභාණවාරො", "විනීතවත්ථු"), in the Aniyatakaṇḍa a rule is level 1,
in the Nissaggiya a vagga level 2 and a rule level 1.

**The plan (22 pages, `books.py`)**, as the owner's decision says: page 1 the Verañjakaṇḍa (`('chapter', 1)`); pages
2–5 the four pārājikas and 6–18 the thirteen saṅghādisesas, a rule a page (`('rule', k, j)`, new: from the rule's
title to the next; the kaṇḍa is the page's `group`); page 19 the Aniyatakaṇḍa; pages 20–22 the Nissaggiya's three
vaggas (`('title', 5, j)`; a vagga page now counts only the vagga titles, `cst_vin.VAGGA_T`, since the rules are
titles too). `bjt_plan`: the rule pages `(k, j, {'rule': True})` (the level-2 heading is the page, the level-1
headings its sections, the text begins at once); `end_from`/`end_after` (new) say where Buddha Jayanthi's closing
entries begin, so that they are cut where CST's are (below).

**Words of Pāli per page** (CST, the rows only, variant notes left out; 69,126 in all, the survey's 69,192 with
headings and closing lines): 1 Verañja 2,412 (§1–23) · 2 Paṭhamapārājika 7,147 (§24–83) · 3 Dutiya- 6,509 (§84–161) ·
4 Tatiya- 4,884 (§162–192) · 5 Catuttha- 7,082 (§193–233) · 6 Sukkavissaṭṭhi 3,028 (§234–268) · 7 Kāyasaṃsagga 2,634
(§269–282) · 8 Duṭṭhullavācā 1,045 (§283–289) · 9 Attakāmapāricariya 858 (§290–295) · 10 Sañcaritta 3,698 (§296–341) ·
11 Kuṭikāra 3,657 (§342–364) · 12 Vihārakāra 1,219 (§365–379) · 13 Duṭṭhadosa 2,290 (§380–390) · 14 Dutiyaduṭṭhadosa
1,199 (§391–408) · 15 Saṅghabheda 863 (§409–416) · 16 Bhedānuvattaka 603 (§417–423) · 17 Dubbaca 575 (§424–430) ·
18 Kuladūsaka 1,911 (§431–442) · 19 Aniyatakaṇḍa 1,723 (§443–458) · 20 Cīvaravagga 6,321 (§459–541) · 21 Kosiyavagga
4,121 (§542–597) · 22 Pattavagga 5,347 (§598–662). **No page is above 8,000 words.**

**What the readers now take (each change checked: the bhi and pct data come out unchanged).**
- `cst_vin`: the `rule` page; on a rule page the sections' subheads are the titles of the units they stand before
  (rule 1 has four, "Sudinnabhāṇavāro" … "Vinītavatthu"; most rules one, "Vinītavatthu"; saṅghādisesas 6–13 none);
  **a section's summary verse under its own subhead ("Vinītavatthuuddānagāthā") between a numbered paragraph and the
  next subhead is a line of the paragraph before** (the subhead a line of rend 'subhead', shown centred by
  `render.py`); a last unit whose first centred line is "Tassuddānaṃ –" (the Aniyata's §458, its recitation formula a
  numbered paragraph) ends before it, and the verse and the kaṇḍa's closing line are the closing lines; where the first
  centred line after the last paragraph is not a closing line (§282, CST-066, below) the closing line is the first
  centred line that is one.
- **CST numbers the recitation formulas as paragraphs** (§233, 442, 458, 662), so they are rows: on page 5 §233
  holds the formula and "Pārājikaṃ niṭṭhitaṃ.", the closing block "Tassuddānaṃ –", the summary verse and
  "Pārājikakaṇḍaṃ niṭṭhitaṃ."; page 18 likewise; on page 22 the Pattavagga's closing line and summary verse stay in
  §661's row and the closing block is only "Pārājikapāḷi niṭṭhitā." (a reading: they stand before §662 in CST).
- `bjt_vin`: the rule page (lead entries before the first rule heading: the kaṇḍa's id, its opening line and, in the
  Saṅghādisesa, "තෙරසකං.", open the first rule's page); `end_from`/`end_after` (page 5 and 18 and 19: from
  "තස්සුද්දානං"; page 22: after "තිංසකං නිට්ඨිතං."; Buddha Jayanthi's recitation formulas are unnumbered paragraphs
  and stand with CST's numbered ones); on the other rule pages the closing line stays in the last unit, as CST's;
  the Namo line is not shown on a page whose text begins at once (page 1).
- `render`/`check_site`: tipitaka.lk's editorial mark "$$…$$" (page 2's first section heading "$$සුදින්නභාණවාරො$$")
  is not shown, as on the Khuddaka site; `check_site.cst_chapter` cuts a rule page at the rule titles, a Nissaggiya
  page at the vagga titles. `build_site.names` names rule pages; a rule page's list is "Sections on this page".
- The home page now lists the book's 22 page names, unlinked, under "to come" (CST's names, by script).

**Trial build of all 22 pages (not committed; the flagged rows passed unread only for the trial).** `check_site`
BAD 0 (60 pages; a first run gave BAD 1, page 1's Namo line, fixed above); `plant_test` on pages 1, 2, 5, 19 and 22:
**52 of 52 planted errors caught** (pages 2's Sinhala has a footnote, so the footnote plant was exercised; footnotes
also on pages 3, 4, 6); Playwright, pages 1, 2, 5, 19, 22, the contents and home pages at 1280 and 390 px: no
horizontal overflow; page 2 looked at. Afterwards the trial files were removed and the committed site rebuilt:
`check_site` BAD 0 (37 pages), `plant_test --pages=pct:12,bhi:15` 14 of 14 caught.

**The aligner's flags, to be read in both Pāli texts in the text runs** (`python3 tools/align_view.py prj <n> --bjt=…`;
likeness, (opening, ending)). Every row is one CST paragraph; nothing joined.
- 1: §1 opening 0.3 (Buddha Jayanthi's centred Namo/ids area; read). 2: §24 opening 0.07 (Buddha Jayanthi's bracketed
  "[තත්රිමෙ චත්තාරො පාරාජිකා ධම්මා උද්දෙසං ආගච්ඡන්ති]", which CST does not have, opens the row), §42 0.78, §65–67
  (an edge: §65 ending 0.35, §66 0.5 ending 0.2, §67 opening 0.38; the Vinītavatthu's summary verse stands before the
  subhead "Vinītavatthu" in CST and after the heading "විනීතවත්ථු" in Buddha Jayanthi), §80 0.77.
- 3: §131–132 (0.22/0.69, an edge), §147–148 (0.59/0.7). 4: §162 ending 0.3, §170 opening 0.35, §179–180 (an edge).
  5: §205 ending 0.3, §217 0.76, §220 ending 0.25, §222–223 (0.19/0.77, an edge).
- 6: §262–263; 7: §280–281; 8: §287–288; 9: §294–295 (each an edge before the Vinītavatthu, as on page 2).
  10: §306, 311, 312, 317–320, 330, 331, 334, 335, 340–341 (0.37–0.79). 11: §346–347 (an edge). 12: §371 0.72.
  14: §406, 408. 15: §410, 416. 17: §430. 18: §441. 19: §447. 21: §555 ending 0.5, §585–586 (0.67/0.0, an edge),
  §592 0.64. 22: §635 0.78, §662 0.57 (Buddha Jayanthi's four bracketed summary verses after the recitation formula,
  which CST does not have; their Sinhala entries are empty). Pages 13, 16, 20: nothing flagged.

**New source errors** (logged, not fixed, not reported): CST-066 (§282: a sentence of the last case marked as a
centred line, "Tena kho pana samayena aññataro bhikkhu itthiṃ gahessāmīti vāyamitvā na chupi.").

**Readings taken (logged, as `AUTOPILOT.md` asks).** On a rule page the sections' headings stand where the rule
headings stand on a vagga page (over their first rows, in the list under the tools row, called "Sections"). The
Vinītavatthu's summary verse keeps each edition's place: in CST's row before "Vinītavatthu", in Buddha Jayanthi's
after its heading. Buddha Jayanthi's "$$" marks are not shown.

**For the owner.** Nothing to decide and nothing new on the site but the home page's list of the 22 page names.
`autopilot` still holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi for your merge into `main`.

**Next.** `prj`, step `text-setup`, part 2: the commentary (`vin_text.comm_head`/`comm_part` for `vin01a`, its two
parts), `add_sources_vin.COMM_BOOK['prj']`; then the text runs (pages 1–6 first).

## 2026-12-08 — Pārājikapāḷi (`prj`): text setup, part 2 (the commentary; nothing published)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15 and pct 1–12
regenerated at the start: no change.

**The commentary.** `vin01a` is the whole Pārājikakaṇḍa-aṭṭhakathā in one file, in two parts: "(paṭhamo bhāgo)"
(the Ganthārambhakathā, the Bāhiranidānakathā, the Verañjakaṇḍavaṇṇanā, the first two pārājikas) and "(dutiyo
bhāgo)" from the third pārājika, after the first part's closing lines and a fresh Namo line, "Vinayapiṭake" and the
part's heading. Its headings are not the mūla's: "Verañjakaṇḍavaṇṇanā"; "1. Pārājikakaṇḍaṃ" with "1.
Paṭhamapārājikaṃ" … "4. Catutthapārājikaṃ"; "2. Saṅghādisesakaṇḍaṃ" with "1. Sukkavissaṭṭhisikkhāpadavaṇṇanā" …
"13. Kuladūsakasikkhāpadavaṇṇanā" (8, 10, 11 named "Paṭhamaduṭṭhadosa-", "Paṭhamasaṅghabheda-",
"Dutiyasaṅghabheda-", where the mūla's titles are "Duṭṭhadosa-", "Saṅghabheda-", "Bhedānuvattaka-": taken by
number); "3. Aniyatakaṇḍaṃ" (two rules); "4. Nissaggiyakaṇḍaṃ" with "1. Cīvaravaggo" … "3. Pattavaggo", ten rules
each. Inside a rule many section headings ("Sudinnabhāṇavāravaṇṇanā", "Paṭhamajjhānakathā", "Pāḷimuttakavinicchayo",
"Vinītavatthuvaṇṇanā") and their closing lines stand in the text; they are kept in the label they fall in. Its
paragraph numbers are the mūla's (1–660, ranges "43-44", "133-4", "482-7").

**`vin_text.prj_part`** (new; `comm_part('prj', n)` calls it): a page's part from its heading to the next (page 1:
from "Verañjakaṇḍavaṇṇanā"; pages 2–18: the k-th rule heading of the kaṇḍa; page 19 the Aniyatakaṇḍa; pages 20–22 a
vagga name); labels as on the other books ('intro', the numbers, 'end' from the first closing line "…vaṇṇanā
niṭṭhitā." or the trailer "Samantapāsādikāya vinayasaṃvaṇṇanāya" after the last number); page 1 also 'gantha'
(the Ganthārambhakathā, 185 words) and 'nidana' (the Bāhiranidānakathā, 13,957 words). The second part's front
matter (three lines, inside page 3's part) is left out; the first part's closing lines and the "Tatrāyaṃ anusāsanī"
verses after the Dutiyapārājikavaṇṇanā are page 3's 'end' (a reading: they stand after that rule's closing line).
Every label carries its citation: "Samantapāsādikā, Pārājikakaṇḍa-aṭṭhakathā, Paṭhamapārājikavaṇṇanā §24" (a
pārājika named by its own closing line "Paṭhamapārājikavaṇṇanā niṭṭhitā.", the others by their headings),
"Samantapāsādikā, Ganthārambhakathā", "…, Bāhiranidānakathā", "…, <name>, the opening / the close". It stops if a
heading is not found once or out of order, a number lies outside its page's CST range or out of order, or the
front matter is not where it was read. `comm_head('prj', …)`; `add_sources_vin.COMM_BOOK['prj']`
"Pārājikakaṇḍa-aṭṭhakathā". **This book's keys:** the commentary `SPR<page>_<k>`, the text `PRJ<page>_<§>_PRJ<page>`.

**Checked.** Every non-empty line of `vin01a` is in exactly one of the 22 pages' parts, except its 63 headings and the
two parts' front matter (counted by script: nothing missing, nothing twice); labels per page: 23 + gantha, nidana;
54, 60, 22 … ; every label within its page's CST range. A dry copy of three test quotes (pages 1, 2, 22) gave the
expected text and citations. `add_sources_vin.py --check`: every quote of bhi and pct copied exactly.
`check_site` BAD 0 (37 pages); `plant_test --pages=pct:12,bhi:15` 14 of 14 caught.

**New source errors.** None.

**For the owner.** Nothing new on the site. `autopilot` still holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi
for your merge into `main`.

**Next.** `prj`, step `text`, part 1: pages 1–6 (the flagged rows listed under text setup part 1).

## 2026-12-08 — Pārājikapāḷi (`prj`): text, part 1 (pages 1–6)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15 and pct 1–12
regenerated at the start: no change.

**Built.** Pages 1–6 (`site/prj/vagga-1.html` … `-6.html`, `data/prj/`): the Verañjakaṇḍa (§1–23), the four
pārājikas (§24–233) and the first saṅghādisesa, Sukkavissaṭṭhi (§234–268); `books.py` `built` [1–6]; the book's
contents page; the home page links them. Computed ledes until the hand-written parts.

**Every flagged row read in both Pāli texts** (`tools/align_view.py`, recorded in `tools/tr_spec.py`):
- Page 1: nothing flagged (every row 0.98 or more).
- **The Vinītavatthu's edge** (pages 2, 3, 4, 5, 6): CST's last paragraph before the subhead “Vinītavatthu” holds the
  bhāṇavāra's closing line, the subhead “Vinītavatthuuddānagāthā” and the summary verse; Buddha Jayanthi puts its
  heading “විනීතවත්ථු” on its summary verse. Where the aligner had left Buddha Jayanthi's last cases and closing line
  of the bhāṇavāra at the head of the Vinītavatthu's first row they were moved back (`bjt_shift`: page 2 §67 +4, page
  3 §132 +1, page 4 §180 +1); each edition's summary verse stays where it puts it, as the text setup decided. The
  remaining low edges of §66/67, 131/132, 179/180, 222/223, 262/263 are that verse: read.
- Page 3 §147–148: Buddha Jayanthi's paragraphs 34–35 (the fruit thieves, the monks taking the fruit as rag-robe
  goods) are §148's first cases: `bjt_shift` §148 −2; both rows then one to one.
- Page 4 §162–163: **one row** (`bjt_join`, a note): Buddha Jayanthi's paragraph 5 begins with §162's last sentence
  (“Atha kho migalaṇḍiko samaṇakuttako …”) and runs on into §163.
- The same text, other abridgements or a bracketed line: page 2 §24 (Buddha Jayanthi's “[Tatrime cattāro pārājikā
  dhammā uddesaṃ āgacchanti]”), §42, §65, §80; page 4 §170; page 5 §205, §217, §220.

**Checked.** `gen_text` (every CST paragraph and Buddha Jayanthi unit used once, every flagged row read);
`check_site` BAD 0 (44 pages); `plant_test --pages=prj:1,prj:2,prj:4` 30 of 30 planted errors caught (the
closing-line plant skipped on a rule page, which has no closing block; the footnote plant exercised on page 4);
Playwright, pages 1, 2, 4, the contents and home pages at 1280 and 390 px: no horizontal overflow; page 4 looked at.

**New source errors.** None.

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and now the
Pārājikapāḷi's first six pages (text only), for your merge into `main` when you wish.

**Next.** `prj`, step `text`, part 2: pages 7–12 (Kāyasaṃsagga … Vihārakāra; the flags listed under text setup
part 1: §280–281, 287–288, 294–295, the Sañcaritta's §306–341, §346–347, §371).

## 2026-12-08 — Pārājikapāḷi (`prj`): text, part 2 (pages 7–12)

**Sources.** tipitaka-xml (unchanged clone), tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct
1–12 and prj 1–6 regenerated at the start: no change.

**Built.** Pages 7–12 (`site/prj/vagga-7.html` … `-12.html`, `data/prj/`): the saṅghādisesas Kāyasaṃsagga,
Duṭṭhullavācā, Attakāmapāricariya, Sañcaritta, Kuṭikāra and Vihārakāra (§269–379); `books.py` `built` [1–12]; the
contents and home pages. Computed ledes until the hand-written parts.

**Every flagged row read in both Pāli texts** (`tools/align_view.py`, recorded in `tools/tr_spec.py`):
- Pages 7, 8, 9, 10: the Vinītavatthu's edge (§280–281, 287–288, 294–295, 340–341): CST's row before the subhead holds
  the non-offence clause, the subhead and the summary verse; Buddha Jayanthi puts its verse under its heading
  “විනීතවත්ථු” at the head of the next row. As on pages 2–6, each edition's verse stays where it puts it; the
  non-offence clauses and the cases are one to one. No shift needed.
- **Page 10, the Sañcaritta's wheels (§305–337).** The aligner flagged §306, 311, 312, 317–320, 330, 331, 334, 335, but
  the edge measure cannot be trusted here: every statement ends “paṭiggaṇhāti vīmaṃsati paccāharati, āpatti
  saṅghādisesassa”, and the two editions abridge (“…pe…”, “-පෙ-”) in different places. So **every row of the page was
  read by its first and last Buddha Jayanthi entries against CST's first and last lines** (the marks “Nikkhepapadāni.”,
  “Khaṇḍacakkaṃ.”, “Baddhacakkaṃ mūlaṃ saṃkhittaṃ.”, “Ekamūlakaṃ niṭṭhitaṃ … Idaṃ dasamūlakaṃ”, “… cakkaṃ
  niṭṭhitaṃ.”), and the entries the aligner had put in the wrong row were moved (`bjt_shift`): §306 −1 (Buddha
  Jayanthi's paragraph 3; it has no “Nikkhepapadāni.” after its paragraph 2, where CST's §305 has one), §312 −1 (its 16),
  §318 −4, §319 −5, §320 −3 (its 28 with the ekamūlaka lines; 29–31; 32–33 with “Khaṇḍacakkaṃ.”), §331 +2 (its 53–54
  and “Nikkhepapadāni.” to §330), §335 +2 then §334 +2 (its 60 and “Nikkhepapadāni.” to §333, its 61 to §334). After
  the shifts every row's last entry is the same mark as CST's last line; the remaining flags (§330 0.76: CST writes the
  statements out where Buddha Jayanthi abridges) read.
- Page 11 §346–347: **one row** (`bjt_join`, a note): Buddha Jayanthi's paragraph 12 begins with §346's last sentence
  (“So hi nāma, bhikkhave, raṭṭhapālo kulaputto …”) and runs on into §347.
- Page 12 §371: opening only (CST writes out the list of creatures' dwellings that Buddha Jayanthi abridges).

**A lesson for the later text runs:** where a page is made of stock statements (the wheels of the Sañcaritta here;
likely in the Parivāra and some khandhakas), the aligner's edge score is not enough. Read every row's first and last
entries against CST's (`align_view.py <book> <n> <§>` or a script printing them), not only the flagged rows.

**Checked.** `gen_text` (every CST paragraph and Buddha Jayanthi unit used once, every flagged row read);
`check_site` BAD 0 (50 pages); `plant_test --pages=prj:7,prj:10,prj:11` 29 of 29 planted errors caught (the
footnote plant skipped: these pages' Sinhala has no footnote); Playwright, pages 10, 11 and the contents page at 1280
and 390 px: no horizontal overflow; page 10 looked at.

**New source errors** (logged, not fixed, not reported): CST-067 (§306 “mātāpituraakhatañca” for
“mātāpiturakkhitañca”).

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and the
Pārājikapāḷi's first twelve pages (text only), for your merge into `main` when you wish.

**Next.** `prj`, step `text`, part 3: pages 13–18 (the saṅghādisesas Duṭṭhadosa … Kuladūsaka; the flags
listed under text setup part 1: §406, 408, 410, 416, 430, 441, 447), reading every row's ends, not only the flagged rows.

## 2026-12-08 — Pārājikapāḷi (`prj`): text, part 3 (pages 13–18)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–12 regenerated at the start: no change.

**Built.** Pages 13–18 (`site/prj/vagga-13.html` … `-18.html`, `data/prj/`): the saṅghādisesas Duṭṭhadosa,
Dutiyaduṭṭhadosa, Saṅghabheda, Bhedānuvattaka, Dubbaca and Kuladūsaka (§380–442, with the Saṅghādisesakaṇḍa's
recitation formula and closing line, §442); `books.py` `built` [1–18]; the contents and home pages. Computed ledes
until the hand-written parts.

**Every row read by its ends** (the lesson of part 2): a script printed each row's first and last CST lines beside its
first and last Buddha Jayanthi entries on all six pages; every row's ends are the same passage in both (no shift, no
join). **Every flagged row read in both Pāli texts** (`tools/align_view.py`, a difflib listing of what differs,
recorded in `tools/tr_spec.py`):
- Page 14 §406 (0.77): the same wheel of views closed by “Ekekaṃ mūlaṃ kātuna cakkaṃ bandhitabbaṃ”; CST writes out
  the statement on a thullaccaya that Buddha Jayanthi gives in short. §408 (0.77): the closing line without the
  ordinal.
- Page 15 §410 (0.79): the same story; CST writes out the request's praise of fewness of wishes and the monks' rebuke,
  Buddha Jayanthi gives them with “-පෙ-”. §416 (0.70): CST's non-offence clause has “khittacittassa, vedanāṭṭassa”
  more; Buddha Jayanthi's closing line “Paṭhamasaṅghabhedasikkhāpadaṃ niṭṭhitaṃ”.
- Page 17 §430, page 18 §441 (0.79, 0.78): closing lines without the ordinal.
- Pages 13 and 16: nothing flagged (page 16 §423's ending 0.65: Buddha Jayanthi's closing line
  “Dutiyasaṅghabhedasikkhāpadaṃ” for CST's “Bhedānuvattakasikkhāpadaṃ”; read).

**Checked.** `gen_text` (every CST paragraph and Buddha Jayanthi unit used once, every flagged row read);
`check_site` BAD 0 (56 pages); `plant_test --pages=prj:13,prj:15,prj:18` 28 of 28 planted errors caught (the
rule-heading plant skipped on a rule page, which has no list of rules to change); Playwright, pages 14, 15 and the
contents page at 1280 and 390 px: no horizontal overflow; page 14 looked at.

**New source errors.** None.

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and the
Pārājikapāḷi's first eighteen pages (text only), for your merge into `main` when you wish.

**Next.** `prj`, step `text`, part 4: pages 19–22 (the Aniyatakaṇḍa and the Nissaggiya's three vaggas, §443–662; none
above 8,000 words), reading every row's ends, not only the flagged rows; then the hand-written parts.

## 2026-12-08 — Pārājikapāḷi (`prj`): text, part 4 (pages 19–22); the book's text done

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–18 regenerated at the start: no change.

**Built.** Pages 19–22 (`site/prj/vagga-19.html` … `-22.html`, `data/prj/`): the Aniyatakaṇḍa (§443–458, with its
recitation formula) and the Nissaggiyakaṇḍa's Cīvara-, Kosiya- and Pattavagga (§459–662, with the kaṇḍa's recitation
formula and closing line); `books.py` `built` [1–22], so **all 22 pages of the Pārājikapāḷi are built**; the contents
and home pages; page 18 now links on to page 19. Computed ledes until the hand-written parts.

**Every row read by its ends** (the lesson of part 2): a script printed each row's first and last CST lines beside its
first and last Buddha Jayanthi entries, and compared their first and last words, on all four pages; every row's ends
are the same passage in both but at §585–586. Buddha Jayanthi's bracketed marks “[මූලපඤ්ඤත්ති.]” and
“[දුතියපඤ්ඤත්ති.]” stay where it puts them (at the end of the rule's row and the head of the next), as on pages 4–10.
**Every flagged row read in both Pāli texts** (`tools/align_view.py` and a word-level difflib listing; recorded in
`tools/tr_spec.py`):
- Page 19 §447 (0.79): CST writes out the second and third statements (“Sā ce evaṃ vadeyya …”) that Buddha Jayanthi
  gives in short (“-පෙ-”).
- Page 21 §555 (ending 0.50): CST's last sentence “Aññena kataṃ paṭilabhitvā paribhuñjati, āpatti dukkaṭassa.” is not
  in Buddha Jayanthi's Pāli; its Sinhala translates it (TLK-008).
- Page 21 **§585–586 one row** (`bjt_join`, a note under the row): Buddha Jayanthi's paragraph 5 begins with §585's
  last sentence (“Tena sammatena bhikkhunā animittaṃ katvā pātetabbaṃ …”) and goes on into §586's grades of
  perception; the aligner had left §586 only the closing line.
- Page 21 §592, page 22 §635 (0.64, 0.78): short paragraphs; the closing line without CST's ordinal.
- Page 22 §662 (0.57, ending 0.50): the same recitation formula; Buddha Jayanthi adds a bracketed summary verse of the
  thirty rules (not in CST) and closes “Tiṃsakaṃ niṭṭhitaṃ” for CST's “Nissaggiyakaṇḍaṃ niṭṭhitaṃ”.
- Page 20: nothing flagged.

**Tool change.** `plant_test.py`'s rule-heading plant puts “ක” in place of a heading's fourth letter; on page 19 that letter is already “ක”, so the plant changed nothing and the test stopped on its own assert. It now plants “ග” in that case. No other plant changed.

**Checked.** `gen_text` (every CST paragraph and Buddha Jayanthi unit used once, every flagged row read);
`check_site` BAD 0 (60 pages); `plant_test --pages=prj:19,prj:21,prj:22` 33 of 33 planted errors caught (the
footnote plant skipped: these pages' Sinhala has no footnote); Playwright, pages 21, 22 and the contents page at 1280
and 390 px: no horizontal overflow; page 21 looked at.

**New source errors** (logged, not fixed, not reported): TLK-008 (§555: Buddha Jayanthi's Pāli lacks the sentence its
Sinhala translates), TLK-009 (§662: “රුජිය්ඤචෙව” for “රූපියඤ්චෙව” in its bracketed summary verse). Both in Buddha
Jayanthi's Pāli, which the pages do not show.

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and all 22
pages of the Pārājikapāḷi (text only), for your merge into `main` when you wish.

**Next.** `prj`, step `parts`, part 1: the hand-written parts of pages 1–6 (the Verañjakaṇḍa, the four pārājikas and
the Sukkavissaṭṭhi; quotes `tools/q/prj<n>.py`, keys `SPR<n>_<k>` and `PRJ<n>_<§>_PRJ<n>`).

## 2026-12-08 — Pārājikapāḷi (`prj`): hand-written parts, part 1 (pages 1–6, the Verañjakaṇḍa, the four pārājikas and the Sukkavissaṭṭhi)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**Built.** For pages 1–6 the English title, lede and summary (`src/prj/vagga-1.json` … `vagga-6.json`) and the notes
band (`src/prj/band-1.html` … `band-6.html`: four blocks each, all **close**), with 57 quotes copied by
`tools/add_sources_vin.py` from `tools/q/prj1.py` … `prj6.py` (310 in `sources.json`; keys `SPR<n>_<k>` and
`PRJ<n>_<§>_PRJ<n>`). Titles: “The Chapter at Verañjā (Verañjakaṇḍa)”, “The First Pārājika: Sexual Intercourse
(Paṭhamapārājika)”, “The Second Pārājika: Taking What Is Not Given (Dutiyapārājika)”, “The Third Pārājika: Taking a
Human Life (Tatiyapārājika)”, “The Fourth Pārājika: Claiming Superhuman States (Catutthapārājika)”, “The First
Saṅghādisesa: Emission of Semen (Sukkavissaṭṭhisikkhāpada)”. Ledes 137–150 words, summaries 26–30. Drafted by four
agents from `docs/BRIEF.md` (pages 1+4, 2, 3, 5+6), each reading its pages' whole Pāli and the commentary labels used.
The bands' points: page 1 the famine words (§16), a pattha of pulaka and why the bhikkhus pounded it, why Buddhas
question, the āsavaṭṭhānīyā dhammā and when a rule is laid down (§21); page 2 wishing to give up the training is not
giving it up (§45, §51), a sesame seed's size (§55), consent at any of four moments (§58), the half-eaten corpse and
the thera Upatissa (§59–60, §73); page 3 what a pāda is (§88, §92), the six words for taking and the groups of five,
a deposit kept back (§112), taking on trust (on §131, §146); page 4 the human being from the kalala on (§172), the six
means of killing, two not in the text (on §172, §173–174), the pit and which volition decides, with the
Mahāaṭṭhakathā's, Mahāpaccarī's and the elders Upatissa's and Phussadeva's views as theirs (§176), praise of death
out of compassion (§180, the qualification quoted); page 5 overestimation (§196), when the offence falls (§198), the
aspects of the lie (§200), claims not made of oneself (§220, §223); page 6 the intention in a dream (§235), emission as
moving from its place and the three teachers (§237, the qualification quoted), two thousand offences (on §240), the
three factors (§262).

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`, each reading the whole Pāli of its pages and every
quoted label in full; every change read by the lead against the Pāli or the quote):
- Pages 1 and 4, 13 changes: lede 1 drops “before any rule is laid down” (an inference), “some five hundred”
  (pañcamattehi), “that one’s head would split” without “in the world”, Uttarakuru “for alms” (§17), the holy life of
  some Buddhas lasting long “and others’ not” (§18–20); lede 4 “cases with and without the intention to kill” (not all
  end in death); band 1 dvīhitikā as striving (īhita) going two ways, the crop “even when well prepared”, “tickets
  (salākā)”, §21's four greatnesses as parallel, the blame falling on the teacher not the rule, the intro's
  “greatness in seniority”; band 4 the yakkha/peta case is of a pit dug for no one in particular.
- Page 2, 3 changes: the lede gives all the final rule adds (sikkhāsājīvasamāpanno too); block 3 “enemies
  (bhikkhupaccatthikā)” left neutral (the commentary takes them as bhikkhus, not quoted); block 4 “Further on in the
  same passage the commentary sums up” (the quoted sentence does not end its discussion).
- Page 3, 1 change: “twenty-five takings” dropped (the count stands outside the quoted words).
- Pages 5 and 6, 3 changes: lede 5 “the hearer’s dwelling or requisites” (§220–221, “yo te vihāre vasi”), one word cut
  to stay at 150; lede 6's first sentence plainer.
- The lead, 2 more: lede and summary 4 “weapon-bringer (satthahāraka)” for “knife-bringer” (§172 glosses it as sword,
  spear, stone, poison, rope …); lede 1 “to let the Saṅgha go to Uttarakuru” (Moggallāna's own words).
- Left as they are: SPR4_02, SPR6_03, SPR6_04 and SPR3_06 cited under the commentary's own label (172, 240, 131) beside
  the paragraph the note names; page 5's lede “claims misspoken” for §215–219 (a lie naming another state than meant);
  page 6 block 2's reading of the run-on sentence “sā ca kho nimitte upakkamantasseva …” (the natural reading).

**Checks.** `check_site` BAD 0 (60 pages; it re-copies every quote); every key of `tools/q/prj1–6.py` used in its band
and no other; `plant_test --pages=prj:2,prj:5` 22 of 22 planted errors caught; Playwright, pages 1–6 at 1280 and 390
px: no horizontal overflow, four blocks and 8–11 quotes on each.

**New source errors** (logged, not fixed, not reported; each counted once in the XML): in `vin01m` CST-068 (§71
“parājika’’nti”), CST-069 (§125 “dukkaṭasa”), CST-070 (§160 “orocesuṃ”), CST-071 (§88 “brāhmacārino”), CST-072 (§174
“voropetti”), CST-073 (§182 “anāpati”), CST-074, CST-075 (§184, §185 “bhikkhu” with a plural verb; readings), CST-076
(§211 “Tīkārehi”), CST-077 (§244 “muccatti”); in `vin01a` CST-078 (on §55 “Yo nittena”), CST-079 (on §200
“taṃññaṇatā”), CST-080 (on §238 “payaogena”), CST-081 (on §240 “samevekkhitvā”), CST-082 (on §138
“paacchannāvahāra”). None touches a quoted claim. Noticed and not logged: missing spaces in the commentary (on §220,
225, 226, 236–237), a missing comma at §58, §104's stray comma, §146 “kiṃ citto”, §256 “nīla…”.

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and the
Pārājikapāḷi's 22 pages (pages 1–6 with their English parts), for your merge into `main` when you wish.

**Next.** `prj`, step `parts`, part 2: pages 7–12 (Kāyasaṃsagga … Vihārakāra).

## 2026-12-08 — Pārājikapāḷi (`prj`): hand-written parts, part 2 (pages 7–12, the Kāyasaṃsagga … Vihārakāra)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**Built.** For pages 7–12 the English title, lede and summary (`src/prj/vagga-7.json` … `vagga-12.json`) and the notes
band (`src/prj/band-7.html` … `band-12.html`: four blocks each, all **close**; page 12's last block says one sentence
is our reading), with 50 quotes copied by `tools/add_sources_vin.py` from `tools/q/prj7.py` … `prj12.py` (360 in
`sources.json`). Titles: “The Second Saṅghādisesa: Bodily Contact (Kāyasaṃsaggasikkhāpada)”, “The Third Saṅghādisesa:
Lewd Speech (Duṭṭhullavācāsikkhāpada)”, “The Fourth Saṅghādisesa: Ministering to One’s Own Desire
(Attakāmapāricariyasikkhāpada)”, “The Fifth Saṅghādisesa: Acting as a Go-between (Sañcarittasikkhāpada)”, “The Sixth
Saṅghādisesa: Building a Hut (Kuṭikārasikkhāpada)”, “The Seventh Saṅghādisesa: Building a Dwelling
(Vihārakārasikkhāpada)”. Ledes 135–150 words, summaries 29–30. Drafted by four agents (pages 7+8, 9+12, 10, 11), each
reading its pages' whole Pāli and every commentary label it used. The bands' points: page 7 hand and braid, counting
by effort and many women held at once, the woman who touches the bhikkhu (§279), the mother (§281); page 8 a woman able
to understand, when the words “reach the head” and the six terms offences on their own, collarbone and knee (§286),
speaking for the meaning and its limit (§287); page 9 attakāma read two ways, only words bearing on intercourse, the
requisite of medicine, Udāyī as the first offender; page 10 accepting, investigating, reporting back, a message told
to someone else (Mahāpaduma's and Mahāsuma's views, the commentary's verdict quoted), many offences at once,
nālaṃvacanīyā; page 11 the measure and the Sugata span, sārambha and aparikkamana (the Kurundī's view attributed), the
last lump of plaster, the grass hut (the other commentaries' view attributed); page 12 vihāra as one dwelling, the
shrine tree and “one-faculty”, why “large”, how the rule differs from the hut rule.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`; every change read by the lead):
- Pages 7–8, 2 changes: page 7 block 3 gives all three verbs (feels the contact, consents to it and experiences it);
  block 4 “should bring up a boat” (upasaṃharitabbo). Page 8 unchanged.
- Pages 9 and 12, 3 changes: band 9 medicine “as the physician’s work, allowed by him, whatever suits the sick”; band
  12 “largeness of size” (pamāṇamahattaṃ); band 12's last block word by word (“the mere having of an owner, the absence
  of origination from doing (kiriyato) and of a fixed measure … a loss of tetrads”), the link to §372 said to be our
  reading.
- Page 10, 2 changes: block 1 “by speaking in any way (… ) or by a nod of the head or the like”; intro “a message told
  to someone other than the woman” (not “the wrong person”). Mahāsuma's view as the one called well spoken: confirmed.
- Page 11, 7 changes: lede names the two acts (§350–352) and the grades (§353); block 1 the §353 sentence whole (site
  not marked out or over the measure, the offence rising at the last lumps); block 2 the text's own places with the
  Pāli beside them, the clearing allowed only for the first six creatures, elephants' feeding grounds barred.
- The lead, 3 more: lede 12's cases sentence now says what §372–378 assign (a site not marked out the saṅghādisesa,
  disturbance and no room to go round a dukkaṭa each; the reviewer had noted the rule's wording might mislead); lede 9
  “She and other women complain, and the bhikkhus censure him” (§290); lede 10 §338 and §339 told apart (§339 keeping
  the message going and coming), three phrases cut to stay at 150.
- Left as they are: page 7 SPR7_03 cited under the commentary's own label §273 though on §277's words; page 8's three
  terms of abuse kept in Pāli; page 11 “seven places of danger” not listed (whether the last item is inside the seven
  is not certain); page 12 anārambha/sārambha as “free of disturbance / with disturbance” (§371 defines sārambha by
  creatures and dangerous places; a closer English could be chosen later).

**Checks.** `check_site` BAD 0 (60 pages; it re-copies every quote); every key of `tools/q/prj7–12.py` used in its
band and no other; `plant_test --pages=prj:7,prj:10` 20 of 20 planted errors caught; Playwright, pages 7–12 at 1280 and
390 px: no horizontal overflow, four blocks and 8–9 quotes on each.

**New source errors** (logged, not fixed, not reported; each counted once in the XML): in `vin01m` CST-083 (§269
“Assosuṃ kho bhikkhu tassa”), CST-084 (§297 “bhujjittha”), CST-085 (§308 “pituraakhatañca”, as CST-067), CST-086 (§338
“itthi vimaṃsā”), CST-087 (§360 “dukkāṭanaṃ”), CST-088 (§362 “dukkāṭānaṃ”); in `vin01a` CST-089 (on §269
“uṭṭhārattatā”), CST-090 (on §269 “soṃ ekakiccampi”), CST-091 (on §271 “saṅkhepana”), CST-092 (on §271
“avasesasasarīrassa”), CST-093 (on §273 “Kāyappaṭibaddhenakaāyappaṭibaddhavāre”), CST-094 (on §287 “ubhattobyañjanāsi”,
inside SPR8_04), CST-095 (on §291 “Idhāni”, inside SPR9_02), CST-096 (on §340 “uṃpāsikā”), CST-097 (on §348–349
“alapo”), CST-098 (on §353 “lempantassa”), CST-099 (on §364 “ānāpattiyeva”). None touches a quoted claim. Noticed and
not logged (spacing or doubtful): the commentary's “āpattibheda dassanatthaṃ” (§338), “Rajjavatthusmiṃ” (§282),
“Ubbhajāṇumaṇḍala” without “nti” (§286), “cha ṭhānānisattānuddayāya” and “Kurundiyaṃpana” (§353, §363), and a broken
line before “Akāsi” (§341); `vin01m` §300 “taṃ vasiṃ” (perhaps for vesiṃ; not certain).

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and the
Pārājikapāḷi's 22 pages (pages 1–12 with their English parts), for your merge into `main` when you wish.

**Next.** `prj`, step `parts`, part 3: pages 13–18 (Duṭṭhadosa … Kuladūsaka).

## 2026-12-08 — Pārājikapāḷi (`prj`): hand-written parts, part 3 (pages 13–18, the Duṭṭhadosa … Kuladūsaka)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**Built.** For pages 13–18 the English title, lede and summary (`src/prj/vagga-13.json` … `vagga-18.json`) and the
notes band (`src/prj/band-13.html` … `band-18.html`: four blocks each but page 17's three; all **close** but page 16's
last, a **reading**), with 52 quotes copied by `tools/add_sources_vin.py` from `tools/q/prj13.py` … `prj18.py` (412 in
`sources.json`). Titles: “The Eighth Saṅghādisesa: A Groundless Charge from Hatred (Duṭṭhadosasikkhāpada)”, “The Ninth
Saṅghādisesa: The Second Charge from Hatred (Dutiyaduṭṭhadosasikkhāpada)”, “The Tenth Saṅghādisesa: Splitting the
Saṅgha (Saṅghabhedasikkhāpada)”, “The Eleventh Saṅghādisesa: Following One Who Splits the Saṅgha
(Bhedānuvattakasikkhāpada)”, “The Twelfth Saṅghādisesa: Being Difficult to Admonish (Dubbacasikkhāpada)”, “The
Thirteenth Saṅghādisesa: Corrupting Families (Kuladūsakasikkhāpada)”. Ledes 145–149 words, summaries 25–30. Drafted by
four agents (pages 13, 14+16, 15+17, 18), each reading its pages' whole Pāli and every commentary label it used. The
bands' points: page 13 duṭṭho/doso (corrupted and corrupting), groundless from the accuser's side, accusing and having
another accuse (by messenger or letter not the full offence), the seven intentions and speaking without leave; page 14
how the accusers were questioned, the goat as a matter of another class, point and pretext (the pretext of birth), the
pretext of offence; page 15 why the five points were refused, fish and meat pure in three ways, united in mind and body,
how far the duty of those who hear reaches (the half-yojana rule reported from the Aṭṭhakathā); page 16 followers and
partisans, why one, two or three, the partisans' words and the reply, the lesser offences that subside (page 15's
commentary on §414, `SPR15_414_PRJ16`, with both elders' views); page 17 “ours is the Buddha”, the qualities that make
one difficult to admonish, the recitation and speaking in accordance with the Dhamma; page 18 the resident bhikkhus of
Kīṭāgiri (āvāsika against nevāsika), how families are corrupted (a flower given is a dukkaṭa), what the admonition is
about, paṭhamāpattikā and yāvatatiyakā.

**Citation of §442.** `vin_text.prj_part` puts the commentary on the recitation formula (§442, under its own heading
“Nigamanavaṇṇanā” after the Kuladūsaka's closing line) into page 18's part and would cite it as
“Kuladūsakasikkhāpadavaṇṇanā §442”; the two §442 quotes carry their own citations (“Pārājika, Saṅghādisesakaṇḍa §442”,
“Samantapāsādikā, Pārājikakaṇḍa-aṭṭhakathā, Saṅghādisesakaṇḍa, Nigamanavaṇṇanā §442”). The same holds for page 5's
§233 (not quoted); a later run may teach `prj_part` the Nigamanavaṇṇanā.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`; every change read by the lead):
- Page 13, 5 changes in the lede (latecomers lodged by the light of the fire element, §382, the blazing finger dropped;
  “served poorly”; “admit urging her”; the rule's “questioned or not”, not “found”; §389 graded by intent too) and one
  in the band (“alone has it, for each utterance”, the commentary's codāpakasseva).
- Pages 14 and 16: page 14 unchanged; page 16 lede “takes up their wish and preference, knows and speaks for them, and
  they accept it” (§418's own words; “knows their wishes” was the commentary's gloss), three trims; band block 3 “it is
  acceptable to them too”, “let us do so”; block 4 relabelled **reading** (“the first rule” read as the tenth
  saṅghādisesa, the comment on §414 taken to hold here).
- Pages 15 and 17: page 15 lede, the refusal gives both sides of each pair (§409), two trims; band intro “bhikkhus who
  hear of one striving to split the Saṅgha”; page 17 block 3 “leads to what is pleasing” (pāsādikabhāva-).
- Page 18: lede “a bhikkhu who spent the rains in Kāsī”, “sends word through him”, three trims.
- The lead, 1 more: page 16's lede named Kokālika, Kaṭamodakatissaka, Khaṇḍadeviyā's son and Samuddadatta as four;
  “kaṭamodakatissako khaṇḍadeviyā putto samuddadatto” may be three persons (Samuddadatta Khaṇḍadevī's son), so “Kokālika
  and his companions”, as page 15's lede.
- Left as they are: page 15 and 17 commentary labels one off from the mūla paragraphs they discuss (cited by the
  commentary's own labels, as always); page 17's lede gives one of Channa's two similes; page 18's lede leaves out the
  many bhikkhus with Sāriputta and Moggallāna (§433) and those who leave or disrobe (§435); page 14 §395 “seen and the
  like” for diṭṭhādino.

**Checks.** `check_site` BAD 0 (60 pages; it re-copies every quote); every key of `tools/q/prj13–18.py` used in its
band; `plant_test --pages=prj:13,prj:16` 18 of 18 planted errors caught; Playwright, pages 13–18 at 1280 and 390 px: no
horizontal overflow, 3–4 blocks and 6–11 quotes on each.

**New source errors** (logged, not fixed, not reported; each counted in the XML): in `vin01m` CST-100 (§380
“anupattaṃ”), CST-101 (§426 “Bhikkhū paneva”, inside PRJ17_426_PRJ17), CST-102 (§425 “bhikkhuṃ” as subject), CST-103
(“kātuna”, twice: §406 and page 10; a reading), CST-104 (§433 “sañcissantipi”), CST-105 (§433 “akāsepi”); in `vin01a`
CST-106 (“mettiyabhumajak-”, three times), CST-107 (“senāsenāni”), CST-108 (“mandapuñatāya”), CST-109 (“aññaṃ bhikkhu
āṇāpeti”, inside SPR13_04), CST-110 (“sabbappakāreṇāpi”, inside SPR13_03), CST-111 (“Esava nayo”), CST-112
(“ubhatobyañjanakaosī”), CST-113 (“ganthānādīsu”), CST-114 (“Mātāpitūnnaṃ”), CST-115 (“mātāpitūnaṃñca”). None touches a
quoted claim. Noticed and not logged (spacing, quotation marks or uncertain): `vin01m` §380 quotation marks, §389
“anajjhāpanno tañce”, §405 “brahmacariyācāveyyanti” (not found as one string in the XML), §411 “paggaṇheyya ,”, §427 a
stray ‘‘; `vin01a` “kattā dhāsi” (§384), “ehīti” (§385–6), “hetthādhippāyabheda” (§389), “aññaṃpaṭicaraṇatā” (§425–6),
“vanatthāyaca”, “pave setvā” (§431, 435), §433 and §414 unmatched quotation marks, “abhietabbo” (§442), “Bāhulikoti”
(§410), “āpattaññabhāgiyañca” (§406).

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and the
Pārājikapāḷi's 22 pages (pages 1–18 with their English parts), for your merge into `main` when you wish.

**Next.** `prj`, step `parts`, part 4: pages 19–22 (the Aniyatakaṇḍa and the Nissaggiya's three vaggas).

## 2026-12-08 — Pārājikapāḷi (`prj`): hand-written parts, part 4 (pages 19–22, the Aniyatakaṇḍa and the Nissaggiya's three vaggas); the book's hand-written parts done

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**Built.** For pages 19–22 the English title, lede and summary (`src/prj/vagga-19.json` … `vagga-22.json`) and the
notes band (`src/prj/band-19.html` … `band-22.html`: four blocks each, all **close**), with 38 quotes copied by
`tools/add_sources_vin.py` from `tools/q/prj19.py` … `prj22.py` (450 in `sources.json`). Titles: “The Chapter on the
Aniyatas (Aniyatakaṇḍa)”, “The Chapter on Robes (Cīvaravagga)”, “The Chapter on Silk (Kosiyavagga)”, “The Chapter on
Bowls (Pattavagga)” (CST's vagga names; page 20's closing line calls it “Kathinavaggo”, the heading and the commentary
Cīvaravagga). Ledes 148–150 words, summaries 28–30. Drafted by four agents, one a page, each reading its page's whole
Pāli and every commentary label it used (the first agent was sent a brief with unfilled placeholders and wrote
nothing; it was sent again filled). The bands' points: page 19 privacy to the eye (who makes the sitting no offence:
a discerning man within twelve cubits), the trustworthy lay woman (a stream-enterer) and the acknowledgement, being
dealt with for the sitting (the pācittiya), the not-concealed seat (the Mahāpaccarī reported); page 20 the eleventh
dawn and counting robes, a hand's reach and the abbhantara, “at most an inner and an upper robe”, one reminder for two
standings; page 21 the black, white and tawny parts, wool thrown beyond three yojanas (the Kurundī's contrary view
reported), what gold and silver are, trading and an allowable exchange; page 22 the three sizes of bowl and the nine
bowls, cracks and mends, the use of the medicines over seven days, a gain dedicated to the Saṅgha.

**Independent reviews** (four fresh agents, `docs/REVIEW_BRIEF.md`; every change read by the lead):
- Page 19, 3 changes in the band: intro “whose presence makes such a sitting no offence”; block 1 “not only at the
  door, but also one sitting within twelve cubits” (the commentary's own words; “anywhere” dropped); block 4 the
  Mahāpaccarī's view reported, not stated.
- Page 20, 5 changes in the lede: the kathina condition only over rules 1–3 (§462, 475, 499); rule 7 “offered many
  robes” (§523); trims.
- Page 21, 3 changes: lede “various kinds of buying and selling” (§594); summary “having it washed” (§577); band
  “makes it fall outside” (bahi pāteti).
- Page 22, 7 changes in the lede: Pilindavaccha's following (§621) stores the medicines; rule 7 “and reward them”
  (§642); trims; and “exchange a bowl … for a new one” for cetāpeyya.
- The lead, 1 more: page 22's rule 2 back to the word-analysis's own sense, “ask for (cetāpeyya) a new bowl while his
  has fewer than five mends” (§613 “Cetāpeyyāti viññāpeti”), “at Sāvatthī” cut to stay within 150.
- Left as they are: page 19 Visākhā's first words to Udāyī compressed (§443, §452); page 20 “stipulate a finer robe”
  (§528, §533); page 21 “saussāhattā” left untranslated in the band, “carry … beyond three yojanas” without “even if
  there is no one to carry it” (§572); page 22 “a quarter as much other food” (§602, a reading of catubhāgaṃ in the
  commentary's sense, inside the note only).

**Checks.** `check_site` BAD 0 (60 pages; it re-copies every quote); every key of `tools/q/prj19–22.py` used in its
band and no other, seven strength spans a band (intro's three and one a block); `plant_test --pages=prj:19,prj:22` 22
of 22 planted errors caught; Playwright, pages 19–22 at 1280 and 390 px: no horizontal overflow, four blocks and 8–11
quotes on each.

**New source errors** (logged, not fixed, not reported; each counted once in the XML): in `vin01m` CST-116 (§459
“Tene”), CST-117 (§517 a stray “2”), CST-118 (§527 “ujjhāyyanti”), CST-119 (§534 “agāra ajjhāvasanti”), CST-120 (§538
“taṃ cīvara abhinipphādeyya”), CST-121 (§539 “Pañcakkhatuṃ”, inside PRJ20_539_PRJ20), CST-122 (§572 “uppajjayyuṃ”),
CST-123 (§451 a sentence of the second tetrad marked centred and broken before “Kāretabbo.”); in `vin01a` CST-124 (§462–3
“cīvaruppādadivasaena”, inside SPR20_01), CST-125 (§608 “Ettāvattā”), CST-126 (§622 “katanavavīte”), CST-127 (§622
“chaṭṭhasattāmadivase”), CST-128 (§623 “dasamanaussa”), CST-129 (§625 “vuccatti”), CST-130 (§627 “Viññatiṃ”). None
touches a quoted claim. Noticed and not logged (spacing, markup or uncertain): `vin01m` §445 “raho</hi>nāma” twice,
§534 “cetāpannehi</hi>ti”, §517 “bhumattharaṇaṃ”, §593 “Nāha dassāmī”, §591's first tetrad of cases (a nissaggiya
also for arūpiya; perhaps the edition's reading); `vin01a` “idaṃsikkhāpadaṃ” (§453), “Sattabbhantarā</hi>tiettha”
(§489), “bhikkhū … uṭṭhāpeti” (§477–8), “akappiyamaṃsāna vasā” (§623).

**For the owner.** Nothing to decide. `autopilot` holds the whole Bhikkhunīvibhaṅga and Pācittiyapāḷi, and the
Pārājikapāḷi's 22 pages, all now with their English parts (guides and maps to come), for your merge into `main` when
you wish.

**Next.** `prj`, step `guides`, part 1: draw `data/divisions/prj.json` for all 22 pages, then up to 30 guides from
page 1.

## 2026-12-08 — Pārājikapāḷi (`prj`): guides, part 1 (divisions for all 22 pages; guides of pages 1–3)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**Divisions** (`data/divisions/prj.json`, drawn by the lead from every row's opening and word count): page 1 five parts
(§1, 11, 16, 18, 22); page 2 ten (§24, 31, 37, 40, 45, 51, 55, 61, 67, 73; at CST's subheads Sudinnabhāṇavāra,
Makkaṭīvatthu, Santhatabhāṇavāra, Vinītavatthu and inside them); page 3 eleven (§84, 87, 90, 93, 102, 114, 122, 132,
142, 151, 157); page 4 seven; page 5 ten; pages 6, 7 and 13 four; pages 10 and 11 six; page 18 three; pages 8, 9, 12,
14–17 (590–1,250 words) one guide `g`; pages 19–22 one per rule heading (2, 10, 10, 10). 109 guides; parts of 245–1,057
words. `guides_in_progress` set. Three names sharpened after drafting (page 2 g5, page 3 g8, g9: what the units hold).

**Guides.** 26 (`data/breakdowns/prj/1–3/`), drafted by five agents (one each: page 1; page 2 g1–5; page 2 g6–10;
page 3 g1–7; page 3 g8–11; private scratch directories), every file passing `bd_vin.py checkfile`. `checkfile` wants
a unit's `title` to be CST's section subhead where one stands over it (page 2: Sudinnabhāṇavāro, Makkaṭīvatthu,
Santhatabhāṇavāro, Vinītavatthu; page 3 g8–11: Vinītavatthu), not the rule's heading: followed.

**Independent reviews** (five fresh agents, `docs/REVIEW_BRIEF.md` §3; every change read by the lead):
- Page 1, 15 changes: tapassī “an ascetic” (his explanation: tapanīya states abandoned), apagabbha “free of the womb”;
  “eight terms of blame” → “eight further charges” (the text puts them as questions); the flow on the eight corrected
  (three are what he teaches, one what he recoils from); §11 “alone” (ekova) for “first”; causal “through/from”
  removed; §16 setughāta added; §19 the past Buddhas' little sutta, geyya …; §21 “nirabbudo …” for “not yet appeared”;
  §23 the route by Payāgapatiṭṭhāna.
- Page 2 g1–5, 14 changes: kalandaputta not “son of the village”; paggaha “handouts”; the friends win the consent
  (§29); the mother has the gold heaped, the father uncovers it (§33–34); §34 nātikaḍḍheyyāsi restored; the third
  request is for a seed (§35–36); §36 “the two of them (ubho)”; §38–39 appasāda “lack of faith”; §40 the bhikkhus
  hide and watch.
- Page 2 g6–10, 14 changes: ravāya “as a cry” (not “mere”); §51 thirteen after the Buddha (14 counted by script, the
  lead); §58 consent given stage by stage as the text sets it, not “any moment”; §61 “in short”; §74–77 “lying down”,
  the two wind-stiffened cases not made a rule; g10 inShort corrected (a body mostly eaten away is a thullaccaya).
- Page 3 g1–7, 4 changes: §90 “gives the rule again” (not “final”); §92 “the earlier one”; §112 “I have not taken
  it”; §118 “goods that have been brought”. Every grading of §85, 94–130 and the g7 table confirmed.
- Page 3 g8–11, 19 changes: not every case has remorse; the rulings given in short stated once, after the last case
  (§134, 143, 153: the compassion releases not made pārājika); §150 whose supporting family; §152 āmisa “a gift”; §155
  no “all”; §158–159 no offence at all, §161 “no pārājika”; §157 not “gave”; §158 Upāli's ruling in the flow.
- Left as they are: §131's bracketed “(khittacittassa vedanāṭṭassa)” (with CST's note) not in the guide's list of
  non-offences; §113 rājagga “subject to the king's toll” (not in DPD, from the context); §76 “steps on her and pushes
  her over”; §157 “sā” read as Thullanandā; §142 sakkhali “biscuits”.

**Checks.** `bd_vin check` 0 problems; `check_site` BAD 0 (60 pages); `plant_test --pages=prj:2,prj:3` 22 of 22;
Playwright, pages 1–3 at 1280 and 390 px with every guide open: no horizontal overflow (5, 10, 11 guides).

**New source errors** (logged, not reported; counted once in the XML): CST-131 (§71 “āpanno parājika’’nti”), CST-132
(§41 “etamatthaṃ arocesuṃ”). The drafters' §160 “orocesuṃ” is CST-070 already.

**For the owner.** Nothing to decide.

**Next.** `prj`, step `guides`, part 2: pages 4–9 (27 guides).

## 2026-12-08 — Pārājikapāḷi (`prj`): guides, part 2 (pages 4–9)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**Guides.** 27 (`data/breakdowns/prj/4–9/`): the third pārājika's seven parts, the fourth's ten, the Sukkavissaṭṭhi's
four, the Kāyasaṃsagga's four, the Duṭṭhullavācā and Attakāmapāricariya one guide `g` each (titled “Addressing a woman
with lewd words”, “Praising to a woman the service of one’s own desire”). Drafted by six agents (private scratch
directories), every file passing `bd_vin.py checkfile`.

**Part names changed** (`data/divisions/prj.json` and the guides' `titleEnglish`), to what the units hold: page 4 g3
“The words of the rule; killing with one’s own hand or by command; praising death” (§174 explains only sāmaṃ and
adhiṭṭhāya; “messenger” only in §175); page 5 g4 “Each superhuman state alone; the first and second jhānas paired with
the others” (§207 takes each state alone, “Suddhikaṃ”), g5 “The further pairs, and the states taken together up to
seven ways”; page 7 g1 “Udāyī, the brahmin and the brahmin woman; the rule and its words” (§269: one brahmin and his
wife), g3 “Touching with what is connected to the body; being touched by a woman” (the unit's order).

**Independent reviews** (six fresh agents, `docs/REVIEW_BRIEF.md` §3; every change read by the lead):
- Page 4 g1–4, 2 changes: §179 the arrangement and sign cases given as printed (no offence for the instigator when
  done before or after); §174's second chain, both commands a dukkaṭa. Settled: satthahāraka “deadly weapon” (§172's
  list); §176's grading table cell by cell.
- Page 4 g5–7, 5 changes: §182 “the Āḷavī bhikkhus' building site” (not a place); a table row removed that put the
  §183 throwing cases under “not intending death”; §187 maddassu “press it”; §192 no posture invented; a flow step
  renamed. The abridged “kālamakāsi…pe… na kālamakāsi” cases give only the printed ruling throughout.
- Page 5 g1–5, about 12 changes: vinidhāya bhāvaṃ “concealing state” (not “intention”; DPD bhāva), carried by the lead
  to g6–g7; “(yet saying)” removed (§198); ukkheṭita/samukkheṭita “driven off” (DPD); §198 both “Whoever” and “bhikkhu”
  in short; pubbevassa hoti “it occurs to the speaker beforehand”.
- Page 5 g6–10, 11 changes: §222's summary verse followed in its own order; §227 abhirati “delight”; §230 the four
  further sights only “in short” (the text prints the Kassapa sentence for the bhikkhu and the sāmaṇerī alone); the
  “mine too” cases' reading made the standard one (the bhikkhu who answered); a sick bhikkhu's boast a thullaccaya.
- Page 6, 11 changes: the bound wheel begins at §241; purposes and roots no longer confused (§242); §250–251 only what
  is printed; g4: a saṅghādisesa for emission stated only where the text prints it (§263 hot water, §265), elsewhere
  “given in short”; dream, sensual thought and not intending as three separate rulings.
- Pages 7–9, about 20 changes: sāratto (masculine) the bhikkhu's lust, not the woman's; every abridged perception run
  marked “in short”; §275's two paṇḍaka cells (two thullaccayas) in the inShort; §279 āviñchi “pulled”; §282
  bāhāparamparāya “by the arm”, paṇāmeti “pushes away”; §289 “not sown again”, the saṅghādisesa only where sexual
  intercourse is named; page 9's animal row a dukkaṭa as printed after its run, the man's run no offence printed.
- Left as they are: §181 paṭikkamanaṃ haritvā “brings it back” (perhaps “to the dining hall”); §219
  “Vatthukāmavārakathā” read as “meaning to say”; §265 whose emission (kept neutral); §295 vijāyinī “able to bear”;
  page 6's highlighted saṅghādisesa cell.

**Checks.** `bd_vin check` 0 problems; `check_site` BAD 0 (60 pages); `plant_test --pages=prj:5,prj:8` 21 of 21;
Playwright, pages 4–9 at 1280 and 390 px with the guides shown: no horizontal overflow (7, 10, 4, 4, 1, 1 guides).

**New source errors.** None (§211 “Tīkārehi” is logged already; §182 “anāpati” and §174 “voropetti” noticed by the
drafters, not yet checked for a log entry: to be read in the source by the maps run).

**For the owner.** Nothing to decide.

**Next.** `prj`, step `guides`, part 3: pages 10–18 (24 guides).

## 2026-12-08 — Pārājikapāḷi (`prj`): guides, part 3 (pages 10–18)

**Sources.** tipitaka-xml a397b37, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (unchanged); the data of bhi 1–15,
pct 1–12 and prj 1–22 regenerated at the start: no change.

**Guides.** 24 (`data/breakdowns/prj/10–18/`): the Sañcaritta's six parts, the Kuṭikāra's six, the Vihārakāra one `g`,
the Duṭṭhadosa's four, the Dutiyaduṭṭhadosa, Saṅghabheda, Bhedānuvattaka and Dubbaca one `g` each, the Kuladūsaka's
three (77 of the book's 109). Drafted by four agents (parallel rules to one agent: 10; 11–12; 13–14; 15–18; private
scratch directories), every file passing `bd_vin.py checkfile`. The four admonition rules (15–18) share the wording of
bhi page 2 g7–g10, without yāvatatiyaka/nissāraṇīya (the bhikkhus' rules end only “no ce paṭinissajjeyya,
saṅghādiseso”); each non-offence list as its paragraph prints it (§416, 423 four kinds; §430, 441 two).

**Part names changed** (`data/divisions/prj.json` and the guides), to what the units hold: page 10 g2 “The rule; the
rogues in the park; the ten women and ten wives” (§303 names both), g3 “The women and wives defined; a man sends a
bhikkhu with a message (1)” (§304); page 11 g4 “Building or ordering a hut: the site, the measure, harm and access”
(§354–357), g5 “Directing how the hut is to be built: his duty and the builders’ offences” (§358–360).

**Independent reviews** (four fresh agents; every change read by the lead, the doubtful ones in the Pāli):
- Page 10, 9 changes: sajjita “well set up” (DPD); taṅkhaṇika “for the moment”; visaṃvādeti “fails in it”; §339's
  fourth case (neither way, no offence) added; §341 alaṃvacanīyā “separated” (not “formally”), one bhikkhu asked;
  “paṇḍake” singular and neutral; the decided cases “asleep, dead, gone away or not a woman”.
- Pages 11–12, about 18 changes: purisatthakara “worker” (DPD); uñchena paggahena “gleanings and handouts”; the
  nāga's second verse given in its own words; 11 g4's summary corrected (the rule names all four conditions) and read
  case by case against §354–357; the abridged message runs of §359, 360, 375 given only as printed (“and so on (in
  short)”); 12 g: “as for the hut built by begging” removed (another rule), the animals printed after …pe… in §371
  given. The lead changed kāruka's glossary meaning to “artisan; craftsman (here the builders)” (DPD has no “builder”).
- Pages 13–14, 13 changes: §382 eleven places, not “round Rājagaha”; §383 icchanti … dātuṃ “want to give”,
  Kalyāṇabhattika kept as a name with its sense in brackets; §384 “the wise (dabbā) do not clear themselves so”;
  §406 the view is the accuser's (“saṅghādisese saṅghādisesadiṭṭhi hoti”, read); 14 g's table row for §399 reworded
  (the same bhikkhu is charged). The §389 table checked cell by cell (16 cases).
- Pages 15–18, 8 changes: §409 gāmanta “neighbourhood of a village”; §424 “ours is the Buddha …”; §431 ekattharaṇā
  “on one spread”, the games counted (19, read by the lead); §432 homage “in my name”; §438 the second and third
  announcements both in short.
- Left as they are: §338 bahiddhā paccāharati “reports back outside”; §341 sammodanīyaṃ akāsi “brings about a
  reconciliation”; §389 okāsaṃ kārāpetvā “after asking leave”; §387 diṭṭhaṃ no kappeti “does not accept”; §417
  “jānāti no bhāsati” “he speaks for us”; §435 “na lomaṃ pātenti”, “na netthāraṃ vattanti” literal; §362's last case
  folded into the table.

**Checks.** `bd_vin check` 0 problems; `check_site` BAD 0 (60 pages); `plant_test --pages=prj:10,prj:15` 19 of 19;
Playwright, pages 10–18 at 1280 and 390 px with every guide shown: no horizontal overflow (6, 6, 1, 4, 1, 1, 1, 1, 3).

**New source errors** (logged, not reported; each read in the XML and counted): CST-133 (§391 “bhikkhuve”), CST-134
(§405 “brahmacariyācāveyya”), CST-135 (§420 “itthanāmo”), CST-136 (§300 “taṃ vasiṃ”), CST-137 (§345 “majjhima
yāmaṃ”), CST-138 (§353 a stray “vā”), CST-139 (§368 “bhikkhu sammanneyya”), CST-140 (§345: the paragraph breaks off
at “Atha kho,”; the story's narration of the flock seems missing; its check text occurs twice). The drafters' other
notes (§297 “bhujjittha”, §306/308 “-raakhata-”, §338 “itthi vimaṃsā”, §380 “anupattaṃ”, §406 “kātuna”, §425
“bhikkhuṃ”, §433 “sañcissanti”, “akāsepi”) are logged already; §399's unclosed quotation and §389's missing full stop
not logged (punctuation).

**For the owner.** Nothing to decide.

**Next.** `prj`, step `guides`, part 4: pages 19–21 (22 guides); then page 22 (10) and the maps.

## 2026-12-08 — Pārājikapāḷi (`prj`): guides, part 4 (pages 19–21)

**Sources.** tipitaka-xml 0b50d33 (new upstream commit since the last run), tipitaka.lk ff1c05c, pitaka.lk-archive
59271ad; the data of bhi 1–15, pct 1–12 and prj 1–22 regenerated at the start: no change (`git status` clean).

**Guides.** 22 (`data/breakdowns/prj/19–21/`): the two Aniyatas (with a table of the eight cases of §451 and §457:
the text says only “āpattiyā / nisajjāya / nipajjāya kāretabbo” or “na kāretabbo”, never naming the offence on a
case), the Cīvaravagga's ten and the Kosiyavagga's ten nissaggiyas, one guide per rule (99 of the book's 109). Drafted
by five agents (19 + 20 g1–g3; 20 g4–g7; 20 g8–g10; 21 g1–g5; 21 g6–g10; private scratch directories), every file
passing `bd_vin.py checkfile`. No part name changed.

**Independent reviews** (five fresh agents; every change read by the lead):
- 19, 20 g1–g3, 14 changes: kotthaḷī “an inner wall” (DPD), not “a sack”; §458 “thus I hold it” (dhārayāmi); §461
  Ānanda wants to give the extra robe to Sāriputta; §463 “at the least” (pacchimaṃ); “motion” not added to §464's
  words; §470 “a forfeited robe is not to be withheld” (for “not to be not given back”); §497 ussāpetvā “holds it up”;
  §500 the days 22–28 said to be given in short, no values implied; the two inShorts made exact. The Aniyata tables
  and 20 g2's place table (§478–494) checked cell by cell.
- 20 g4–g7, 7 changes: §503 what he gazes at (aṅgajāta); §508 Andhavana kept as a name, the meat/inner-robe contrast
  and the elephant simile given as printed; §517 the allowance's “labhitvā odahissāmi” added; §522 the bhikkhus'
  answer, paggāhikasālā “a hall” (the “shop” sense was the commentary's, removed from the glossary).
- 20 g8–g10, 10 changes (all in g10): the steward is pointed out, not given the fund; uddissa ṭhātabbaṃ “stand silent
  for it” (not “before him”); the messenger is not to be told “Give it to him” (na vattabbo, masculine); the gerundives
  as rules (“is to stand”, “should go”), not permissions; “Know, āvuso”. The lead: codetabbo sāretabbo “press and
  remind” (the order of the Pāli).
- 21 g1–g5, 4 changes: who is asked “saccaṃ kira” (§542, 557); §565 each speaker's part (Upasena's words, the Blessed
  One's approval); sadasa “with a fringe”. Which cases are dukkaṭa and which no offence (made for another, obtained
  from another) checked rule by rule: dukkaṭa in rules 1–3, both no offence in rule 4, one each in rule 5.
- 21 g6–g10, 15 changes: §573 he takes it beyond (atikkāmeti); §579 “two dukkaṭas with the nissaggiya”; §582 the
  man's own words; “Know this” (imaṃ jānāhi), “bhante” in the motion; §589 the missing “if he throws it away, that is
  good”; §593 paṭṭo “skilled”, “Know, āvuso”; §595 “bath” removed; g10's inShort narrowed (the text does not say which
  goods are forfeited). §591's unusual grading kept as printed.
- Left as they are: §562 chabbassaparamatā “for six years at the least” (DPD); §575 “aññaṃ harāpeti katabhaṇḍaṃ” read
  as two exceptions; §581 the misprinted participle not translated (the clause given in Pāli; CST-141); §537
  “paññāsaṃ baddho” “owes fifty”; 21 g3's part name “Taking less than the shares …” (the rule: not taking a tulā each).

**Checks.** `bd_vin check` 0 problems; `check_site` BAD 0 (60 pages); `plant_test --pages=prj:20,prj:21` 22 of 22;
Playwright, pages 19–21 at 1280 and 390 px with every guide shown (2, 10, 10): no horizontal overflow.

**New source errors** (logged, not reported; each read in the XML and counted once): CST-141 (§581 “ñātikāya
dhāvantiyā” for “dhovantiyā”, as §507), CST-142 (§517 a stray “2” after a page-break mark, “sāvatthiṃ … 2
addhānamaggappaṭipannā”).

**For the owner.** Nothing to decide.

**Next.** `prj`, step `guides`, part 5: page 22 (10 guides); then the maps.

## 2026-12-08 — Pārājikapāḷi (`prj`): guides, part 5 (page 22) — the guides are done

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (no change since the last run); the
data of bhi 1–15, pct 1–12 and prj 1–22 regenerated at the start: no change (`git status` clean).

**Guides.** 10 (`data/breakdowns/prj/22/g1–g10.json`), one per rule of the Pattavagga (§598–662; g10 runs to the
kaṇḍa's recitation formula §662, given briefly as prj 19's last guide gives one). Drafted by five agents (g1 + g4; g2;
g3; g5–g7; g8–g10; private scratch directories), every file passing `bd_vin.py checkfile`. **109 guides in the book**;
`BOOKS['prj']['guides_in_progress']` removed. No part name changed.

**Independent reviews** (five fresh agents; every change read by the lead):
- g1, g4, 2 changes (g4): the forfeiting “given in short” without quoting the closing words in a form the Pāli lacks;
  §626 the bhikkhus let the rain fall on them naked when the rains cloth is worn out (not “then bathe”). Kept as
  printed: §628 seeking too early a nissaggiya pācittiya, making and wearing too early only “nissaggiyaṃ hoti”; g1's
  forfeiting written out in §602–606, so not “in short”.
- g2, 2 changes: a grammar slip (§614); the glossary's cetāpeti gives the rule's own sense (viññāpeti, §613). §616
  every case a nissaggiya pācittiya, and only the two printed old-bowl rows named: right.
- g3, 1 change: §621 Pilindavaccha “already gets the five medicines as a matter of course” (pakatiyāpi), his following
  “extravagant” (bāhullikā), no cause read in. §624's grading checked case by case.
- g5–g7, 5 changes: g5's inShort (ordering another to take it back is a dukkaṭa, nissaggiya once taken, as §632–634);
  §640 āyoga “a knee strap” (DPD āyoga 4); §641 dhārayitvā “bring” (DPD “having brought”, not “weighed”), twice;
  §643 cuṇṇapiṇḍa “a lump of powder”. Kept: §634 every perception a dukkaṭa, no no-offence case (as printed).
- g8–g10, 8 changes: the rules' gerundives as rules (“is to be accepted … kept”, “is to stay apart”, mainIdea and
  inShort of g8 and g9); §649 “the Pavāraṇā Kattikā is meant”; §653 upavassaṃ “having spent the rains up to the
  Kattika full moon”; §654 “five hundred bow-lengths at the least”; §659 “or that one tells (so vā āroceti)”.
- The lead, 4 more: g7's “makes a stipulation” → “seeks an improvement (vikappa)” throughout (the glossary's DPD sense,
  flagged by the reviewer), and §643 “approaching them wherever they are”; g8 §651 and g9 §656's no-offence lists
  given flat after “within the time” / “within the six nights”, as the Pāli runs (the draft had cut the list after
  the third verb, a reading the reviewer flagged).

**Checks.** `bd_vin check` 0 problems; `check_site` BAD 0 (60 pages); `plant_test --pages=prj:22` 11 of 11;
Playwright, page 22 at 1280 and 390 px with all 10 guides shown: no horizontal overflow.

**New source errors** (logged, not reported; each read in the XML and counted once): CST-143 (§619 “pilindivaccho”),
CST-144 (§623 “bhessajjānī”), CST-145 (§628 “atirekamāse sesa gimhāne”). None is quoted in a guide.

**For the owner.** Nothing to decide.

**Next.** `prj`, step `maps` (`tools/maps_prj.py` on `maps_pct.py`'s pattern; `gen_maps.py prj` with the mind map),
which finishes the Pārājikapāḷi.

## 2026-12-09 — Pārājikapāḷi (`prj`): maps (the book finished)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**Built.** `tools/maps_prj.py` (new, on `maps_pct.py`'s pattern) and the three maps of `site/prj/`: master map, mind map
(22 branches, 109 leaves) and map of the notes (86 close, 1 reading). A "rule" is the text under one CST rule heading
(49: the four pārājikas and thirteen saṅghādisesas a page each, the two aniyatas, the thirty nissaggiyas); the section
subheads inside a rule (“Sudinnabhāṇavāro” … “Vinītavatthu”) are not rules; page 1 is a row of its own. The master
map: the pages (rules, sections, guides, words); the four formulas (cattāro 4, terasa 13, dve 2, tiṃsa 30, `NUM` read
by hand) agree with the headings set out; the opening lines “Ime kho panāyasmanto …” at §234, 443, 459 only; nava
paṭhamāpattikā / cattāro yāvatatiyakā against the four admonition rules (pages 15–18); the summary verses (page 20
headed Cīvaravaggo, closing “Kathinavaggo paṭhamo.”); the Vinītavatthu of pages 2–10 (stanzas 5, 10, 6, 8, 3, 2, 1,
1, 1); the 50 rows with guides, offence classes (pārājika 4, saṅghādisesa 13, thullaccaya 11, nissaggiya pācittiya
30, pācittiya 1 (§176), dukkaṭa 43), each rule's own closing line asserted (§459 “Kathinasikkhāpadaṃ …”, §497 without
ordinal) and fourteen names, read form by form (`FORMS`; “channaṃ upagaccheyya” §409 and “dabbā” §384/§391 are other
words; “pilindivaccho” CST-143); the places (Sāvatthī 30, Rājagaha Veḷuvana 8, Vesālī Mahāvana 3, Kosambī 2,
Kapilavatthu 2, Gijjhakūṭa 1, Āḷavī 1, Vesālī Gotamaka cetiya 1 (§459 “Tene”, CST-116); none for the first pārājika);
12 rules given more than once (wordings asserted distinct); the parts of a rule (47, 41, 41, 41, 49, 26, 47, 46, 49).
`gen_maps.mind`: a page with several guides and none under a heading before its first section subhead names those
leaves by the page's rule heading (bhi and pct maps regenerated unchanged). `BOOKS['prj']['maps']` set; prj pages
rebuilt (site bar).

**Independent review** (a fresh agent, recounting by its own scripts; all 12 points applied by the lead): “the first
nine rules” (not ten) have decided cases; “āpatti vācāya, vācāya saṅghādisesassa” on pages 13 and 14; “dabbā” kept out
on two pages; the summary-verse note's order corrected and page 22's chapter closing line shown; words described as
counted in the numbered rows (closing lines, section lines and the cases' verses included); the Sāvatthī row's
“all the others” narrowed; the Yo-panāti row relabelled; the eleventh saṅghādisesa's plural; the pit case of
“āpatti pācittiyassa”; “at the foot of the Naḷeru neem tree”; the mind-map note (page 1's leaves; “at or after” a
subhead). The guides' “Mettiya-Bhummajaka” (13 g2, 14 g, divisions) now “Mettiya-Bhūmajaka”, CST's spelling.

**Checks.** `bd_vin check` 0 problems; `check_site` BAD 0 (63 pages); `plant_test --pages=prj:13,prj:22` 20 of 20;
Playwright, the three maps at 1280 and 390 px: no horizontal overflow; the mind map's full-screen view opens.

**New source errors.** None.

**For the owner.** The Pārājikapāḷi is finished: `autopilot` can be merged into `main` (it also holds the whole
Bhikkhunīvibhaṅga and the Pācittiyapāḷi's bhikkhus' part).

**Next.** `cv` (the Cūḷavagga), step `text-setup`.

## 2026-12-09 — Cūḷavagga (`cv`): text setup, part 1 (the readers, the plan, the checker)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start and again after every change to the readers and the aligner: no change.

**The book.** `vin02m3` heads itself "Cūḷavaggapāḷi" (one `<head rend="book">`), twelve chapters
"1. Kammakkhandhakaṃ" … "12. Sattasatikakkhandhakaṃ", §1–458; **CST has no bold in this file** (0 `rend="bold"`).
Buddha Jayanthi: `vp-cv*.json` (4 files), the book's heading "චුල්ලවග්ගපාළි" of level 5 (`bjt_start` (5, 0)), the twelve
khandhakas level 3; headings of level 2 are CST's numbered headings in khandhakas 1–4 (the Samatha's eight for CST's
nine: Buddha Jayanthi has none for "9. Adhikaraṇavūpasamanasamatho"), level 1 some of CST's other headings and some of
its own (52); most of CST's unnumbered headings are centred entries in Buddha Jayanthi. Between khandhakas 4 and 5 it
prints its second volume's title page ("විනයපිටකෙ", "චුල්ලවග්ගපාළි", "(දුතියො භාගො)", the Namo line, the id "5."):
not shown, as the book's and Piṭaka's names never are.

**14 pages** (`books.py` `plan`, `bjt_plan`, as decided on 2026-12-07): a khandhaka a page, the Samuccayakkhandhaka in
three at CST's own numbered headings (`('heads', 3, 1, 1)`, `(3, 2, 2)`, `(3, 3, 11)`; data `part`, `heads`; titled
"සමුච්චයක්ඛන්ධකං (1)" …). Words of Pāli per page (the numbered paragraphs, closing lines left out): 1 Kamma 13,675;
2 Pārivāsika 3,536; 3 Samuccaya (1) 5,473; 4 (2) 3,893; 5 (3) 5,563; 6 Samatha 9,483; 7 Khuddakavatthu 9,026;
8 Senāsana 7,827; 9 Saṅghabhedaka 7,391; 10 Vatta 7,519; 11 Pātimokkhaṭṭhapana 4,103; 12 Bhikkhunī 6,434;
13 Pañcasatika 2,035; 14 Sattasatika 3,392. Pages 1, 6 and 7 count as two in the text runs.

**Readers.** `cst_vin._kh_units` (books with `khandhaka=True`): a unit a numbered paragraph; every heading is a subhead
standing straight before a numbered paragraph (checked: no lines between a heading and its number anywhere in the
book), its unit's `title`; two in a row (a numbered heading and its first section's, 7 places) the first is `over`;
a section's centred closing line and the centred sentences of the text stay in their unit; the closing lines begin at
the khandhaka's own closing line, the first centred line or trailer holding "kkhandhak" ("Kammakkhandhako paṭhamo.";
the Samatha has only its trailer), and run to the trailer (the count of subjects, "Tassuddānaṃ –", the summary verse,
one verse line of the Kamma's marked as body text, and on page 14 the book's closing lines). `bjt_vin.kh_page`: headings
of level 1 and 2 are titles (two in a row: `pali_over`/`si_over`, shown as a second `h4.sih`); ids, the Namo line and the
title page skipped; the closing entries from the first centred entry holding "ක්ඛන්ධක" (Buddha Jayanthi's khandhakas may
end with the summary verse). `align_vin.match_heads`: where CST's and Buddha Jayanthi's headings are not one to one, the
headings are matched in order by the likeness of their letters (0.7 or more) and only matched pairs anchor the page; a
pair that would leave text on one side only before it is dropped (page 3: Buddha Jayanthi gives "1. සුක්කවිසට්ඨි" and
"1. අපටිච්ඡන්නමානත්තං" together before §97's text, CST "Appaṭicchannamānattaṃ" before §98). No page built before had
unequal headings, so nothing else moved. `check_site`: `cst_chapter` cuts a 'heads' page at its numbered headings in
cstall and the XML; `bjt_expected_kh` reads a khandhaka page afresh; "Khuddakavatth…" (the fifth khandhaka's name and
its heading "Khuddakavatthūni") is not taken for the sister site. `build_site`: a khandhaka page lists all its headings
as "Sections", numbered ones too; the list shows them without their variant notes (heading "10. Dutiyanavakaṃ" on page
5 carries a note of about 2,000 letters, with "§" marks of the edition's own, shown whole in the text); the computed
lede names the part ("part three of three: CST's numbered headings 3–11").

**Trial build of all 14 pages** (not committed: generated with every flagged row taken as read, then deleted).
`check_site` BAD 0 (78 pages); Playwright, pages 1, 3, 5, 6, 7, 14 at 1280 and 390 px: no horizontal overflow.
`plant_test` on the trial pages 1, 3, 5, 6, 14: **51 of 51** planted errors caught (the bold plant skipped on every
page, the file has no bold; the footnote plant on pages 3, 5 and 14, whose Sinhala has none; the closing-line plant on
page 3, which has no closing lines). After the trial files were removed: `check_site` BAD 0 (63 pages; the home page
now lists the Cūḷavagga's 14 planned pages, unlinked), `plant_test` 11 of 11 (bhi 1, the default page; the footnote plant skipped there).

**The aligner's flags, to be read in the text runs** (likeness below 0.8 or an edge below 0.6): 1 §1, 2, 7, 14, 16,
21, 23, 25–29, 31, 32, 39, 40, 48, 49, 51, 67, 68, 72; 2 §75, 80–82, 86, 88; 3 §99, 101, 103, 105, 107, 109, 111,
113–118, 120, 122, 125–131, 133; 4 §135, 137, 155; 5 §160, 178, 180, 183, 184; **6 §210, 213, 214, 228, 241 and one
row of thirteen CST paragraphs, §215–227** (to be divided by hand); 7 §268, 278, 281; 8 §296–298, 304, 305, 327, 329;
9 §330, 355; 10 §356, 365–370, 377–379, 381, 382; 11 §383, 384; 12 §423, 424; 13 §437–439; 14 §449–451, 456–458. Most
are edges: a section's centred closing line or a heading Buddha Jayanthi gives as a centred entry on the other side of
the row's break, or a passage one edition abridges.

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `cv`, text setup part 2: the commentary (`vin_text.comm_head`/`comm_part` for `vin02a3`), then the text runs.

## 2026-12-09 — Cūḷavagga (`cv`): text setup, part 2 (the commentary)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12 and
prj 1–22 regenerated at the start: no change.

**The commentary.** `vin02a3` heads itself "Cūḷavagga-aṭṭhakathā" (after the Namo line and "Vinayapiṭake"); its twelve
chapter headings are the mūla's own ("1. Kammakkhandhakaṃ" … "12. Sattasatikakkhandhakaṃ", each found once, in order),
each chapter closed by "<name>vaṇṇanā niṭṭhitā."; the last stands after "Samantapāsādikāya vinayasaṃvaṇṇanāya" and is
followed by the book's two verses and "Cūḷavagga-aṭṭhakathā niṭṭhitā." (page 14's 'end'). Inside a chapter it has its
own section headings ("Tajjanīyakammakathā" …, subheads in the XML), each closed by "<heading> niṭṭhitā."; they are not
the mūla's headings. The Sukkavissaṭṭhikathā (page 3) holds three others and closes "Sukkavissaṭṭhikathā ca
niṭṭhitā."; "Iti sabbākārena paccayabhājanīyakathā niṭṭhitā." (page 8) closes no heading. Its numbers are the mūla's
(one range, "186-187"); every label's numbers were checked to be CST unit labels of its page. **102 stands twice** in
the Samuccayakkhandhaka: first over a long account of parivāsa and mānatta (2,741 words), then again ("Idāni yā tāva
ayaṃ paṭicchannāya ekissā āpattiyā vasena pāḷi vuttā, sā uttānatthāva."): the second is the label '102#2' (cited
"… §102 (the second comment so numbered)"); not logged as an error, the edition numbers by the mūla paragraph commented
on.

**`vin_text.cv_part`** (`comm_part('cv', n)`): a page's part is its chapter's text, the Samuccayakkhandhaka's three pages
cut at the first number of each page's range with the section headings standing straight before it (page 3 §97–125
with '102#2'; page 4 §134–156; page 5 §160–184); labels 'intro', the numbers, 'end'; each label's 'rule' is the
section heading open at its number (the innermost), and each carries its citation ("Samantapāsādikā,
Cūḷavagga-aṭṭhakathā, Kammakkhandhakavaṇṇanā, Tajjanīyakammakathā §1"). It stops on a section left open, a closing
line with no open heading, a number twice (but 102), out of order or outside the page. Checked by script: every
non-blank line of the file but the three lines of front matter and the twelve chapter headings stands in exactly one
page's part. `comm_head('cv')` is the mūla's heading; `add_sources_vin.COMM_BOOK['cv']`. A trial `--dry` of quotes on
'102#2' and page 14's 'end' gave the passages and citations as above (not committed). bhi, pct and prj quotes:
`add_sources_vin --check` "every quote is copied exactly".

**Checks.** `check_site` BAD 0 (63 pages); `plant_test` 11 of 11 (bhi 1).

**New source errors.** CST-146 (vin02a3, the section heading "Aññatrapaṭibhogapaṭikkhepādikathā" for
"Aññatraparibhoga-", as its own closing line and the mūla's heading over §324 read; `CV_SEC_SAME` reads them as one
section).

**For the owner.** Nothing to decide.

**Next.** `cv`, text part 1: pages 1–5 (page 1, 13,675 words, counts as two).

## 2026-12-09 — Cūḷavagga (`cv`): text, part 1 (pages 1–5)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12 and prj 1–22 regenerated at the start and again after the tool changes below: no change.

**Built.** Pages 1–5: the Kammakkhandhaka (§1–74, 73 rows), the Pārivāsikakkhandhaka (§75–96, 15 rows) and the
Samuccayakkhandhaka's three parts (§97–133, 37 rows; §134–159, 26 rows; §160–184, 25 rows). Computed ledes (no
hand-written parts yet).

**Line-up, tools.** In the khandhakas most of CST's section headings ("Adhammakammadvādasakaṃ", "Aṭṭhārasavattaṃ" …)
are centred entries in Buddha Jayanthi, and Buddha Jayanthi closes many sections with a centred line of its own
("අපටිච්ඡන්නමානත්තං නිට්ඨිතං."). Read on page 1, the aligner left every such heading at the end of the row before and
sometimes pushed a closing line into the row after. `align_vin.prose_align`, on pages where the headings are not one
to one (the khandhakas only; `unequal`): a row that opens with a centred closing line ("… නිට්ඨිත…", "… සමත්ත…") gives
it back to the row before; a centred entry that ends a row and is not a closing line (`is_head`) goes to the next row,
which it opens, as Buddha Jayanthi reads (where CST heads the paragraph after, as at §17, §29, §41, Buddha Jayanthi's
heading stays where it puts it). `gen_text.edges` on a khandhaka page leaves such leading headings out of the opening's
comparison, as CST's title is left out. `build_site.computed_lede` says "the bold in the Pāli is CST’s own" only on a
page that has bold (this file has none). `plant_test`'s letter plants put "ග" where the text already has "ක" (page 1's
first paragraph had one at the planting place). bhi, pct and prj data and pages unchanged (regenerated, rebuilt,
`git status` clean for them).

**Read by hand in both Pāli texts** (`tools/tr_spec.py` ('cv', 1)–('cv', 5)):
- page 1: §1–2 one row (`bjt_join`: Buddha Jayanthi's paragraph 1 ends with §2's opening sentence; note); §25–27
  `bjt_shift` (the aligner had put the Pabbājanīya's adhamma- and dhamma-dvādasaka one row late; §27 gives 14 units to
  §26, §26 13 to §25); §32 `bjt_shift` −4 (Buddha Jayanthi's "එවඤ්ච පන … පටිප්පස්සම්භෙතබ්බං" opens §32). Read: §14,
  23, 27, 28 (one edition in short), §24 (Buddha Jayanthi's bracketed closing line).
- page 2: `bjt_shift` §76 +4, §81 +1, §87 −1, §89 +3 (the rulings and "Tena hi … paññāpessāmi" close §75, §86, §88;
  the third "gantabbo" set closes §80); **four rows of two CST paragraphs** (`bjt_join`, notes): §75–76, §86–87,
  §88–89 (Buddha Jayanthi's paragraph ends with "<…>ena, bhikkhave, bhikkhunā sammā vattitabbaṃ. Tatrāyaṃ
  sammāvattanā", which opens CST's next paragraph), §81–82 (its paragraph 21 holds §81 and §82's first part).
- page 3: 15 rows read as "ending only" (Buddha Jayanthi's own closing line after each act: `tr_spec.BC`), 6 where it
  writes out more of the request (`BW`).
- page 4: §135, 137 (`BC`), §155 (its bracketed closing line).
- page 5: §183–184 `bjt_shift` +2 (its "7-9." and closing line end its tenth section); a `cst` note on §183: CST gives
  the nine cases with the bhikkhu "avisuddho" and its note on the heading gives the Sinhalese and Siamese books'
  "visuddho" form, which Buddha Jayanthi prints; §160, 178, 180, 184 read (abridgements, other closing lines).

**Checks.** `check_site` BAD 0 (69 pages). `plant_test --pages=cv:1,cv:2,cv:5`: **31 of 31** caught (the bold plant
skipped on all three, the file has no bold; the footnote plant on pages 2 and 5, whose Sinhala has none; page 1's
footnote plant caught). Playwright, pages 1, 2, 5 at 1280 and 390 px: no horizontal overflow.

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `cv`, text part 2: pages 6–9 (pages 6 and 7, above 8,000 words, count as two each).

## 2026-12-09 — Cūḷavagga (`cv`): text, part 2 (pages 6–9)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–5 regenerated at the start and again after the tool change below: no change.

**Built.** Pages 6–9: the Samathakkhandhaka (§185–242, 57 rows), the Khuddakavatthukkhandhaka (§243–293, 51 rows),
the Senāsanakkhandhaka (§294–329, 34 rows) and the Saṅghabhedakakkhandhaka (§330–355, 26 rows). Computed ledes.

**Tool.** `align_vin.page_align` (prose pages) now applies `bjt_shift` before `bjt_split`, so that a split can divide
a row the shifts have filled (page 6). The only page that had both before (pct 1) touches other rows: its data came out
unchanged, as did every other built page's.

**Read by hand in both Pāli texts** (`tools/tr_spec.py` ('cv', 6)–('cv', 9)):
- page 6: the aligner had put the tiṇavatthāraka's motions and the whole analysis of the four adhikaraṇas out of step
  (one row held CST's §215–227 with two Buddha Jayanthi units). Buddha Jayanthi's units read one by one against CST's
  paragraphs and placed by `bjt_shift` (§213, 214, 215, 228) and `bjt_split` (§215–227, thirteen rows, 54 units);
  **§240–241 one row** (`bjt_join`, note: Buddha Jayanthi's paragraph holds the first side informing its own party and
  the other side's, in short). Read: §210 (its own closing line "ආකඞ්ඛමාන ඡක්කං නිට්ඨිතං."), §214 (the motion in
  short in Buddha Jayanthi).
- page 7: `bjt_shift` §268 +1 (Buddha Jayanthi closes its second bhāṇavāra before the Bhagga journey, CST after it:
  each line stays with the text it closes; note) and §281 +2 (the gihipāruta ruling, which Buddha Jayanthi gives after
  the saṃvelliya one and CST before, goes back to §280; note). Read: §268, 278 (CST's list in short), 280.
- page 8: `bjt_shift` §297 −8, §298 +24 (its "10." and "15." open CST's §297 and §298); **§304–306 one row**
  (`bjt_join`, note: two Buddha Jayanthi paragraphs run across CST's breaks in the Anāthapiṇḍika story). Read: §327,
  329 (CST gives the appointments in short, Buddha Jayanthi writes them out).
- page 9: §355 read (Buddha Jayanthi writes out the schismatic's cases CST gives in short).

**Checks.** `check_site` BAD 0 (73 pages). `plant_test --pages=cv:6,cv:7,cv:8`: **32 of 32** caught (the bold plant
skipped, the file has no bold). Playwright, pages 6 and 8 at 1280 and 390 px: no horizontal overflow.

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `cv`, text part 3: pages 10–14 (none above 8,000 words).

## 2026-12-09 — Cūḷavagga (`cv`): text, part 3 (pages 10–14); the text is done

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–9 regenerated at the start: no change.

**Built.** Pages 10–14: the Vattakkhandhaka (§356–382, 27 rows), the Pātimokkhaṭṭhapanakkhandhaka (§383–401, 19
rows), the Bhikkhunikkhandhaka (§402–436, 35 rows), the Pañcasatikakkhandhaka (§437–445, 9 rows) and the
Sattasatikakkhandhaka (§446–458, 13 rows, with the book's closing lines), so all 14 pages of the Cūḷavagga are built.
Every CST paragraph a row of its own (no `bjt_join`). Computed ledes.

**Read by hand in both Pāli texts** (`tools/tr_spec.py` ('cv', 10)–('cv', 14)):
- page 10: `bjt_shift` §365 +1 (Buddha Jayanthi's centred "පඨමං භාණවාරං." closes its first bhāṇavāra where CST
  does, at the end of §364). Read: §356 (CST gives the rebuke and the complaint in short); §365–370, 377–382 (a Buddha
  Jayanthi entry runs on past CST's "… bhikkhū āmantesi –" with the Buddha's "Tena hi, bhikkhave, … paññāpessāmi",
  or stops before the question at §369 and §379: the edges only; §378 both close the second bhāṇavāra).
- page 11: `bjt_shift` §398 +1 (its "පඨමං භාණවාරං" back to §397, where CST closes the bhāṇavāra). Read: §383–384
  (its "3. Atha kho bhagavā bhikkhū āmantesi: …" opens the next entry; its page opens with a centred "පඨමභාණවාරං").
- page 12: `bjt_shift` §425 −1 (unit 141, the motion for upasampadā, "… esā ñatti", which opens CST's §425). Read:
  §423–425 (the edges: "Evañca pana, bhikkhave, anusāsitabbā." and "… saṅgho ñāpetabbo –" open Buddha Jayanthi's next
  entries).
- page 13: `bjt_shift` §439 +1 (its "5.": the elders at Rājagaha and Ānanda's arahantship, CST's §438 to its end).
  Read: §437–439 (the edges: the motion after "… saṅghaṃ ñāpesi –", Ānanda's coming to the assembly).
- page 14: `bjt_shift` §450 −1 (Yasa's report of the ten points to Sambhūta, wholly §450), §457 +3 (the committee's
  announcement, Ajita, the Vālikārāma: CST's §456), §458 +4 (the ten points asked one by one, its "1."–"10.": CST's
  §457, which the aligner had put a row late). Read: §449–451, 456–458 (Buddha Jayanthi's entries run across CST's
  paragraph breaks; CST's "Dutiyabhāṇavāro niṭṭhito." after §458 is not in Buddha Jayanthi).

**Checks.** `check_site` BAD 0 (78 pages). `plant_test --pages=cv:10,cv:12,cv:14`: **31 of 31** caught (the bold plant
skipped, the file has no bold; the footnote plant where the page's Sinhala has none). Playwright, pages 10, 12 and 14
at 1280 and 390 px: no horizontal overflow.

**New source errors.** None.

**For the owner.** Nothing to decide. The Cūḷavagga's text is done; its English parts, guides and maps follow before
the book is finished.

**Next.** `cv`, hand-written parts, part 1: pages 1–6 (the khandhakas are long; a run may take fewer).

## 2026-12-09 — Cūḷavagga (`cv`): hand-written parts, part 1 (pages 1–6)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** Titles, ledes, summaries and notes bands of pages 1–6 (`src/cv/vagga-1…6.json`, `band-1…6.html`; quotes
`tools/q/cv1.py` … `cv6.py`, 65 quotes, copied by `add_sources_vin.py --only`): “The Chapter on Acts
(Kammakkhandhaka)”, “The Chapter on Those on Probation (Pārivāsikakkhandhaka)”, “The Chapter on the Collection
(Samuccayakkhandhaka) (1): Emission of Semen (Sukkavissaṭṭhi)”, “… (2): Probation (Parivāso)”, “… (3): Sets of Cases,
from the Forty to the Third Nine (Cattālīsakaṃ … Tatiyanavakaṃ)”, “The Chapter on Settling (Samathakkhandhaka)”. Four
blocks a page but page 4's three, all **close**. **This book's keys:** the commentary `SCV<page>_<k>`, the text
`CV<page>_<§>_CV<page>`. Page 4's band quotes the commentary's Parivāsakathā, which stands under page 3's label '102'
(entries with the place ('cv', 3, '102'); the notes say so). The commentary's labels on pages 3–4 run ahead of the
paragraphs they speak of (label 108 covers §108–124, 134 covers §134–146, 138 §147–155): the notes give the text's §,
the quotes carry the commentary's own label.

**Tools.** `add_sources_vin.py`: a text quote from a part page cites the khandhaka without its part mark
(“Cūḷavagga, Samuccayakkhandhaka §97”, not “… Samuccayakkhandhakaṃ (1) §97”); earlier quotes unchanged (`--check`
exact). `check_site.SISTER`: Sinhala-script “නිකාය” is refused only as a word of its own, not at the end of a Pāli word
(page 3's quotes hold “සඤ්චෙතනිකාය”, sañcetanikāya).

**Drafting and review.** Drafted by four agents (pages 1, 2, 3–5, 6); reviewed by four fresh agents
(`docs/REVIEW_BRIEF.md`), every changed or flagged point read by the lead in the Pāli:
- page 1: lede, Sudhamma “who disparaged Citta, sent back with a companion bhikkhu” (§41–42); band, the third triad
  (without accusing, reminding, charging) named; the lead dropped the lede's “him” (plural Paṇḍuka-Lohitakas).
- page 2: lede “no committing that offence or a like or worse one” (§76), announcing both on arriving and to arriving
  bhikkhus (§76), cuts for length; band, oṇojana is among the five things allowed to all five kinds (§75, 86, 88, 90,
  95; read by script). Left: SCV2_06 is cited §81, the commentary's label that runs on into §82.
- page 3: lede “concealed two, three, four or five days, probation for as many days” (§108–109, the text in short);
  band, §130 is the case of a bhikkhu undergoing mānatta (read), odhāna-/aggha-/missaka-samodhāna named in Pāli, the
  last sentence widened to what SCV3_07 says.
- page 4: lede “he is due mānatta for one offence” (§144: “Ekissā, āvuso, āpattiyā bhikkhu mānattāraho”, read); band,
  the purified-end note narrowed (the quotes do not show which kind is the small and which the great), “for the whole
  khandhaka” removed.
- page 5: lede §172–179 corrected: offences in between are met by sending back with combined probation (read: “So
  bhikkhu mūlāya paṭikassitabbo … samodhānaparivāso dātabbo”), cuts for length.
- page 6: band heading “Three of the ways of settling”, “lawful promises to householders” (§214).

**Checks.** `add_sources_vin.py --check` exact (515 quotes). `check_site` BAD 0 (78 pages). `plant_test
--pages=cv:1,cv:3,cv:6`: **31 of 31** caught. Playwright, pages 3 and 6 at 1280 and 390 px: no horizontal overflow;
page 3's band at 390 px looked at.

**New source errors.** CST-147 (§206 “sampajānamusā ‘bhāsati”), CST-148 (§89 “manattārahena”), CST-149 (§90
“ujhāyanti”), CST-150 (§95 “paccupaṭṭhānaṃ”), CST-151 (§147 “aññattaro”), CST-152 (§160, §163 “purivuttho”, twice),
CST-153 (`vin02a3`, the Parivāsakathā, “dvādasāhapaacchannaṃ”). Not logged: §123's “!” where the parallels have “?”,
and the commentary's “mānattācārika” (a spelling, not sure).

**For the owner.** Nothing to decide. Page 5's heading 10 carries CST's long bracketed editorial note (it is shown in
the page's list of sections with variant notes dropped, as before).

**Next.** `cv`, hand-written parts, part 2: pages 7–12.

## 2026-12-09 — Cūḷavagga (`cv`): hand-written parts, part 2 (pages 7–12)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** Titles, ledes, summaries and notes bands of pages 7–12 (`src/cv/vagga-7…12.json`, `band-7…12.html`; quotes
`tools/q/cv7.py` … `cv12.py`, 57 quotes, copied by `add_sources_vin.py --only`): “The Chapter on Minor Matters
(Khuddakavatthukkhandhaka)”, “… on Lodgings (Senāsanakkhandhaka)”, “… on Schism in the Saṅgha
(Saṅghabhedakakkhandhaka)”, “… on Duties (Vattakkhandhaka)”, “… on Suspending the Pātimokkha
(Pātimokkhaṭṭhapanakkhandhaka)”, “… on Bhikkhunīs (Bhikkhunikkhandhaka)”. Four blocks a page, all **close**. Page 9's
commentary gives its comment on §352 (when the Saṅgha is split; the eighteen grounds) under its label 351: the notes
say “under its §351”. Page 10's commentary has no label after 374 (“Sesaṃ sabbattha uttānamevāti”); the band does
not claim it.

**Drafting and review.** Drafted by five agents (pages 7, 8, 9, 10, 11–12); reviewed by four fresh agents
(`docs/REVIEW_BRIEF.md`), every changed or flagged point read by the lead against the Pāli and the quotes:
- page 7: lede “most of them occasions of the group-of-six” → “many of them” (47 of 160 occasions, counted by
  script), the dukkaṭa no longer put on every matter; band §251, bites and another illness two grounds.
- page 8: lede §307 “buys Prince Jeta’s park by spreading gold over it”; band §316, the pavārita one is he who makes
  the eater rise (“sace vuṭṭhāpeti, pavārito ca hoti”, and the commentary's “yaṃ so vuṭṭhāpeti, ayañca bhikkhu
  pavārito”).
- page 9: lede “(pakāsanīyaṃ kammaṃ, §336–338)”, “has men sent”, “a rock whose splinter draws his blood” (§340–341);
  band block 3 “since his command went astray, he did not have the king killed”, “one who has drawn blood
  (ruhiruppādaka)” (the rule's word); block 4 the commentary's full list of what is not Dhamma; the lead added “under
  its §351” to blocks 2 and 4.
- page 10: lede, the dukkaṭas only at the sauna and the privy (§371, §373); intro, the unquoted claim that the
  commentary is silent on §375–382 removed; block 4 “where the people wish to give only once it has reached everyone”.
- page 11: lede §401 “how remorse or its absence is raised”; band §386 “up to the saying of the syllable ‘re’”.
- page 12: lede §407–410 corrected (bhikkhus settle the bhikkhunīs' legal issues and teach them the Vinaya; their
  pātimokkha, offences and acts pass to bhikkhunīs with bhikkhus instructing); band §411, the place of asking
  forgiveness dropped (the commentary's “bhikkhunupassayaṃ āgantvā vihāreyeva” is unclear), the telling passive.

**Checks.** `add_sources_vin.py --check` exact (572 quotes). `check_site` BAD 0 (78 pages). `plant_test
--pages=cv:7,cv:9,cv:12`: **32 of 32** caught. Playwright, pages 7 and 12 at 1280 and 390 px: no horizontal overflow;
page 12's band at 390 px looked at.

**New source errors.** CST-154–167 (misprints in `vin02m3` found by the drafters, each counted in the XML: §243
“khiyantānaṃ”, §297 “orācesuṃ”, §310 “sāriputtaṃ”, §321 “puggallena”, §323 “chādena-”, “bhaṇḍikāḷapana-”,
“visativassik-”, §341 “aparisuddhaājīvo”, §345 “parivutto”, “nisīdisuṃ”, §352 “aduṭṭhulā”, §356 “pānīyenipi”, §358
“kiraṃ”, §385 “sannipūtitvā”). Not logged (punctuation or unsure): §249 a stray “‘‘” before “Tena kho pana samayena
… bāhiralomiṃ”, §260 a closing quotation mark missing after “pañcapaṭikanti”, §276 “dukkaṭassāti. Anujānāmi” inside
the quotation, §345 “vissāsi”, and the commentary's “Avapakāsantīti” under 351 (not found as one string in the XML).

**For the owner.** Nothing to decide.

**Next.** `cv`, hand-written parts, part 3: pages 13–14; then the guides.

## 2026-12-09 — Cūḷavagga (`cv`): hand-written parts, part 3 (pages 13–14)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** Titles, ledes, summaries and notes bands of pages 13–14 (`src/cv/vagga-13.json`, `-14.json`, `band-13.html`,
`band-14.html`; quotes `tools/q/cv13.py`, `cv14.py`, 20 quotes, copied by `add_sources_vin.py --only`; 142 in the
book): “The Chapter on the Five Hundred (Pañcasatikakkhandhaka)”, “The Chapter on the Seven Hundred
(Sattasatikakkhandhaka)”. Four blocks a page, all **close**. So all 14 pages have their title, lede, summary and band.
- Page 13: the commentary has only labels 441 and 443 and says the rest was told in its nidānavaṇṇanā; three blocks
  quote the Pārājika commentary's Bāhiranidānakathā (`('vin01a', ('prj', 1, 'nidana'), …)`, keys
  `SPR1_nidana_<k>_CV13`, cited “Samantapāsādikā, Bāhiranidānakathā”): one short of five hundred chosen to make room
  for Ānanda; Ānanda's arahantship apart from the four postures; the Vinaya recited first, with Upāli. The fourth
  block: the elders' “dukkaṭa” (§443) said only in blame. The comment on §441 (“pariyāyena vuttaṃ”) left out: its
  reading was not sure.
- Page 14: four blocks on the commentary's §457: salt in a horn under the stored-food rule (set beside Pācittiyapāḷi
  §254–255, keys `PCT_254_CV14`, `PCT_255_CV14`, own citations, “Bhojanavagga”); the rulings the fourth and fifth points
  refer to (two uposatha halls; the Campeyya); “ekacco kappati” said of lawful practice; the sitting cloth without
  fringe and the chedanaka pācittiya (Pācittiyapāḷi §533–534, “Ratanavagga”).

**Drafting and review.** Drafted by two agents (one a page); reviewed by two fresh agents (`docs/REVIEW_BRIEF.md`),
every changed or flagged point read by the lead:
- page 13: summary “five hundred arahants … the lesser rules kept” → “five hundred less one arahants and Ānanda chosen
  … the rules kept” (§437, §442), “first recital” → “recital” (the text does not say first); band §439 “puts it to the
  Saṅgha that he would ask” (the motion's form).
- page 14: band intro made grammatical; §254 is the rule's word-analysis, not the rule; “the Saṅgha still decides this
  sixth point to be against the Dhamma”. The lead moved “as they meet to suspend him he appears at Kosambī” under
  (§446–449), where §449 tells it, and cut “carried” to keep the lede at 150 words.

**Checks.** `add_sources_vin.py --check` exact (592 quotes). `check_site` BAD 0 (78 pages). `plant_test
--pages=cv:13,cv:14`: **20 of 20** caught. Playwright, pages 13 and 14 at 1280 and 390 px: no horizontal overflow;
page 14's band at 390 px looked at.

**New source errors.** None logged. Not logged (punctuation or unsure): the commentary on §443 “apicāyasmantānaṃ
sandhāya desemi” where the text has “saddhāya” (both readable); §445 a single opening quote mark and “karissathā’’ti?.”;
§446 “karomā’’ti te. Tassa”; §455 “kappati jaḷogiṃ, pātuṃ”; §457 a missing ‘‘ before “Vikālabhojane”, two “.” for “?”,
a missing ’’ after “dasamaṃ salākaṃ nikkhipāmi”.

**For the owner.** Nothing to decide.

**Next.** `cv`, guides, part 1: draw `data/divisions/cv.json` for all 14 pages, then up to 30 guides from page 1.

## 2026-12-09 — Cūḷavagga (`cv`): guides, part 1 (divisions for all 14 pages; pages 1–2)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Divisions.** `data/divisions/cv.json` drawn for all 14 pages: **150 parts** of about 250–950 words, at CST's own
section headings (one or several headings to a part; page 1 each of the seven acts in three parts, the banishment in
four), and where a khandhaka has few headings at its own turns read from the paragraphs' openings (page 7, the
Khuddakavatthu, one heading over §243–293: 15 parts; page 12, 11 parts; page 14, 6 parts). A row of more than 950
words is a part of its own (§184, §304–306, §376 and §380 with their headings). Per page: 22, 6, 8, 6, 8, 17, 15, 14,
15, 11, 7, 11, 4, 6. `BOOKS['cv']['guides_in_progress']` set. Names of pages 3–14 were drawn from the headings and
openings; the drafting runs may sharpen them.

**Built.** 28 guides: page 1 g1–g22 (the seven acts of the Kammakkhandhaka), page 2 g1–g6 (the Pārivāsikakkhandhaka),
drafted by five agents (parallel acts to one agent each, from shared templates) and reviewed by four fresh ones
(`docs/REVIEW_BRIEF.md`; about 110 changes, nearly all harmonising the parallel sets or narrowing). Settled wordings
for the book: na bhikkhūhi sampayojetabbaṃ “not to quarrel with bhikkhus”, savacanīya “a summons”, anuvāda “a
charge”, okāso kāretabbo “to ask for leave (okāsa)”, adhammena/dhammena “not in accordance / in accordance with the
Dhamma”, lomaṃ pāteti, netthāraṃ vattati “is subdued, works for his release” (one reading per guide at most), the
marks of respect “bowing, standing up, joined hands, respectful conduct, bringing a seat, bringing a bed, water for
the feet, a footstool, a foot-scraper, receiving bowl and robe, and rubbing the back when bathing”. Part names changed
to what the units hold: page 1 g6 (“the eighteen duties”), g8 (“how the act is to be done”: the act is done at
Kīṭāgiri only in §29), g10 (“the act done at Kīṭāgiri”), g15 and g18 (“and Channa’s return”), g18–g19 (“for not making
amends for an offence”); page 2 g2 (“and setting probation aside and taking it up”, §84–85).
- Read by the lead: §21's games counted by script (19 “…kīḷanti”, so “nineteen games” kept); §35 “duṭṭho … anapekkho
  virattarūpo” for g11; §52's Channa returning to Kosambī; the readings of every guide (the drafters' readings on
  rendering Paṇḍukalohitakā, adhammena, sodhetuṃ and the count of the twelve removed by the reviewers; the lead removed
  the readings on savacanīya and sampayojeti in g3 and g6, as the parallel guides have none, and gave the lomaṃ
  reading one wording in g3, g6, g15, g18). Kept: g4's reading of §11 “apissu bhikkhū pakatā parivāsaṃ dentā …”
  (kept busy giving him probation), g16/g19's on how the forty-three are counted (the fourth set names six services
  under “five things”).
- Left doubtful: §42 “pasādemi” given as “I appease you”; §80 “Gantabbo” given as “may go”; §51's duties, counted
  item by item, come to 44 against the heading's forty-three (the guides only use the heading's name).

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check` 0 problems. `check_site` BAD 0 (78 pages).
`plant_test --pages=cv:1,cv:2`: **21 of 21** caught. Playwright, page 2 with a guide open at 1280 and 390 px: no
horizontal overflow.

**New source errors.** CST-168–172 (misprints in `vin02m3` found by the drafters, each counted in the XML: §69
“ākaṅkamāno”; §69 and §72 “appaṭinissage”, three times; §89 “manattārahena”; §90 “ujhāyanti”; §95 “paccupaṭṭhānaṃ”).
Not logged: §52 “na garu kariṃsu” beside “na garuṃ kariṃsu” (both readable); §7 “okāso kāretabbo” beside §16
“kārāpetabbo”; punctuation in §21–23; §42's variant note printed twice; CST's numbering on page 2 passes from §76 to
§80 (no §77–79).

**For the owner.** Nothing to decide.

**Next.** `cv`, guides, part 2: pages 3–5 (22 guides, the Samuccayakkhandhaka).

## 2026-12-09 — Cūḷavagga (`cv`): guides, part 2 (pages 3–5, the Samuccayakkhandhaka)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** 22 guides: page 3 g1–g8 (the Sukkavissaṭṭhi, Udāyī's offences, §97–133), page 4 g1–g6 (Parivāsa,
§134–159), page 5 g1–g8 (headings 3–11, §160–184); 50 of the book's 150. Drafted by three agents (a page each) and
reviewed by three fresh ones (`docs/REVIEW_BRIEF.md`). Settled wordings added: chārattaṃ mānattaṃ “six nights'
mānatta”; tadupādāya, purimaṃ upādāya kept in Pāli (“on that basis”, “with reference to the earlier one”); the
gerundive parivasitabbā “he is to live on probation”; suttāgata, suttapariyāpanna (§181) “handed down as a rule,
included in the rules”.
- Part names changed by the lead to what the units hold (`data/divisions/cv.json` and the guides' titleEnglish):
  page 3 g7 adds “… and mānatta for three offences” (§128–129); page 4 g3 and g5 “Two offences concealed for two
  months: probation asked for one (one month), then for the other” (the old names fitted only §141–146 / §150–155);
  page 5 g1 adds “… and offences committed in between” (the thirty-six, §165); page 5 g6 “The eight on limited and
  unlimited offences and the like, …” (§180's eight name more than those two).
- Reviewers' changes read by the lead: page 3 g8 “three offences concealed for five days” → “four” (counted by
  script in §132: committed while on probation, deserving mānatta, undergoing it, deserving rehabilitation); g4 and g7
  readings naming the three offences of §114, §128 kept, pointed to the recountings in §112 and §125/§127; page 4
  “friends” → “āvuso”, “first/second month” → “the month concealed knowingly … the other” (§154–155), g6 the §158
  cases 4–6 and inShort wording; page 5 g6 inShort corrected (after madness, or at the Pātimokkha, one of the two
  conceals and one does not: read in §181), g1, g5, g7 wordings fitted to their Pāli values.
- Left as drafted: avisuddha glossed “not purified; not clear” (DPD's only sense, “not polished”, does not fit);
  ruhati not glossed (DPD “heals”), rendered “takes effect / does not hold” in the items.

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check` 0 problems. `check_site` BAD 0 (78 pages).
`plant_test --pages=cv:3,cv:5`: **19 of 19** caught. Playwright, page 4 with its guides open at 1280 and 390 px: no
horizontal overflow.

**New source errors.** None logged. Noted by the drafters, not yet read in the XML (left for a later run): §147
“aññattaro”, §152 “dvemāsappaṭicchānnānaṃ”, §145 “ki ayaṃ” (§144, §146 “kiṃ ayaṃ”).

**For the owner.** Nothing to decide.

**Next.** `cv`, guides, part 3: pages 6–7 (32 guides; the run may stop at 30).

## 2026-12-09 — Cūḷavagga (`cv`): guides, part 3 (page 6 and page 7 g1–g13)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** 30 guides: page 6 g1–g17 (the Samathakkhandhaka, §185–242), page 7 g1–g13 (the Khuddakavatthukkhandhaka,
§243–285); 80 of the book's 150. Page 7's g14–g15 (§286–293) are left for the next run (the chunk's limit of 30).
Drafted by six agents and reviewed by five fresh ones (`docs/REVIEW_BRIEF.md`; about 55 changes, all narrowings,
corrections or harmonisations). Page 7's guides take CST's heading "Khuddakavatthūni" as their title.
- Part names changed (guide and `data/divisions/cv.json`), each read against its paragraphs by the lead: page 6 g2
  “… Dabba the Mallian agreed on as assigner of lodgings and meals” (§189–191 do not name the Mettiya-Bhūmajaka
  bhikkhus), g3 “… the Mettiya-Bhūmajaka bhikkhus and the bhikkhunī Mettiyā’s charge against Dabba” (§192), g4 “… the
  act given to Dabba, and the five valid givings” (§195 lists only the valid ones), g10 “The roots of the other three
  legal issues, and disputes as wholesome, unwholesome or indeterminate” (§220); page 7 g13 “… and learning the
  Buddha's word” (§285 does not say whose language “sakāya niruttiyā” is).
- Reviewers' changes read by the lead: page 6 g11 inShort corrected to §227's duties that are not legal issues (to a
  teacher, a preceptor, one with the same preceptor or teacher); g12 §229 “sambahulā” “many”, §230 the residents
  decide whether they can settle it (read); g4 and g6 counts the text does not state removed; niyassa “dependence”,
  “in accordance with the Dhamma”, “group of six” as the book's guides; g13 vuṭṭhāpetvā “made to stand aside”; g14
  §235 “Sace jānāti” without a subject (“if it is known that …”), paccukkaḍḍhitabbaṃ “to be withdrawn”; g16 the giver
  of consent's pācittiya only in the Saṅgha case (§239); thullavajja “grave fault” in g8 and g17. Page 7: g1
  viggayha left in Pāli; g3 the six teachers told to take the bowl down themselves (read, §252); g4 §253 “do not rest
  properly … scraping”, “creases … shark's-tooth pattern” (DPD); g5–g7 caya “a built-up base”; g6 the door fittings
  named only as “frame and fittings”, maṇḍalika and dhūmanetta in Pāli; g7 candanikā in Pāli; g9 dhotapādaka “mat for
  washed feet”; g10 the dukkaṭa for carrying a pole with a net; g11 §273 “according to the Dhamma” (no offence named);
  g12 tantaka, kavaṭa, vidha, “sobhaṇa guṇaka” in Pāli. The lead removed one reading the reviewer had added to page 7
  g13 (a remark on the words “sakāya niruttiyā”; the guides make none on the Pāli's wording).
- Left as drafted: §192 “dūsitā” “violated”; §193 “dabbā evaṃ nibbeṭhenti” “the worthy do not clear themselves like
  that”; §274 “kuppaṃ karoti” “raises an outcry”; §256 paṭiggaha “thimble” (from the context; DPD “receptacle”);
  §275's beard styles as dukkaṭas under the text's …pe…; §208–209 “tīhi aṅgehi” is the text's own count, the guide
  gives only the five printed factors.

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check` 0 problems. `check_site` BAD 0 (78 pages).
`plant_test --pages=cv:6,cv:7`: **22 of 22** caught. Playwright, page 6 with a guide open at 1280 and 390 px: no
horizontal overflow.

**New source errors.** CST-173–181 (misprints in `vin02m3`, each counted once in the XML): §145 “ki ayaṃ”, §147
“aññattaro”, §152 “dvemāsappaṭicchānnānaṃ” (the three noted by the last run, now read), §198 “Kammāni tīṇi” for
“Katamāni”, §206 “sampajānamusā ‘bhāsati”, §217 “āyattiṃ” and “ācaravipattiyā”, §236 “uttarāsaṅga karitvā”, §268
“sañjikāputt…”. Not logged: §249 “bāhiralomiṃ” beside “bāhiyalomi(ṃ)” (both printed; two readings); §196 “..pe”,
§198/§199 “yathāsupinantenā”/“yathā supinantenā” (punctuation and spacing).

**For the owner.** Nothing to decide.

**Next.** `cv`, guides, part 4: page 7 g14–g15 and pages 8–9 (31 guides; the run may stop at 30).

## 2026-12-09 — Cūḷavagga (`cv`): guides, part 4 (page 7 g14–g15, page 8, page 9 g1–g14)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** 30 guides: page 7 g14–g15 (the Khuddakavatthukkhandhaka's end, §286–293), page 8 g1–g14 (the
Senāsanakkhandhaka, §294–329), page 9 g1–g14 (the Saṅghabhedakakkhandhaka, §330–354); 110 of the book's 150. Page 9's
g15 (§355) is left for the next run (the chunk's limit of 30). Drafted by six agents (private scratch directories) and
reviewed by five fresh ones (`docs/REVIEW_BRIEF.md`; about 75 changes, all narrowings, corrections or harmonisations),
every file passing `bd_vin.py checkfile`. The lead read the main corrections in the Pāli (§307: Anāthapiṇḍika gives the
last space to Prince Jeta, who asks for it as his own gift; §320: the reciting newer bhikkhu on an equal or higher seat,
the senior on an equal or lower; the furnishings at the death of King Pasenadi's grandmother (ayyikā); §321–322: the
thullaccayas as printed, ten).
- Part names changed (guide and `data/divisions/cv.json`) to what the units hold, as drafters and reviewers proposed:
  7 g15 “… misconduct, and metal, wooden and clay ware” (§293); 8 g3 “Whitewash, colour and pictures; foundations,
  inner rooms and verandas” (§300); 8 g6 “Anāthapiṇḍika acquires the Jeta Grove, and giving building work”; 8 g7 “The
  best seat, water and food: honour by seniority” (who is to be bowed to is §312, in g8); 8 g9 “Making bhikkhus get
  up, and assigning lodgings”; 8 g10 “Upananda keeps two lodgings, and sharing seats” (§320 has nothing on the rains);
  8 g13 “Furnishings used elsewhere, care of lodgings, and meals for the Saṅgha”; 9 g1 “Anuruddha’s going forth:
  Mahānāma, his mother and Bhaddiya”; 9 g4 “Devadatta wins over Ajātasattu and loses his psychic power”; 9 g11
  “Eating in threes, and the five points”.
- Reviewers' changes read by the lead (the main ones): 7 g14 the “Live!” rule is general (§288), “Live long!”; 7 g15
  usseḷeti “whistle”, nalāṭika left in Pāli (DPD has two senses); 8 g1 kāḷaka not rendered as an animal; 8 g2 all four
  charnel-ground beds; 8 g4 caya “facing”, as 7 g15 and 8 g3; 8 g5 the verse's na limpati, nirūpadhi; 8 g6 §307 (above),
  khaṇḍaṃ phullaṃ “broken and cracked”; 8 g7–g8 “not to be kept back from the order of seniority”, gihivikata
  “householders' furnishings”; 8 g10 §320 (above); 8 g11 “the Assaji and Punabbasuka bhikkhus”, §322's words of the
  Kīṭāgiri bhikkhus; 8 g12 the legal cases of an unfinished building (“claims to be one of the listed kinds”); 8 g14
  opuñjitvā left in Pāli (DPD's sense does not fit; the lead removed the reviewer's remark on it); 9 g1 “Come, friend,
  we will both go forth” is Anuruddha's (§330); 9 g4–g5 the pots of food “are brought” (passive); 9 g5 and g9
  sammannati “honours (with requisites)”; 9 g8 the later groups of assassins make no confession; 9 g10 Devadatta's
  claim to the elephant keepers, not a promise; the verses' ito paraṃ, karissasi; 9 g12 only Sāriputta speaks; 9 g13
  mahāvarāha “mighty elephant” (DPD 2), “like the young elephant”; 9 g14 “with eight or fewer there is dissent but no
  split” (§351, the table checked row by row).
- Left as drafted: words of building and furniture whose sense is unclear stay in Pāli (aḍḍhayoga, hammiya, masāraka,
  āsandika, sattaṅga, apesi, sūcika, ghaṭika, uddasudha, dhūmakālika, hatthinakha, vāḷa …); “Na pariyāpuṇanti” (§292,
  302, 303) “when that does not serve”; §330 “ahaṃ tayā” and §331 “yampi na nivatto” left out of the telling; §318
  utukāla “the rest of the year” (set against the three months of the rains).

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check` 0 problems. `check_site` BAD 0 (78 pages).
`plant_test --pages=cv:8,cv:9`: **21 of 21** caught. Playwright, page 8 with a guide open at 1280 and 390 px: no
horizontal overflow.

**New source errors.** CST-182 (§343 “puggalāna niggahāya”), CST-183 (§334 and §341 “kathaṃ na mayaṃ tena”, against
“naṃ” five times), CST-184 (§354's reference note “ittivu. 18”), each counted in the XML. The drafters' other finds
were already logged by the hand-written parts' run (CST-155–160, 163: §297 “orācesuṃ”, §310 “sāriputtaṃ”, §321
“puggallena”, §323's three, §345 “nisīdisuṃ”). Not logged: §345 “vissasi”/“vissāsi” (both possible forms), §313
“paṭibāhetabbaṃ” beside §311's “paṭibāhitabbaṃ” (a spelling), §353's stray space in a reference note.

**For the owner.** Nothing to decide.

**Next.** `cv`, guides, part 5: page 9 g15 and pages 10–12 (30 guides).

## 2026-12-09 — Cūḷavagga (`cv`): guides, part 5 (page 9 g15, pages 10–12)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** 30 guides: page 9 g15 (§355, Upāli's questions on who is doomed), page 10 g1–g11 (the Vattakkhandhaka,
§356–382), page 11 g1–g7 (the Pātimokkhaṭṭhapanakkhandhaka, §383–401), page 12 g1–g11 (the Bhikkhunikkhandhaka,
§402–436); 140 of the book's 150. Drafted by seven agents (private scratch directories; the four parallel sets of
duties, page 10 g8–g11, from one template) and reviewed by five fresh ones (`docs/REVIEW_BRIEF.md`; about 110 changes,
all narrowings, corrections or harmonisations), every file passing `bd_vin.py checkfile`.
- Part names changed (guide and `data/divisions/cv.json`) to what the units hold, as the reviewers proposed: 12 g5
  “Muddy water and exposure, and the exhortation” (§411 opens with them); 12 g6 “Accepting the exhortation, bhikkhunīs’
  dress and ornaments, and the requisites of the dying” (§414–415, §419).
- Reviewers' main changes, read by the lead: the book's settled wordings applied (niyassa “dependence”, lomaṃ pāteti
  “is subdued”, netthāraṃ vattati “works for his release”, sammannati “appoints” of an appointed bhikkhu or bhikkhunī);
  12 g5 §411: a dukkaṭa only where the text prints one (splashing with muddy water; in the exposure list only
  “Yo sampayojeyya”), read in the Pāli; 9 g15 §355: the doomed cases as the text lists them, the bracketed case
  included, no count; 10 g8–g11: the shared passages worded as g6, anabhirati “vūpakāsetabbo” (masculine, §376, 378,
  382) “is to take him away”, §380's feminine “vūpakāsetabbā” “is to remove it”; 11 g3 §386 a `pali` value shortened
  to “Yo suṇeyya, āpatti dukkaṭassa” (the old one lacked its “Na”); 11 g5 harmonised with g3–g4; 12 g1 Ānanda asks for
  women's going forth, the four fruits named; 12 g2 sampanne “flourishing”, not “ripe”; 12 g7 §421 no longer says who
  receives the bhikkhunīs' stored food (see CST-192); 12 g6 a `pali` value removed from a table cell it did not fit.
- The lead: 12 g9 §426 “keep back all but eight” → “keep to seniority for eight bhikkhunīs only (aṭṭheva)”, as the
  Pāli; the formal posture ukkuṭikaṃ nisīditvā is “squats” in 12 g8 and g9, as in 12 g4–g5 and page 1 (the reviewers'
  “on tiptoe” is the Sekhiyas' ukkuṭikā; the review brief had given it too widely).
- Left as drafted: words of unclear sense in Pāli (saguṇaṃ katvā, pādakathalika, ubbhajitvā, uhatā, masāragalla,
  kammappatta, aṭṭhilla, mahāraṅga …); §367 “Kenajja, bhante, yuttaṃ?” untranslated; §376/§380 uddisitabbo,
  paripucchitabbo in Pāli; §413 “pāsādikena bhikkhunisaṅgho sampādetu” rendered with the Pāli beside it; §431 “na
  sammati” “does not work out”.

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check` 0 problems. `check_site` BAD 0 (78 pages).
`plant_test --pages=cv:10,cv:12`: **21 of 21** caught. Playwright, page 12 with guide g6 open at 1280 and 390 px: no
horizontal overflow.

**New source errors.** CST-185 (§364 “nisīditabba.”), CST-186 (§364 “piṇḍipāto”), CST-187 (§368 “Sace kaṭacchu vā”),
CST-188 (§380 “pamajitvā”), CST-189 (§399 “Saṃviñjati”), CST-190 (§402 “mahapajāpati”), CST-191 (§403 “sāvassā. Hotu
upasampadā.”), CST-192 (§421 the main text “bhikkhūhi bhikkhunīhi” the same as its variant note, against the
bhikkhus' clause), each counted in the XML. Already logged: §356 “pānīyenipi”, §358 “kiraṃ”, §385 “sannipūtitvā”. Not
logged: §385 “arahataphala-” (a spelling), §401 “katīhākārehi”, §366 “paññāpessāmi”, §370 “paripphositvā
pariphositvā”, §413 “bhikkhunīsaṅgho”, §393 a missing full stop.

**For the owner.** Nothing to decide.

**Next.** `cv`, guides, part 6: pages 13–14 (10 guides); then `guides_in_progress` removed and the maps.

## 2026-12-09 — Cūḷavagga (`cv`): guides done (part 6, pages 13–14)

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** 10 guides: page 13 g1–g4 (the Pañcasatikakkhandhaka, §437–445), page 14 g1–g6 (the Sattasatikakkhandhaka,
§446–458); **150 guides in the book**, `BOOKS['cv']['guides_in_progress']` removed. Drafted by three agents (private
scratch directories) and reviewed by two fresh ones (`docs/REVIEW_BRIEF.md`; 28 changes, all narrowings, corrections or
harmonisations), every file passing `bd_vin.py checkfile`.
- Part names changed (guide and `data/divisions/cv.json`): 14 g2 “Yasa’s reproval revoked: the jewel of the royal court
  and the ruling on gold and silver” → “Maṇicūḷaka and the Blessed One on gold and silver, and the Vajjiputtakas move to
  suspend Yasa” (the drafter's point, read by the lead in §448–449: nothing is revoked there, Maṇicūḷaka is a headman
  (gāmaṇī), and §449 ends with the Vajjiputtakas meeting to do an ukkhepanīyakamma); 13 g3 “… training rules, Ānanda’s
  five dukkaṭas, and Purāṇa” (§443–444 are in the unit); 14 g5 “… and the matter is referred to a committee”.
- Reviewers' main changes, read by the lead: 13 g1 “some of those not free from passion wept” (appekacce, §437); 13 g3
  the critics of abolishing the minor rules are not said to be laypeople (bhavissanti vattāro, §442); 14 g1 the four
  stains of moon and sun counted four; paṭisāraṇīyakamma “act of apology”, as DPD; 14 g2 the Blessed One, not the court,
  at Rājagaha, and the flow step's English made to fit its Pāli (§448); 14 g3 “Pure adhammo dippati …” as “before …”,
  the Dhamma and Vinaya pairs kept apart, -mattā “about”, Revata “answers” the ten points; 14 g4 “Pāpikaṃ no, āvuso,
  kataṃ” not “we have done wrong”; 14 g6 the place and offence named only for the nine points found not allowable
  (§457), “in the Campeyyaka” left in Pāli; the ten points worded alike in g1, g3, g5, g6.
- The lead: 14 g4 bhattavissagga “serving a meal”, as DPD. Left in Pāli as of unclear sense: kulava (§445), kullaka
  (§455), bhūmi as an address (§455).

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check cv` 0 problems. `check_site` BAD 0 (78 pages).
`plant_test --pages=cv:13,cv:14`: **20 of 20** caught. Playwright, page 14 with guide g1 open at 1280 and 390 px: no
horizontal overflow.

**New source errors.** CST-193 (§445 “karissathā’’ti?.”), CST-194 (§446 “karomā’’ti te. Tassa”), CST-195 (§452
“Nāvuso, kappatī’’ti?”), CST-196 (§455 the comma after “jaḷogiṃ” and the page mark), CST-197 (§457 the second answer
without its opening quotation mark), CST-198 (§457 the tenth declaration without its closing quotation mark), each
counted once in the XML. Not logged: §445's single opening quotation mark, §448's stray comma, §457 “Kiṃ āpajjatī’’ti.”
and “Kattha paṭikkhitta’’nti.” with full stops, “dasavatthūni” as one word.

**For the owner.** Nothing to decide.

**Next.** `cv`, maps: `tools/maps_cv.py` (the master map) and the mind map.

## 2026-12-09 — Cūḷavagga (`cv`): maps; the book is finished

**Sources.** tipitaka-xml 0b50d33, tipitaka.lk ff1c05c, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: no change.

**Built.** `tools/maps_cv.py` (new, on `maps_prj.py`'s pattern but for a book of khandhakas, which has no training
rules): the master map's tables are the 14 pages (khandhaka, §, section headings, guides, words); how each khandhaka
closes (its line “…kkhandhako paṭhamo.” … “dvādasamo.”, ordinals asserted in order; the Samatha's only line
“Samathakkhandhakaṃ niṭṭhitaṃ catutthaṃ.”, no summary verse; the seven stated topic counts “Imamhi khandhake vatthū …”
read by hand, `VATTHU`: 7, 5, 19 and “vattā cuddasa”, 30, 100, 23, 25; the summary verses' lines; the book's two closing
lines); the two stated numbers set beside the text's own marks, asserted (the Kamma's seven acts closed “…kammaṃ
niṭṭhitaṃ paṭhamaṃ … sattamaṃ”; the Vatta's fourteen numbered “…vattakathā” headings); the centred section-closing
lines and the recitation sections (page 7 has only “Dutiyabhāṇavāro niṭṭhito.”); the 25 sentences “Tena samayena
buddho bhagavā … viharati …” / “Tatra sudaṃ bhagavā … viharati …” in order, nine places; “anujānāmi, bhikkhave”,
“na, bhikkhave,”, “āpatti dukkaṭassa” and “āpatti thullaccayassa” counted page by page (no other class in these words,
asserted); 25 names, every form asserted (`FORMS`), with the words that are not names taken out first, each asserted
(`NOT_NAMES`: channaṃ §343, §385, channā §181, dabbā §193, §265, purāṇaṃ §263, purāṇamallī §420; Anāthapiṇḍika's name
inside the place “jetavane anāthapiṇḍikassa ārāme” not counted); the 150 guides one by one with the heading each
begins under. Mind map: 14 branches, 150 leaves; only “Dutiyabhāṇavāro” (pages 12, 14) and “Tatiyabhāṇavāro” (8, 12)
name leaves on two pages (`check_shared`), no lines. `books.py` cv `maps`. bhi, pct and prj maps regenerated: unchanged.

**Review.** A fresh agent read every statement of the maps against the data and CST: no count wrong; seven wordings
changed, each read by the lead in the text: the Khuddakavatthu's “Evaṃ dasasatā vatthū …” stands near the end of its
verse, not last (three lines follow); the setting sentence opens the first ten khandhakas and four sections inside them
(§46, 56, 65, 189: now asserted); the Pañcasatika “opens with the news of the final passing, in Mahākassapa's words”,
the Sattasatika “a hundred years after it” (both asserted); page 14's recalled stays §447–449 (asserted); the Kamma's
seven and the Vatta's fourteen said to “match”, not to “be”; channā on page 5 named among the non-names; the mind
map's note no longer gives a word range for the guides (they run 235–1,150); the headings count's note made exact.

**Checks.** `check_site` BAD 0 (81 pages). `plant_test --pages=cv:1,cv:7`: **22 of 22** caught. Playwright, the three
maps at 1280 and 390 px (no horizontal overflow) and the mind map's full-screen view.

**New source errors.** None.

**For the owner.** The Cūḷavagga is finished (14 pages, 150 guides, three maps): `autopilot` can be merged into `main`.

**Next.** The Mahāvagga (`mv`), text setup.

## 2026-12-13 — Mahāvagga (`mv`): text setup, part 1 (the readers, the plan, the checker)

**Sources.** tipitaka-xml 48ae6ef (2026-12-10), tipitaka.lk aa811db (2026-12-10), pitaka.lk-archive 59271ad: both
moved upstream since the last run; the data of bhi 1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start and
again after every change to the readers: **no change** (`git diff data/` empty). The run of 2026-12-09 08:42 that took
the lock left nothing behind (no commit after "run started"); its lock was four days old and was taken over.

**The book.** `vin02m2` heads itself "Mahāvaggapāḷi" (one `<head rend="book">`), ten chapters "1. Mahākhandhako" …
"10. Kosambakakkhandhako", §1–477; CST's numbered headings run 1–280 through the book, **each khandhaka's last one
"N. Tassuddānaṃ"** (the summary verse's heading, after the khandhaka's own closing line). Bold: 30 runs, all in one
paragraph of the Uposathakkhandhaka (page 4). Buddha Jayanthi: `vp-mv*.json` (6 files), the book's heading
"මහාවග්ගපාළියා" of level 4 (`bjt_start` (4, 0)), the ten khandhakas of **level 2** (`bjt_chapter` 2, new in
`books.py`, read by `bjt_vin.sections` and `check_site.bjt_expected_kh`; 3 elsewhere), **no heading inside any
khandhaka**: CST's headings have no counterpart but the centred closing lines ("බොධිකථා නිට්ඨිතා." …).

**12 pages** (`books.py` `plan`, `bjt_plan`, as decided on 2026-12-07): the Mahākhandhaka in three at CST's numbered
headings 1–14, 15–24, 25–67 (`('heads', 1, a, b)`), the other nine khandhakas a page each. Words of Pāli per page (the
numbered paragraphs; closing lines left out): 1 Mahākhandhaka (1) 9,964; 2 (2) 8,035; 3 (3) 7,438; 4 Uposatha 9,844;
5 Vassūpanāyika 5,432; 6 Pavāraṇā 8,442; 7 Camma 4,651; 8 Bhesajja 12,292; 9 Kathina 4,110; 10 Cīvara 10,153;
11 Campeyya 9,516; 12 Kosambaka 6,386. **Pages 1, 2, 4, 6, 8, 10 and 11 count as two in the text runs.**

**Readers** (every change checked against the built books' data: unchanged).
- `cst_vin._text`: a space between a paragraph number and its dot ("<hi rend="paranum">199</hi> <hi rend="dot">.</hi>",
  §199) is the same mark.
- `cst_vin._kh_units`: `indent` lines (§53's line on the five hundred logs, §177's count of the cases) are lines of
  the text; a `hangnum` paragraph (the number alone, §39 and §131) opens a unit whose text is the verse lines after
  it; **a heading whose section has no number of its own** ("45. Apalāḷanavatthu", "46. Kaṇṭakasāmaṇeravatthu" in
  §108, "75. Sīmāsamūhanana" in §144, "158. Mahākaccānassa pañcavaraparidassanā" in §257) is a line of rend `subhead`
  of the unit before (shown centred, as the Pārājikapāḷi's "Vinītavatthuuddānagāthā"), and `build_site.rules` lists it
  among the page's "Sections", linked to that unit's row; the closing line "Mahākhandhako paṭhamo." has one k
  (`KH_END1`); **the Mahākhandhaka's summary verse is a numbered paragraph** (§131, under "67. Tassuddānaṃ", after the
  khandhaka's closing line): the closing line then stays in §130's unit, heading and verse are the unit §131, and the
  closing lines begin at the first centred line after it ("Imamhi khandhake vatthūni ekasatañca dvāsattati.", the
  trailer). In the other nine khandhakas the closing lines begin at the khandhaka's own line and hold the
  "N. Tassuddānaṃ" heading and the summary verse, as in the Cūḷavagga.
- `bjt_vin.kh_cut`: where Buddha Jayanthi has no heading to cut a part at, `bjt_plan` {'kh_after': t} / {'kh_upto': t}
  cut after / up to the one centred entry with that Pāli: the Mahākhandhaka at "චතුත්ථකභාණවාරං නිට්ඨිතං." (CST's
  page 1 ends "Catutthabhāṇavāro niṭṭhito.") and "උපසම්පාදෙතබ්බඡක්කචුද්දසවාරං නිට්ඨිතං." (page 2 ends
  "Upasampādetabbachakkaṃ niṭṭhitaṃ."); `bjt_plan` {'end_from': 'ඉමම්හි ඛන්ධකෙ'} begins page 3's closing entries at
  "ඉමම්හි ඛන්ධකෙ වත්ථු එකසතං ද්වාසත්තති." (Buddha Jayanthi too puts its summary verse after "මහාක්ඛන්ධකො පඨමො."),
  so its verse lines up with CST's §131. Buddha Jayanthi gives the Uposatha's "තතියකභාණවාරං." after the khandhaka's
  closing line (CST before it): shown as given, in the closing block.
- `check_site.cst_chapter`: a number alone on its line in cstall ("39 .", "131 .") numbers the line after it;
  `bjt_expected_kh` applies `kh_after` / `kh_upto` and the chapter level.

**Trial build of all 12 pages** (not committed: generated with every flagged row taken as read, then deleted).
`check_site` BAD 0 (94 pages; it had caught §39 and §131 before the cstall reading was taught); Playwright, pages 1,
3, 4, 7, 11 at 1280 and 390 px: no horizontal overflow. `plant_test --pages=mv:1,mv:3,mv:4,mv:12`: **43 of 43**
planted errors caught (the bold plant exercised on page 4, the only page with bold; skipped on pages 1, 3, 12; the
closing-line plant skipped on page 1, which has none; the footnote plant skipped on page 12). After the trial files
were removed: `check_site` BAD 0 (81 pages; the home page lists the Mahāvagga's 12 planned pages, unlinked), `plant_test` 11 of 11 (bhi 1, the default page).

**The aligner's flags, to be read in the text runs** (* likeness below 0.8; the others an edge below 0.6): 1 §8*,
12*, 13*, 14, 15*, 21*, 22*, 24–26, 31, 35, 54*, 57, 58*, 59; 2 §81, 83; 3 §89, 91–93, 95, 96, 98–100, 102, 103, 106,
116*, 117*, 125, 126; 4 §178–181, 183; 5 §184, 186, 190*, 191*, 192, 197, 198, 201, 202*, 203–205, 208; 6 §211–214,
218–221, 227–231, 233, 234, 237, 238*, 239–241; 7 §244–247, 249, 252–256, 259; 8 §262, 269, 273, 274, 276, 278–289,
294, 295, 298*, 299, 300, 301*, 302, 304, 305; 9 §310, 315, 316*, 318, 321*–323*, 325; 10 §330–337, 340–346, 348,
352, 357, 362–364, 366, 370–373, 375, 376, 377*, 378*, 379; 11 §381–387, 392, 394, 396, 399, 411–417, 422–428,
433–439, 444–450; 12 §457, 464–467, 473–475, 477. No row of several CST paragraphs. Most are endings: CST closes a
section with a centred line ("Adassane ukkhepanīyakammapaṭippassaddhikathā niṭṭhitā.", page 11 §448) that Buddha
Jayanthi does not have there, or gives elsewhere.

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `mv`, text setup part 2: the commentary (`vin_text.comm_head`/`comm_part` for `vin02a2`), then the text runs.

## 2026-12-13 — Mahāvagga (`mv`): text setup, part 2 (the commentary)

**Sources.** tipitaka-xml dee4330 (2026-12-13, moved again upstream), tipitaka.lk aa811db, pitaka.lk-archive 59271ad;
the data of bhi 1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: **no change** (`git status` clean).

**The commentary.** `vin02a2` heads itself "Mahāvagga-aṭṭhakathā" (after the Namo line and "Vinayapiṭake"); its ten
chapter headings are the mūla's in -aṃ ("1. Mahākhandhakaṃ" … "10. Kosambakakkhandhakaṃ", each found once, in
order), each chapter closed "<name>vaṇṇanā niṭṭhitā."; after the last, "Samantapāsādikāya vinayasaṃvaṇṇanāya",
"Mahāvaggavaṇṇanā samattā." and "Mahāvagga-aṭṭhakathā niṭṭhitā." (page 12's 'end'). The Mahākhandhakavaṇṇanā opens
with the book's verses (page 1's 'intro', after its first section heading "Bodhikathā") and closes with its own
trailer (page 3's 'end'). Inside a chapter, 129 section headings (exactly the XML's subheads but the book's title),
"…kathā", as in the Cūḷavagga-aṭṭhakathā; but **85 of them have no closing line** (e.g. "Bimbisārasamāgamakathā",
"Uposathāgārādikathā"). Read by script: no number stands after a section's closing line without a new heading before
it, so a label's section is always the last heading before it. Its numbers are the mūla's; no number twice.

**`vin_text.kh_part`** (`comm_part('mv', n)`): `cv_part` made general for both books of khandhakas (`KH`: name, the
book's last line, spellings read as one, numbers allowed twice, `open_ok` for sections without a closing line). The
Mahākhandhaka's three pages are cut at the first number of each page's range (§1, §64, §86) with the section headings
standing straight before it. Labels per page: 36, 14, 37, 40, 12, 17, 17, 32, 6, 39, 13, 12 (page 11, 71 CST
paragraphs, has 13: the commentary passes over most of the Campeyyakkhandhaka's acts). Checked by script: every
label's numbers (ranges such as '44-9', '98-9' read in full) are CST unit labels of its page; every non-blank line of
the file but the three lines of front matter and the ten chapter headings stands in exactly one page's part. The
Cūḷavagga's, Pārājikapāḷi's, Pācittiyapāḷi's and Bhikkhunīvibhaṅga's commentary parts compared with the old reader's:
identical. `comm_head('mv')`, `add_sources_vin.COMM_BOOK['mv']`. A trial `--dry` of four quotes (page 1 'intro' and
'44-9', page 3 '116', page 12 'end') gave the passages and citations ("Samantapāsādikā, Mahāvagga-aṭṭhakathā,
Mahākhandhakavaṇṇanā, Uruvelapāṭihāriyakathā §44–9"); not committed.

**Checks.** `check_site` BAD 0 (81 pages; it re-copies every quote of the four built books); `plant_test` 11 of 11
(bhi 1).

**New source errors.** CST-199 (vin02a2, "Paṇḍavatthukathā niṭṭhitā." for the heading's and the mūla's "Paṇḍaka-",
§109), CST-200 ("Ubhatobyajjanakavatthukathā niṭṭhitā." for "Ubhatobyañjanaka-", §116); `MV_SEC_SAME` reads each as one
section with its heading.

**For the owner.** Nothing to decide.

**Next.** `mv`, text part 1: pages 1–3 (pages 1 and 2, above 8,000 words, count as two each).

## 2026-12-13 — Mahāvagga (`mv`): text, part 1 (pages 1–3)

**Sources.** tipitaka-xml dee4330, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (unchanged since the last run); the
data of bhi 1–15, pct 1–12, prj 1–22 and cv 1–14 regenerated at the start: **no change** (`git status` clean).

**Built.** The Mahākhandhaka's three pages (§1–63, §64–85, §86–131; 63, 22 and 46 CST paragraphs in 59, 22 and 44
rows; 275, 206 and 226 Buddha Jayanthi units), `books.py` `built` [1, 2, 3], `build_site mv` (computed ledes; the
contents page and home page link them).

**Read by hand in both Pāli texts** (`tools/align_view.py`, and each Buddha Jayanthi entry printed whole where an edge
was in doubt; all in `tools/tr_spec.py`):
- **Rows joined** (`bjt_join`, a note under each): page 1 §7–8 (its “4.” holds §7's last sentence and Brahmā's
  thought), §12–13 (its “9.” ends with “Atha kho bhagavā pañcavaggiye bhikkhū āmantesi:”; its “8.”, the second refusal,
  had been put in §13's row), §25–26 (its “7.”: Yasa reaching Isipatana and the Blessed One walking at dawn), §57–58
  (its “8.”: the meal announced and the entry into Rājagaha); page 3 §102–103 (its “55.”: setting out for Dakkhiṇāgiri
  and the return), §125–126 (its “12.” ends with “Paṭhamaṃ upajjhaṃ gāhāpetabbo … tiṭṭhāhī”).
- **Shifts** (`bjt_shift`, page 3): §117 −2 (the rulings on one without a preceptor and on the Saṅgha as preceptor,
  Buddha Jayanthi's “1.”, “2.”, left in §116's row), §126 −1 (“13. Bālā abyattā anusāsanti …”), §127 −1 (its “23.”, the
  motion for upasampadā, opening with CST's last clause of §126).
- **Read, no change**: page 1 §14, 15, 21, 22, 54 (Buddha Jayanthi gives in short what CST writes out), §24, 31, 35, 59
  (CST's section closing lines, not in Buddha Jayanthi there); page 2 §81, 83 (the same); page 3 §89, 91–93, 95, 96,
  98–100, 106 (each ending with CST's “…vatthu niṭṭhitaṃ.” / “…kathā niṭṭhitā.”), §116 (Buddha Jayanthi's own closing
  line “අනුපසම්පන්නෙකාදසවත්ථු නිට්ඨිතං.”), §127.

**Checks.** `check_site` BAD 0 (85 pages); `plant_test --pages=mv:1,mv:3` **21 of 21** caught (bold skipped: no bold
on these pages); Playwright, pages 1 and 3 and the contents page at 1280 and 390 px: no horizontal overflow.

**New source errors.** CST-201 (vin02m2, the centred closing line “Nissapaṭippassaddhikathā niṭṭhitā.” for the
heading's “Nissayapaṭippassaddhikathā”, §83, page 2; shown as given).

**For the owner.** Nothing to decide.

**Next.** `mv`, text part 2: pages 4–6 (pages 4 and 6, above 8,000 words, count as two each).

## 2026-12-13 — Mahāvagga (`mv`): text, part 2 (pages 4–6)

**Sources.** tipitaka-xml dee4330, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (unchanged since the last run); the
data of bhi 1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–3 regenerated at the start: **no change** (`git status` clean).

**Built.** The Uposatha-, Vassūpanāyika- and Pavāraṇākkhandhaka (§132–183, §184–208, §209–241; 52, 25 and 33 CST
paragraphs in 52, 24 and 33 rows; 283, 144 and 204 Buddha Jayanthi units), `books.py` `built` [1–6], `build_site mv`
(computed ledes; contents and home page).

**Read by hand in both Pāli texts** (`tools/align_view.py --full`; all in `tools/tr_spec.py`):
- **Row joined** (`bjt_join`, a note under it): page 5 §190–191. Buddha Jayanthi's “36.” is CST's second part of §190
  (the aligner had put it in §191's row); its “37.” holds §190's last part (“… sambahule bhikkhū uddissa …pe… ekaṃ
  sāmaṇeriṃ uddissa …pe…”) and all of §191 in one entry.
- **Read, no change**: page 5 §202 (the ten cases of leaving for a schism, the same in both; the measure low on a
  repetitive text, a word apart in some cases: CST “tesaṃ/tāsaṃ vacanaṃ”, “amukasmiṃ”, Buddha Jayanthi “me vacanaṃ”,
  “asukasmiṃ”), §205 (Buddha Jayanthi's “saṃghena katikā” for CST's “saṅghena evarūpā katikā”); page 6 §238 (Buddha
  Jayanthi writes out the pācittiya, pāṭidesanīya and dukkaṭa cases, partly in square brackets, where CST has
  “…pe…”). Every other flag (page 4 §178–181, 183; page 5 §184, 186, 192, 197, 198, 201, 203, 204, 208; page 6 §211–214,
  218–221, 227–231, 233, 234, 237, 239–241) is at the ending only: CST's centred section closing line (“… niṭṭhitaṃ.” /
  “… niṭṭhitā.” / “… niṭṭhito.”, at §183, §221 and §233 with its bhāṇavāra line), which Buddha Jayanthi does not have
  there; each read, the text before it the same in both.

**Checks.** `check_site` BAD 0 (88 pages); `plant_test --pages=mv:4,mv:5` **22 of 22** caught (footnote and bold
plants skipped on page 5: none there); Playwright, pages 4–6 at 1280 and 390 px: no horizontal overflow.

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `mv`, text part 3: pages 7–10 (pages 8 and 10, above 8,000 words, count as two each).

## 2026-12-13 — Mahāvagga (`mv`): text, part 3 (pages 7–10)

**Sources.** tipitaka-xml dee4330, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (unchanged since the last run); the
data of bhi 1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–6 regenerated at the start: **no change** (`git status` clean).

**Built.** The Camma-, Bhesajja-, Kathina- and Cīvarakkhandhaka (§242–259, §260–305, §306–325, §326–379; 18, 46, 20
and 54 CST paragraphs in 18, 45, 20 and 52 rows; 129, 307, 148 and 237 Buddha Jayanthi units), `books.py` `built`
[1–10], `build_site mv` (computed ledes; contents and home page).

**Read by hand in both Pāli texts** (`tools/align_view.py`, and each Buddha Jayanthi unit's opening and ending printed
beside CST's lines; all in `tools/tr_spec.py`):
- **Rows joined** (`bjt_join`, a note under each): page 8 §300–301 (Buddha Jayanthi's “46.” holds “Atha kho bhagavā
  keṇiyaṃ jaṭilaṃ … pakkāmi.” and “Atha kho bhagavā āpaṇe yathābhirantaṃ …”; its “47.”, “48.” are §301's); page 10
  §373–374 and §377–378 (its “58.” and “72.” open with “Bhagavato etamatthaṃ ārocesuṃ.”, the last sentence of CST's
  paragraph, and go on with the next paragraph's first ruling or case).
- **Shifts** (`bjt_shift`): page 9, the Kathina's sets of cases, which the aligner had run together: §316 −4 (the
  samādāya set in short and the vippakata-ādāya set, “16.”, “17.”, with their bracketed headings), §317 −4 (the
  vippakata-samādāya cases “1.”–“3.”), §319 −4 (the āsā cases “1.”–“4.”), §322 −3 and §323 −1 (the nine apavilāyana
  cases, three to each paragraph, read case by case); page 10 §376 −1 (“66.”, the first case of a schism).
- **Read, no change**: page 8 §298 (CST gives the gradual talk and going for refuge in short, Buddha Jayanthi writes
  them out); page 10 §330 (Buddha Jayanthi without CST's second “abhayassa rājakumārassa”), §336, §343 (CST's variant
  notes inside the sentence). Every other flag (page 7: 11 rows; page 8: 22; page 9: §310, §325; page 10: 26) is at
  the ending only: CST's centred section closing line, with its bhāṇavāra line at §281, §289, §295 (page 8), §337,
  §352 (page 10), where Buddha Jayanthi has only its own bhāṇavāra line; each read, the text before it the same in
  both. The read entries were written by a script from CST's own closing lines and each checked against the printout.

**Checks.** `check_site` BAD 0 (92 pages); `plant_test --pages=mv:8,mv:9,mv:10` **33 of 33** caught (bold skipped: no
bold on these pages); Playwright, pages 7–10 at 1280 and 390 px: no horizontal overflow.

**New source errors.** CST-202 (vin02m2, “Meṇḍakagahapativattha niṭṭhitaṃ.” for “…vatthu”, §298, page 8), CST-203
(vin02m2 §315: “Bhikkhu atthatakathino cīvaraṃ ādāya pakkamati. Tassa bahisīmagatassa evaṃ hoti –”, the opening of a
case, marked as a centred line; shown so, centred, inside §315's row).

**For the owner.** Nothing to decide.

**Next.** `mv`, text part 4: pages 11–12 (both above 8,000 words, so four in the count).

## 2026-12-13 — Mahāvagga (`mv`): text, part 4 (pages 11–12; the text done)

**Sources.** tipitaka-xml 0e45bf8 (new since the last run: its one change is to `s0517m`, the Paṭisambhidāmagga, not a
Vinaya file), tipitaka.lk aa811db, pitaka.lk-archive 59271ad; the data of bhi 1–15, pct 1–12, prj 1–22, cv 1–14 and
mv 1–10 regenerated at the start: **no change** (`git status` clean).

**Built.** The Campeyya- and Kosambakakkhandhaka (§380–450, §451–477; 71 and 27 CST paragraphs in 69 and 27 rows; 237
and 199 Buddha Jayanthi units), `books.py` `built` [1–12], `build_site mv` (computed ledes; contents and home page).
**All 12 pages of the Mahāvagga are built.**

**Read by hand in both Pāli texts** (`tools/align_view.py`, and each flagged row's last CST lines beside Buddha
Jayanthi's last entry; all in `tools/tr_spec.py`):
- **Rows joined** (`bjt_join`, a note under each): page 11 §382–383 (Buddha Jayanthi's “27.” opens with §382's last
  sentence, “Netaṃ, bhikkhave, appasannānaṃ vā pasādāya -pe- … bhikkhū āmantesi”, and goes on with §383's ruling) and
  §385–386 (its “35.”, the report to the Blessed One, is §385's; its “36.” opens with “Saccaṃ bhagavā -pe- … āmantesi”,
  §385's last sentences, and goes on with §386's ruling).
- **Read, no change**: every other flag (page 11: 34 rows; page 12: 9) is at the ending only: CST's centred section
  closing line (“… niṭṭhitā.” / “… niṭṭhitaṃ.”), which Buddha Jayanthi does not have there; at §396 CST's
  “Vāsabhagāmabhāṇavāro niṭṭhito paṭhamo.” against Buddha Jayanthi's own “වාසභගාමභාණවාරං පඨමං.”. Each read: the text
  before it the same in both (whole-row likeness 0.96–0.99, opening 0.95–1.0). The read entries were written by a
  script from CST's own closing lines, after the printout of each row's last lines was read.

**Checks.** `check_site` BAD 0 (94 pages); `plant_test --pages=mv:11,mv:12` **21 of 21** caught (bold skipped: no bold on
these pages; the footnote plant skipped on page 12, none there); Playwright, pages 11–12 at 1280 and 390 px: no
horizontal overflow.

**New source errors.** CST-204 (vin02m2 §413, the closing line “Pabbājanīyakammakatā niṭṭhitā.” for “…kammakathā”),
CST-205 (§466, “Pācinavaṃsadāyagamanakathā niṭṭhitā.” with short i, against the heading's “Pācīna-”), CST-206 (§394,
“Kassa ca, bhikkhave, saṅghamajjhe paṭikkosanā ruhati? Bhikkhussa, bhikkhave, pakatattassa”, half a sentence of the
text marked as a centred line), CST-207 (§399, “Idha pana, bhikkhave, bhikkhussa hoti āpatti daṭṭhabbā, hoti āpatti
paṭikātabbā…pe…”, a line of the text marked as a centred line). All shown as given.

**For the owner.** Nothing to decide.

**Next.** `mv`, hand-written parts, part 1: pages 1–6.

## 2026-12-13 — Mahāvagga (`mv`): hand-written parts, part 1 (pages 1–6)

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** Titles, ledes, summaries and notes bands of pages 1–6 (`src/mv/vagga-1…6.json`, `band-1…6.html`; quotes
`tools/q/mv1.py` … `mv6.py`, 63 quotes, copied by `add_sources_vin.py --only`): “The Great Chapter (Mahākhandhaka) (1):
From the Awakening to the Going Forth of Sāriputta and Moggallāna (Bodhikathā … Sāriputtamoggallānapabbajjākathā)”,
“… (2): Preceptors, Teachers and Who May Give Upasampadā (Upajjhāyavattakathā … Upasampādetabbachakkaṃ)”, “… (3): Who
May Go Forth and Be Ordained, and the Ordination Act (Aññatitthiyapubbakathā … Āpattiyā adassane ukkhittakavatthūni)”,
“The Chapter on the Uposatha (Uposathakkhandhaka)”, “The Chapter on Entering the Rains (Vassūpanāyikakkhandhaka)”, “The
Chapter on the Pavāraṇā (Pavāraṇākkhandhaka)”. Four blocks a page, all **close**; ledes 148–150 words. **This book's
keys:** the commentary `SMV<page>_<k>`, the text `MV<page>_<§>_MV<page>`.

**Tools.** `add_sources_vin.py`: a text quote of the Mahāvagga cites its khandhaka as “Mahākhandhaka”, not CST's
nominative “Mahākhandhako” (names ending “-khandhako” only; every earlier quote unchanged, `--check` exact).

**Drafting and review.** Drafted by six agents (a page each, three at a time); reviewed by three fresh agents
(`docs/REVIEW_BRIEF.md`, two pages each; 18 changes), every changed point read by the lead in the Pāli:
- page 1: lede “Some thirty Bhaddavaggiya friends” (tiṃsamattā, §36); band, the Āsāḷha full moon goes with Koṇḍañña's
  stream-entry, not with the giving of upasampadā (SMV1_01); “while the teaching on not-self is being spoken”
  (bhaññamāne, §24).
- page 2: lede “Upasena Vaṅgantaputta, of one rains” (ekavasso, §75, read); band “no great affection …” (nādhimattaṃ, §68).
- page 3: lede “None known to be under twenty” (jānaṃ, §99).
- page 4: band “while it is proclaimed up to the third time” (yāvatatiyaṃ anussāviyamāne, §134); §168 restated as the
  text has it (read: where four live, three are not to recite after bringing one's purity; three, two the purity
  uposatha; two, one to determine it).
- page 5: lede §204 (six places and no lodging, not four places), “Upananda's to King Pasenadi”; band “to accept alms
  these three months” (the quote has no “here”).
- page 6: lede §209 “residence” (āvāsa), §233 and §234's rain-cloud case added; band, the commentary's sorting of the
  four pavāraṇā acts restated by the number living there (read against SMV6_03), §218's two-bhikkhu case.
Left doubtful by the reviewers, read and kept: page 1's range §60–63 takes in the people's complaint; page 3 §128's
“right after the upasampadā” rests on the text's tāvadeva; page 4's §143–146 range.

**Checks.** `add_sources_vin.py --check` exact (655 quotes). `check_site` BAD 0 (94 pages). `plant_test
--pages=mv:1,mv:4,mv:6`: **33 of 33** caught. Playwright, page 2 at 1280 and 390 px: no horizontal overflow; its band
at 390 px looked at.

**New source errors.** CST-208 (vin02m2 §126 “kuṭṭhaṃ gaṇḍo kileso” for “kilāso”), CST-209 (§192's closing line
“Sattāhakaraṇīyānujānatā”), CST-210 (heading 133 “Sīmottantikapeyyālaṃ”, its closing line “Sīmokkantika-”), CST-211
(vin02a2 on §76 “Aññattaropi”), CST-212 (vin02a2 on §84 “Imasmi pañcake”), CST-213 (vin02a2 on §116
“Ubhatobyajjanakavatthukathā”). Not logged (unsure): a repeated line “Vācaṃ nicchāretvā vassaṃ upagantabbaṃ.” in the
commentary on §184; §78 “ācamanakumbhiyaṃ”; §192's “Sā ce … ayyā” after a list of male givers.

**For the owner.** Nothing to decide.

**Next.** `mv`, hand-written parts, part 2: pages 7–12.

## 2026-12-14 — Mahāvagga (`mv`): hand-written parts, part 2 (pages 7–12; the parts done)

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** Titles, ledes, summaries and notes bands of pages 7–12 (`src/mv/vagga-7…12.json`, `band-7…12.html`; quotes
`tools/q/mv7.py` … `mv12.py`, 51 quotes, 114 in the book, copied by `add_sources_vin.py --only`): “The Chapter on Hides
(Cammakkhandhaka)”, “… on Medicines (Bhesajjakkhandhaka)”, “… on the Kathina (Kathinakkhandhaka)”, “… on Robes
(Cīvarakkhandhaka)”, “… on Campā (Campeyyakkhandhaka)”, “… on the Kosambī Bhikkhus (Kosambakakkhandhaka)”. Four blocks a
page, all **close**; ledes 148–150 words. **All 12 pages of the Mahāvagga have their title, lede, summary and band.**

**Drafting and review.** Drafted by six agents (a page each, four then two at a time); reviewed by three fresh agents
(`docs/REVIEW_BRIEF.md`, two pages each; 21 changes), every changed point read by the lead in the Pāli or the quote:
- page 7: lede §242 the king has gathered the village heads (Soṇa does not come with them); §259 only four of the five
  allowances are for the border countries, the robe given to one outside the boundary is not (lede and summary); band
  §248 corrected: the one “like a teacher” is six rains senior (avassikassa chabbasso … catuvassassa dasavasso,
  SMV7_03); cuts for length.
- page 8: lede §282 gruel and honey balls, §295 the famine allowances withdrawn, §304 seeds; band §279 “pressing an
  enema”, §295 the words “kappiyakuṭiṃ karoma” are the bhikkhus’, not the people’s (SMV8_04), §305 the days counted
  as the quote counts them (dvīhapaṭiggahitena chāhaṃ …).
- page 9: lede §320–324 (leaving for other reasons) included; band §311 “a finished robe” (katacīvaraṃ).
- page 10: band §367/§369 the Blessed One allows the saṅgha to give the sick-nurses the robes and bowl.
- page 11: lede the six kinds of act at §387 only; band “remain not fully admitted” (anupasampannova).
- page 12: lede “a senior bhikkhu” (vuḍḍhatarassa, §473), not an elder.
Left doubtful by the reviewers, read and kept: page 9's SMV9_02 under the commentary's label 306 (it has none for
307); page 10's summary “robes for the saṅgha, the sick and the dead”; page 12 “Upāli's questions and verses” (§477;
only the first stanza is his), “enters their midst” (SMV12_03, as ambiguous as the Pāli).

**Checks.** `add_sources_vin.py --check` exact (706 quotes). `check_site` BAD 0 (94 pages). `plant_test
--pages=mv:7,mv:10,mv:12`: **32 of 32** caught. Playwright, page 8 at 1280 and 390 px: no horizontal overflow; its band
at 390 px looked at.

**New source errors** (each counted in the XML): CST-214 (vin02a2 on §248 “nissayācāriyo”), CST-215 (vin02a2 on §245
“Gaṇaṅguṇūpāhanā”, the text’s guṇaṅguṇūpāhanā), CST-216 (vin02m2 §313 “Tassaṃ taṃ cīvaraṃ”, 23 parallels “Tassa”),
CST-217 (vin02a2 on §308 “kucchianauvātāropanamattena”), CST-218 (vin02m2 §294 “jā naṃ”), CST-219 (§451 “anā
pattidiṭṭhi”), CST-220 (§462 “imino”), CST-221 (§397 “yamayaṃ”, 11 parallels “yamahaṃ”). Not logged (unsure): §418's
“adhammena samaggehi” / “vaggehi” in the second and third residences; §458 “vārāṇasī” against “bārāṇasī”; the
commentary's lemma “ubbhārāti” on §363.

**For the owner.** Nothing to decide.

**Next.** `mv`, guides, part 1: draw `data/divisions/mv.json` for all 12 pages, then up to 30 guides from page 1.

## 2026-12-14 — Mahāvagga (`mv`): guides, part 1 (divisions for all 12 pages; pages 1–2)

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Divisions.** `data/divisions/mv.json` drawn for all 12 pages: **144 parts** of about 250–1,050 words at CST's own
numbered section headings (several to a part where they are short), and at a story's own turns where one heading covers
a long run (the first discourse, Yasa, the Kassapas, Soṇa, Pilindavaccha, Sīha, Jīvaka, the Kosambī quarrel and
Dīghāvu); the duty lists §66, 67, 78, 79 (about 1,000 words each) a part each; the sets of fifteen of the Uposatha and
Pavāraṇā (§172, 176, 222, 226) a part each. Per page: 14, 11, 10, 14, 8, 15, 7, 18, 7, 15, 15, 10. Words per part
read from the Pāli's openings (word counts and openings printed by script). `BOOKS['mv']['guides_in_progress']` set.

**Built.** 25 guides: page 1 g1–g14 (the Mahākhandhaka from the awakening to Sāriputta and Moggallāna), page 2 g1–g11
(preceptors and teachers, their duties, who may give upasampadā), drafted by five agents and reviewed by four fresh ones
(`docs/REVIEW_BRIEF.md`; about 60 changes). Part names changed to what the units hold: page 1 g11 “The rag-robe, the
fruits and the flower, and the wonders with wood, fire and water”, g12 “… and the discourse on burning at Gayāsīsa”;
page 2 g4 “Dismissing a pupil, and upasampadā by a motion and three announcements” (the brahmin who went forth for food
is §73), g5 “Upasampadā only on request, and the four supports”, g6 “Who may give upasampadā, and the teacher allowed”.
Reviewers' changes in short: speakers the verses do not name left unnamed (§33, §55, §62); “his two former teachers” →
Āḷāra Kālāma and Udaka Rāmaputta (§10, the text does not call them teachers); §19 the Blessed One, nīhārabhatto,
exhorts “the remaining bhikkhus”; “alms round” removed where the text says only gāmaṃ pavisitukāmo (§78); “arranged”
removed (§73, CST aṭṭhitā); §74 “a young man (māṇavaka)”, not a brahmin; “jealous”, “successive” removed (§40–43).
Read by the lead and settled:
- §66 has uddisitabbo, §78 uddisāpetabbo (read in the Pāli): g2 neutral (“the recitation or the questioning is to take
  place”), g7 “he is to be made to recite (uddisāpetabbo)”.
- §67/§79 “Sace … gilāno hoti” opens only the morning paragraph; the village paragraph has its own “Sace … gāmaṃ
  pavisitukāmo hoti” (read): g8 reworded as g3 (a reviewer had left it running over the village, meal and bath).
- adhimatta pemaṃ, pasādo, hirī, gāravo, bhāvanā (§68, §81): one wording in g4 and g9, “affection, confidence, shame,
  respect and esteem (bhāvanā)” (DPD bhāvanā 2).
- One wording across the page-1 guides: Bārāṇasī, āsavas, “the dust-free, stainless Dhamma-eye”, “the Dhamma is well
  proclaimed”, “the great ascetic”, tevācika/dvevācika “by the three-/two-word formula”.
- §8's thrice-made request stands inside CST's square brackets: CST's text, kept.
Left doubtful: §38 makkha “the affront”; §44 “kakudha (arjuna tree)” (DPD's gloss); §56 the nahuta (DPD's value in
the glossary only); §60–61's verse “Eseva dhammo yadi tāvadeva …” construed plainly; §77 “dasavassaṃ nissāya vatthuṃ”
“living in dependence for ten years”.

**Checks.** Every file `bd_vin.py checkfile` ok. `check_site` BAD 0 (94 pages). `plant_test --pages=mv:1,mv:2`:
**20 of 20** caught. Playwright, page 2 with a guide open at 1280 and 390 px: no horizontal overflow.

**New source errors** (each counted in the XML): CST-222 (vin02m2 §7 “idappaccayatāpaaccasamuppādo”, twice right in
§8), CST-223 (§44 “devatā ja mama”), CST-224 (§68 “nādhimattā gāravo”, five times “nādhimatto”). Not logged (unsure):
§79 “otāretabbaṃ” beside §66 and §78 “ohāretabbaṃ” (both verbs exist); §58 “Siṅgīnikkhasuvaṇṇo” once beside
“-savaṇṇo” three times (DPD has both); “natveva”/“na tveva”; §83's “Nissapaṭippassaddhikathā” is CST-201.

**For the owner.** Nothing to decide.

**Next.** `mv`, guides, part 2: pages 3–4 (24 guides).

## 2026-12-14 — Mahāvagga (`mv`): guides, part 2 (pages 3–4)

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** 24 guides: page 3 g1–g10 (the Mahākhandhaka's third part, §86–131: one formerly of another sect, the five
diseases, those not to be given the going forth, Upāli and the boys, Āhundarika and dependence, Rāhula and the novices,
paṇḍakas and the others not to be given upasampadā, the procedure of upasampadā, the four things not to be done and the
summary verses), page 4 g1–g14 (the Uposathakkhandhaka, §132–183, the three sets of fifteen each a guide), drafted by
five agents and reviewed by four fresh ones (`docs/REVIEW_BRIEF.md`; about 55 changes); 49 of the book's 144.
Reviewers' changes in short: page 3 g1 upajjhāyamūlakaṃ “sought from the preceptor”, yācitabbo passive; g2 the
soldiers' own reason (to abstain from evil and do good), kiṃ so pasavati “incurs”; g3 kammārabhaṇḍu kept in Pāli
throughout; g4 jānaṃ with the giving, Ānanda reports the case (no request); g5 adhisīle/ajjhācāre/atidiṭṭhiyā rendered
plainly (DPD), suppavattīni “well recited”; g6 ekena “a single … bhikkhu”; g7 māṇavaka “a young man” (not a brahmin),
karotipi kārāpetipi “does it and has it done”; g8 §120 the waiting bhikkhu's own thought; g10 the summary verse's
nissayo = the four supports. Page 4 g1 each compare row names the act given a dukkaṭa; g4 savara “savages” (DPD);
g5 a reading bringing in §150 removed; g6 the double negative of §155/§159 “must not fail to go” (dukkaṭa for not
going); g7 the dukkaṭa on the teachers who let them go and on those who go without leave; g8 ñāpetabbā “after
informing them” (no motion); g13 the §179 grading in full, as printed; g14 gantabbo “one may go”.
Read by the lead and settled:
- A reviewer's rūpa reading on page 3 g4 cited the commentary's sense (examining coins): narrowed to “the text does
  not say what skill it is” (no commentary in the guides).
- A reviewer added to page 4 g13 a reading “satta tikasatāni = seven hundred”: removed (arithmetic of ours, not
  standard); the item keeps the Pāli.
- A reviewer added to page 4 g11 a remark that §173's second case prints “vaggā samaggasaññino”: removed (a guide makes
  no remark on the Pāli's wording); not logged, since the same words stand rightly 32 times in the book and the case
  could not be told apart by a check text.
- Two part names changed to what the units hold (`data/divisions/mv.json` and the guides): page 3 g3 “… slaves and a
  kammārabhaṇḍu boy” (the sense of kammārabhaṇḍu is uncertain), g7 “… animals, and others not to be given upasampadā”
  (the text does not call §112–115 heinous).
- uddiṭṭhamatte “just recited” (pages 4 g10, g12), a reading from the text's order of moments; §118's closing line
  “ekavīsativāro” named, no count of ours; lohituppādaka's glossary keeps DPD's headword meaning, the items neutral.
Left doubtful: page 3 g1 thullakumārikā “grown-up girls” (DPD “promiscuous women (lit. fat girls)”); page 4 g6 “senior”
and “elder” both for thera; §155 “na me vattatī” “it is not possible for me”; §178 nākāmā (a reading).

**Checks.** Every file `bd_vin.py checkfile` ok. `check_site` BAD 0 (94 pages). `plant_test --pages=mv:3,mv:4`:
**23 of 23** caught. Playwright, page 4 with its guides open at 1280 and 390 px: no horizontal overflow.

**New source errors** (each counted in the XML): CST-225 (vin02m2 §86 “pajjhāyena” after a variant note, for
upajjhāyena), CST-226 (§126 “kileso” for kilāso), CST-227 (§142 “mayañcamhā … nisinno”), CST-228 (§167
“ummattakasammuttiṃ”), CST-229 (§167 “na vā sareyyaṃ”), CST-230 (§172 “vaggā samaggāsaññino”). Not logged (unsure):
§145 “Evañca pana, bhikkhave, sīmā …” without samūhantabbā; §173 above; §163's note repeating the main reading.

**For the owner.** Nothing to decide.

**Next.** `mv`, guides, part 3: pages 5–7 (30 guides).

## 2026-12-14 — Mahāvagga (`mv`): guides, part 3 (pages 5–7)

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** 30 guides: page 5 g1–g8 (the Vassūpanāyikakkhandhaka, §184–208), page 6 g1–g15 (the Pavāraṇākkhandhaka,
§209–241, the three sets of fifteen each a guide, worded as page 4's), page 7 g1–g7 (the Cammakkhandhaka, §242–259);
79 of the book's 144. Drafted by six agents (5 g1–g4; 5 g5–g8; 6 g1–g5; 6 g6–g10; 6 g11–g15; 7 g1–g7; private scratch
directories), every file passing `bd_vin.py checkfile`; reviewed by four fresh agents (`docs/REVIEW_BRIEF.md`; about 55
changes). Reviewers' changes in short: page 5 g4 the bhikkhu's heavy offence named by the text's own steps (parivāsa,
sending back, mānatta, abbhāna; not “rehabilitation”), lomaṃ pāteyya “be subdued”; g5 “how much more when sent for”,
“worry”, “take trouble over”, bhaṇḍa “material”; g6 the village moving or splitting (§201) told apart from the “eseva
antarāyo” cases; g7–g8 purimikā “the earlier (period)”. Page 6 g2 §211 an allowance to squat in the meantime (not a
restriction); g3 the pavāraṇā “is to be given to another conveyor”; g4 the five-row now rests on §216's recollection,
not §215; g5 the rule on one with an offence given as the bhikkhu's recollection, the obstruction clause only where
the text has it; g9 the dukkaṭa is for inviting without searching; g11 “normally” removed; g12 the four silencing cases
(§237) all of a suspender foolish and unable to answer, whatever his conduct; g13 §239's three cases as printed (only
both matter and person known before, reopened after: pācittiya); g15 the two cases examined. Page 7 g1 the teaching
named by its four items (the text does not say “truths”); g2 the verse's “phassā ca kevalā / iṭṭhā dhammā aniṭṭhā ca”;
g3 §248's rebuke as CST prints it (“agāravā appatissā”, the drafter had reversed it); g4 §252 only the offences printed
(climbing a cow's back dukkaṭa, touching its genitals with lustful mind thullaccaya, killing a heifer “dealt with
according to the rule”; none named for the horns, ears, neck or tail); g6 Ānanda prepares the lodging in the Blessed
One's dwelling (his own inference), the grass names left in Pāli; g7 mahāsālā not a place name, “gone outside the
boundary”.
Read by the lead in the Pāli and settled: §248 (CST's main reading agāravā, the variant “sagāravā” in a note), §252,
§237, §239 as the reviewers have them. Page 7 g7 keeps the title “157. Soṇakuṭikaṇṇavatthu” (CST's “158.
Mahākaccānassa pañcavaraparidassanā” stands inside §257, not before a unit; `checkfile` takes the unit's heading).
Left doubtful: page 5 §186 “āgame juṇhe” “at the coming bright fortnight”; §196–197 “vassaṃ pucchitukāmo”; page 6 §228
nākāmā (page 4's reading kept); §233 pārivāsika left in Pāli; §238 the abridged run as printed; §240 vikkhitvā (DPD
“having distracted”); page 7 §253 purisayuttaṃ hatthavaṭṭakaṃ as two things.

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check mv` 0 problems. `check_site` BAD 0 (94 pages).
`plant_test --pages=mv:5,mv:6,mv:7`: **32 of 32** caught. Playwright, page 6 with its last guide open at 1280 and 390 px: no
horizontal overflow.

**New source errors** (each counted in the XML): CST-231 (vin02m2 §247 “disvā upāhanā ārohitvā” for orohitvā),
CST-232 (§202 “Anāpatti vassacchedassati.” twice), CST-233 (§225 “aññarasmiṃ”), CST-234 (the closing line after §226
“Pañcavīsattikā”), CST-235 (heading “133. Sīmottantikapeyyālaṃ”, its closing line Sīmokkantika-). Not logged (unsure):
§189 “na palujjatī” beside §191 “palujjatī”; §192's feminine “Sā ce” for builders of both sexes; §238's abridgement.

**For the owner.** Nothing to decide.

**Next.** `mv`, guides, part 4: pages 8–9 (25 guides).

## 2026-12-14 — Mahāvagga (`mv`): guides, part 4 (pages 8–9)

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** 25 guides: page 8 g1–g18 (the Bhesajjakkhandhaka, §260–305), page 9 g1–g7 (the Kathinakkhandhaka,
§306–325); 104 of the book's 144. Drafted by six agents (8 g1–g4; 8 g5–g8; 8 g9–g13; 8 g14–g18; 9 g1–g4; 9 g5–g7;
private scratch directories), every file passing `bd_vin.py checkfile`; reviewed by four fresh agents
(`docs/REVIEW_BRIEF.md`; about 75 changes, all narrowings, corrections or harmonisations). Reviewers' changes in short:
page 8 g1 the five medicines allowed to be used at the wrong time once received (no time put on receiving); g2–g3
uccāvaca “of various kinds”, nakkhamaniyo “still unbearable”, the boil was another bhikkhu's, §268 “the bhikkhus
thought” (not a question), gharadinnaka left in Pāli; g4 ārāmika “monastery attendant” (DPD; **part name changed** to
“Pilindavaccha and the king's monastery attendants”), the grass ball becomes a golden garland on the girl's head, as
the text tells it; g5 cooking again allowed before the famine, §274's dukkaṭas case by case, pavārita glossed with
DPD's own sense; g6 two famine allowances and the fruit allowance apart, the lotus stalks given by a nāga to
Mahāmoggallāna, the physician's mockery as the Blessed One's thought; g7 ubhatopasannā “both have faith”, potthanikā
“dagger”, the tiger, leopard and bear “in short”; g8 taruṇapasanna mahāmatta “a minister new to faith” (**part name
changed** to “Gruel and honey balls, and the minister new to faith”), the verse's singular; g9 the sugar thrown into
water by Kaccāna's own choice of the two; g10 “with the divine eye”, puṭabhedana DPD's sense; g11 giñjakāvasatha
“brick house”; g12 tapassī “an ascetic” (the “burning away” is §292's own explanation), divā divassa “by day”; g13
tapanīya “tormenting”, the graded talk (not “sees the Dhamma”, which is in the abridgement), §294 “must not knowingly be
eaten”; g14 the cloud over the carts, ussāvanantika DPD's sense; g15 the sectarians' question only, the king's words
literal, the granary filled as the text tells; g16 Meṇḍaka's order literal; g17 aggaḷa “door”, “bhattapaṭipāṭi
aṭṭhitā” “an uninterrupted succession”; g18 “urge (anyone)” (no object in the Pāli), “two boys” (dārakā),
paṭibhāneyyaka DPD's sense, the four great standards as separate cases. Page 9: one English name for each ground of
lifting in all seven guides (pakkamanantika “ending with departure”, niṭṭhānantika “… completion”, sanniṭṭhānantika
“… a decision”, nāsanantika “… loss”, savanantika “… hearing”, āsāvacchedika “cutting off of hope”, sīmātikkantika
“crossing the boundary”, sahubbhāra “lifting together”), “I will … come back”, “attends on”, “reaches the lifting of
the kathina (sambhuṇāti kathinuddhāraṃ)”; g1 “about thirty” bhikkhus, nimittakata/parikathākata narrowed, pāpaṇika in
Pāli; g2 katacīvara only in case 1; g3–g4 each case's own thought, §319 case 8 told apart (no “āsāya labhati”); g6
§323 “when he has gone to that residence with it”; g7 no case of hearing in the five, the closing lines after §325.
Read by the lead in the Pāli and settled: §273 (cooking again allowed before the famine), §312 case 3 and §294 (both
logged below), the part renames (the mind map is written only when every page has its guides).
Left doubtful: §279 who “that foolish man” is (the guide quotes the text without naming him); §293 “amhākaṃ senāpati”;
§294 “jiridanti” rendered “do not tire of” (no Pāli quoted there); §306 asamādānacāra “without taking up [the robes]”;
“reaches the lifting” for sambhuṇāti (DPD “comes to be”); §318–320 “anāsāya labhati, āsāya na labhati” rendered
literally; §319 case 10 printed in case 4's words (said so).

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check mv` 0 problems. `check_site` BAD 0 (94 pages).
`plant_test --pages=mv:8,mv:9`: **22 of 22** caught. Playwright, pages 8 and 9 with every panel opened, at 1280 and 390
px: no horizontal overflow.

**New source errors** (each counted in the XML): CST-236 (vin02m2 §312, the third case prints “idhevimaṃ cīvaraṃ
kāressaṃ, na paccessa” but ends sanniṭṭhānantiko; the ten other such cases read “nevimaṃ”), CST-237 (§294 “jā naṃ
uddissakataṃ” for jānaṃ).

**For the owner.** Nothing to decide.

**Next.** `mv`, guides, part 5: pages 10–11 (30 guides), then page 12 (10).

## 2026-12-14 — Mahāvagga (`mv`): guides, part 5 (pages 10–11)

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** 30 guides: page 10 g1–g15 (the Cīvarakkhandhaka, §326–379), page 11 g1–g15 (the Campeyyakkhandhaka,
§380–450); 134 of the book's 144. Drafted by six agents (10 g1–g5, g6–g10, g11–g15; 11 g1–g5, g6–g10, g11–g15; private
scratch directories), every file passing `bd_vin.py checkfile`; reviewed by four fresh agents (about 60 changes, all
narrowings, corrections or harmonisations). **Part names changed** (`data/divisions/mv.json`): page 10 g7 “A storeroom,
its keeper, dyeing, and cut-up robes” and g8 “The three robes, and an extra robe” (the cut-up robes, §345, stand in g7);
page 11 g10, g11, g14, g15 “Revoking …” for “Lifting …” (paṭippassambheti “revokes”, as the Cūḷavagga's guides).
Reviewers' changes in short: page 10 g1 one merchant (negama) with the king's leave sets up Sālavatī, khaṇitti “digging
tool”; g2 Jīvaka tells his thought before she answers; g4 Jīvaka resolves to take leave beforehand; g5 “alaṃ
yūsapiṇḍapātena” left open; g6–g7, g13 kammavācā “announcement”; g6 the Blessed One allows the appointments; g7 the dye
pot (no stove); g9 disāsu “in various regions”; g11 paccattharaṇa “covering”, §360 “not to be worn all uncut”; g12
“cirassāpi therā āgatā”; g14 one bhikkhu (aññataro), the other garments in short, phaṇadasa “snake-hood fringes”; g15
§376 the second “ekasmiṃ pakkhe” as the other faction (set against “tasmiṃyeva pakkhe”), §379 “by bhikkhāpaññatti”, the
inShort's cases as listed. Page 11 g1 the ruling before the confession (§381); g2–g4 samaggā “by a complete group”,
“in accordance with the Dhamma”, dhammapatirūpakena “with a semblance of the Dhamma”; g3 paṭikuṭṭhakata “rejected” (apart
from paṭikkosati “protest”), §387's table cell as printed; g4 “bad view”; g6 paṭinissajjetar glossed as DPD with the
reading; g7 §400's direction (to one deserving a procedure, the next one), §406's first case as printed (the act of
censure); closing lines “The talk on …”; g9 six more acts (not five), anapadāna; g10 “revoke” throughout; g11–g15 “the
other six acts”, no count of “eight ways” (five ways and “an act not done, badly done, to be done again”), no verdict
“invalid” where the text gives none.
Read by the lead in the Pāli and settled: §345–348 (the part split), §366 (five factors each: the reviewer's “six items”
is the nurse's second factor in two clauses), §376, §406, §418, §432, §443.
Left doubtful, not logged: §418, CST's second residence “paṭippassaddhaṃ adhammena samaggehi” and third “… adhammena
vaggehi”, the reverse of the liftings before them (Buddha Jayanthi's Pāli reads “වග්ගෙහි” at the second; but CST's wheel
in §419–422 starts each round elsewhere, so it is not certain; the guide stays neutral); §432 CST names those saying
“dhammapatirūpakena samaggakamma” as right where the act was “dhammapatirūpakena vaggā” (§443 has vaggakamma; Buddha
Jayanthi reads as CST, with a footnote; the guide gives it as printed); §444 the closing line repeats
“Tajjanīyakammapaṭippassaddhikathā”; §338 “upaḍḍhakāsinaṃ khamamānaṃ”; §343 vikalaka, uttaritukāmo; §350 ussūre “late in
the day”; §356 ālapito; §363 “nākāmā”; §394 ruhati “counts”; §400 avinayakamma “against the discipline”.

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check mv` 0 problems. `check_site` BAD 0 (94 pages).
`plant_test --pages=mv:10,mv:11`: **22 of 22** caught. Playwright, pages 10 and 11 with every panel opened, at 1280 and
390 px: no horizontal overflow.

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `mv`, guides, part 6: page 12 (10 guides), then the maps.

## 2026-12-14 — Mahāvagga (`mv`): guides, part 6 (page 12); the book's guides done

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** 10 guides: page 12 g1–g10 (the Kosambakakkhandhaka, §451–477); **144 guides in the book**,
`BOOKS['mv']['guides_in_progress']` removed. Drafted by five agents (g1–g2, g3–g4, g5–g6, g7–g8, g9–g10; private
scratch directories; the first drafting prompt went out with its placeholders unfilled and that agent wrote nothing),
every file passing `bd_vin.py checkfile`; reviewed by four fresh agents (about 50 changes, all narrowings, corrections
or harmonisations). **Part names changed** (`data/divisions/mv.json`): g3 “The suspended bhikkhu's followers, and
quarrels in the eating hall and in the Saṅgha” (§457 was not named); g6 “Dīghāvu explains his father's words; the
Blessed One leaves Kosambī for Bālakaloṇaka” (the visit to Bālakaloṇaka, §465, stands in g6; “forgiveness” is not the
text's word); g7 “The eastern bamboo grove and Pālileyyaka”.
Reviewers' changes in short: g1 sāmaggiṃ labhitvā “having reached concord” (sāmaggī, not samaggā), adhammika “not in
accordance with the Dhamma” (not “invalid”); g2 §453 “yasmiṃ vā tasmiṃ vā” with bhikkhuṃ (“this or that bhikkhu”),
“nālaṃ … agatiṃ gantuṃ” “not ones to take a wrong course (agati)”, the list of what is kept apart as printed, “saying the
Saṅgha was split”; g3 §455 the Blessed One's ruling conditional (“if … right there within the boundary”), adhammavādī in
the site's wording, §457 “āgametu … appossukko viharatu” “wait and live at ease”, the four quarrel words in the Pāli's
order; g4 Brahmadatta takes the kingdom (not Dīghīti), the barber not called “former”, vera “enmity” throughout; g5
Dīghāvu joins the elephant trainer as a pupil, the order of events of §461, maṃ upaṭṭhahā an imperative; g6 ajini
“defeated”, yamāmase left in Pāli with a standard reading of its two senses, pādakathalikā DPD's “foot-washing block”;
g7 the lay followers not placed at Sāvatthī, mettaṃ kāyakammaṃ “of loving-kindness”, the nāga verse singular,
pasādessanti “win … over”; g8 only Anāthapiṇḍika and Visākhā told to give on both sides, “rocehi” “approve the views
of”, dīpeti “makes out” in the table; g9 §474 “suspended by an act in accordance with the Dhamma”, §475 “the uposatha is
to be held”; g10 the drafter's own “lit.” gloss of paggahāraha removed, §477's verses closer to their lines
(“viyākaraṃ pañhaṃ”, vattanā), “a messenger who does not think ‘I am doing it’”.
Read by the lead in the Pāli and settled: §455 (conditional), §463 (no word for forgiving), §465 (Bālakaloṇaka in g6),
§474.
Left doubtful, not logged: §457 paññāyissāma (“we will be known by …”, DPD's paññāyati); §456 ettāvatā “at this
(distance)”; §462 veraṃ appeyya “settle the enmity”; §464 “nāññaṃ bhiyyo amaññaruṃ”; §466 hatthavilaṅghaka; §470–472
ādāya; §477 visayha bhāsati, “ācerakamhi ca sake visārado”, alaṃ samuggaho, “yāni cācaraṃ”, “taṃvusitassa jantuno”,
lines of the verses left out rather than guessed.

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check mv` 0 problems. `check_site` BAD 0 (94 pages).
`plant_test --pages=mv:12`: **10 of 10** caught. Playwright, page 12 with all ten guides open, at 1280 and 390 px: no
horizontal overflow.

**New source errors.** CST-238 (vin02m2 §451 “anā pattidiṭṭhi” for anāpattidiṭṭhi, counted once in the XML).

**For the owner.** Nothing to decide.

**Next.** `mv`, the maps (master map `tools/maps_mv.py` on `maps_cv.py`'s pattern, the mind map, the map of the notes).

## 2026-12-14 — Mahāvagga (`mv`): maps; the book is finished

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**Built.** `tools/maps_mv.py` (new, on `maps_cv.py`'s pattern): the master map's tables are the 12 pages (khandhaka, §,
section headings, guides, words); the edition's numbered headings, 1–280 once each through the book (267 before a
paragraph, four among a paragraph's lines at 3 §108 ×2, 4 §144, 7 §257, nine over the summary verses in the closing
blocks; two unnumbered, 1 §63, 7 §243), asserted; how each khandhaka closes (ordinal lines first to tenth, the Kathina's
“Kathinakkhandhako niṭṭhito sattamo.”; the Mahākhandhaka's “Mahākhandhako paṭhamo.” closing §130 and its summary verse
the unit §131, whose first 14 lines precede “Bodhi rājāyatanañca”; “N. Tassuddānaṃ” 67, 106, 119, 146, 159, 186, 201,
233, 270, 280 and the verse lines; the topics lines `VATTHU`, exact lines read by hand: 172, 86, 52, 46, 63, 106, 118
(“doḷasakapeyyālamukhāni” left in Pāli), 96, 36, none on page 12; “Mahāvaggapāḷi niṭṭhitā.”); centred section-closing
lines per page and every centred line naming a bhāṇavāra, as printed (`EXPECT['bhana']`); the 35 setting sentences
(the regex now also takes “Tatra sudaṃ bhagavā ajapālanigrodhamūle viharati.” and “… koṭigāme viharati.”, where the
place stands only before viharati), places counted; “anujānāmi, bhikkhave” (331), “na, bhikkhave,” (236), dukkaṭa
(245) and thullaccaya (44); 33 names, every form asserted (`FORMS`; Upaka not upakaṭṭha-/upakaṇṇa-, Soṇa not soṇḍā,
Belaṭṭha not Belaṭṭhasīsa, the Jetavana place words taken out for Anāthapiṇḍika); the 144 guides one by one. Mind map:
12 branches, 144 leaves; four headings (Anāpatti-, Vaggāvaggasaññī-, Bhedapurekkhārapannarasakaṃ,
Āpattipaṭikammavidhi) name leaves on pages 4 and 6, each over its own khandhaka's text, no lines (`check_shared`).
`books.py` mv `maps`; pages, contents and home page rebuilt.

**A correction to the earlier maps.** The offence patterns (`āpatti dukkaṭassa\b` …) missed the words where they run
into a closing “ti” (“āpatti dukkaṭassā’’ti”, “dukkaṭassāti”). All five maps now take `ss(?:a|ā|āti)\b`. Effect,
counted again independently by substring: **the Cūḷavagga's table of offences was too low** (dukkaṭa 75 → 180 words in
all: page 7 25 → 85, page 8 10 → 26, page 10 3 → 4, page 12 28 → 56; thullaccaya 12 → 15: page 7 0 → 1, page 8 12 →
14; the cv pattern now also requires a word start, so “anāpatti …” is not counted); **the Pārājikapāḷi** counts one
more row holding “āpatti dukkaṭassa” (43 → 44: page 6 §234, “āpatti dukkaṭassā’’ti”); a short clause in both maps'
notes says the forms before “ti” are counted. The Bhikkhunīvibhaṅga's and Pācittiyapāḷi's maps are unchanged
(rebuilt, identical).

**Review.** A fresh agent read every statement of the three maps against the data and `cstall/vin02m2.txt` and
recounted the rulings, offences, settings and several names: one count wrong and wordings narrowed, each read by the
lead in the text: Moggallāna's name inside “sāriputtamoggallānā” (1 §60, 62, 63) now counted (4 → 6 paragraphs), as
Sāriputta's is; the Upāli example names the boy (3 §99) and the venerable Upāli (3 §110–113, pages 11–12); the
setting note says “often” and lists the six arrivals “… tadavasari” with no “Tatra sudaṃ” (1 §37, 4 §155, 8 §282, 285,
300, 301; checked by script); the mind map says “four of the headings the leaves give”; “Niṭṭhitā ca pabbajjākathā.”
(1 §31) counted among the section-closing lines; the recitation note names lines with only a name (“Ādāyabhāṇavāro.”)
and the fifth and eighth named twice (2 §73, 3 §104); the words note says bracketed notes are not counted; the place
column is “The place, and what follows to the full stop”. Kept: “Upananda the Sakyan” (as on the Cūḷavagga's map).

**Checks.** `gen_maps.py` for all five books with every assertion; `check_site` BAD 0 (97 pages).
`plant_test --pages=mv:4,mv:12`: **22 of 22** caught. Playwright: the three maps and page 1 at 1280 and 390 px, no
horizontal overflow; the mind map's full-screen view.

**New source errors.** None.

**For the owner.** The Mahāvagga is finished (12 pages, 144 guides, three maps): `autopilot` can be merged into `main`.
The Cūḷavagga's master map had too low offence counts (above); corrected here.

**Next.** The Parivāra (`pv`), text setup.

## 2026-12-14 — Parivāra (`pv`): text setup, part 1

**Sources.** tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the last run); the data of bhi
1–15, pct 1–12, prj 1–22, cv 1–14 and mv 1–12 regenerated at the start: **no change**.

**The file.** `vin02m4` confirmed: book heading "Parivārapāḷi" (§1–501), eighteen chapter headings: Soḷasamahāvāro,
Samuṭṭhānasīsasaṅkhepo, Antarapeyyālaṃ, Khandhakapucchāvāro, Ekuttarikanayo, Uposathādipucchāvissajjanā,
Gāthāsaṅgaṇikaṃ, Adhikaraṇabhedo, Aparagāthāsaṅgaṇikaṃ, Codanākaṇḍaṃ, Cūḷasaṅgāmo, Mahāsaṅgāmo, Kathinabhedo,
Upālipañcakaṃ, Atthāpattisamuṭṭhānaṃ, Dutiyagāthāsaṅgaṇikaṃ, Sedamocanagāthā, Pañcavaggo. The markup: a title
"1. Bhikkhuvibhaṅgo" (`<head rend="title">`) stands **before** the first chapter heading; inside the Soḷasamahāvāra
twenty titles in all ("1. Bhikkhuvibhaṅgo", the bhikkhus' eight vāras 1–8, their eight paccayavāras again numbered
1–8, "Bhikkhunīvibhaṅgo", its "1. Katthapaññattivāro" and "2. Katāpattivāro", under which its vāras 3–8 and its
paccayavāras are subheads); "Samathabhedo" a title inside the Antarapeyyāla; elsewhere subheads straight before
numbered paragraphs, a few over unnumbered verses ("3. Codakassaattajhāpanaṃ"); 34 `hangnum` paragraphs (a number
alone, verse lines after it); bold only on pages 14, 15 and 20; each chapter but the Antarapeyyāla ends with a
`<trailer>`, and the Uposathādipucchāvissajjanā's trailer stands before its §334 (the Atthavasapakaraṇa).

**20 pages** (`books.py` `plan`, `bjt_plan`; AUTOPILOT.md: a chapter a page, the Soḷasamahāvāra divided at its own
titles into pages of about 5,000–13,000 words). The Soḷasamahāvāra's words under its titles: the bhikkhus' Katthapaññattivāra
9,252, their other seven vāras 3,345 + 653, their eight paccayavāras 2,085, the Bhikkhunīvibhaṅga's two titles 5,370 +
4,433. **The cut** (`('titles', 1, a, b)`, titles counted from "1. Bhikkhuvibhaṅgo"): page 1 titles 1–2 (§1–156, the
bhikkhus' Katthapaññattivāra), page 2 titles 3–17 (§157–200, the bhikkhus' Katāpatti- to Samuccayavāra and the eight
paccayavāras), page 3 titles 18–20 (§201–256, the Bhikkhunīvibhaṅga's sixteen vāras). Every other cut leaves a page
below 5,000 words (the paccayavāras alone 2,085; the bhikkhunīs' Katāpattivāra 4,433) or above 13,000 (titles 2–9,
13,150). The Antarapeyyāla keeps its Samathabheda (a title inside the chapter, 3,531 words). Words of Pāli per page
(numbered paragraphs, closing lines left out): 1 Soḷasamahāvāra (1) 9,128; 2 (2) 5,947; 3 (3) 9,750;
4 Samuṭṭhānasīsasaṅkhepa 685; 5 Antarapeyyāla 6,638; 6 Khandhakapucchāvāra 311; 7 Ekuttarikanaya 6,923;
8 Uposathādipucchāvissajjanā 591; 9 Gāthāsaṅgaṇika 1,022; 10 Adhikaraṇabheda 2,240; 11 Aparagāthāsaṅgaṇika 256;
12 Codanākaṇḍa 794; 13 Cūḷasaṅgāma 434; 14 Mahāsaṅgāma 2,134; 15 Kathinabheda 1,753; 16 Upālipañcaka 8,392;
17 Atthāpattisamuṭṭhāna 883; 18 Dutiyagāthāsaṅgaṇika 1,061; 19 Sedamocanagāthā 719; 20 Pañcavagga 1,632 (62,158 in
the file's paragraphs). **Pages 1, 3 and 16 count as two in the text runs.**

**Readers** (`BOOKS['pv']['parivara']`; every change checked against the built books' data: regenerated, unchanged).
- `cst_vin.chapters`: the Parivāra's title before the first chapter heading opens the first chapter's lines.
- `cst_vin.page`: a Parivāra page is read as a khandhaka page (`_kh_units`; data `khandhaka`), ('titles', k, a, b) a
  part of the Soḷasamahāvāra (data `part`, `titles`, named "Soḷasamahāvāro (1)" …). In `_kh_units` for the Parivāra:
  titles are headings as subheads are, up to three in a row (page 1's §1: "1. Bhikkhuvibhaṅgo", "1.
  Katthapaññattivāro" its `over`, "1. Pārājikakaṇḍaṃ" its title); a trailer inside the page is a centred line
  (page 8, before §334); **the closing lines** (`pv_close`): after the page's last numbered paragraph, from its first
  trailer, or from the line after its first centred line, whichever comes first — that centred line is the last
  section's own closing line ("Pādukavaggo sattamo.", "Samuccayavāro niṭṭhito aṭṭhamo.", "Bhajativāro niṭṭhito
  ekavīsatimo.", "Kathinatthāravaggo niṭṭhito cuddasamo.") and stays in its unit, as a rule's does on the Vibhaṅgas'
  pages. Read page by page: 1 from "Pañcasattati sekhiyā niṭṭhitā." (the Sekhiya's summary verses and "Mahāvibhaṅge
  katthapaññattivāro niṭṭhito."); 2 "Aṭṭhapaccayavārā niṭṭhitā." …; 3 "Aṭṭha paccayavārā niṭṭhitā." and the trailer;
  4 the concluding verse "Samuṭṭhānañhi saṅkhepaṃ …" and the trailer; 5 "Samathabhedo niṭṭhito." and the summary
  verse (the Antarapeyyāla has no trailer); 7 the Ekādasaka's summary verse, "Ekuttarikanayo.", its verse, the
  trailer; 8 "Mahāvaggo niṭṭhito." …; 9 the summary verse after "Gāthāsaṅgaṇikaṃ." and the trailer; 16 the
  fourteenth vagga's summary verse, the trailer, "Tesaṃ vaggānaṃ uddānaṃ" and its verse; 20 from the trailer
  "Navasaṅgahavaggo niṭṭhito pañcamo." to "Parivārapāḷi niṭṭhitā."; the others from the chapter's trailer.
- `bjt_vin.pv_page` (new): Buddha Jayanthi's book heading "පරිවාරපාළි" is of level 5; the two vibhaṅgas'
  sixteen vāras ("මහාවිභඞ්ගො", "භික්ඛුනීවිභඞ්ගො"), the Samuṭṭhānasīsasaṅkhepa and the Antarapeyyāla stand under
  headings of level 4, the vāras (numbered 1–16 in each vibhaṅga) and the other chapters of level 3 (the
  Atthavasappakaraṇa one of its own, inside page 8), kaṇḍas and sections of level 2 and 1. A page runs from the
  heading `bjt_plan` names ('from', 'level'; "2. කතාපත්තිවාරො" of level 3 stands twice, the first taken) to the next
  page's; on pages 4–20 that heading is the page's own ('title'), on pages 1–3 it heads the first unit, as CST's
  titles do. **In the Soḷasamahāvāra Buddha Jayanthi gives each vagga's closing line as a heading of level 1**
  ("කඨිනවග්ගො පඨමො.", after the vagga's text): read as a centred line of the text (`pv_closer`), as CST's
  "Kathinavaggo paṭhamo." is. The second volume's title page (after the Antarapeyyāla: "විනයපිටකෙ", "පරිවාරපාළි",
  "දුතියො භාගො", the Namo line) is not shown. The closing entries begin where CST's do (`end_from` / `end_after`,
  read page by page against `pv_close`). The headings of the two editions are not one to one (BJT has none for most
  of the Soḷasamahāvāra's vaggas, CST none for BJT's "සමුට්ඨානස්සුද්දානං:"): `align_vin.match_heads` anchors where
  they meet, as on the khandhaka pages. **The Parivāra's Sinhala has no footnote.**
- `check_site`: `cst_chapter` for ('titles', …) pages (each title found in order in cstall from the chapter heading,
  the first before it); `bjt_expected_pv` (a fresh reading of the page's entries from tipitaka.lk's files, the same
  cuts and the closer rule written again).
- `build_site.names`, `computed_lede` ("part one of three, cut at CST’s own titles"), `gen_text` (`titles` in the data).

**Trial build of all 20 pages** (not committed: generated with every flagged row taken as read, then deleted). Every
CST paragraph and every Buddha Jayanthi unit used once, in order, no row joined. `check_site` BAD 0 (118 pages);
Playwright, pages 1, 2, 5, 8, 20 and the contents page at 1280 and 390 px: no horizontal overflow.
`plant_test --pages=pv:1,pv:3,pv:5,pv:8,pv:20`: **50 of 50** planted errors caught (the bold plant exercised on page
20; the footnote plant skipped on every page, the Parivāra's Sinhala having none; "two rows in the other order"
skipped on page 8, which has three rows). After the trial files were removed: `check_site` BAD 0 (97 pages; the home
page lists the Parivāra's 20 planned pages, unlinked), `plant_test` on bhi 1 (the default page): **11 of 11**.

**The aligner's flags, to be read in the text runs** (* likeness below 0.8; the others an edge below 0.6): 1 §8*,
21*, 22*, 53, 151*–156* (the Sekhiya's seven vaggas, where Buddha Jayanthi's vagga closing lines and numbering differ);
2 §170, 176, 178, 189, 190; 3 §206, 207, 219, 222, 225, 227*, 232, 235, 238, 248; 8 §332*; 10 §349*, 350*; 17 §473*.
Pages 4–7, 9, 11–16, 18–20 flag nothing (lowest likeness 0.81, lowest edge 0.65).

**New source errors.** None.

**For the owner.** The Parivāra has **20 pages**, not about 21: the Soḷasamahāvāra in three (above), the other
seventeen chapters one each. Nothing to decide.

**Next.** `pv`, text setup part 2: the commentary (`vin02a4`, `vin_text` for the Parivāra's pages).

## 2026-12-14 — Parivāra (`pv`): text setup, part 2 (the commentary)

**Sources.** `bash tools/setup.sh --dpd` (tipitaka-xml, tipitaka.lk and pitaka.lk-archive as before); the text data of
every built book (bhi, pct, prj, cv, mv) regenerated: `git diff data/` empty, so nothing changed upstream.

**The commentary read.** The Parivāra-aṭṭhakathā (`vin02a4`, its own heading "Parivāra-aṭṭhakathā", 661 lines,
21,705 words), read from its XML and from cstall/ (the two checked line for line to be the same text):
- front matter: the Namo line, "Vinayapiṭake", "Parivāra-aṭṭhakathā"; then **eighteen chapter headings** (rend
  "chapter"), one to one with the mūla's in order. Seven are named otherwise (`vin_text.PV_CH`, read by hand):
  Samuṭṭhānasīsasaṅkhepo → "Samuṭṭhānasīsavaṇṇanā", Gāthāsaṅgaṇikaṃ → "Paṭhamagāthāsaṅgaṇikaṃ", Adhikaraṇabhedo →
  "Adhikaraṇabhedaṃ", **Aparagāthāsaṅgaṇikaṃ → "Dutiyagāthāsaṅgaṇikaṃ"**, Kathinabhedo → "Kathinabhedaṃ",
  Atthāpattisamuṭṭhānaṃ → "Āpattisamuṭṭhānavaṇṇanā", **Dutiyagāthāsaṅgaṇikaṃ → "Aparadutiyagāthāsaṅgaṇikaṃ"** (the
  commentary's "second" gāthāsaṅgaṇika is the mūla's chapter 9, its "other second" the mūla's chapter 16).
- inside the chapters 66 section headings (rend "subhead": "Paññattivāravaṇṇanā", "Katāpattivārādivaṇṇanā", "(1)
  Kāyikādiāpattivaṇṇanā" …) and 51 centred lines (their closing lines, "Ekādasakavāravaṇṇanā pariyosānā", the
  trailers "Samantapāsādikāya vinayasaṃvaṇṇanāya / Kathinabhedavaṇṇanā niṭṭhitā." …); after the last chapter the
  book's closing line "Niṭṭhitā ca parivārassa anuttānatthapadavaṇṇanāti.", then the title "Nigamanakathā" and the
  Samantapāsādikā's closing verses to "Vinaya-aṭṭhakathā niṭṭhitā.".
- **its numbers are the mūla's** (95 numbered paragraphs, 1 … 501, in order, each once; ranges '360-361', '362-363',
  '368-374', '406-7', '487-488', '495-496'); every one falls on exactly one page of its chapter (checked by script against
  each page's CST units).

**`vin_text.pv_part`** (new; `comm_part` and `comm_head` dispatch to it): a page's part from its chapter heading to the
next (pages 4–20), the Soḷasamahāvāra's three pages cut at the first number of each (a section heading standing straight
before a number goes with that number). Labels: 'intro' (before the page's first number: page 1's subhead and four
opening verses), the numbers, 'end' (the centred lines after the last number's text), and on page 20 'nigamana' (the
Nigamanakathā). A label's `rule` is the section heading open at its number; every label carries its citation
(“Samantapāsādikā, Parivāra-aṭṭhakathā, Soḷasamahāvāro, Paññattivāravaṇṇanā §1”; “…, Uposathādipucchāvissajjanā,
§332” where no section heading stands; “Samantapāsādikā, Nigamanakathā”). `vin_text.pv_cover()`: every line of the
file but its front matter and chapter headings in exactly one page's part (checked: none missing, none twice).
`add_sources_vin.COMM_BOOK['pv']` = "Parivāra-aṭṭhakathā". A trial `--dry` of three commentary quotes (pages 2, 15,
20) copied them with those citations.

**Page 3 has no commentary part.** The commentary on the Soḷasamahāvāra comments only on §1–3 (page 1) and §157 and
§188 (page 2); its §188 says that "teneva nayena bhikkhunivibhaṅgepi soḷasa vārā āgatā" and are to be understood by the
pāḷi's own method, and the chapter's closing lines ("Mahāvibhaṅge ca bhikkhunivibhaṅge ca / Soḷasamahāvāravaṇṇanā
niṭṭhitā.") stand after it, in page 2's 'end'. So `pv_part(3)` gives no labels and a `none` note; page 3's band will
quote page 2's §188 (as the Bhikkhunīvibhaṅga's pages 14–15 quote another book's comment). Words per page's part:
1: 531; 2: 137; 3: 0; 4: 1,503; 5: 706; 6: 211; 7: 5,183; 8: 255; 9: 1,220; 10: 1,075; 11: 354; 12: 360; 13: 861;
14: 187; 15: 414; 16: 1,686; 17: 110; 18: 1,947; 19: 888; 20: 3,690 (with the Nigamanakathā's 227). Many of the
Parivāra's numbers have no comment (the commentary says "uttānatthā eva" of whole runs).

**Checked.** The other books' commentary parts unchanged (the code paths for bhi, pct, prj, cv and mv untouched but
`comm_head`'s new branch; spot-read: bhi 1, 14, 15; pct 1, 11, 12; prj 1, 3; cv 3, 4; mv 1, 2 give the same labels).
`check_site` BAD 0 (97 pages; it re-copies every quote), `plant_test` (default page) 11 of 11 planted errors caught. No page built or changed.

**New source errors.** None.

**Next.** `pv`, text part 1: pages 1–4 (pages 1 and 3 count as two).

## 2026-12-14 — Parivāra (`pv`): text, part 1 (pages 1–4)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv and mv regenerated: `git diff data/` empty, nothing changed upstream.

**Built.** Pages 1–4: the Soḷasamahāvāra's three parts (§1–156, §157–200, §201–256) and the Samuṭṭhānasīsasaṅkhepa
(§257–270); pages 1 and 3 count as two (9,128 and 9,750 words). Every CST paragraph a row of its own (no `bjt_join`);
every flagged row read in both Pāli texts with `tools/align_view.py` and written in `tools/tr_spec.py`.

**Line-up read by hand** (`tools/tr_spec.py` ('pv', 1–4)):
- **Vagga closing lines.** In the Soḷasamahāvāra Buddha Jayanthi gives each vagga's closing line ("කඨිනවග්ගො පඨමො.", …)
  as a unit of its own after the vagga's last rule, as CST gives its centred line at the end of that row; the aligner
  had put many of them at the head of the next row. Found by a script listing every row that opens with such a unit
  (also on rows the aligner did not flag), each read: `bjt_shift` +1 on page 1 §34, 44, 84, 94, 104, 114, 124, 136;
  page 2 §163, 164, 166–173, 176–181; page 3 §219–226, 232–239. After the shifts no row on pages 1–4 opens with a
  closing line.
- **Page 1 §21–22**: Buddha Jayanthi gives the first aniyata's questions in short as one entry (CST's §21) and its
  answers in the next eleven units (CST's §22), which the aligner had left in §21's row: `bjt_shift` §22 −11.
- **Page 1 §150–156, the Sekhiya's seven vaggas**: Buddha Jayanthi has the same 75 rules in the same order, each vagga
  closed by its line; the aligner had put each edge some rules early. Read rule by rule against CST's: `bjt_shift`
  §151 +11, §152 +10, §153 +14, §154 +7, §155 +7, §156 +4 (each row now from the vagga's first rule to its closing
  line). Their likeness stays 0.42–0.75: each edition writes out some rules' questions and answers and gives others in
  short, not the same ones.
- Read and right as lined up: page 1 §8, §22 (CST writes out the lineage verses, Buddha Jayanthi "-පෙ-"), §21 (both
  give the questions in short), §53 (Buddha Jayanthi adds "තිංසනිස්සග්ගියා පාචිත්තියා නිට්ඨිතා."); page 2 §189
  (Buddha Jayanthi opens in short), §190 (it gives the three origins in short); page 3 §206, §207 (as §21–22), §227
  (CST writes out all eight pāṭidesanīyas, Buddha Jayanthi the first), §248 (opening in short). Page 4: nothing
  flagged; every row's first and last unit read all the same, one to one.

**Checked.** `gen_text` pv 1–4: every CST paragraph and every Buddha Jayanthi unit used once, in order. `check_site`
BAD 0 (102 pages). `plant_test --pages=pv:1,pv:3,pv:4`: 30 of 30. Playwright, pages 1 and 3 at 1280 and 390 px:
no horizontal overflow.

**New source errors.** CST-239 (page 1 §21 "aniṃyato" for "aniyato").

**For the owner.** Nothing to decide.

**Next.** `pv`, text part 2: pages 5–10.

## 2026-12-14 — Parivāra (`pv`): text, part 2 (pages 5–10)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv 1–4 regenerated: `git diff data/` empty, nothing changed
upstream.

**Built.** Pages 5–10: the Antarapeyyāla with its Samathabheda (§271–319), the Khandhakapucchāvāra (§320), the
Ekuttarikanaya (§321–331), the Uposathādipucchāvissajjanā (§332–334), the Gāthāsaṅgaṇika (§335–339) and the
Adhikaraṇabheda (§340–358); none above 8,000 words. Every CST paragraph a row of its own (no `bjt_join`).

**Line-up read by hand** (`tools/tr_spec.py` ('pv', 5, 8, 9, 10)):
- **Page 10 §348–350**: Buddha Jayanthi has no heading for the Pucchā- and Vissajjanāvāra; the aligner had put the
  Adhikaraṇādhippāya's last case (“කිච්චාධිකරණං න හොති විවාදාධිකරණං … එවං කිච්චාධිකරණපච්චයා …”, unit 54) in the
  Pucchāvāra's row and the Pucchāvāra's questions (“1. යත්ථ සතිවිනයො තත්ථ සම්මුඛාවිනයො …”, unit 55) in the
  Vissajjanāvāra's: `bjt_shift` '350' +1, then '349' +1; both rows now 1.0.
- **Page 8 §332** (0.79): the same questions in the same order; CST writes out the frame of many, Buddha Jayanthi gives
  most in short and adds “පුච්ඡා නිට්ඨිතා”. §333's ending (0.78): Buddha Jayanthi adds “විස්සජ්ජනා නිට්ඨිතා.”. Right
  as lined up (`read`).
- Read and right as lined up, not flagged: page 9 §339's ending (CST's “Gāthāsaṅgaṇikaṃ.” in the row, Buddha
  Jayanthi's among the closing entries); page 5 §319 (0.87, both edges 1.0). Every row of pages 5–10 listed by script
  where the likeness is below 0.9 or an edge below 0.8, or where the first unit is a closing line of the section
  before: only these.

**Checked.** `gen_text` pv 5–10: every CST paragraph and every Buddha Jayanthi unit used once, in order. `check_site`
BAD 0 (108 pages). `plant_test --pages=pv:5,pv:7,pv:8,pv:10`: **39 of 39** planted errors caught (the footnote and bold plants skipped on every page: the Parivāra’s Sinhala has no footnote and these pages no bold; “two rows in the other order” skipped on page 8, whose rows are too few for it). Playwright, pages 5, 7, 10 and the contents
page at 1280 and 390 px: no horizontal overflow. (The commit of the pages says “§271–369”: the range is §271–358.)

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `pv`, text part 3: pages 11–15 (page 16, the Upālipañcaka, 8,392 words, counts as two, so it goes with the next part).

## 2026-12-14 — Parivāra (`pv`): text, part 3 (pages 11–15)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv 1–10 regenerated: `git status` clean, nothing changed upstream.

**Built.** Pages 11–15: the Aparagāthāsaṅgaṇika (§359), the Codanākaṇḍa (§360–364), the Cūḷasaṅgāma (§365–367), the
Mahāsaṅgāma (§368–402) and the Kathinabheda (§403–416); none above 8,000 words. Every CST paragraph a row of its own
(no `bjt_join`, no `bjt_shift`).

**Line-up read by hand** (`tools/tr_spec.py` ('pv', 11)–('pv', 15), comments only: nothing was flagged). Every row
listed by script where the likeness is below 0.9, an edge below 0.8, or the first unit a closing line of the section
before; only three, each read in both Pāli texts with `align_view.py` and right as lined up: page 12 §360's ending
(0.78: Buddha Jayanthi gives the list of offences and persons in short, CST writes it out); page 14 §389 (0.88, ending
0.65) and §390 (0.81, ending 0.70): CST writes out the last two cases, Buddha Jayanthi gives them in short. The first and
last units of every row of pages 11, 13 and 15, and the closing blocks, read against CST's: one to one.

**Checked.** `gen_text` pv 11–15: every CST paragraph and every Buddha Jayanthi unit used once, in order. `check_site`
BAD 0 (113 pages). `plant_test --pages=pv:11,pv:12,pv:14,pv:15`: **39 of 39** planted errors caught (skipped: the footnote plant on every page, the Parivāra’s Sinhala having no footnote; the bold plant where a page has no bold; page 11’s one row leaves no place for the dropped-paragraph, renamed-anchor and row-order plants). Playwright, pages 12 and 14 at 1280 and
390 px: no horizontal overflow.

**New source errors.** None.

**For the owner.** Nothing to decide.

**Next.** `pv`, text part 4: pages 16–20 (page 16, the Upālipañcaka, 8,392 words, counts as two).

## 2026-12-14 — Parivāra (`pv`): text, part 4 (pages 16–20): the text of the book done

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv 1–15 regenerated: `git status` clean, nothing changed upstream.

**Built.** Pages 16–20: the Upālipañcaka (§417–469, 8,392 words, counted as two pages), the Atthāpattisamuṭṭhāna
(§470–473), the Dutiyagāthāsaṅgaṇika (§474–478), the Sedamocanagāthā (§479–481) and the Pañcavagga (§482–501, with the
book's closing lines), so **all 20 pages of the Parivāra are built**. Every CST paragraph a row of its own (no
`bjt_join`, no `bjt_shift`).

**Line-up read by hand** (`tools/tr_spec.py` ('pv', 16)–('pv', 20)):
- **Page 17 §473** (likeness 0.70, flagged; edges 0.95, 0.93): the seven classes of rules and how each originates, the
  same text in the same order in both; Buddha Jayanthi numbers the classes, spells “samuṭṭhahanti” in places and divides
  the saṅghādisesas' six ways into two entries; the text repeats itself, hence the score. Right as lined up (`read`).
  CST's “siyā kāyato ca vācato **na** samuṭṭhanti, na cittato” there: CST-240.
- Every row of pages 16–20 printed by script with CST's opening and ending beside its first and last Buddha Jayanthi
  unit, and read: one to one. Every row opens with a numbered Buddha Jayanthi entry, so no vagga closing line or
  summary verse stands out of place (the trouble of pages 1–3). Rows below 0.9 or with an edge below 0.85, read and
  right: page 16 §469's ending (0.80: CST “Kathinatthāravaggo niṭṭhito cuddasamo.”, Buddha Jayanthi without
  “niṭṭhito”); page 20 §497–500's endings (0.82, the same: the vaggas' closing lines; at §497 CST also writes out the
  five-member act that Buddha Jayanthi gives in short).

**Checked.** `gen_text` pv 16–20: every CST paragraph and every Buddha Jayanthi unit used once, in order. `check_site`
BAD 0 (118 pages). `plant_test --pages=pv:16,pv:17,pv:18,pv:20`: **40 of 40** planted errors caught (skipped: the footnote plant on every page, the Parivāra’s Sinhala having no footnote; the bold plant on pages 16–18, which have no bold; the dropped-Pāli-paragraph plant on one page with no place for it). Playwright, pages 16, 17 and 20 at 1280 and 390 px: no horizontal overflow.

**New source errors.** CST-240 (`vin02m4` §473, “kāyato ca vācato na samuṭṭhanti, na cittato” for “… ca samuṭṭhanti
…”, a reading against the same paragraph's other classes and Buddha Jayanthi).

**For the owner.** Nothing to decide.

**Next.** `pv`, hand-written parts, part 1: pages 1–6 (page 3 has no commentary part: its band quotes the commentary's
§188, which says the bhikkhunīs' vāras follow the same method).

## 2026-12-14 — Parivāra (`pv`): hand-written parts, part 1 (pages 1–6)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated at the start: `git status` clean, no change.

**Built.** Titles, ledes, summaries and notes bands of pages 1–6 (`src/pv/vagga-1…6.json`, `band-1…6.html`; quotes
`tools/q/pv1.py` … `pv6.py`, 64 quotes, copied by `add_sources_vin.py --only`): “The Sixteen Great Sections
(Soḷasamahāvāra) (1): Where Each Rule Was Laid Down (Bhikkhuvibhaṅga, Katthapaññattivāra)”, “… (2): The Bhikkhus’
Rules, from Offences Incurred to the Sections on Grounds (Katāpattivāra … Aṭṭhapaccayavārā)”, “… (3): The Bhikkhunīs’
Own Rules (Katthapaññattivāra … Aṭṭha paccayavārā)”, “The Summary of the Heads of Origination
(Samuṭṭhānasīsasaṅkhepa)”, “The Intermediate Repetition (Antarapeyyāla)”, “The Questions on the Khandhakas
(Khandhakapucchāvāra)”. Ledes 110–149 words, summaries 19–30. Three or four blocks a page, all **close** but page 4's
third (23 + 53 = 76, our count) and page 6's third (which offence the commentary's pācittiya for chewing the cud is),
both **reading**. **This book's keys:** the commentary `SPV<page>_<k>`, the text `PV<page>_<§>_PV<page>`, other books
`PRJ_/PCT_/BHI_/MV_/CV_<§>_PV<page>` with their own citations. The commentary is thin here (page 1 §1–3, page 2 §157 and
§188, page 4 §257–267, page 5 §271–274, page 6 §320; **page 3 none**: its band quotes page 2's §188, `SPV2_188_PV3`), so
the bands also set the Parivāra's answers beside the Vibhaṅgas' and the khandhakas' own text.

**Tools.** `add_sources_vin.py`: a text quote of the Parivāra cites its chapter with “-a” for CST's nominative “-o”
(“Parivāra, Soḷasamahāvāra §2”); pv only, every earlier quote unchanged (`--check` exact, 770 quotes).

**Drafting and review.** Drafted by four agents (page 1; pages 2–3; page 4; pages 5–6); reviewed by three fresh agents
(`docs/REVIEW_BRIEF.md`, two pages each; 11 changes), every changed point read by the lead:
- page 1 band: the Sudinna block relabelled **close** (Parivāra §2 states the matter, Pārājikapāḷi §39 asks it).
- page 2: the jatumaṭṭhaka block relabelled **close** (§193 “jatumaṭṭhake pācittiyaṃ”, the rule §807 “… pācittiya”);
  read: §193 does stand in the bhikkhus' grounds section, as the fourth offence for sexual intercourse; the note says
  the text does not say why; lede follows §193's words; “one who” for §808 (no “bhikkhunī” in the quote).
- page 3 lede: answered in full for the fifth pārājika (§202), to the origins for the first saṅghādisesa (§207, then
  “…pe…”); shortened to 149 words.
- page 4 band: the last three heads' wording clarified (claim unchanged).
- page 5 lede: §271's three triads (offences, classes, things disciplined; five, seven, six) given in order; band:
  whose spelling paṭisanthāra is.
- page 6 band: the commentary's words have no “knowingly” (§403 beside it); the reading of block 3 said exactly.
Left doubtful, read and kept: page 1's “twenty-three further questions” (§1, counted by question sentences; two ask a
pair); page 4 §266's seven (the verse: “ete byūhena sattamā”); page 4 §259: the verse says 70, the commentary's list read
rule by rule may give 71 (only the verse's number is on the page); page 5's lede leaves out sections 11–12 and 14–15.

**Checks.** `add_sources_vin.py --check` exact (770 quotes). `check_site` BAD 0 (118 pages). `plant_test
--pages=pv:1,pv:4,pv:6`: **27 of 27** caught. Playwright, page 4 at 1280 and 390 px: no horizontal overflow; its band at 390 px looked
at.

**New source errors.** CST-241 (vin02a4 on §320, “Saṅghabhede</hi>bhedakānuvattakānaṃ”, a missing space), CST-242
(vin02m4 §248 “Mā tamhe nānā”, five times “tumhe nānā” in the file). Not logged (unsure or not found as reported):
§8 “maggakovido” (§3 “maggakovidā”); “Avassutā bhikkhuniyā” in the questions of §204, 241, 244, 251; vin02a4 on §259
“Gaṇaṃ vibhaṅga dubbalanti”.

**For the owner.** Nothing to decide.

**Next.** `pv`, hand-written parts, part 2: pages 7–12.

## 2026-12-14 — Parivāra (`pv`): hand-written parts, part 2 (pages 7–12)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated at the start: `git status` clean, no change.

**Built.** Titles, ledes, summaries and notes bands of pages 7–12 (`src/pv/vagga-7…12.json`, `band-7…12.html`; quotes
`tools/q/pv7.py` … `pv12.py`, 59 quotes, copied by `add_sources_vin.py --only`; 829 in `sources.json`): “The Numerical
Method (Ekuttarikanaya)”, “Beginning, Middle and End, and the Ten Reasons (Uposathādipucchāvissajjanā)”, “The
Collection of Verses (Gāthāsaṅgaṇika)”, “The Analysis of Legal Issues (Adhikaraṇabheda)”, “The Further Collection of
Verses (Aparagāthāsaṅgaṇika)”, “The Section on Accusation (Codanākaṇḍa)”. Ledes 145–150 words, summaries 27–30. Four
blocks a page, all **close** but page 8's third (the ten reasons of §334 beside Pārājikapāḷi §39: **same words** for the
list, the reviewer read item by item: same items, order and dative forms; the note says the words around it differ),
page 7's fourth (the commentary's eleven yāvatatiyakas **close**, the sum one + eight + one + one **reading**, two labels
in one note) and page 11's fourth (the commentary's two and five classes of offence set beside page 12 §360,
**reading**). Other books quoted with their own citations: Pārājikapāḷi §39 (page 8), Cūḷavagga §3 (page 8),
Pācittiyapāḷi §517, §527 (page 9; the lead added the rule names to the citations, Sūcighara-, Tūlonaddhasikkhāpada),
§393–394 (page 10); page 11 quotes page 12's §360 (`PV12_360_PV11`).

**Drafting and review.** Drafted by four agents (page 7; pages 8–9; page 10; pages 11–12); reviewed by three fresh
agents (`docs/REVIEW_BRIEF.md`; about 25 changes), every changed point read by the lead:
- page 7 lede: “ten” → “ten grounds of resentment (§330)”; band block 4: “name eight” (the text has no word for
  offences), “one who is suspended” (the commentary has only ukkhittānuvattikā), the count relabelled **reading**.
- page 8 lede: the answers in §333's order; “the settlements from recollection on and the agreements” (CST in short).
- page 9 band: “a broad stone” (puthusilā; “split” is not in the text).
- page 10: “reopens” for ukkoṭeti throughout (“sets aside” was the commentary's gloss); “factors” (aṅga); anihata
  “disposed of”, avinicchita “decided”, avūpasanta “settled” (each set of three in full); ajjhupagamana “the accepting”
  (“at request” was the commentary's gloss); the lead: block 3 “seeing the bhikkhus downcast (maṅkubhūta) over a
  decision” (whose defeat the commentary's “so vinicchaye parājayaṃ patvā” means is not clear).
- page 11 lede: anatthasaṃhitena added; “for livelihood” (the verse: “Ājīvenapi codeti”, no “failure”); summary
  reworded so the shameless and conscientious are not called accusers; band block 3: “not dismissing either party,
  decide by acknowledgment and connection (paṭiññānusandhita)”, leaving the compound open to both explanations.
- page 12 lede: “from whom” only for what was heard or suspected (§360); the §361 verse as it runs (“agrees, but he
  does not admit”); “acting as the Dhamma is”.
Left doubtful, read and kept: matikamma “the taking of counsel” (the commentary's mantaggahaṇa; DPD has no headword);
page 9's “eleven offences on the third admonition” for “ekādasa yāvatatiyakā” (loose but short); page 12 §364's
fourteen stanzas (counted by script).

**Checks.** `add_sources_vin.py --check` exact (829 quotes). `check_site` BAD 0 (118 pages). `plant_test
--pages=pv:7,pv:10,pv:12`: **30 of 30** caught. Playwright, page 10 at 1280 and 390 px: no horizontal overflow; its band at 390 px
looked at.

**New source errors.** CST-243 (vin02m4 §331 “Ekāda <pb …/> puggalā”), CST-244 (§332 “kiṃ majje,”), CST-245 (§332
“Sāṭiyaggāhāpakasammutiyo”), CST-246 (§353 “chabbī <pb …/> mūlāni”), CST-247 (vin02a4 on §359 “Sā ahampi jānāmī” for
“Saccaṃ …”). Not logged (punctuation only): §341's answer “… āpattiṃ āpajjanti?” ending with a question mark, §352 a
question without “?” after “kiṃsamuṭṭhānā”.

**For the owner.** Nothing to decide.

**Next.** `pv`, hand-written parts, part 3: pages 13–18.

## 2026-12-14 — Parivāra (`pv`): hand-written parts, part 3 (pages 13–18)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated at the start: `git status` clean, no change.

**Built.** Titles, ledes, summaries and notes bands of pages 13–18 (`src/pv/vagga-13…18.json`, `band-13…18.html`;
quotes `tools/q/pv13.py` … `pv18.py`, 54 quotes, copied by `add_sources_vin.py --only`; 883 in `sources.json`): “The
Lesser Battle (Cūḷasaṅgāma)”, “The Great Battle (Mahāsaṅgāma)”, “The Analysis of the Kathina (Kathinabheda)”, “The
Fives of Upāli (Upālipañcaka)”, “There Is an Offence: How Offences Originate (Atthāpattisamuṭṭhāna)”, “The Second
Collection of Verses (Dutiyagāthāsaṅgaṇika)”. Ledes 149–150 words, summaries 24–30. Four blocks a page, all **close**,
page 17's third with one sentence marked **reading** (the commentary's “ukkaṭṭhaparicchedato” applied to the four
pārājikas: the class gets the second pārājika's three originations). Other books quoted with their own citations:
Mahāvagga §308, §310 and its commentary on §308 (page 15: the twenty-four ways not spread, the same items in the same
order, checked by script by the reviewer; §309's seventeen likewise), Pācittiyapāḷi §654 (page 17: the last sekhiya; the
Parivāra's question has no “agilāno”). Page ranges as the data have them: page 16 §417–469, page 17 §470–473, page 18
§474–478.

**Drafting and review.** Drafted by four agents (pages 13–14; 15; 16; 17–18); reviewed by three fresh agents
(`docs/REVIEW_BRIEF.md`, two pages each; 14 changes), every changed point read by the lead:
- page 13 lede: the forbidden questions in full (preceptor, teacher, co-resident, pupil, fellow pupils, birth …, §365).
- page 14 band: “passing from failure to failure and from offence to offence is understood in the same way” (was “failure
  and offence are the same”).
- page 15 band: the intro says the commentary links the lists with the Mahāvagga's chapter (not where they come from);
  “the same twenty-four ways in the same order (§308)”.
- page 16: an unsupported sentence on the commentary's thinness removed; “for the sake of those who live in dependence
  and the others”; “having had tickets taken” (gāhetvā); the lede's §425–435 items in the text's order.
- page 17: lede “the two pārājika charges” (only §471's first is amūlaka); summary narrowed (§472 gives the rules in
  short and asks only of the last sekhiya); block 3 relabelled **close** with the applied sentence **reading** (the lead
  set the two labels as on page 7).
- page 18: lede and band no longer say the one thing settled without the settlements is a class of offence (the
  commentaries' view is the verdict in the presence, its own the pārājika class; the band gives both); “for it comes
  about even without another settlement”.
- the lead: page 13 band 2, the commentary's example of “learning” said without naming the collections (`check_site`
  refuses the word).
Left doubtful, read and kept: page 13 §366 the Vinaya as the implied subject of “upanissayo hoti”; page 14 omits
§394–395 in the lede; page 16 block 4's “first fifteen” (25 − the commentary's ten); page 18 “two grave” for “vinayagarukā
dve”. The commentary's “apaṭikkho” (on §367, twice) against the mūla's “appaṭikkho”: a spelling, not logged.

**Checks.** `add_sources_vin.py --only` for the six files. `check_site` BAD 0 (118 pages). `plant_test
--pages=pv:13,pv:18`: **18 of 18** caught. Playwright, page 16 at 1280 and 390 px: no horizontal overflow; its band at 390 px looked at.

**New source errors.** CST-248 (vin02m4 §476 “Na <pb …/> pācittiyāni” for “Nava pācittiyāni”: the commentary glosses
“Nava pācittiyānīti …”, the parallel answer later in §476 reads “Nava”). The page builds nothing on that line.

**For the owner.** Nothing to decide.

**Next.** `pv`, hand-written parts, part 4: pages 19–20.

## 2026-12-14 — Parivāra (`pv`): hand-written parts, part 4 (pages 19–20): the hand-written parts done

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 0e45bf8, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated at the start: `git status` clean, no change.

**Built.** Titles, ledes, summaries and notes bands of pages 19–20 (`src/pv/vagga-19.json`, `-20.json`, `band-19.html`,
`band-20.html`; quotes `tools/q/pv19.py` (8), `pv20.py` (9), copied by `add_sources_vin.py --only`; 900 in
`sources.json`): “The Sweat-Raising Verses (Sedamocanagāthā)”, “The Five Chapters (Pañcavagga)”. Ledes 149 words each,
summaries 23 and 25. Four blocks a page, all **close**. Page 19: the commentary's answers to four riddles (the mother and
her son, §479; the naked bhikkhu and the created Buddha, §479; the bhikkhunī who falls into four saṅghādisesas by
crossing a river at dawn, §479; truth heavy and falsehood light, §480). Page 20: the four acts and the six weighty acts
not done by approval (§482); the ten distinctions of the letters, four of which spoil an announcement (§485); boundaries
that are no boundaries, beside Mahāvagga §147 (`MV_147_PV20`, its own citation; the commentary refers to it as “mahāva.
147”) (§486); two of the nine collections (§501). The commentary's Nigamanakathā (label 'nigamana') is not quoted.

**Drafting and review.** Drafted by the lead (two short pages); reviewed by one fresh agent (`docs/REVIEW_BRIEF.md`;
7 changes), every change read by the lead and kept:
- page 20 lede: “who in each group takes part in the act” (kammapatta, not kammāraha); “twelve persons given upasampadā
  as faulty grounds”; “(§495–496; §497 repeats §488)”; “each rule's ground and class (gotta)” (was “lineage”).
- page 19 band: intro “for many of them the commentary says …” (not every riddle); block 2 “does not speak of ten
  persons and leaves aside eleven” (the verse's “na vadāmi … vivajjiya”).
- page 20 band block 4: “how all the rules fall into these collections; two of them: …” (only two are quoted).
Left doubtful, read and kept: “the other six do not spoil the act” (§485; the quote says “these six”, the commentary's
elided sentence names them as the other six); “how a legal issue is taken up” (§501) compresses the procedure.

**Checks.** `add_sources_vin.py --only` for both files. `check_site` BAD 0 (118 pages). `plant_test
--pages=pv:19,pv:20`: **20 of 20** caught. Playwright, page 20 at 1280 and 390 px: no horizontal overflow; its band at
390 px looked at.

**New source errors.** None.

**For the owner.** Nothing to decide. All 20 Parivāra pages now have their English parts.

**Next.** `pv`, guides, part 1: draw `data/divisions/pv.json` for all 20 pages (parts of about 250–800 words at CST's
own section headings), set `BOOKS['pv']['guides_in_progress']`, then the first guides.

## 2026-12-14 — Parivāra (`pv`): guides, part 1 (divisions for all 20 pages; pages 1–2)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml f94ef50 (new upstream commit since the last run's 0e45bf8),
tipitaka.lk aa811db, pitaka.lk-archive 59271ad; the text data of bhi, pct, prj, cv, mv and pv regenerated at the start:
`git status` clean, **no change** (the new CST commit does not touch the Vinaya files' text as read).

**Divisions.** `data/divisions/pv.json` drawn for all 20 pages: **103 guides**, parts of about 250–1,050 words at CST's
own titles and headings (kaṇḍas, vaggas, vāras), several to a part where they are short; a row of about 950 words or
more a part of its own (the Ekuttarikanaya's twos to fives, §322–325). Per page: 15, 11, 17, g, 13, g, 8, g, 2, 4, g, g,
g, 4, 3, 12, 2, 2, g, 3 (pages 4, 6, 8, 11, 12, 13, 19 one guide `g`). Words per part from the data, openings read.
`BOOKS['pv']['guides_in_progress']` set.

**Built.** 26 guides: page 1 g1–g15 (the bhikkhus' Katthapaññattivāra, §1–156: where each rule was laid down,
concerning whom, on what case, layings down and origins, rule by rule, with a compare table each), page 2 g1–g11 (the
Katāpattivāra, the Vipatti- to Samuccayavāra and the eight paccayavāras, §157–200). Drafted by six agents from a
Parivāra brief (scratchpad; the general rules of `docs/GUIDE_BRIEF.md`, the book's catechism form, nothing filled in
where the text gives a rule only in short) and reviewed by four fresh ones (`docs/REVIEW_BRIEF.md`; about 35 changes,
every count recounted and found right). Three part names fitted to their units (page 1 g6 “… the Patta chapter, and
the close of the thirty”, g11 “… the Rāja chapter, and the close of the pācittiyas”; page 2 g9 “… the saṅghādisesas and
the last sekhiya …”, the rules between given only in short), the division file updated to match.
Reviewers' changes in short: dummaṅku “obstinate” (DPD), not “shameless”; §25 “left their robes in bhikkhus' hands”;
§33 abhinipphādeti “procuring”; §67 koccha “stool”; §100 no invitation named; §121 gaddhabādhipubba “vulture catcher”;
the short origin references given as “as in the kathinaka / eḷakalomaka / padasodhamma” throughout; page 2 g3
paripācita “procured” (with jānaṃ); page 2 g1 flow and inShort no longer say every rule has a thullaccaya (the two
groundless-charge rules); page 2 g4 the Acelaka's ten rules a dukkaṭa then the pācittiya; glossary meanings brought to
DPD's (uyyodhika, talasattika, antepura, ujjhānasaññī, upalāpeti).
Read by the lead and settled:
- a reviewer renamed page 1 g9 “… Surāmeraya chapters”: the vagga's heading on page 1 is “6. Surāpānavaggo”, its
  closing line “Surāmerayavaggo chaṭṭho”: the name kept “Surāpāna”, the mainIdea says the closing line's name.
- §194 (page 2 g10): “tisso āpattiyo” for the two charge rules, with the cases “āpatti saṅghādisesena dukkaṭassa” and
  “āpatti omasavādassa” (read): “said to be three each” with the cases as printed; page 2 g1's one `readings` entry
  takes the first as a saṅghādisesa with a dukkaṭa.
- the `readings` in page 1 g6–g8 naming §24, §39, §57 as what “kathinake”, “eḷakalomake”, “padasodhamme” point to:
  checked by the reviewer against those paragraphs on the same page, kept.
Left doubtful: §110 “even after seeing the king” (literal); §135 pariṇata “allotted (to it)”; ukkuṭikā “on tiptoe” and
pallatthikā left in Pāli (readings in page 1 g14, g15).

**Checks.** Every file `bd_vin.py checkfile` ok. `check_site` BAD 0 (118 pages). `plant_test --pages=pv:1,pv:2`:
**20 of 20** caught. Playwright, page 2 with a guide open at 1280 and 390 px: no horizontal overflow.

**New source errors** (each counted in the XML, `vin02m4`): most are a word cut short where a page-break mark stands in
it, as CST-243, 246, 248: CST-249 (§8 “Tatiye <pb/> uddesena”), CST-250 (§19 “samanubhāsanā <pb/> na”), CST-251 (§21
“aniṃyato”), CST-252 (§22 “Eke <pb/> samuṭṭhānena”), CST-253 (§134 “Samagge <pb/> saṅghena”), CST-254 (§156 “ekena
samuṭṭhāne <pb/> samuṭṭhāti”, twice), CST-255 (§202, the same), CST-256 (§167 “Aññātikā <pb/> bhikkhuniyā”), CST-257
(§192 “eke <pb/> samuṭṭhānena”), CST-258 (§192 “upakkamitvā<hi rend="bold"></hi>asuciṃ”, an empty bold run and no
space), CST-259 (§8 the lineage verse “vinayaññū maggakovido”, “-kovidā” in §3 and §22). Not logged (punctuation or
spacing only): §169 “Acelakassa, vā”, §187 “sattannaṃ, samathānaṃ”, §149 and §152 a full stop for “?” or “–”, §199
“sammukhāvinayena tiṇavatthārakena ca” without the first “ca”. Two reviewer reports (§161 “Attakāmapāricariyā”) not
found in the XML: not logged.

**For the owner.** Nothing to decide.

**Next.** `pv`, guides, part 2: pages 3–4 (18 guides); then page 5–6 (14), 7–10 (15), and so on.

## 2026-12-14 — Parivāra (`pv`): guides, part 2 (pages 3–4)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 5cca802 (a new upstream commit), tipitaka.lk aa811db,
pitaka.lk-archive 59271ad; the text data of bhi, pct, prj, cv, mv and pv regenerated: **no change**.

**Built.** 18 guides: page 3 g1–g17 (the bhikkhunīs' sixteen vāras, §201–256: the Katthapaññattivāra rule by rule,
the Katāpattivāra, the Vipatti- to Samuccayavāra and the paccayavāras), page 4 g (the Samuṭṭhānasīsasaṅkhepa,
§257–270: the opening verses and the thirteen mnemonic lists, each with the count and origins its verse states).
Drafted by six agents from a Parivāra brief (scratchpad: the bhikkhus' guides on pages 1–2 as the models, the
Bhikkhunīvibhaṅga's guides for the bhikkhunī rules' terms, nothing filled in where the text is in short, stated counts
as stated) and reviewed by four fresh ones (`docs/REVIEW_BRIEF.md`; every count recounted and found right; about 25
changes). Page 4's guide is titled by CST's first heading on the page, “Samuṭṭhānassuddānaṃ” (as `checkfile` requires),
its English “The thirteen heads of origination”.
Reviewers' changes in short: kāyapaṭibaddhaṃ gahaṇaṃ sādiyati “consents to a hold on something connected to the body”
(3 g10, g14); the bodily-contact offences of §249 marked as a bhikkhu's where the Pāli says so (g16); g17 no longer says
what the text “counts”; “concealing while in doubt” without an object (g10); abhinisīdati “sitting down”, not lying
(g11); pavāritā left in Pāli as in the Bhikkhunīvibhaṅga's guide (g12); “the fifth pārājika”, not “their first own”
(g1); a rule with supplementary layings down still has its one laying down (g6); khādanīya/bhojanīya “non-staple or
staple food” (g6); g7's mainIdea covers who may ordain and when, “no supplementary laying down is named”; page 4 the
verse words given “among others”, “maidens” for kumāribhūtā, the last three heads “the only rule the verse names”
(no number stated). The `readings` that say what “kathinake”, “eḷakalomake”, “padasodhamme”, “paṭhamapārājike” point
to (3 g3–g8) were checked against page 1 (the extra robe beyond ten days, carrying rams' wool beyond three yojanas,
teaching word by word, the first pārājika: the rules whose origins page 1 writes out) and narrowed; “padasodhamma”
dropped where the unit does not use it.
Read by the lead and settled: g10's `readings` (the eighth pārājika act as a meeting by arrangement) removed, as it
comes from the Bhikkhunīvibhaṅga, not this text; the drafters' and reviewers' flagged spellings read in the XML (below).
Left doubtful: page 4 §266 “Rattichannañca okāsaṃ” as three items (the verse's “byūha the seventh” works out so; said
as given), §264 “Padaññatra” not rendered, §269–270 “akataṃ” not construed; 3 g15 “four recitations” as printed in
§247 (the bhikkhus' parallel has five; given as printed, nothing said).

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check` 0 problems. `check_site` BAD 0 (118 pages).
`plant_test --pages=pv:3,pv:4`: **20 of 20** caught. Playwright, page 3 with every guide open at 1280 and 390 px: no
horizontal overflow.

**New source errors** (each counted in the XML, `vin02m4`; words cut short at a page-break mark, as CST-249ff.):
CST-260 (§203 “nevattanā paṭicodesi <pb/> gaṇassa”, the “na” lost; printed “na gaṇassa” later in the book), CST-261
(§226 “Sikkhamānā <pb/> ummaddāpentiyā” for “Sikkhamānāya”), CST-262 (§241–255 “Avassutā <pb/> bhikkhuniyā” four times
in the questions, “Avassutāya” in the answers). Not logged: §227 “Chabbaggiyā bhikkhuniyo. Maṃsaṃ” (punctuation only).

**For the owner.** Nothing to decide.

**Next.** `pv`, guides, part 3: pages 5–6 (14 guides); then 7–10 (15), and so on.

## 2026-12-14 — Parivāra (`pv`): guides, part 3 (pages 5–10)

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 5cca802, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated: **no change**.

**Built.** 29 guides: page 5 g1–g13 (the Antarapeyyāla, §271–319: the Katipucchāvāra, the six origins of offences, the
failures and legal issues as conditions, the legal issues' grounds, roots and ways, the settlements' common and own,
discipline and the wholesome, what settles what, what raises and associates), page 6 `g` (the Khandhakapucchāvāra,
§320), page 7 g1–g8 (the Ekuttarikanaya, §321–331, a selection of each number's items), page 8 `g` (beginning, middle
and end, and the ten reasons, §332–334), page 9 g1–g2 (the Gāthāsaṅgaṇika, §335–339), page 10 g1–g4 (the
Adhikaraṇabheda, §340–358). Drafted by seven agents from a Parivāra brief (scratchpad: the general rules of
`docs/GUIDE_BRIEF.md`, pages 2 and 4's guides as models, stated counts as stated, nothing in short filled in) and
reviewed by four fresh ones (about 130 changes, nearly all removals of counts the text does not state, or narrowings).
Reviewers' changes in short: page 5 §272–273 “for the loss, harm and suffering of many people”; the hut cases of
§276–282 no longer said to be built by one's own begging (§278–279 by others, by arrangement); vematikā “a bhikkhunī in
doubt” (§284, §290); kammavācāpariyosāne “at the end of the announcement”; §287 the thullaccaya “when it is understood”;
§310 “each settlement but sammukhāvinaya”; page 7 the fool/wise vinayadhara pairs are eight, not seven (now no number);
ānantarika kamma “deeds with immediate result”; pādukā dhuvaṭṭhānikā “footwear kept in its place”; page 8 what the text
gives in short (the acts from tajjanīya to abbhāna, the revocations, the settlements) said to be in short, dummaṅku
“unrepentant; obstinate”; page 9 the stated 294 (Sāvatthī) and 21 (Rājagaha) given as stated, the Bhaggas' three as the
verse words them; page 10 §358 the four acts named.
Read by the lead and settled: two drafted counts the text does not state removed before the review (page 7 g1 “sixty-three”,
g3 “sixteen statements”); the two `readings` (page 9 g1 the six cities' 7, 8 and 32; g2 §338's “dvīhi catūhi tīhi” for
the dispute, accusation and offence issues) reworded from “usually read” to “our reading”, kept; two part names fitted
to their units in `data/divisions/pv.json` and the guides (page 5 g7 “The legal issues by way of their grounds, roots
and ways (Adhikaraṇapariyāyavāra)”, for the drafted “Synonyms … (Samathabheda)”, which is the Antarapeyyāla's own title;
g8 adds “each a settlement and itself”, §301).
Left as they are: page 5 g5–g7 name the settlements in Pāli, g8–g13 mostly in English with the Pāli in the glossary
(both stand in earlier pages' guides too); page 9 g1 does not remark that the lists of Sāvatthī and Rājagaha add up
otherwise than the stated 294 and 21 (by the drafter's count 284 and about 19); page 7 g6 calls the sets of six
“first set … seventh” by their place in the text.

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check` 0 problems. `check_site` BAD 0 (118 pages).
`plant_test --pages=pv:5,pv:7`: **20 of 20** caught. Playwright, page 7 with its guides open at 1280 and 390 px: no
horizontal overflow.

**New source errors** (each counted in the XML, `vin02m4`): CST-263 (§353 “chabbī <pb/> mūlāni” for chabbīsa), CST-264
(§331 “Ekāda <pb/> puggalā”), CST-265 (§323 “kuladūkako”), CST-266 (§304 “kātuna”), CST-267 (§332 “kiṃ majje”), CST-268
(§325 “āpattiṃ jānati”), CST-269 (§310 “na <pb/> sammāti”). Not logged (punctuation, a missing “ca”, or not certain):
§276 “Catutthe”, §282 the stray “Channaṃ āpattisamuṭṭhānānaṃ”, §290 and §297 semicolons, §287 a full stop for “?”, §308
“tassapāpiyasikā ca”, §312, §319 a missing “ca”, §322 the āsava pair “yo ca kukkuccāyitabbaṃ kukkuccāyati” twice (looks
like a dropped “na”; to be read against another edition before logging), §325 “kāyato ca vācato ca samuṭṭhanti, cittato”,
§326 “sīlakkhandhe”, §332 “Sāṭiyaggāhāpakasammutiyo”, §341 a “?” after an answer.

**For the owner.** Nothing to decide.

**Next.** `pv`, guides, part 4: pages 11–20 (30 guides); then the maps.

## 2026-12-14 — Parivāra (`pv`): guides, part 4 (pages 11–20): the guides done

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 5cca802, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated: **no change**.

**Built.** 30 guides: page 11 `g` (the Aparagāthāsaṅgaṇika, §359), page 12 `g` (the Codanākaṇḍa, §360–364), page 13 `g`
(the Cūḷasaṅgāma, §365–367), page 14 g1–g4 (the Mahāsaṅgāma, §368–402), page 15 g1–g3 (the Kathinabheda, §403–416),
page 16 g1–g12 (the Upālipañcaka, §417–469), page 17 g1–g2 (the Atthāpattisamuṭṭhāna, §470–473), page 18 g1–g2 (the
Dutiyagāthāsaṅgaṇika, §474–478), page 19 `g` (the Sedamocanagāthā, §479–481), page 20 g1–g3 (the Pañcavagga,
§482–501). **103 guides in the book**; `BOOKS['pv']['guides_in_progress']` removed. Drafted by seven agents from a
Parivāra brief (scratchpad: the general rules of `docs/GUIDE_BRIEF.md`, pages 2, 4, 8 and 10's guides as models, counts
only where stated, nothing in short filled in, the settled English terms) and reviewed by five fresh ones
(`docs/REVIEW_BRIEF.md`; about 95 changes).
Reviewers' changes in short: counts the text does not state taken out (page 14 g1 “the first ten”, g3 “eighteen
grounds”, g4 “three verses”, “four questions”; page 15 g1 “seven kinds of condition”, g3 “ten things”, “eight liftings”
(§416 also names antarubbhāra); page 16 “three pairs”, “four wrong courses”, “eight sets”; page 20 g3 “the seven
settlements”, “the four kinds of act”); page 14 g1 §373 the accuser is the one established in five things; page 15 g1
the conditioning runs both ways, not “each for the next”; page 16 ajjhācāra “misconduct”, kammassa vatta “the duty of
the act”, cāvanādhippāya “intending a fall” without an added object, tathāsaññī “acting on his perception” (DPD),
gamika “setting out on a journey”, the ascetic practices the text gives in short no longer filled in, §458 “laid down
(‘by me’, the answer says)” for the drafted “the Blessed One has laid down” (the answers name no speaker; “Upāli asks”
kept); page 18 g1 navaka and “sante” (§477) left in Pāli; page 19 the riddles put back in the text's order, “kinti
sunāsito bhave” a question, ārādhaka “succeeds”; page 20 g2 lohituppādaka “one who has caused blood to flow”.
Read by the lead and settled: page 14's part names were the wrong way round (§379–382 tell how one goes by each wrong
course, §383–386 how one does not): g2 “How one goes by a wrong course”, g3 “How one does not go by a wrong course, and
what can be made clear”, in `data/divisions/pv.json` and the guides, before the review; the reviewer then checked
both guides read the right way round. Checked in the Pāli: §458's “Paññattetaṃ, upāli, mayā …”; page 18 g1 “For
striking oneself, two” (dve attānaṃ vadhitvāna). The Sedamocanagāthā has no answers in the text (read: the closing
block has only its closing line and summary verse): the guide gives the riddles alone.
Left doubtful: §428 and §450, §462 state “five” and list four or six (given as stated, no comment); §446 “anuyogo na
dātabbo”, §455 “Pasāretā hoti no sāretā”, padapaccābhaṭṭha, kammākamma, ekāvatta, matikamma, saṅgāmāvacara, vippakāra
kept in Pāli; §452 ṭhapetabbo “set aside”; §465 asamādānacāra glossed with “(the robes)” as DPD does; page 16 g9–g10
number their sets “first … eighth” by place in the text (as page 7's guides do).

**Checks.** Every file `bd_vin.py checkfile` ok; `bd_vin.py check pv` 0 problems. `check_site` BAD 0 (118 pages).
`plant_test --pages=pv:16,pv:19`: **19 of 19** caught. Playwright, page 16 with all twelve guides open at 1280 and 390 px: no
horizontal overflow.

**New source errors** (each counted in the XML, `vin02m4`): CST-270 (§455 “yathādhammaṃ yathāvinaye”), CST-271 (§456
“dhammānulomaṃ <pb/> jānāti” on the fool's side, the “na” lost), CST-272 (§459 “vinidhāya diṭṭhi voharanto”), CST-273
(§473 “kāyato ca vācato na samuṭṭhanti”, for “vācato ca”), CST-274 (§476 “Na <pb/> pācittiyāni” for “Nava”), CST-275
(§498 “tathāgate <pb/> sāvakānaṃ” for “tathāgatena”). Not logged (punctuation, or not certain): §393, §436, §440, §451,
§454 quote marks; §443 a stray dash; §364 “Codakassaattajhāpanaṃ”; §394 “byāharitabbanti” beside §368 “byāhātabbaṃ”
(a variant form); §477 “Katinaṃ bhante dātabbaṃ” beside the answer's “sante” (perhaps for “sante”; not certain);
§422 “bahujanaarucito” (the negative, right).

**For the owner.** Nothing to decide. When the maps (next run) are done, the whole Vinaya Piṭaka is built.

**Next.** `pv`, maps: `tools/maps_pv.py` (master map) and the mind map (103 leaves), then the plan's `status` `done`.

## 2026-12-14, Parivāra (`pv`): maps; the book is finished

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 5cca802, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated: **no change**.

**Built.** `tools/maps_pv.py` (on `maps_mv.py`'s pattern) and `python3 tools/gen_maps.py pv`: the master map, the mind
map and the map of the notes; `BOOKS['pv']['maps']` set, the book's pages and contents page rebuilt.
Master map: the 20 pages (part, §, headings, guides, words; 215 headings, 61,293 words); **the sixteen sections**: the
32 centred closing lines "<name>vāro niṭṭhito <ordinal>." of the bhikkhus' and bhikkhunīs' eight vāras and eight
paccayavāras, each name and ordinal asserted in order (the bhikkhus' first closes "Mahāvibhaṅge katthapaññattivāro
niṭṭhito." in page 1's closing block; "Saṅgahita-" / "Saṅgaha-" as printed; 2 §187 "Ime aṭṭha vārā sajjhāyamaggena
likhitā."); **where the rules were laid down**: the Katthapaññattivāras' printed answers counted by place (page 1: 160;
page 3 §201–227: 129; the paccayavāras' answers not counted), beside the numbers the Gāthāsaṅgaṇika's verse states
(9 §335: 10, 21, 294, 6, 8, 8, 3 = 350 "aḍḍhuḍḍhasatāni"; the verse's own tally of 56 in six cities asserted), not
counted against each other; **how each chapter closes**: each closing block's closing lines, the summary-verse headings
(“Tassuddānaṃ –”, “Tesaṃ vaggānaṃ uddānaṃ”) and the centred lines closing a section inside, per page; page 8's
"mahāvaggassa saṅgaho"; the book's "Parivāro niṭṭhito." and "Parivārapāḷi niṭṭhitā."; the 103 guides one by one. Every
count in `EXPECT`. Mind map: 20 branches, 103 leaves, no lines (seven headings stand on two or three of pages 1–3:
kaṇḍa and vagga names the Soḷasamahāvāra goes through again, and "Vipattivāro"; `check_shared`). Map of the notes:
80 links (2 same words, 73 close, 5 reading).

**Independent review** (a fresh agent, `docs/REVIEW_BRIEF.md`; every point read by the lead): **one count wrong**: the
answers pattern missed the masculine "… kattha paññattoti? Sāvatthiyaṃ paññatto." of the saṅghādisesas and aniyatas
(page 1 145 → 160, page 3 → 129), and page 3's column had mixed in the paccaya Katthapaññattivāra (§247–248): now the
two Katthapaññattivāras only (`KPV`), unanswered opening questions asserted (3, 2). Wordings changed: the first vāra
asks more than "where" (about whom, on what matter, and further questions); "seven cities" ("sattasu nagaresu"); the
verse's own 56 + 294 = 350 cited; both spellings of the vaggas' summary heading; page 8's verse "whose items are found
on pages 1–8", with what it names; the mind map's note ("divided mostly at the edition's own headings", "Vipattivāro"
named); the "18 chapters" tile asserted.

**Checks.** `check_site` BAD 0 (121 pages). `plant_test --pages=pv:1,pv:16`: **20 of 20** caught. Playwright, the three maps
at 1280 and 390 px (and the mind map's full-screen view): no horizontal overflow.

**No new source errors.**

**For the owner.** **The Parivāra is finished, and with it all six books of the Vinaya Piṭaka** (bhi, pct, prj, cv, mv,
pv: 95 pages with guides and maps). `autopilot` can be merged into `main`. Reading taken: `AUTOPILOT.md` still lists
the Extras (source-error tool, monthly sync tool, search) after the last set, so the autopilot goes on with them and
sets `done` after them.

**Next.** Extras part 1: `tools/source_errors.py` and `tools/sync_sources.py` (ported from the Khuddaka site; the prompt
for a monthly sync task written into the log).

## 2026-12-14, Extras, part 1: the source-error and source-sync tools

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml **3c1f432** (new since the last run, 5cca802: a change in
`e0807n`, not a file this site reads), tipitaka.lk aa811db, pitaka.lk-archive 59271ad; the text data of bhi, pct, prj,
cv, mv and pv regenerated: **no change**.

**Built.**
- `tools/source_errors.py` (ported from the Khuddaka site; `list`, `report tipitaka.lk|cst`, `mark`, `check`, `add`):
  this site's two logs only (no de Zoysa), a bare CST file name read under `tipitaka-xml/romn` (UTF-16 XML as it stands),
  a tipitaka.lk path from the clone's root. `check` finds all 9 TLK and 275 CST check texts again. It first reported
  **CST-013** as "probably fixed": read, it is not: the entry's check text “Dhammikonāma” was taken from the flattened
  text, while the XML has `<hi rend="bold">Dhammiko</hi>nāma` (the missing space still stands; the page shows it as
  given). The check text is now the XML as it stands (count 1); nothing else in the entry changed. `add` and `mark`
  tried on a copy of the log (restored).
- `tools/sync_sources.py --bjt=…` (ported from the Khuddaka site, without `--plk`): regenerates every built page's text
  data (`gen_text`, one process per book), rebuilds the pages, contents and home page (`build_site`), every book's maps
  (`gen_maps`), `ux_nav`, `credit_link`; diffs the data page by page and row by row (CST, Buddha Jayanthi with its Pāli,
  closing lines, the aligner's report; likeness and edge numbers left out); runs `check_site` and `source_errors.py
  check`; exit 0 nothing changed (report printed, no file), 10 changed (SYNC_REPORT.md), 1 failed.
  **Tested:** from this run's sources, exit 0 in 4 min 23 s and `git status` clean (only the new file); with one word
  planted in the tipitaka.lk clone (`vp-pct-2.json`, “දණමඬලෙන්” → “දණමඩලෙන්” in Bhikkhunīvibhaṅga §659), exit 10 and the
  report named exactly that place (“Bhikkhunīvibhaṅga · vagga-1.html · row §659”, the word), 0 problems (check_site BAD 0
  on the rebuilt page); the clone and the repository restored afterwards.

**Prompt for the monthly sync task** (not created: the owner creates it if he wants it; it should run on `main` once
`autopilot` is merged):

  > Monthly source sync of the Vinaya Piṭaka site (GitHub etomelk/vinaya-pitaka-sinhala; Netlify publishes `main` at
  > vinaya-pitaka.netlify.app). Attach the repository with push access (add_repo) and clone it; stay on `main`. Run
  > `bash tools/setup.sh --dpd` (it prints `BJT=…` and an `export CST_ROMN=…` line: run the export), then
  > `python3 tools/sync_sources.py --bjt=<BJT>`. Exit 0: nothing changed upstream; stop without committing and without
  > notifying. Exit 10 or 1: create a branch `sync-YYYY-MM` (this month), commit everything the sync changed together
  > with SYNC_REPORT.md, push that branch (never `main`, never force), and notify the owner with the report's first
  > lines (how many places changed, any problem). If a page could not be regenerated (exit 1: a source re-divided its
  > paragraphs, or the aligner flags a row not yet read), do not edit tools/tr_spec.py or the text: say which page and
  > why. Pāli and Sinhala stay verbatim; source errors are logged, never fixed or reported.

**Checks.** `check_site` BAD 0 (121 pages); `plant_test --pages=pv:20` **11 of 11** caught (the footnote plant skipped:
the Parivāra's Sinhala has no footnote). No page changed in this run.

**No new source errors.** (CST-013's check text corrected, as above.)

**English parts:** none in this run, so no review.

**Next.** Extras part 2: search (`tools/gen_search.py`, `site/search.html`, the Khuddaka site's, with this site's one
translation), then `status` `done`.

## 2026-12-14, Extras, part 2: search; the plan is done

**Sources.** `bash tools/setup.sh --dpd`: tipitaka-xml 3c1f432, tipitaka.lk aa811db, pitaka.lk-archive 59271ad (as the
last run); the text data of bhi, pct, prj, cv, mv and pv regenerated: **no change**.

**Built.**
- `tools/gen_search.py` (ported from the Khuddaka site, without de Zoysa and Hīnaṭikumburē): the records read back from
  the built pages: per page its title, Pāli name, English title (t) and lede (e); per row the Pāli as shown (p, with
  CST's Roman Pāli of the row from the page's data as a sixth field, CST's bold marks ⟦ ⟧ left out) and the Buddha
  Jayanthi Sinhala (j); the closing blocks; the guides (g, 740 = 125 + 109 + 109 + 150 + 144 + 103) and the band blocks
  (a, 465). 6 books, 95 pages, 8,155 records, 30 MB (`site/search/<book>.json`, the Mahāvagga's the largest, 7.2 MB;
  `site/search-index.json`). `site/search.html`: the Khuddaka site's page, its kinds “All, Pāli, බුද්ධ ජයන්ති,
  English”, this site's examples. New in the port: `files(site)`, `write(site)`, `check(site)` take a site folder, so
  `check_site` checks the copy `plant_test` plants in.
- `build_site.py` runs `gen_search` after every build; the home page has a search box (`.hsearch`); `ux_nav` now puts the
  search button in every page's bar (18 map pages updated by `ux_nav.py`; `gen_maps.py bhi` rerun gives the same files).
- `check_site`: each index file what the pages give, no file of an unbuilt book, every built page listed once, every
  record's page and anchor there, `search.html` present. `plant_test`: after each plant the index is rebuilt from the
  planted page (as `build_site` would), so the page's own checks must catch it; a new plant changes one letter of the
  book's index file.

**Checks.** `check_site` BAD 0 (122 pages); `plant_test --pages=prj:2` **12 of 12** caught (the closing-line plant
skipped: page 2's closing block has no Buddha Jayanthi line to drop; the footnote plant exercised). Playwright at 1280
and 390 px: “Mahāvagga 5”, “mv 5”, “මහාවග්ගපාළි 5” go to page 5; “Pārājika 2 §39” to §39; “Cūḷavagga §120” to page 3;
“§656” to Pārājika 22 and Bhikkhunīvibhaṅga 1; “parajika” (no diacritics) 490 places, “"methunaṃ dhammaṃ"” 45,
“සඞ්ඝාදිසෙස” 450, “pārājika offence” 154; no horizontal overflow on the search page, the home page or a text page; the
search button in the bar. A first try had a quote mark wrong in the page's script (no result shown): found by the
Playwright run, fixed before the commit.

**No new source errors. English parts:** none written in this run (the search page's help line only), so no review.

**The plan is done** (`data/autopilot.json` status `done`). The owner may switch off the two scheduled tasks and merge
`autopilot` into `main`; the monthly sync prompt is in the entry of extras part 1.
