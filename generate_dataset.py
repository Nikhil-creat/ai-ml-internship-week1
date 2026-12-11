"""
Generates the Student Performance dataset used in Week 1.
The data is synthetic (created with NumPy, fixed random seed) and deliberately
contains missing values, duplicate rows, inconsistent text and outliers so that
the data-cleaning steps of the assignment have something real to fix.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000

df = pd.DataFrame({
    "student_id": np.arange(1, n + 1),
    "gender": rng.choice(["Male", "Female"], n),
    "age": rng.integers(17, 25, n),
    "study_hours": np.round(np.clip(rng.normal(5, 2, n), 0.5, 12), 1),
    "attendance_pct": np.round(np.clip(rng.normal(80, 12, n), 35, 100), 1),
    "previous_score": np.round(np.clip(rng.normal(60, 15, n), 10, 100), 1),
    "sleep_hours": np.round(np.clip(rng.normal(7, 1.2, n), 3.5, 10), 1),
    "internet_access": rng.choice(["Yes", "No"], n, p=[0.85, 0.15]),
    "parental_education": rng.choice(["High School", "Bachelors", "Masters", "PhD"], n, p=[0.4, 0.35, 0.2, 0.05]),
    "extra_curricular": rng.choice(["Yes", "No"], n, p=[0.45, 0.55]),
})

edu_bonus = df.parental_education.map({"High School": 0, "Bachelors": 2, "Masters": 3, "PhD": 4})
score = (-12 + edu_bonus + 3.2 * df.study_hours + 0.25 * df.attendance_pct + 0.30 * df.previous_score
         + 1.0 * df.sleep_hours + rng.normal(0, 5, n))
df["final_score"] = np.round(np.clip(score, 0, 100), 1)
df["result"] = np.where(df.final_score >= 50, "Pass", "Fail")

# --- make the data "dirty" on purpose ---
for col, frac in [("study_hours", 0.05), ("attendance_pct", 0.04), ("parental_education", 0.03), ("sleep_hours", 0.02)]:
    df.loc[rng.choice(n, int(n * frac), replace=False), col] = np.nan
df.loc[rng.choice(n, 5, replace=False), "study_hours"] = [30, 35, 40, 28, 32]     # impossible outliers
idx = rng.choice(n, 20, replace=False)
df.loc[idx[:10], "gender"] = df.loc[idx[:10], "gender"].str.lower()               # 'male' / 'female'
df.loc[idx[10:], "gender"] = df.loc[idx[10:], "gender"] + " "                      # trailing space
df = pd.concat([df, df.sample(25, random_state=1)], ignore_index=True)             # 25 duplicate rows
df = df.sample(frac=1, random_state=7).reset_index(drop=True)

df.to_csv("student_performance_raw.csv", index=False)
print("Saved", df.shape)
