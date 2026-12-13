import json
import os

# Nom du fichier
nom_fichier = input(
    "Fichier à filtrer (sans .json et sans _resultat) : "
).strip()

fichier = f"./res/{nom_fichier}_resultat.json"

# Paramètres du filtrage
champ = input(
    "Nom du champ à filtrer : "
).strip()

valeur_recherchee = input(
    "Valeur à conserver : "
).strip().casefold()

# Vérification du fichier
if not os.path.isfile(fichier):
    print(f"Fichier introuvable : {fichier}")
    exit()

# Chargement
with open(fichier, "r", encoding="utf-8") as f:
    donnees = json.load(f)

resultats = donnees["resultats"]

resultats_valides = []
supprimes = 0

# Filtrage
for entree in resultats:

    valeur = entree.get(champ)

    # Champ absent ou valeur null
    if valeur is None:
        supprimes += 1
        continue

    # Comparaison sans tenir compte des majuscules
    if str(valeur).strip().casefold() == valeur_recherchee:
        resultats_valides.append(entree)
    else:
        supprimes += 1

# Mise à jour du JSON
donnees["nombre_resultats"] = len(resultats_valides)
donnees["nombre_supprimes"] = supprimes
donnees["resultats"] = resultats_valides

# Sauvegarde
with open(fichier, "w", encoding="utf-8") as f:
    json.dump(donnees, f, ensure_ascii=False, indent=4)

# Résumé
print("\n=== FILTRAGE TERMINÉ ===")
print(f"Champ : {champ}")
print(f"Valeur conservée : {valeur_recherchee}")
print(f"Résultats conservés : {len(resultats_valides)}")
print(f"Résultats supprimés : {supprimes}")
print(f"Fichier modifié : {fichier}")