
import requests
import pandas as pd

from datetime import date, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path

from config.settings import (
    FORECAST_API_URL,
    ARCHIVE_API_URL,
    HOURLY_VARIABLES,
    REQUEST_TIMEOUT,
    MAX_FORECAST_DAYS,
    MAX_PAST_DAYS,
    RAW_DATA_DIR
)


def fetch_weather_data(
    location_data,
    start_date,
    end_date
):

    latitude = location_data["latitude"]
    longitude = location_data["longitude"]
    timezone = location_data["timezone"]

    start = date.fromisoformat(start_date)
    end = date.fromisoformat(end_date)

    today = date.today()

    # Determine today's date in the selected location
    try:
        local_today = pd.Timestamp.now(
            tz=ZoneInfo(timezone)
        ).date()
    except Exception:
        local_today = today

    # Forecast API supports up to 92 past days
    # and 16 future days.
    forecast_cutoff = local_today - timedelta(
        days=MAX_PAST_DAYS
    )

    frames = []

    # ==========================================
    # PART 1: HISTORICAL WEATHER
    # ==========================================

    if start < forecast_cutoff:

        historical_end = min(
            end,
            forecast_cutoff - timedelta(days=1)
        )

        if start < date(1940, 1, 1):
            raise ValueError(
                "Historical Weather API supports "
                "data from 1940 onwards."
            )

        print("\nFetching historical weather data...")

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "start_date": start.isoformat(),
            "end_date": historical_end.isoformat(),
            "hourly": ",".join(HOURLY_VARIABLES),
            "timezone": timezone
        }

        response = requests.get(
            ARCHIVE_API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        if "hourly" not in data:
            raise ValueError(
                "Historical API returned no hourly data."
            )

        historical_df = pd.DataFrame(
            data["hourly"]
        )

        historical_df["source_api"] = "archive"

        frames.append(historical_df)

    # ==========================================
    # PART 2: RECENT PAST / CURRENT / FORECAST
    # ==========================================

    if end >= forecast_cutoff:

        forecast_start = max(start, forecast_cutoff)

        if forecast_start > end:
            raise ValueError(
                "Invalid forecast date range."
            )

        # The API permits up to 16 forecast days
        # beyond the current local date.
        max_future_date = local_today + timedelta(
            days=MAX_FORECAST_DAYS - 1
        )

        if end > max_future_date:
            raise ValueError(
                f"Forecast data is available up to "
                f"{max_future_date}. Please select "
                f"an earlier end date."
            )

        print("\nFetching recent/forecast weather data...")

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "start_date": forecast_start.isoformat(),
            "end_date": end.isoformat(),
            "hourly": ",".join(HOURLY_VARIABLES),
            "timezone": timezone
        }

        response = requests.get(
            FORECAST_API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        if "hourly" not in data:
            raise ValueError(
                "Forecast API returned no hourly data."
            )

        forecast_df = pd.DataFrame(
            data["hourly"]
        )

        forecast_df["source_api"] = "forecast"

        frames.append(forecast_df)

    # ==========================================
    # COMBINE DATA
    # ==========================================

    if not frames:
        raise ValueError("No weather data retrieved.")

    weather_df = pd.concat(
        frames,
        ignore_index=True
    )

    if weather_df.empty:
        raise ValueError("Weather dataset is empty.")

    print(
        f"\nExtracted {len(weather_df)} weather records."
    )

    # ==========================================
    # SAVE RAW DATA
    # ==========================================

    timestamp = pd.Timestamp.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    raw_file = (
        RAW_DATA_DIR /
        f"weather_{timestamp}.csv"
    )

    weather_df.to_csv(
        raw_file,
        index=False
    )

    print(f"Raw data saved: {raw_file}")

    return weather_df
