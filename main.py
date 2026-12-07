from Agent.agent import research_agent 

def execute():
    agent = research_agent()

    query = input("Enter your Qeary here.")

    message = {"messages" : 
        [{"role": "user", "content": query}]}
    

    respons=agent.invoke(message)

    final_respons = respons["messages"][-1].content
    return final_respons

if __name__ == "__main__":
    print(execute())



