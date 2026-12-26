from dotenv import load_dotenv
import os

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from ollama import Tool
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
    print("Delhi weather is Sunny")
    return "Delhi weather is Sunny"

llm = ChatOpenAI(model_name="gpt-5.4-mini", temperature=0.2)
tools = [search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello, World!")
    print("Your OpenAI API Key is:")
    result = agent.invoke({"messages": HumanMessage(content="What's the weather in Delhi?")})
    print(result)
                        
if __name__ == "__main__":
    main()