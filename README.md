# 🏦 Startup Due Diligence Crew

**Day 16 — Agent Build Series: Learning by Shipping**

> "I built an AI VC analyst team. 5 agents, 1 investment memo, 2 minutes."

An AI-powered startup pre-screening system using **CrewAI Hierarchical Process**. Upload any pitch deck PDF and receive a structured investment memo with market analysis, financial evaluation, tech assessment, risk scoring, and a data-driven INVEST / PASS / MORE INFO recommendation.

---

## Architecture

```
CrewAI Hierarchical Process
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              ┌─────────────────────────────┐
              │      Manager Agent          │
              │   (VC Partner — Gemini)     │  orchestrates + compiles
              │   Tools: ScoringRubricTool  │
              └──────────────┬──────────────┘
                             │  delegates tasks
              ┌──────────────┼──────────────┐
              │              │              │              │
              ▼              ▼              ▼              ▼
    ┌─────────────┐ ┌──────────────┐ ┌──────────────┐ ┌─────────────┐
    │   Market    │ │  Financial   │ │     Tech     │ │    Risk     │
    │  Analyst    │ │   Analyst    │ │  Evaluator   │ │  Assessor   │
    │─────────────│ │──────────────│ │──────────────│ │─────────────│
    │ TAM/SAM/SOM │ │ LTV:CAC      │ │ Moat/IP      │ │ Team risk   │
    │ Competition │ │ Burn/Runway  │ │ Scalability  │ │ Market risk │
    │ GTM, Timing │ │ Projections  │ │ Tech stack   │ │ Reg. risk   │
    │ Score: X/10 │ │ Score: X/10  │ │ Score: X/10  │ │ Score: X/10 │
    └──────┬──────┘ └──────┬───────┘ └──────┬───────┘ └──────┬──────┘
           └───────────────┴────────────────┴────────────────┘
                                       │
                              ┌────────▼────────┐
                              │  Investment Memo │
                              │─────────────────│
                              │  Scoring Rubric  │
                              │  INVEST / PASS   │
                              │  / MORE INFO     │
                              └─────────────────┘

Tools used by all sub-agents: PDFIngestionTool (PyMuPDF)
Tool used by Manager: ScoringRubricTool (weighted rubric engine)
```

### Key Architectural Decision: Why Hierarchical?

| Sequential (Day 15) | Hierarchical (Day 16) |
|---------------------|----------------------|
| Fixed task order | Manager decides delegation order |
| No inter-agent coordination | Manager synthesizes across all agents |
| Linear flow | Manager can re-delegate if output is insufficient |
| Simple pipelines | Complex multi-domain analysis |

In **hierarchical process**, the Manager agent is NOT in the agents list — it's passed as `manager_agent`. It receives the top-level goal and autonomously decides how to break it down and assign work.

---

## Scoring Rubric

The `ScoringRubricTool` computes a weighted investment score:

| Dimension | Weight | Rationale |
|-----------|--------|-----------|
| Market    | 30%    | Market size/timing is the #1 VC filter |
| Financial | 25%    | Unit economics determine scalability |
| Technology| 25%    | Moat determines defensibility |
| Risk      | 20%    | Risk-adjusted return |

**Decision thresholds:**
- ≥ 7.5 → ✅ **INVEST** — Proceed to partner meeting
- 6.0–7.4 → 🔍 **MORE INFO** — Request additional data
- < 6.0 → ❌ **PASS** — Not aligned with thesis

---

## Setup

### 1. Clone and install

```bash
git clone https://github.com/Yashwinn17/startup-diligence-crew
cd startup-diligence-crew
pip install -r requirements.txt
```

### 2. Configure LLM

```bash
cp .env.example .env
# Edit .env — add your GOOGLE_API_KEY
```

**LLM Strategy:**
- Manager agent → Always Gemini (reliable task delegation JSON schema)
- Sub-agents → Gemini (default) or Ollama (local, 12GB VRAM)
- Ollama models: `llama3.1:8b`, `qwen2.5:7b`, `mistral:7b`

