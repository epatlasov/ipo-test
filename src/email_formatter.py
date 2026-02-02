# src/email_formatter.py
from typing import List, Dict

def format_offer_amount(amount: float) -> str:
    """Format offer amount in millions/billions."""
    if amount >= 1_000_000_000:
        return f"${amount / 1_000_000_000:.1f}B"
    return f"${amount / 1_000_000:.0f}M"

def format_email_subject(count: int) -> str:
    """Generate email subject line."""
    if count == 0:
        return "IPO Alert: No qualifying IPOs today"
    elif count == 1:
        return "IPO Alert: 1 qualifying IPO today"
    else:
        return f"IPO Alert: {count} qualifying IPOs today"

def format_email_body(ipos: List[Dict]) -> str:
    """Generate email body with IPO details."""
    if not ipos:
        return "No qualifying IPOs today (offer amount > $200M)."

    lines = ["Today's IPOs with offer amount > $200M:", ""]

    for ipo in ipos:
        ticker = ipo.get("proposedTickerSymbol", "N/A")
        offer = ipo.get("_offer_amount", 0)
        lines.append(f"  - {ticker}: {format_offer_amount(offer)}")

    lines.append("")
    lines.append("---")
    lines.append("Automated IPO Monitor")

    return "\n".join(lines)
