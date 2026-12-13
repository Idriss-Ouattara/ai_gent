"""Appel au modèle local via l'API HTTP d'Ollama."""
import json
import urllib.request
import urllib.error

from . import config


def appeler_ollama(prompt):
    donnees = {
        "model": config.MODELE,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {"temperature": 0, "num_predict": 300},
    }
    corps = json.dumps(donnees).encode("utf-8")

    requete = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=corps,
        headers={"Content-Type": "application/json"},
    )

    try:
        with urllib.request.urlopen(requete) as reponse:
            resultat = json.loads(reponse.read().decode("utf-8"))
    except urllib.error.HTTPError as erreur:
        message_erreur = erreur.read().decode("utf-8")
        print("Erreur Ollama :", message_erreur)
        raise

    return resultat["response"]
