from fastapi import FastAPI,Request
from twilio.twiml.messaging_response import MessagingResponse
import os
from fastapi.responses import Response
app = FastAPI()


@app.post("/whatsapp")
async def msg_reply(request: Request):

    form_data = await request.form()
    msg = form_data.get("Body")
    sender = form_data.get("From")

    print("Received: " + msg + " from " + sender)

    twiml_response = MessagingResponse().message(msg)
    return Response(content=str(twiml_response), media_type="application/xml")