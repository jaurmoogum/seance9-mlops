# TP séance 9 — Partie 4 : image Docker de l'API Énergie
# PSEUDOCODE
#   partir de python 3.12 « slim »
#   se placer dans /app
#   copier requirements-api.txt PUIS installer les dépendances (couche mise en cache)
#   copier le code (app/) et le modèle exporté (modele/)
#   créer un utilisateur non administrateur et l'utiliser
#   documenter le port 8000 et lancer uvicorn
# Version étudiant : remplacez chaque ____ (instruction Docker ou valeur).

____ python:3.12-slim
____ /app

COPY requirements-api.txt .
RUN pip install --no-cache-dir -r ____

COPY app/ app/
COPY ____ modele/

RUN useradd --create-home appuser
____ appuser

EXPOSE ____
CMD ["uvicorn", "app.main:app", "--host", "____", "--port", "8000"]
