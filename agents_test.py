from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv()  # Load environment variables from .env file


@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result    
    """
    print(f"Searching for: {query}")
    return tavily_client.search(query=query) 

llm = ChatOpenAI(temperature=0, model="gpt-5.5")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-prj1!")

    result = agent.invoke({'messages':[HumanMessage(content="search 3 jobs postings for an ai engineer using langchain in the bay area on linkedin and list their details")]})
    print(result)

if __name__ == "__main__":
    main()