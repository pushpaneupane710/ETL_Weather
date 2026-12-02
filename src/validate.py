
def validate_weather_data(df):

    # Check required columns
    required = [
        "timestamp",
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "precipitation_probability",
        "wind_speed_10m",
        "weather_code",
        "date",
        "hour"
    ]

    if not all(col in df.columns for col in required):
        raise ValueError("Missing required columns")

    # Check missing values
    if df.isnull().any().any():
        raise ValueError("Missing values found")

    # Check duplicate timestamps
    if df["timestamp"].duplicated().any():
        raise ValueError("Duplicate timestamps found")

    # Check valid ranges
    if not df["relative_humidity_2m"].between(0, 100).all():
        raise ValueError("Invalid humidity values")

    if not df["precipitation_probability"].between(0, 100).all():
        raise ValueError("Invalid precipitation probability")

    if (df["precipitation"] < 0).any():
        raise ValueError("Negative precipitation found")

    if (df["wind_speed_10m"] < 0).any():
        raise ValueError("Negative wind speed found")

    print("All data quality checks passed!")
    return True

if __name__ == "__main__":
    import pandas as pd

    from config.settings import RAW_DATA_DIR
    from src.transform import transform_weather_data

    file = sorted(RAW_DATA_DIR.glob("*.csv"))[-1]

    raw_df = pd.read_csv(file)
    clean_df = transform_weather_data(raw_df)

    validate_weather_data(clean_df)