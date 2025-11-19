# src/models/train_ml.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib
from pathlib import Path
from src.utils.config import DATA_PROCESSED, MODELS_DIR

def load_features():
    file = DATA_PROCESSED / "processed_features.csv"
    return pd.read_csv(file)

def train_model(df):
    X = df.drop(columns=["rain_label", "time"])  # input features
    y = df["rain_label"]  # target

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestClassifier(n_estimators=200)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, preds))
    print(classification_report(y_test, preds))

    # save
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODELS_DIR / "weather_rf.pkl")
    print("Model saved → models/weather_rf.pkl")

if __name__ == "__main__":
    df = load_features()
    train_model(df)
