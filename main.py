from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import create_agent
from rich import print

load_dotenv()

def get_weather(city: str) -> str:
    """Get the weather of a city"""
    return f"The weather in {city} is sunny."

def get_location() -> str:
    """Get the location of a city"""
    return f"The location of Akola is in the city center."

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
)

agent = create_agent(
    model,
    tools=[get_weather, get_location],
    system_prompt="You are a helpful assistant that can get the weather and location of a city."
)

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Hello, how is the weather?"
        }
    ]
})
print(response)