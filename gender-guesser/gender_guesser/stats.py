import json
from collections import defaultdict

# Nom du fichier
nom_fichier = input(
    "Fichier à analyser (sans .json et sans _genres) : "
).strip()

fichier_entree = f"./res/{nom_fichier}_genres.json"
fichier_sortie = f"./res/{nom_fichier}_statistiques.json"

# Champ utilisé pour regrouper les données
parametre = input(
    "Paramètre à analyser (ex: annee, pays, categorie) : "
).strip()

# Chargement du JSON
with open(fichier_entree, "r", encoding="utf-8") as f:
    donnees = json.load(f)

resultats = donnees["resultats"]

# Stockage des statistiques
statistiques = defaultdict(lambda: {
    "male": 0,
    "female": 0
})

# Analyse des données
for entree in resultats:

    valeur = entree.get(parametre)
    genre = entree.get("genre")

    # Ignore les valeurs manquantes
    if valeur is None or str(valeur).strip() == "":
        continue

    # Ignore les genres inconnus
    if genre not in ["male", "female"]:
        continue

    valeur = str(valeur).strip()

    # Comptage
    statistiques[valeur][genre] += 1

# Construction du résultat final
resultats_statistiques = []

for valeur, genres in sorted(statistiques.items()):

    nb_male = genres["male"]
    nb_female = genres["female"]

    total = nb_male + nb_female

    pourcentage_male = (
        nb_male / total * 100 if total > 0 else 0
    )

    pourcentage_female = (
        nb_female / total * 100 if total > 0 else 0
    )

    resultats_statistiques.append({
        parametre: valeur,
        "hommes": nb_male,
        "femmes": nb_female,
        "total": total,
        "pourcentage_hommes": round(pourcentage_male, 2),
        "pourcentage_femmes": round(pourcentage_female, 2)
    })

# Création du JSON final
sortie = {
    "parametre": parametre,
    "nombre_groupes": len(resultats_statistiques),
    "resultats": resultats_statistiques
}

# Sauvegarde
with open(fichier_sortie, "w", encoding="utf-8") as f:
    json.dump(sortie, f, ensure_ascii=False, indent=4)

# Affichage
print("\n=== STATISTIQUES ===")

for resultat in resultats_statistiques:

    print(f"\n{parametre} : {resultat[parametre]}")
    print(f"Hommes : {resultat['hommes']}")
    print(f"Femmes : {resultat['femmes']}")
    print(f"Total : {resultat['total']}")
    print(f"% Hommes : {resultat['pourcentage_hommes']}%")
    print(f"% Femmes : {resultat['pourcentage_femmes']}%")

print(f"\nFichier créé : {fichier_sortie}")