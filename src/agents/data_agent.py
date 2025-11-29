import pandas as pd
from typing import Dict, Any
from .base import BaseAgent

class DataAgent(BaseAgent):
    def __init__(self, data_path: str, date_col: str = "date"):
        super().__init__(name="data_agent")
        self.data_path = data_path
        self.date_col = date_col
        self._df = None

    def _load(self) -> pd.DataFrame:
        if self._df is None:
            df = pd.read_csv(self.data_path)
            df[self.date_col] = pd.to_datetime(df[self.date_col])
            self._df = df
        return self._df

    def summarize(self) -> Dict[str, Any]:
        df = self._load()

        overall = {
            "total_spend": float(df["spend"].sum()),
            "total_revenue": float(df["revenue"].sum()),
            "overall_roas": float(df["revenue"].sum() / max(df["spend"].sum(), 1e-9)),
            "min_date": df[self.date_col].min().strftime("%Y-%m-%d"),
            "max_date": df[self.date_col].max().strftime("%Y-%m-%d"),
        }

        roas_by_date = (
            df.groupby(self.date_col)
              .agg({"spend": "sum", "revenue": "sum"})
              .reset_index()
        )
        roas_by_date["roas"] = roas_by_date["revenue"] / roas_by_date["spend"].replace(0, 1e-9)

        by_campaign = (
            df.groupby("campaign_name")
              .agg({
                  "spend": "sum",
                  "revenue": "sum",
                  "clicks": "sum",
                  "impressions": "sum",
                  "purchases": "sum"
              })
              .reset_index()
        )
        by_campaign["ctr"] = by_campaign["clicks"] / by_campaign["impressions"].replace(0, 1e-9)
        by_campaign["roas"] = by_campaign["revenue"] / by_campaign["spend"].replace(0, 1e-9)

        return {
            "overall": overall,
            "roas_by_date": roas_by_date.to_dict(orient="records"),
            "by_campaign": by_campaign.to_dict(orient="records"),
        }

    def get_raw_df(self) -> pd.DataFrame:
        return self._load()

    def run(self):
        """Required by BaseAgent for compatibility."""
        return self.summarize()
