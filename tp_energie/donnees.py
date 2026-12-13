"""
TP séance 9 — Données de consommation énergétique (fictives, simulées).

Même scénario que la séance 8 : prédire la consommation d'un bâtiment (kWh)
à partir de la température, de l'humidité, du nombre d'occupants et du jour.
Ce fichier est fourni complet : vous n'avez rien à modifier.
"""
import numpy as np
import pandas as pd

VARIABLES = ["temperature", "humidite", "nombre_occupants", "jour_semaine"]
CIBLE = "consommation_kwh"


def generer_donnees(n: int = 2000, graine: int = 42) -> pd.DataFrame:
    """Génère n relevés simulés. La graine rend la génération reproductible."""
    rng = np.random.default_rng(graine)
    temperature = rng.uniform(-5, 40, n)
    humidite = rng.uniform(20, 100, n)
    occupants = rng.integers(0, 301, n)
    jour = rng.integers(0, 7, n)  # 0 = lundi … 6 = dimanche

    consommation = (
        60
        + 0.45 * occupants
        + 2.8 * np.abs(temperature - 21)                     # chauffage ou climatisation
        + 0.04 * np.maximum(temperature - 25, 0) * humidite   # climatisation par temps lourd
        - 25 * (jour >= 5)                                   # week-end
        + rng.normal(0, 8, n)                                # bruit de mesure
    )
    return pd.DataFrame({
        "temperature": temperature.round(1),
        "humidite": humidite.round(1),
        "nombre_occupants": occupants,
        "jour_semaine": jour,
        CIBLE: consommation.round(1),
    })
