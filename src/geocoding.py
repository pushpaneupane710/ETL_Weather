
import requests

from config.settings import (
    GEOCODING_API_URL,
    REQUEST_TIMEOUT
)


def get_location_coordinates(location):

    params = {
        "name": location,
        "count": 5,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        GEOCODING_API_URL,
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    data = response.json()

    results = data.get("results", [])

    if not results:
        raise ValueError(
            f"Location not found: {location}"
        )

    # Use the first result returned by geocoding
    place = results[0]

    location_data = {
        "location": place["name"],
        "country": place.get("country"),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "timezone": place.get("timezone", "UTC")
    }

    print("\nLocation successfully identified!")
    print("-----------------------------------")
    print(f"City      : {location_data['location']}")
    print(f"Country   : {location_data['country']}")
    print(f"Latitude  : {location_data['latitude']}")
    print(f"Longitude : {location_data['longitude']}")
    print(f"Timezone  : {location_data['timezone']}")

    return location_data
