import json
from route_finder import load_data, find_route

class TransportFareCalculator:
    def __init__(self):
        self.buses_data, self.stations_data = load_data()
    
    def _validate_route(self, route):
        """Internal method to validate route data"""
        if "error" in route:
            raise ValueError(route["error"])
        if not route.get("segments"):
            raise ValueError("No route segments found")
        return True

    def calculate_brts_fare(self, start, end, is_child=False):
        try:
            route = find_route(start, end, self.buses_data, self.stations_data)
            self._validate_route(route)
            
            brts_segments = [s for s in route["segments"] if s["transport"] == "BRTS"]
            if not brts_segments:
                return {"error": "No BRTS route found"}
            
            total_stations = sum(max(0, len(segment["stops"]) - 1) for segment in brts_segments)
            
            # BRTS fare rules
            if total_stations <= 3:
                fare = 5
            elif 4 <= total_stations <= 5:
                fare = 10
            elif 6 <= total_stations <= 8:
                fare = 15
            elif 9 <= total_stations <= 14:
                fare = 20
            elif 15 <= total_stations <= 20:
                fare = 25
            else:
                fare = 30
            
            if is_child:
                fare = max(5, fare // 2)  # Ensure minimum fare of ₹5 for children
            
            return {
                "status": "success",
                "transport": "BRTS",
                "total_stations": total_stations,
                "fare": fare,
                "is_child": is_child
            }
        except Exception as e:
            return {"error": f"BRTS fare calculation failed: {str(e)}"}

    def calculate_amts_fare(self, start, end, ticket_type="regular"):
        try:
            if ticket_type not in ["regular", "female", "male", "child"]:
                return {"error": "Invalid AMTS ticket type"}
            
            # Special tickets
            if ticket_type == "female":
                return {"status": "success", "fare": 20, "ticket_type": "female"}
            elif ticket_type == "male":
                return {"status": "success", "fare": 45, "ticket_type": "male"}
            elif ticket_type == "child":
                return {"status": "success", "fare": 10, "ticket_type": "child"}
            
            # Regular ticket calculation
            route = find_route(start, end, self.buses_data, self.stations_data)
            self._validate_route(route)
            
            amts_segments = [s for s in route["segments"] if s["transport"] == "AMTS"]
            if not amts_segments:
                return {"error": "No AMTS route found"}
            
            total_stations = sum(max(0, len(segment["stops"]) - 1) for segment in amts_segments)
            
            # AMTS regular fare rules 
            if total_stations <= 3:
                fare = 5
            elif 4 <= total_stations <= 5:
                fare = 10
            elif 6 <= total_stations <= 8:
                fare = 15
            elif 9 <= total_stations <= 14:
                fare = 20
            else:
                fare = 25  #
            
            return {
                "status": "success",
                "transport": "AMTS",
                "total_stations": total_stations,
                "fare": fare,
                "ticket_type": "regular"
            }
        except Exception as e:
            return {"error": f"AMTS fare calculation failed: {str(e)}"}

    def calculate_metro_fare(self, start, end, is_child=False):
        try:
            route = find_route(start, end, self.buses_data, self.stations_data)
            self._validate_route(route)
            
            metro_segments = [s for s in route["segments"] if s["transport"] == "METRO"]
            if not metro_segments:
                return {"error": "No Metro route found"}
            
            total_stations = sum(max(0, len(segment["stops"]) - 1) for segment in metro_segments)
            
            # Metro fare rules 
            if total_stations <= 3:
                fare = 5
            elif 4 <= total_stations <= 7:
                fare = 10
            elif 8 <= total_stations <= 10:
                fare = 15
            elif 11 <= total_stations <= 15:
                fare = 20
            elif 16 <= total_stations <= 18:
                fare = 25
            else:
                fare = 30
            
            if is_child:
                fare = max(5, fare // 2)  # Ensure minimum fare of ₹5 for children
            
            return {
                "status": "success",
                "transport": "METRO",
                "total_stations": total_stations,
                "fare": fare,
                "is_child": is_child
            }
        except Exception as e:
            return {"error": f"Metro fare calculation failed: {str(e)}"}

# Example usage
if __name__ == "__main__":
    calculator = TransportFareCalculator()
    
    # Test cases
    #print("BRTS Adult Fare:", calculator.calculate_brts_fare("LD Engg. College", "Rabari Colony"))
    #print("BRTS Child Fare:", calculator.calculate_brts_fare("LD Engg. College", "Rabari Colony", True))
    #print("AMTS Female Fare:", calculator.calculate_amts_fare("Gujarat University", "Paldi", "female"))
    print("AMTS Regular Fare:", calculator.calculate_amts_fare("Vasna", "Fatehnagar"))
    #print("Metro Adult Fare:", calculator.calculate_metro_fare("Vastral Gam", "Kalupur"))
    #print("Metro Child Fare:", calculator.calculate_metro_fare("Vastral Gam", "Kalupur", True))