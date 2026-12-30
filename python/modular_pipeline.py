import logging
import pandas as pd 
logging.basicConfig(level=logging.INFO,format="%(levelname)s-%(message)s")
def extract_data():
    return [
        {"trip_id": "T101", "route": "Chennai-Central", "passengers": 45},
        {"trip_id": "T102", "route": "Tambaram", "passengers": None},
        {"trip_id": "T103", "route": "Adyar", "passengers": 32}
    ]
def transform_data(raw_list):
    df=pd.DataFrame(raw_list)
    df_clean=df.dropna(subset=["passengers"]).copy()
    df_clean["passengers"] = df_clean["passengers"].astype(int)
    return df_clean
def validate_data(df):
        assert len(df) > 0, "Validation failed: No rows left after cleaning!"
        assert df["trip_id"].is_unique,"validation failed: Duplicate trip_id found"
        assert (df["passengers"] > 0).all(), "Validation failed: Non-positive passengers found!"

def main():
    try:
        raw=extract_data()
        logging.info(F"extracted {len(raw)}rows.")
        
        clean_df =transform_data(raw)
        validate_data(clean_df)
        logging.info(f"validate {len(clean_df)} clean rows successfully!")
        print(clean_df)
        
    except AssertionError as err:
        logging.error(f"pipeline stopped at quality gate: {err}")
if __name__=="__main__":
    main()