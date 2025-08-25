import pandas as pd
import os
from src.utils import fetch_odds_api

FOOTBALL_DATA_URL = "https://www.football-data.co.uk/mmz4281/2425/E0.csv"
RAW_DATA_PATH = "data/raw/epl_2024_25.csv"

def load_results():
    os.makedirs("data/raw", exist_ok=True)
    if not os.path.exists(RAW_DATA_PATH):
        df = pd.read_csv(FOOTBALL_DATA_URL)
        df.to_csv(RAW_DATA_PATH, index=False)
    else:
        df = pd.read_csv(RAW_DATA_PATH)
    return df

def fetch_odds(season="2024-2025"):
    return fetch_odds_api("soccer_epl", season=season, historical=True)

def fetch_fixtures():
    fixtures = fetch_odds_api("soccer_epl", season="2025-2026", upcoming=True)
    return fixtures, fixtures
