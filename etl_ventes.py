import pandas as pd
import os

# --- Étape de PRÉPARATION (pour rendre l'exemple exécutable) ---

# Définition du nom du fichier source
SOURCE_FILE = "ventes_raw.csv"
TARGET_FILE = "ventes_clean.csv"

# Création du fichier source pour l'exemple
raw_data = {
    "date": ["2024-01-01", "2024-01-01", "2024-01-02", "2024-01-02", "2024-01-02", "2024-01-03", "2024-01-04"],
    "produit": ["Laptop", "Souris", "Laptop", "Clavier", "Clavier", None, "Écran"],
    "client": ["Alice", "Alice", "Bob", "Bob", "Bob", "Charlie", None],
    "quantite": [1, 2, 1, 3, 3, 1, 1],
    "prix": [1200.0, 25.0, 1200.0, 50.0, 50.0, 10.0, 300.0]
}
pd.DataFrame(raw_data).to_csv(SOURCE_FILE, sep=";", index=False)
print(f"Fichier source '{SOURCE_FILE}' créé avec {len(raw_data['date'])} lignes (dont doublons/vides).")
print("-" * 50)


# --- Implémentation des fonctions ETL [cite: 45] ---

def extract(filepath):
    """Lit le CSV dans un DataFrame."""
    df = pd.read_csv(filepath, sep=";")
    return df

def transform(df):
    """Effectue les transformations : déduplication, suppression des lignes vides (produit/client),
    conversion de date et calcul du montant."""
    # 1. Suppression des doublons
    df = df.drop_duplicates()
    
    # 2. Suppression des lignes où produit ou client sont vides
    df = df.dropna(subset=["produit", "client"])
    
    # 3. Conversion de 'date' en datetime
    df["date"] = pd.to_datetime(df["date"])
    
    # 4. Création de la colonne 'montant'
    df["montant"] = df["quantite"] * df["prix"]
    
    return df

def load(df, filepath_output):
    """Sauvegarde le résultat dans un nouveau CSV."""
    df.to_csv(filepath_output, sep=";", index=False)

def etl_pipeline(source_file, target_file):
    """Enchaîne les étapes Extract, Transform, Load."""
    print("Début du pipeline ETL...")
    
    # E: Extract
    df_raw = extract(source_file)
    print(f"E: Extrait {len(df_raw)} lignes brutes.")
    
    # T: Transform
    df_clean = transform(df_raw)
    print(f"T: Nettoyé, il reste {len(df_clean)} lignes.")
    
    # L: Load
    load(df_clean, target_file)
    print(f"L: Chargement terminé. Lignes chargées dans '{target_file}' : {len(df_clean)}")
    
    # Nettoyage du fichier source pour les tests
    # os.remove(source_file) # Vous pouvez décommenter si vous voulez supprimer le fichier source après le test
    
# --- Appel de la fonction principale ---
etl_pipeline(SOURCE_FILE, TARGET_FILE)
print("-" * 50)

# Affichage des données nettoyées pour vérification
df_clean_check = pd.read_csv(TARGET_FILE, sep=";")
print("Aperçu du fichier ventes_clean.csv :")
print(df_clean_check)