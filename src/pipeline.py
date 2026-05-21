import logging
from src.extract import extract_data
from src.transform import transform_data, check_data_quality
from src.load import load_to_parquet, load_to_bigquery

# ------------------------
# Logging Setup
# ------------------------
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():

    try:
        logging.info("Pipeline started")

        raw_path = "data/raw/stroke_data.csv"
        parquet_path = "data/processed/clean_data.parquet"

        logging.info("Extracting data")
        df = extract_data(raw_path)

        logging.info("Transforming data")
        df = transform_data(df)

        check_data_quality(df)

        logging.info("Saving Parquet")
        load_to_parquet(df, parquet_path)

        logging.info("Loading to BigQuery")
        load_to_bigquery(df)

        logging.info("Pipeline completed successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {str(e)}")
        raise


if __name__ == "__main__":
    run_pipeline()