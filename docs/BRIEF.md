# Brief: the hand-written English of a Vinaya page (title, lede, summary, notes band)

Accuracy matters more than anything else: never invent a quotation, rule number, count, name or doctrine. The model
is the Bhikkhunīvibhaṅga's page 1: `src/bhi/vagga-1.json`, `src/bhi/band-1.html`, `tools/q/bhi1.py`.

Read first: the page's Pāli (`python3 tools/vin_text.py text <book> <n>`) and its commentary
(`python3 tools/vin_text.py comm <book> <n>`, then each label).

- `title_en`: a plain English name with CST's heading in brackets: "The Chapter on the Pārājikas (Pārājikakaṇḍa)".
  Names of offence classes stay in Pāli (pārājika, saṅghādisesa, thullaccaya, pācittiya, dukkaṭa …).
- `lede` (150 words or fewer): only what the text itself says: for each rule what it forbids, in the rule's own
  terms, and who the occasion names, with (§N–M); how the page is built up (occasion, rule, word-analysis, cases,
  non-offences) only as far as it is true of every rule named. No commentary, no praise, no judgement, nothing about
  the translation or the variant readings.
- `summary` (30 words or fewer): the same in one sentence, for the contents page.
- The band (`<div class="intro">` with the tag "Notes", then 2–4 `<div class="block">`): each block one point on
  which the commentary (or another work in CST) says something the text does not: what a word of the rule means, how
  a case is decided, how a count is reached. Each `<p class="note">` says what the text has (with §) and what the
  commentary adds, no more than the quotes show, and ends with one strength label (**same words** only for the same
  item in the same words and forms; **close** where the commentary names or explains the same item; **reading** for
  our own interpretation, said to be ours). After it the marker `<!--Q:KEY1,KEY2-->`: the text's own words first
  (key `<BOOK><n>_<§>_<BOOK><n>`), then the commentary's (`SP<n>_<k>`). Where the commentary qualifies a decision in
  the next sentence, either quote the qualification too or do not call the decision final.
- Quotes: an entry in `tools/q/<book><n>.py` gives the file, the place and the first and last words;
  `python3 tools/add_sources_vin.py --dry tools/q/<book><n>.py` shows what is copied. Never type a quotation.
- The commentary carries the mūla's paragraph numbers; some paragraphs have no comment, and one label may cover two
  ("657-8"). A misprint in the commentary is logged (`data/source_errors/cst.json`), not corrected, and a passage
  with one is quoted only if the misprint does not touch the claim.
