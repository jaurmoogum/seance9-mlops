"""
Démo séance 9 — Étape 2 : exporter UNE version précise du registre MLflow.

On récupère la version choisie (ex. : 2) et on l'enregistre dans le dossier modele/,
avec une fiche d'identité (info_modele.json). C'est ce dossier, et lui seul,
qui sera copié dans l'image Docker.

Exemple :
    python exporter_modele.py --version 2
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

NOM_MODELE = "iris-classifieur"

parser = argparse.ArgumentParser(description="Exporte une version du registre MLflow")
parser.add_argument("--version", required=True, help="Numéro de version à exporter (ex. : 2)")
args = parser.parse_args()

mlflow.set_tracking_uri("sqlite:///mlflow.db")
client = MlflowClient()

# 1. Charger le modèle depuis le registre : l'adresse models:/<nom>/<version>
modele = mlflow.sklearn.load_model(f"models:/{NOM_MODELE}/{args.version}")

# 2. Retrouver le run qui a produit cette version, pour la traçabilité
version = client.get_model_version(NOM_MODELE, args.version)
run = client.get_run(version.run_id)

# 3. Sauvegarder le modèle et sa fiche d'identité dans modele/
dossier = Path("modele")
dossier.mkdir(exist_ok=True)
joblib.dump(modele, dossier / "modele.joblib")

fiche = {
    "nom": NOM_MODELE,
    "version": str(args.version),
    "run_id": version.run_id,
    "parametres": run.data.params,
    "metriques": run.data.metrics,
    "version_sklearn": sklearn.__version__,
    "date_export": datetime.now(timezone.utc).isoformat(timespec="seconds"),
}
(dossier / "info_modele.json").write_text(json.dumps(fiche, indent=2, ensure_ascii=False))

print(f"Modèle {NOM_MODELE} v{args.version} exporté dans {dossier}/")
print(json.dumps(fiche, indent=2, ensure_ascii=False))
