import nbtlib
import numpy as np
import os
import pandas as pd  # NOUVEAU : La bibliothèque pour les tableaux et Excel

def extraire_features(chemin_fichier):
    """Ouvre un schematic et extrait ses caractéristiques pour l'IA."""
    try:
        schematic = nbtlib.load(chemin_fichier)
        
        largeur = int(schematic['Width'])
        hauteur = int(schematic['Height'])
        profondeur = int(schematic['Length'])
        volume_englobant = largeur * hauteur * profondeur
        
        blocs_bruts = np.array(schematic['Blocks'], dtype=np.int16)
        grille_3d = blocs_bruts.reshape((hauteur, profondeur, largeur))
        
        blocs_solides = np.count_nonzero(grille_3d != 0)
        densite = blocs_solides / volume_englobant if volume_englobant > 0 else 0
        
        types_uniques = len(np.unique(grille_3d))
        
        return {
            "largeur": largeur,
            "hauteur": hauteur,
            "profondeur": profondeur,
            "volume_englobant": volume_englobant,
            "blocs_solides": blocs_solides,
            "densite": round(densite, 3),
            "diversite_blocs": types_uniques
        }
        
    except Exception as e:
        return {"erreur": str(e)}

#LE TRAITEMENT PAR LOTS
dossier_dataset = "Schematiccs" 

print(f"--- Analyse du dossier '{dossier_dataset}' en cours... ---")
tous_les_profils = []

for nom_fichier in os.listdir(dossier_dataset):
    if nom_fichier.endswith(('.schematic', '.schem')):
        chemin_complet = os.path.join(dossier_dataset, nom_fichier)
        resultat = extraire_features(chemin_complet)
        
        if "erreur" not in resultat:
            # On place le nom du fichier en premier dans le dictionnaire pour que ça soit la 1ère colonne Excel
            profil_final = {"nom_fichier": nom_fichier}
            profil_final.update(resultat)
            
            tous_les_profils.append(profil_final)
            print(f"✅ {nom_fichier} analysé")
        else:
            print(f"❌ Impossible de lire {nom_fichier} : {resultat['erreur']}")

print(f"\nTerminé ! {len(tous_les_profils)} fichiers analysés avec succès.")

# NOUVEAU : EXPORT VERS EXCEL
if len(tous_les_profils) > 0:
    # On transforme notre liste Python en un tableau de données (DataFrame)
    df = pd.DataFrame(tous_les_profils)
    
    # On sauvegarde ce tableau dans un fichier Excel
    nom_fichier_excel = "dataset_features.xlsx"
    df.to_excel(nom_fichier_excel, index=False)
    
    print(f"💾 Génial ! Le fichier '{nom_fichier_excel}' a été créé dans votre dossier de projet.")