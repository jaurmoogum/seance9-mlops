"""
TP séance 9 — Partie 2 : l'API de prédiction de consommation (suite de la séance 8).

Lancement local (depuis le dossier du TP) :
    export API_KEY=ma-cle-secrete
    uvicorn app.main:app --port 8000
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

# --- 1. Charger le modèle exporté et sa fiche d'identité -----------------------------
DOSSIER_MODELE = Path(__file__).resolve().parent.parent / "modele"
modele = joblib.load(DOSSIER_MODELE / "modele.joblib")
info = json.loads((DOSSIER_MODELE / "info_modele.json").read_text())

# PSEUDOCODE
#   SI la version de scikit-learn installée ≠ celle de la fiche ALORS
#       refuser de démarrer (RuntimeError) avec un message clair
if info["version_sklearn"] ____ sklearn.__version__:  # ✏️ À COMPLÉTER
    raise RuntimeError(
        f"scikit-learn {sklearn.__version__} installé, modèle entraîné avec "
        f"{info['version_sklearn']} : alignez requirements-api.txt."
    )

# PSEUDOCODE
#   lire la clé dans la variable d'environnement API_KEY
#   SI elle est absente ALORS refuser de démarrer
API_KEY = os.environ.____("API_KEY")  # ✏️ À COMPLÉTER
if not API_KEY:
    raise RuntimeError("Variable d'environnement API_KEY absente : démarrage refusé.")

app = FastAPI(
    title="API Énergie — séance 9",
    description="Prédit la consommation d'un bâtiment (kWh).",
    version=info["version"],
)


# --- 2. Schémas (repris de la séance 8) --------------------------------------------------
class DonneesEnergie(BaseModel):
    temperature: float = Field(ge=-30, le=55, description="Température extérieure (°C)")
    humidite: float = Field(ge=0, le=____, description="Humidité relative (%)")  # ✏️ À COMPLÉTER
    nombre_occupants: int = Field(ge=____, le=1000, description="Personnes présentes")  # ✏️ À COMPLÉTER
    jour_semaine: int = Field(ge=0, le=____, description="0 = lundi … 6 = dimanche")  # ✏️ À COMPLÉTER


class Prediction(BaseModel):
    consommation_predite: float
    unite: str = "kWh"
    version_modele: str


# --- 3. Contrôle d'accès ----------------------------------------------------------------
# PSEUDOCODE
#   lire l'en-tête X-API-Key
#   SI absent ou différent de API_KEY ALORS erreur HTTP 401
def verifier_cle(x_api_key: str | None = Header(default=None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=____, detail="Clé API absente ou invalide")  # ✏️ À COMPLÉTER


# --- 4. Routes ------------------------------------------------------------------------------
@app.get("/", include_in_schema=False)
def accueil():
    """L'adresse de base ouvre directement la documentation interactive (Swagger)."""
    return RedirectResponse(url="/docs")


@app.get("/health")
def health():
    return {"statut": "ok", "modele": info["nom"], "version_modele": info[____]}  # ✏️ À COMPLÉTER


@app.post("/predict", response_model=Prediction, dependencies=[Depends(____)])  # ✏️ À COMPLÉTER
def predict(donnees: DonneesEnergie):
    # PSEUDOCODE
    #   transformer les données reçues en tableau à 1 ligne (mêmes colonnes qu'à l'entraînement)
    #   prédire, arrondir à 1 décimale, renvoyer avec la version du modèle
    X = pd.DataFrame([donnees.____()])  # ✏️ À COMPLÉTER
    valeur = float(modele.predict(X)[0])
    return Prediction(consommation_predite=round(valeur, 1), version_modele=info["version"])
