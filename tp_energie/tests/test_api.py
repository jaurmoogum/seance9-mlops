"""
TP séance 9 — Partie 3 : tests automatiques de l'API.

Lancement :
    pytest -v
"""
import os

os.environ["API_KEY"] = "cle-de-test"

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402

client = TestClient(app)
CLE = {"X-API-Key": "cle-de-test"}
VALIDE = {"temperature": 32, "humidite": 75, "nombre_occupants": 120, "jour_semaine": 2}


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["version_modele"]


def test_prediction_valide():
    r = client.post("/predict", json=VALIDE, headers=CLE)
    assert r.status_code == 200
    assert r.json()["unite"] == "kWh"
    assert 0 < r.json()["consommation_predite"] < 1000


def test_humidite_impossible_refusee():
    # PSEUDOCODE : envoyer une humidité de 120 % avec une clé valide → attendre 422
    donnees = {**VALIDE, "humidite": ____}  # ✏️ À COMPLÉTER
    r = client.post("/predict", json=donnees, headers=CLE)
    assert r.status_code == ____  # ✏️ À COMPLÉTER


def test_champ_manquant_refuse():
    # PSEUDOCODE : retirer la température → attendre 422
    donnees = {k: v for k, v in VALIDE.items() if k != "temperature"}
    r = client.post("/predict", json=donnees, headers=CLE)
    assert r.status_code == 422


def test_mauvaise_cle_refusee():
    # PSEUDOCODE : envoyer des données valides avec une MAUVAISE clé → attendre 401
    r = client.post("/predict", json=VALIDE, headers={"X-API-Key": ____})  # ✏️ À COMPLÉTER
    assert r.status_code == ____  # ✏️ À COMPLÉTER
