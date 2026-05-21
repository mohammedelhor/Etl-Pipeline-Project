import pandas as pd

def extract_data(file_path):
    """
    Extract data from CSV file
    """
    df = pd.read_csv("D:\Graduation Project\healthcare-dataset-stroke-data.csv")
    return df


# اختبار بسيط (اختياري)
if __name__ == "__main__":
    data = extract_data("data/raw/data.csv")
    print(data.head())