from openfisca_core.entities import build_entity

Menage = build_entity(
    key="menage",
    plural="menages",
    label="Ménage",
    doc="Ménage : personnes vivant ensemble, qui supportent la TVA sur leurs achats.",
    roles=[
        {"key": "personne_de_reference", "plural": "personnes_de_reference", "label": "Personne de référence", "max": 1},
        {"key": "conjoint", "plural": "conjoints", "label": "Conjoint", "max": 1},
        {"key": "enfant", "plural": "enfants", "label": "Enfant"},
        {"key": "autre", "plural": "autres", "label": "Autre membre"},
    ],
)

Individu = build_entity(
    key="individu",
    plural="individus",
    label="Individu",
    doc=(
        "Individu : salarié (impôt sur les rémunérations, cotisations, allocations familiales) ou, dans un cas type, "
        "entreprise redevable de l'impôt sur les bénéfices."
    ),
    is_person=True,
)

entities = [Menage, Individu]
