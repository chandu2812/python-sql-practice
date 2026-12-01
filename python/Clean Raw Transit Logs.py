raw_logs = [
    {"bus_id": "B101", "route": "Chennai-Central", "passengers": 45},
    {"bus_id": "B102", "route": "Tambaram", "passengers": None},
    {"bus_id": "B103", "route": "Guindy", "passengers": -5},
    {"bus_id": "B104", "route": "Adyar", "passengers": 32},
    {"bus_id": "B105", "route": "Velachery", "passengers": 0}
]
def clean_logs(logs):
    valid_records = []
    for log in logs:
        if log["passengers"] is not None and log ["passengers"]>=0:
            valid_records.append(log)
    return valid_records    
cleaned_logs =clean_logs(raw_logs)
print("Clean records count:", len(cleaned_logs))
print(cleaned_logs)