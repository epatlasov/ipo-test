# src/nasdaq_client.py
import requests

NASDAQ_API_URL = "https://api.nasdaq.com/api/ipo/calendar"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

def fetch_ipos_for_month(date_str: str) -> list:
    """
    Fetch priced IPOs for a given month.

    Args:
        date_str: Month in YYYY-MM format

    Returns:
        List of IPO dictionaries
    """
    params = {"date": date_str}
    response = requests.get(NASDAQ_API_URL, params=params, headers=HEADERS, timeout=10)
    response.raise_for_status()

    data = response.json()
    rows = data.get("data", {}).get("priced", {}).get("rows", [])

    return rows if rows else []
