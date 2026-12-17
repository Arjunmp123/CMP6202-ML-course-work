"""Save a tidy comma-separated copy of the dataset in data/processed/.
Run:  python src/make_processed.py
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.data_prep import PROJECT_ROOT, load_raw  # noqa: E402

OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "applicants_clean.csv"

df = load_raw()
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print(f"Saved {OUTPUT_PATH.name}: {df.shape[0]} rows x {df.shape[1]} columns")
