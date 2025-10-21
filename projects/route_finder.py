import json
from collections import deque

def load_data():
    """Load data with error handling for missing files"""
    try:
        with open("buses.json", "r") as file:
            buses_data = json.load(file)
        with open("stations.json", "r") as file:
            stations_data = json.load(file)
        return buses_data, stations_data
    except FileNotFoundError as e:
        print(f"Error: Missing required file - {e.filename}")
        exit(1)
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in data files")
        exit(1)

def get_bus_name(buses_data, transport_type, bus_number, stop=None):
    """Returns the display name for a bus route"""
    if transport_type == "BRTS":
        return buses_data["BRTS"][bus_number]["name"]
    elif transport_type == "AMTS":
        if stop:
            for route in buses_data["AMTS"][bus_number]:
                if stop.split()[0] in route["name"]:
                    return route["name"]
        return buses_data["AMTS"][bus_number][0]["name"]
    else:  # METRO
        return buses_data["METRO"][bus_number]["name"]

def reconstruct_path(parent, end_node, buses_data):
    """Rebuilds the path from destination to origin"""
    path_segments = []
    current_segment = []
    interchanges = []
    
    current = end_node
    prev_bus = None
    prev_transport = None
    
    while current:
        stop, transport_type, bus_number = current
        
        # Detect when we change buses
        if prev_bus and (prev_bus != bus_number or prev_transport != transport_type):
            if current_segment:
                path_segments.append({
                    'transport': prev_transport,
                    'bus': prev_bus,
                    'stops': current_segment[::-1]  # Reverse to correct order
                })
                interchanges.append({
                    'at_stop': stop,
                    'from_bus': prev_bus,
                    'to_bus': bus_number,
                    'from_transport': prev_transport,
                    'to_transport': transport_type
                })
                current_segment = []
        
        current_segment.append(stop)
        prev_bus = bus_number
        prev_transport = transport_type
        current = parent.get(current)
    
    # Add the final segment
    if current_segment:
        path_segments.append({
            'transport': prev_transport,
            'bus': prev_bus,
            'stops': current_segment[::-1]
        })
    
    return path_segments[::-1], interchanges[::-1]

def format_route(path_segments, interchanges, buses_data):
    """Formats the route for clear display (unchanged from your version)"""
    formatted_lines = []
    
    for i, segment in enumerate(path_segments):
        # Add bus header
        bus_name = get_bus_name(
            buses_data, 
            segment['transport'], 
            segment['bus'], 
            segment['stops'][0] if segment['stops'] else None
        )
        formatted_lines.append(f"{segment['bus']} ({bus_name})")
        
        # Add stop sequence
        formatted_lines.append(" → ".join(segment['stops']))
        
        # Add interchange info if needed
        if i < len(path_segments) - 1:
            change = interchanges[i]
            formatted_lines.append(
                f"Change to {change['to_transport']} {change['to_bus']} at {change['at_stop']}"
            )
    
    return "\n".join(formatted_lines)

def find_route(start, end, buses_data, stations_data):
    """Finds the shortest route between two stops using BFS"""
    start_lower = start.lower()
    end_lower = end.lower()

    # Validate stops exist
    valid_stops = {
        stop.lower() 
        for stops in stations_data.values() 
        for stop in stops
    }
    if start_lower not in valid_stops or end_lower not in valid_stops:
        return {"error": f"Could not find '{start}' or '{end}' in the network"}

    # BFS initialization
    queue = deque()
    parent = {}
    visited = set()

    # Find all routes that include the starting stop
    for transport_type, buses in buses_data.items():
        transport_lower = transport_type.lower()
        
        if transport_type == "AMTS":
            for bus_number, routes in buses.items():
                for route in routes:
                    route_stops_lower = [stop.lower() for stop in route["route"]]
                    if start_lower in route_stops_lower:
                        actual_stop = route["route"][route_stops_lower.index(start_lower)]
                        key = (actual_stop, transport_type, bus_number)
                        queue.append(key)
                        parent[key] = None
                        visited.add(key)
        else:
            for bus_number, route_data in buses.items():
                route_stops_lower = [stop.lower() for stop in route_data["route"]]
                if start_lower in route_stops_lower:
                    actual_stop = route_data["route"][route_stops_lower.index(start_lower)]
                    key = (actual_stop, transport_type, bus_number)
                    queue.append(key)
                    parent[key] = None
                    visited.add(key)

    # BFS execution
    while queue:
        current_node = queue.popleft()
        current_stop, transport_type, bus_number = current_node
        current_stop_lower = current_stop.lower()

        # Check if we've reached the destination
        if current_stop_lower == end_lower:
            path_segments, interchanges = reconstruct_path(parent, current_node, buses_data)
            return {
                "status": "success",
                "route": format_route(path_segments, interchanges, buses_data),
                "segments": path_segments,
                "interchanges": interchanges
            }

        # Explore current route
        if transport_type == "AMTS":
            for route in buses_data[transport_type][bus_number]:
                route_stops = route["route"]
                route_stops_lower = [stop.lower() for stop in route_stops]
                if current_stop_lower in route_stops_lower:
                    current_idx = route_stops_lower.index(current_stop_lower)
                    if current_idx + 1 < len(route_stops):
                        next_stop = route_stops[current_idx + 1]
                        key = (next_stop, transport_type, bus_number)
                        if key not in visited:
                            parent[key] = current_node
                            queue.append(key)
                            visited.add(key)
        else:
            route_stops = buses_data[transport_type][bus_number]["route"]
            route_stops_lower = [stop.lower() for stop in route_stops]
            current_idx = route_stops_lower.index(current_stop_lower)
            if current_idx + 1 < len(route_stops):
                next_stop = route_stops[current_idx + 1]
                key = (next_stop, transport_type, bus_number)
                if key not in visited:
                    parent[key] = current_node
                    queue.append(key)
                    visited.add(key)

        # Check for possible interchanges
        transport_key = transport_type.lower()
        actual_stop = next(
            (s for s in stations_data[transport_key] if s.lower() == current_stop_lower), 
            None
        )
        if actual_stop:
            for bus_info in stations_data[transport_key][actual_stop]:
                next_bus = bus_info["bus_number"]
                key = (actual_stop, transport_type, next_bus)
                if key not in visited:
                    parent[key] = current_node
                    queue.append(key)
                    visited.add(key)

    return {"error": "No route found between these stops"}

