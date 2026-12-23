import pandas as pd 
import requests
from sqlalchemy import URL,create_engine,text
def extract_clean_users(api_url):
    response=requests.get(api_url, timeout=10)
    response.raise_for_status()
    raw_users=response.json()
    
    clean_users =[]
    for user in raw_users:
        clean_users.append({
            "user_id": user.get("id"),
            "full_name":user.get("name"),
            "email":user.get("email"),
            "city":user.get("address", {}).get("city")
        })
    return clean_users
API_URL="https://" + "jsonplaceholder.typicode.com/users"
users_list=extract_clean_users(API_URL)
df_users=pd.DataFrame(users_list)
url =URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="********",
    host="localhost",
    port=5432,
    database="practice"
)    
engine=create_engine(url)
with engine.begin()as conn:
    conn.execute(text("TRUNCATE TABLE api_users"))
df_users.to_sql("api_users",engine,if_exists="append",index=False)
print(f"loaded {len(df_users)}API users into postgreSQL!")