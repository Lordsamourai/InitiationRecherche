import json
import re

nom_fichier = input(
    "Fichier JSON à nettoyer (sans .json) : "
)

fichier = f"./res/{nom_fichier}_resultat.json"

with open(fichier, "r", encoding="utf-8") as f:
    data = json.load(f)

for element in data["resultats"]:

    for cle, valeur in element.items():

        if not isinstance(valeur, str):
            continue

        valeur = valeur.strip()

        # Supprime les caractères parasites
        valeur = valeur.replace("[", "")
        valeur = valeur.replace("]", "")
        valeur = valeur.replace("'", "")
        valeur = valeur.replace('"', "")

        # Si plusieurs valeurs séparées par des virgules,
        # on ne garde que la première
        valeur = valeur.split(",")[0].strip()

        element[cle] = valeur

with open(fichier, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("Nettoyage terminé.")