if __name__ == "__main__":
    print("Ahmedabad Public Transport Route Finder")
    print("--------------------------------------")
    
    try:
        buses, stations = load_data()
    except Exception as e:
        print(f"Failed to initialize: {str(e)}")
        exit(1)
    
    test_routes = [
        ("Panjrapole Char Rasta", "Isanpur")
        #("Vastral Gam", "Usmanpura"),
        #("Gujarat University", "Paldi")
    ]
    
    for start, end in test_routes:
        print(f"\nFinding route: {start} → {end}")
        result = find_route(start, end, buses, stations)
        
        if "error" in result:
            print(f"\nError: {result['error']}")
        else:
            print("\nRoute found:")
            print(result["route"])

# import json
# from collections import deque

# def load_data():
    
#     with open("buses.json", "r") as file:
#         buses_data = json.load(file)
#     with open("stations.json", "r") as file:
#         stations_data = json.load(file)
#     return buses_data, stations_data

# def get_bus_name(buses_data, transport_type, bus_number, stop=None):
#     #it Returns the display name for a bus route
#     if transport_type == "BRTS":
#         return buses_data["BRTS"][bus_number]["name"]
    
#     elif transport_type == "AMTS":
#         if stop:
#             for route in buses_data["AMTS"][bus_number]:
#                 if stop.split()[0] in route["name"]:
#                     return route["name"]
#         return buses_data["AMTS"][bus_number][0]["name"]
    
#     else:  # METRO
#         return buses_data["METRO"][bus_number]["name"]

# def reconstruct_path(parent, end_node, buses_data):
#     #Rebuilds the path from destination to origin
#     path_segments = []
#     current_segment = []
#     interchanges = []
    
#     current = end_node
#     prev_bus = None
#     prev_transport = None
    
#     while current:
#         stop, transport_type, bus_number = current
        
#         # Detect when we change buses
#         if prev_bus and (prev_bus != bus_number or prev_transport != transport_type):
#             if current_segment:
#                 path_segments.append({
#                     'transport': prev_transport,
#                     'bus': prev_bus,
#                     'stops': current_segment[::-1]  # Reverse to correct order
#                 })
#                 interchanges.append({
#                     'at_stop': stop,
#                     'from_bus': prev_bus,
#                     'to_bus': bus_number,
#                     'from_transport': prev_transport,
#                     'to_transport': transport_type
#                 })
#                 current_segment = []
        
#         current_segment.append(stop)
#         prev_bus = bus_number
#         prev_transport = transport_type
#         current = parent.get(current)
    
#     # Add the final segment
#     if current_segment:
#         path_segments.append({
#             'transport': prev_transport,
#             'bus': prev_bus,
#             'stops': current_segment[::-1]
#         })
    
#     return path_segments[::-1], interchanges[::-1]

# def format_route(path_segments, interchanges, buses_data):
#     #Formats the route for clear display
#     formatted_lines = []
    
#     for i, segment in enumerate(path_segments):
#         # Add bus header
#         bus_name = get_bus_name(
#             buses_data, 
#             segment['transport'], 
#             segment['bus'], 
#             segment['stops'][0] if segment['stops'] else None
#         )
#         formatted_lines.append(f"{segment['bus']} ({bus_name})")
        
