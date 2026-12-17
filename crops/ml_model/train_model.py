
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Project folder location
BASE_DIR = Path(__file__).resolve().parents[2]

# Load dataset
dataset_path = BASE_DIR / "dataset" / "Crop_recommendation.csv"

df = pd.read_csv(dataset_path)
print("Dataset Shape:", df.shape)

print("\nAvailable Crops:")
print(sorted(df['label'].unique()))

print("\nCrop Counts:")
print(df['label'].value_counts())

# Input features
X = df[['N', 'P', 'K', 'temperature',
        'humidity', 'ph', 'rainfall']]

# Target output
y = df['label']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Test model
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Model Training Completed!")
print("Model Accuracy:", accuracy * 100)

# Save trained model
model_path = Path(__file__).resolve().parent / "crop_model.pkl"

joblib.dump(model, model_path)

print("Model saved successfully!")
print("Saved at:", model_path)