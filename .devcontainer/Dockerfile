# Image de base Python 3.12 pour Codespaces.
# Correctif : la source de paquets « yarn » (outil JavaScript, inutile ici) a une clé de
# signature expirée, ce qui fait échouer l'installation de Docker. On la retire.
FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm
RUN rm -f /etc/apt/sources.list.d/yarn.list /etc/apt/keyrings/yarn-archive-keyring.gpg
