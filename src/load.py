import os
from google.cloud import bigquery

# -------------------------
# Save as Parquet
# -------------------------
def load_to_parquet(df, output_path):

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_parquet(output_path, index=False)

    print(f"✅ Parquet saved: {output_path}")


# -------------------------
# Load to BigQuery
# -------------------------
def load_to_bigquery(df):

    project_id = "stroke-data-project"
    dataset_id = "stroke_dataset"
    table_name = "stroke_data"

    client = bigquery.Client(project=project_id)

    table_id = f"{project_id}.{dataset_id}.{table_name}"

    job = client.load_table_from_dataframe(df, table_id)
    job.result()

    print(f"🚀 Loaded to BigQuery: {table_id}")