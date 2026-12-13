"""Les trois agents à base de LLM : Données, Classifieur, Marketing."""
import json

from . import config
from . import llm
from .config import CATEGORIES, SENS_CHAMPS
from .regles import (convertir_entiers, corriger_unite,
                     normaliser_type_tissu, verifier_ancrage,
                     corriger_prix)

# Dernière réponse brute du LLM (avant les règles), pour le débogage
DERNIER_BRUT = {}


def agent_donnees_llm(message, fiche):
    prompt = (
        "Tu extrais les informations d'un message de vendeur. "
        "Réponds uniquement en JSON avec ces clés :\n"
        "- produit : ce que le vendeur vend, avec ses mots, "
        "par exemple pagnes, téléphones Samsung, sacs de riz\n"
        "- quantite : la quantité à vendre, en nombre entier. "
        "C'est un nombre de pièces (12 sacs, 40 ordinateurs) ou, "
        "si le vendeur donne un poids ou un volume, ce nombre "
        "(200 kg donne 200). Des mètres de tissu ne vont jamais "
        "dans quantite\n"
        "- unite : seulement si la quantité est un poids ou un "
        "volume (kg, litres, tonnes), l'unité écrite par le vendeur. "
        "Pour un nombre de pièces, mets null\n"
        "- longueur_yards : longueur d'une pièce en yards (entier)\n"
        "- longueur_metres : longueur totale de tissu en mètres, "
        "seulement si le vendeur parle de mètres (entier)\n"
        "- type_tissu : le nom commercial du tissu, par exemple wax, "
        "wax hollandais, bazin riche, bogolan\n"
        "- matiere : la matière du tissu, par exemple coton, soie, "
        "polyester. Ce n'est PAS le nom du produit (pagne, wax)\n"
        "- couleurs : liste des noms de couleurs uniquement "
        "(rouge, bleu, jaune...). Un mot comme riche ou hollandais "
        "n'est pas une couleur\n"
        "- prix_fcfa : prix unitaire en FCFA (entier), "
        "par pièce, par kilo ou par litre\n\n"
        "Si une information n'est pas écrite dans le message, mets null. "
        "N'invente rien.\n\n"
        "Exemple 1 : message 'dispo 5 pagnes, 3 mille la pièce' "
        "donne {\"produit\": \"pagnes\", \"quantite\": 5, \"unite\": null, "
        "\"longueur_yards\": null, \"longueur_metres\": null, "
        "\"type_tissu\": null, \"matiere\": null, \"couleurs\": null, "
        "\"prix_fcfa\": 3000}\n"
        "Exemple 2 : message 'je vends 80 kg de mil a 400 f le kilo' "
        "donne {\"produit\": \"mil\", \"quantite\": 80, \"unite\": \"kg\", "
        "\"longueur_yards\": null, \"longueur_metres\": null, "
        "\"type_tissu\": null, \"matiere\": null, \"couleurs\": null, "
        "\"prix_fcfa\": 400}\n\n"
        "Message : " + message
    )

    global DERNIER_BRUT

    texte = llm.appeler_ollama(prompt)
    extrait = json.loads(texte)
    DERNIER_BRUT = dict(extrait)

    champs_llm = ["produit", "quantite", "unite", "longueur_yards",
                  "longueur_metres", "type_tissu", "matiere", "couleurs",
                  "prix_fcfa"]
    for cle in champs_llm:
        if cle in extrait:
            fiche[cle] = extrait[cle]

    fiche = convertir_entiers(fiche)

    if config.REGLES_ACTIVES:
        fiche = corriger_unite(fiche)
        fiche = normaliser_type_tissu(message, fiche)
        fiche = verifier_ancrage(message, fiche)
        fiche = corriger_prix(message, fiche)

    return fiche


def agent_classifieur(message, fiche):
    liste_categories = ""
    for categorie in CATEGORIES:
        liste_categories = liste_categories + "- " + categorie + "\n"

    prompt = (
        "Tu ranges un produit dans UNE catégorie du catalogue. "
        "Tu dois choisir exactement l'une de ces catégories, "
        "recopiée telle quelle :\n"
        + liste_categories +
        "\nSi le produit ne correspond à aucun tissu, choisis "
        "Hors catégorie.\n"
        "Réponds uniquement en JSON : {\"categorie\": \"...\"}\n\n"
        "Message du vendeur : " + message + "\n"
        "Type de tissu déjà identifié : " + str(fiche["type_tissu"]) + "\n"
        "Matière déjà identifiée : " + str(fiche["matiere"])
    )

    texte = llm.appeler_ollama(prompt)
    reponse = json.loads(texte)

    if "categorie" in reponse:
        fiche["categorie"] = reponse["categorie"]

    return fiche


def agent_marketing(fiche):
    champs_exclus = ["categorie", "description"]

    faits = {}
    explications = ""
    for cle in fiche:
        if fiche[cle] is not None and cle not in champs_exclus:
            faits[cle] = fiche[cle]
            if cle in SENS_CHAMPS:
                explications = explications + "- " + SENS_CHAMPS[cle] + "\n"

    contexte = ""
    if fiche["categorie"] is not None:
        if "Tissus" in fiche["categorie"]:
            contexte = ("Contexte : le produit est un tissu (textile), "
                        "pas un autre objet.\n")

    prompt = (
        "Tu rédiges une courte annonce de vente (2 phrases maximum, "
        "en français) à partir des faits ci-dessous uniquement.\n"
        + contexte +
        "Sens des champs présents :\n"
        + explications +
        "N'ajoute aucune information absente des faits : pas de "
        "qualité, pas de livraison, pas de longueur, pas de prix si "
        "ils ne sont pas donnés. Réponds uniquement en JSON : "
        "{\"description\": \"...\"}\n\n"
        "Faits : " + json.dumps(faits, ensure_ascii=False)
    )

    texte = llm.appeler_ollama(prompt)
    reponse = json.loads(texte)

    if "description" in reponse:
        fiche["description"] = reponse["description"]

    return fiche
