import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
df = pd.read_csv("data/hour.csv")

# Remove columns we don't need
df = df.drop(["dteday"], axis=1)

# Target column
target = "cnt"

# Features and labels
X = df.drop([target], axis=1)
y = df[target]

# Train model
model = RandomForestRegressor()

model.fit(X, y)

# Save model
joblib.dump(model, "bike_model.joblib")

print("Model trained and saved!")