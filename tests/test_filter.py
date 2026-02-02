# tests/test_filter.py
import pytest
from filter import parse_price, parse_shares, calculate_offer_amount, filter_ipos, parse_date, dates_match
from datetime import datetime

def test_parse_price_removes_dollar_sign():
    assert parse_price("$20.00") == 20.0

def test_parse_price_handles_range():
    assert parse_price("18.00 - 22.00") == 20.0  # midpoint

def test_parse_price_handles_range_with_dollars_each_side():
    assert parse_price("$18.00 - $22.00") == 20.0

def test_parse_shares_removes_commas():
    assert parse_shares("10,000,000") == 10000000

def test_calculate_offer_amount():
    assert calculate_offer_amount(10000000, 25.0) == 250000000

def test_filter_ipos_above_threshold():
    ipos = [
        {
            "proposedTickerSymbol": "BIG",
            "sharesOffered": "10,000,000",
            "proposedSharePrice": "$25.00",
            "pricedDate": "02/02/2026"
        },
        {
            "proposedTickerSymbol": "SMALL",
            "sharesOffered": "1,000,000",
            "proposedSharePrice": "$10.00",
            "pricedDate": "02/02/2026"
        }
    ]
    result = filter_ipos(ipos, target_date="02/02/2026", min_offer=200_000_000)
    assert len(result) == 1
    assert result[0]["proposedTickerSymbol"] == "BIG"

def test_filter_ipos_by_date():
    ipos = [
        {
            "proposedTickerSymbol": "TODAY",
            "sharesOffered": "10,000,000",
            "proposedSharePrice": "$25.00",
            "pricedDate": "02/02/2026"
        },
        {
            "proposedTickerSymbol": "TOMORROW",
            "sharesOffered": "10,000,000",
            "proposedSharePrice": "$25.00",
            "pricedDate": "02/03/2026"
        }
    ]
    result = filter_ipos(ipos, target_date="02/02/2026", min_offer=200_000_000)
    assert len(result) == 1
    assert result[0]["proposedTickerSymbol"] == "TODAY"

def test_filter_ipos_empty_list():
    result = filter_ipos([], target_date="02/02/2026", min_offer=200_000_000)
    assert result == []

def test_filter_ipos_boundary_condition():
    ipos = [
        {
            "proposedTickerSymbol": "EXACT",
            "sharesOffered": "10,000,000",
            "proposedSharePrice": "$20.00",
            "pricedDate": "02/02/2026"
        }
    ]
    # 10M * $20 = $200M exactly
    result = filter_ipos(ipos, target_date="02/02/2026", min_offer=200_000_000)
    assert len(result) == 1


# Date parsing tests
def test_parse_date_mm_dd_yyyy():
    result = parse_date("02/02/2026")
    assert result == datetime(2026, 2, 2)


def test_parse_date_yyyy_mm_dd():
    result = parse_date("2026-02-02")
    assert result == datetime(2026, 2, 2)


def test_parse_date_empty_string():
    assert parse_date("") is None


def test_parse_date_invalid():
    assert parse_date("not a date") is None


def test_dates_match_same_format():
    assert dates_match("02/02/2026", "02/02/2026") is True


def test_dates_match_different_formats():
    assert dates_match("02/02/2026", "2026-02-02") is True


def test_dates_match_different_dates():
    assert dates_match("02/02/2026", "02/03/2026") is False


def test_filter_ipos_with_different_date_formats():
    """Test that filter works when API returns date in different format."""
    ipos = [
        {
            "proposedTickerSymbol": "TEST",
            "sharesOffered": "10,000,000",
            "proposedSharePrice": "$25.00",
            "pricedDate": "2026-02-02"  # YYYY-MM-DD format from API
        }
    ]
    # Target date in MM/DD/YYYY format
    result = filter_ipos(ipos, target_date="02/02/2026", min_offer=200_000_000)
    assert len(result) == 1
    assert result[0]["proposedTickerSymbol"] == "TEST"
