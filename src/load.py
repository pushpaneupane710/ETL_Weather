
import sqlite3
from config.settings import DATABASE_PATH

def load_weather_data(df):

    conn = sqlite3.connect(DATABASE_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS weather_data (
            timestamp TEXT PRIMARY KEY,
            temperature_2m REAL,
            relative_humidity_2m REAL,
            precipitation REAL,
            precipitation_probability REAL,
            wind_speed_10m REAL,
            weather_code INTEGER,
            date TEXT,
            hour INTEGER
        )
    """)

    df = df.copy()
    df["timestamp"] = df["timestamp"].astype(str)
    df["date"] = df["date"].astype(str)

    query = """
        INSERT OR REPLACE INTO weather_data
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    conn.executemany(query, df.itertuples(index=False, name=None))
    conn.commit()
    conn.close()

    print(f"Loaded {len(df)} records into SQLite.")
