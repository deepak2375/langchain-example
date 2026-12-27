from dotenv import load_dotenv
import os

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from ollama import Tool
from langchain_tavily import TavilySearch
from pydantic import BaseModel, Field

load_dotenv()

class source(BaseModel):
    """Scheme for the source used by agent"""
    url: str=Field(description="Source URL")

class agentResponse(BaseModel):
    """Scheme for the agent response"""
    answer: str=Field(description="Agent answer")
    sources: list[source]=Field(default_factory=list, description="Sources")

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
    ),response_format=agentResponse)


def main():
    print("Hello, World!")
    print("Your OpenAI API Key is:")
    result = agent.invoke({"messages": HumanMessage(content="search for AI princiaple engineer job opening on Linkend In in India , NCR regionwith minium 20 year of experiance")})
    print(result)
    print(result["messages"][-1].text)
                        
if __name__ == "__main__":
    main()