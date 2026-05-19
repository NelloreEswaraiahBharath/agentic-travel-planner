import json
from langchain.tools import tool


@tool
def discover_places(city: str):
    """
    Discover tourist places by city
    """

    with open("app/data/places.json", "r") as file:
        places = json.load(file)

    filtered = []

    for place in places:

        if place["city"].lower() == city.lower():

            filtered.append(place)

    filtered = sorted(
        filtered,
        key=lambda x: x["rating"],
        reverse=True
    )

    return filtered[:5]