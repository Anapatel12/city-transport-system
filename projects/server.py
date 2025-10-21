from flask import Flask, request, jsonify
from fare_calculator import TransportFareCalculator, find_route

app = Flask(__name__)

# Initialize services at startup
try:
    print(" Initializing Ahmedabad Transport API...")
    fare_calculator = TransportFareCalculator()
    print("Services initialized successfully!")
    print(f"Loaded data: BRTS ({len(fare_calculator.buses_data['BRTS'])} routes), "
          f"AMTS ({len(fare_calculator.buses_data['AMTS'])} routes), "
          f"METRO ({len(fare_calculator.buses_data['METRO'])} lines)")
except Exception as e:
    print(f"Fatal startup error: {str(e)}")
    exit(1)

@app.route('/find_route', methods=['GET'])
def handle_route_request():
    """
    Find transport route between two stops
    Parameters:
      - start: Starting stop name
      - end: Destination stop name
    Returns:
      - Route segments with transport details
    """
    start = request.args.get('start')
    end = request.args.get('end')
    
    if not start or not end:
        return jsonify({"error": "Missing start or end parameters"}), 400
    
    try:
        route = find_route(start, end, fare_calculator.buses_data, fare_calculator.stations_data)
        if "error" in route:
            return jsonify(route), 404
        return jsonify(route)
    except Exception as e:
        return jsonify({"error": f"Route finding failed: {str(e)}"}), 500

@app.route('/calculate_fare', methods=['GET'])
def handle_fare_request():
    """
    Calculate fare for a journey
    Parameters:
      - transport: BRTS/AMTS/METRO
      - start: Starting stop
      - end: Destination stop
      - ticket_type: regular/female/male/child (AMTS only)
      - is_child: true/false (BRTS/METRO only)
    Returns:
      - Fare details with breakdown
    """
    transport = request.args.get('transport')
    start = request.args.get('start')
    end = request.args.get('end')
    ticket_type = request.args.get('ticket_type', 'regular')
    is_child = request.args.get('is_child', 'false').lower() == 'true'
    
    if not all([transport, start, end]):
        return jsonify({"error": "Missing transport/start/end parameters"}), 400
    
    try:
        transport = transport.upper()
        if transport == "BRTS":
            result = fare_calculator.calculate_brts_fare(start, end, is_child)
        elif transport == "AMTS":
            result = fare_calculator.calculate_amts_fare(start, end, ticket_type.lower())
        elif transport == "METRO":
            result = fare_calculator.calculate_metro_fare(start, end, is_child)
        else:
            return jsonify({"error": "Invalid transport type. Use BRTS/AMTS/METRO"}), 400
        
        if "error" in result:
            return jsonify(result), 404
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": f"Fare calculation failed: {str(e)}"}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Service health monitoring endpoint"""
    return jsonify({
        "status": "operational",
        "service": "Ahmedabad Transport API",
        "version": "1.0",
        "endpoints": {
            "find_route": "/find_route?start={start}&end={end}",
            "calculate_fare": "/calculate_fare?transport={type}&start={start}&end={end}&[ticket_type]&[is_child]"
        }
    })

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        threaded=True,
        debug=False  
    )