
from langchain_core.tools import tool

@tool
def get_weather(city: str, unit: str = "Fahrenheit") -> dict:
    """Get the current weather for a specific city.
    
    Args:
        city: The name of the city.
        unit: The temperature unit, defaults to Fahrenheit.
    """
    weather_info = {
        "location": city,
        "temperature": "72",
        "unit": unit,
    }
    return weather_info

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables (like GOOGLE_API_KEY) from .env
load_dotenv()

# Initialize the Gemini model
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

# Bind the tool to the model
llm_with_tools = llm.bind_tools([get_weather])

# Test it out!
if __name__ == "__main__":
    query = "What is the weather like in Tokyo?"
    print(f"User Query: {query}\n")
    
    # Invoke the model
    response = llm_with_tools.invoke(query)
    
    # The model should decide to call the tool
    print("Model Response (Tool Calls):")
    print(response.tool_calls)
