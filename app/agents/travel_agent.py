from langchain.agents import AgentType, initialize_agent
from langchain_openai import ChatOpenAI

from tools.flight_tool import search_flights
from tools.hotel_tool import recommend_hotels
from tools.places_tool import discover_places
from tools.weather_tool import get_weather
from tools.budget_tool import calculate_budget

import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)

tools = [
    search_flights,
    recommend_hotels,
    discover_places,
    get_weather,
    calculate_budget
]

travel_agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)