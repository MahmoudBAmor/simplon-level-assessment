import csv
from urllib.request import urlopen

# Même source de données que dans l'exercice
url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv"

# Dictionnaire qui contiendra le total des ventes par produit
ventes_par_produit = {}

# Lecture du fichier CSV
with urlopen(url) as response:
    lignes = response.read().decode("utf-8").splitlines()
    lecteur = csv.DictReader(lignes)

    # Pour chaque vente, on ajoute la quantité au produit correspondant
    for ligne in lecteur:
        produit = ligne["produit"]
        quantite = int(ligne["qte"])

        if produit in ventes_par_produit:
            ventes_par_produit[produit] += quantite
        else:
            ventes_par_produit[produit] = quantite

# Recherche du produit le plus vendu et du moins vendu
produit_plus_vendu = max(ventes_par_produit, key=ventes_par_produit.get)
produit_moins_vendu = min(ventes_par_produit, key=ventes_par_produit.get)

print("=== Résultat de l'analyse ===\n")

print(
    f"Produit le plus vendu : {produit_plus_vendu} "
    f"({ventes_par_produit[produit_plus_vendu]} unités)"
)

print(
    f"Produit le moins vendu : {produit_moins_vendu} "
    f"({ventes_par_produit[produit_moins_vendu]} unités)"
)