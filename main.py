from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

# Création de l'application FastAPI
app = FastAPI(title="IA Minecraft API")

# Configuration CORS : INDISPENSABLE pour que votre page HTML locale puisse parler au serveur
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En développement, on autorise tout le monde. À restreindre en production !
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Le serveur API Minecraft est en ligne !"}

# C'est l'endpoint demandé dans le cahier des charges
@app.post("/predict")
async def predict_schematic(file: UploadFile = File(...)):
    # 1. On vérifie d'abord que c'est bien un fichier schematic
    if not file.filename.endswith(('.schematic', '.schem')):
        return {"error": "Format de fichier non supporté. Veuillez envoyer un .schematic ou .schem"}
    
    # 2. Plus tard, c'est ICI que nous lirons le fichier et appellerons votre modèle d'IA !
    # Pour l'instant, on lit juste le fichier dans le vide pour simuler la réception
    content = await file.read()
    print(f"Fichier reçu : {file.filename} ({len(content)} octets)")

    # 3. On renvoie une fausse prédiction pour tester l'interface web (Format exigé par le cahier des charges)
    return {
        "is_house": True,  # On simule que c'est une maison
        "confidence": 0.95   # On simule une confiance de 95%
    }                                         