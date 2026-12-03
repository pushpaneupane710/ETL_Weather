
# 🌦️ Weather Data ETL Pipeline – Python, Open-Meteo & SQLite

A Python-based ETL (Extract, Transform, Load) pipeline that collects hourly weather data from the [Open-Meteo API](https://open-meteo.com/), transforms and validates it using Pandas, and stores structured weather records in a SQLite database.

Unlike a pipeline that uses a fixed location and date range, this project allows users to enter a **location, start date, and end date**. The application automatically resolves geographical coordinates and timezone before extracting weather data.

This project demonstrates how to build a modular, reusable and flexible data pipeline using Python.

---

## 1. Project Overview

Weather data is available through public APIs, but raw API responses are not necessarily ready for analysis or database storage.

The data needs to be collected, cleaned, validated and organised into a consistent structure.

This project implements an ETL pipeline that automates these steps.

The user provides three inputs:

1. Location (city name)
2. Start date
3. End date

The pipeline then automatically:

- Resolves the location using the Open-Meteo Geocoding API.
- Retrieves the corresponding latitude, longitude and timezone.
- Selects the appropriate weather API based on the requested date range.
- Extracts hourly weather data.
- Saves the original API response as a timestamped CSV file.
- Transforms and validates the data.
- Loads the final records into SQLite.

**Project type:** Python ETL / Data Engineering  
**Data source:** Open-Meteo API  
**Data frequency:** Hourly  
**Database:** SQLite  
**Input:** Location, start date and end date  
**Output:** Structured weather records and raw CSV snapshots

---

## 2. Problem Statement

Weather information is available from external APIs, but collecting and preparing it for analysis requires several steps.

A fixed-location pipeline is less flexible because users cannot easily request weather data for different cities or date ranges.

Without a structured pipeline, repeatedly collecting, cleaning, validating and storing weather data can become a manual and unreliable process.

**The problem this project addresses is:**

How can we build a flexible and reusable Python ETL pipeline that allows users to select a location and date range, automatically retrieves the relevant weather data, validates its quality and stores it in a structured database?

---

## 3. Project Objectives

The main objectives are to:

- Allow users to enter a location and custom date range.
- Retrieve geographical coordinates using a geocoding API.
- Automatically identify the appropriate timezone.
- Extract hourly weather data from Open-Meteo.
- Handle historical and forecast data using the appropriate API endpoints.
- Store original API responses as timestamped raw CSV files.
- Clean and transform the extracted data using Pandas.
- Apply data-quality validation before loading.
- Store structured weather records in SQLite.
- Implement logging and error handling.
- Organise the project into reusable Python modules.

---

## 4. User Input and Location Resolution

The pipeline begins by asking the user for three inputs.

| Input | Example |
|---|---|
| Location | Copenhagen |
| Start date | 2026-12-01 |
| End date | 2026-12-03 |

The user does not need to provide latitude, longitude or timezone.

The application uses the Open-Meteo Geocoding API to resolve these automatically.

### Geocoding API

Endpoint:

`https://geocoding-api.open-meteo.com/v1/search`

The geocoding module retrieves:

- Location name
- Country
- Latitude
- Longitude
- Timezone

These details are passed to the extraction stage.

This makes the pipeline reusable for different locations rather than being limited to Copenhagen.

---

## 5. Data Sources

The project uses three Open-Meteo API endpoints.

| API | Purpose |
|---|---|
| Geocoding API | Resolves location names into geographical information |
| Forecast API | Retrieves recent, current and forecast weather data |
| Historical Weather API | Retrieves historical weather data |

### API endpoints

**Geocoding API**

`https://geocoding-api.open-meteo.com/v1/search`

**Forecast API**

`https://api.open-meteo.com/v1/forecast`

**Historical Weather API**

`https://archive-api.open-meteo.com/v1/archive`

The extraction module selects the relevant endpoint based on the requested date range and combines the results when a range spans both historical and forecast data.

API documentation: https://open-meteo.com/en/docs

### Weather parameters collected

The pipeline retrieves the following hourly weather variables:

| API variable | Transformed column | Description |
|---|---|---|
| `time` | `timestamp` | Weather observation timestamp |
| `temperature_2m` | `temperature_celsius` | Air temperature at 2 metres |
| `relative_humidity_2m` | `relative_humidity_percent` | Relative humidity at 2 metres |
| `precipitation` | `precipitation_mm` | Total precipitation |
| `rain` | `rain_mm` | Rain amount |
| `snowfall` | `snowfall_cm` | Snowfall amount |
| `weather_code` | `weather_code` | WMO weather condition code |
| `wind_speed_10m` | `wind_speed_kmh` | Wind speed at 10 metres |

The original API column names are preserved in the raw CSV files. Business-friendly column names are used in the transformed dataset.

---

## 6. ETL Architecture

The pipeline follows five main stages:

```text
              USER INPUT
       Location, Start Date, End Date
                    |
                    v
             GEOCODING API
                    |
                    v
       Latitude, Longitude, Timezone
                    |
                    v
               1. EXTRACT
          Open-Meteo Weather APIs
                    |
                    v
          Timestamped Raw CSV
                    |
                    v
              2. TRANSFORM
          Clean and Rename Columns
                    |
                    v
              3. VALIDATE
           Data Quality Checks
                    |
                    v
                 4. LOAD
              SQLite Database
                    |
                    v
             weather_data Table
```

### Pipeline stages

**1. User Input and Geocoding**

- Requests a location from the user.
- Requests start and end dates.
- Validates the input values.
- Resolves location details using the Geocoding API.
- Retrieves latitude, longitude and timezone.

**2. Extract**

- Sends requests to the appropriate Open-Meteo weather endpoint.
- Retrieves hourly weather data.
- Handles historical and forecast date ranges.
- Combines extracted data when necessary.
- Saves the original API response as a timestamped CSV file in `data/raw/`.
- Adds a `source_api` field to identify the data source.

**3. Transform**

- Copies the original extracted DataFrame.
- Renames API columns into business-friendly names.
- Converts timestamps into Pandas datetime format.
- Removes records with invalid timestamps.
- Removes duplicate timestamps.
- Adds location and country information.
- Adds latitude, longitude and timezone.
- Creates additional `date` and `hour` columns.
- Sorts records by timestamp.

**4. Validate**

The validation module checks:

- The DataFrame is not empty.
- All required columns are present.
- Timestamps and locations are not missing.
- Duplicate location and timestamp records do not exist.
- Timestamps fall within the requested date range.
- Numeric columns contain valid numeric values.
- Latitude and longitude are within valid geographical ranges.
- Relative humidity is between 0 and 100.
- Precipitation, rain, snowfall and wind speed are not negative.

The pipeline stops if a validation check fails.

**5. Load**

- Connects to the SQLite database.
- Creates the `weather_data` table if it does not exist.
- Checks whether the existing database schema contains the expected columns.
- Loads the transformed and validated records.
- Uses `INSERT OR REPLACE` to update existing records.
- Uses location and timestamp as a composite primary key.

---

## 7. Project Folder Structure

```text
ETL_Weather/
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── src/
│   ├── __init__.py
│   ├── user_input.py
│   ├── geocoding.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── logger.py
│
├── data/
│   ├── raw/
│   │   ├── weather_YYYYMMDD_HHMMSS.csv
│   │   └── ...
│   │
│   └── weather.db
│
├── logs/
│   └── pipeline.log
│
├── main.py
├── check_database.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

### Folder and file descriptions

| File / Folder | Purpose |
|---|---|
| `config/` | Stores project configuration |
| `settings.py` | Defines API endpoints, weather variables, limits and file paths |
| `src/` | Contains the ETL modules |
| `user_input.py` | Collects and validates user inputs |
| `geocoding.py` | Resolves location names into geographical information |
| `extract.py` | Retrieves weather data from Open-Meteo |
| `transform.py` | Cleans and transforms extracted data |
| `validate.py` | Performs data-quality checks |
| `load.py` | Loads records into SQLite |
| `logger.py` | Configures pipeline logging |
| `data/raw/` | Stores original API data snapshots |
| `weather.db` | SQLite database containing weather records |
| `logs/` | Stores pipeline execution logs |
| `main.py` | Runs the complete ETL pipeline |
| `check_database.py` | Displays stored database records and record counts |
| `pyproject.toml` | Defines project metadata and dependencies |
| `uv.lock` | Records resolved dependency versions |
| `.gitignore` | Excludes generated files and unnecessary project files |

The `weather.db` database is generated when the pipeline runs successfully. It does not need to be committed to GitHub.

---

## 8. Tools and Technologies

| Technology | How it is used |
|---|---|
| Python | Main programming language |
| Open-Meteo Geocoding API | Resolves city names into geographical coordinates |
| Open-Meteo Forecast API | Retrieves recent and forecast weather data |
| Open-Meteo Historical Weather API | Retrieves historical weather data |
| Requests | Sends HTTP requests to APIs |
| Pandas | Data cleaning, transformation and validation |
| SQLite | Relational database for storing weather records |
| SQL | Database table creation and data operations |
| CSV | Stores original API responses |
| Logging | Records pipeline execution and errors |
| uv | Python project and dependency management |
| Git | Version control |
| GitHub | Project hosting and collaboration |
| VS Code | Development environment |

---

## 9. How to Run the Project

### Prerequisites

Install the following:

- Python
- uv
- Git
- A code editor such as VS Code

### Step 1: Clone the repository

```bash
git clone https://github.com/pushpaneupane710/ETL_Weather.git
```

### Step 2: Navigate into the project

```bash
cd ETL_Weather
```

### Step 3: Install dependencies

```bash
uv sync
```

This creates the project environment and installs the dependencies defined in the project configuration and lock file.

### Step 4: Run the ETL pipeline

```bash
uv run python main.py
```

### Step 5: Enter the requested information

The application asks for:

```text
Enter location:
Enter start date (YYYY-MM-DD):
Enter end date (YYYY-MM-DD):
```

For example:

```text
Enter location: Copenhagen
Enter start date (YYYY-MM-DD): 2026-12-01
Enter end date (YYYY-MM-DD): 2026-12-03
```

The pipeline then executes the complete workflow.

### Step 6: Verify the database

Run:

```bash
uv run python check_database.py
```

This displays a preview of the stored weather records and the total record count.

---

## 10. Database Design

The project uses SQLite for persistent storage.

| Database property | Value |
|---|---|
| Database | `weather.db` |
| Table | `weather_data` |
| Primary key | `location`, `timestamp` |
| Database engine | SQLite |

### Main database columns

| Column | Description |
|---|---|
| `location` | City or location name |
| `country` | Country |
| `latitude` | Geographic latitude |
| `longitude` | Geographic longitude |
| `timezone` | Location timezone |
| `timestamp` | Hourly weather timestamp |
| `date` | Weather date |
| `hour` | Hour of the day |
| `temperature_celsius` | Temperature in Celsius |
| `relative_humidity_percent` | Relative humidity percentage |
| `precipitation_mm` | Precipitation in millimetres |
| `rain_mm` | Rain in millimetres |
| `snowfall_cm` | Snowfall in centimetres |
| `weather_code` | WMO weather code |
| `wind_speed_kmh` | Wind speed in kilometres per hour |
| `source_api` | API endpoint used to retrieve the record |

### Why use a composite primary key?

The combination of `location` and `timestamp` identifies a weather record for a particular location and hour.

This allows the database to store weather information for multiple locations without treating the same timestamp in different cities as the same record.

The `INSERT OR REPLACE` operation updates an existing record when the same location and timestamp are loaded again.

**Database schema changes:** SQLite does not automatically modify an existing table when its structure changes. During development, an outdated database may need to be recreated or migrated.

---

## 11. Logging and Error Handling

The project includes a logging module to record pipeline execution.

The log file is stored at:

```text
logs/pipeline.log
```

The pipeline records:

- Pipeline execution information.
- Successful processing stages.
- Errors during extraction, transformation, validation or loading.
- Pipeline failures.

Logging makes it easier to investigate errors and understand what happened during an execution.

---

## 12. Expected Output

After a successful run, the project generates:

| Output | Description |
|---|---|
| Raw CSV files | Original hourly weather data from the API |
| SQLite database | Structured records stored in `weather_data` |
| Pipeline log | Execution information and error details |

The number of records depends on the selected location, requested date range and available hourly data.

For example, a three-day range with complete hourly data can contain approximately 72 hourly records.

The raw files are retained so that the original API responses can be compared with the transformed data.

---

## 13. Future Improvements

The current project focuses on the core ETL workflow. The following enhancements could extend it into a more production-oriented data pipeline.

### Automation and scheduling

- Schedule the pipeline to run automatically every morning.
- Use cron or another workflow scheduler.
- Support automated date ranges for daily updates.

### Error handling and reliability

- Add retry logic for temporary API failures.
- Improve exception handling.
- Add notifications when a pipeline execution fails.

### Data quality

- Expand validation rules.
- Generate a data-quality report after each run.
- Monitor missing values and unexpected changes in incoming data.

### Database improvements

- Explore PostgreSQL as an alternative to SQLite.
- Add additional tables if the project grows.
- Improve database indexing for larger datasets.

### Analytics and visualisation

- Build SQL queries to analyse weather patterns.
- Create a Power BI dashboard.
- Analyse temperature, precipitation, humidity and wind patterns over time.

### Deployment and orchestration

- Containerise the application using Docker.
- Run the pipeline in a cloud environment.
- Introduce workflow orchestration tools as the project becomes more complex.

These are potential future enhancements and are not part of the current implementation.

---

## 14. Key Learning Outcomes

Through this project, I gained practical experience in:

- Building a modular Python ETL pipeline.
- Working with external REST APIs.
- Using geocoding to resolve location information.
- Handling historical and forecast data sources.
- Collecting user input and validating date ranges.
- Cleaning and transforming data using Pandas.
- Renaming technical API fields into business-friendly column names.
- Implementing data-quality checks.
- Designing a SQLite database and composite primary key.
- Using SQL for database operations.
- Implementing logging and error handling.
- Managing Python dependencies with uv.
- Organising Python projects into reusable modules.
- Using Git and GitHub for version control.

---

## 15. Project Scope

This project currently focuses on:

- User-defined location and date range.
- Automatic location resolution.
- Weather data extraction.
- Data transformation.
- Data-quality validation.
- SQLite database loading.
- Basic logging and database verification.

It does not currently include:

- A weather prediction model.
- A dashboard.
- Automated daily scheduling.
- Cloud deployment.
- Advanced workflow orchestration.

These could be considered in future versions.

---

## 16. Author

**Pushpa Neupane**

Aspiring Data Analyst | Python | SQL | Power BI | Data Engineering

- **GitHub:** https://github.com/pushpaneupane710
- **Portfolio:** https://pushpaneupane710.github.io/
- **LinkedIn:** https://www.linkedin.com/in/pushpaneupane-5759a6263/

---

*This project was developed as a practical learning project to understand and demonstrate how to build a flexible, modular ETL pipeline using Python, external APIs, Pandas and SQLite.*
