"""Reusable data-loading and feature-definition helpers for the university-starts project.

EDIT the column lists below so they match your dataset. Everything else in the notebooks
reads from here, so you only have to change things in one place.
"""

from pathlib import Path

import pandas as pd

# Project root = the folder that contains data/, notebooks/, src/ ...
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "applicants.csv"

TARGET = "Started"                       # 1 = started university, 0 = did not
CLASS_ORDER = [0, 1]
CLASS_NAMES = {0: "Did not start", 1: "Started"}

# Column groups (EDIT) -------------------------------------------------------
# Integer/text codes for UNORDERED categories -> one-hot encoded.
NOMINAL_COLS = [
    "Subject area",
    "Provider",
    "Application route",
    "Region",
]

# Yes/No flags already coded 0/1.
BINARY_COLS = [
    "Firm choice",
    "Unconditional offer",
    "Gender",
]

# Sensitive column used ONLY to audit fairness, never as a reason to drop it silently.
GROUP_COL = "Gender"

# Columns recorded AFTER the intended prediction time (results day, clearing, etc.).
# They are removed from X before the train/test split: using them would be leakage.
LEAKAGE_COLS = [
    "Results day grades met",
    "Clearing",
]


def load_raw(path=RAW_DATA_PATH):
    """Load the untouched dataset and tidy column names only (no rows or values change)."""
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    return df


def numeric_cols(df):
    """Every feature that is genuinely numeric (not a coded category, flag, leakage column or target)."""
    excluded = set(NOMINAL_COLS) | set(BINARY_COLS) | set(LEAKAGE_COLS) | {TARGET}
    return [c for c in df.columns if c not in excluded]
