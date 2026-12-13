"""Évaluation de l'agent Données : correct / inventé / manqué / faux.

Usage (depuis la racine du dépôt) :
    python -m evaluation.evaluer reserve
    python -m evaluation.evaluer reglage --sans-regles
    python -m evaluation.evaluer regression --modeles mistral:latest"""
import argparse

from fiches import config
from fiches import agents
from fiches.fiche import creer_fiche_vide
from .jeux import jeu_reglage, jeu_regression, jeu_reserve

MODELES_PAR_DEFAUT = ["llama3.1:latest", "mistral:latest"]


CHAMPS_EVALUES = ["quantite", "unite", "longueur_yards", "longueur_metres",
                  "type_tissu", "matiere", "couleurs", "prix_fcfa"]


def normaliser(valeur):
    if valeur is None:
        return None

    if isinstance(valeur, list):
        if len(valeur) == 0:
            return None
        resultat = []
        for element in valeur:
            resultat.append(str(element).lower().strip())
        resultat.sort()
        return resultat

    if isinstance(valeur, str):
        return valeur.lower().strip()

    return valeur


def simplifier_unite(valeur):
    # "litres" et "litre" comptent comme la même unité
    if isinstance(valeur, str) and len(valeur) > 2 and valeur.endswith("s"):
        return valeur[:-1]
    return valeur


def evaluer_modele(nom_modele, jeu):
    config.MODELE = nom_modele

    stats = {"correct": 0, "invente": 0, "manque": 0, "faux": 0, "total": 0}

    for message, attendu in jeu:
        print("  ... message :", message[:40])
        fiche = creer_fiche_vide()
        fiche = agents.agent_donnees_llm(message, fiche)

        for champ in CHAMPS_EVALUES:
            valeur_attendue = normaliser(attendu.get(champ))
            valeur_obtenue = normaliser(fiche[champ])
            if champ == "unite":
                valeur_attendue = simplifier_unite(valeur_attendue)
                valeur_obtenue = simplifier_unite(valeur_obtenue)
            stats["total"] = stats["total"] + 1

            if valeur_attendue == valeur_obtenue:
                stats["correct"] = stats["correct"] + 1
                continue

            if valeur_attendue is None:
                categorie = "invente"
            elif valeur_obtenue is None:
                categorie = "manque"
            else:
                categorie = "faux"

            stats[categorie] = stats[categorie] + 1
            print("  [" + categorie + "]", champ, "| attendu :",
                  valeur_attendue, "| obtenu :", valeur_obtenue,
                  "| brut LLM :", agents.DERNIER_BRUT.get(champ),
                  "| message :", message)

    return stats


def afficher_stats(stats):
    if stats["total"] == 0:
        print("Aucun message dans ce jeu.")
        print()
        return
    pourcentage = 100 * stats["correct"] / stats["total"]
    print("Correct :", stats["correct"], "/", stats["total"],
          "(" + str(round(pourcentage, 1)) + " %)")
    print("Inventés :", stats["invente"], "| Manqués :", stats["manque"],
          "| Faux :", stats["faux"])
    print()


JEUX = {
    "reglage": jeu_reglage,
    "regression": jeu_regression,
    "reserve": jeu_reserve,
}


def main():
    parser = argparse.ArgumentParser(description="Évalue l'agent Données.")
    parser.add_argument("jeu", choices=list(JEUX))
    parser.add_argument("--sans-regles", action="store_true",
                        help="désactive les règles après le LLM")
    parser.add_argument("--modeles", nargs="+", default=MODELES_PAR_DEFAUT)
    arguments = parser.parse_args()

    config.REGLES_ACTIVES = not arguments.sans_regles
    if config.REGLES_ACTIVES:
        etiquette = "AVEC règles"
    else:
        etiquette = "SANS règles"

    for nom in arguments.modeles:
        print("=== " + etiquette + " | " + nom + " | "
              + arguments.jeu + " ===")
        stats = evaluer_modele(nom, JEUX[arguments.jeu])
        afficher_stats(stats)


if __name__ == "__main__":
    main()
