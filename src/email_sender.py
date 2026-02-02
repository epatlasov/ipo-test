# src/email_sender.py
import os
import boto3

def send_email(to_address: str, subject: str, body: str) -> dict:
    """
    Send email via AWS SES.

    Args:
        to_address: Recipient email address
        subject: Email subject
        body: Email body text

    Returns:
        SES send_email response
    """
    if not to_address or not subject:
        raise ValueError("to_address and subject are required")

    ses = boto3.client('ses')

    from_address = os.environ.get('FROM_EMAIL', 'noreply@example.com')

    response = ses.send_email(
        Source=from_address,
        Destination={
            'ToAddresses': [to_address]
        },
        Message={
            'Subject': {
                'Data': subject,
                'Charset': 'UTF-8'
            },
            'Body': {
                'Text': {
                    'Data': body,
                    'Charset': 'UTF-8'
                }
            }
        }
    )

    return response
