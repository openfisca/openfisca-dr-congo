"""Impôt sur les bénéfices et profits (IBP, ord.-loi n° 69/009, art. 83), puis impôt sur les sociétés (IS, loi
n° 23/053, art. 56 et 57)."""

from openfisca_core.errors import ParameterNotFoundError
from openfisca_core.model_api import YEAR, Variable, max_

from openfisca_dr_congo.entities import Individu

TEXTES = [
    "Ordonnance-loi n° 69/009 du 10 février 1969, art. 83",
    "Ordonnance-loi n° 004/2012 du 21 septembre 2012, art. 83 et 5",
    "Loi n° 23/053 du 30 novembre 2023, art. 56, 57 et 153",
]


class benefice_imposable_societe(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = "Bénéfice imposable de l'exercice d'une société (négatif en cas de déficit)"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = "Dans un cas type, l'individu représente la société redevable (régime de droit commun)."


class chiffre_affaires_societe(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = "Chiffre d'affaires déclaré de l'exercice d'une société"
    unit = "currency-CDF"
    reference = TEXTES


class impot_benefices_societe(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = "Impôt sur les bénéfices des sociétés (IBP, puis IS)"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = """
        Taux x bénéfice imposable positif ; à partir de 2026, au moins 1 % du chiffre d'affaires déclaré (art. 57).
        Pas de valeur avant l'exercice 2013 (taux non établis) ; passage de 35 % à 30 % au 1er janvier 2019
        (loi de finances n° 18/025, art. 17).
        """

    def formula_2013_01_01(individu, period, parameters):
        taux = parameters(period.start).impot_benefices.taux
        impot = taux * max_(individu("benefice_imposable_societe", period), 0)
        try:
            minimum = parameters(period.start).impot_benefices.minimum_chiffre_affaires
        except ParameterNotFoundError:  # pas de minimum établi avant 2026
            return impot
        return max_(impot, minimum * max_(individu("chiffre_affaires_societe", period), 0))
