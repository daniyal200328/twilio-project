import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, AIMessage
from database import get_conversation_history
from tools import all_tools

load_dotenv()

llm = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
)

system_prompt = (
    "You are a helpful, concise assistant replying to user messages over WhatsApp. "
    "Keep your responses friendly, clear, and brief. "
    "Use the available tools whenever the user's message matches their purpose. "
    "If no tool fits, just answer the question directly and naturally."
    "Use the conversation history for context if relevant."
)

agent = create_agent(
    model=llm,
    tools=all_tools,
    system_prompt=system_prompt
)




def build_chat_history(phone_number: str, limit: int = 5) -> list:
    """Fetch the last `limit` message/response pairs as LangChain message objects."""
    history = get_conversation_history(phone_number)
    recent = history[-limit:]

    chat_history = []
    for entry in recent:
        chat_history.append(HumanMessage(content=entry["message_content"]))
        chat_history.append(AIMessage(content=entry["response_content"]))

    return chat_history



def get_agent_response(msg: str, phone_number: str) -> str:


    chat_history = build_chat_history(phone_number, limit=5)

    print("this is chat history\n\n\n", chat_history)

    messages = chat_history + [HumanMessage(content=msg)]
    
    print("This is the message combnes wiht the New MSG", messages)
    print("\n\n\n")



    response = agent.invoke(
        {
            "messages": messages
        })


    return response["messages"][-1].content
