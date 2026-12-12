"""Run with:  python -m pytest -q"""
import os, sys
import pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from clean_data import clean_students

RAW = pd.read_csv(os.path.join(ROOT, "student_performance_raw.csv"))


def test_no_duplicates_or_missing_values_remain():
    out = clean_students(RAW)
    assert out.duplicated().sum() == 0
    assert out.isna().sum().sum() == 0


def test_values_are_valid():
    out = clean_students(RAW)
    assert out["study_hours"].between(0, 16).all()
    assert set(out["gender"]) == {"Male", "Female"}


def test_matches_notebook_output():
    nb = pd.read_csv(os.path.join(ROOT, "student_performance_cleaned.csv"))
    out = clean_students(RAW)
    pd.testing.assert_frame_equal(nb, out.reset_index(drop=True), check_dtype=False)
