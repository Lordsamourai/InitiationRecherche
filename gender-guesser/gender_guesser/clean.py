import json
import os

# Nom du fichier
nom_fichier = input(
    "Fichier JSON à nettoyer (sans .json et sans _resultat) : "
).strip()

fichier = f"./res/{nom_fichier}_resultat.json"

# Champs obligatoires
champs = input(
    "Champs obligatoires (séparés par des virgules) : "
)

champs_obligatoires = [
    champ.strip()
    for champ in champs.split(",")
    if champ.strip()
]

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

# Nettoyage et vérification
for entree in resultats:

    # Nettoyage des valeurs
    for cle, valeur in entree.items():

        if not isinstance(valeur, str):
            continue

        valeur = valeur.strip()

        # Supprime les caractères parasites
        valeur = valeur.replace("[", "")
        valeur = valeur.replace("]", "")
        valeur = valeur.replace("'", "")
        valeur = valeur.replace('"', "")

        # Garde uniquement la première valeur
        valeur = valeur.split(",")[0].strip()

        entree[cle] = valeur

    # Vérification des champs obligatoires
    valide = True

    for champ in champs_obligatoires:

        if champ not in entree:
            valide = False
            break

        valeur = entree[champ]

        if valeur is None:
            valide = False
            break

        if str(valeur).strip() == "":
            valide = False
            break

    # Conservation ou suppression
    if valide:
        resultats_valides.append(entree)
    else:
        supprimes += 1

# Construction du JSON final
sortie = {
    "nombre_resultats": len(resultats_valides),
    "nombre_supprimes": supprimes,
    "resultats": resultats_valides
}

# Enregistrement
with open(fichier, "w", encoding="utf-8") as f:
    json.dump(sortie, f, ensure_ascii=False, indent=4)

# Résumé
print("\nTraitement terminé.")
print(f"Résultats conservés : {len(resultats_valides)}")
print(f"Résultats supprimés : {supprimes}")
print(f"Fichier modifié : {fichier}")