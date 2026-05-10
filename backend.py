
import requests

API_KEY = "7b26c92417fd3678d52eac12dc870222"

def get_data(place, days):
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
