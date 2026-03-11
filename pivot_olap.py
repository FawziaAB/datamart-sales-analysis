import pandas as pd

# 1. Chargement des données nettoyées
# df = pd.read_csv("ventes_clean.csv", sep=";")

# NOTE: La ligne ci-dessus est la consigne. 
# Si vous utilisez le code de l'Ex. 5, le fichier est prêt.
# Je vais charger le fichier propre créé par l'Ex. 5 pour l'exemple :
try:
    df = pd.read_csv("ventes_clean.csv", sep=";")
except FileNotFoundError:
    print("Erreur : Le fichier ventes_clean.csv n'a pas été trouvé. Assurez-vous d'avoir exécuté l'Exercice 5.")
    # On peut créer un DataFrame d'exemple pour continuer, si besoin :
    df = pd.DataFrame({
        "date": ["2024-01-01", "2024-01-01", "2024-01-02", "2024-01-04"],
        "produit": ["Laptop", "Souris", "Laptop", "Écran"],
        "client": ["Alice", "Alice", "Bob", "Charlie"],
        "quantite": [1, 2, 1, 1],
        "prix": [1200.0, 25.0, 1200.0, 300.0],
        "montant": [1200.0, 50.0, 1200.0, 300.0]
    })


# Assurer que 'date' est bien au format datetime
df["date"] = pd.to_datetime(df["date"])

# 2. Création de la colonne 'mois' (à partir de la partie mois de la date)
df["mois"] = df["date"].dt.month
print("Données avec la colonne 'mois' ajoutée :")
print(df[["date", "produit", "montant", "mois"]].head())
print("-" * 50)


# 3. Construction du tableau croisé dynamique (Pivot / Cube OLAP)
pivot = df.pivot_table(
    values="montant",    # Ce qu'on agrège (le CA)
    index="produit",      # Les lignes
    columns="mois",       # Les colonnes
    aggfunc="sum",        # La fonction d'agrégation (somme du CA)
    fill_value=0          # Remplacer les NaN (mois sans vente) par 0
)

print("Résultat du Pivot OLAP (CA par Produit et par Mois) :")
print(pivot)