"""
Streamlit UI — Startup Due Diligence Crew
Upload a pitch deck PDF → Get a full investment memo in minutes.
"""
import streamlit as st
import os
import tempfile
import time
from pathlib import Path

st.set_page_config(
    page_title="VC Due Diligence Crew",
    page_icon="🏦",
    layout="wide",
)

# ─────────────────────────────────────────────
# Styling
# ─────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1a1a2e;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #6b7280;
        margin-bottom: 2rem;
    }
    .agent-card {
        background: #f0f9ff;
        border-left: 4px solid #0ea5e9;
        padding: 12px 16px;
        border-radius: 6px;
        margin: 8px 0;
    }
    .recommendation-invest {
        background: #dcfce7;
        border: 2px solid #16a34a;
        padding: 16px;
        border-radius: 8px;
        font-size: 1.1rem;
        font-weight: 700;
    }
    .recommendation-pass {
        background: #fef2f2;
        border: 2px solid #dc2626;
        padding: 16px;
        border-radius: 8px;
    }
    .recommendation-more {
        background: #fffbeb;
        border: 2px solid #d97706;
        padding: 16px;
        border-radius: 8px;
    }
    .metric-box {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 16px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Header
# ─────────────────────────────────────────────
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown('<p class="main-header">🏦 VC Due Diligence Crew</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">5-agent AI team · Market · Financial · Tech · Risk · Investment Memo</p>',
        unsafe_allow_html=True,
    )
with col2:
    st.markdown("**Day 16 — Agent Build Series**")
    st.markdown("[GitHub](https://github.com/Yashwinn17) | [LinkedIn](https://linkedin.com/in/yashwin-vasanth)")

st.divider()

# ─────────────────────────────────────────────
# Sidebar — Configuration
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Configuration")
    provider_options = ["gemini", "ollama"]
    default_provider = os.getenv("LLM_PROVIDER", "gemini").lower()
    default_index = provider_options.index(default_provider) if default_provider in provider_options else 0

    llm_provider = st.selectbox(
        "LLM Provider",
        provider_options,
        index=default_index,
        help="Gemini recommended for Manager agent delegation reliability",
    )

    if llm_provider == "gemini":
        st.caption(f"Gemini model: `{os.getenv('GEMINI_MODEL', 'gemini-3-flash-preview')}`")
    else:
        st.caption(f"Ollama model: `{os.getenv('OLLAMA_MODEL', 'llama3.1:8b')}`")

    st.info(
        "💡 **Manager** always uses Gemini for reliable hierarchical "
        "task delegation. Sub-agents use your selected provider."
    )

    st.divider()
    st.markdown("### 🤖 Agent Team")

    agents_info = [
        ("🧭", "Manager", "Orchestrates & compiles"),
        ("📊", "Market Analyst", "TAM, competition, GTM"),
        ("💰", "Financial Analyst", "Unit economics, burn"),
        ("⚙️", "Tech Evaluator", "Stack, moat, scalability"),
        ("⚠️", "Risk Assessor", "All risk categories"),
    ]

    for icon, name, role in agents_info:
        st.markdown(
            f'<div class="agent-card">{icon} <strong>{name}</strong><br>'
            f'<small style="color:#6b7280">{role}</small></div>',
            unsafe_allow_html=True,
        )

    st.divider()
    st.markdown("### 📐 Scoring Rubric")
    st.markdown("Weighted investment score:")
    st.markdown("- Market: **30%**")
    st.markdown("- Financial: **25%**")
    st.markdown("- Technology: **25%**")
    st.markdown("- Risk: **20%**")
    st.markdown("")
    st.markdown("✅ ≥ 7.5 → **INVEST**")
    st.markdown("🔍 6.0–7.4 → **MORE INFO**")
    st.markdown("❌ < 6.0 → **PASS**")

# ─────────────────────────────────────────────
# Main — Upload & Run
# ─────────────────────────────────────────────
col_upload, col_meta = st.columns([3, 2])

with col_upload:
    st.subheader("📤 Upload Pitch Deck")
    uploaded_file = st.file_uploader(
        "Upload startup pitch deck (PDF)",
        type=["pdf"],
        help="Standard 10-20 slide pitch deck format works best",
    )

with col_meta:
    st.subheader("📝 Startup Details")
    startup_name = st.text_input(
        "Startup Name",
        placeholder="e.g., FleetSync AI",
    )
    output_dir = st.text_input(
        "Output Directory",
        value="./outputs",
    )

if uploaded_file and startup_name:
    st.divider()

    col_run, col_info = st.columns([1, 3])
    with col_run:
        run_clicked = st.button("🚀 Run Due Diligence", type="primary", use_container_width=True)
    with col_info:
        st.info("Typical runtime: 2-5 minutes depending on deck length and LLM provider.")

    if run_clicked:
        # Save PDF to temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name

        # Progress display
        progress_col1, progress_col2 = st.columns([1, 1])

        with st.spinner("🤖 AI VC team analyzing your pitch deck..."):
            status_container = st.empty()
            progress_bar = st.progress(0)

            steps = [
                (0.1, "📖 Ingesting pitch deck PDF..."),
                (0.2, "📊 Market Analyst working..."),
                (0.4, "💰 Financial Analyst working..."),
                (0.6, "⚙️ Tech Evaluator working..."),
                (0.8, "⚠️ Risk Assessor working..."),
                (0.9, "🧭 Manager compiling investment memo..."),
                (1.0, "✅ Finalizing recommendation..."),
            ]

            # Start the crew in background-compatible way
            from src.crew import run_diligence

            # Show progress steps (approximate, real work happens below)
            for progress_val, message in steps[:-1]:
                status_container.info(message)
                progress_bar.progress(progress_val)
                time.sleep(0.5)

            try:
                result = run_diligence(
                    pdf_path=tmp_path,
                    startup_name=startup_name,
                    llm_provider=llm_provider,
                    output_dir=output_dir,
                )

                progress_bar.progress(1.0)
                status_container.success("✅ Due diligence complete!")

                # ─────────────────────────────────────────────
                # Results Display
                # ─────────────────────────────────────────────
                st.divider()
                st.subheader(f"📋 Investment Memo — {startup_name}")

                # Duration metric
                duration_min = result["duration_seconds"] / 60
                col_m1, col_m2, col_m3 = st.columns(3)
                with col_m1:
                    st.metric("Runtime", f"{duration_min:.1f} min")
                with col_m2:
                    st.metric("Agents", "5")
                with col_m3:
                    st.metric("Memo saved", "✅")

                # Full memo
                with st.expander("📄 Full Investment Memo", expanded=True):
                    st.markdown(result["memo"])

                # Download button
                st.download_button(
                    label="⬇️ Download Investment Memo (.md)",
                    data=result["memo"],
                    file_name=f"investment_memo_{startup_name.lower().replace(' ', '_')}.md",
                    mime="text/markdown",
                )

                st.success(f"Memo also saved to: `{result['output_path']}`")

            except Exception as e:
                status_container.error(f"❌ Error during diligence: {str(e)}")
                st.exception(e)

            finally:
                # Clean up temp file
                try:
                    os.unlink(tmp_path)
                except Exception:
                    pass

elif uploaded_file and not startup_name:
    st.warning("Please enter the startup name before running diligence.")
elif not uploaded_file:
    # Show example output
    st.divider()
    st.subheader("📖 How It Works")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 1️⃣ Upload")
        st.markdown("Drop in any startup pitch deck PDF. Standard 10-20 slide decks work best.")
    with col2:
        st.markdown("### 2️⃣ Analyze")
        st.markdown("5 AI agents run in parallel under a Manager agent using CrewAI Hierarchical Process.")
    with col3:
        st.markdown("### 3️⃣ Invest/Pass/More")
        st.markdown("Get a structured investment memo with a scored INVEST / PASS / MORE INFO recommendation.")

    st.divider()
    st.markdown("### 🏗️ Architecture")
    st.code("""
CrewAI Hierarchical Process
━━━━━━━━━━━━━━━━━━━━━━━━━━
              ┌─────────────────────┐
              │   Manager Agent     │  ← Receives goal, delegates tasks
              │  (VC Partner LLM)   │     Uses: ScoringRubricTool
              └──────────┬──────────┘
                         │  delegates
            ┌────────────┼────────────┐
            ▼            ▼            ▼            ▼
    ┌──────────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
    │Market Analyst│ │Financial │ │   Tech   │ │  Risk    │
    │  TAM/SAM/SOM │ │ Analyst  │ │Evaluator │ │Assessor  │
    │  Competition │ │LTV:CAC   │ │   Moat   │ │ All risks│
    │  GTM, Timing │ │ Runway   │ │Scalability│ │ Severity │
    └──────┬───────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘
           │              │             │              │
           └──────────────┴─────────────┴──────────────┘
                                   │
                          ┌────────▼────────┐
                          │ Investment Memo  │
                          │ INVEST/PASS/MORE │
                          └─────────────────┘

Tools: PDFIngestionTool (all agents) + ScoringRubricTool (Manager)
    """, language="")
