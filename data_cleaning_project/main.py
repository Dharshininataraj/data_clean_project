import pandas as pd
import numpy as np
from datetime import datetime


input_file = "data/raw_dataset.csv"
output_file = "output/cleaned_dataset.csv"

df = pd.read_csv(input_file)

print("\n--- ORIGINAL DATA INFO ---")
print(df.info())
print(df.head())



df = df.replace("?", np.nan)

for col in df.columns:
    if df[col].dtype == "object":
        df[col].fillna(df[col].mode()[0], inplace=True)
    else:
        df[col].fillna(df[col].median(), inplace=True)



df.drop_duplicates(inplace=True)



text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].astype(str).str.strip().str.lower()


date_candidates = ["date", "dob", "appointmentdate", "orderdate"]

for col in df.columns:
    if any(key in col.lower() for key in date_candidates):
        try:
            df[col] = pd.to_datetime(df[col], errors="coerce")
        except:
            pass


# -----------------------------
# 5. Fix Data Types
# -----------------------------
for col in df.columns:
    if "age" in col.lower():
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(df[col].median())



df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]



df.to_csv(output_file, index=False)

print("\nCLEANING COMPLETE!")
print(f"Cleaned dataset saved at: {output_file}")
print("\n--- CLEANED DATA INFO ---")
print(df.info())
print(df.head())
