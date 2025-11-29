from typing import Dict, Any, List
from .base import BaseAgent
from typing import Optional

class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="planner_agent")

    def run(self, query: str, data_summary: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        steps: List[Dict[str, Any]] = [
            {"id": "load_and_summarize", "agent": "data_agent", "description": "Load CSV and compute summary stats"},
            {"id": "generate_hypotheses", "agent": "insight_agent", "description": "Generate ROAS change hypotheses"},
            {"id": "evaluate_hypotheses", "agent": "evaluator_agent", "description": "Quantitatively validate hypotheses"},
            {"id": "generate_creatives", "agent": "creative_agent", "description": "Propose creatives for low-CTR campaigns"},
        ]

        return {
            "original_query": query,
            "steps": steps,
            "meta": {
                "version": "1.0",
                "strategy": "roas_focused_analysis"
            }
        }
