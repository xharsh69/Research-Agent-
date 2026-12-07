from langchain.agents import create_agent 
from Models.models import Groq
from Prompt.prompt import research_prompt
from Tools.tools import search_tool


def research_agent():
    model = Groq()
    tool = search_tool()
    prompt = research_prompt()

    agent = create_agent(model=model, 
                         tools=tool,
                         system_prompt = prompt)

    return agent 

