
from langchain.agents import create_agent
from Prompt.prompt1 import search_prompt
from Models.models import Groq
from Tools.tools import search_tool

prompt = search_prompt()
tools = search_tool()
model = Groq()


def search_agent():
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=prompt
    )

    return agent
