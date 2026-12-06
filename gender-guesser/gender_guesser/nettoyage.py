import json

nom_fichier = input(
    "Fichier à vérifier (sans .json et sans _resultat) : "
)

fichier_entree = f"{nom_fichier}_resultat.json"
fichier_sortie = f"{nom_fichier}_resultat.json"

# Champs obligatoires
champs = input(
    "Champs obligatoires (séparés par des virgules) : "
)

champs_obligatoires = [
    champ.strip()
    for champ in champs.split(",")
]

# Chargement
with open(fichier_entree, "r", encoding="utf-8") as f:
    donnees = json.load(f)

resultats = donnees["resultats"]

resultats_valides = []

supprimes = 0

for entree in resultats:

    valide = True

    for champ in champs_obligatoires:

        # Champ absent
        if champ not in entree:
            valide = False
            break

        valeur = entree[champ]

        # Champ vide ou null
        if valeur is None:
            valide = False
            break

        if str(valeur).strip() == "":
            valide = False
            break

    if valide:
        resultats_valides.append(entree)
    else:
        supprimes += 1

# Fichier final
sortie = {
    "nombre_resultats": len(resultats_valides),
    "nombre_supprimes": supprimes,
    "resultats": resultats_valides
}

with open(fichier_sortie, "w", encoding="utf-8") as f:
    json.dump(sortie, f, ensure_ascii=False, indent=4)

print(f"Résultats conservés : {len(resultats_valides)}")
print(f"Résultats supprimés : {supprimes}")
print(f"Fichier créé : {fichier_sortie}")