# src/preprocessing/features.py

import pandas as pd
import numpy as np
from pathlib import Path
import glob
import json
from src.utils.config import DATA_PROCESSED

def load_processed_csv():
    """Load the cleaned hourly dataset."""
    files = sorted(glob.glob(str(DATA_PROCESSED / "processed_hourly.csv")))
    if not files:
        raise SystemExit("processed_hourly.csv not found in data/processed/")
    return pd.read_csv(files[-1], parse_dates=["time"])

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create ML-friendly features."""
    df = df.copy()

    # Time features
    df["hour"] = df["time"].dt.hour
    df["day"] = df["time"].dt.day
    df["month"] = df["time"].dt.month
    df["dayofweek"] = df["time"].dt.dayofweek

    # Rolling averages (moving mean)
    if "temperature_2m" in df.columns:
        df["temp_roll_3h"] = df["temperature_2m"].rolling(3).mean()
        df["temp_roll_6h"] = df["temperature_2m"].rolling(6).mean()

    # Binary rain label (0/1)
    if "precipitation" in df.columns:
        df["rain_label"] = (df["precipitation"] > 0).astype(int)
    else:
        raise ValueError("Column 'precipitation' not found in dataframe")

    df = df.dropna().reset_index(drop=True)
    return df

def save_features(df: pd.DataFrame, name="processed_features.csv"):
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    path = DATA_PROCESSED / name
    df.to_csv(path, index=False)
    print("Saved feature-engineered data to:", path)

if __name__ == "__main__":
    df = load_processed_csv()
    df_feat = create_features(df)
    save_features(df_feat)
    print(df_feat.head())
