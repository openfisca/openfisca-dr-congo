"""Cotisations du régime général de sécurité sociale (INSS, puis CNSS) : ordonnances n° 92-087, 92-088 et 92-089
du 20 août 1992, loi n° 16/009 du 15 juillet 2016, décret n° 18/041 du 24 novembre 2018."""

from openfisca_core.model_api import MONTH, Variable, max_

from openfisca_dr_congo.entities import Individu

TEXTES = [
    "Ordonnance n° 92-087 du 20 août 1992 (déplafonnement), art. 1er",
    "Ordonnance n° 92-088 du 20 août 1992, art. 1er et 2",
    "Ordonnance-loi n° 92-089 du 20 août 1992, art. 1er",
    "Loi n° 16/009 du 15 juillet 2016, art. 13 à 18",
    "Décret n° 18/041 du 24 novembre 2018, art. 2 à 5, 8 et 10",
]


def _assiette(individu, period):
    """Rémunération brute entière, sans plafond ; plancher du SMIG (décret n° 18/041, art. 8) non modélisé."""
    return max_(individu("remuneration_brute", period), 0)


class remuneration_brute(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Rémunération brute du mois soumise à cotisation"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = """
        Ensemble de la rémunération, sans plafond. L'assiette ne peut être inférieure au SMIG (décret n° 18/041,
        art. 8) : plancher non modélisé, le guide ne donnant pas de SMIG mensuel ; l'utilisateur saisit au moins le SMIG.
        """


class soumis_allocations_familiales(Variable):
    value_type = bool
    default_value = True
    entity = Individu
    definition_period = MONTH
    label = "Employeur redevable de la cotisation d'allocations familiales (champ incertain avant 2019)"
    reference = TEXTES
    documentation = """
        Avant 2019, le taux de 4 % n'est dû que par les employeurs du régime de compensation (1992), puis dans tout
        le pays (arrêté n° 049 du 10 décembre 2012) ou dans l'ex-Katanga (décret n° 18/041, art. 10) : champ non
        établi, laissé à l'utilisateur. À partir de 2019, dû dans tout le pays.
        """


class cotisation_pensions_salarie(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Cotisation de pension à la charge du travailleur"
    unit = "currency-CDF"
    reference = TEXTES

    def formula_1992_08_20(individu, period, parameters):
        return parameters(period.start).cotisations_sociales.taux.pensions_salarie * _assiette(individu, period)


class cotisation_pensions_employeur(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Cotisation de pension à la charge de l'employeur"
    unit = "currency-CDF"
    reference = TEXTES

    def formula_1992_08_20(individu, period, parameters):
        return parameters(period.start).cotisations_sociales.taux.pensions_employeur * _assiette(individu, period)


class cotisation_risques_professionnels(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Cotisation de risques professionnels (employeur)"
    unit = "currency-CDF"
    reference = TEXTES

    def formula_1992_08_20(individu, period, parameters):
        return parameters(period.start).cotisations_sociales.taux.risques_professionnels * _assiette(individu, period)


class cotisation_prestations_familles(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Cotisation d'allocations familiales, puis de prestations aux familles (employeur)"
    unit = "currency-CDF"
    reference = TEXTES

    def formula_1992_08_20(individu, period, parameters):
        taux = parameters(period.start).cotisations_sociales.taux.prestations_familles
        return individu("soumis_allocations_familiales", period) * taux * _assiette(individu, period)

    def formula_2019_01_01(individu, period, parameters):
        return parameters(period.start).cotisations_sociales.taux.prestations_familles * _assiette(individu, period)


class cotisations_employeur(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = "Cotisations sociales à la charge de l'employeur"
    unit = "currency-CDF"
    reference = TEXTES

    def formula(individu, period):
        return (
            individu("cotisation_pensions_employeur", period)
            + individu("cotisation_risques_professionnels", period)
            + individu("cotisation_prestations_familles", period)
        )
