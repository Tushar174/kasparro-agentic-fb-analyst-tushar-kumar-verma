from typing import Dict, Any, List
from .base import BaseAgent

class InsightAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="insight_agent")

    def run(self, data_summary: Dict[str, Any]) -> List[Dict[str, Any]]:
        overall = data_summary["overall"]
        by_campaign = data_summary["by_campaign"]

        hypotheses: List[Dict[str, Any]] = []

        low_roas_segments = [
            c for c in by_campaign
            if c["spend"] > 100 and c["roas"] < overall["overall_roas"]
        ]

        if low_roas_segments:
            hypotheses.append({
                "id": "H1",
                "driver_type": "creative_underperformance",
                "description": "High-spend campaigns have ROAS below account average, suggesting creative underperformance or misaligned targeting.",
                "segments": [
                    {
                        "campaign_name": c["campaign_name"],
                        "roas": c["roas"],
                        "spend": c["spend"]
                    }
                    for c in low_roas_segments
                ],
                "expected_pattern": "ROAS decreased over time while spend remained high.",
                "confidence_hint": "medium"
            })

        return hypotheses
