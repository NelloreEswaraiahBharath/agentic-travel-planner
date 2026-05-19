import json
from langchain.tools import tool


@tool
def recommend_hotels(city: str):
    """
    Recommend hotels by city
    """

    with open("app/data/hotels.json", "r") as file:
        hotels = json.load(file)

    filtered = []

    for hotel in hotels:

        if hotel["city"].lower() == city.lower():

            filtered.append(hotel)

    filtered = sorted(
        filtered,
        key=lambda x: x["price_per_night"]
    )

    return filtered[:3]