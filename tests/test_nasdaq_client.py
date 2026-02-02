# tests/test_nasdaq_client.py
import pytest
from unittest.mock import patch, Mock
from nasdaq_client import fetch_ipos_for_month

def test_fetch_ipos_returns_list():
    mock_response = Mock()
    mock_response.json.return_value = {
        "data": {
            "priced": {
                "rows": [
                    {
                        "proposedTickerSymbol": "TEST",
                        "sharesOffered": "10,000,000",
                        "proposedSharePrice": "$20.00",
                        "pricedDate": "02/02/2026"
                    }
                ]
            }
        }
    }
    mock_response.status_code = 200

    with patch('nasdaq_client.requests.get', return_value=mock_response):
        result = fetch_ipos_for_month("2026-02")

    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0]["proposedTickerSymbol"] == "TEST"

def test_fetch_ipos_returns_empty_list_when_no_ipos():
    mock_response = Mock()
    mock_response.json.return_value = {
        "data": {
            "priced": {
                "rows": []
            }
        }
    }

    with patch('nasdaq_client.requests.get', return_value=mock_response):
        result = fetch_ipos_for_month("2026-02")

    assert result == []

def test_fetch_ipos_handles_missing_data():
    mock_response = Mock()
    mock_response.json.return_value = {}

    with patch('nasdaq_client.requests.get', return_value=mock_response):
        result = fetch_ipos_for_month("2026-02")

    assert result == []
