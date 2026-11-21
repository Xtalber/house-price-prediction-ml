"""Data loader for House Price Prediction (California Housing)."""
from pathlib import Path
import pandas as pd
from sklearn.datasets import fetch_california_housing


def load_data(data_dir: Path | None = None) -> tuple[pd.DataFrame, str]:
    ds = fetch_california_housing(as_frame=True)
    df = ds.frame.copy()
    return df, "MedHouseVal"
