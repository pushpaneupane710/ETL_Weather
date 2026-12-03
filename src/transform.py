
import pandas as pd


def transform_weather_data(raw_df, location_data):

    print("\nTransforming weather data...")

    df = raw_df.copy()

    # 1. Rename API columns to business-friendly names
    column_mapping = {
        "time": "timestamp",
        "temperature_2m": "temperature_celsius",
        "relative_humidity_2m": "relative_humidity_percent",
        "wind_speed_10m": "wind_speed_kmh",
        "precipitation": "precipitation_mm",
        "rain": "rain_mm",
        "snowfall": "snowfall_cm",
        "weather_code": "weather_code"
    }

    df.rename(
        columns=column_mapping,
        inplace=True
    )

    # 2. Convert timestamp
    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    # 3. Remove invalid timestamps
    df.dropna(
        subset=["timestamp"],
        inplace=True
    )

    # 4. Remove duplicate records
    df.drop_duplicates(
        subset=["timestamp"],
        keep="last",
        inplace=True
    )

    # 5. Add location information
    df["location"] = location_data["location"]
    df["country"] = location_data["country"]
    df["latitude"] = location_data["latitude"]
    df["longitude"] = location_data["longitude"]
    df["timezone"] = location_data["timezone"]

    # 6. Extract date and hour
    df["date"] = df["timestamp"].dt.strftime("%Y-%m-%d")
    df["hour"] = df["timestamp"].dt.hour

    # 7. Sort chronologically
    df.sort_values(
        by="timestamp",
        inplace=True
    )

    df.reset_index(
        drop=True,
        inplace=True
    )

    print(
        f"Transformation completed: {len(df)} records."
    )

    print("\nTransformed columns:")
    print(df.columns.tolist())

    return df
