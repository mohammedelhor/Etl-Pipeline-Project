from src.extract import extract_data
from src.transform import transform_data, check_data_quality

def run_test():

    # 1) Extract
    df = extract_data("data/raw/stroke_data.csv")
    print("✅ Extract done")

    # 2) Transform
    df_clean = transform_data(df)
    print("✅ Transform done")

    # 3) Check data quality
    check_data_quality(df_clean)

    # 4) Preview
    print("\n📊 Sample Data:")
    print(df_clean.head())

if __name__ == "__main__":
    run_test()