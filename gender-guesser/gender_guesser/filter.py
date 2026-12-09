import json
import ast

# Paramètres
nom_fichier = input(
    "Fichier JSON à filtrer (sans .json et sans _resultat) : "
)

fichier_entree = f"{nom_fichier}_resultat.json"
fichier_sortie = f"{nom_fichier}_resultat.json"

champ = input("Nom du champ à filtrer : ").strip()
valeur_recherchee = input(
    "Valeur à rechercher dans le champ (ex: france) : "
).strip().lower()

# Chargement des données
with open(fichier_entree, "r", encoding="utf-8") as f:
    data = json.load(f)

# Filtrage
resultats_filtres = []

for element in data["resultats"]:

    valeur = element.get(champ)

    # Cas où la valeur est une liste stockée sous forme de texte
    try:
        liste_valeurs = ast.literal_eval(valeur)

        if (
            isinstance(liste_valeurs, list)
            and len(liste_valeurs) == 1
            and str(liste_valeurs[0]).lower() == valeur_recherchee
        ):
            resultats_filtres.append(element)

    except Exception:
        pass

# Sauvegarde
with open(fichier_sortie, "w", encoding="utf-8") as f:
    json.dump({"resultats": resultats_filtres}, f, ensure_ascii=False, indent=4)

print(f"{len(resultats_filtres)} résultats trouvés.")