
from datetime import datetime


def get_user_input():

    print("\n" + "=" * 45)
    print("       WEATHER DATA EXPLORER")
    print("=" * 45)

    # Input 1: Location
    location = input("\nEnter your location: ").strip()

    if not location:
        raise ValueError("Location cannot be empty.")

    # Input 2: Start date
    start_date = input(
        "Enter start date (YYYY-MM-DD): "
    ).strip()

    # Input 3: End date
    end_date = input(
        "Enter end date (YYYY-MM-DD): "
    ).strip()

    # Validate date format
    try:
        start = datetime.strptime(
            start_date, "%Y-%m-%d"
        ).date()

        end = datetime.strptime(
            end_date, "%Y-%m-%d"
        ).date()

    except ValueError:
        raise ValueError(
            "Invalid date. Use YYYY-MM-DD format."
        )

    # Validate date range
    if start > end:
        raise ValueError(
            "Start date cannot be after end date."
        )

    return {
        "location": location,
        "start_date": start_date,
        "end_date": end_date
    }
