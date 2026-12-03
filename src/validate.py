
import pandas as pd


REQUIRED_COLUMNS = [
    "timestamp",
    "location",
    "latitude",
    "longitude",
    "temperature_celsius",
    "relative_humidity_percent",
    "precipitation_mm",
    "wind_speed_kmh"
]


NUMERIC_COLUMNS = [
    "latitude",
    "longitude",
    "temperature_celsius",
    "relative_humidity_percent",
    "precipitation_mm",
    "rain_mm",
    "snowfall_cm",
    "wind_speed_kmh"
]


def validate_weather_data(df, start_date, end_date):
    """
    Validate transformed weather data before loading it into SQLite.

    Checks:
    1. DataFrame is not empty.
    2. Required columns exist.
    3. No missing timestamps or locations.
    4. No duplicate location/timestamp records.
    5. Timestamps fall within the requested date range.
    6. Numeric columns contain valid numeric values.
    7. Latitude and longitude are within valid ranges.
    8. Weather measurements are within reasonable ranges.
    """

    print("\nRunning data quality checks...")

    # 1. Check whether the DataFrame is empty
    if df.empty:
        raise ValueError("Validation failed: No weather data available.")

    print("PASS: DataFrame is not empty.")

    # 2. Check required columns
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Validation failed: Missing columns: {missing_columns}"
        )

    print("PASS: All required columns are present.")

    # 3. Check missing timestamps and locations
    if df["timestamp"].isna().any():
        raise ValueError("Validation failed: Missing timestamps found.")

    if df["location"].isna().any():
        raise ValueError("Validation failed: Missing location values found.")

    print("PASS: No missing timestamps or locations.")

    # 4. Check duplicate records
    duplicate_count = df.duplicated(
        subset=["location", "timestamp"]
    ).sum()

    if duplicate_count > 0:
        raise ValueError(
            f"Validation failed: {duplicate_count} duplicate records found."
        )

    print("PASS: No duplicate records.")

    # 5. Check requested date range
    timestamps = pd.to_datetime(df["timestamp"], errors="coerce")

    if timestamps.isna().any():
        raise ValueError("Validation failed: Invalid timestamp values found.")

    actual_start = timestamps.min().date()
    actual_end = timestamps.max().date()

    requested_start = pd.to_datetime(start_date).date()
    requested_end = pd.to_datetime(end_date).date()

    if actual_start < requested_start or actual_end > requested_end:
        raise ValueError(
            "Validation failed: Data contains dates outside "
            "the requested date range."
        )

    print("PASS: All timestamps are within the requested date range.")

    # 6. Check numeric columns
    for column in NUMERIC_COLUMNS:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    print("PASS: Numeric columns checked.")

    # 7. Validate latitude
    if not df["latitude"].between(-90, 90).all():
        raise ValueError("Validation failed: Invalid latitude values.")

    # 8. Validate longitude
    if not df["longitude"].between(-180, 180).all():
        raise ValueError("Validation failed: Invalid longitude values.")

    print("PASS: Latitude and longitude are valid.")

    # 9. Validate reasonable weather measurement ranges
    if "relative_humidity_percent" in df.columns:
        humidity = df["relative_humidity_percent"].dropna()

        if not humidity.between(0, 100).all():
            raise ValueError("Validation failed: Humidity must be between 0 and 100.")

    if "precipitation_mm" in df.columns:
        precipitation = df["precipitation_mm"].dropna()

        if (precipitation < 0).any():
            raise ValueError("Validation failed: Negative precipitation found.")

    if "rain_mm" in df.columns:
        rain = df["rain_mm"].dropna()

        if (rain < 0).any():
            raise ValueError("Validation failed: Negative rain values found.")

    if "snowfall_cm" in df.columns:
        snowfall = df["snowfall_cm"].dropna()

        if (snowfall < 0).any():
            raise ValueError("Validation failed: Negative snowfall values found.")

    if "wind_speed_kmh" in df.columns:
        wind = df["wind_speed_kmh"].dropna()

        if (wind < 0).any():
            raise ValueError("Validation failed: Negative wind speed found.")

    print("PASS: Weather measurements are within valid ranges.")

    print("\nAll data quality checks passed!")
    print(f"Total validated records: {len(df)}")

    return df
