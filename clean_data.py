"""
Reusable cleaning script for the Week 1 Student Performance dataset.

Usage:
    python clean_data.py --input student_performance_raw.csv --output student_performance_cleaned.csv

It repeats the cleaning done in the notebook (Steps 5 and 6), so it can be re-run on any file with the same columns.
"""
import argparse
import numpy as np
import pandas as pd

NUMERIC_FILL = ["study_hours", "attendance_pct", "sleep_hours"]
MAX_STUDY_HOURS = 16  # more than 16 study hours a day is not realistic


def clean_students(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.drop_duplicates().reset_index(drop=True)
    df["gender"] = df["gender"].str.strip().str.title()
    df.loc[df["study_hours"] > MAX_STUDY_HOURS, "study_hours"] = np.nan
    for col in NUMERIC_FILL:
        df[col] = df[col].fillna(df[col].median())
    df["parental_education"] = df["parental_education"].fillna(df["parental_education"].mode()[0])
    return df


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="student_performance_raw.csv")
    ap.add_argument("--output", default="student_performance_cleaned.csv")
    a = ap.parse_args()
    raw = pd.read_csv(a.input)
    out = clean_students(raw)
    out.to_csv(a.output, index=False)
    print(f"Cleaned {raw.shape} -> {out.shape}, missing values left: {int(out.isna().sum().sum())}")
