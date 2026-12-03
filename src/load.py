
import sqlite3
import pandas as pd

from config.settings import DATABASE_PATH


def load_weather_data(df):
    """Load validated weather data into SQLite."""

    print("\nLoading weather data into SQLite...")

    if df.empty:
        raise ValueError("No weather data available to load.")

    columns = [
        "location",
        "country",
        "latitude",
        "longitude",
        "timezone",
        "timestamp",
        "date",
        "hour",
        "temperature_celsius",
        "relative_humidity_percent",
        "precipitation_mm",
        "rain_mm",
        "snowfall_cm",
        "weather_code",
        "wind_speed_kmh",
        "source_api"
    ]

    missing = [col for col in columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = None

    try:
        connection = sqlite3.connect(str(DATABASE_PATH))
        cursor = connection.cursor()

        # Create a new table if it does not exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS weather_data (
                location TEXT NOT NULL,
                country TEXT,
                latitude REAL,
                longitude REAL,
                timezone TEXT,
                timestamp TEXT NOT NULL,
                date TEXT,
                hour INTEGER,
                temperature_celsius REAL,
                relative_humidity_percent REAL,
                precipitation_mm REAL,
                rain_mm REAL,
                snowfall_cm REAL,
                weather_code INTEGER,
                wind_speed_kmh REAL,
                source_api TEXT,
                PRIMARY KEY (location, timestamp)
            )
        """)

        # Verify that the existing table has the expected schema
        cursor.execute("PRAGMA table_info(weather_data)")
        existing_columns = {
            row[1] for row in cursor.fetchall()
        }

        missing_db_columns = [
            col for col in columns
            if col not in existing_columns
        ]

        if missing_db_columns:
            raise RuntimeError(
                "Database schema is outdated. Missing columns: "
                f"{missing_db_columns}. "
                "Stop the pipeline and remove the old database "
                "if its records are not needed."
            )

        # Prepare data
        load_df = df[columns].copy()

        load_df["timestamp"] = pd.to_datetime(
            load_df["timestamp"]
        ).apply(lambda value: value.isoformat())

        # Convert missing values to None for SQLite
        load_df = load_df.astype(object).where(
            pd.notna(load_df), None
        )

        records = list(
            load_df.itertuples(index=False, name=None)
        )

        placeholders = ", ".join(["?"] * len(columns))
        column_names = ", ".join(columns)

        query = f"""
            INSERT OR REPLACE INTO weather_data
            ({column_names})
            VALUES ({placeholders})
        """

        cursor.executemany(query, records)

        connection.commit()

        cursor.execute("SELECT COUNT(*) FROM weather_data")
        total_records = cursor.fetchone()[0]

        print(f"Successfully loaded {len(records)} records.")
        print(f"Total records in database: {total_records}")

    except Exception:
        if connection:
            connection.rollback()
        raise

    finally:
        if connection:
            connection.close()

    print("SQLite loading completed successfully.")
