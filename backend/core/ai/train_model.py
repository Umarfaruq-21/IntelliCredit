import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle
import os

data = {
    "income": [20000, 50000, 30000, 70000, 10000, 40000, 60000],
    "debt": [5000, 2000, 7000, 1000, 9000, 3000, 1500],
    "default": [1, 0, 1, 0, 1, 0, 0]
}

df = pd.DataFrame(data)

X = df[["income", "debt"]]
y = df["default"]

model = LogisticRegression()
model.fit(X, y)

# Save model in SAME folder
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")

with open(model_path, "wb") as f:
    pickle.dump(model, f)

print("✅ Model saved inside core/ai/")