"""Tests sans Ollama : règles déterministes + pipeline avec un faux LLM.

Lancement (depuis la racine du dépôt) :
    python -m tests.test_regles
(ou `pytest` si vous l'avez installé : les fonctions test_* sont compatibles)
"""
import json

from fiches import llm
from fiches.fiche import creer_fiche_vide
from fiches.orchestrateur import orchestrer, orchestrer_dialogue
from fiches.regles import (convertir_entiers, corriger_prix, corriger_unite,
                           normaliser_type_tissu)


# ---------------- règles ----------------

def fiche_avec(**champs):
    fiche = creer_fiche_vide()
    for cle in champs:
        fiche[cle] = champs[cle]
    return fiche


def test_prix_pas_confondu_avec_la_quantite():
    msg = "J'ai 2000 bouteilles d'eau minérale à 250 FCFA l'unité."
    fiche = corriger_prix(msg, fiche_avec(quantite=2000, prix_fcfa=250))
    assert fiche["prix_fcfa"] == 250


def test_prix_formes_courantes():
    cas = [
        ("vend 20 pagnes coton, 2 mille 500 la piece", 20, 2500),
        ("Bonjour j'ai du wax 6 yards a 12.000 fcfa", None, 12000),
        ("Je vends 5 vélos à 45000f.", 5, 45000),
        ("bazin 6 pieces noir 18k", 6, 18000),
    ]
    for message, quantite, attendu in cas:
        fiche = corriger_prix(message, fiche_avec(quantite=quantite,
                                                  prix_fcfa=attendu))
        assert fiche["prix_fcfa"] == attendu, message


def test_prix_invente_est_efface():
    msg = "Je dispose de 75 pagnes, prix à fixer"
    fiche = corriger_prix(msg, fiche_avec(quantite=75, prix_fcfa=75))
    assert fiche["prix_fcfa"] is None


def test_unite_metres_deplacee():
    fiche = corriger_unite(fiche_avec(quantite=10, unite="mètre"))
    assert fiche["longueur_metres"] == 10
    assert fiche["quantite"] is None
    assert fiche["unite"] is None


def test_unite_pas_une_mesure_effacee():
    fiche = corriger_unite(fiche_avec(quantite=30, unite="pièce"))
    assert fiche["unite"] is None
    assert fiche["quantite"] == 30


def test_type_tissu_hors_liste_efface():
    fiche = normaliser_type_tissu("vend 4 pagnes soie rose",
                                  fiche_avec(type_tissu="soie"))
    assert fiche["type_tissu"] is None


def test_conversion_entiers():
    fiche = convertir_entiers(fiche_avec(quantite=12.0, prix_fcfa="5 000"))
    assert fiche["quantite"] == 12
    assert fiche["prix_fcfa"] == 5000


# ---------------- pipeline avec un faux LLM ----------------

def faux_llm(prompt):
    if prompt.startswith("Tu extrais"):
        reponse = {"produit": "bazin riche", "quantite": None,
                   "unite": None, "longueur_yards": None,
                   "longueur_metres": 10, "type_tissu": "bazin riche",
                   "matiere": None, "couleurs": None, "prix_fcfa": None}
        if "15000" in prompt:
            reponse["prix_fcfa"] = 15000
        return json.dumps(reponse)
    if prompt.startswith("Tu ranges"):
        return json.dumps({"categorie": "Mode > Tissus > Bazin"})
    return json.dumps({"description": "Bazin riche, 10 mètres, "
                                      "à 15000 FCFA."})


def avec_faux_llm(fonction):
    original = llm.appeler_ollama
    llm.appeler_ollama = faux_llm
    try:
        fonction()
    finally:
        llm.appeler_ollama = original


def test_pipeline_complet():
    def corps():
        resultat = orchestrer("bazin riche 10 metres, 15000 francs")
        assert resultat["statut"] == "complet"
        assert resultat["fiche"]["categorie"] == "Mode > Tissus > Bazin"
    avec_faux_llm(corps)


def test_pipeline_incomplet_pose_la_question_du_prix():
    def corps():
        resultat = orchestrer("bazin riche 10 metres")
        assert resultat["statut"] == "incomplet"
        assert "Quel est le prix en FCFA ?" in resultat["questions"]
    avec_faux_llm(corps)


def test_dialogue_complete_la_fiche():
    def corps():
        resultat = orchestrer_dialogue("bazin riche 10 metres",
                                       ["15000 francs"])
        assert resultat["statut"] == "complet"
        assert resultat["tours"] == 1
    avec_faux_llm(corps)


if __name__ == "__main__":
    tests = []
    for nom in sorted(globals()):
        if nom.startswith("test_"):
            tests.append(nom)
    for nom in tests:
        globals()[nom]()
        print("OK ", nom)
    print(len(tests), "tests passés")
