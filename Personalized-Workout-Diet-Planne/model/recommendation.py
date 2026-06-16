import pandas as pd

def get_recommendation(age, gender, goal):
    
    df = pd.read_csv("dataset.csv")

    if age <= 25:
        age_group = "18-25"
    else:
        age_group = "26-40"

    result = df[
        (df["Age"] == age_group) &
        (df["Gender"] == gender) &
        (df["Goal"] == goal)
    ]

    if not result.empty:
        workout = result.iloc[0]["Workout"]
        diet = result.iloc[0]["Diet"]

        return workout, diet

    return "No Workout Found", "No Diet Found"