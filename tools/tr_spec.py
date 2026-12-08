"""What was read by hand about how the texts of a page line up (the sister sites' tools/tr_spec.py).

SPEC[(book, page)] may hold
  'bjt_shift'   {CST label: k}: k > 0, the first k Buddha Jayanthi units of that paragraph's row belong to the row
                before it; k < 0, the last -k units of the row before belong to it (tools/align_vin.py page_align)
  'bjt_join'    [[CST labels]]: paragraphs a Buddha Jayanthi entry runs across share one row
  'bjt_groups'  the whole line-up of a page given by hand; 'bjt_patch' part of it
  'notes'       {CST label: {'bjt' | 'cst': text}}: a note shown under the row (class "joinnote bjt" / "joinnote cst")
  'read'        {CST label: what was found}: rows the aligner flagged (likeness below 0.8) that were read in both Pāli
                texts and are right as lined up; tools/gen_text.py stops on a flagged row that is not listed here
Every entry says what was read and when.
"""
SPEC = {
}
