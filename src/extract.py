
import requests
import pandas as pd
from datetime import datetime

from config.settings import (
    API_URL,
    LATITUDE,
    LONGITUDE,
    TIMEZONE,
    FORECAST_DAYS,
    RAW_DATA_DIR
)


def extract_weather_data():

    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation",
            "precipitation_probability",
            "wind_speed_10m",
            "weather_code"
        ],
        "forecast_days": FORECAST_DAYS,
        "timezone": TIMEZONE
    }

    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()
    df = pd.DataFrame(data["hourly"])

    print(f"Extracted {len(df)} weather records.")

    return df


def save_raw_data(df):

    filename = datetime.now().strftime("weather_%Y%m%d_%H%M%S.csv")
    filepath = RAW_DATA_DIR / filename

    df.to_csv(filepath, index=False)

    print(f"Raw data saved: {filepath}")

    return filepath


if __name__ == "__main__":
    df = extract_weather_data()
    save_raw_data(df)

    print(df.head())
