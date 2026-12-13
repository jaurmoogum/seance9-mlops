# Séance 9 — Atelier déploiement et MLOps (Docker, MLflow)

Mastère 2 EADL · BC05-FM07 · 14 décembre 2026

| Dossier | Contenu |
|---|---|
| `demo_iris/` | Démo guidée, faite ensemble avec l'enseignant |
| `tp_energie/` | TP individuel, à compléter (voir `tp_energie/README.md`) |

## Démarrer (GitHub Codespaces)

1. Sur la page du dépôt : **Use this template → Create a new repository** (dans votre compte).
2. Dans votre nouveau dépôt : **Code → Codespaces → Create codespace on main**.
3. Patientez 3 à 5 minutes : Python 3.12, Docker et toutes les bibliothèques s'installent automatiquement.
4. Ouvrez un terminal (**Ctrl + `**) et vérifiez :

```bash
python --version && docker --version && python -c "import mlflow; print('MLflow', mlflow.__version__)"
```

## Alternative : sur votre ordinateur

Installez Python 3.12 et Docker Desktop, puis dans le dossier du dépôt :

```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

Les adresses `localhost:5000` (MLflow) et `localhost:8000` (API) remplacent l'onglet *PORTS* de Codespaces.
