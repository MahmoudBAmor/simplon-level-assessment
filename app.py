import plotly.express as px
import pandas as pd

# ==========================
# Chargement des données
# ==========================
donnees = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')


#Ajout d'une colonne chiffre d'affaires : 
donnees['chiffre_affaires'] = donnees['qte'] * donnees['prix'] 

# ==========================================
# Chiffre d'affaires par produit
# ==========================================

ca_par_produit = (
    donnees
    .groupby("produit")["chiffre_affaires"]
    .sum()
)

moyenne_ca = ca_par_produit.mean()
mediane_ca = ca_par_produit.median()

print("=== Chiffre d'affaires par produit ===")
print(ca_par_produit)
print(f"\nMoyenne : {moyenne_ca}")
print(f"Médiane : {mediane_ca}")

# ==========================================
# Volume des ventes par produit
# ==========================================

volume_par_produit = (
    donnees
    .groupby("produit")["qte"]
    .sum()
)

moyenne_volume = volume_par_produit.mean()
mediane_volume = volume_par_produit.median()
ecart_type_volume = volume_par_produit.std()
variance_volume = volume_par_produit.var()

print("\n=== Volume des ventes par produit ===")
print(volume_par_produit)
print(f"\nMoyenne : {moyenne_volume}")
print(f"Médiane : {mediane_volume}")
print(f"Écart-type : {ecart_type_volume}")
print(f"Variance : {variance_volume}")

# ==========================
# Génération des graphiques
# ==========================
# Graphique des ventes par région
figure = px.pie(donnees, values='qte', names='region', title='quantité vendue par région')

figure.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')

# Graphique des ventes par produit
figure = px.bar(
    x=volume_par_produit.index,
    y=volume_par_produit.values,
    labels={
        "x": "Produit",
        "y": "Quantité vendue"
    },
    title="Volume des ventes par produit"
)

figure.write_html("ventes-par-produit.html")

# Graphique du chiffre d'affaires par produit
figure = px.bar(
    x=ca_par_produit.index,
    y=ca_par_produit.values,
    labels={
        "x": "Produit",
        "y": "Chiffre d'affaires"
    },
    title="Chiffre d'affaires par produit"
)

figure.write_html("chiffre-affaires-par-produit.html")
