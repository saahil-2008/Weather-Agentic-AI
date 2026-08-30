import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-pro-preview",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)

#taking response

response = llm.invoke("What is tool calling in langchain")
print("\nResponse: ", response.content)

#defining a tool

def add_tool(statement:str):->str
    """ 
    
    """
    sum=0
    for letter in statement:
        if letter.isdigit():
            sum=int(letter)+sum
    return f"The sum of digits is {sum}"

    
    

