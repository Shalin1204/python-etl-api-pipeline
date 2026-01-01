import logging
from extract import extract_users
from transform import transform_users
from load import save_to_csv, load_to_db

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    try:
        logging.info("Pipeline started")

        df = extract_users()
        save_to_csv(df, "data/raw/users_raw.csv")
        logging.info("Raw data saved")
        logging.info("Data extracted")

        df = transform_users(df)
        logging.info("Data transformed")

        save_to_csv(df, "data/processed/users_clean.csv")
        load_to_db(df)

        logging.info("Pipeline completed successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()
