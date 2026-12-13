"""Load the CSV or JSON dataset."""
from pathlib import Path
import pandas as pd


def load_dataset(path: str) -> pd.DataFrame:
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    if file.suffix.lower() == ".csv":
        return pd.read_csv(file)
    if file.suffix.lower() == ".json":
        return pd.read_json(file)
    raise ValueError("Only CSV and JSON files are supported.")
