# src/data_collection/fetch_api.py
import requests
import json
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode
from src.utils.config import DATA_RAW, OPEN_METEO_BASE, OPEN_METEO_PARAMS

def fetch_open_meteo(params: dict = OPEN_METEO_PARAMS, save_raw: bool = True) -> dict:
    # Build URL
    url = OPEN_METEO_BASE + "?" + urlencode(params)
    resp = requests.get(url, timeout=20)
    resp.raise_for_status()
    data = resp.json()

    if save_raw:
        DATA_RAW.mkdir(parents=True, exist_ok=True)
        fname = DATA_RAW / f"open_meteo_{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}.json"
        with open(fname, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Saved raw JSON to {fname}")

    return data

if __name__ == "__main__":
    d = fetch_open_meteo()
    print("Keys in returned JSON:", list(d.keys()))
