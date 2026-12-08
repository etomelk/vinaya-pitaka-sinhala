"""Quotations for the Pācittiyapāḷi's page 12 (Adhikaraṇasamathā). See tools/add_sources_vin.py for the format.

The closing summary of the recitation stands after §655 among the page's closing lines, so it is copied from the
CST file by paragraph number with its own citation. SPC12_02 is the commentary's close of its Sekhiyakaṇḍa (page 11's
label 'end')."""
A, M = 'vin02a1', 'vin02m1'
P = ('pct', 12)
Q = {
 'PCT12_655_PCT12': (M, P + ('655',), ('Uppannuppannānaṃ adhikaraṇānaṃ', 'tiṇavatthārakoti.')),
 'SPC12_01': (A, P + ('655',), ('Adhikaraṇasamathesu', 'uttānamevāti.')),
 'PCT12_655b_PCT12': (M, 655, ('Uddiṭṭhaṃ kho, āyasmanto, nidānaṃ', 'avivadamānehi sikkhitabbanti.'), 'Pācittiya, Adhikaraṇasamathā, the close'),
 'SPC12_02': (A, ('pct', 11, 'end'), [('Samuṭṭhānādidīpanatthāya', 'imāni dasa sikkhāpadāni'), ('Sūpodanaviññattisikkhāpadaṃ', 'theyyasatthasamuṭṭhānaṃ'), ('Chattapāṇidaṇḍapāṇi', 'ekādasa sikkhāpadāni'), ('Avasesāni tepaṇṇāsa', 'paṭhamapārājikasamuṭṭhānānīti.')]),
}
