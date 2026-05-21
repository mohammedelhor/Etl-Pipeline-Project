import pandas as pd
import numpy as np

def clean_all_columns(df):

    df = df.copy()

    for col in df.columns:

        # -------------------------
        # 1) التعامل مع الأعمدة النصية
        # -------------------------
        if df[col].dtype == "object":

            df[col] = df[col].fillna("unknown")

            # إزالة المسافات
            df[col] = df[col].astype(str).str.strip()

            # توحيد القيم الفارغة النصية
            df[col] = df[col].replace(
                ["", " ", "NA", "N/A", "null", "None"],
                "unknown"
            )

        # -------------------------
        # 2) الأعمدة الرقمية
        # -------------------------
        else:

            df[col] = pd.to_numeric(df[col], errors="coerce")

            # استبدال القيم غير الصالحة
            median = df[col].median()

            if pd.isna(median):
                median = 0

            df[col] = df[col].fillna(median)

            # معالجة inf
            df[col] = df[col].replace([np.inf, -np.inf], median)
            return df
def fix_binary_columns(df):

    binary_map = {
        "Yes": 1,
        "No": 0,
        "yes": 1,
        "no": 0
    }

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].replace(binary_map)

    return df            

def transform_data(df):

    df = clean_all_columns(df)
    df = fix_binary_columns(df)

    return df

    # -------------------------
    # 3) Feature Engineering
    # -------------------------

    # Age groups (تصنيف العمر)
    if "age" in df.columns:
        df["age_group"] = pd.cut(
            df["age"],
            bins=[0, 18, 35, 55, 100],
            labels=["child", "young", "adult", "senior"]
        )

    # BMI category
    if "bmi" in df.columns:
        df["bmi_category"] = pd.cut(
            df["bmi"],
            bins=[0, 18.5, 25, 30, 100],
            labels=["underweight", "normal", "overweight", "obese"]
        )

    # -------------------------
    # 4) Encoding categorical columns
    # -------------------------
    categorical_cols = df.select_dtypes(include=["object"]).columns

    for col in categorical_cols:
        df[col] = df[col].astype("category").cat.codes

    # -------------------------
    # 5) Outlier handling (IQR method)
    # -------------------------
    numeric_cols = df.select_dtypes(include=["number"]).columns

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df[col] = np.where(df[col] < lower, lower, df[col])
        df[col] = np.where(df[col] > upper, upper, df[col])

    return df


def check_data_quality(df):
    print("\n🔍 Data Quality Report")
    print("----------------------")
    print("Missing values:\n", df.isnull().sum())
    print("\nTotal missing:", df.isnull().sum().sum())
    print("\nData shape:", df.shape)
