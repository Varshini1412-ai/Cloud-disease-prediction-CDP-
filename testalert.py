# test_alerts.py
import pytest
from twilio.rest import Client

# Replace with your Twilio credentials
ACCOUNT_SID = "your_account_sid"
AUTH_TOKEN = "your_auth_token"
TO_NUMBER = "+911234567890"      # Your phone number
FROM_NUMBER = "+19876543210"     # Twilio number

@pytest.fixture
def twilio_client():
    """Fixture to create Twilio client"""
    return Client(ACCOUNT_SID, AUTH_TOKEN)

def test_alert_send(twilio_client):
    """Check if alert message can be sent successfully"""
    message = twilio_client.messages.create(
        to=TO_NUMBER,
        from_=FROM_NUMBER,
        body="✅ Test alert from pytest"
    )
    assert message.sid is not None, "Message SID not returned"

def test_alert_message_content(twilio_client):
    """Check if alert message body is correct"""
    message = twilio_client.messages.create(
        to=TO_NUMBER,
        from_=FROM_NUMBER,
        body="⚠️ Risk alert test message"
    )
    assert "alert" in message.body.lower(), "Message body does not contain 'alert'"
