# OpenFisca DR Congo

Modèle OpenFisca du système socio-fiscal de la République démocratique du Congo (palier minimal, cas types).

La version 0.1 couvre :

* la **TVA** supportée par les ménages sur leurs achats, saisis TTC et classés par l'utilisateur : taux normal de
  16 % (ordonnance-loi n° 10/001, à partir du 1er janvier 2012), taux réduit de 8 % (lois de finances pour 2022 et
  2023), taux zéro ;
* l'**impôt sur les rémunérations**, mensuel : barème annuel à dix tranches de l'ordonnance-loi n° 004/2012 (exercice
  2013), barème à quatre tranches 3/15/30/40 % du Code des impôts de 2023 (date retenue : 1er janvier 2020, non
  établie entre 2019 et 2020), IRPP de la loi n° 23/053 (art. 118, 1er janvier 2026) ; plafond de 30 % du revenu
  imposable, réduction de 2 % par personne à charge (neuf au plus), impôt minimal mensuel ;
* l'**impôt sur les bénéfices des sociétés**, annuel : IBP à 35 % (exercice 2013), 30 % (date retenue :
  1er janvier 2019, non établie), IS à 30 % avec un minimum de 1 % du chiffre d'affaires (2026) ;
* les **cotisations du régime général** (INSS, puis CNSS), mensuelles : pensions, risques professionnels,
  allocations familiales / prestations aux familles, sur la rémunération brute sans plafond (depuis le
  20 août 1992) ;
* l'**allocation familiale de la CNSS** : 8 100 FC par enfant et par mois (1er janvier 2019).

Chaque valeur de paramètre cite le texte qui la fixe, son article et sa référence au *Journal officiel*, tels
qu'établis dans le [guide des politiques publiques de la RDC](https://public-policy-guides.github.io/dr-congo/fr/)
(fiches `dispositifs/*.yml`). Une valeur dont l'étape n'est pas établie dans le guide (statut « annonce ») le dit
dans sa référence.

Non modélisés : ICA (avant 2012), listes de biens par taux de TVA et suspensions de perception, barèmes de l'IPR
avant 2013 et ordonnance-loi n° 13/008, taux proportionnel de 3 % sur les primes des agents de l'État (art. 84 bis),
réduction pour charges de famille et impôt minimal sous l'IRPP (non établis), revenus non salariaux de l'IRPP,
IBP avant 2013, taux de 14 % des prestataires non établis, régime des petites entreprises, plancher SMIG de
l'assiette des cotisations, allocations prénatales et allocations familiales minima dues par l'employeur.

## Installation et tests

```sh
uv sync --extra dev
uv run openfisca test --country-package openfisca_dr_congo tests
```

## Licence

AGPL-3.0.
