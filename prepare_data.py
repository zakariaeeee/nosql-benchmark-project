import pandas as pd

# Charger fichier
df = pd.read_csv("Amazon_Reviews.csv", engine="python")

# Sélectionner colonnes utiles
df = df[['Reviewer Name', 'Rating', 'Review Date', 'Review Text']]

# Renommer les colonnes (plus propre pour projet)
df.columns = ['user_id', 'rating', 'date', 'review_text']

# Garder 10000 lignes
df = df.head(10000)

# Sauvegarder fichier propre
df.to_csv("data_clean.csv", index=False)

print("Dataset nettoyé prêt ✅")
print(df.head())