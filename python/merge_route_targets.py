import pandas as pd 
trips_data = [
    {"trip_id": "T101", "route": "Chennai-Central", "passengers": 45},
    {"trip_id": "T104", "route": "Adyar", "passengers": 32},
    {"trip_id": "T105", "route": "Chennai-Central", "passengers": 28}
]
trips_df = pd.DataFrame(trips_data)
targets_df=pd.read_csv("d:\\practise\\python-sql-practice\\python\\route_targets.csv")

actuals_df = trips_df.groupby("route",as_index =False)["passengers"].sum()

merged_df =pd.merge(targets_df,actuals_df,on="route",how ="left")
merged_df["passengers"]=merged_df["passengers"].fillna(0)
merged_df["difference"]=merged_df["passengers"]-merged_df["daily_target"]

print(merged_df)
