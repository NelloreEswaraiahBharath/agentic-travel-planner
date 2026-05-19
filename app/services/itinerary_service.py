from tools.flight_tool import search_flights
from tools.hotel_tool import recommend_hotels
from tools.places_tool import discover_places
from tools.budget_tool import calculate_budget
from tools.weather_tool import get_weather


def generate_trip_plan(
    source,
    destination,
    days,
    budget
):

    # FLIGHTS

    flights = search_flights.invoke({
        "query": f"{source} to {destination}"
    })

    # HOTELS

    hotels = recommend_hotels.invoke({
        "city": destination
    })

    # PLACES

    places = discover_places.invoke({
        "city": destination
    })

    # WEATHER

    weather = get_weather.invoke({
        "latitude": 15.2993,
        "longitude": 74.1240
    })

    # SELECT BEST OPTIONS

    selected_flight = (
        flights[0]
        if flights else {}
    )

    selected_hotel = (
        hotels[0]
        if hotels else {}
    )

    # HOTEL TOTAL

    hotel_total = (
        selected_hotel.get(
            "price_per_night",
            0
        ) * days
    )

    # BUDGET

    budget_data = calculate_budget.invoke({

        "flight_price": selected_flight.get(
            "price",
            0
        ),

        "hotel_price": hotel_total,

        "days": days

    })
    # ITINERARY

    itinerary = []

    for i in range(days):

        activity = (
            places[i]["name"]
            if i < len(places)
            else "Free Exploration"
        )

        itinerary.append({

            "day": i + 1,

            "activity": activity

        })

    return {

        "flight": selected_flight,

        "hotel": selected_hotel,

        "weather": weather,

        "itinerary": itinerary,

        "budget": budget_data
    }