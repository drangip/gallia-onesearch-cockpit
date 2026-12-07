import json
def w(name, cols, rows):
    json.dump([dict(zip(cols, r)) for r in rows], open(name, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

w("poids_top5000.json", ["indicator","priority","all","note"], [
 ["Keywords", 5137, 837341, ""],
 ["Searches", 3106840, 1237062520, "includes 1.095B searches with no topic"],
 ["Searches (excl. unclassified)", 3106840, 141868190, "Brand + Grossesse + Après naissance topics"],
 ["Impressions", 2420940, 7600000, "All total rounded (4.9M SEO + 2.7M SEA)"],
 ["Clicks", 61730, 181568, ""],
 ["SEO clicks", 38483, 69021, ""],
 ["SEA clicks", 23247, 112547, ""],
 ["SEA cost (€)", 7210.12, 52907.11, ""],
 ["SEO value (€)", 11935.60, 32446.01, ""],
])
w("kpis_leviers.json", ["levier","impressions","impressions_var","clics","clics_var","ctr","ctr_var","searches","searches_var","euros_label","euros","euros_var","coverage","coverage_var_pts","impr_coverage_var"], [
 ["One Search", 2420940, -13.8, 61730, -10.3, 2.55, 4.1, 3106840, -10.0, "CPC (€)", 0.31, -30.5, 1.99, 0.0, -4.2],
 ["SEO", 2078300, 16.8, 38483, 10.0, 1.85, -5.8, 3106840, -10.0, "Valorisation SEO (€)", 11935.60, -23.6, 1.24, 0.2, 29.8],
 ["SEA", 342640, -66.7, 23247, -31.3, 6.78, 106.3, 3106840, -10.0, "Coût (€)", 7210.12, -52.2, 0.75, -0.2, -63.0],
])
w("territoires.json", ["territoire","mots_cles","searches","searches_var","clics","clics_var","clics_sea","clics_sea_var","clics_seo","clics_seo_var","coverage_var_pts","impressions","impr_sea","impr_seo","impr_coverage_var_pts"], [
 ["Grossesse", 3471, 2044390, -14.3, 20634, -6.3, 9994, 17.4, 10640, -21.2, 0.1, 1090868, 52178, 1038690, 11.2],
 ["Brand", 298, 321860, 11.4, 26251, -24.8, 0, -100.0, 26251, 40.7, -3.9, 821520, 0, 821520, -189.7],
 ["Allaitement", 527, 337370, -1.1, 4497, 82.0, 4210, 162.1, 287, -66.8, 0.6, 125758, 62797, 62961, 11.4],
 ["Troubles digestifs de bébé", 556, 251200, -6.1, 6442, 11.9, 5367, 31.9, 1075, -36.4, 0.4, 119208, 44722, 74486, -0.7],
 ["Lait infantile", 285, 152020, -9.9, 3906, 6.5, 3676, 8.5, 230, -17.3, 0.4, 263586, 182943, 80643, -4.9],
])
w("topics_top_vs_all.json", ["topic","searches_top5000","clics_top5000","searches_all","clics_all"], [
 ["Brand", 321860, 26251, 1060760, 30642],
 ["Grossesse", 2044390, 20634, 79651180, 55607],
 ["Après naissance", 740590, 14845, 61156250, 78496],
 ["Non classé", 0, 0, 1095194330, 16823],
])
w("clics_mensuels.json", ["mois","perimetre","clics","clics_sea","clics_seo"], [
 ["2026-07","Top 5000",23512,9546,13966],["2026-08","Top 5000",18967,7017,11950],["2026-09","Top 5000",19251,6684,12567],
 ["2026-07","All",75764,48887,26877],["2026-08","All",55929,34758,21171],["2026-09","All",49875,28902,20973],
])
w("sous_categories.json", ["sous_categorie","searches","clics","clics_sea","clics_seo","impressions","impr_sea","impr_seo"], [
 ["Brand",321860,26251,0,26251,821520,0,821520],
 ["Calendrier de grossesse",767010,10836,9819,1017,359533,46014,313519],
 ["Grossesse par mois",291990,1799,169,1630,308488,5525,302963],
 ["Grossesse par semaine",399050,6683,5,6678,308059,477,307582],
 ["Maux/Symptômes de grossesse",586340,1316,1,1315,114788,162,114626],
 ["Lait bébé (questions générales)",29540,866,837,29,77497,54521,22976],
 ["Lait de croissance/3e âge",30100,428,410,18,55249,44288,10961],
 ["Quantité de lait",35860,1354,1228,126,43779,13928,29851],
 ["Questions sur l'allaitement",108520,593,550,43,36529,16183,20346],
 ["Selles de bébé",1040,665,302,363,33696,3779,29917],
 ["Coliques",99660,3658,3655,3,29226,25762,3464],
 ["Lait en poudre",15370,396,378,18,27826,22849,4977],
 ["Allaitement mixte",27640,839,806,33,22751,10208,12543],
 ["Constipation",52810,884,775,109,19237,6388,12849],
 ["Montée de lait",29050,480,431,49,17693,9823,7870],
 ["Diarrhée",26840,None,None,None,15175,1694,13481],
 ["Arrêt de l'allaitement/Sevrage",17680,992,970,22,13580,7945,5635],
 ["Lait 1er âge",7710,None,None,None,11674,6930,4744],
 ["Ballonnements et gaz",8650,570,175,395,10725,1769,8956],
 ["Durée/fréquence/âge de l'enfant",6540,306,267,39,10583,4131,6452],
 ["Lait relais",4490,None,None,None,9329,8230,1099],
 ["Lait bio bébé",5040,None,None,None,8668,7017,1651],
 ["Lait AR",8130,None,None,None,8624,8516,108],
 ["Baisse/stimulation de la lactation",19240,762,700,62,8545,6287,2258],
 ["Difficultés liées à l'allaitement",95380,None,None,None,8268,3415,4853],
])
