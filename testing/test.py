import os
from dotenv import load_dotenv

load_dotenv()

print("SID:", os.getenv("TWILIO_ACCOUNT_SID"))
print("Token:", os.getenv("TWILIO_AUTH_TOKEN")[:5] + "...")  # only show first 5 chars for safety
print("From:", os.getenv("TWILIO_WHATSAPP_NUMBER"))
print("To:", os.getenv("MY_WHATSAPP_NUMBER"))



print("Key starts with:", os.getenv("AZURE_OPENAI_API_KEY")[:5] + "...")
print("Endpoint:", os.getenv("AZURE_OPENAI_ENDPOINT"))
print("Deployment:", os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"))
print("API version:", os.getenv("AZURE_OPENAI_API_VERSION"))