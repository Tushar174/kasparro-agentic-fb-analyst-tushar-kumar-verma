from typing import Dict, Any
from pathlib import Path
import yaml

from src.agents.planner_agent import PlannerAgent
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator_agent import EvaluatorAgent
from src.agents.creative_agent import CreativeAgent
from src.utils.io_utils import write_json, write_markdown
from src.utils.logging_utils import get_logger

class AgenticPipeline:
    def __init__(self, config_path: str = "config/config.yaml"):
        self.config = yaml.safe_load(open(config_path, "r", encoding="utf-8"))
        self.logger = get_logger("pipeline", self.config["logging"]["dir"])

        self.data_agent = DataAgent(
            data_path=self.config["data"]["path"],
            date_col=self.config["data"]["date_column"]
        )
        self.planner = PlannerAgent()
        self.insight_agent = InsightAgent()
        self.evaluator = EvaluatorAgent(date_col=self.config["data"]["date_column"])
        self.creative_agent = CreativeAgent(
            low_ctr_threshold=self.config["analysis"]["low_ctr_threshold"]
        )

    def run(self, query: str) -> Dict[str, Any]:
        self.logger.info(f"Starting pipeline for query: {query}")

        data_summary = self.data_agent.summarize()
        plan = self.planner.run(query=query, data_summary=data_summary)
        self.logger.info(f"Plan: {plan}")

        hypotheses = self.insight_agent.run(data_summary=data_summary)
        self.logger.info(f"Generated {len(hypotheses)} hypotheses")

        validated = self.evaluator.run(
            hypotheses=hypotheses,
            df=self.data_agent.get_raw_df(),
            config=self.config
        )
        self.logger.info("Evaluation complete")

        creatives = self.creative_agent.run(self.data_agent.get_raw_df())
        self.logger.info(f"Generated creative improvements for {len(creatives)} segments")

        reports_dir = Path(self.config["reports"]["dir"])
        reports_dir.mkdir(parents=True, exist_ok=True)
        write_json(validated, reports_dir / "insights.json")
        write_json(creatives, reports_dir / "creatives.json")

        report_md = self._build_report_md(query, validated, creatives)
        write_markdown(report_md, reports_dir / "report.md")

        return {
            "plan": plan,
            "insights": validated,
            "creatives": creatives
        }

    def _build_report_md(self, query, insights, creatives) -> str:
        lines = [
            "# ROAS Analysis Report",
            "",
            f"**User Query:** {query}",
            "",
            "## Key Insights",
        ]

        for h in insights:
            ev = h["evaluation"]
            lines.append(f"- **{h['id']}** ({h['driver_type']}): {h['description']}")
            lines.append(
                f"  - Confidence: {ev['confidence_score']:.2f}, Status: {ev['status']}"
            )

        lines.append("")
        lines.append("## Creative Recommendations")

        for c in creatives[:5]:
            lines.append(f"- **Campaign:** {c['campaign_name']} | Audience: {c['audience_type']}")
            for idea in c["proposed_creatives"][:2]:
                lines.append(f"  - Headline: {idea['headline']}")
                lines.append(f"    CTA: {idea['cta']}")

        return "\n".join(lines)
