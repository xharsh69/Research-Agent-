from langchain_tavily import TavilySearch

def search_tool():
    tool = TavilySearch(max_results=5)
    return [tool]

    