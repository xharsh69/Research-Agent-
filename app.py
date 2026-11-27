from agent.agent1 import search_agent 

agent = search_agent()

response = agent.invoke({
    "messages": [
        {"role": "user", "content": "Research the latest Agentic AI frameworks"}
    ]
})

print(response["messages"][-1].content)