"""Impôt professionnel sur les rémunérations (IPR, ord.-loi n° 69/009, art. 84 et 89), puis IRPP sur les salaires
(loi n° 23/053, art. 118 et 119), retenu chaque mois par l'employeur."""

from openfisca_core.errors import ParameterNotFoundError
from openfisca_core.model_api import MONTH, Variable, max_, min_, where

from openfisca_dr_congo.entities import Individu

TEXTES = [
    "Ordonnance-loi n° 69/009 du 10 février 1969 relative aux impôts cédulaires sur les revenus, art. 84 et 89",
    "Ordonnance-loi n° 004/2012 du 21 septembre 2012, art. 84, 89 et 5",
    "Loi de finances n° 18/025 du 13 décembre 2018 (exercice 2019), art. 18 et 50",
    "Loi de finances n° 19/005 du 31 décembre 2019 (exercice 2020), art. 17, 18 et 62",
    "Loi n° 23/053 du 30 novembre 2023 (IRPP), art. 118, 119 et 153",
]


def _parametre(parameters, instant, *chemin):
    """Valeur d'un paramètre, ou None s'il n'est pas défini à cette date (valeur non établie)."""
    try:
        noeud = parameters(instant).impot_remunerations
        for nom in chemin:
            noeud = noeud[nom]
        return noeud
    except (ParameterNotFoundError, KeyError, AttributeError):
        return None


class remuneration_imposable(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Rémunération imposable du mois"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = """
        Saisie par l'utilisateur. Le guide ne dit pas si la cotisation de pension du travailleur est déduite de
        l'assiette : le modèle ne la déduit pas ; l'utilisateur saisit la rémunération imposable qu'il retient.
        """


class nombre_personnes_a_charge(Variable):
    value_type = int
    entity = Individu
    definition_period = MONTH
    label = "Nombre de personnes à charge au sens de l'art. 89 de l'ord.-loi n° 69/009"
    unit = "person"
    reference = TEXTES


class impot_remunerations_bareme(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Impôt sur les rémunérations au barème, mensuel"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = "Douzième du barème annuel appliqué à douze fois la rémunération imposable du mois."

    def formula_2013_01_01(individu, period, parameters):
        bareme = parameters(period.start).impot_remunerations.bareme
        revenu_annuel = 12 * max_(individu("remuneration_imposable", period), 0)
        return bareme.calc(revenu_annuel) / 12


class impot_remunerations_plafonne(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Impôt au barème, plafonné à 30 % de la rémunération imposable"
    unit = "currency-CDF"
    reference = TEXTES

    def formula_2013_01_01(individu, period, parameters):
        plafond = parameters(period.start).impot_remunerations.plafond
        revenu = max_(individu("remuneration_imposable", period), 0)
        return min_(individu("impot_remunerations_bareme", period), plafond * revenu)


class reduction_charges_famille(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Réduction de l'impôt sur les rémunérations pour charges de famille"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = """
        2 % de l'impôt par personne à charge, neuf au plus (art. 89). Lecture du modèle : la réduction porte sur
        l'impôt plafonné ; de 2013 à 2018, elle ne porte pas sur la part du revenu au-delà de la septième tranche (13 908 000 FC
        par an), soit sur min(impôt plafonné, barème appliqué au revenu annuel limité à ce seuil). Sous l'IRPP (2026),
        réduction non établie dans le guide : nulle.
        """

    def formula_2013_01_01(individu, period, parameters):
        taux = _parametre(parameters, period.start, "charges_famille", "taux_par_personne")
        nombre_maximum = _parametre(parameters, period.start, "charges_famille", "nombre_maximum")
        if taux is None or nombre_maximum is None:
            return individu.empty_array()
        nombre = min_(max_(individu("nombre_personnes_a_charge", period), 0), nombre_maximum)
        impot = individu("impot_remunerations_plafonne", period)
        seuil = _parametre(parameters, period.start, "charges_famille", "seuil_revenu_reduction")
        if seuil is not None:
            bareme = parameters(period.start).impot_remunerations.bareme
            revenu_annuel = 12 * max_(individu("remuneration_imposable", period), 0)
            impot = min_(impot, bareme.calc(min_(revenu_annuel, seuil)) / 12)
        return taux * nombre * impot


class impot_remunerations(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Impôt sur les rémunérations retenu dans le mois (IPR, puis IRPP sur les salaires)"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = """
        Impôt au barème, plafonné à 30 % de la rémunération imposable, diminué de la réduction pour charges de
        famille, et au moins égal à l'impôt minimal mensuel (1 500 FC de 2013 à 2019, 2 000 FC à partir de 2020,
        loi de finances n° 19/005, art. 17) lorsque la rémunération imposable est positive. Pas d'impôt avant 2013 (barèmes non établis).
        """

    def formula_2013_01_01(individu, period, parameters):
        impot = max_(
            individu("impot_remunerations_plafonne", period) - individu("reduction_charges_famille", period), 0
        )
        minimum = _parametre(parameters, period.start, "impot_minimum")
        if minimum is None:
            return impot
        revenu = individu("remuneration_imposable", period)
        return where(revenu > 0, max_(impot, minimum), impot)
