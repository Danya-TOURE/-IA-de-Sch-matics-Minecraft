import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib # Pour sauvegarder le modèle une fois entraîné

# Charger les données annotées
fichier_excel = "dataset_features.xlsx"
print(f"Chargement des données depuis {fichier_excel}...")
df = pd.read_excel(fichier_excel)

# Vérification que la colonne is_house est bien là
if 'is_house' not in df.columns:
    print(" ERREUR : La colonne 'is_house' est introuvable. L'avez-vous bien ajoutée et sauvegardée ?")
    exit()

# Séparer les données (Features vs Cible)
# On enlève le nom du fichier et la réponse pour avoir nos caractéristiques (X)
X = df.drop(columns=['nom_fichier', 'is_house']) 
# La cible (y) est ce qu'on cherche à deviner
y = df['is_house'] 

# Découper en données d'entraînement (80%) et de test (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Créer et entraîner le modèle (Random Forest)
print("Entraînement du modèle Random Forest en cours...")
modele = RandomForestClassifier(n_estimators=100, random_state=42)
modele.fit(X_train, y_train)

# Évaluer le modèle (Le faire passer un examen)
y_pred = modele.predict(X_test)
precision = accuracy_score(y_test, y_pred)

print("\nRÉSULTATS DE L'ÉVALUATION")
print(f"Précision globale (Accuracy) : {precision * 100:.2f}%")
print("\nDétails (Precision, Recall, F1-Score) :")
print(classification_report(y_test, y_pred))

#Sauvegarder le modèle entraîné dans un fichier
nom_modele = "modele_maison_rf.pkl"
joblib.dump(modele, nom_modele)
print(f"\n✅ Modèle sauvegardé avec succès sous le nom : {nom_modele}")