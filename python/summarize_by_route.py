clean_logs = [
    {"bus_id": "B101", "route": "Chennai-Central", "passengers": 45},
    {"bus_id": "B103", "route": "Chennai-Central", "passengers": 30},
    {"bus_id": "B104", "route": "Adyar", "passengers": 32},
    {"bus_id": "B105", "route": "Tambaram", "passengers": 50}
]

# Write your function below (no AI tools):
def summarize_by_route(logs):
    route_totals = {}
    # Loop through logs and sum passengers for each route
    for log in logs:
        route = log.get("route")
        passengers = log.get("passengers")
        if route in route_totals:
            route_totals[route] += passengers
        else:
            route_totals[route] = passengers

    return route_totals

# Add this second function to summarize_by_route.py:
def get_busiest_route(route_totals):
    busiest_route = None
    max_passengers = 0
    # Hint: Loop with 'for route, count in route_totals.items():'
    # Update busiest_route and max_passengers whenever count > max_passengers
    for route in route_totals:
        count =route_totals[route]
        if count >max_passengers:
            max_passengers = count
            busiest_route = route
    
    return busiest_route, max_passengers

# Test both functions together:
totals = summarize_by_route(clean_logs)
top_route, top_count = get_busiest_route(totals)
print ("Passenger totals by route:", totals)
print ("Busiest route:", top_route, "with", top_count, "passengers")