📈 Agent Graph — Kasparro Agentic Facebook Performance Analyst

This document describes the architecture, agent interactions, and data flow for the multi-agent system used to diagnose ROAS fluctuations and generate marketing insights.

🧠 1. Multi-Agent System Diagram
flowchart TD
    U[User Query<br/>e.g., "Analyze ROAS drop"] --> P[Planner Agent]

    P -->|Task: Load + Summaries| D[Data Agent]
    D -->|Data Summary| P

    P -->|Task: Generate Hypotheses| I[Insight Agent]
    I -->|Hypotheses| E[Evaluator Agent]

    E -->|Confidence + Validation| P

    P -->|Task: Improve Creatives| C[Creative Agent]
    C -->|Creative JSON| R[Report Builder]

    D --> L[Logs]
    I --> L
    E --> L
    C --> L
    P --> L

    R --> O[(insights.json<br/>creatives.json<br/>report.md)]

🧩 2. Agent Roles & Responsibilities

Below is a detailed description of each agent and its role in the system.

🗺️ Planner Agent

Role:
Acts as the reasoning controller. Decomposes the user query into actionable tasks.

Responsibilities:

Interpret the user request

Create a step-by-step plan

Decide which agent to call and order of execution

Loop between Insight Agent ↔ Evaluator Agent until confidence threshold is reached

Trigger Creative Agent once performance issues are understood

Output:
JSON plan of tasks.

📊 Data Agent

Role:
Provides reliable, summarized data as input for downstream agents.

Responsibilities:

Load CSV dataset

Standardize and preprocess date, spend, CTR, ROAS

Provide summaries such as:

ROAS over time

Performance by campaign

CTR distribution

Audience-level stats

Return data in compact, LLM-friendly structures

Output:
Cleaned dataframe + statistics.

💡 Insight Agent

Role:
Generate hypotheses explaining performance changes.

Responsibilities:

Read the data summary

Identify patterns like:

Creative fatigue
-CTR drops

Spend shifts

Audience saturation

Produce structured hypotheses with:

Description

Affected segments

Expected patterns

Confidence hints

Output:
Hypothesis JSON list.

📏 Evaluator Agent

Role:
Validate hypotheses using quantitative metrics.

Responsibilities:

Compare before/after ROAS windows

Measure delta in:

ROAS

CTR

Spend

Assign confidence score

Mark hypothesis as:

"accepted"

"needs_review"

Output:
Validated hypotheses with evidence and confidence.

🎨 Creative Agent

Role:
Generate new creative ideas for low-performing segments.

Responsibilities:

Identify segments where:

CTR < threshold

Spend is sufficient

Extract angles from existing text

Propose improved:

Headlines

Primary text

CTAs

Tailor messages to audience type

Output:
Creatives.json with actionable ideas.

📝 Report Builder

Role:
Produce final output files for marketers.

Responsibilities:

Convert insights & creatives into human-readable form

Generate report.md

Save structured outputs (insights.json, creatives.json)

🔄 3. End-to-End Data Flow Explained
Step 1 — User Query

Example: "Analyze ROAS drop"

Planner interprets this and decides the sequence.

Step 2 — Data Agent

Loads CSV → summarizes performance → sends summary back to Planner.

Step 3 — Insight Agent

Using summaries, identifies potential reasons ROAS may have changed.

Example hypotheses:

Video creatives fatigued

CTR declined in prospecting campaigns

Spend stable but purchases down

Step 4 — Evaluator Agent

Tests each hypothesis by computing:

Before vs after ROAS

CTR delta

Spend difference

Assigns a confidence score.

Step 5 — Creative Agent

Targets low-CTR segments and generates improved marketing angles.

Step 6 — Report Builder

Creates:

reports/insights.json

reports/creatives.json

reports/report.md

🏁 4. Summary

This agentic system:

Separates reasoning into specialized agents

Enables planner→evaluator feedback loops

Produces both insights and creative improvement suggestions

Ensures transparency via logs & JSON outputs

This architecture is future-proof and ready for LLM integration.