"""
TP séance 9 — Partie 2 : exporter la version choisie depuis le registre MLflow.

Exemple :
    python exporter_modele.py --version 3
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import mlflow
import mlflow.sklearn
import sklearn
from mlflow import MlflowClient

NOM_MODELE = "energie-consommation"

parser = argparse.ArgumentParser()
parser.add_argument("--version", required=True, help="Numéro de version à exporter")
args = parser.parse_args()

mlflow.set_tracking_uri("sqlite:///mlflow.db")
client = MlflowClient()

# PSEUDOCODE
#   charger le modèle depuis l'adresse du registre  models:/<NOM_MODELE>/<version>
#   récupérer la fiche de cette version, puis le run qui l'a produite
modele = mlflow.sklearn.load_model(f"____:/{NOM_MODELE}/{args.version}")  # ✏️ À COMPLÉTER
version = client.get_model_version(NOM_MODELE, args.version)
run = client.get_run(version.____)  # ✏️ À COMPLÉTER

# PSEUDOCODE
#   créer le dossier modele/
#   y sauvegarder le modèle (joblib) et une fiche d'identité JSON :
#   nom, version, run_id, paramètres, métriques, version de scikit-learn, date
dossier = Path("modele")
dossier.mkdir(exist_ok=True)
joblib.____(modele, dossier / "modele.joblib")  # ✏️ À COMPLÉTER

fiche = {
    "nom": NOM_MODELE,
    "version": str(args.version),
    "run_id": version.run_id,
    "parametres": run.data.params,
    "metriques": run.data.metrics,
    "version_sklearn": ____,  # ✏️ À COMPLÉTER
    "date_export": datetime.now(timezone.utc).isoformat(timespec="seconds"),
}
(dossier / "info_modele.json").write_text(json.dumps(fiche, indent=2, ensure_ascii=False))
print(f"Modèle {NOM_MODELE} v{args.version} exporté dans {dossier}/")
print(json.dumps(fiche, indent=2, ensure_ascii=False))
