"""Contrôle final : retire l'invraisemblable, rejette les descriptions
qui inventent un prix, des yards, des mètres ou oublient le produit."""

from .config import MATIERES_CONNUES, COULEURS_CONNUES, CATEGORIES


def verifier_fiche(fiche):
    problemes = []

    if fiche["matiere"] is not None:
        if fiche["matiere"].lower() not in MATIERES_CONNUES:
            problemes.append("matiere inconnue : " + str(fiche["matiere"]))
            fiche["matiere"] = None

    if fiche["couleurs"] is not None:
        couleurs_valides = []
        for couleur in fiche["couleurs"]:
            if couleur.lower() in COULEURS_CONNUES:
                couleurs_valides.append(couleur)
            else:
                problemes.append("couleur inconnue : " + str(couleur))
        fiche["couleurs"] = couleurs_valides

    if fiche["categorie"] is not None:
        if fiche["categorie"] not in CATEGORIES:
            problemes.append("categorie hors liste : " + str(fiche["categorie"]))
            fiche["categorie"] = None

    if fiche["description"] is not None:
        texte_minuscule = fiche["description"].lower()

        if fiche["prix_fcfa"] is None:
            if "fcfa" in texte_minuscule or "franc" in texte_minuscule:
                problemes.append("description mentionne un prix absent")
                fiche["description"] = None

        if fiche["description"] is not None:
            if fiche["longueur_yards"] is None and "yard" in texte_minuscule:
                problemes.append("description mentionne des yards absents")
                fiche["description"] = None

        if fiche["description"] is not None:
            if fiche["longueur_metres"] is None and "mètre" in texte_minuscule:
                problemes.append("description mentionne des mètres absents")
                fiche["description"] = None

        if fiche["description"] is not None and fiche["produit"] is not None:
            if fiche["produit"].lower() not in texte_minuscule:
                problemes.append("description ne cite pas le produit : "
                                 + str(fiche["produit"]))
                fiche["description"] = None

    return fiche, problemes
