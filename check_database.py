
import sqlite3
import pandas as pd

# Connect to SQLite database
connection = sqlite3.connect("data/weather.db")

# Read weather records
df = pd.read_sql_query(
    "SELECT * FROM weather_data LIMIT 10",
    connection
)

print("\nWEATHER DATABASE PREVIEW")
print("=" * 50)
print(df.to_string(index=False))

# Show total records
count = pd.read_sql_query(
    "SELECT COUNT(*) AS total_records FROM weather_data",
    connection
)

print("\nTOTAL RECORDS:")
print(count)

connection.close()
