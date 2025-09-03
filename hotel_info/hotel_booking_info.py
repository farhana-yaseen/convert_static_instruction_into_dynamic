
from agents import function_tool

@function_tool
def hotel_info():
    
    hotel_detail = [

        {
        "name": "Pearl Continental Lahore",
        "description": "A 5-star luxury hotel located in the heart of Lahore, ideal for business and leisure travelers.",
        "amenities": ["Free WiFi", "Swimming Pool", "Spa", "Gym", "Business Center", "Airport Shuttle"],
        "rooms_available": 40
        },
        {
        "name": "Serena Hotel Islamabad",
        "description": "Elegant hotel surrounded by gardens with traditional Pakistani architecture and luxury service.",
        "amenities": ["Free Parking", "Spa", "Fine Dining", "Meeting Rooms", "Free WiFi", "Fitness Center"],
        "rooms_available": 35
        },
        {
        "name": "Movenpick Hotel Karachi",
        "description": "Upscale hotel in central Karachi with multiple restaurants and top-tier conference facilities.",
        "amenities": ["Pool", "Gym", "Restaurant", "Conference Halls", "24/7 Room Service"],
        "rooms_available": 50
        },
        {
        "name": "Hotel One Murree",
        "description": "A mid-range hotel offering comfortable accommodation and scenic views in the hill station of Murree.",
        "amenities": ["Room Heater", "Free WiFi", "On-site Restaurant", "Family Suites", "Parking"],
        "rooms_available": 22
        },
        {
        "name": "Ramada Multan",
        "description": "Modern hotel in Multan offering business and leisure amenities near the city center.",
        "amenities": ["Gym", "Pool", "Business Center", "Airport Shuttle", "Laundry Services"],
        "rooms_available": 28
        }

    ]
    return hotel_detail