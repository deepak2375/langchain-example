from dotenv import load_dotenv
import os

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from ollama import Tool
from langchain_tavily import TavilySearch

load_dotenv() 

@tool
def search(query: str):
    
    """
        Tool for searching web
        Args:
            query: search query
            Returns:
                search result
    """

    print("Searching for", query)
    result = tavily.search(query=query)
    print("result of search", result)
    return result

llm = ChatOpenAI(model_name="gpt-5.4-mini", temperature=0.2)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, 
    system_prompt=(
        "You are a research assistant. Always use the search tool "
        "for facts about people, news, weather or current events. "
        "Do not answer these from memory."
    ),)


def main():
    print("Hello, World!")
    print("Your OpenAI API Key is:")
    result = agent.invoke({"messages": HumanMessage(content="search for AI princiaple engineer job opening on Linkend In in India , NCR regionwith minium 20 year of experiance")})
    print(result)
    print(result["messages"][-1].text)
                        
if __name__ == "__main__":
    main()