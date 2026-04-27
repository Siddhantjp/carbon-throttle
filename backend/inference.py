import pickle
import numpy as np

with open("../models/model.pkl", "rb") as f:
    model = pickle.load(f)

def predict(data):
    features = np.array([[
        data["load_level"],
        data["traffic_density"],
        data["resource_availability"],
        data["delay_risk"]
    ]])

    pred = model.predict(features)[0]

    actions = {
        0: "Optimize Route",
        1: "Increase Resources",
        2: "Delay Adjustment"
    }

    return actions[pred]