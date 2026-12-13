import json

nom_fichier = input("Fichier à analyser (sans .json et sans _genres) : ")

fichier = f"./res/{nom_fichier}_genres.json"

nom_montant = input(
    "Le terme pour designer le montant dans le fichier JSON : "
)

with open(fichier, "r", encoding="utf-8") as f:
    donnees = json.load(f)

resultats = donnees["resultats"]

male_fonds = []
female_fonds = []

for entree in resultats:

    genre = entree.get("genre")
    montant = entree.get(nom_montant)

    # Ignore les valeurs manquantes
    if montant is None:
        continue

    try:
        montant = float(montant)
    except ValueError:
        continue

    if genre == "male":
        male_fonds.append(montant)

    elif genre == "female":
        female_fonds.append(montant)

# Calculs hommes
total_male = sum(male_fonds)
nb_male = len(male_fonds)
moyenne_male = total_male / nb_male if nb_male > 0 else 0

# Calculs femmes
total_female = sum(female_fonds)
nb_female = len(female_fonds)
moyenne_female = total_female / nb_female if nb_female > 0 else 0

print("\n=== HOMMES ===")
print(f"Nombre : {nb_male}")
print(f"Total fonds : {total_male:,.2f}")
print(f"Moyenne : {moyenne_male:,.2f}")

print("\n=== FEMMES ===")
print(f"Nombre : {nb_female}")
print(f"Total fonds : {total_female:,.2f}")
print(f"Moyenne : {moyenne_female:,.2f}")