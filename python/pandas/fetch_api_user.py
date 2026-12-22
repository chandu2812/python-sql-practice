import requests

def extract_clean_users(api_url):
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    raw_users = response.json()
    
    clean_users = []
    for user in raw_users:
        clean_record = {
            "user_id": user.get("id"),
            "full_name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city")
        }
        clean_users.append(clean_record)
        
    return clean_users

URL = "https://" + "jsonplaceholder.typicode.com/users"
users = extract_clean_users(URL)
print(f"Fetched {len(users)} users.")
print("First user:", users[0])
