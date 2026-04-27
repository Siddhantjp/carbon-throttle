import pandas as pd
import numpy as np

n = 1000

data = pd.DataFrame({
    "load_level": np.random.randint(0, 100, n),
    "traffic_density": np.random.randint(0, 100, n),
    "resource_availability": np.random.randint(0, 100, n),
    "delay_risk": np.random.randint(0, 100, n)
})

# Random labels (0,1,2 → 3 optimization strategies)
data["action"] = np.random.randint(0, 3, n)

data.to_csv("training_data.csv", index=False)
print("Mock data generated!")