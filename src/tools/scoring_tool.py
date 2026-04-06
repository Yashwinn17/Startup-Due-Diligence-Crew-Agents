"""
Scoring Rubric Tool
Compiles section scores into a structured recommendation engine.
Returns: invest / pass / more_info with confidence and rationale.
"""
import json
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class ScoringInput(BaseModel):
    market_score: int = Field(description="Market analysis score, 1-10", ge=1, le=10)
    financial_score: int = Field(description="Financial analysis score, 1-10", ge=1, le=10)
    tech_score: int = Field(description="Technology evaluation score, 1-10", ge=1, le=10)
    risk_score: int = Field(description="Risk assessment score, 1-10 (10 = low risk)", ge=1, le=10)
    startup_name: str = Field(description="Name of the startup being evaluated")


# Rubric weights — can be tuned per fund thesis
WEIGHTS = {
    "market": 0.30,      # Market size / timing matters most to VCs
    "financial": 0.25,   # Unit economics & projections
    "tech": 0.25,        # Defensibility & moat
    "risk": 0.20,        # Risk-adjusted return
}

THRESHOLDS = {
    "invest": 7.5,       # Weighted score >= 7.5 → INVEST
    "more_info": 6.0,    # 6.0-7.4 → MORE INFO
    # Below 6.0 → PASS
}


class ScoringRubricTool(BaseTool):
    name: str = "VC Scoring Rubric Engine"
    description: str = (
        "Computes a weighted investment score from the four analyst section scores "
        "and returns a structured INVEST / PASS / MORE INFO recommendation with confidence level. "
        "Call this after all four analyst reports are complete."
    )
    args_schema: type[BaseModel] = ScoringInput

    def _run(
        self,
        market_score: int,
        financial_score: int,
        tech_score: int,
        risk_score: int,
        startup_name: str,
    ) -> str:
        scores = {
            "market": market_score,
            "financial": financial_score,
            "tech": tech_score,
            "risk": risk_score,
        }

        weighted_score = sum(scores[k] * WEIGHTS[k] for k in scores)
        weighted_score = round(weighted_score, 2)

        # Determine recommendation
        if weighted_score >= THRESHOLDS["invest"]:
            recommendation = "✅ INVEST"
            confidence = "HIGH" if weighted_score >= 8.5 else "MEDIUM"
            action = "Proceed to partner meeting and term sheet discussion."
        elif weighted_score >= THRESHOLDS["more_info"]:
            recommendation = "🔍 MORE INFO NEEDED"
            confidence = "MEDIUM"
            low_areas = [k for k, v in scores.items() if v < 6]
            action = f"Request additional data on: {', '.join(low_areas) if low_areas else 'all areas'}. Schedule follow-up call."
        else:
            recommendation = "❌ PASS"
            confidence = "HIGH" if weighted_score < 4.5 else "MEDIUM"
            weak = [k for k, v in scores.items() if v < 5]
            action = f"Not aligned with fund thesis at this stage. Weak areas: {', '.join(weak) if weak else 'overall'}."

        breakdown = "\n".join(
            f"  {k.capitalize():12s}: {v}/10  (weight {int(WEIGHTS[k]*100)}%)"
            for k, v in scores.items()
        )

        return f"""
╔══════════════════════════════════════════════════════════╗
║           VC SCORING RUBRIC — {startup_name[:28]:<28} ║
╚══════════════════════════════════════════════════════════╝

SCORE BREAKDOWN
{breakdown}

WEIGHTED TOTAL SCORE: {weighted_score}/10
RECOMMENDATION:       {recommendation}
CONFIDENCE:           {confidence}

SUGGESTED ACTION:
{action}

SCORING RUBRIC REFERENCE
  ≥ 7.5  → INVEST       (strong across all dimensions)
  6.0-7.4 → MORE INFO   (promising but gaps remain)
  < 6.0  → PASS         (material concerns in core areas)
"""
