import requests
import os

API_KEY = os.getenv("THEODDS_API_KEY", "YOUR_API_KEY")
BASE_URL = "https://api.the-odds-api.com/v4/sports"

def fetch_odds_api(sport_key, season, historical=False, upcoming=False):
    region = "uk"
    market = "h2h"
    endpoint = "odds-history" if historical else "odds"

    url = f"{BASE_URL}/{sport_key}/{endpoint}"
    params = {"apiKey": API_KEY, "regions": region, "markets": market, "bookmakers": "betway"}

    resp = requests.get(url, params=params)
    if resp.status_code != 200:
        raise Exception(f"Odds API error: {resp.text}")
    return resp.json()
