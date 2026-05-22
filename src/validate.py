import pandas as pd

def validate_data(df: pd.DataFrame):
    errors = []

    # 1. Check if empty
    if df.empty:
        errors.append("Dataset is empty")

    # 2. Check missing values
    missing = df.isnull().sum().sum()
    print(f"Total missing values: {missing}")

    # 3. Check duplicates
    duplicates = df.duplicated().sum()
    print(f"Total duplicates: {duplicates}")

    # 4. Basic schema check (example)
    expected_columns = ["gender", "age"]  # عدّل حسب الداتا عندك
    for col in expected_columns:
        if col not in df.columns:
            errors.append(f"Missing column: {col}")

    if errors:
        raise ValueError(f"Data validation failed: {errors}")

    print(" Data validation passed")
    return True