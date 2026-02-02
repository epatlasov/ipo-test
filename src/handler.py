# src/handler.py
import os
import logging
from datetime import datetime

from nasdaq_client import fetch_ipos_for_month
from filter import filter_ipos
from email_formatter import format_email_subject, format_email_body
from email_sender import send_email

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    """
    Main Lambda handler for IPO monitoring.
    Fetches today's IPOs, filters for offers > $200M, sends email alert.
    """
    try:
        now = datetime.now()
        month_str = now.strftime("%Y-%m")
        target_date = now.strftime("%m/%d/%Y")

        logger.info(f"Fetching IPOs for month: {month_str}")

        ipos = fetch_ipos_for_month(month_str)
        logger.info(f"Fetched {len(ipos)} IPOs")

        filtered = filter_ipos(ipos, target_date=target_date, min_offer=200_000_000)
        logger.info(f"Filtered to {len(filtered)} qualifying IPOs")

        subject = format_email_subject(len(filtered))
        body = format_email_body(filtered)

        to_email = os.environ.get('TO_EMAIL', 'default@example.com')
        send_email(to_address=to_email, subject=subject, body=body)
        logger.info(f"Email sent to {to_email}")

        return {
            "statusCode": 200,
            "body": {
                "message": "IPO check completed",
                "ipos_found": len(ipos),
                "ipos_qualifying": len(filtered),
                "tickers": [ipo["proposedTickerSymbol"] for ipo in filtered]
            }
        }
    except Exception as e:
        logger.error(f"Error in IPO monitor: {str(e)}")
        raise
