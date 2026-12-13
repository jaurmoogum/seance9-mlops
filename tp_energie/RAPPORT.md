# Rapport — TP séance 9

**Nom :**  
**Version du modèle déployée :** energie-consommation v__  
**Run ID :**  

## Q1. Choix de la version (Partie 1)

Complétez le tableau à partir de l'écran *Compare* de MLflow :

| Version | Modèle | MAE (kWh) | R² | Taille (Ko) |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

Version choisie et justification (au moins deux critères) :

## Q2. Reproductibilité

Citez trois éléments de votre projet qui garantissent qu'un collègue obtiendra **exactement** le même modèle
et la même API que vous. Pour chacun, dites ce qui se passerait sans lui.

## Q3. Sécurité

Pourquoi la clé API est-elle passée avec `-e API_KEY=...` au lancement du conteneur, et non écrite dans le code
ou dans le Dockerfile ? Citez deux autres protections présentes dans votre projet.

## Q4. Lien avec UrbanHub

Pour le modèle de pollution de votre projet UrbanHub, quelles informations enregistreriez-vous dans MLflow
(paramètres, métriques, artefacts) ? Donnez au moins une métrique propre à votre cas.

---

## Audit croisé (si le temps le permet)

Échangez votre dépôt avec un camarade. Cochez ce que vous constatez **dans son projet** :

- [ ] 4 runs MLflow avec paramètres et métriques renseignés
- [ ] Version choisie justifiée par au moins deux critères
- [ ] `/health` annonce la bonne version
- [ ] `pytest -v` : 5 tests passent
- [ ] Le conteneur tourne avec l'utilisateur `appuser`
- [ ] Aucun secret ni `mlflow.db` dans l'image
- [ ] Le conteneur refuse de démarrer sans `API_KEY`

Auditeur : ________ · Remarque principale :
