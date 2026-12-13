# Séance 9 — Démo guidée : de l'expérience MLflow au conteneur Docker

Nous suivons ensemble le chemin d'un modèle, du notebook à la production :

```
entraîner (MLflow) → comparer → choisir une version → exporter → API → tests → image Docker → conteneur
```

**Copier les commandes :** cliquez sur l'icône de copie à droite de chaque cadre, collez dans le terminal
(**Ctrl + V** sous Windows, **Cmd + V** sur Mac, ou **Ctrl + Shift + V**), puis **Entrée**.
Une commande à la fois : attendez qu'elle se termine avant la suivante.

---

## Étape 0 — Vérifier l'environnement

```bash
cd demo_iris
```
```bash
python --version
```
```bash
docker --version
```
```bash
python -c "import mlflow, sklearn; print(mlflow.__version__, sklearn.__version__)"
```

✅ `Python 3.12…`, une version de Docker, puis `3.18.1 1.9.1`.

⚠️ `No module named 'mlflow'` : attendez la fin de l'installation ou lancez `pip install -r ../requirements.txt`.
`docker: command not found` : supprimez le Codespace et recréez-le depuis votre dépôt.

## Étape 1 — Trois expériences suivies par MLflow

```bash
python entrainer.py --n-estimators 5 --max-depth 1
```
```bash
python entrainer.py --n-estimators 50 --max-depth 3
```
```bash
python entrainer.py --n-estimators 200 --max-depth 10
```

✅ Exactitude `0.667`, puis `0.983`, puis `0.967` ; versions `1`, `2`, `3` du modèle `iris-classifieur`.

## Étape 2 — Comparer les runs dans l'interface MLflow

```bash
bash mlflow_ui.sh
```

✅ Cliquez **Open in Browser** (ou onglet **PORTS** → ligne 5000 → icône globe), puis :

1. En haut à gauche, cliquez **Model training** (l'interface s'ouvre en mode *GenAI*).
2. Fermez le panneau **MLflow Assistant** à droite.
3. **Experiments → demo-iris** : les 3 runs.
4. Cochez la case de la ligne d'en-tête → **Compare** : paramètres et métriques côte à côte.
5. Menu de gauche **Model registry → iris-classifieur** : versions 1, 2 et 3.

❓ Quelle version déployer ? Pourquoi pas la plus complexe ?

> **Avant l'étape suivante :** revenez au terminal et appuyez sur **Ctrl + C**.

## Étape 3 — Exporter la version choisie

```bash
python exporter_modele.py --version 2
```
```bash
cat modele/info_modele.json
```

✅ `Modèle iris-classifieur v2 exporté dans modele/`, puis une fiche avec `"version": "2"`, le `run_id`,
les paramètres, les métriques et `"version_sklearn": "1.9.1"`.

## Étape 4 — Lancer l'API et la tester

```bash
export API_KEY=demo-secret
```
```bash
uvicorn app.main:app --port 8000
```

✅ Cliquez **Open in Browser** et ajoutez `/docs` à la fin de l'adresse.

- **GET /health → Try it out → Execute** : `"version_modele": "2"`.
- **POST /predict → Try it out**, tapez `demo-secret` dans le champ `x-api-key`, collez ce corps, **Execute** :
  `virginica`, probabilité `0.978`.

```json
{"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.2, "petal_width": 2.3}
```

- Videz le champ de la clé → **401**. Remettez-la et mettez `"petal_length": -5` → **422**.

> **Avant l'étape suivante :** revenez au terminal et appuyez sur **Ctrl + C**.

## Étape 5 — Tests automatiques

```bash
pytest -v
```

✅ `4 passed` : santé, prédiction valide, entrée invalide (422), absence de clé (401).

## Étape 6 — Construire l'image Docker

Le point final de `docker build` est obligatoire : il désigne le dossier courant.

```bash
docker build -t iris-api:v2 .
```
```bash
docker images
```

✅ Étapes `[1/7]`, `[2/7]`… (1 à 3 minutes la première fois), puis `iris-api` avec le tag `v2`.

⚠️ `COPY failed … modele` : faites l'étape 3. `Cannot connect to the Docker daemon` : attendez 30 secondes.

## Étape 7 — Lancer le conteneur et le tester

```bash
docker run -d --name iris -p 8000:8000 -e API_KEY=demo-secret iris-api:v2
```
```bash
docker ps
```
Attendez 5 secondes que l'API démarre dans le conteneur :
```bash
sleep 5
```
```bash
curl http://localhost:8000/health
```
```bash
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -H "X-API-Key: demo-secret" -d '{"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.2, "petal_width": 2.3}'
```

✅ Mêmes réponses qu'à l'étape 4.

⚠️ `curl: (52) Empty reply` ou `(56) Connection reset` : l'API démarrait encore, attendez et relancez le `curl`.
`port is already allocated` : l'API de l'étape 4 tourne encore → **Ctrl + C** dans son terminal,
puis `docker rm -f iris` et recommencez.

## Étape 8 — Observer la sécurité, puis nettoyer

```bash
docker exec iris whoami
```
```bash
docker exec iris ls /app
```
```bash
docker run --rm iris-api:v2
```
```bash
docker stop iris
```
```bash
docker rm iris
```

✅ `appuser` (pas administrateur) ; seulement `app`, `modele` et `requirements-api.txt` dans l'image ; le conteneur lancé
**sans** clé s'arrête aussitôt avec un long message d'erreur dont la **dernière ligne** dit `API_KEY absente` : c'est voulu.

> **Avant la pause :** lancez `docker pull python:3.12-slim`.
