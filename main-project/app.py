from fastapi import FastAPI,Request
from twilio.twiml.messaging_response import MessagingResponse
import os
from datetime import datetime
from fastapi.responses import Response
from dotenv import load_dotenv
from openai import AzureOpenAI


from database import init_db, get_or_create_user, save_message


init_db()


load_dotenv()

azure_client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")


app = FastAPI()






def get_rule_based_response(msg: str) -> str | None:
    
    command = msg.strip().lower()

    if command == "hi":
        return "Hi there! type 'Help' to see what I can do."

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
        return None


def get_ai_response(msg: str) -> str :



    try:
        ai_response = azure_client.chat.completions.create(
            model = deployment_name,
            
            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are a helpful, concise assistant replying to user messages over WhatsApp. "
                        "Keep your responses friendly, clear, and brief (under 1000 characters). "
                        "Avoid overly long lists, preambles, or excessive details unless requested."
                    )
                },
                {"role": "user", "content": msg}
            ],
           
        )

        ai_text = ai_response.choices[0].message.content.strip()

        if not ai_text or ai_text.strip() == "":
            return "Sorry, Nothing generated against ur response !!!, try again."

        return ai_text

    except Exception as e:
        print("error = " , e)
        return "Trouble connectin to the server, try again later.!!!"


def get_response(msg: str) -> str:

    if msg.strip() == "" or msg.strip() == None:
        return "Please type something..."

    rule_response = get_rule_based_response(msg)

    if rule_response:
        return rule_response
    
    return get_ai_response(msg)


@app.post("/whatsapp")
async def msg_reply(request: Request):

    form_data = await request.form()
    msg = form_data.get("Body")
    sender = form_data.get("From")
    
    print("Received: " + msg + " from " + sender)

    reply_text = get_response(msg)

    # Save user message and reply to database

    user_id = get_or_create_user(sender)
    save_message(user_id, msg, reply_text)
    print(f"Saved message exchange for user ID: {user_id}")
    

    twiml_response = MessagingResponse()
    twiml_response.message(reply_text)

    print(type(twiml_response))

    str_msg = str(twiml_response)

    xml = "application/xml"
    
    print("Sending: " + reply_text + " to " + sender)

    return Response(content=str_msg, media_type=xml)


