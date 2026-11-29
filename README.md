# Weather Forecast App

A Streamlit weather app that shows the upcoming forecast for any city using the OpenWeatherMap API.

- `backend.py` — fetches and validates forecast data (metric units, graceful handling of unknown cities)
- `main.py` — the user interface (temperature line chart or sky-condition icons)
- `images/` — weather icons used by the UI

## Setup

1. Get a free API key at https://home.openweathermap.org/api_keys
2. Copy `.env.example` to `.env` and paste your key
3. Install dependencies and run:

```bash
pip install -r requirements.txt
streamlit run main.py
```

The key is read from the `OPENWEATHER_API_KEY` environment variable (loaded from `.env` via python-dotenv) — never hardcode it in the source. If a key was ever committed to git, revoke it and create a new one, because old keys stay in the git history.
