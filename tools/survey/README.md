Counting scripts of the first session (2026-12-07), kept so the counts in the sources report can be run again.
Run after `bash tools/setup.sh`, with the CST romn folder or the Buddha Jayanthi text folder as the working directory:

- `cst_file_heads.py vin*.xml`: each CST file's own headings (which file is which book).
- `cst_tree.py <file> chapter|title|subhead`: words of Pāli under each heading (variant notes, headings and paragraph
  numbers not counted) with its range of CST paragraph numbers.
- `cst_rules.py <file> full|compact`: the same, rule by rule (title or subhead).
- `cst_headings.py <file>…`: every CST heading inside each chapter (khandhaka) with its words.
- `bjt_count.py vp-*.json`: Buddha Jayanthi entries, Pāli and Sinhala, with text, and its headings.
