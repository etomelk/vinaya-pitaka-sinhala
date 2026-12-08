# Brief: the study guides of a Vinaya page

One guide per training rule (or per part of a khandhaka): `data/breakdowns/<book>/<n>/g<k>.json`, the parts in
`data/divisions/<book>.json`. The format and the checks are in the docstring of `tools/bd_vin.py`; the models are
`data/breakdowns/bhi/1/g1.json` … `g4.json`. Accuracy matters more than anything else.

- Read the unit's Pāli (`python3 tools/bd_vin.py show <book> <n> g<k>`) and its dictionary list
  (`bd_work/<book>/<n>/g<k>.dpd.json`, written by `python3 tools/bd_vin.py dpd <book> <n>`).
- A guide explains only what its own rule's text says: the occasion, the rule, the word-analysis, the cases, what is
  no offence. **No commentary** (a guide cannot carry a quotation), nothing brought in from another rule, nothing
  about the translation or the variant readings. Anything beyond the text goes in `readings`, only if standard.
- `title`: CST's heading of the rule, as given. `titleEnglish`: the part's name in the division, a plain description
  of what the rule is about in the rule's own terms.
- **Offences exactly as the text assigns them**: which act, under which condition, is a pārājika, a thullaccaya, a
  dukkaṭa. Where the text grades many cases, give the grading paragraph by paragraph; do not sum it up in a phrase
  that blurs which offence goes with which case. Where the Pāli names no subject (āmasati), keep the English neutral.
- The rule's own word-analysis decides what a word of the rule means in the guide's items (appaṭikāro: "not
  restored", as §670 defines it); the glossary gives the dictionary's meaning in the sense used here.
- Every `pali` value stands word for word in the unit's text; `paras` name CST's paragraphs; the non-offences are
  given in full, with the stock ending (the insane, the first offender) where the text has it.
- Offence classes and technical names stay in Pāli; "bhikkhunī", "Saṅgha", "the Blessed One".
- `python3 tools/bd_vin.py checkfile <path>` must print ok. `reviewed` stays false until the independent review.
