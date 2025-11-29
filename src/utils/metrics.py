from typing import Dict
import pandas as pd

def compute_period_delta(df: pd.DataFrame, date_col: str, metric: str, split_date) -> Dict[str, float]:
    before = df[df[date_col] < split_date][metric].mean()
    after = df[df[date_col] >= split_date][metric].mean()
    return {
        "before_avg": float(before) if pd.notnull(before) else 0.0,
        "after_avg": float(after) if pd.notnull(after) else 0.0,
        "delta": float((after - before) if pd.notnull(before) and pd.notnull(after) else 0.0),
    }
