"""Quotations for the Parivāra's page 15 (Kathinabheda). See tools/add_sources_vin.py for the format.
MV_308_PV15 and MV_310_PV15 quote the Kathinakkhandhaka (vin02m2), SMV9_308_PV15 its commentary (vin02a2, mv page 9)."""
A, M = 'vin02a4', 'vin02m4'
P = ('pv', 15)
Q = {
 'PV15_403_PV15': (M, P + ('403',), [('Kinti kathinaṃ anatthatanti? Catuvīsatiyā', 'na ullikhitamattena atthataṃ hoti kathinaṃ,'), ('Kinti kathinaṃ atthatanti? Sattarasahi', 'Ahatena atthataṃ hoti kathinaṃ,'), ('Saha kathinassa atthārā pannarasa', 'pañcānisaṃsā.')]),
 'MV_308_PV15': ('vin02m2', 308, ('Kathañca pana, bhikkhave, anatthataṃ hoti kathinaṃ?', 'Na ullikhitamattena atthataṃ hoti kathinaṃ,'), 'Mahāvagga, Kathinakkhandhaka §308'),
 'MV_310_PV15': ('vin02m2', 310, ('Aṭṭhimā, bhikkhave, mātikā', 'sahubbhārā’’ti'), 'Mahāvagga, Kathinakkhandhaka §310'),
 'SMV9_308_PV15': ('vin02a2', ('mv', 9, '308'), ('Parivārepi hi', 'idameva lakkhaṇaṃ vuttaṃ.')),
 'SPV15_01': (A, P + ('403',), ('Kathine – aṭṭha mātikāti', 'pakkamanantikādikā aṭṭha.')),
 'PV15_408_PV15': (M, P + ('408',), [('Atthāro katihi dhammehi saṅgahito?', 'ekena dhammena saṅgahito – vacībhedena.'), ('Kathinassa ko ādi', 'atthāro pariyosānaṃ.')]),
 'PV15_413_PV15': (M, P + ('413',), ('Sace saṅghāṭiyā kathinaṃ attharitukāmo hoti,', 'vācā bhinditabbā.')),
 'SPV15_02': (A, P + ('408',), ('Saṅgahavāre – vacībhedenāti', 'paccuddhāro ceva adhiṭṭhānañca.')),
 'PV15_411_PV15': (M, P + ('411',), ('Katame tayo kathinatthārā na ruhanti?', 'ime tayo kathinatthārā na ruhanti.')),
 'SPV15_03': (A, P + ('411',), ('Vatthuvipannaṃ hotīti', 'tadaheva chinditvā akataṃ.')),
 'PV15_416_PV15': (M, P + ('416',), ('Kati kathinuddhārā ekuppādā ekanirodhā?', 'ekuppādā nānānirodhāti.')),
 'SPV15_04': (A, P + ('416',), ('Ekuppādā ekanirodhāti', 'atthāro tiṭṭhatiyeva.')),
}
