



from agents import function_tool

@function_tool
def get_flights(destination: str) -> str:
    return f"Flights found to {destination}: $500, $550 ."

@function_tool
def suggest_hotels(destination: str) -> str:
    return f"Hotels in {destination}: FunduqMAkkah, NooreMadinah ."

# def get_flights(destination):
#     return [
#         {"airline": "AirUmrah", "price": "$500", "duration": "3:30h"},
#         {"airline": "AirMadinah", "price": "$550", "duration": "4h"}
#     ]
# def suggest_hotels(destination):
#     return [
#         {"name": "FunduqMAkkah", "price": "$120/night"},
#         {"name": "NooreMadinah", "price": "$90/night"}
#     ]
