
import pandas as pd


def transform_weather_data(df):

    # Rename time column
    df = df.rename(columns={"time": "timestamp"})

    # Convert timestamp
    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    # Remove invalid and duplicate timestamps
    df = df.dropna(subset=["timestamp"])
    df = df.drop_duplicates(subset=["timestamp"])

    # Create date and hour columns
    df["date"] = df["timestamp"].dt.date
    df["hour"] = df["timestamp"].dt.hour

    # Sort records by timestamp
    df = df.sort_values("timestamp").reset_index(drop=True)

    return df

if __name__ == "__main__":
    from config.settings import RAW_DATA_DIR

    file = sorted(RAW_DATA_DIR.glob("*.csv"))[-1]
    df = pd.read_csv(file)

    clean_df = transform_weather_data(df)

    print(clean_df.head())
    print("\nDataset shape:", clean_df.shape)
    print("\nMissing values:\n", clean_df.isnull().sum())