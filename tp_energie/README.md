# TP individuel — Séance 9 : conteneuriser et tracer le modèle Énergie

**Durée : 1 h 35 · Travail individuel · Mastère 2 EADL · BC05-FM07 (C32, C33)**

## Contexte

En séance 8, vous avez servi le modèle de consommation énergétique avec FastAPI.
Le gestionnaire du bâtiment veut maintenant savoir **quel modèle tourne en production**,
**pourquoi il a été choisi**, et pouvoir le **déployer à l'identique** sur n'importe quel serveur.

Vous refaites le chemin de la démo Iris, seul, avec le scénario Énergie :

```
4 expériences MLflow → choix argumenté d'une version → export → API sécurisée → tests → image Docker → conteneur
```

Les données sont **fictives et simulées** (`donnees.py`, fourni complet).

## Règles

- Les fichiers à compléter contiennent des `____` marqués `# ✏️ À COMPLÉTER`. Le pseudocode juste au-dessus explique quoi écrire.
- Travaillez dans le dossier `tp_energie` : `cd tp_energie`
- Après chaque partie, faites la **✅ Vérification** avant de continuer.

---

## Partie 1 — Expériences MLflow (25 min) · `entrainer.py`

1. Complétez les 7 blancs de `entrainer.py`.
2. Lancez **4 expériences** (remplacez `Prenom` par votre prénom) :

```bash
python entrainer.py --modele lineaire                           --auteur Prenom
python entrainer.py --modele foret --n-estimators 30  --max-depth 4 --auteur Prenom
python entrainer.py --modele foret --n-estimators 100 --max-depth 8 --auteur Prenom
python entrainer.py --modele foret --n-estimators 300               --auteur Prenom
```

3. Ouvrez l'interface : `bash mlflow_ui.sh` (port 5000). Cliquez **Model training** en haut à gauche, puis
   **Experiments → energie-batiment**, cochez les 4 runs → **Compare** (MAE, R², **taille_modele_ko**). Arrêtez-la avec Ctrl + C.

**✅ Vérification :** 4 runs visibles, et 4 versions du modèle `energie-consommation` dans **Model registry**.

**✍️ RAPPORT.md, question 1 :** quelle version choisissez-vous ? Justifiez avec **au moins deux critères**
(pas seulement la meilleure MAE).

## Partie 2 — Exporter et servir (25 min) · `exporter_modele.py`, `app/main.py`

1. Complétez les 4 blancs de `exporter_modele.py`, puis exportez **votre** version :

```bash
python exporter_modele.py --version N        # N = la version choisie
```

2. Complétez les 9 blancs de `app/main.py` (schéma repris de la séance 8).
3. Lancez l'API et testez-la dans Swagger (port 8000, adresse + `/docs`) :

```bash
export API_KEY=ma-cle-secrete
uvicorn app.main:app --port 8000
```

**✅ Vérification :** `/health` affiche **votre** numéro de version ; `/predict` avec
`{"temperature": 32, "humidite": 75, "nombre_occupants": 120, "jour_semaine": 2}` renvoie une consommation en kWh.

## Partie 3 — Tests automatiques (15 min) · `tests/test_api.py`

Arrêtez l'API (Ctrl + C), complétez les 4 blancs, puis :

```bash
pytest -v
```

**✅ Vérification :** `5 passed`.

## Partie 4 — Image et conteneur Docker (20 min) · `Dockerfile`, `.dockerignore`

1. Complétez les 7 blancs du `Dockerfile` et les 3 blancs du `.dockerignore`.
2. Construisez l'image en la nommant avec **votre** version, puis lancez le conteneur :

```bash
docker build -t energie-api:vN .
docker run -d --name energie -p 8000:8000 -e API_KEY=ma-cle-secrete energie-api:vN
sleep 5
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" -H "X-API-Key: ma-cle-secrete" \
  -d '{"temperature": 32, "humidite": 75, "nombre_occupants": 120, "jour_semaine": 2}'
```

**✅ Vérification :**

```bash
docker exec energie whoami                 # doit afficher : appuser
docker exec energie ls /app                # app, modele, requirements-api.txt : PAS mlflow.db ni tests
docker run --rm energie-api:vN             # sans API_KEY : refus de démarrer (lire la dernière ligne)
```

## Partie 5 — Rapport (10 min) · `RAPPORT.md`

Répondez aux 4 questions de `RAPPORT.md`. Puis nettoyez : `docker stop energie && docker rm energie`.

---

## Livrables

1. Code complété (les 5 fichiers) + `RAPPORT.md` rempli.
2. Capture de l'écran *Compare* de MLflow avec vos 4 runs.
3. Sortie de `pytest -v` et de `curl /health` sur le conteneur.

## Bonus (si vous avez fini)

- **B1 — Retour arrière.** Construisez aussi `energie-api:v2`. Lancez v2 sur le port 8001 et votre version sur le port 8000.
  Comparez les prédictions. Quelle commande permettrait de revenir à v2 en 10 secondes si votre version posait problème ?
- **B2 — Surveillance.** Ajoutez une ligne `HEALTHCHECK` au Dockerfile (utilisez `python -c` avec `urllib.request`, car `curl`
  n'est pas installé dans l'image slim). Vérifiez l'état `healthy` avec `docker ps`.
- **B3 — Traçabilité.** Ajoutez une route `GET /model/info`, **protégée par la clé**, qui renvoie le `run_id`,
  les paramètres et les métriques de la fiche `info_modele.json`. Ajoutez un test qui vérifie qu'elle renvoie 401 sans clé.
