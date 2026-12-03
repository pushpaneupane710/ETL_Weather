

from pathlib import Path

# ==========================================
# PROJECT DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

# ==========================================
# OPEN-METEO API ENDPOINTS
# ==========================================

GEOCODING_API_URL = (
    "https://geocoding-api.open-meteo.com/v1/search"
)

FORECAST_API_URL = (
    "https://api.open-meteo.com/v1/forecast"
)

ARCHIVE_API_URL = (
    "https://archive-api.open-meteo.com/v1/archive"
)

# ==========================================
# WEATHER VARIABLES
# ==========================================

HOURLY_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "precipitation",
    "rain",
    "snowfall",
    "weather_code",
    "wind_speed_10m"
]

# ==========================================
# API SETTINGS
# ==========================================

REQUEST_TIMEOUT = 30

MAX_FORECAST_DAYS = 16
MAX_PAST_DAYS = 92

# ==========================================
# DATA DIRECTORIES
# ==========================================

DATA_DIR = BASE_DIR / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

LOG_DIR = BASE_DIR / "logs"

# ==========================================
# SQLITE DATABASE
# ==========================================

DATABASE_PATH = DATA_DIR / "weather.db"

# ==========================================
# CREATE DIRECTORIES AUTOMATICALLY
# ==========================================

for folder in [RAW_DATA_DIR, LOG_DIR]:
    folder.mkdir(parents=True, exist_ok=True)
