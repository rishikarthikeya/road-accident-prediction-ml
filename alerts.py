from twilio.rest import Client

# Twilio credentials (replace with your actual keys)
account_sid = "your_account_sid"
auth_token = "your_auth_token"
client = Client(account_sid, auth_token)

def send_alert(phone, message):
    msg = client.messages.create(
        body=message,
        from_="+1234567890",  # Replace with your Twilio number
        to=phone
    )
    print(f"✅ Alert sent to {phone}: {msg.sid}")

# Example usage
if __name__ == "__main__":
    send_alert("+911234567890", "⚠️ Road accident risk detected in your area. Drive safe!")
