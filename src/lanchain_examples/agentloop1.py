from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

import os

from langsmith import traceable

load_dotenv()

MAX_ITERATIONS=10
MODEL="qwen3:latest"

@tool
def get_product_price(product: str) -> float:
    """Look up product price for a product in the catalog"""
    print(f"Looking up price for {product}")
    prices= {"laptop": 1000.44, "headphone": 150,"keyboard": 200.44}
    return prices.get(product, 0)

@tool
def apply_discount(price: float, discounttier: str) -> float:
    """Apply discount tier to the price and return final price
       available tiers: bronze, silver, gold"""

    print(f"Applying discount {discounttier}, price {price}")

    discount_percentage = {"bronze": 0.05, "silver": 0.1, "gold": 0.2}
    discount = discount_percentage.get(discounttier, 0)
    print(f"Discount {discount}")
    final_price = price * (1 - discount)
    print(f"Final price {final_price}")
    return final_price


@traceable(name="langchain Agent loop")
def run_agent(question: str): 
    print(f"Question: {question}")
    tools= [get_product_price, apply_discount]
    tools_dict = {t.name: t for t in tools}

    llm = init_chat_model(f"ollama:{MODEL}", temperature=0)
    ll_with_tools = llm.bind_tools(tools)
    print(f"question {question}")
    print("="  * 60)

    messages = [
         SystemMessage(
             content="You are a helpful shopping assistant. you have " \
             "access to product catelog tool and discount tool" \
             "STRIC RULES" \
             "1. never guess prices, call get_product_price to get prices" \
             "2. apply discount with apply_discount, only after getting price" \
             "3. pass the exact price, do not send made up numbers" \
             "4. if user does not include discount tier, do not apply or assume")
             ,
             HumanMessage(content=question)
        ]
    for i in range(MAX_ITERATIONS):
        print("Iteration", i)
        aiMessage = ll_with_tools.invoke(messages)
        tool_calls = aiMessage.tool_calls
        print(tool_calls)

        # No tool requested: this is the final answer
        if not tool_calls:
            return aiMessage.content

        # Tool requested: run it and send the result back
        messages.append(aiMessage)
        for tool_call in tool_calls:
            selected_tool = tools_dict[tool_call["name"]]
            result = selected_tool.invoke(tool_call["args"])
            print(f"Tool {tool_call['name']} returned {result}")
            messages.append(
                ToolMessage(content=str(result), tool_call_id=tool_call["id"])
            )

    # Loop finished without a final answer
    return "Stopped: reached max iterations"
    



if __name__ == "__main__":
    print("Starting")
    price=run_agent("What is the price of a laptop after applying gold discount?")
    print(price)