import pandas as pd
from sqlalchemy import URL, create_engine, text

raw_data = [
    {"trip_id": "T101", "route": "Chennai-Central", "passengers": 45},
    {"trip_id": "T102", "route": "Tambaram", "passengers": None},
    {"trip_id": "T103", "route": "Guindy", "passengers": -5},
    {"trip_id": "T104", "route": "Adyar", "passengers": 32},
    {"trip_id": "T105", "route": "Velachery", "passengers": 28}
]

df = pd.DataFrame(raw_data)
df_clean = df.dropna(subset=["passengers"]).copy()
df_clean = df_clean[df_clean["passengers"] > 0]
df_clean["passengers"] = df_clean["passengers"].astype(int)

# DB_URL = "postgresql+psycopg2://postgres:chandu2006#@localhost:5432/practice"
# engine = create_engine(DB_URL)
url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="keep ur password here",
    host="localhost",
    port=5432,
    database="practice"
)
engine =create_engine(url)


with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE clean_transit_trips;"))

df_clean.to_sql("clean_transit_trips", engine, if_exists="append", index=False)
print(f"Successfully loaded {len(df_clean)} rows into PostgreSQL!")
