import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)

    X = cars[VARIABLES]
    y = cars[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    test = cars.loc[X_test.index]

    return modele, test


# Étape 4.2 - Nouvelle fonction

def read_propositions(text):
    try:
        proposition = float(text.replace(",", "."))

        if proposition > 0:
            return proposition

        return None

    except ValueError:
        return None


# Tests temporaires

def compare(proposition_player, proposition_ai, real_value):
    error_player = abs(proposition_player - real_value)
    error_ai = abs(proposition_ai - real_value)

    if error_player < error_ai:
        return "player"

    elif error_ai < error_player:
        return "ai"

    else:
        return "draw"
        
def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)

    score_player = 0
    score_ai = 0

    errors_player = []
    errors_ai = []
    
    round_number = 0

    for _, car in cars.iterrows():
        round_number += 1

        print(f"\nManche {round_number}")
        print(f"Voiture : {car['name']} ({car['year']})")
        print(f"Poids : {car['weight']} kg")
        print(f"Puissance : {car['horsepower']} ch")
        print(f"Cylindrée : {car['cylinders']} cm3")
           
           
        proposition_player = None

        while proposition_player is None:
            text = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(text)

            if proposition_player is None:
                print("Veuillez entrer un nombre strictement positif.")

        proposition_ai = modele.predict(
            pd.DataFrame([car[VARIABLES]]))[0]

        real_value = car[TARGET]

        winner = compare(proposition_player, proposition_ai, real_value)

        if winner == "player":
            score_player += 1
        elif winner == "ai":
            score_ai += 1

        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(proposition_ai - real_value))

        print(f"Vraie conso : {real_value:.2f} L/100 km")
        print(f"Vous : {proposition_player:.2f}")
        print(f"IA : {proposition_ai:.2f}")
        print(f"Gagnant : {winner}")
        print(f"Score : vous {score_player} - {score_ai} IA")
 
    mean_player = sum(errors_player) / len(errors_player)
    mean_ai = sum(errors_ai) / len(errors_ai)

    print("\nPartie terminée !")
    print(f"Votre erreur moyenne : {mean_player:.2f} L/100 km")
    print(f"Erreur moyenne de l'IA : {mean_ai:.2f} L/100 km")

if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)