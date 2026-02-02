# src/filter.py
from typing import List, Dict
from datetime import datetime

def parse_price(price_str: str) -> float:
    """Parse price string, handling ranges by returning midpoint."""
    if not price_str:
        return 0.0
    cleaned = price_str.strip()
    if "-" in cleaned and not cleaned.startswith("-"):
        parts = cleaned.split("-")
        low = float(parts[0].replace("$", "").strip())
        high = float(parts[1].replace("$", "").strip())
        return (low + high) / 2
    return float(cleaned.replace("$", "").strip())

def parse_shares(shares_str: str) -> int:
    """Parse shares string, removing commas."""
    if not shares_str:
        return 0
    cleaned = shares_str.replace(",", "").strip()
    return int(cleaned)

def calculate_offer_amount(shares: int, price: float) -> float:
    """Calculate total offer amount."""
    return shares * price


def parse_date(date_str: str) -> datetime | None:
    """Parse date string in various formats to datetime object."""
    if not date_str:
        return None

    # Common date formats from APIs
    formats = [
        "%m/%d/%Y",    # 02/02/2026
        "%Y-%m-%d",    # 2026-02-02
        "%m-%d-%Y",    # 02-02-2026
        "%d/%m/%Y",    # 02/02/2026 (European)
        "%B %d, %Y",   # February 02, 2026
        "%b %d, %Y",   # Feb 02, 2026
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str.strip(), fmt)
        except ValueError:
            continue

    return None


def dates_match(date1: str, date2: str) -> bool:
    """Compare two date strings, handling different formats."""
    parsed1 = parse_date(date1)
    parsed2 = parse_date(date2)

    if parsed1 is None or parsed2 is None:
        # Fallback to string comparison if parsing fails
        return date1 == date2

    return parsed1.date() == parsed2.date()

def filter_ipos(
    ipos: List[Dict],
    target_date: str,
    min_offer: float = 200_000_000
) -> List[Dict]:
    """Filter IPOs by date and minimum offer amount."""
    result = []
    for ipo in ipos:
        ipo_date = ipo.get("pricedDate", "")
        if not dates_match(ipo_date, target_date):
            continue
        shares = parse_shares(ipo.get("sharesOffered", "0"))
        price = parse_price(ipo.get("proposedSharePrice", "0"))
        offer_amount = calculate_offer_amount(shares, price)
        if offer_amount >= min_offer:
            ipo["_offer_amount"] = offer_amount
            result.append(ipo)
    return result
