import pandas as pd

df = pd.read_csv("d:\\practise\\python-sql-practice\\python\\messy_trips.csv")
print("Raw rows:", len(df))

df_clean = df.dropna(subset=["passengers"]).copy()
df_clean = df_clean.drop_duplicates(subset=["trip_id"])
df_clean = df_clean[df_clean["passengers"] > 0]

route_summary = df_clean.groupby("route")["passengers"].sum()

print("\nClean DataFrame:")
print(df_clean)
print("\nTotal Passengers by Route:")
print(route_summary)
