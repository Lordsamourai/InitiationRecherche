import json
import ast

nom_fichier = input(
    "Fichier JSON à filtrer (sans .json) : "
)

champ = input(
    "Nom du champ à vérifier : "
).strip()

fichier_entree = f"./res/{nom_fichier}_resultat.json"
fichier_sortie = f"./res/{nom_fichier}_resultat.json"

# Chargement
with open(fichier_entree, "r", encoding="utf-8") as f:
    data = json.load(f)

resultats_filtres = []

for element in data["resultats"]:

    valeur = element.get(champ)

    try:
        liste = ast.literal_eval(valeur)

        # On conserve uniquement les lignes ayant exactement 1 valeur
        if isinstance(liste, list) and len(liste) == 1:
            resultats_filtres.append(element)

    except (ValueError, SyntaxError, TypeError):
        pass

# Mise à jour
data["nombre_resultats"] = len(resultats_filtres)
data["resultats"] = resultats_filtres

# Sauvegarde
with open(fichier_sortie, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print(f"{len(resultats_filtres)} résultats conservés.")