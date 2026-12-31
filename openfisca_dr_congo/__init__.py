"""Modèle OpenFisca de la République démocratique du Congo. Chaque valeur de paramètre cite le texte qui la fixe,
avec sa référence au Journal officiel, telle qu'établie dans le guide des politiques publiques de la RDC."""

import os

from openfisca_core.taxbenefitsystems import TaxBenefitSystem

from openfisca_dr_congo import entities

COUNTRY_DIR = os.path.dirname(os.path.abspath(__file__))


class CountryTaxBenefitSystem(TaxBenefitSystem):
    def __init__(self):
        super().__init__(entities.entities)
        self.add_variables_from_directory(os.path.join(COUNTRY_DIR, "variables"))
        self.load_parameters(os.path.join(COUNTRY_DIR, "parameters"))