#         # Add stop sequence
#         formatted_lines.append(" → ".join(segment['stops']))
        
#         # Add interchange info if needed
#         if i < len(path_segments) - 1:
#             change = interchanges[i]
#             formatted_lines.append(
#                 f"Change to {change['to_transport']} {change['to_bus']} at {change['at_stop']}"
#             )
    
#     return "\n".join(formatted_lines)

# def find_route(start, end, buses_data, stations_data):
#     #Finds the shortest route between two stops using BFS
#     start_lower = start.lower()
#     end_lower = end.lower()

#     # Validate stops exist
#     valid_stops = {
#         stop.lower() 
#         for stops in stations_data.values() 
#         for stop in stops
#     }
#     if start_lower not in valid_stops or end_lower not in valid_stops:
#         print(f"Error: Could not find '{start}' or '{end}' in the network")
#         return None

#     # BFS initialization
#     queue = deque()
#     parent = {}
#     visited = set()

#     # Find all routes that include the starting stop
#     for transport_type, buses in buses_data.items():
#         transport_lower = transport_type.lower()
        
#         if transport_type == "AMTS":
#             for bus_number, routes in buses.items():
#                 for route in routes:
#                     route_stops_lower = [stop.lower() for stop in route["route"]]
#                     if start_lower in route_stops_lower:
#                         actual_stop = route["route"][route_stops_lower.index(start_lower)]
#                         key = (actual_stop, transport_type, bus_number)
#                         queue.append(key)
#                         parent[key] = None
#                         visited.add(key)
#         else:
#             for bus_number, route_data in buses.items():
#                 route_stops_lower = [stop.lower() for stop in route_data["route"]]
#                 if start_lower in route_stops_lower:
#                     actual_stop = route_data["route"][route_stops_lower.index(start_lower)]
#                     key = (actual_stop, transport_type, bus_number)
#                     queue.append(key)
#                     parent[key] = None
#                     visited.add(key)

#     # BFS execution
#     while queue:
#         current_node = queue.popleft()
#         current_stop, transport_type, bus_number = current_node
#         current_stop_lower = current_stop.lower()

#         # Check if we've reached the destination
#         if current_stop_lower == end_lower:
#             path_segments, interchanges = reconstruct_path(parent, current_node, buses_data)
#             return format_route(path_segments, interchanges, buses_data)

#         # Explore current route
#         if transport_type == "AMTS":
#             for route in buses_data[transport_type][bus_number]:
#                 route_stops = route["route"]
#                 route_stops_lower = [stop.lower() for stop in route_stops]
#                 if current_stop_lower in route_stops_lower:
#                     current_idx = route_stops_lower.index(current_stop_lower)
#                     if current_idx + 1 < len(route_stops):
#                         next_stop = route_stops[current_idx + 1]
#                         key = (next_stop, transport_type, bus_number)
#                         if key not in visited:
#                             parent[key] = current_node
#                             queue.append(key)
#                             visited.add(key)
#         else:
#             route_stops = buses_data[transport_type][bus_number]["route"]
#             route_stops_lower = [stop.lower() for stop in route_stops]
#             current_idx = route_stops_lower.index(current_stop_lower)
#             if current_idx + 1 < len(route_stops):
#                 next_stop = route_stops[current_idx + 1]
#                 key = (next_stop, transport_type, bus_number)
#                 if key not in visited:
#                     parent[key] = current_node
#                     queue.append(key)
#                     visited.add(key)

#         # Check for possible interchanges
#         transport_key = transport_type.lower()
#         actual_stop = next(
#             (s for s in stations_data[transport_key] if s.lower() == current_stop_lower), 
#             None
#         )
#         if actual_stop:
#             for bus_info in stations_data[transport_key][actual_stop]:
#                 next_bus = bus_info["bus_number"]
#                 key = (actual_stop, transport_type, next_bus)
#                 if key not in visited:
#                     parent[key] = current_node
#                     queue.append(key)
#                     visited.add(key)

#     return None  # No route found

# if __name__ == "__main__":
#     print("Ahmedabad Public Transport Route Finder")
#     print("--------------------------------------")
    
#     buses, stations = load_data()
    
#     test_routes = [
#         #("Panjrapole Char Rasta", "Jawahar Chowk"),
#         #("Gujarat University", "Paldi"),
#         ("Vastral Gam", "Usmanpura")
#     ]
    
#     for start, end in test_routes:
#         print(f"\nFinding route: {start} → {end}")
#         route = find_route(start, end, buses, stations)
        
#         if route:
#             print("\nRoute found: 🙂")
#             print(route)
#         else:
#             print("\nNo direct route found Try different stops.🙃")
