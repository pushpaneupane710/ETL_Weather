# 🌦️ Weather Data ETL Pipeline – Copenhagen

A Python-based ETL (Extract, Transform, Load) pipeline that collects hourly weather forecast data from the [Open-Meteo API](https://open-meteo.com/), transforms and validates it using Pandas, stores it in a SQLite database, and exports analysis-ready data as a CSV file.

This project demonstrates the fundamentals of building a structured, repeatable data pipeline using Python.

---

## 1. Project Overview

Weather data is available through public APIs, but the data returned by an API is not necessarily ready for analysis or database storage.

It needs to be collected, cleaned, checked for quality, and organised into a consistent structure.

This project implements an ETL pipeline that automates these steps for hourly weather forecast data in Copenhagen, Denmark.

**Project location:** Copenhagen, Denmark  
**Data source:** Open-Meteo Forecast API  
**Forecast period:** 7 days  
**Data frequency:** Hourly  
**Expected records per run:** 168 hourly records

---

## 2. Problem Statement

Weather information is available from external APIs, but raw API responses may contain inconsistent data formats, duplicate records, missing values, or fields that are not organised for direct analysis.

Without a structured data pipeline, repeatedly collecting, preparing, validating, and storing this information can become a manual and unreliable process.

**The problem this project addresses is:**

How can we build a repeatable Python ETL pipeline that collects hourly weather forecast data from an external API, transforms it into a consistent format, validates its quality, and stores it in a database for future analysis?

---

## 3. Project Objectives

The main objectives are to:

- Extract hourly weather forecast data from the Open-Meteo API.
- Store the original API data as timestamped raw CSV files.
- Clean and transform the extracted data using Pandas.
- Validate data quality before loading it into the database.
- Store structured weather records in SQLite.
- Export the final processed dataset into a CSV file.
- Organise the project into reusable Python modules.

---

## 4. Solution

The project implements a five-stage ETL pipeline.

| Stage | Description | Technology |
|---|---|---|
| Extract | Retrieve hourly weather data from the API | Python, Requests |
| Transform | Clean, format, and organise the data | Pandas |
| Validate | Check required columns, missing values, duplicates, and valid ranges | Python, Pandas |
| Load | Store structured records in a SQLite database | SQLite |
| Export | Export database records into a processed CSV file | Pandas, SQLite |

The pipeline runs through a single entry-point script, `main.py`.

---

## 5. Data Source

The project uses the Open-Meteo Forecast API.

**API:** https://open-meteo.com/ 
**API documentation:** https://open-meteo.com/en/docs

**Location:** Copenhagen, Denmark

| Parameter | Value |
|---|---|
| Latitude | 55.6761 |
| Longitude | 12.5683 |
| Time zone | Europe/Copenhagen |
| Forecast days | 7 |
| Data interval | Hourly |

### Weather parameters collected

The pipeline retrieves the following weather variables:

- `time` – Forecast timestamp
- `temperature_2m` – Temperature at 2 metres
- `relative_humidity_2m` – Relative humidity at 2 metres
- `precipitation` – Precipitation amount
- `precipitation_probability` – Probability of precipitation
- `wind_speed_10m` – Wind speed at 10 metres
- `weather_code` – Weather condition code

The original API response is saved as a timestamped CSV file in `data/raw/`.

---

## 6. ETL Architecture

The pipeline follows this workflow:

```text
             Open-Meteo API
                    |
                    v
              1. EXTRACT
                    |
                    v
          Timestamped Raw CSV
                    |
                    v
             2. TRANSFORM
                    |
                    v
          Cleaned Weather Data
                    |
                    v
             3. VALIDATE
                    |
                    v
           Quality Checks Passed
                    |
                    v
                4. LOAD
                    |
                    v
             SQLite Database
                    |
                    v
               5. EXPORT
                    |
                    v
          Processed Weather CSV
```

### Pipeline stages

**1. Extract**

- Connects to the Open-Meteo API.
- Retrieves hourly weather forecast data.
- Saves the original response as a timestamped CSV file.

**2. Transform**

- Renames the `time` column to `timestamp`.
- Converts timestamps into Pandas datetime format.
- Removes records with invalid timestamps.
- Removes duplicate timestamps.
- Creates additional `date` and `hour` columns.
- Sorts the records by timestamp.

**3. Validate**

The validation stage checks:

- Required columns are present.
- Missing values are not present in the validated dataset.
- Duplicate timestamps do not exist.
- Relative humidity is within the range of 0–100.
- Precipitation probability is within the range of 0–100.
- Precipitation and wind speed are not negative.

The pipeline stops if a validation check fails.

**4. Load**

- Connects to the SQLite database.
- Creates the `weather_data` table if it does not already exist.
- Loads the transformed weather records.
- Uses the timestamp as the primary key.
- Uses `INSERT OR REPLACE` to update existing timestamps rather than creating duplicate records.

**5. Export**

- Reads the records from the SQLite database.
- Orders the records by timestamp.
- Exports the data into `data/processed/weather.csv`.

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
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── export_csv.py
│
├── data/
│   ├── raw/
│   │   ├── weather_YYYYMMDD_HHMMSS.csv
│   │   └── ...
│   │
│   ├── processed/
│   │   └── weather.csv
│   │
│   └── weather.db
│
├── logs/
│   └── pipeline.log
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

### Folder and file descriptions

| File / Folder | Purpose |
|---|---|
| `config/` | Stores project configuration and settings |
| `settings.py` | Defines API URL, location, time zone, forecast period, and data paths |
| `src/` | Contains the individual ETL modules |
| `extract.py` | Extracts weather data from the API |
| `transform.py` | Cleans and transforms the data |
| `validate.py` | Performs data quality checks |
| `load.py` | Loads data into SQLite |
| `export_csv.py` | Exports database records into CSV |
| `data/raw/` | Stores original API data snapshots |
| `data/processed/` | Stores the processed CSV output |
| `weather.db` | SQLite database containing the weather table |
| `logs/` | Stores pipeline execution logs |
| `main.py` | Runs the complete ETL pipeline |
| `pyproject.toml` | Defines project metadata and dependencies |
| `uv.lock` | Records the resolved dependency versions |
| `.gitignore` | Excludes environment files and unnecessary generated files |

---

## 8. Tools and Technologies

| Technology | How it is used |
|---|---|
| Python | Main programming language |
| Open-Meteo API | External weather data source |
| Requests | Sends HTTP requests to the API |
| Pandas | Data cleaning and transformation |
| SQLite | Relational database for storing weather records |
| SQL | Database table creation and data operations |
| CSV | Raw data storage and processed data export |
| uv | Python project and dependency management |
| Git & GitHub | Version control and project hosting |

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

### Step 4: Run the complete ETL pipeline

```bash
uv run python main.py
```

The script executes the complete pipeline:

1. Extract weather data.
2. Transform the data.
3. Validate the data.
4. Load the data into SQLite.
5. Export the processed CSV file.

### Step 5: Check the output

After successful execution, check:

- `data/raw/` for the original API response.
- `data/weather.db` for the SQLite database.
- `data/processed/weather.csv` for the final processed dataset.
- `logs/` for pipeline execution logs.

---

## 10. Database Design

The project uses SQLite as its database.

**Database:** `weather.db`  
**Table:** `weather_data`  
**Primary key:** `timestamp`

The timestamp is used as the primary key to identify each hourly weather record.

The `INSERT OR REPLACE` operation allows an existing timestamp to be updated when the pipeline runs again.

This helps prevent duplicate records for the same timestamp.

---

## 11. Expected Output

For a seven-day hourly forecast, the pipeline is expected to process approximately 168 records per successful run.

The output consists of:

| Output | Description |
|---|---|
| Raw CSV files | Original weather data retrieved from the API |
| SQLite database | Structured weather records stored in `weather_data` |
| Processed CSV | Cleaned and validated data exported from SQLite |

The raw files are retained so that the original API responses can be compared with the transformed output.

---

## 12. Future Improvements

The current project focuses on the core ETL process. The following improvements could extend it into a more production-oriented data pipeline.

### Automation and scheduling
- Schedule the pipeline to run automatically every morning.
- Use cron or another workflow scheduler.

### Error handling and reliability
- Add retry logic for temporary API failures.
- Improve exception handling.
- Add notifications when a pipeline execution fails.

### Data quality
- Expand validation rules.
- Generate a data quality report after each run.
- Monitor missing values and unexpected changes in incoming data.

### Database improvements
- Explore PostgreSQL as an alternative to SQLite.
- Add additional tables if the project grows.
- Improve database indexing for larger datasets.

### Analytics and visualisation
- Build SQL queries to analyse weather patterns.
- Create a Power BI dashboard using the processed dataset.
- Analyse temperature, precipitation, humidity, and wind patterns over time.

### Deployment
- Containerise the application using Docker.
- Run the pipeline in a cloud environment.
- Introduce workflow orchestration tools as the project becomes more complex.

These are potential future enhancements and are not part of the current implementation.

---

## 13. Key Learning Outcomes

Through this project, I gained practical experience in:

- Working with external APIs.
- Building a Python ETL workflow.
- Cleaning and transforming data using Pandas.
- Implementing basic data quality validation.
- Designing and using a SQLite database.
- Working with SQL and database operations.
- Exporting structured data for further analysis.
- Organising Python projects into reusable modules.
- Managing dependencies with uv.
- Using Git and GitHub for version control.

---

## 14. Project Scope

This project currently focuses on data extraction, transformation, validation, database loading, and CSV export.

It does not currently include weather prediction, historical weather analysis, machine learning, a dashboard, or automated scheduling.

These could be considered in future versions.

---

## 15. Author

**Pushpa Neupane**

Aspiring Data Analyst | Python | SQL | Data Analytics | Data Engineering

- **GitHub:** https://github.com/pushpaneupane710
- **Portfolio:** https://pushpaneupane710.github.io/
- **LinkedIn:** https://www.linkedin.com/in/pushpaneupane-5759a6263/

---

*This project was developed as a practical learning project to understand and demonstrate the fundamentals of building an end-to-end ETL pipeline using Python.*
