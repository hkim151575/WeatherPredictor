# src/preprocessing/clean.py
import pandas as pd
from pathlib import Path
from src.utils.config import DATA_PROCESSED

def json_to_hourly_dataframe(json_data: dict) -> pd.DataFrame:
    hourly = json_data.get("hourly", {})
    if not hourly:
        raise ValueError("No 'hourly' field in JSON")

    df = pd.DataFrame(hourly)
    df['time'] = pd.to_datetime(df['time'])
    df = df.sort_values('time').reset_index(drop=True)
    return df

def save_processed(df: pd.DataFrame, name="processed_hourly.csv"):
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    path = DATA_PROCESSED / name
    df.to_csv(path, index=False)
    print("Saved processed data to", path)

if __name__ == "__main__":
    import json, glob
    raw_path = Path(__file__).resolve().parents[2] / "data" / "raw"
    files = sorted(raw_path.glob("*.json"))
    if not files:
        raise SystemExit("No JSON files in data/raw")

    with open(files[-1], "r", encoding="utf8") as f:
        data = json.load(f)

    df = json_to_hourly_dataframe(data)
    save_processed(df)
    print(df.head())
