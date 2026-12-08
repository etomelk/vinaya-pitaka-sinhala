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
