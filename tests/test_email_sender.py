# tests/test_email_sender.py
import pytest
from unittest.mock import patch, Mock
from email_sender import send_email

def test_send_email_calls_ses():
    mock_ses = Mock()

    with patch('email_sender.boto3.client', return_value=mock_ses):
        send_email(
            to_address="test@example.com",
            subject="Test Subject",
            body="Test Body"
        )

    mock_ses.send_email.assert_called_once()
    call_args = mock_ses.send_email.call_args
    assert call_args.kwargs["Destination"]["ToAddresses"] == ["test@example.com"]
    assert call_args.kwargs["Message"]["Subject"]["Data"] == "Test Subject"
    assert call_args.kwargs["Message"]["Body"]["Text"]["Data"] == "Test Body"

def test_send_email_uses_from_email_env_var():
    mock_ses = Mock()

    with patch('email_sender.boto3.client', return_value=mock_ses), \
         patch.dict('os.environ', {'FROM_EMAIL': 'sender@example.com'}):
        send_email(
            to_address="test@example.com",
            subject="Test",
            body="Test"
        )

    call_args = mock_ses.send_email.call_args
    assert call_args.kwargs["Source"] == "sender@example.com"
