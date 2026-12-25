from dotenv import load_dotenv
import os

load_dotenv()

def main():
    print("Hello, World!")
    print("Your OpenAI API Key is:", os.getenv("OPENAI_API_KEY"))

if __name__ == "__main__":
    main()