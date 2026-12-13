"""
Démo séance 9 — Étape 1 : entraîner un modèle et l'enregistrer dans MLflow.

Chaque exécution de ce script crée un « run » MLflow qui enregistre :
  - les paramètres (hyperparamètres choisis),
  - les métriques (exactitude, F1),
  - les artefacts (le modèle, la matrice de confusion),
puis inscrit le modèle dans le registre sous une nouvelle version.

Exemples :
    python entrainer.py --n-estimators 5 --max-depth 1
    python entrainer.py --n-estimators 50 --max-depth 3
"""
import argparse

import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split

# --- 1. Lire les hyperparamètres passés en ligne de commande -----------------
parser = argparse.ArgumentParser(description="Entraîne un classifieur Iris suivi par MLflow")
parser.add_argument("--n-estimators", type=int, default=50, help="Nombre d'arbres de la forêt")
parser.add_argument("--max-depth", type=int, default=3, help="Profondeur maximale de chaque arbre")
args = parser.parse_args()

# --- 2. Dire à MLflow où stocker les expériences -------------------------------
# Une petite base SQLite locale (fichier mlflow.db) contient les runs et le registre.
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("demo-iris")

# --- 3. Préparer les données ---------------------------------------------------
# random_state fixé : la même séparation à chaque exécution (reproductibilité).
X, y = load_iris(return_X_y=True, as_frame=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.4, random_state=0, stratify=y
)

# --- 4. Entraîner et évaluer, à l'intérieur d'un run MLflow ----------------------
with mlflow.start_run() as run:
    modele = RandomForestClassifier(
        n_estimators=args.n_estimators, max_depth=args.max_depth, random_state=42
    )
    modele.fit(X_train, y_train)
    y_pred = modele.predict(X_test)

    exactitude = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, average="macro")

    # Paramètres : ce que NOUS avons choisi
    mlflow.log_param("n_estimators", args.n_estimators)
    mlflow.log_param("max_depth", args.max_depth)
    mlflow.log_param("random_state", 42)
    mlflow.log_param("test_size", 0.4)

    # Métriques : ce que nous avons MESURÉ
    mlflow.log_metric("exactitude", exactitude)
    mlflow.log_metric("f1_macro", f1)

    # Artefact : la matrice de confusion, enregistrée comme fichier JSON
    mlflow.log_dict(
        {"matrice_confusion": confusion_matrix(y_test, y_pred).tolist()},
        "matrice_confusion.json",
    )

    # Modèle : enregistré comme artefact ET inscrit dans le registre (nouvelle version).
    # MLflow sauvegarde le modèle au format sécurisé « skops » : on déclare explicitement
    # le seul type interne de scikit-learn que l'on accepte de recharger (les arbres).
    infos = mlflow.sklearn.log_model(
        sk_model=modele,
        name="modele",
        input_example=X_train.head(3),
        registered_model_name="iris-classifieur",
        skops_trusted_types=["sklearn.tree._tree.Tree"],
    )

    print(f"Run ID          : {run.info.run_id}")
    print(f"Exactitude      : {exactitude:.3f}")
    print(f"F1 macro        : {f1:.3f}")
    print(f"Version inscrite: {infos.registered_model_version}")
