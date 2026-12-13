"""
TP séance 9 — Partie 1 : entraîner et suivre les expériences avec MLflow.

Exemples :
    python entrainer.py --modele lineaire
    python entrainer.py --modele foret --n-estimators 30 --max-depth 4
"""
import argparse
import os
import tempfile

import joblib
import mlflow
import mlflow.sklearn
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

from donnees import CIBLE, VARIABLES, generer_donnees

NOM_MODELE = "energie-consommation"
GRAINE = 42

# --- 1. Hyperparamètres en ligne de commande (fourni) ---------------------------
parser = argparse.ArgumentParser()
parser.add_argument("--modele", choices=["lineaire", "foret"], required=True)
parser.add_argument("--n-estimators", type=int, default=100)
parser.add_argument("--max-depth", type=int, default=None)
parser.add_argument("--auteur", default="etudiant", help="Votre prénom (tag MLflow)")
args = parser.parse_args()

# --- 2. Configurer MLflow ------------------------------------------------------------
# PSEUDOCODE
#   utiliser la base SQLite locale "mlflow.db" comme stockage de suivi
#   créer / sélectionner l'expérience "energie-batiment"
mlflow.____("sqlite:///mlflow.db")  # ✏️ À COMPLÉTER
mlflow.set_experiment(____)  # ✏️ À COMPLÉTER

# --- 3. Données et séparation (fourni) --------------------------------------------
df = generer_donnees(graine=GRAINE)
X, y = df[VARIABLES], df[CIBLE]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=GRAINE)

# --- 4. Choisir le modèle (fourni) -------------------------------------------------
if args.modele == "lineaire":
    modele = LinearRegression()
    parametres = {"modele": "lineaire"}
else:
    modele = RandomForestRegressor(
        n_estimators=args.n_estimators, max_depth=args.max_depth, random_state=GRAINE
    )
    parametres = {"modele": "foret", "n_estimators": args.n_estimators,
                  "max_depth": args.max_depth}

# --- 5. Entraîner, mesurer et tout enregistrer dans un run ---------------------------
# PSEUDOCODE
#   DÉMARRER un run MLflow
#       entraîner le modèle, prédire sur le jeu de test
#       calculer MAE, RMSE et R²
#       mesurer la taille du modèle sauvegardé (en Ko)
#       ENREGISTRER : paramètres + graine, métriques, tag "auteur"
#       ENREGISTRER le modèle ET l'inscrire dans le registre sous NOM_MODELE
with mlflow.____() as run:  # ✏️ À COMPLÉTER
    modele.fit(X_train, y_train)
    y_pred = modele.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = float(np.sqrt(mean_squared_error(y_test, y_pred)))
    r2 = r2_score(y_test, y_pred)

    # Taille du modèle sur disque : un critère de déploiement, pas seulement de précision
    with tempfile.TemporaryDirectory() as dossier:
        chemin = os.path.join(dossier, "m.joblib")
        joblib.dump(modele, chemin)
        taille_ko = os.path.getsize(chemin) / 1024

    mlflow.____(parametres)  # ✏️ À COMPLÉTER
    mlflow.log_param("graine", GRAINE)
    mlflow.____("mae", mae)  # ✏️ À COMPLÉTER
    mlflow.log_metric("rmse", rmse)
    mlflow.log_metric(____, r2)  # ✏️ À COMPLÉTER
    mlflow.log_metric("taille_modele_ko", taille_ko)
    mlflow.set_tag("auteur", args.auteur)

    infos = mlflow.sklearn.log_model(
        sk_model=modele,
        name="modele",
        input_example=X_train.head(3),
        registered_model_name=____,  # ✏️ À COMPLÉTER
        skops_trusted_types=["sklearn.tree._tree.Tree"],  # type interne accepté (arbres)
    )

print(f"Run ID   : {run.info.run_id}")
print(f"MAE      : {mae:.2f} kWh | RMSE : {rmse:.2f} | R² : {r2:.3f}")
print(f"Taille   : {taille_ko:.0f} Ko")
print(f"Version  : {infos.registered_model_version}")
