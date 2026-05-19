import json
from langchain.tools import tool


@tool
def search_flights(query: str):
    """
    Search flights using query like:
    'Delhi to Goa'
    """

    source, destination = query.split(" to ")

    with open("app/data/flights.json", "r") as file:
        flights = json.load(file)

    filtered = []

    for flight in flights:

        if (
            flight["from"].lower() == source.lower()
            and
            flight["to"].lower() == destination.lower()
        ):

            filtered.append(flight)

    filtered = sorted(
        filtered,
        key=lambda x: x["price"]
    )

    return filtered[:3]