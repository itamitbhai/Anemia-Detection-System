from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pandas as pd
import joblib

from utils.preprocess import load_dataset

# Load dataset
data = load_dataset()

# Convert Gender column into numeric
data["Gender"] = data["Gender"].map({
    "Male": 1,
    "Female": 0
})

# Features
X = data.drop("Result", axis=1)

# Target
y = data["Result"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, "anemia_model.pkl")

print("Model saved successfully!")