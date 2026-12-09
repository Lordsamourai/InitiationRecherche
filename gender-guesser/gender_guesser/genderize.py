import json
import os
import gender_guesser.detector as gender

# Création du détecteur
d = gender.Detector(case_sensitive=False)

nom_fichier = input(
    "Fichier JSON à genderiser (sans .json et sans _resultat) : "
)

nom_pourPrenom = input(
    "Le terme pour designer les prénoms dans le fichier JSON : "
)

nom_data = f"./res/{nom_fichier}_resultat.json"

# Lecture du fichier
with open(nom_data, "r", encoding="utf-8") as f:
    donnees = json.load(f)

# Liste des objets
resultats = donnees["resultats"]

# Résultats finaux
resultats_genres = []

# Compteurs
compteurs = {
    "female": 0,
    "mostly_female": 0,
    "male": 0,
    "mostly_male": 0,
    "unknown": 0,
    "andy": 0
}

for entree in resultats:

    # On fait une copie pour conserver tous les champs
    nouvelle_entree = entree.copy()

    prenom = entree.get(nom_pourPrenom)

    if prenom:

        genre = d.get_gender(prenom)

        if genre in compteurs:
            compteurs[genre] += 1

        nouvelle_entree["genre"] = genre

    else:
        nouvelle_entree["genre"] = "unknown"
        compteurs["unknown"] += 1

    resultats_genres.append(nouvelle_entree)

# Structure finale
sortie = {
    "nombre_resultats": len(resultats_genres),

    "statistiques": {
        "female": compteurs["female"],
        "mostly_female": compteurs["mostly_female"],
        "male": compteurs["male"],
        "mostly_male": compteurs["mostly_male"],
        "unknown": compteurs["unknown"],
        "andy": compteurs["andy"]
    },

    "resultats": resultats_genres
}

dossier_sortie = "./res"
os.makedirs(dossier_sortie, exist_ok=True)

# Fichier de sortie
fichier_sortie = os.path.join(
    dossier_sortie,
    f"{nom_fichier}_genres.json"
)


with open(fichier_sortie, "w", encoding="utf-8") as f:
    json.dump(sortie, f, ensure_ascii=False, indent=4)

print("Analyse terminée.")