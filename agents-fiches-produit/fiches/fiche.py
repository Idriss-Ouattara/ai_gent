"""La fiche produit : dictionnaire dont les champs absents restent None."""


def creer_fiche_vide():
    fiche = {
        "produit": None,
        "categorie": None,
        "type_tissu": None,
        "quantite": None,
        "unite": None,
        "longueur_yards": None,
        "longueur_metres": None,
        "matiere": None,
        "couleurs": None,
        "prix_fcfa": None,
        "description": None,
    }
    return fiche
