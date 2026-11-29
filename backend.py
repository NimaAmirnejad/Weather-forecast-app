import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY", "")


def get_data(place, days):
    """Return forecast entries for `place` covering the next `days` days.

    OpenWeatherMap returns 8 three-hour slots per day, so a full day is
    8 entries.
    """
    if not API_KEY:
        raise RuntimeError(
            "OPENWEATHER_API_KEY is not set. Copy .env.example to .env and add "
            "your key, or export OPENWEATHER_API_KEY in your shell."
        )

    # Request data in metric units (Celsius) to avoid Kelvin values being displayed as Celsius
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&units=metric&appid={API_KEY}"
    response = requests.get(url)

    # Safely parse JSON and validate structure to avoid KeyError on invalid places
    try:
        data = response.json()
    except ValueError:
        return []

    # Basic validation: ensure the expected structure exists
    cod = data.get("cod")
    if (cod not in ("200", 200)) or ("list" not in data):
        # The place may not exist or API returned an error; return empty data gracefully
        return []

    filtered_data = data["list"]
    nr_values = 8 * days
    filtered_data = filtered_data[:nr_values]

    return filtered_data


if __name__ == "__main__":
    print(get_data(place="Tokyo", days=3))
