from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

import os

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

    discount_percentage = {"bronze": 0.05, "silver": 0.1, "gold": 0.2}.get(discounttier, 0)
    discount = discount_percentage.get(discounttier, 0)
    print(f"Discount {discount}")
    final_price = price * (1 - discount)
    print(f"Final price {final_price}")
    return final_price


def main():
    print("Agent loop")

if __name__ == "__main__":
    main()