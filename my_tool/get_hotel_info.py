
from agents import RunContextWrapper, function_tool
from hotel_info.hotel_booking_info import hotel_info

@function_tool
def get_hotel_by_name(name: RunContextWrapper):

    """Retrieve details for a specific hotel by name."""
    
    hotels = hotel_info()

    for hotel in hotels:
        if hotel["name"].lower() == name.lower():
            return hotel
    return {"error": f"Hotel '{name}' not found."}
