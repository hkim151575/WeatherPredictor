from pathlib import Path

# base project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# data folders
DATA_DIR = BASE_DIR / "data"
DATA_RAW = DATA_DIR / "raw"
DATA_PROCESSED = DATA_DIR / "processed"

# models folder
MODELS_DIR = BASE_DIR / "models"

# API info
OPEN_METEO_BASE = "https://api.open-meteo.com/v1/forecast"
OPEN_METEO_PARAMS = {
    "latitude": 33.5731,      # Rabat example
    "longitude": -7.5898,
    "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,rain",
    "forecast_days": 16,
    "timezone": "GMT"
}

# ensure directories exist
DATA_RAW.mkdir(parents=True, exist_ok=True)
DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)
