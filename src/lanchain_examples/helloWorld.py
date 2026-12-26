from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()

def main():
    print("Hello, World!")
    print("Your OpenAI API Key is:")

    information = """
         Mukesh Dhirubhai Ambani (born 19 April 1957) is an Indian businessman. He is the chairman and managing director of Reliance Industries, the largest public company in India by market capitalisation in 2025. As of June 2026, he is the richest person in Asia and the 22nd richest in the world, with a net worth of US$91.8 billion.[5][6] He has attracted fame due to his growth and wealth, and criticism for being a plutocrat,[7] and for reports of market manipulation, political corruption, cronyism, and exploitation.[8][9][10][11]

Born in 1957 to Dhirubhai Ambani, the founder of Reliance Industries, and Kokilaben in Aden, Mukesh Ambani completed his studies at St. Xavier's College, Mumbai and Institute of Chemical Technology. He dropped out of Stanford University in 1980 to join Reliance Industries. He expanded the energy ventures of the company, and directed the set up of its largest petroleum refinery at Jamnagar. He took an increasing role in the company after his father developed health issues in the late 1980s. After the death of his father in 2002, the ownership of the companies in the group was divided between him and his younger brother Anil Ambani.[12] Later, he expanded the portfolio of the group and launched or acquired several ventures in energy, finance, healthcare, media, telecommunications, and sports.
    """

    summary_template = """
        given the information {information} about a person, I want you to creat
        1. A short summary of the person in 2-3 sentences.
        2. 2-3 interesting facts about the person.
    """

    summary_prompt = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    llm = ChatOpenAI(model_name="gpt-5.4-mini", temperature=0.2)
    #llm = ChatOllama(model="gemma3:270m", temperature=0.2)
    chain = summary_prompt | llm
   # chain = llm.invoke(summary_prompt.format(information=information))

  #  print(chain.content)

    response = chain.invoke({"information": information})

    print("Summary and Interesting Facts:")
    print(response.content)



if __name__ == "__main__":
    main()