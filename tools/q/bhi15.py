"""Quotations for the Bhikkhunīvibhaṅga's page 15 (Adhikaraṇasamathā). See tools/add_sources_vin.py for the format.

The Bhikkhunīvibhaṅgavaṇṇanā has no part on the Adhikaraṇasamathā: its verses ('intro') send the reader to the
comment on the bhikkhus' text, which tools/vin_text.py gives as the label 'm655' (the bhikkhus' paragraph number)."""
A, M = 'vin02a1', 'vin02m1'
P = ('bhi', 15)
Q = {
 'BHI15_1242_BHI15': (M, P + ('1242',), ('Uppannuppannānaṃ adhikaraṇānaṃ', 'tiṇavatthārakoti.')),
 'SP15_01': (A, P + ('m655',), ('Adhikaraṇasamathesu', 'tattheva vaṇṇayissāma.')),
 'BHI15_1242b_BHI15': (M, P + ('1242',), ('Ime kho panāyyāyo satta', 'uddesaṃ āgacchanti.')),
 'SP15_02': (A, P + ('intro',), ('Sekhiyā pana uddiṭṭhā', 'vuttāyeva hi sā idhāti.')),
}
