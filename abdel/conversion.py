import pandas as pd

cars = pd.read_csv("cars_original.csv")

# Supprimer les 6 voitures avec une puissance estimée
cars = cars[cars["horsepower_imputed"] == False]

# Créer les 6 colonnes demandées
cars = pd.DataFrame({
    "name": cars["car_name"],
    "year": cars["model_year"],
    "weight": (cars["weight"] * 0.45359237).round().astype(int),
    "horsepower": cars["horsepower"],
    "cylinders": (cars["displacement"] * 16.387064).round().astype(int),
    "conso_l100km": (235.214583 / cars["mpg"]).round(1)
})

# Enregistrer le nouveau fichier
cars.to_csv("cars.csv", index=False)

# Vérifier le résultat
print(cars.shape)
print(cars.head())