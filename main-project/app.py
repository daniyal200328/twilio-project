from fastapi import FastAPI,Request
from twilio.twiml.messaging_response import MessagingResponse
from fastapi.responses import Response
from agent import get_agent_response


from database import init_db, get_or_create_user, save_message


init_db()


app = FastAPI()



@app.post("/whatsapp")
async def msg_reply(request: Request):

    form_data = await request.form()
    msg = form_data.get("Body")
    sender = form_data.get("From")
    
    print("Received: " + msg + " from " + sender)

    reply_text = get_agent_response(msg, sender)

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


