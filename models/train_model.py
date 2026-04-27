import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("../data/training_data.csv")

X = data.drop("action", axis=1)
y = data["action"]

model = RandomForestClassifier(n_estimators=50)
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved!")