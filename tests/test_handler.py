# tests/test_handler.py
import pytest
from unittest.mock import patch, Mock
from datetime import datetime
from handler import lambda_handler

@pytest.fixture
def mock_ipos():
    return [
        {
            "proposedTickerSymbol": "BIG",
            "sharesOffered": "10,000,000",
            "proposedSharePrice": "$25.00",
            "pricedDate": datetime.now().strftime("%m/%d/%Y")
        },
        {
            "proposedTickerSymbol": "SMALL",
            "sharesOffered": "1,000,000",
            "proposedSharePrice": "$10.00",
            "pricedDate": datetime.now().strftime("%m/%d/%Y")
        }
    ]

def test_lambda_handler_fetches_filters_and_sends(mock_ipos):
    with patch('handler.fetch_ipos_for_month', return_value=mock_ipos) as mock_fetch, \
         patch('handler.send_email') as mock_send:

        result = lambda_handler({}, None)

        mock_fetch.assert_called_once()
        mock_send.assert_called_once()

        # Verify only BIG ticker was included (>$200M)
        call_args = mock_send.call_args
        body = call_args.kwargs.get('body') or call_args[1].get('body') or call_args[0][2]
        assert "BIG" in body
        assert "SMALL" not in body

def test_lambda_handler_returns_success():
    with patch('handler.fetch_ipos_for_month', return_value=[]), \
         patch('handler.send_email'):

        result = lambda_handler({}, None)

        assert result["statusCode"] == 200

def test_lambda_handler_sends_email_when_no_qualifying_ipos():
    with patch('handler.fetch_ipos_for_month', return_value=[]), \
         patch('handler.send_email') as mock_send:

        result = lambda_handler({}, None)

        mock_send.assert_called_once()
        call_args = mock_send.call_args
        subject = call_args.kwargs.get('subject') or call_args[0][1]
        assert "No" in subject or "0" in subject
