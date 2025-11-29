🚀 Kasparro Agentic Facebook Performance Analyst
Author: Tushar Kumar Verma

This repository implements a multi-agent, self-directed AI system that autonomously analyzes Facebook Ads performance, diagnoses ROAS fluctuations, and generates creative recommendations.

The solution follows all requirements of the Kasparro Applied AI Engineer Assignment.

📌 1. Overview

This project builds a complete Agentic Marketing Analyst that:

Diagnoses why ROAS changed over time

Identifies underlying drivers such as:

Audience fatigue

Creative underperformance

Spend reallocation

CTR decline

Validates hypotheses with quantitative evaluation

Generates new creative messaging grounded in existing copy

Produces structured outputs:

insights.json

creatives.json

report.md

logs/

The system is modular, extendable, and ready for LLM integration.

🧠 2. Multi-Agent Architecture

This project uses 5 coordinated agents, orchestrated by a central pipeline:

✔ Planner Agent

Breaks the user query into subtasks

Defines agent flow

Handles iteration between hypothesis → evaluation loops

✔ Data Agent

Loads dataset

Produces compact, LLM-friendly summaries

Extracts ROAS, CTR, spend trends

✔ Insight Agent

Generates hypotheses for ROAS fluctuations

Uses data summaries & creative messages

✔ Evaluator Agent

Validates each hypothesis using:

Before/after ROAS delta

CTR changes

Spend stability

Assigns confidence scores

✔ Creative Agent

Identifies low-CTR segments

Extracts messaging patterns

Generates new ad ideas (headlines, text, CTAs)

📊 3. Architecture Diagram

Located in: reports/agent_graph.md

This file contains:

A Mermaid diagram of the agent flow

Explanation of data movement

Planner → Evaluator loop logic

📂 4. Repository Structure
.
├── README.md
├── Makefile
├── run.py
├── requirements.txt
│
├── config/
│   └── config.yaml
│
├── src/
│   ├── agents/
│   │   ├── base.py
│   │   ├── planner_agent.py
│   │   ├── data_agent.py
│   │   ├── insight_agent.py
│   │   ├── evaluator_agent.py
│   │   └── creative_agent.py
│   ├── orchestrator/
│   │   └── pipeline.py
│   └── utils/
│       ├── io_utils.py
│       ├── logging_utils.py
│       └── metrics.py
│
├── prompts/
│
├── data/
│   ├── sample_fb_ads.csv
│   └── README.md
│
├── reports/
│   ├── insights.json
│   ├── creatives.json
│   ├── report.md
│   └── agent_graph.md
│
├── logs/
│   └── pipeline.log
│
└── tests/
    ├── test_metrics.py
    └── test_pipeline_smoke.py

⚙️ 5. Installation
Install dependencies:
pip install -r requirements.txt


Or via Makefile:

make install

▶️ 6. Run the Agent System

To run the full ROAS diagnostic pipeline:

python run.py "Analyze ROAS drop"


Or using Makefile:

make run


Outputs are generated here:

reports/
│ insights.json
│ creatives.json
│ report.md


Logs stored in:

logs/pipeline.log

📝 7. Output Summary
✔ insights.json

Contains validated hypotheses with:

Explanation

Evidence

Before/after metric deltas

Confidence score

Pass/fail

✔ creatives.json

Contains recommended:

New angles

Headlines

Primary text

CTAs

Grounded in similar messaging

✔ report.md

A marketer-friendly natural-language report summarizing:

ROAS change reason

Key drivers

Creative improvements

🧪 8. Testing

Run tests:

pytest -q


Or:

make test


Tests include:

Metric delta calculations

Pipeline smoke test

🔁 9. Reproducibility

This project ensures reproducibility via:

Version-pinned libraries (requirements.txt)

Fixed random seeds (config.yaml)

Sample dataset included

Consistent directory structure

Deterministic evaluation logic

🔍 10. Evidence & Observability

Included in repo:

reports/insights.json

reports/creatives.json

reports/report.md

logs/pipeline.log

reports/agent_graph.md

This fulfills the evidence requirements of the assignment.

🧭 11. Prompts

Prompts for each agent are stored in:

prompts/


Includes structured templates with:

JSON schemas

Reasoning structure ("Think → Analyze → Conclude")

Reflection/retry logic

🚧 12. Future Improvements

Integrate LLMs for Insight & Creative Agents

Add LangChain AgentExecutor

Add Langfuse for full tracing

Introduce short-term memory across runs

Build a web UI dashboard for marketers

👤 13. About the Author

Tushar Kumar Verma
Applied AI Engineer & Data Enthusiast
Skills: Python, C++, R, SQL, Java, Tableau, Power BI
Experience with ML, Spark, ETL, and Data Engineering pipelines.