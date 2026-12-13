"""Configuration : listes fermées du catalogue et réglages globaux."""

# Réglages modifiables à l'exécution (lus via config.MODELE, etc.)
MODELE = "llama3.1:latest"
REGLES_ACTIVES = True

# Listes fermées
MATIERES_CONNUES = ["coton", "soie", "polyester", "lin", "laine"]
COULEURS_CONNUES = ["rouge", "bleu", "jaune", "vert", "noir", "blanc",
                    "orange", "rose", "violet", "marron", "gris"]
CATEGORIES = [
    "Mode > Tissus > Wax",
    "Mode > Tissus > Bazin",
    "Mode > Tissus > Bogolan",
    "Mode > Tissus > Autres tissus",
    "Hors catégorie",
]
TYPES_TISSU_CONNUS = ["wax hollandais", "bazin riche", "bogolan",
                      "wax", "bazin"]
UNITES_NON_PRIX = ["pieces", "pièces", "piece", "pièce", "metres",
                   "mètres", "yards", "pagnes", "pcs"]
SUFFIXES_PRIX = ["fcfa", "f"]
UNITES_MESURE = ["kg", "kilo", "kilos", "g", "tonne", "tonnes",
                 "litre", "litres", "l"]
UNITES_METRES = ["m", "metre", "metres", "mètre", "mètres"]

SENS_CHAMPS = {
    "produit": "produit : ce qui est vendu",
    "type_tissu": "type_tissu : le nom commercial du tissu",
    "matiere": "matiere : la matière du tissu",
    "couleurs": "couleurs : les couleurs disponibles",
    "quantite": "quantite : la quantité en vente (un nombre de pièces, "
                "ou un nombre d'unités de mesure si 'unite' est donnée)",
    "unite": "unite : l'unité de mesure de la quantité (kg, litres...)",
    "longueur_yards": "longueur_yards : la longueur de CHAQUE pièce, "
                      "en yards",
    "longueur_metres": "longueur_metres : la longueur totale de tissu, "
                       "en mètres",
    "prix_fcfa": "prix_fcfa : le prix unitaire en FCFA",
}
