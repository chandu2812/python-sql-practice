raw_trips = [
    {"trip_id": "T101", "route": "Chennai-Central", "passengers": 45},
    {"trip_id": "T102", "route": "Tambaram", "passengers": 30},
    {"trip_id": "T101", "route": "Chennai-Central", "passengers": 45},  # Duplicate!
    {"trip_id": "T103", "route": "Adyar", "passengers": 25},
    {"trip_id": "T102", "route": "Tambaram", "passengers": 30},         # Duplicate!
    {"trip_id": "T104", "route": "Guindy", "passengers": 50}
]

def deduplicate_logs(logs):
    seen_ids = set()
    unique_logs = []
    duplicate_count = 0
    for log in logs :
        trip_id = log.get("trip_id")
        
        if trip_id is not None and trip_id not in seen_ids:
            seen_ids.add(trip_id)
            unique_logs.append(log)
        else:
            duplicate_count += 1
    
    return unique_logs, duplicate_count

clean_trips, dupes = deduplicate_logs(raw_trips)
print("Unique logs count:", len(clean_trips))
print("Duplicates skipped:", dupes)
print(clean_trips)
