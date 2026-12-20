import logging
import pandas as pd
from sqlalchemy import URL, create_engine, text

# Configure logging to write to BOTH etl_pipeline.log and your terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("etl_pipeline.log"),
        logging.StreamHandler()  # This prints logs to your console/terminal
    ]
)

def run_etl():
    logging.info("Starting transit ETL pipeline...")
    try:
        raw_data = [
            {"trip_id": "T101", "route": "Chennai-Central", "passengers": 45},
            {"trip_id": "T102", "route": "Tambaram", "passengers": None},
            {"trip_id": "T103", "route": "Guindy", "passengers": -5},
            {"trip_id": "T104", "route": "Adyar", "passengers": 32},
            {"trip_id": "T105", "route": "Velachery", "passengers": 28}
        ]
        
        df_clean = pd.DataFrame(raw_data).dropna(subset=["passengers"]).copy()
        df_clean = df_clean[df_clean["passengers"] > 0]
        df_clean["passengers"] = df_clean["passengers"].astype(int)
        
        logging.info(f"Transformed data: {len(df_clean)} valid rows remaining.")

        url = URL.create(
            drivername="postgresql+psycopg2",
            username="postgres",
            password="ur pass#",  
            host="localhost",
            port=5432,
            database="practice"
        )
        engine = create_engine(url)

        with engine.begin() as conn:
            conn.execute(text("TRUNCATE TABLE clean_transit_trips;"))
            # Use 'conn' instead of 'engine' to keep it in the same transaction
            df_clean.to_sql("clean_transit_trips", conn, if_exists="append", index=False)

        logging.info(f"Successfully loaded {len(df_clean)} rows into clean_transit_trips.")

    except Exception as e:
        logging.error(f"ETL pipeline failed: {e}")

if __name__ == "__main__":
    run_etl()
