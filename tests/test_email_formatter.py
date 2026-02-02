# tests/test_email_formatter.py
from email_formatter import format_email_body, format_email_subject

def test_format_email_subject_with_count():
    result = format_email_subject(3)
    assert "3" in result
    assert "IPO" in result

def test_format_email_subject_no_ipos():
    result = format_email_subject(0)
    assert "No" in result or "0" in result

def test_format_email_body_lists_tickers():
    ipos = [
        {"proposedTickerSymbol": "AAAA", "_offer_amount": 500_000_000},
        {"proposedTickerSymbol": "BBBB", "_offer_amount": 300_000_000}
    ]
    result = format_email_body(ipos)
    assert "AAAA" in result
    assert "BBBB" in result
    assert "$500" in result or "500M" in result

def test_format_email_body_no_ipos():
    result = format_email_body([])
    assert "No IPOs" in result or "no qualifying" in result.lower()