### 3. Generate test data

```bash
python sample_decks/generate_sample.py
# Creates: sample_decks/fleetsync_ai_sample.pdf
```

---

## Usage

### CLI

```bash
# Basic run
python main.py --pdf sample_decks/fleetsync_ai_sample.pdf --startup "FleetSync AI"

# With Ollama for sub-agents (Gemini for manager always)
python main.py \
  --pdf ./my_deck.pdf \
  --startup "AcmeTech" \
  --provider ollama \
  --output-dir ./outputs
```

### Streamlit UI

```bash
streamlit run app.py
```

Open http://localhost:8501 → Upload PDF → Enter startup name → Run

---

## Project Structure

```
startup-diligence-crew/
├── main.py                          # CLI entry point
├── app.py                           # Streamlit UI
├── requirements.txt
├── .env.example
├── sample_decks/
│   └── generate_sample.py           # Test deck generator
├── outputs/                         # Generated memos (gitignored)
└── src/
    ├── crew.py                      # Crew orchestration (hierarchical process)
    ├── agents/
    │   └── diligence_agents.py      # All 5 agent definitions
    ├── tasks/
    │   └── diligence_tasks.py       # 5 task definitions
    ├── tools/
    │   ├── pdf_tool.py              # PDFIngestionTool (PyMuPDF)
    │   └── scoring_tool.py          # ScoringRubricTool (weighted rubric)
    └── utils/
        └── llm_factory.py           # LLM Provider Factory
```

---

## Output: Investment Memo Structure

```
════════════════════════════════════════
INVESTMENT MEMO — [STARTUP NAME]
════════════════════════════════════════

EXECUTIVE SUMMARY
  2-3 paragraph synthesis

RECOMMENDATION (from ScoringRubricTool)
  ✅ INVEST / ❌ PASS / 🔍 MORE INFO
  Weighted score breakdown
  Suggested action

KEY INVESTMENT HIGHLIGHTS
  Top 3-5 reasons to invest

KEY RISKS & MITIGATIONS
  Top 3-5 risks with mitigation paths

MARKET ANALYSIS        ← from Market Analyst
FINANCIAL ANALYSIS     ← from Financial Analyst
TECHNOLOGY EVALUATION  ← from Tech Evaluator
RISK ASSESSMENT        ← from Risk Assessor

SUGGESTED NEXT STEPS
  Specific actions based on recommendation
```

---

## Week 3 Context — Multi-Agent Systems

| Day | Project | Process | Agents |
|-----|---------|---------|--------|
| 15  | Content Research Crew | Sequential | 4 |
| **16** | **Startup Due Diligence Crew** | **Hierarchical** | **5** |
| 17  | (Coming) | Parallel | TBD |

**Sequential vs Hierarchical — the key insight:**

Sequential works great when the pipeline is fixed. Hierarchical is essential when:
1. The domain requires cross-cutting synthesis (VC diligence = market × finance × tech × risk)
2. A manager needs to re-delegate based on output quality
3. Different tasks need different specialist agents dynamically

---

## LLM Constraints & Notes

- Smaller Ollama models (7-8B) struggle with CrewAI's hierarchical delegation JSON schema
- **Manager agent must use Gemini** — this is hardcoded in `llm_factory.py`
- Sub-agents work fine with Ollama for analysis tasks
- Gemini 1.5 Flash (free tier) handles full pitch decks within context limits
- PyMuPDF handles text-based PDFs; scanned/image PDFs need OCR preprocessing

---

## Author

**Yashwin Vasanth Srinivasan**
Agentic AI Engineer | LangChain · LangGraph · CrewAI
[GitHub: Yashwinn17](https://github.com/Yashwinn17) | [LinkedIn](https://linkedin.com/in/yashwin-vasanth)

*84-Day Agent Build Series — Building autonomous AI systems daily*
