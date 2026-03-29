import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

data = {
    "height": [150,155,160,165,170,175,180,185,158,168,178,182],
    "weight": [45,50,55,65,70,80,90,100,48,72,85,95],
    "bmi":    [20,21,22,24,25,26,28,29,19,25,27,28],
    "category": [
        "Underweight","Underweight","Normal","Normal",
        "Normal","Overweight","Overweight","Obese",
        "Underweight","Normal","Overweight","Obese"
    ]
}

df = pd.DataFrame(data)

X = df[["height","weight","bmi"]]
y = df["category"]

model = DecisionTreeClassifier()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model Ready!")