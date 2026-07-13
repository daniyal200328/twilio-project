from langchain.tools import tool
from datetime import datetime


@tool
def get_time() -> str:
    """Use this to answer any question about the current time."""
    return datetime.now().strftime("%I:%M %p")


@tool
def get_date() -> str:
    """Use this to answer any question about today's date."""
    return datetime.now().strftime("%B %d, %Y")


@tool
def get_greeting() -> str:
    """Use this when the user greets the bot, e.g. says hi or hello."""
    return "Hi there! I'm your assistant bot. Ask me for help to see what I can do."


@tool
def get_help() -> str:
    """Use this when the user asks what the bot can do, or asks for help/commands."""
    return (
        "I can help with: greetings, the current time, today's date, "
        "info about this bot, the services it offers, or general questions."
    )


@tool
def get_about() -> str:
    """Use this when the user asks what this bot is or who built it."""
    return "This bot was built as part of a Twilio + FastAPI chatbot training project."


@tool
def get_services() -> str:
    """Use this when the user asks what services or features this bot offers."""
    return "I can tell you the time, the date, answer general questions, and more."


all_tools = [get_time, get_date, get_greeting, get_help, get_about, get_services]