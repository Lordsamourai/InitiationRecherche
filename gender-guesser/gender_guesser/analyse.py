import json
import os

def nettoyer_valeur(cle, valeur):
    if valeur is None:
        return None

    valeur = str(valeur).strip()

    if not valeur:
        return None

    valeur = valeur.lower()

    # Cas particulier : plusieurs auteurs
    if cle == nom_pourPrenom:

        if "|" in valeur:
            return "MULTI_AUTEURS"

        valeur = valeur.split()[0]

    return valeur


def rechercher_objets(objet, cles_recherchees, resultats):

    if isinstance(objet, dict):

        # Vérifie si l'objet contient au moins une des clés recherchées
        if any(cle in objet for cle in cles_recherchees):

            ligne = {}
            ignorer_ligne = False

            for cle in cles_recherchees:

                if cle in objet:

                    valeur = nettoyer_valeur(cle, objet[cle])

                    if valeur == "MULTI_AUTEURS":
                        ignorer_ligne = True
                        break

                    if valeur is not None:
                        ligne[cle] = valeur

            if ligne and not ignorer_ligne:
                resultats.append(ligne)

        # Continuer la recherche dans les sous-objets
        for valeur in objet.values():
            rechercher_objets(valeur, cles_recherchees, resultats)

    elif isinstance(objet, list):

        for element in objet:
            rechercher_objets(element, cles_recherchees, resultats)


# Nom du fichier JSON
nom_fichier = input("Fichier JSON à analyser (sans .json) : ")

fichier_entree = f"./data/{nom_fichier}.json"
fichier_sortie = f"{nom_fichier}_resultat.json"

nom_pourPrenom = input(
    "Le terme pour designer les prénoms dans le fichier JSON : "
)

# Exemple : prenom,pays,affiliation
cles = input("Clés à rechercher : ")

cles_recherchees = [c.strip() for c in cles.split(",")]

with open(fichier_entree, "r", encoding="utf-8") as f:
    donnees = json.load(f)

resultats = []

rechercher_objets(donnees, cles_recherchees, resultats)

sortie = {
    "nombre_resultats": len(resultats),
    "resultats": resultats
}

dossier_sortie = "./res"

os.makedirs(dossier_sortie, exist_ok=True)

fichier_sortie = os.path.join(
    dossier_sortie,
    f"{nom_fichier}_resultat.json"
)

with open(fichier_sortie, "w", encoding="utf-8") as f:
    json.dump(sortie, f, ensure_ascii=False, indent=4)

print(f"{len(resultats)} résultats trouvés.")
print(f"Fichier créé : {fichier_sortie}")