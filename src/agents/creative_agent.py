from typing import Dict, Any, List
import pandas as pd
from .base import BaseAgent

class CreativeAgent(BaseAgent):
    def __init__(self, low_ctr_threshold: float):
        super().__init__(name="creative_agent")
        self.low_ctr_threshold = low_ctr_threshold

    def _extract_angles(self, messages: List[str]) -> List[str]:
        unique = list({m.strip().lower() for m in messages if isinstance(m, str)})
        return unique[:5]  # simple heuristic

    def run(self, df: pd.DataFrame) -> List[Dict[str, Any]]:
        df = df.copy()
        df["ctr"] = df["clicks"] / df["impressions"].replace(0, 1e-9)

        low_ctr = df[(df["ctr"] < self.low_ctr_threshold) & (df["spend"] > 0)]

        recommendations: List[Dict[str, Any]] = []

        if low_ctr.empty:
            return recommendations

        for (campaign, audience), group in low_ctr.groupby(["campaign_name", "audience_type"]):
            existing_messages = group["creative_message"].dropna().tolist()
            base_angles = self._extract_angles(existing_messages)

            new_creatives = []
            for angle in base_angles:
                new_creatives.append({
                    "headline": f"New way to shop {campaign.split()[0]} deals",
                    "primary_text": f"If you're tired of '{angle}', try a simpler way tailored for {audience} shoppers.",
                    "cta": "Shop Now"
                })

            recommendations.append({
                "campaign_name": campaign,
                "audience_type": audience,
                "existing_messages_sample": existing_messages[:3],
                "proposed_creatives": new_creatives
            })

        return recommendations
