"""
Startup Due Diligence Crew
CrewAI Hierarchical Process — Manager delegates to 4 specialists.

KEY DIFFERENCE from sequential (Day 15):
  - Process.HIERARCHICAL: Manager agent controls task delegation
  - manager_agent: receives the overall goal, decides HOW to delegate
  - Sub-agents don't know about each other; Manager synthesizes
  - Manager has allow_delegation=True; sub-agents have it False
"""
import os
import re
from datetime import datetime
from crewai import Crew, Process

from src.agents.diligence_agents import create_agents
from src.tasks.diligence_tasks import create_tasks
from src.tools.scoring_tool import ScoringRubricTool


def _extract_score(text: str, label: str) -> int | None:
    match = re.search(rf"{re.escape(label)}\s*:\s*(\d+)\s*/\s*10", text, re.IGNORECASE)
    if not match:
        return None
    score = int(match.group(1))
    return score if 1 <= score <= 10 else None


def _build_official_recommendation(tasks_output: list, startup_name: str) -> str:
    specialist_outputs = "\n\n".join(task.raw for task in tasks_output)
    market_score = _extract_score(specialist_outputs, "Market Score")
    financial_score = _extract_score(specialist_outputs, "Financial Score")
    tech_score = _extract_score(specialist_outputs, "Technology Score")
    risk_score = _extract_score(specialist_outputs, "Risk Score")

    if None in (market_score, financial_score, tech_score, risk_score):
        return (
            "Recommendation could not be computed automatically because one or more "
            "specialist scores were missing from the task outputs."
        )

    scoring_tool = ScoringRubricTool()
    return scoring_tool._run(
        market_score=market_score,
        financial_score=financial_score,
        tech_score=tech_score,
        risk_score=risk_score,
        startup_name=startup_name,
    ).strip()


def _insert_recommendation(memo_text: str, recommendation_text: str) -> str:
    pattern = r"(## RECOMMENDATION\s*\n)(.*?)(\n## |\Z)"
    replacement = rf"\1{recommendation_text}\n\n\3"
    updated_memo, count = re.subn(pattern, replacement, memo_text, flags=re.DOTALL)
    if count:
        return updated_memo

    return (
        f"{memo_text.rstrip()}\n\n## RECOMMENDATION\n{recommendation_text}\n"
    )


def run_diligence(
    pdf_path: str,
    startup_name: str,
    llm_provider: str = None,
    output_dir: str = "./outputs",
) -> dict:
    """
    Run full due diligence on a startup pitch deck.
    
    Args:
        pdf_path: Path to the PDF pitch deck
        startup_name: Human-readable startup name
        llm_provider: 'ollama' or 'gemini' (default from .env)
        output_dir: Where to save the output memo
    
    Returns:
        dict with 'memo' (str), 'output_path' (str), 'duration_seconds' (float)
    """
    start_time = datetime.now()

    print(f"\n{'='*60}")
    print(f"  STARTUP DUE DILIGENCE CREW")
    print(f"  Startup: {startup_name}")
    print(f"  PDF: {pdf_path}")
    print(f"  Process: CrewAI Hierarchical")
    print(f"  Agents: 5 (1 Manager + 4 Specialists)")
    print(f"{'='*60}\n")

    # Create agents and tasks
    agents = create_agents(llm_provider=llm_provider)
    tasks = create_tasks(agents=agents, pdf_path=pdf_path, startup_name=startup_name)

    # ─────────────────────────────────────────────
    # HIERARCHICAL CREW SETUP
    # 
    # Critical differences from sequential:
    # - process=Process.HIERARCHICAL
    # - manager_agent=agents["manager"] (separate from agents list)
    # - agents list contains ONLY the sub-agents (not the manager)
    # - Manager internally decides when/how to call each specialist
    # ─────────────────────────────────────────────
    crew = Crew(
        agents=[
            agents["market_analyst"],
            agents["financial_analyst"],
            agents["tech_evaluator"],
            agents["risk_assessor"],
        ],
        tasks=tasks,
        process=Process.hierarchical,
        manager_agent=agents["manager"],
        verbose=True,
        # memory=True,  # Enable for cross-task context retention
        # embedder={"provider": "google", "config": {"model": "models/embedding-001"}}
    )

    print("[Crew] Kicking off hierarchical due diligence...\n")
    result = crew.kickoff()
    official_recommendation = _build_official_recommendation(
        tasks_output=result.tasks_output,
        startup_name=startup_name,
    )

    # Extract final memo text
    if hasattr(result, "raw"):
        memo_text = result.raw
    else:
        memo_text = str(result)
    memo_text = _insert_recommendation(memo_text, official_recommendation)

    # Save output
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = startup_name.lower().replace(" ", "_").replace("/", "-")
    output_path = os.path.join(output_dir, f"memo_{safe_name}_{timestamp}.md")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"# Investment Memo: {startup_name}\n")
        f.write(f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n")
        f.write(memo_text)

    duration = (datetime.now() - start_time).total_seconds()

    print(f"\n{'='*60}")
    print(f"  DILIGENCE COMPLETE")
    print(f"  Duration: {duration:.1f}s ({duration/60:.1f} min)")
    print(f"  Memo saved: {output_path}")
    print(f"{'='*60}\n")

    return {
        "memo": memo_text,
        "output_path": output_path,
        "duration_seconds": duration,
        "startup_name": startup_name,
    }
