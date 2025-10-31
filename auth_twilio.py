import os
from twilio.rest import Client

def send_otp_via_twilio(phone: str, code: str):
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    from_phone = os.getenv('TWILIO_FROM_PHONE')
    if not (account_sid and auth_token and from_phone):
        print(f'[OTP-FALLBACK] To={phone} Code={code} (Twilio not configured)')
        return False
    try:
        client = Client(account_sid, auth_token)
        body = f'Your AppleGrowers OTP is: {code} (valid 5 minutes)'
        message = client.messages.create(body=body, from_=from_phone, to=phone)
        print(f'[OTP] Sent via Twilio SID={message.sid} to {phone}')
        return True
    except Exception as e:
        print(f'[OTP] Twilio send error: {e}')
        return False
