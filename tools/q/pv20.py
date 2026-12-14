"""Quotations for the Parivāra's page 20 (Pañcavagga). See tools/add_sources_vin.py for the format.
MV_147_PV20 quotes the Mahāvagga's Uposathakkhandhaka, to which the commentary on §486 refers ("mahāva. 147")."""
A, M = 'vin02a4', 'vin02m4'
P = ('pv', 20)
Q = {
 'PV20_482_PV20': (M, P + ('482',), ('Cattāri kammāni. Apalokanakammaṃ,', 'sīmato vā parisato vā.')),
 'SPV20_01': (A, P + ('482',), [('Apalokanakammaṃ nāma sīmaṭṭhakasaṅghaṃ', 'tīhi anussāvanāhi kattabbaṃ kammaṃ.'), ('Tattha sīmāsammuti,', 'ñattidutiyakammavācaṃ sāvetvāva kātabbāni.')]),
 'PV20_485_PV20': (M, P + ('485',), ('Kathaṃ anussāvanato kammāni vipajjanti?', 'sāvanaṃ hāpeti, akāle vā sāveti')),
 'SPV20_02': (A, P + ('485',), [('Yopi ñattidutiyakamme', 'anussāvanaṃ hāpetiyeva.'), ('Sithilaṃ dhanitañca dīgharassaṃ,', 'dasadhā byañjanabuddhiyā pabhedo’’ti.'), ('Iti sithile kattabbe dhanitaṃ,', 'duruttaṃ karotīti vuccati.'), ('Imāni hi cha byañjanāni', 'kammaṃ na kopenti.')]),
 'PV20_486_PV20': (M, P + ('486',), ('Ekādasahi ākārehi sīmato kammāni vipajjanti – atikhuddakaṃ', 'sīmāya sīmaṃ ajjhottharati')),
 'SPV20_03': (A, P + ('486',), [('Sīmato vipattiyaṃ pana atikhuddakasīmā', 'tattha kataṃ kammaṃ kuppati.'), ('Nadiyā samudde jātassare sīmaṃ sammannatīti', 'vacanato asammatāva hoti.')]),
 'MV_147_PV20': ('vin02m2', 147, ('Sabbā, bhikkhave, nadī asīmā;', 'sabbo jātassaro asīmo.'), 'Mahāvagga, Uposathakkhandhaka §147'),
 'PV20_501_PV20': (M, P + ('501',), ('Navasaṅgahā – vatthusaṅgaho,', 'adhikaraṇasaṅgaho, samathasaṅgahoti.')),
 'SPV20_04': (A, P + ('501',), [('Yasmā pana dve āpattikkhandhā', 'vipattisaṅgaho veditabbo.'), ('Sabbāni ca sattasu nagaresu', 'nidānasaṅgaho veditabbo.')]),
}
