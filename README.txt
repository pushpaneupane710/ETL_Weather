1. Our first milestone: A working ETL pipeline that runs manually. After testing it, we'll schedule it to run automatically every morning at 6:00 AM Copenhagen time.

2. Why use settings.py?

Instead of writing API URLs, coordinates and folder paths in multiple Python files, we keep them in one place.

We put them all in one place, inside config/settings.py. So you only write them once, and you import them where needed. That keeps things clean and avoid mistakes.

What does this file do?
Setting	     Purpose
------------------------------------------
BASE_DIR	        Finds the main project folder
API_URL	            Weather API endpoint
LATITUDE, LONGITUDE	Copenhagen coordinates
FORECAST_DAYS	    Retrieves 7 days of weather
RAW_DATA_DIR	    Stores original CSV files
LOG_DIR	            Stores pipeline logs
DATABASE_PATH	    Location of SQLite database

3. Build src/extract.py
Now we'll create the Extract stage of ETL pipeline.

Its job is to:
1. Connect to the Open-Meteo API.
2. Fetch seven days of hourly weather data for Copenhagen.
3. Convert the response into a Pandas DataFrame.
4. Save the original data as a timestamped CSV file.

4. Test extraction: uv run python -m src.extract

5. Create src/transform.py
The purpose of transformation is to clean and prepare the extracted data before loading it into the database.

We'll perform four operations:
1. Rename time to timestamp.
2. Convert timestamps into datetime format.
3. Remove missing timestamps and duplicates.
4. Keep one record per timestamp
5. Create date and hour columns.

6. Create src/validate.py
The purpose of validation is to make sure our data is correct before inserting it into SQLite.

What is the purpose of validate.py file?
The purpose of validate dot py is to check that the cleaned weather data actually looks correct before you load it into your database. It runs simple data quality checks like making sure there are no missing timestamps, no duplicate timestamps, and that all required columns are present. If something is off, it stops the pipeline so bad data does not slip into SQLite. In your pipeline, it protects the database and keeps your analysis trustworthy.


7. Create src/load.py
The purpose of load.py is to store validated weather data in our SQLite database.

Understand the important parts
Code	          Purpose
sqlite3.connect()	Connects to SQLite
CREATE TABLE	Creates the database table
PRIMARY KEY	Ensures unique timestamps
INSERT OR REPLACE	Updates existing timestamps
executemany()	Inserts multiple records
commit()	Saves changes

Why INSERT OR REPLACE?

Our pipeline will run every morning. If the same timestamp already exists, SQLite replaces its previous weather record rather than creating a duplicate.

8. Next milestone: We'll connect Extract → Transform → Validate → Load in main.py, so the entire ETL pipeline runs with one command.
connect all four ETL stages in main.py.
Main.py is the orchestrator. It calls each module in the right order, extract, transform, validate, and load.
Controls the entire pipeline.

9. Run the complete pipeline: uv run python main.py

10. Next step: We'll schedule this pipeline to run automatically every morning at 6:00 AM Copenhagen time using macOS launchd. This means you won't need to run uv run python main.py manually every day.
Find the location of uv: which uv
output: /Users/pushpaneupane/.local/bin/uv

11. create export_csv.py to store .csv file
run: uv run python -m src.export_csv

12. 
ETL pipeline now runs all five stages:
1. Extract — fetch weather data from Open-Meteo.
2. Transform — clean and prepare the data.
3. Validate — check data quality.
4. Load — store the data in SQLite.
5. Export — create the CSV file.

Stage	What you implemented
Extract	Fetch weather data from Open-Meteo API
Transform	Clean data, convert timestamps, remove duplicates
Validate	Check missing values, duplicates and valid ranges
Load	Store data in SQLite
Export	Export the data to weather.csv


