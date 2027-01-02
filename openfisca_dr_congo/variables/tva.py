"""TVA supportée par les ménages sur leurs achats (ordonnance-loi n° 10/001 du 20 août 2010, art. 35)."""

from openfisca_core.errors import ParameterNotFoundError
from openfisca_core.model_api import MONTH, Variable

from openfisca_dr_congo.entities import Menage

TEXTES = [
    "Ordonnance-loi n° 10/001 du 20 août 2010 portant institution de la taxe sur la valeur ajoutée, art. 35",
    "Loi de finances n° 21/029 du 31 décembre 2021 pour l'exercice 2022, art. 16",
    "Loi de finances n° 22/071 du 28 décembre 2022 pour l'exercice 2023 (art. 35 de l'ord.-loi n° 10/001)",
    "Loi de finances n° 25/060 du 29 décembre 2025 pour l'exercice 2026, art. 46 et 88",
    "Loi de finances rectificative n° 26/032 du 7 août 2026 pour l'exercice 2026, art. 13 et 51",
]
DOCUMENTATION = """
    Dépenses saisies TTC, comme dans les enquêtes auprès des ménages ; la taxe qu'elles contiennent est
    dépense x taux / (1 + taux). L'utilisateur classe ses achats : taux normal, taux réduit (produits de première
    nécessité de l'art. 35, à partir de 2022), taux réduit de 5 % (billets d'avion du trafic national, à partir de
    2026), taux réduit de 1 % (produits agricoles bruts, puis huiles de palme raffinées sur place au 7 août 2026),
    taux zéro ; les achats exonérés, ceux dont la perception est suspendue
    par décret et ceux faits auprès de vendeurs non assujettis ne portent pas de TVA et ne sont pas saisis ici.
    Avant 2022 (taux unique), les achats saisis au taux réduit ne portent pas de TVA dans le modèle : les saisir au
    taux normal ; avant 2026, les billets d'avion du trafic national se saisissent au taux réduit (8 %). La base
    comprenant les droits d'accises (loi de finances rectificative n° 26/032, art. 12) n'est pas modélisée : les
    dépenses saisies sont des prix payés. Pas de TVA avant le 1er janvier 2012 (ICA non modélisé).
    """


def _taux(period, parameters, nom):
    try:
        return parameters(period.start).tva[nom]
    except ParameterNotFoundError:  # avant 2012 (TVA), 2022 (taux réduit) ou 2026 (taux de 5 % et 1 %)
        return 0


class depenses_tva_taux_normal(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "Achats soumis au taux normal de TVA, TTC"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION


class depenses_tva_taux_reduit(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "Achats soumis au taux réduit de TVA, TTC"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION


class depenses_tva_taux_reduit_5(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "Achats soumis au taux réduit de 5 % de TVA (billets d'avion du trafic national), TTC"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION


class depenses_tva_taux_reduit_1(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "Achats soumis au taux réduit de 1 % de TVA hors liste de première nécessité, TTC"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION


class depenses_tva_taux_zero(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "Achats soumis au taux zéro de TVA"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION


class tva_taux_normal(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "TVA contenue dans les achats au taux normal"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION

    def formula(menage, period, parameters):
        taux = _taux(period, parameters, "taux_normal")
        return menage("depenses_tva_taux_normal", period) * taux / (1 + taux)


class tva_taux_reduit(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "TVA contenue dans les achats au taux réduit"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION

    def formula(menage, period, parameters):
        taux = _taux(period, parameters, "taux_reduit")
        return menage("depenses_tva_taux_reduit", period) * taux / (1 + taux)


class tva_taux_reduit_5(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "TVA contenue dans les achats au taux réduit de 5 %"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION

    def formula(menage, period, parameters):
        taux = _taux(period, parameters, "taux_reduit_5")
        return menage("depenses_tva_taux_reduit_5", period) * taux / (1 + taux)


class tva_taux_reduit_1(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "TVA contenue dans les achats au taux réduit de 1 % hors liste de première nécessité"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION

    def formula(menage, period, parameters):
        taux = _taux(period, parameters, "taux_reduit_1")
        return menage("depenses_tva_taux_reduit_1", period) * taux / (1 + taux)


class tva_taux_zero(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "TVA contenue dans les achats au taux zéro"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION

    def formula(menage, period, parameters):
        taux = _taux(period, parameters, "taux_zero")
        return menage("depenses_tva_taux_zero", period) * taux / (1 + taux)


class tva(Variable):
    value_type = float
    entity = Menage
    definition_period = MONTH
    label = "TVA supportée par le ménage sur ses achats"
    unit = "currency-CDF"
    reference = TEXTES
    documentation = DOCUMENTATION

    def formula(menage, period):
        return (
            menage("tva_taux_normal", period)
            + menage("tva_taux_reduit", period)
            + menage("tva_taux_reduit_5", period)
            + menage("tva_taux_reduit_1", period)
            + menage("tva_taux_zero", period)
        )
