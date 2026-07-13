import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage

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
)

agent = create_agent(
    model=llm,
    tools=all_tools,
    system_prompt=system_prompt
)


def get_agent_response(msg: str) -> str:
    
    response = agent.invoke(
        {
            "messages": [HumanMessage(content=msg)]
        })

    # print("This is response = " , response)
    # print("\n\n\n")

    # print("Response type = " , type(response))
    # print("\n\n\n")

    # print("Response message All= " , response["messages"])
    # print("\n\n\n")

    # print("Response message at 0 = " , response["messages"][0])
    # print("\n\n\n")

    # print("Response message last = " , response["messages"][-1])
    # print("\n\n\n")

    # print("Response message content = " , response["messages"][-1].content)
    # print("\n\n\n")

    return response["messages"][-1].content
