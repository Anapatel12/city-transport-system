import json
# Load bus data from buses.json with error handling
try:
    with open("buses.json", "r") as file:
        buses_data = json.load(file)
except FileNotFoundError:
    print("Error: buses.json file not found.")
    exit(1)
except json.JSONDecodeError:
    print("Error: buses.json contains invalid JSON data.")
    exit(1)
except Exception as e:
    print(f"An unexpected error occurred while loading buses.json: {str(e)}")
    exit(1)

# Initialize empty station mappings
stations = {"amts": {}, "brts": {}, "metro": {}}

# Process each transport type (AMTS, BRTS, Metro)
for transport_type, buses in buses_data.items():
    transport_type_lower = transport_type.lower()

    if transport_type_lower == "brts":
        for bus_number, route_data in buses.items():
            route_name = route_data["name"]
            route_stops = route_data["route"]

            for stop in route_stops:
                # Store original case for display, frontend will handle case-insensitive search
                if stop not in stations["brts"]:
                    stations["brts"][stop] = []

                stations["brts"][stop].append({
                    "bus_number": bus_number,
                    "bus_name": route_name
                })

    elif transport_type_lower == "amts":
        for bus_number, routes in buses.items():
            for route in routes:
                route_name = route["name"]
                route_stops = route["route"]

                for stop in route_stops:
                    if stop not in stations["amts"]:
                        stations["amts"][stop] = []

                    stations["amts"][stop].append({
                        "bus_number": bus_number,
                        "bus_name": route_name
                    })

    elif transport_type_lower == "metro":
        for line_number, line_data in buses.items():
            route_name = line_data["name"]
            route_stops = line_data["route"]

            for stop in route_stops:
                if stop not in stations["metro"]:
                    stations["metro"][stop] = []

                stations["metro"][stop].append({
                    "bus_number": line_number,
                    "bus_name": route_name
                })

# Save the generated stations data
try:
    with open("stations.json", "w") as file:
        json.dump(stations, file, indent=4)
    print("stations.json updated successfully!")
except Exception as e:
    print(f"Error saving stations.json: {str(e)}")
    exit(1)



# import json

# # Load bus data from buses.json
# with open("buses.json", "r") as file:
#     buses_data = json.load(file)

# # Initialize empty station mappings
# stations = {"amts": {}, "brts": {}, "metro": {}}

# # Process each transport type (AMTS, BRTS, Metro)
# for transport_type, buses in buses_data.items():
#     transport_type_lower = transport_type.lower()  # this loop is used for Convert to lowercase

#     if transport_type_lower == "brts":
#         for bus_number, route_data in buses.items():  # Used For BRTS stores data differently
#             route_name = route_data["name"]
#             route_stops = route_data["route"]

#             for stop in route_stops:
#                 if stop not in stations["brts"]:
#                     stations["brts"][stop] = []

#                 stations["brts"][stop].append({
#                     "bus_number": bus_number,
#                     "bus_name": route_name
#                 })

#     elif transport_type_lower == "amts":
#         for bus_number, routes in buses.items():  # it is used for AMTS 
#             for route in routes:
#                 route_name = route["name"]
#                 route_stops = route["route"]

#                 for stop in route_stops:
#                     if stop not in stations["amts"]:
#                         stations["amts"][stop] = []

#                     stations["amts"][stop].append({
#                         "bus_number": bus_number,
#                         "bus_name": route_name
#                     })

#     elif transport_type_lower == "metro":
#         for line_number, line_data in buses.items():  # used for Metro 
#             route_name = line_data["name"]
#             route_stops = line_data["route"]

#             for stop in route_stops:
#                 if stop not in stations["metro"]:
#                     stations["metro"][stop] = []

#                 stations["metro"][stop].append({
#                     "bus_number": line_number,
#                     "bus_name": route_name
#                 })

# # Save the generated stations data
# with open("stations.json", "w") as file:
#     json.dump(stations, file, indent=4)

# print("stations.json updated successfully!")