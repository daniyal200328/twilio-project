import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
from_number = os.getenv("TWILIO_WHATSAPP_NUMBER")
to_number = os.getenv("MY_WHATSAPP_NUMBER")

# its like connecting to the twillo server using the token and sid above.
client = Client(account_sid, auth_token)

#this is where we send the message.
message = client.messages.create(
    body="This is a test message from my python chatbot.",
    from_=from_number,
    to=to_number
)

print("Message sent! SID:", message.sid )