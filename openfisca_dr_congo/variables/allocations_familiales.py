"""Allocations familiales de la CNSS (loi n° 16/009 du 15 juillet 2016 ; arrêté ministériel n° 137 du
8 novembre 2018)."""

from openfisca_core.model_api import MONTH, Variable, max_

from openfisca_dr_congo.entities import Individu

TEXTES = [
    "Loi n° 16/009 du 15 juillet 2016, art. 34, 35, 50, 53, 54 et 56",
    "Arrêté ministériel n° 137/CAB/MINETAT/MTEPS/01/2018 du 8 novembre 2018, art. 3, 4 et 10",
]


class nombre_enfants_beneficiaires_cnss(Variable):
    value_type = int
    entity = Individu
    definition_period = MONTH
    label = "Nombre d'enfants ouvrant droit à l'allocation familiale de la CNSS"
    unit = "person"
    reference = TEXTES
    documentation = """
        Enfants à charge de l'assuré, sans limite de nombre, jusqu'à 25 ans au plus ; l'assuré justifie de trois mois
        consécutifs d'activité (loi n° 16/009). Conditions vérifiées par l'utilisateur.
        """


class allocations_familiales_cnss(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Allocation familiale de la CNSS due pour le mois"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = """
        8 100 FC par enfant bénéficiaire et par mois à partir du 1er janvier 2019, payés chaque trimestre à terme
        échu (montant rattaché au mois au titre duquel il est dû). Rien avant 2019 (montant non établi).
        """

    def formula_2019_01_01(individu, period, parameters):
        montant = parameters(period.start).allocations_familiales.montant_cnss
        return montant * max_(individu("nombre_enfants_beneficiaires_cnss", period), 0)
