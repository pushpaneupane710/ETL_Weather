
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Weather API settings
API_URL = "https://api.open-meteo.com/v1/forecast"
LATITUDE = 55.6761
LONGITUDE = 12.5683
LOCATION = "Copenhagen"
TIMEZONE = "Europe/Copenhagen"
FORECAST_DAYS = 7

# Data folders
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
LOG_DIR = BASE_DIR / "logs"

# SQLite database
DATABASE_PATH = DATA_DIR / "weather.db"

# Create folders automatically
for folder in [RAW_DATA_DIR, LOG_DIR]:
    folder.mkdir(parents=True, exist_ok=True)
