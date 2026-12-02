
import sqlite3
import pandas as pd
from pathlib import Path

from config.settings import DATABASE_PATH, DATA_DIR

def export_weather_to_csv():

    # Create processed folder
    output_folder = DATA_DIR / "processed"
    output_folder.mkdir(parents=True, exist_ok=True)

    # Connect to SQLite
    conn = sqlite3.connect(DATABASE_PATH)

    try:
        # Read data from database
        df = pd.read_sql_query(
            "SELECT * FROM weather_data ORDER BY timestamp",
            conn
        )

        # Export to CSV
        output_file = output_folder / "weather.csv"
        df.to_csv(output_file, index=False)

        print(f"Exported {len(df)} records to {output_file}")

    finally:
        conn.close()


if __name__ == "__main__":
    export_weather_to_csv()
