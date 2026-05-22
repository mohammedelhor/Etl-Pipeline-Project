import pandas as pd

def extract_data(file_path):

    df = pd.read_csv(file_path)
    return df


# اختبار بسيط (اختياري)
if __name__ == "__main__":
    data = extract_data("data/raw/data.csv")
    print(data.head())