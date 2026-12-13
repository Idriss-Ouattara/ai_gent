"""Orchestrateur : enchaîne les agents, pose les questions manquantes."""

from .fiche import creer_fiche_vide
from .agents import agent_donnees_llm, agent_classifieur, agent_marketing
from .controle import verifier_fiche


def trouver_manques(fiche):
    questions = []

    if fiche["produit"] is None:
        questions.append("Que vendez-vous exactement ?")

    if fiche["quantite"] is None and fiche["longueur_metres"] is None:
        questions.append("Quelle quantité avez-vous (nombre de pièces, "
                         "kilos, litres ou mètres) ?")

    if fiche["prix_fcfa"] is None:
        questions.append("Quel est le prix en FCFA ?")

    return questions


def orchestrer(message):
    fiche = creer_fiche_vide()
    fiche = agent_donnees_llm(message, fiche)

    questions = trouver_manques(fiche)
    if len(questions) > 0:
        return {
            "statut": "incomplet",
            "fiche": fiche,
            "questions": questions,
            "problemes": [],
        }

    fiche = agent_classifieur(message, fiche)
    fiche = agent_marketing(fiche)
    fiche, problemes = verifier_fiche(fiche)

    if fiche["description"] is None:
        statut = "description rejetee"
    else:
        statut = "complet"

    return {
        "statut": statut,
        "fiche": fiche,
        "questions": [],
        "problemes": problemes,
    }


def orchestrer_dialogue(message, reponses):
    texte_complet = message
    tour = 0

    while True:
        resultat = orchestrer(texte_complet)
        resultat["tours"] = tour

        if resultat["statut"] != "incomplet":
            return resultat

        if tour >= len(reponses):
            return resultat

        texte_complet = texte_complet + ". " + reponses[tour]
        tour = tour + 1
