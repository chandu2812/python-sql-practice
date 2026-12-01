raw_logs = [
    {"bus_id": "B101", "route": "Chennai-Central", "passengers": 45},
    {"bus_id": "B102", "route": "Tambaram", "passengers": None},
    {"bus_id": "B103", "route": "Guindy", "passengers": -5},
    {"bus_id": "B104", "route": "Adyar", "passengers": 32},
    {"bus_id": "B105", "route": "Velachery", "passengers": 0},
    {"bus_id": "B106", "route": "Anna Nagar"}  # Missing 'passengers' key!
]

def clean_logs(logs):
    valid_records=[]
    drop_count=0
    for log in logs:
        passengers=log.get("passengers")  
        if passengers is not None and passengers>= 0:
            valid_records.append(log)
        else: 
            drop_count=drop_count+1
    return valid_records,drop_count
cleaned_logs,dropped_count =clean_logs(raw_logs)
print("Clean records count:", len(cleaned_logs))
print("Dropped records count:", dropped_count)
print(cleaned_logs)
