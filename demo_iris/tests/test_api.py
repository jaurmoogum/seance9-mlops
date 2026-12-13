"""
Démo séance 9 — Étape 4 : tests automatiques de l'API.

Lancement (depuis le dossier demo_iris) :
    pytest -v
"""
import os

# La clé doit exister AVANT d'importer l'application (sinon elle refuse de démarrer)
os.environ["API_KEY"] = "cle-de-test"

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402

client = TestClient(app)
CLE = {"X-API-Key": "cle-de-test"}
FLEUR_VALIDE = {"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}


def test_health_donne_la_version():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["version_modele"]  # une version est bien annoncée


def test_prediction_valide():
    r = client.post("/predict", json=FLEUR_VALIDE, headers=CLE)
    assert r.status_code == 200
    assert r.json()["espece"] == "setosa"


def test_entree_invalide_refusee():
    fleur = {**FLEUR_VALIDE, "petal_length": -3}  # longueur négative : impossible
    r = client.post("/predict", json=fleur, headers=CLE)
    assert r.status_code == 422


def test_sans_cle_refuse():
    r = client.post("/predict", json=FLEUR_VALIDE)
    assert r.status_code == 401
