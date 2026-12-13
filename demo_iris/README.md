# Démo guidée — de l'expérience MLflow au conteneur Docker (Iris)

Nous suivons ensemble le chemin d'un modèle, du notebook à la production :

```
entraîner (MLflow) → comparer → choisir une version → exporter → API → tests → image Docker → conteneur
```

Toutes les commandes se lancent dans le **terminal**, depuis le dossier `demo_iris` :

```bash
cd demo_iris
```

---

## Étape 0 — Vérifier l'environnement

```bash
python --version          # Python 3.12.x
docker --version          # Docker version ...
python -c "import mlflow, sklearn; print(mlflow.__version__, sklearn.__version__)"
```

## Étape 1 — Trois expériences suivies par MLflow

```bash
python entrainer.py --n-estimators 5   --max-depth 1
python entrainer.py --n-estimators 50  --max-depth 3
python entrainer.py --n-estimators 200 --max-depth 10
```

Chaque commande crée un **run** et une nouvelle **version** du modèle `iris-classifieur`.

## Étape 2 — Comparer les runs dans l'interface MLflow

```bash
bash mlflow_ui.sh
```

Ouvrez le port **5000** (onglet *PORTS* dans Codespaces, ou http://localhost:5000 en local).

1. En haut à gauche, cliquez sur **Model training** (l'interface s'ouvre en mode *GenAI*).
2. **Experiments → demo-iris** : la liste des 3 runs.
3. Cochez la case d'en-tête (tous les runs) → **Compare** : paramètres et métriques côte à côte.
4. Menu de gauche **Model registry → iris-classifieur** : les versions 1, 2 et 3.

> Arrêtez l'interface avec **Ctrl + C** avant de continuer.

❓ Quelle version choisissez-vous ? Pourquoi pas la plus complexe ?

## Étape 3 — Exporter la version choisie

```bash
python exporter_modele.py --version 2
cat modele/info_modele.json
```

## Étape 4 — Lancer l'API en local

```bash
export API_KEY=demo-secret
uvicorn app.main:app --port 8000
```

Ouvrez le port **8000** et ajoutez `/docs` à l'adresse (Swagger). Testez `/health`, puis `/predict`
(bouton **Authorize** inutile : saisissez la clé dans le champ `x-api-key`).

> Arrêtez l'API avec **Ctrl + C**.

## Étape 5 — Tests automatiques

```bash
pytest -v
```

4 tests doivent passer : santé, prédiction valide, entrée invalide (422), absence de clé (401).

## Étape 6 — Construire l'image Docker

```bash
docker build -t iris-api:v2 .
docker images
```

## Étape 7 — Lancer le conteneur et le tester

```bash
docker run -d --name iris -p 8000:8000 -e API_KEY=demo-secret iris-api:v2
docker ps
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" -H "X-API-Key: demo-secret" \
  -d '{"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.2, "petal_width": 2.3}'
```

## Étape 8 — Observer, puis nettoyer

```bash
docker logs iris                 # journaux de l'API
docker exec iris whoami          # appuser : pas root
docker stop iris && docker rm iris
```
