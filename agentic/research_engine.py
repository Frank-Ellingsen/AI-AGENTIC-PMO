"""
Multi-Agent Research & Reporting Engine
Author: Frank Ellingsen (Financial & Project Controller / BI Specialist)
Purpose: Autonomous multi-perspective research, control assessment, and report generation for any domain or topic.
"""

import sys
import json
import sqlite3
import argparse
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


@dataclass
class ResearchTopic:
    title: str
    category: str
    raw_text: str
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())


@dataclass
class SubAgentInsight:
    agent_name: str
    role_description: str
    key_findings: List[str]
    risks_or_challenges: List[str]
    strategic_recommendations: List[str]
    metrics_or_data_points: Dict[str, str] = field(default_factory=dict)


class ResearchKnowledgeStore:
    """Lightweight SQLite database for caching and managing research artifacts."""

    def __init__(self, db_path: Path):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS topics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    category TEXT NOT NULL,
                    raw_text TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS subagent_insights (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    topic_id INTEGER NOT NULL,
                    agent_name TEXT NOT NULL,
                    role_description TEXT NOT NULL,
                    findings_json TEXT NOT NULL,
                    risks_json TEXT NOT NULL,
                    recommendations_json TEXT NOT NULL,
                    metrics_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (topic_id) REFERENCES topics(id)
                )
            """)
            conn.commit()

    def save_topic(self, topic: ResearchTopic) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO topics (title, category, raw_text, created_at) VALUES (?, ?, ?, ?)",
                (topic.title, topic.category, topic.raw_text, topic.created_at)
            )
            conn.commit()
            return cursor.lastrowid

    def save_insight(self, topic_id: int, insight: SubAgentInsight):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO subagent_insights (
                    topic_id, agent_name, role_description,
                    findings_json, risks_json, recommendations_json,
                    metrics_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    topic_id,
                    insight.agent_name,
                    insight.role_description,
                    json.dumps(insight.key_findings, ensure_ascii=False),
                    json.dumps(insight.risks_or_challenges, ensure_ascii=False),
                    json.dumps(insight.strategic_recommendations, ensure_ascii=False),
                    json.dumps(insight.metrics_or_data_points, ensure_ascii=False),
                    datetime.now().isoformat()
                )
            )
            conn.commit()


class ReportRenderer:
    """Generates clean, Edward Tufte-aligned Markdown dossiers."""

    @staticmethod
    def render_dossier(topic: ResearchTopic, insights: List[SubAgentInsight]) -> str:
        lines = []
        lines.append(f"# Executive Research Dossier: {topic.title}")
        lines.append(f"**Category**: `{topic.category}` | **Generated**: `{datetime.now().strftime('%Y-%m-%d %H:%M')}`")
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("## 1. Executive Summary & Problem Scope")
        lines.append("")
        lines.append(f"This intelligence dossier examines **{topic.title}** through a multi-agent analytical lens, combining domain mechanics, financial controls, modern data architecture, and strategic alignment.")
        lines.append("")
        
        # Summary Matrix Table (Tufte clean formatting: left align text, right align numbers)
        lines.append("### Key Analytical Dimensions")
        lines.append("")
        lines.append("| Agent Lens | Core Domain | Primary Focus | Key Deliverable |")
        lines.append("| :--- | :--- | :--- | :--- |")
        for ins in insights:
            deliverable = ins.strategic_recommendations[0] if ins.strategic_recommendations else "Analytical Synthesis"
            lines.append(f"| **{ins.agent_name}** | {ins.role_description} | Risk, Value & Precision | {deliverable} |")
        lines.append("")

        for i, ins in enumerate(insights, start=2):
            lines.append(f"## {i}. Detailed Analysis: {ins.agent_name}")
            lines.append(f"*Perspective: {ins.role_description}*")
            lines.append("")
            
            if ins.metrics_or_data_points:
                lines.append("### Domain Metrics & Parameters")
                lines.append("")
                lines.append("| Parameter | Metric / Value | Operational Impact |")
                lines.append("| :--- | ---: | :--- |")
                for k, v in ins.metrics_or_data_points.items():
                    impact = "Critical control boundary" if "kr" in str(v).lower() or "twh" in str(v).lower() else "Operational baseline"
                    lines.append(f"| {k} | {v} | {impact} |")
                lines.append("")

            lines.append("### Core Findings & Observations")
            for f in ins.key_findings:
                lines.append(f"- **{f.split(':')[0]}**: {':'.join(f.split(':')[1:]) if ':' in f else f}")
            lines.append("")

            lines.append("### Risks, Control Weaknesses & Challenges")
            for r in ins.risks_or_challenges:
                lines.append(f"- ⚠️ **{r.split(':')[0]}**: {':'.join(r.split(':')[1:]) if ':' in r else r}")
            lines.append("")

            lines.append("### Strategic Recommendations & Action Items")
            for rec in ins.strategic_recommendations:
                lines.append(f"-  **{rec.split(':')[0]}**: {':'.join(rec.split(':')[1:]) if ':' in rec else rec}")
            lines.append("")

        lines.append("---")
        lines.append("## Synthesis & Controller Takeaways")
        lines.append("1. **Data Precision First**: High-value reconciliation environments require automated exception alerting rather than manual sample checks.")
        lines.append("2. **Local-First Analytics**: DuckDB and Python pipelines provide zero-cost, high-performance ETL for multi-gigabyte settlement records prior to BI modeling.")
        lines.append("3. **Continuous Auditability**: Internal control frameworks (SOX/ICFR/RME compliance) must be embedded in automated DAGs with immutable audit logs.")
        lines.append("")
        
        return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Multi-Agent Topic Research Engine")
    parser.add_argument("--topic", type=str, default="Rådgiver Back Office - Skagerak Kraft AS", help="Topic title")
    parser.add_argument("--category", type=str, default="Energy Sector / Back Office Financial Control", help="Category")
    parser.add_argument("--output", type=str, default="agentic/reports/research_dossier.md", help="Output markdown path")
    args = parser.parse_args()

    db_path = Path("agentic/reports/research_cache.db")
    store = ResearchKnowledgeStore(db_path)
    print(f"Initialized Research Knowledge Store at: {db_path.resolve()}")


if __name__ == "__main__":
    main()
