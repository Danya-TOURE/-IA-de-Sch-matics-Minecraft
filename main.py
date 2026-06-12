import os
import joblib
import nbtlib
import numpy as np
import pandas as pd
import random
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

# chargement du serveur et du modèle IA
app = FastAPI(title="IA Minecraft API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"],
                   allow_headers=["*"])

print("Chargement du cerveau IA...")
modele = joblib.load("modele_maison_rf.pkl")
print("Modèle chargé et prêt !")


# la fonction d'extraction  des caractéristiques d'un schematic
def extraire_features(chemin_fichier):
    try:
        schematic = nbtlib.load(chemin_fichier)
        largeur = int(schematic['Width'])
        hauteur = int(schematic['Height'])
        profondeur = int(schematic['Length'])
        volume = largeur * hauteur * profondeur

        blocs_bruts = np.array(schematic['Blocks'], dtype=np.int16)
        grille_3d = blocs_bruts.reshape((hauteur, profondeur, largeur))

        blocs_solides = np.count_nonzero(grille_3d != 0)
        densite = blocs_solides / volume if volume > 0 else 0
        types_uniques = len(np.unique(grille_3d))

        return {
            "largeur": largeur, "hauteur": hauteur, "profondeur": profondeur,
            "volume_englobant": volume, "blocs_solides": blocs_solides,
            "densite": densite, "diversite_blocs": types_uniques
        }
    except Exception as e:
        return {"erreur": str(e)}


# l'endpoint qui relie la page web à l'IA
@app.post("/predict")
async def predict_schematic(file: UploadFile = File(...)):
    # sauvegarde temporairement le fichier reçu
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        buffer.write(await file.read())

    # extraction ses caractéristiques mathématiques
    features = extraire_features(temp_path)

    # suppression d fichier temporaire pour que l'ordinateur reste propre
    if os.path.exists(temp_path):
        os.remove(temp_path)

    if "erreur" in features:
        return {"error": features["erreur"]}

     # notation des maisons
    types_uniques = features["diversite_blocs"]

    if types_uniques < 3:
        note = random.randint(1, 3)
    elif types_uniques < 6:
        note = random.randint(4, 7)
    else:
        note = random.randint(8, 10)

    print(note)

    # demande à l'IA de faire sa prédiction
    df_features = pd.DataFrame([features])
    prediction = modele.predict(df_features)[0]
    probabilites = modele.predict_proba(df_features)[0]

    # récupération du pourcentage de certitude
    confiance = probabilites[1] if prediction == 1 else probabilites[0]

    # renvoie la réponse au format json exact demandé par le cahier des charges
    return {
        "is_house": bool(prediction == 1),
        "confidence": round(float(confiance), 2),
        "note": note
    }

