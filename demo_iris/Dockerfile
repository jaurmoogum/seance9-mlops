# Démo séance 9 — Étape 5 : la recette de l'image Docker de l'API Iris

# 1. Image de base : Linux minimal + Python 3.12 (même version que l'environnement de dev)
FROM python:3.12-slim

# 2. Dossier de travail dans le conteneur
WORKDIR /app

# 3. Dépendances d'abord : cette couche reste en cache tant que le fichier ne change pas
COPY requirements-api.txt .
RUN pip install --no-cache-dir -r requirements-api.txt

# 4. Puis le code et le modèle exporté (pas de base MLflow, pas de tests, pas de secret)
COPY app/ app/
COPY modele/ modele/

# 5. Sécurité : l'application ne tourne pas en administrateur (root)
RUN useradd --create-home appuser
USER appuser

# 6. Documentation : l'API écoute sur le port 8000
EXPOSE 8000

# 7. Commande lancée au démarrage du conteneur
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
