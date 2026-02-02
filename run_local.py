#!/usr/bin/env python
"""Run the IPO monitor locally for testing."""
import os
import sys
import json
import argparse

# Add src to path BEFORE importing our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from datetime import datetime
from nasdaq_client import fetch_ipos_for_month
from filter import filter_ipos
from email_formatter import format_email_subject, format_email_body
from email_sender import send_email


def main(dry_run=False):
    now = datetime.now()
    month_str = now.strftime("%Y-%m")
    target_date = now.strftime("%m/%d/%Y")

    print(f"Fetching IPOs for month: {month_str}")
    ipos = fetch_ipos_for_month(month_str)
    print(f"Fetched {len(ipos)} IPOs")

    filtered = filter_ipos(ipos, target_date=target_date, min_offer=200_000_000)
    print(f"Filtered to {len(filtered)} qualifying IPOs (date={target_date}, min=$200M)")

    subject = format_email_subject(len(filtered))
    body = format_email_body(filtered)

    print(f"\n--- Email Preview ---")
    print(f"Subject: {subject}")
    print(f"Body:\n{body}")
    print(f"--- End Preview ---\n")

    if dry_run:
        print("Dry run - skipping email send")
    else:
        to_email = os.environ.get("TO_EMAIL", "test@example.com")
        print(f"Sending email to {to_email}...")
        send_email(to_address=to_email, subject=subject, body=body)
        print("Email sent!")

    return {
        "ipos_found": len(ipos),
        "ipos_qualifying": len(filtered),
        "tickers": [ipo["proposedTickerSymbol"] for ipo in filtered]
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run IPO monitor locally")
    parser.add_argument("--dry-run", action="store_true", help="Skip sending email")
    args = parser.parse_args()

    result = main(dry_run=args.dry_run)
    print(json.dumps(result, indent=2))
