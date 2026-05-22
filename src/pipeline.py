from src.logger import logger
from src.extract import extract_data
from src.transform import transform_data
from src.load import save_parquet
from src.validate import validate_data
from src.monitor import write_status

def run_pipeline():
    write_status("SUCCESS", "Pipeline completed successfully")
    # اذا حدث خطأ في اي خطوه اكتب e
    write_status("FAILED", str("e"))
    logger.info(" Pipeline started")

    df = extract_data("data/raw/healthcare-dataset-stroke-data.csv")
    logger.info(f"Data loaded: {df.shape}")

    validate_data(df)

    cleaned_df = transform_data(df)
    logger.info(f"Data cleaned: {cleaned_df.shape}")

    save_parquet(cleaned_df, "data/processed/clean_data.parquet")
    logger.info(" Data saved successfully")

    logger.info(" Pipeline finished successfully")

if __name__ == "__main__":
    run_pipeline()