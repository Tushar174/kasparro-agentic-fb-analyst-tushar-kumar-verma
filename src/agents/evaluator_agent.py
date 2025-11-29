from typing import List, Dict, Any
import pandas as pd
from .base import BaseAgent
from src.utils.metrics import compute_period_delta

class EvaluatorAgent(BaseAgent):
    def __init__(self, date_col: str = "date"):
        super().__init__(name="evaluator_agent")
        self.date_col = date_col

    def run(
        self,
        hypotheses: List[Dict[str, Any]],
        df: pd.DataFrame,
        config: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        results: List[Dict[str, Any]] = []

        split_date = df[self.date_col].max() - pd.Timedelta(days=config["analysis"]["roas_drop_window_days"])

        df = df.copy()
        df["roas"] = df["revenue"] / df["spend"].replace(0, 1e-9)

        for h in hypotheses:
            segments = h.get("segments", [])
            if segments:
                campaign_names = [s["campaign_name"] for s in segments if "campaign_name" in s]
                sub = df[df["campaign_name"].isin(campaign_names)]
            else:
                sub = df

            roas_delta = compute_period_delta(sub, self.date_col, "roas", split_date)
            delta = roas_delta["delta"]

            if delta < -0.5:
                confidence = 0.9
            elif delta < -0.2:
                confidence = 0.7
            elif delta < 0:
                confidence = 0.6
            else:
                confidence = 0.3

            results.append({
                **h,
                "evaluation": {
                    "split_date": split_date.strftime("%Y-%m-%d"),
                    "roas_delta": roas_delta,
                    "confidence_score": confidence,
                    "status": "accepted" if confidence >= config["evaluation"]["confidence_threshold"] else "needs_review"
                }
            })

        return results
