import pandas as pd
from src.utils.metrics import compute_period_delta

def test_compute_period_delta_basic():
    df = pd.DataFrame({
        "date": pd.date_range("2025-01-01", periods=4, freq="D"),
        "roas": [2.0, 2.0, 1.0, 1.0]
    })
    split_date = pd.Timestamp("2025-01-03")
    result = compute_period_delta(df, "date", "roas", split_date)
    assert result["before_avg"] == 2.0
    assert result["after_avg"] == 1.0
    assert result["delta"] == -1.0
