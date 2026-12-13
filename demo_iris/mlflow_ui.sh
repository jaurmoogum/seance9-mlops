#!/usr/bin/env bash
# Lance l'interface web de MLflow sur le port 5000.
# Les options --allowed-hosts et --cors-allowed-origins autorisent l'adresse
# fournie par GitHub Codespaces (*.app.github.dev). En local, localhost suffit.
mlflow ui \
  --backend-store-uri sqlite:///mlflow.db \
  --port 5000 \
  --allowed-hosts "*.app.github.dev,localhost:*,127.0.0.1:*" \
  --cors-allowed-origins "https://*.app.github.dev"
