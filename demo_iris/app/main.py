"""
Démo séance 9 — Étape 3 : l'API qui sert le modèle exporté.

Lancement local (depuis le dossier demo_iris) :
    export API_KEY=demo-secret
    uvicorn app.main:app --reload --port 8000
"""
import json
import os
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field

# --- 1. Charger le modèle et sa fiche d'identité au démarrage -------------------
DOSSIER_MODELE = Path(__file__).resolve().parent.parent / "modele"
modele = joblib.load(DOSSIER_MODELE / "modele.joblib")
info = json.loads((DOSSIER_MODELE / "info_modele.json").read_text())

# Garde-fou de reproductibilité : même version de scikit-learn qu'à l'entraînement
if info["version_sklearn"] != sklearn.__version__:
    raise RuntimeError(
        f"scikit-learn {sklearn.__version__} installé, mais le modèle a été entraîné "
        f"avec {info['version_sklearn']}. Alignez requirements-api.txt."
    )

# --- 2. Lire le secret dans une variable d'environnement (jamais dans le code) ----
API_KEY = os.environ.get("API_KEY")
if not API_KEY:
    raise RuntimeError("Variable d'environnement API_KEY absente : l'API refuse de démarrer.")

ESPECES = ["setosa", "versicolor", "virginica"]

app = FastAPI(
    title="API Iris — démo séance 9",
    description="Classifie une fleur d'iris à partir de 4 mesures (en cm).",
    version=info["version"],
)


# --- 3. Schémas : le contrat d'entrée et de sortie --------------------------------
class Fleur(BaseModel):
    sepal_length: float = Field(gt=0, le=10, description="Longueur du sépale (cm)")
    sepal_width: float = Field(gt=0, le=10, description="Largeur du sépale (cm)")
    petal_length: float = Field(gt=0, le=10, description="Longueur du pétale (cm)")
    petal_width: float = Field(gt=0, le=10, description="Largeur du pétale (cm)")


class Prediction(BaseModel):
    espece: str
    probabilite: float
    version_modele: str


# --- 4. Contrôle d'accès : en-tête X-API-Key ---------------------------------------
def verifier_cle(x_api_key: str | None = Header(default=None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Clé API absente ou invalide")


# --- 5. Routes ------------------------------------------------------------------------
@app.get("/", include_in_schema=False)
def accueil():
    """L'adresse de base ouvre directement la documentation interactive (Swagger)."""
    return RedirectResponse(url="/docs")


@app.get("/health")
def health():
    """Vérification de vie : publique, ne révèle que la version du modèle."""
    return {"statut": "ok", "modele": info["nom"], "version_modele": info["version"]}


@app.post("/predict", response_model=Prediction, dependencies=[Depends(verifier_cle)])
def predict(fleur: Fleur):
    # Mêmes noms de colonnes qu'à l'entraînement (jeu Iris de scikit-learn)
    X = pd.DataFrame([{
        "sepal length (cm)": fleur.sepal_length,
        "sepal width (cm)": fleur.sepal_width,
        "petal length (cm)": fleur.petal_length,
        "petal width (cm)": fleur.petal_width,
    }])
    classe = int(modele.predict(X)[0])
    proba = float(modele.predict_proba(X)[0].max())
    return Prediction(espece=ESPECES[classe], probabilite=round(proba, 3),
                      version_modele=info["version"])
