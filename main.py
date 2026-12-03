
import logging

from src.user_input import get_user_input
from src.geocoding import get_location_coordinates
from src.extract import fetch_weather_data
from src.transform import transform_weather_data
from src.validate import validate_weather_data
from src.load import load_weather_data
from src.logger import setup_logger


def main():

    logger = setup_logger()

    logger.info("=" * 50)
    logger.info("WEATHER ETL PIPELINE STARTED")
    logger.info("=" * 50)

    try:

        # STEP 1: Collect user input
        user_data = get_user_input()

        logger.info(
            f"Location requested: {user_data['location']}"
        )

        # STEP 2: Geocoding
        location_data = get_location_coordinates(
            user_data["location"]
        )

        logger.info(
            "Location coordinates retrieved successfully."
        )

        # STEP 3: Extract
        raw_df = fetch_weather_data(
            location_data,
            user_data["start_date"],
            user_data["end_date"]
        )

        logger.info(
            f"Extraction completed: {len(raw_df)} records."
        )

        # STEP 4: Transform
        transformed_df = transform_weather_data(
            raw_df,
            location_data
        )

        logger.info("Transformation completed.")

        # STEP 5: Validate
        validate_weather_data(
            transformed_df,
            user_data["start_date"],
            user_data["end_date"]
        )

        logger.info("Validation completed.")

        # STEP 6: Load
        load_weather_data(transformed_df)

        logger.info("Database loading completed.")

        # STEP 7: Final summary
        print("\n" + "=" * 50)
        print("       ETL PIPELINE COMPLETED")
        print("=" * 50)

        print(
            f"Location: {location_data['location']}"
        )

        print(
            f"Country: {location_data['country']}"
        )

        print(
            f"Latitude: {location_data['latitude']}"
        )

        print(
            f"Longitude: {location_data['longitude']}"
        )

        print(
            f"Start date: {user_data['start_date']}"
        )

        print(
            f"End date: {user_data['end_date']}"
        )

        print(
            f"Records processed: {len(transformed_df)}"
        )

        print("Database: data/weather.db")

        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY.")

    except Exception as error:

        logger.exception(
            f"ETL PIPELINE FAILED: {error}"
        )

        print(f"\nPipeline failed: {error}")


if __name__ == "__main__":
    main()
