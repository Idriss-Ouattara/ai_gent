"""Règles déterministes appliquées après le LLM : conversions,
ancrage dans le message, correction du prix."""

from .config import (MATIERES_CONNUES, TYPES_TISSU_CONNUS,
                     UNITES_NON_PRIX, SUFFIXES_PRIX,
                     UNITES_MESURE, UNITES_METRES)


def convertir_entiers(fiche):
    # Le LLM peut répondre 12.0 ou "12" au lieu de 12.
    for cle in ["quantite", "longueur_yards", "longueur_metres",
                "prix_fcfa"]:
        valeur = fiche[cle]
        if isinstance(valeur, bool):
            fiche[cle] = None
        elif isinstance(valeur, float):
            if valeur == int(valeur):
                fiche[cle] = int(valeur)
            else:
                fiche[cle] = None
        elif isinstance(valeur, str):
            nettoye = valeur.replace(" ", "")
            if nettoye.isdigit():
                fiche[cle] = int(nettoye)
            else:
                fiche[cle] = None
    return fiche


def corriger_unite(fiche):
    # unite = seulement une unité de mesure (kg, litres...).
    # "pièce", "unité" (copiés de "la pièce", "l'unité") sont effacés.
    # Des mètres vont dans longueur_metres, jamais dans quantite/unite.
    if fiche["unite"] is None:
        return fiche

    unite = str(fiche["unite"]).lower().strip()

    if unite in UNITES_METRES:
        if fiche["longueur_metres"] is None:
            fiche["longueur_metres"] = fiche["quantite"]
        fiche["quantite"] = None
        fiche["unite"] = None
    elif unite not in UNITES_MESURE:
        fiche["unite"] = None

    return fiche


def chercher_type_tissu(texte):
    texte_minuscule = texte.lower()
    for nom in TYPES_TISSU_CONNUS:
        if nom in texte_minuscule:
            return nom
    return None


def normaliser_type_tissu(message, fiche):
    trouve = chercher_type_tissu(message)

    if trouve is not None:
        fiche["type_tissu"] = trouve
    elif fiche["type_tissu"] is not None:
        valeur = str(fiche["type_tissu"]).lower()
        if valeur not in message.lower() or valeur not in TYPES_TISSU_CONNUS:
            fiche["type_tissu"] = None

    return fiche


def extraire_nombres(texte):
    nombres = []
    courant = ""
    for caractere in texte:
        if caractere.isdigit():
            courant = courant + caractere
        else:
            if courant != "":
                nombres.append(courant)
                courant = ""
    if courant != "":
        nombres.append(courant)
    return nombres


def verifier_ancrage(message, fiche):
    texte = message.lower()
    nombres = extraire_nombres(texte)
    mots = texte.split()

    if fiche["quantite"] is not None:
        valeur = str(fiche["quantite"])
        ancree = False
        if valeur in nombres:
            ancree = True
        if valeur == "1" and ("un" in mots or "une" in mots):
            ancree = True
        if not ancree:
            fiche["quantite"] = None

    if fiche["unite"] is not None:
        if str(fiche["unite"]).lower() not in texte:
            fiche["unite"] = None

    if fiche["matiere"] is not None:
        matiere = str(fiche["matiere"]).lower()
        if matiere not in texte or matiere not in MATIERES_CONNUES:
            fiche["matiere"] = None

    return fiche


def lire_nombre(token):
    token = token.replace(".", "").replace(",", "")
    if token.isdigit():
        return int(token)
    return None


def extraire_prix(message):
    mots = []
    for brut in message.lower().split():
        mots.append(brut.strip(",;:!?()\"'."))

    candidats = []
    i = 0
    while i < len(mots):
        mot = mots[i]
        suivant = ""
        if i + 1 < len(mots):
            suivant = mots[i + 1]

        if len(mot) > 1 and mot.endswith("k"):
            base = lire_nombre(mot[:-1])
            if base is not None:
                candidats.append(base * 1000)
                i = i + 1
                continue

        # prix collé à son suffixe : 4500f, 120000fcfa
        suffixe_trouve = False
        for suffixe in SUFFIXES_PRIX:
            if len(mot) > len(suffixe) and mot.endswith(suffixe):
                base = lire_nombre(mot[:-len(suffixe)])
                if base is not None:
                    candidats.append(base)
                    suffixe_trouve = True
                    break
        if suffixe_trouve:
            i = i + 1
            continue

        nombre = lire_nombre(mot)
        if nombre is not None:
            if suivant == "mille":
                total = nombre * 1000
                if i + 2 < len(mots):
                    reste = lire_nombre(mots[i + 2])
                    if reste is not None and reste < 1000:
                        total = total + reste
                        i = i + 1
                candidats.append(total)
                i = i + 2
                continue

            if nombre < 1000 and len(suivant) == 3 and suivant.isdigit():
                candidats.append(nombre * 1000 + int(suivant))
                i = i + 2
                continue

            if nombre >= 1000 and suivant not in UNITES_NON_PRIX:
                candidats.append(nombre)

        i = i + 1

    if len(candidats) == 1:
        return candidats[0]
    return None


def corriger_prix(message, fiche):
    prix_regle = extraire_prix(message)
    # Un nombre trouvé par la règle qui est en fait la quantité
    # (2000 bouteilles) n'est pas le prix : on garde alors l'avis du LLM.
    if prix_regle is not None and prix_regle == fiche["quantite"]:
        prix_regle = None
    if prix_regle is not None:
        fiche["prix_fcfa"] = prix_regle
    elif fiche["prix_fcfa"] is not None:
        # Aucun prix trouvé par la règle : on efface un prix du LLM
        # que rien dans le message ne soutient.
        nombres = extraire_nombres(message.lower())
        prix = fiche["prix_fcfa"]
        soutenu = False
        if str(prix) in nombres:
            soutenu = True
        if prix % 1000 == 0 and str(prix // 1000) in nombres:
            soutenu = True
        if prix == fiche["quantite"]:
            soutenu = False
        if not soutenu:
            fiche["prix_fcfa"] = None
    return fiche
