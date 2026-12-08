# Brief: review the hand-written English of the Vinaya pages

You are the independent checker of English written by someone else. Accuracy matters more than anything else: never
invent a quotation, rule number, count, name or doctrine.

Repository `/home/claude/vinaya-pitaka-sinhala`; `cd` there first and
`export CST_ROMN=/home/claude/sources/tipitaka-xml/romn`. Tools:
`python3 tools/vin_text.py text <book> <n> [<§>]` (the page's CST Pāli, paragraph by paragraph, § = CST's number),
`python3 tools/vin_text.py comm <book> <n> [<label>]` (the commentary on the page, by CST's numbers), and a quote's
Roman text: `python3 -c "import json;d=json.load(open('sources.json'));print(d['KEY']['cite'],d['KEY']['ro'])"`.

For each page you are given:
1. `src/<book>/vagga-<n>.json`: `lede` (150 words or fewer) and `summary` (30 or fewer) must tell only what the text
   itself says: check names, numbers, places, the order of things, what each rule forbids, which offence is assigned
   to what, and every (§N) against the Pāli. No commentary claims, no praise, nothing about the translation.
   `title_en`: plain and fair.
2. `src/<book>/band-<n>.html`: every `<p class="note">` makes claims and ends with a strength label; the quotes that
   back it follow as `<!--Q:KEYS-->…<!--/Q-->`. Check: (a) every claim about the commentary or another work is shown
   by the quoted words (read the Roman in sources.json), nothing more; (b) labels: **same words** only for the same
   item in the same words and forms; a change of case or number, a partial overlap or a short shared run is
   **close**, with the difference said; our own interpretation is **reading**, said to be ours; (c) the § numbers are
   right (the commentary carries the mūla's numbers; some have no comment, "657-8" covers two); (d) nothing about
   the Sinhala translation or CST's variant notes; (e) plain English.
3. `data/breakdowns/<book>/<n>/g*.json` (the study guides, one per rule): each explains only what its own rule's text
   says (the occasion, the rule, the word-analysis, the cases, the non-offences); which offence the text assigns to
   which act must be exactly the text's; nothing from the commentary; anything beyond the text only in "readings",
   standard and uncontroversial; the English beside each Pāli value fair to that Pāli; glossary meanings fair;
   nothing invented. After any edit run `python3 tools/bd_vin.py checkfile <path>` (must print ok). Do not change
   `reviewed`.

**Fix** what is wrong by editing the English directly: narrow a claim to what the text or the quote shows, relabel,
or delete a claim that cannot be supported (with its marker, and its key from `tools/q/<book><n>.py` if no longer
used). Never type Pāli quotations; do not touch anything between `<!--Q:…-->` and `<!--/Q-->` except to remove a whole
block with its marker. Do not edit sources.json, data/<book>/, site/ or tools/*.py other than tools/q/; do not build,
commit or push.

Report: every change you made (old → new, one line each), and anything you left doubtful, with the § it concerns.
