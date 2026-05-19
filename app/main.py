import streamlit as st

from services.itinerary_service import generate_trip_plan


st.set_page_config(
    page_title="AI Travel Planner",
    layout="wide"
)

st.title(" Agentic AI Travel Planner")


# USER INPUTS

cities = [
    "Delhi",
    "Mumbai",
    "Kolkata",
    "Hyderabad",
    "Chennai",
    "Bangalore"
]

source = st.selectbox(
    "Source City",
    cities
)

destination = st.selectbox(
    "Destination City",
    cities
)

days = st.slider(
    "Trip Duration (Days)",
    1,
    7,
    3
)

budget = st.number_input(
    "Budget",
    min_value=1000
)


# BUTTON CLICK

if st.button("Generate Plan"):

    result = generate_trip_plan(
        source,
        destination,
        days,
        budget
    )

    # FLIGHT

    st.subheader(" Flight Selected")

    flight = result["flight"]

    st.success(
        f"""
        Airline: {flight.get('airline', 'N/A')}

        Route: {flight.get('from', '')} → {flight.get('to', '')}

        Price: ₹{flight.get('price', 0)}

        Departure: {flight.get('departure_time', '')}
        """
    )

    # HOTEL

    st.subheader(" Hotel Recommendation")

    hotel = result["hotel"]

    st.success(
        f"""
        Hotel: {hotel.get('name', 'N/A')}

        City: {hotel.get('city', '')}

        Stars: ⭐ {hotel.get('stars', 0)}

        Price/Night: ₹{hotel.get('price_per_night', 0)}
        """
    )

    # WEATHER

    st.subheader(" Weather Forecast")

    for day in result["weather"]:

        st.write(
            f"{day['date']} → "
            f"{day['temperature']}°C"
        )

    # ITINERARY

    st.subheader(" Day-wise Itinerary")

    for day in result["itinerary"]:

        st.write(
            f"Day {day['day']} : "
            f"{day['activity']}"
        )

    # BUDGET

    st.subheader(" Budget Breakdown")

    budget_data = result["budget"]

    st.success(
        f"""
        Flight Cost: ₹{budget_data['flight']}

        Hotel Cost: ₹{budget_data['hotel']}

        Local Expenses: ₹{budget_data['local']}

        Total Estimated Cost: ₹{budget_data['total']}
        """
    )