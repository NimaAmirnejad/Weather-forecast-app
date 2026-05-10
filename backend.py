
import requests

API_KEY = "7b26c92417fd3678d52eac12dc870222"

def get_data(place, days, option):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()
    filtered_data = data["list"]
    nr_values = 8 * days
    return filtered_data[:nr_values]

if __name__ == "__main__":
    get_data(place="Tokyo")
