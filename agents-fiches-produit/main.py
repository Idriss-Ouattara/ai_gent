"""Démo en ligne de commande.

    python main.py "bazin riche 10 mètres, 15 000 francs"

Ollama doit tourner en local (http://localhost:11434).
"""
import json
import sys

from fiches.orchestrateur import orchestrer


def main():
    if len(sys.argv) < 2:
        print('Usage : python main.py "message du vendeur"')
        return

    message = " ".join(sys.argv[1:])
    resultat = orchestrer(message)
    print(json.dumps(resultat, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
