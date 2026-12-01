import pandas as pd

# Lire les données originales
colonnes = [
    "mpg", "nb_cylindres", "displacement",
    "horsepower", "weight", "acceleration",
    "year", "origin", "name"
]

cars = pd.read_csv(
    "auto-mpg.data",
    sep=r"\s+",
    names=colonnes,
    na_values="?"
)

# Supprimer les données manquantes
cars = cars.dropna()

# Convertir les unités
cars["year"] = cars["year"] + 1900
cars["weight"] = (cars["weight"] * 0.45359237).round().astype(int)
cars["cylinders"] = (cars["displacement"] * 16.387064).round().astype(int)
cars["conso_l100km"] = (235.215 / cars["mpg"]).round(1)

# Garder les six colonnes demandées
cars = cars[
    ["name", "year", "weight", "horsepower",
     "cylinders", "conso_l100km"]
]

# Créer le fichier CSV
cars.to_csv("cars.csv", index=False)

# Vérifier le résultat