# Autopilot: building the rest of the Vinaya Piṭaka unattended

As on the sister sites: a scheduled task builds the books one chunk per run, each run a fresh session with no memory.
The owner is usually not watching. This file is the standing instruction for each run; the rules of the work are in
`CLAUDE.md`, which applies in full except where this file says otherwise. The Khuddaka site's `AUTOPILOT.md`
(etomelk/khuddaka-nikaya-sinhala) is the precedent where this file is silent.

- Everything English (ledes, bands, study guides, maps) is **published without the owner's review**, after the
  independent review below; guides get `reviewed: true` once the lead has read every point the reviewer changed or
  flagged.
- All work goes to the branch **`autopilot`**. **Never push to `main`**: the owner merges (he may later allow the
  autopilot to fast-forward `main` when a book is finished, as on the Khuddaka site; until `CLAUDE.md` says so, do not).
- Where `CLAUDE.md` says to ask the owner, take the most reasonable reading, say so in the log, and go on; stop only
  for a decision that cannot be undone and could reasonably go either way (then write it to the log and block).
- The sets follow one another without a pause: `bhi`, `pct`, `prj`, `cv`, `mv`, `pv` (`CLAUDE.md`, Owner's decisions).
  When the last set is done, set `status` to `done`.

**What a page is** is decided (`CLAUDE.md`, Owner's decisions), so that no run has to block on it: in the Vibhaṅgas a
vagga per page where a kaṇḍa has vaggas, a rule per page for the bhikkhus' Pārājikas and Saṅghādisesas, the short
kaṇḍas one page each; a khandhaka per page, the Mahākhandhaka and the Samuccayakkhandhaka in three at CST's numbered
headings; the Parivāra a CST chapter per page, the Soḷasamahāvāra divided at its own titles (the text-setup run counts
the words under each title, cuts it into pages of about 5,000–13,000 words at those titles, and logs the cut). The
text-setup run of a book writes its `plan` and `bjt_plan` in `tools/books.py`, counts the words per page from CST and
logs the list; it blocks only if the sources cannot be lined up this way at all.

## The model: the Bhikkhunīvibhaṅga's page 1

Built in conversation with the owner on 2026-12-07, who approved its layout: `site/bhi/vagga-1.html`, its data,
`src/bhi/`, `data/breakdowns/bhi/1/`, `data/divisions/bhi.json`, `tools/q/bhi1.py`, `tools/maps_bhi.py`. Every later
page copies its layout (a row per CST numbered paragraph, CST's bold kept, a rule's headings over its first row, the
list of the page's rules, the closing block), its band, guides and maps. Read that page and its sources before the
first run on a new book.

## Each run, in order

1. **Repository.** Attach `etomelk/vinaya-pitaka-sinhala` with push access (`add_repo`), clone it, check out
   `autopilot` (`git fetch origin && git checkout autopilot`; the first run creates it from `bhikkhunivibhanga`, or
   from `main` if `main` exists and holds it) and merge the owner's branch (`origin/main` if it exists) into it. The
   Khuddaka site (`etomelk/khuddaka-nikaya-sinhala`) may be attached read-only when its tools are needed as models.
2. **Lock.** Read `data/autopilot.json`. If `status` is `paused` or `done`, stop with no changes. If `blocked` and
   nothing has changed since the note, stop. If `lock.since` is less than 3 hours old, another run is working: stop.
   Otherwise set `lock` to `{"since": <now, ISO 8601 UTC>}`, commit "autopilot: run started" and push before anything
   else. A run that cannot push the lock stops.
3. **Sources.** `bash tools/setup.sh --dpd` (it prints `BJT=…` and the `CST_ROMN` export). Then regenerate the text
   data of every built page (`python3 tools/gen_text.py <book> --bjt=…` for each book with built pages) and compare
   with the committed data (`git diff --stat data/`): a change means a source changed upstream; read it, log it, and
   go on with the new data.
4. **The step.** `data/autopilot.json` names the book, the step and the position. Do exactly one chunk (below), then
   stop. Commit and push after every unit that passes its own check, with `data/autopilot.json` updated in the same
   commit, so a run cut short loses little. Never leave the branch with a page that fails `check_site` (a page goes
   into `BOOKS[book]['built']` only when it passes).
5. **Finish.** Append a dated entry to `AUTOPILOT_LOG.md` (what was built, what was checked and how, every line-up
   read by hand, new source errors by id, the reviewer's changes in one line each, anything the owner should look
   at), clear `lock` (`null`), set the next position, rebuild what changed, run `check_site` (BAD 0) and
   `plant_test`, update `CLAUDE.md` (Status), commit ("autopilot: <what was done>") and push.

## The chunks

A book = text setup → text → hand-written parts → guides → maps.

- **Text, setup** (one run per book; two if the book is long). Confirm the CST file and book heading from the file
  itself. Read the XML of each kind of page the book has and extend `tools/cst_vin.py` for what it stops on (a vagga
  title inside a kaṇḍa; a vagga heading given as a subhead before the first rule's; lines between a heading and the
  first number; rules given as titles, in the Pārājikapāḷi; the Sekhiyas, numbered paragraphs under vagga titles;
  khandhaka pages, whose units are numbered paragraphs under CST's numbered section headings; verse lines). Do the
  same for `tools/bjt_vin.py` (its heading levels differ from book to book: read them; inside the khandhakas Buddha
  Jayanthi has few or no headings, so the line-up there is anchored only where both have one) and for
  `tools/check_site.py` (`cst_chapter`, `bjt_expected`) and `tools/vin_text.py` (`comm_head`: the commentary's
  chapter headings). After every change regenerate the built pages' data: `git diff data/` must be empty. Write the
  book's `plan` and `bjt_plan`; trial-build every page without committing the pages; log the word counts, the
  aligner's flags and the result of `check_site` and `plant_test`.
- **Text, part N.** Up to **6 pages** per run (a page of more than about 8,000 words counts as two), in order:
  `python3 tools/align_vin.py <book> <n> --bjt=…`; **read every flagged row in both Pāli texts** (likeness below 0.8,
  or an opening or ending below 0.6: `gen_text` stops on them; `python3 tools/align_view.py <book> <n> --bjt=…` prints
  both texts of each, with its neighbours) and write what was read in `tools/tr_spec.py`
  (`read`, `bjt_shift`, `bjt_join`, `notes`, each with its reason); `gen_text`; add the pages to `built`;
  `build_site` (the computed lede until the hand-written parts exist); `check_site` BAD 0; `plant_test` with
  `--pages=` naming one new page of each kind the run built; Playwright of one new page
  at 1280 and 390 px (no horizontal overflow). Source errors are logged (`data/source_errors/`), never fixed.
- **Hand-written parts, part N.** Up to **6 pages** per run: `src/<book>/vagga-<n>.json` (`title_en`, `lede` of 150
  words or fewer, `summary` of 30 or fewer) and `src/<book>/band-<n>.html` (2–4 blocks, each claim with quotes and a
  strength label), as the model's. Read the page's Pāli and its commentary (`tools/vin_text.py text|comm`). Quotes in
  `tools/q/<book><n>.py`, copied by `python3 tools/add_sources_vin.py --only <file>` (never typed). Draft from
  `docs/BRIEF.md` (up to 3–4 agents at a time); then **an independent review by a fresh agent from
  `docs/REVIEW_BRIEF.md`**, which fixes what the text and quotes do not support; the lead reads every point changed or
  flagged; `python3 tools/fill_quotes.py src/<book>/band-*.html`; rebuild; check.
- **Guides, part N.** `python3 tools/bd_vin.py dpd <book>`; up to **30 guides** per run. In the Vibhaṅgas **one guide
  per rule** (`data/divisions/<book>.json`: a part from each rule's CST heading; a rule of more than about 1,200 words
  may be divided at its own turns: the occasion, the rule and its analysis, the cases); in the khandhakas and the
  Parivāra parts of about 250–800 words at CST's own section headings. Drafts from `docs/GUIDE_BRIEF.md` against the
  model's guides, every file passing `python3 tools/bd_vin.py checkfile`; an independent review by a fresh agent;
  set `reviewed: true`; rebuild; `check_site` BAD 0; Playwright of one page with a guide open.
- **Maps** (when a book's pages all have their guides). Extend `tools/maps_<book>.py` (the master map: tables
  computed from CST, every hand-read fact asserted) and rerun `python3 tools/gen_maps.py <book>`. **The first maps
  run also ports the mind map** from the Khuddaka site (`tools/gen_maps.py` `mind`, `tools/assets/mindmap_base.html`,
  `tools/mx_fullscreen.py`): a branch per page, a leaf per guide named by its rule's CST heading; add
  `mind-map.html` to `MAPS` and to the book's `maps`. An independent review of the maps' statements; Playwright
  including the full-screen views.
- **Extras** (after the last set, one per run): `tools/source_errors.py` and `tools/sync_sources.py` (the Khuddaka
  site's, for this site's sources; write the prompt for a monthly sync task into the log); search
  (`tools/gen_search.py`, `site/search.html`); the dictionary credit on `site/credits.html` once guides exist (add it
  at the first guides run if it is still missing).

When a book is done: update the home page and `CLAUDE.md` (Status), say so in the log, and go on with the next book.

## Source errors

Log every one as it is found (file, the text as given, what it should be, a check text copied from the file with its
count), never fix it on the site, list the new ids in the log entry. Do not report them upstream; the owner does.

## If something is wrong

A tool that fails, a source that cannot be found, a check that will not pass after an honest attempt, a file that is
not the book it is named for: do not force it. Write what happened and what was tried in `AUTOPILOT_LOG.md`, set
`"status": "blocked"` with a `note` in `data/autopilot.json`, clear the lock, commit, push, and stop.
