raw_rows = [
    {"trip_id": "T101", "route": "Chennai-Central", "passengers": "45"},
    {"trip_id": "T102", "route": "Tambaram", "passengers": "N/A"},      # Text error!
    {"trip_id": "T103", "route": "Guindy", "passengers": "-5"},
    {"trip_id": "T104", "route": "Adyar", "passengers": ""},            # Empty string!
    {"trip_id": "T105", "route": "Velachery", "passengers": "38"}
]

def parse_valid_trips(raw_rows):
    valid_trips=[]
    skipped_count=0
    for row in raw_rows:
        try:
            if int(row["passengers"]) > 0:
                valid_trips.append(row)
            else: 
                skipped_count += 1
        except ValueError:
            skipped_count += 1
    return valid_trips,skipped_count  
clean_trips,skipped_count=parse_valid_trips(raw_rows)
print("Clean records count:", len(clean_trips))
print("Skipped records count:", skipped_count)
print("Clean trips:", clean_trips)