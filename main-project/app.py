from fastapi import FastAPI,Request
from twilio.twiml.messaging_response import MessagingResponse
import os
from datetime import datetime
from fastapi.responses import Response
app = FastAPI()

def get_response(msg: str) -> str:
    """Decide what text to reply with, based on the user's message."""
    command = msg.strip().lower()

    if command == "hi":
        return "Hi there! I'm your assistant bot. Type 'Help' to see what I can do."

    elif command == "help":
        return (
            "Available commands:\n"
            "Hi - Greet the bot\n"
            "Help - Show this menu\n"
            "Time - Get the current time\n"
            "Date - Get today's date\n"
            "About - Learn about this bot\n"
            "Services - See what this bot offers"
        )

    elif command == "time":
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    elif command == "date":
        current_date = datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {current_date}."

    elif command == "about":
        return "This bot was built as part of a Twilio + FastAPI chatbot training project."

    elif command == "services":
        return "I can respond to: Hi, Help, Time, Date, About, and Services."

    else:
        return "Sorry, I didn't understand that. Type 'Help' to see available commands."

@app.post("/whatsapp")
async def msg_reply(request: Request):

    form_data = await request.form()
    msg = form_data.get("Body")
    sender = form_data.get("From")
    
    print("Received: " + msg + " from " + sender)

    reply_text = get_response(msg)

    twiml_response = MessagingResponse()
    twiml_response.message(reply_text)

    print(type(twiml_response))

    str_msg = str(twiml_response)
    xml = "application/xml"
    print("Sending: " + reply_text + " to " + sender)

    return Response(content=str_msg, media_type=xml)

