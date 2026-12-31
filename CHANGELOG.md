# Changelog

## 0.1.0

* Squelette : entités (menage, individu), arbre des paramètres, unités (franc congolais, currency-CDF), CI sur le
  modèle d'openfisca-ethiopia, validation YAML des paramètres.
* TVA (ordonnance-loi n° 10/001 ; lois de finances n° 21/029 et 22/071) : taux normal, réduit et zéro ; variables
  depenses_tva_taux_normal, depenses_tva_taux_reduit, depenses_tva_taux_zero, tva_taux_*, tva.
* Impôt sur les rémunérations (ord.-loi n° 69/009, art. 84 et 89 ; ord.-loi n° 004/2012 ; loi n° 23/053,
  art. 118) : barèmes de 2013, 2020 (date non établie) et 2026, plafond de 30 %, réduction pour charges de
  famille, impôt minimal mensuel ; variables remuneration_imposable, nombre_personnes_a_charge,
  impot_remunerations_bareme, impot_remunerations_plafonne, reduction_charges_famille, impot_remunerations.
* Impôt sur les bénéfices des sociétés (ord.-loi n° 004/2012, art. 83 ; loi n° 23/053, art. 56 et 57) : variables
  benefice_imposable_societe, chiffre_affaires_societe, impot_benefices_societe.
* Cotisations du régime général (ordonnances de 1992, décret n° 18/041) : variables remuneration_brute,
  soumis_allocations_familiales, cotisation_pensions_salarie, cotisation_pensions_employeur,
  cotisation_risques_professionnels, cotisation_prestations_familles, cotisations_employeur.
* Allocation familiale de la CNSS (arrêté n° 137 du 8 novembre 2018) : variables
  nombre_enfants_beneficiaires_cnss, allocations_familiales_cnss.
* Tests calculés à la main.
