# Agents fiches produit

Un vendeur envoie un message brut (« bazin riche 10 mètres, 15 000 francs »).
Le pipeline en tire une **fiche produit** structurée, la classe dans un
catalogue fermé et rédige une annonce, avec des contrôles pour qu'aucune
information ne soit inventée. Le tout tourne en local avec des modèles
Ollama (`llama3.1`, `mistral`), **sans aucune dépendance Python** :
bibliothèque standard uniquement.

Projet pensé pour des marchés où les vendeurs écrivent par messagerie, dans un
français très libre (« 3 mille la pièce », « 45000f », « 15k »).

## Le pipeline

```
message brut
   │
   ▼
Agent Données (LLM) ──► règles déterministes (ancrage, prix, unités)
   │
   ▼
Orchestrateur ── produit, quantité (ou mètres) ou prix manquant ?
   │                      │ oui
   │ non                  ▼
   │            statut « incomplet » + questions au vendeur
   │            (la réponse est ajoutée au message, on relance)
   ▼
Agent Classifieur (LLM) ── Wax, Bazin, Bogolan, Autres tissus, Hors catégorie
   ▼
Agent Marketing (LLM) ── annonce de 2 phrases, à partir des seuls champs remplis
   ▼
Contrôle (verifier_fiche) ── retire l'invraisemblable, rejette une description
   │                         qui invente prix, yards, mètres ou oublie le produit
   ▼
fiche complète + description
```

Principe de conception : **le LLM propose, le code vérifie.** Chaque valeur
extraite doit être retrouvable dans le message (ancrage), et les listes fermées
(matières, couleurs, catégories, unités) filtrent les sorties invraisemblables.

## Structure

```
fiches/
  config.py         listes fermées du catalogue, réglages (modèle, règles actives)
  fiche.py          la fiche produit (champs absents = None)
  llm.py            appel à Ollama (API HTTP)
  regles.py         règles après le LLM : entiers, unités, ancrage, prix
  agents.py         agents Données, Classifieur, Marketing
  controle.py       verifier_fiche
  orchestrateur.py  enchaînement, questions manquantes, dialogue
evaluation/
  jeux.py           jeux de test (valeurs attendues écrites avant de lancer)
  evaluer.py        correct / inventé / manqué / faux, par modèle
tests/
  test_regles.py    tests sans Ollama (règles + pipeline avec un faux LLM)
main.py             démo en ligne de commande
```

## Installation et lancement

Prérequis : [Ollama](https://ollama.com) installé et lancé.

```bash
ollama pull llama3.1
ollama pull mistral

python main.py "bazin riche 10 mètres, 15 000 francs"
python -m tests.test_regles                    # tests, sans Ollama
python -m evaluation.evaluer reserve           # évaluation
python -m evaluation.evaluer reglage --sans-regles --modeles mistral:latest
```

## Évaluation de l'agent Données

Pour chaque message, 8 champs sont comparés aux valeurs attendues
(quantité, unité, yards, mètres, type de tissu, matière, couleurs, prix).
Chaque erreur est classée : **inventé** (valeur sur un champ qui devait rester
vide), **manqué**, **faux**.

Le score global est gonflé par les champs vides (null attendu = null obtenu),
donc je donne aussi le rappel (valeurs attendues retrouvées) et le taux
d'invention (champs vides remplis à tort).

| Jeu | Messages | Score global (llama3.1 / mistral) | Rappel | Inventions |
|---|---|---|---|---|
| Réserve 1 | 15 | 99,0 % / 99,0 % | 18/19 · 19/19 | 0/86 · 1/86 |
| Réserve 2, après ajout du champ `unite` | 12 | 90,6 % / 90,6 % | 35/38 · 37/38 | 6/58 · 8/58 |
| Réserve 3, après correctifs | 12 | 100 % / 100 % | 39/39 · 39/39 | 0/57 · 0/57 |

Chaque colonne donne llama3.1 puis mistral.

Ce que la démarche a donné : la réserve 2 a révélé 4 défauts (mètres rangés
dans `quantite`, unité copiée depuis « la pièce », une matière prise pour un
type de tissu, un prix correct du LLM écrasé par une règle). Ils ont été
corrigés, puis vérifiés sur une réserve neuve. Une réserve qui a servi à
corriger le code est reclassée en jeu de réglage (`evaluation/jeux.py`).

## Limites

- Jeux très petits (12 à 15 messages), un seul tirage : avec 0 erreur sur 39
  valeurs, l'erreur réelle peut encore atteindre environ 8 %. Les deux modèles
  ne sont donc pas départagés.
- La réserve 3 a été écrite **après** les corrections et en connaissant les
  points faibles du code : elle est plus facile que des messages réels.
- Seul l'agent Données est évalué avec des réponses attendues. Le classifieur,
  le marketing, le contrôle et le dialogue ne sont testés que par quelques cas.
- Les règles de prix sont des heuristiques (« 2 mille 500 », « 45000f », « 15k »)
  et ne couvrent pas toutes les formulations.
- Défauts connus de `verifier_fiche` : « franc » détecte aussi « France »,
  « pagne » contre « pagnes » peut faire rejeter une bonne annonce, et un type
  inattendu renvoyé par le LLM (couleurs en texte) fait planter la fonction.

## Prochaines étapes

1. Tests de `verifier_fiche` (et correction des trois défauts ci-dessus).
2. Test de bout en bout sur 5 à 10 messages complets, et évaluation du classifieur.
3. Mesure « sans règles » sur la réserve, pour chiffrer l'apport des règles.
4. Validation des fiches avec `pydantic`, tests avec `pytest`.
