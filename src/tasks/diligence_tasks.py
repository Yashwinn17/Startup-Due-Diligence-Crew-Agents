"""
Due Diligence Task Definitions
Each task maps to a specialist agent.
In hierarchical process, the Manager dynamically assigns tasks —
these task descriptions guide what each agent must produce.
"""
from crewai import Task


def create_tasks(agents: dict, pdf_path: str, startup_name: str) -> list[Task]:
    """Create all diligence tasks. Returns ordered list."""

    # ─────────────────────────────────────────────
    # TASK 1: Market Analysis
    # ─────────────────────────────────────────────
    market_task = Task(
        description=f"""
        Analyze the startup pitch deck located at: {pdf_path}
        
        STARTUP: {startup_name}
        
        Using the PDF Pitch Deck Reader tool, extract and analyze:
        
        1. MARKET SIZE & OPPORTUNITY
           - TAM (Total Addressable Market) — validate or estimate if not stated
           - SAM (Serviceable Addressable Market)
           - SOM (Serviceable Obtainable Market) — realistic 3-year capture
           - Market growth rate and key drivers
        
        2. COMPETITIVE LANDSCAPE
           - Direct competitors (named, with brief positioning)
           - Indirect competitors / substitutes
           - Startup's stated differentiation — is it believable?
           - Barriers to entry protecting this startup
        
        3. GO-TO-MARKET STRATEGY
           - Primary GTM motion (PLG, direct sales, channel, marketplace)
           - Customer acquisition strategy clarity
           - Existing traction / customer evidence
        
        4. MARKET TIMING
           - Why now? What tailwinds exist?
           - Regulatory or structural shifts enabling this
        
        OUTPUT FORMAT:
        ## Market Analysis — {startup_name}
        
        ### Market Size & Opportunity
        [Your analysis]
        
        ### Competitive Landscape
        [Your analysis]
        
        ### Go-to-Market Strategy
        [Your analysis]
        
        ### Market Timing
        [Your analysis]
        
        ### Key Strengths
        - [bullet points]
        
        ### Key Concerns
        - [bullet points]
        
        ### Market Score: X/10
        **Rationale:** [2-3 sentence justification for the score]
        """,
        expected_output=(
            "A structured Market Analysis section covering market size, competition, GTM, "
            "and timing. Must include strengths, concerns, and a numerical score 1-10 "
            "with clear rationale."
        ),
        agent=agents["market_analyst"],
    )

    # ─────────────────────────────────────────────
    # TASK 2: Financial Analysis
    # ─────────────────────────────────────────────
    financial_task = Task(
        description=f"""
        Analyze the financial aspects of the startup pitch deck at: {pdf_path}
        
        STARTUP: {startup_name}
        
        Using the PDF Pitch Deck Reader tool, extract and analyze:
        
        1. REVENUE MODEL
           - Business model type (SaaS, marketplace, transactional, hardware+software, etc.)
           - Pricing strategy and tiers
           - Revenue streams and mix
        
        2. UNIT ECONOMICS
           - CAC (Customer Acquisition Cost) — stated or inferred
           - LTV (Customer Lifetime Value) — stated or inferred
           - LTV:CAC ratio (flag if < 3x)
           - Gross margin (flag if < 50% for SaaS, < 30% for marketplace)
           - Payback period
        
        3. FINANCIAL TRAJECTORY
           - Current ARR/MRR and growth rate
           - Burn rate and runway (months)
           - Path to profitability or next milestone
        
        4. FUNDING ASK & VALUATION
           - Amount raising and use of funds breakdown
           - Implied valuation and revenue multiple
           - Reasonableness vs. stage/traction benchmarks
        
        5. FINANCIAL PROJECTIONS
           - 3-5 year projections — are they realistic?
           - Key assumptions (flag unrealistic ones)
        
        OUTPUT FORMAT:
        ## Financial Analysis — {startup_name}
        
        ### Revenue Model
        [Your analysis]
        
        ### Unit Economics
        [Your analysis — use a table if helpful]
        
        ### Financial Trajectory
        [Your analysis]
        
        ### Funding Ask & Valuation
        [Your analysis]
        
        ### Projection Credibility
        [Your analysis]
        
        ### Key Strengths
        - [bullet points]
        
        ### Key Concerns
        - [bullet points]
        
        ### Financial Score: X/10
        **Rationale:** [2-3 sentence justification]
        """,
        expected_output=(
            "A structured Financial Analysis section covering revenue model, unit economics, "
            "trajectory, funding ask, and projections. Must include strengths, concerns, "
            "and a numerical score 1-10 with clear rationale."
        ),
        agent=agents["financial_analyst"],
    )

    # ─────────────────────────────────────────────
    # TASK 3: Technology Evaluation
    # ─────────────────────────────────────────────
    tech_task = Task(
        description=f"""
        Evaluate the technology and product of the startup pitch deck at: {pdf_path}
        
        STARTUP: {startup_name}
        
        Using the PDF Pitch Deck Reader tool, extract and analyze:
        
        1. PRODUCT & TECHNOLOGY
           - Core product description and stage (MVP, beta, GA, scaled)
           - Technology stack (if disclosed)
           - AI/ML components — are they genuinely differentiated or commodity?
           - Build vs. buy decisions and rationale
        
        2. TECHNICAL DIFFERENTIATION & MOAT
           - Proprietary technology, data, or algorithms
           - Network effects (data, user, platform)
           - IP portfolio (patents filed/granted)
           - Ease of replication by well-funded competitor
        
        3. SCALABILITY & ARCHITECTURE
           - Can the product scale to 100x users without fundamental rearchitecture?
           - Technical debt signals
           - Infrastructure costs at scale
        
        4. TEAM TECHNICAL DEPTH
           - Founder/team technical credentials
           - Engineering team size and composition
           - Evidence of technical execution (GitHub, publications, prior products)
        
        5. PRODUCT-MARKET FIT SIGNALS
           - DAU/MAU, engagement, retention signals
           - NPS or customer satisfaction evidence
           - Product roadmap clarity
        
        OUTPUT FORMAT:
        ## Technology Evaluation — {startup_name}
        
        ### Product & Technology
        [Your analysis]
        
        ### Technical Differentiation & Moat
        [Your analysis]
        
        ### Scalability Assessment
        [Your analysis]
        
        ### Team Technical Depth
        [Your analysis]
        
        ### PMF Signals
        [Your analysis]
        
        ### Key Strengths
        - [bullet points]
        
        ### Key Concerns
        - [bullet points]
        
        ### Technology Score: X/10
        **Rationale:** [2-3 sentence justification]
        """,
        expected_output=(
            "A structured Technology Evaluation section covering product, differentiation, "
            "scalability, team depth, and PMF signals. Must include strengths, concerns, "
            "and a numerical score 1-10 with clear rationale."
        ),
        agent=agents["tech_evaluator"],
    )

    # ─────────────────────────────────────────────
    # TASK 4: Risk Assessment
    # ─────────────────────────────────────────────
    risk_task = Task(
        description=f"""
        Assess all material risks in the startup pitch deck at: {pdf_path}
        
        STARTUP: {startup_name}
        
        Using the PDF Pitch Deck Reader tool, extract and analyze:
        
        1. TEAM & EXECUTION RISK
           - Founder track record and relevant experience
           - Key person dependency
           - Team completeness (missing critical roles?)
           - Founder-market fit
        
        2. MARKET RISK
           - Market timing risk (too early? too late?)
           - Customer concentration risk
           - Dependency on third-party platforms/APIs
        
        3. COMPETITIVE RISK
           - Threat from incumbents (Google, Microsoft, etc. entering)
           - Well-funded direct competitors
           - Defensibility of differentiation over 3-5 years
        
        4. REGULATORY & COMPLIANCE RISK
           - Industry-specific regulations (GDPR, HIPAA, financial licensing, etc.)
           - Geopolitical or data sovereignty risks
           - Pending legislation that could affect the model
        
        5. FINANCIAL RISK
           - Burn rate vs. fundraising timeline
           - Customer churn risk
           - Dependency on a single enterprise client
        
        6. EXISTENTIAL RISKS
           - Any risks that could kill the company outright?
           - Black swan scenarios
        
        RISK SEVERITY MATRIX: For each risk, label: [LOW / MEDIUM / HIGH / CRITICAL]
        
        OUTPUT FORMAT:
        ## Risk Assessment — {startup_name}
        
        ### Team & Execution Risk
        [Analysis + severity]
        
        ### Market Risk
        [Analysis + severity]
        
        ### Competitive Risk
        [Analysis + severity]
        
        ### Regulatory & Compliance Risk
        [Analysis + severity]
        
        ### Financial Risk
        [Analysis + severity]
        
        ### Existential Risks
        [Analysis + severity]
        
        ### Risk Summary Table
        | Risk Category | Severity | Mitigation Path |
        |---------------|----------|----------------|
        | [Category]    | [Level]  | [How to mitigate] |
        
        ### Key Strengths (risk mitigants)
        - [bullet points]
        
        ### Critical Concerns
        - [bullet points]
        
        ### Risk Score: X/10
        *(10 = excellent risk profile / low risk, 1 = extremely high risk)*
        **Rationale:** [2-3 sentence justification]
        """,
        expected_output=(
            "A structured Risk Assessment section covering team, market, competitive, "
            "regulatory, financial, and existential risks. Must include a risk summary table, "
            "strengths, critical concerns, and a numerical score 1-10 (10=low risk)."
        ),
        agent=agents["risk_assessor"],
    )

    # ─────────────────────────────────────────────
    # TASK 5: Final Investment Memo (Manager compiles)
    # ─────────────────────────────────────────────
    memo_task = Task(
        description=f"""
        You are the VC Due Diligence Manager. Your specialist agents have completed their analyses.
        
        STARTUP: {startup_name}
        
        Your job:
        1. Extract the numerical scores from each specialist's report:
           - Market Score (from Market Analyst)
           - Financial Score (from Financial Analyst)  
           - Technology Score (from Technology Evaluator)
           - Risk Score (from Risk Assessor)
        
        2. Synthesize the four specialist scores into an executive recommendation.
           The application layer will compute and insert the official weighted rubric
           result after execution, so do not call any tools here.
        
        3. Compile the final investment memo in this exact structure:
        
        ════════════════════════════════════════════════════════════════
        INVESTMENT MEMO — {startup_name.upper()}
        Prepared by: AI Due Diligence Crew | Date: [today]
        ════════════════════════════════════════════════════════════════
        
        ## EXECUTIVE SUMMARY
        [2-3 paragraph synthesis of the opportunity. What does the company do?
        What is the investment thesis? What is the key insight?]
        
        ## RECOMMENDATION
        [Summarize the likely recommendation, key drivers, and score tradeoffs.
        Keep this section concise because the application will replace it with the
        official weighted scoring output.]
        
        ## KEY INVESTMENT HIGHLIGHTS
        - [Top 3-5 reasons to invest]
        
        ## KEY RISKS & MITIGATIONS
        - [Top 3-5 risks and how the company addresses them]
        
        ## MARKET ANALYSIS
        [Full section from Market Analyst]
        
        ## FINANCIAL ANALYSIS
        [Full section from Financial Analyst]
        
        ## TECHNOLOGY EVALUATION
        [Full section from Technology Evaluator]
        
        ## RISK ASSESSMENT
        [Full section from Risk Assessor]
        
        ## SUGGESTED NEXT STEPS
        Based on the recommendation:
        - If INVEST: Specific due diligence items before term sheet
        - If MORE INFO: Specific questions to send the founder
        - If PASS: Brief rationale and whether to revisit (with what conditions)
        
        ## ANALYST NOTES
        [Any cross-cutting observations that don't fit neatly into a section]
        
        ════════════════════════════════════════════════════════════════
        END OF INVESTMENT MEMO
        ════════════════════════════════════════════════════════════════
        """,
        expected_output=(
            "A complete, publication-ready Investment Memo with all five sections, "
            "the scoring rubric output, and a clear INVEST/PASS/MORE INFO recommendation."
        ),
        agent=agents["manager"],
        context=[market_task, financial_task, tech_task, risk_task],
    )

    return [market_task, financial_task, tech_task, risk_task, memo_task]
