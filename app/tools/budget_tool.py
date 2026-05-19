from langchain.tools import tool


@tool
def calculate_budget(
    flight_price: int,
    hotel_price: int,
    days: int
):
    """
    Calculate total travel budget
    """

    local_expense = days * 1000

    total = (
        flight_price
        + hotel_price
        + local_expense
    )

    return {

        "flight": flight_price,

        "hotel": hotel_price,

        "local": local_expense,

        "total": total

    }