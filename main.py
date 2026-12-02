
import logging

from config.settings import LOG_DIR, RAW_DATA_DIR
from src.extract import extract_weather_data, save_raw_data
from src.transform import transform_weather_data
from src.validate import validate_weather_data
from src.load import load_weather_data
from src.export_csv import export_weather_to_csv

# Configure logging
logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    try:
        logging.info("ETL pipeline started")

        # Extract
        df = extract_weather_data()
        save_raw_data(df)
        logging.info("Extraction completed")

        # Transform
        df = transform_weather_data(df)
        logging.info("Transformation completed")

        # Validate
        validate_weather_data(df)
        logging.info("Validation completed")

        # Load
        load_weather_data(df)
        logging.info("Data loaded successfully")

        logging.info("ETL pipeline completed")
        
        logging.info("Loading completed")
        
        # 5. Export to CSV
        export_weather_to_csv()
        logging.info("CSV export completed")

    except Exception:
        logging.exception("ETL pipeline failed")
        raise

if __name__ == "__main__":
    run_pipeline()
